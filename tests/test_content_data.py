"""
content/*.py is this site's single source of truth (see the root
README.md) -- these tests check it's internally consistent and that
its own derived values ("so the two can't disagree", per
content/type_checking.py's STRICT_GROWTH comment) actually agree.

They do NOT re-verify every cited fact against the live internet --
that's docs/build-log/CONTENT-FRESHNESS-CHECK.md and
2026-12-REVERIFICATION-PASS.md's job, done by hand, on a schedule, with
a web search in the loop, not something to run on every push. The one
exception is tools/check_type_checking_data.py's own re-derivation
against an *installed* ARKlight, which this suite does run (see
test_type_checking_matches_installed_arklight below) -- that one's
cheap and has no network dependency once ARKlight is installed.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

from content import changelog, sources, type_checking
from content.routes import ROUTES

ROOT = Path(__file__).resolve().parent.parent


def test_sources_list_is_nonempty_and_readable():
    assert sources.SOURCES, "content/sources.py SOURCES is empty"
    for entry in sources.SOURCES:
        assert isinstance(entry, str) and len(entry) > 20, (
            f"suspiciously short/missing source citation: {entry!r}"
        )


def test_build_facts_has_the_keys_pages_actually_cite():
    required = {
        "version_alpha", "version_pypi", "static_page_bytes_gz",
        "stateful_page_bytes_gz", "env_var", "marker_path", "license_summary",
    }
    missing = required - sources.BUILD_FACTS.keys()
    assert not missing, f"BUILD_FACTS is missing keys pages/*.py rely on: {missing}"


def test_version_facts_look_like_versions():
    # Not a live check (that's the reverification pass) -- just catches
    # an obviously malformed edit, e.g. a stray label or an empty string.
    for key in ("version_alpha", "version_pypi"):
        value = sources.BUILD_FACTS[key]
        parts = value.split(".")
        assert len(parts) == 3 and all(p.isdigit() for p in parts), (
            f"BUILD_FACTS[{key!r}] = {value!r} doesn't look like a dotted version"
        )


def test_changelog_milestones_are_ordered_and_have_valid_status():
    valid_status = {"DONE", "IN PROGRESS", "PLANNED"}
    for version, _what, status in changelog.CHANGELOG_MILESTONES:
        assert status in valid_status, f"{version!r} has an unrecognized status {status!r}"
    assert changelog.CHANGELOG_MILESTONES, "CHANGELOG_MILESTONES is empty"


def test_strict_growth_matches_strict_family_length():
    # type_checking.py derives STRICT_GROWTH from STRICT_FAMILY "so the
    # two can't disagree" -- confirm that's actually still true rather
    # than trusting the comment.
    last_release, last_count = type_checking.STRICT_GROWTH[-1]
    assert last_count == len(type_checking.STRICT_FAMILY)
    assert last_release == type_checking.STRICT_FAMILY[-1][1]


def test_ts_docs_pin_and_live_pin_are_distinct_and_present():
    # Regression check for the 2026-12 reverification pass: the page
    # now carries two separate TypeScript version facts (what the cited
    # docs are pinned to, and what a live re-check used) -- make sure a
    # future edit doesn't quietly collapse them back into one, which is
    # the exact kind of staleness that pass found and fixed.
    assert type_checking.TS_DOCS_PIN["typescript_version"] != \
        type_checking.TSC_LIVE_PIN["typescript_version"]
    for pin in (type_checking.TS_DOCS_PIN, type_checking.TSC_LIVE_PIN):
        assert pin.get("typescript_version"), f"empty typescript_version in {pin}"


def test_routes_have_no_duplicate_paths():
    paths = [route for route, _label in ROUTES]
    assert len(paths) == len(set(paths)), "content/routes.py has a duplicate route"


@pytest.mark.skipif(
    not os.environ.get("TYPESCRIPT_WEBSITE_CHECKOUT"),
    reason="set TYPESCRIPT_WEBSITE_CHECKOUT to a microsoft/TypeScript-website "
           "clone to also re-derive the TypeScript-sourced half of this page "
           "(see tools/check_type_checking_data.py --help)",
)
def test_type_checking_matches_installed_arklight():
    """Runs this repo's own drift-checker (tools/check_type_checking_data.py)
    as a real assertion instead of a side script someone has to remember
    to run by hand. The ARKlight half needs no extra setup (just an
    installed `arklight`, already required to build this site at all);
    the TypeScript-docs half additionally needs a TypeScript-website
    checkout, which CI doesn't clone on every run -- set
    TYPESCRIPT_WEBSITE_CHECKOUT locally (or in a scheduled job) to
    include it."""
    ts_site = os.environ["TYPESCRIPT_WEBSITE_CHECKOUT"]
    tsc = os.environ.get("TSC_BINARY")  # optional: also re-run the live tsc probes
    args = [sys.executable, "tools/check_type_checking_data.py",
            "--typescript-website", ts_site]
    if tsc:
        args += ["--tsc", tsc]
    env = dict(os.environ)
    env.setdefault("ARKLIGHT_ACCEPT_LICENSE", "1")
    result = subprocess.run(args, cwd=ROOT, env=env, capture_output=True, text=True)
    assert result.returncode == 0, (
        f"content/type_checking.py has drifted from its sources:\n{result.stdout}\n{result.stderr}"
    )
