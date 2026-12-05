#!/usr/bin/env python3
"""
Re-derive content/type_checking.py's frozen values from their sources
and fail (exit 1) if any has drifted.

    python tools/check_type_checking_data.py \\
        --typescript-website ../TypeScript-website [--tsc path/to/tsc]

Needs ARKlight installed and license-accepted (ARKLIGHT_ACCEPT_LICENSE=1,
the same requirement build.sh has), since the ARKlight half runs the
real compiler. --tsc is optional: without it the two behavioral `tsc`
probes are skipped (and reported as skipped, not as passed).

Not part of the site build and not an ARKlight module -- like
generate_assets.py, ARKlight never sees it.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from content import type_checking as data  # noqa: E402

problems: list[str] = []
skipped: list[str] = []


def check(label: str, expected, actual) -> None:
    if expected != actual:
        problems.append(f"{label}: content has {expected!r}, source says {actual!r}")


# ------------------------------------------------------------ TypeScript


def _release_key(release: str) -> tuple[int, ...]:
    return tuple(int(p) for p in release.split("."))


def check_typescript_docs(ts_site: Path) -> None:
    pkg = ts_site / "packages"
    rules = (pkg / "tsconfig-reference/scripts/tsconfigRules.ts").read_text(encoding="utf-8")

    # `strict`'s members: the first relatedTo entry, ["strict", [ ... ]].
    members = re.search(r'\[\s*"strict"\s*,\s*\[([^\]]*)\]', rules)
    strict_flags = set(re.findall(r'"([^"]+)"', members.group(1)))

    # Release each option was added in: releaseToConfigsMap = { "1.0": [...], ... }.
    start = re.search(r"releaseToConfigsMap[^=]*=\s*\{", rules).end() - 1
    depth = 0
    for i in range(start, len(rules)):
        depth += {"{": 1, "}": -1}.get(rules[i], 0)
        if depth == 0:
            body = rules[start:i + 1]
            break
    flag_release = {}
    for m in re.finditer(r'"([0-9]+\.[0-9]+)"\s*:\s*\[(.*?)\]', body, re.S):
        for flag in re.findall(r'"([^"]+)"', m.group(2)):
            flag_release[flag] = m.group(1)

    family = sorted(
        ((f, flag_release[f]) for f in strict_flags),
        key=lambda pair: (_release_key(pair[1]), pair[0]),
    )
    check("STRICT_FAMILY", data.STRICT_FAMILY, family)
    check("STRICT_UMBRELLA_RELEASE", data.STRICT_UMBRELLA_RELEASE, flag_release["strict"])

    opt = (pkg / "tsconfig-reference/copy/en/options/noEmitOnError.md").read_text(encoding="utf-8")
    documented_default = (
        False if "defaults to `false`" in opt else True if "defaults to `true`" in opt else None
    )
    check("NO_EMIT_ON_ERROR_DEFAULT", data.NO_EMIT_ON_ERROR_DEFAULT, documented_default)

    notes = (pkg / "documentation/copy/en/release-notes/TypeScript 6.0.md").read_text(encoding="utf-8")
    check("STRICT_DEFAULT_IN_6_0 (release note says 'now `true` by default')",
          data.STRICT_DEFAULT_IN_6_0, "`strict` is now `true` by default" in notes)


def run_tsc(tsc: str) -> None:
    """Re-run the tsc probes against the given compiler."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "bad.ts").write_text('const n: number = "x";\n')
        (tmp / "any.ts").write_text("function f(x) { return x; }\n")

        def tsc_run(*args):
            for stale in tmp.glob("*.js"):
                stale.unlink()
            r = subprocess.run([tsc, *args], cwd=tmp, capture_output=True, text=True)
            return r.returncode, (tmp / "bad.js").exists()

        for case, code, emitted in data.TSC_TESTS:
            flags = ["--noEmitOnError"] if "noEmitOnError" in case else []
            check(f"TSC_TESTS {case!r}", (code, emitted), tsc_run("bad.ts", *flags))
        for case, code in data.TSC_STRICT_DEFAULT_TESTS:
            flags = ["--strict", "false"] if "--strict false" in case else []
            check(f"TSC_STRICT_DEFAULT_TESTS {case!r}", code, tsc_run("any.ts", *flags)[0])


# --------------------------------------------------------------- ARKlight


def check_arklight() -> None:
    from arklight.ir.schema import SCHEMA

    specs = list(SCHEMA.values())
    required = sum(1 for s in specs if s.required_props)
    text_only = sum(1 for s in specs if s.text_only_children)
    leaf = sum(1 for s in specs if not s.allow_children)
    any_constraint = sum(
        1 for s in specs if s.required_props or s.text_only_children or not s.allow_children
    )
    actual = {
        "components": len(specs),
        "with_required_props": required,
        "text_only_children": text_only,
        "leaf_no_children": leaf,
        "any_constraint": any_constraint,
    }
    check("ARK_SCHEMA", data.ARK_SCHEMA, actual)

    bodies = [
        'Link("no href")',
        'Heading(Text("nested"))',
        'Sparkle("not vocabulary")',
    ]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for (mistake, _layer, code, files, message), body in zip(data.ARK_FAILURE_TESTS, bodies):
            entry = tmp / "site.py"
            entry.write_text(
                "# include <stdlib.ARKlight>\n"
                "site = Site()\n"
                '@site.page("/")\n'
                "def home():\n"
                f"    return Page({body})\n"
            )
            out = tmp / "out"
            r = subprocess.run(
                ["arklight", "build", str(entry), "-o", str(out), "--no-open"],
                capture_output=True, text=True, env=os.environ,
            )
            written = sum(1 for p in out.rglob("*") if p.is_file()) if out.exists() else 0
            check(f"ARK_FAILURE_TESTS {mistake!r} exit code", code, r.returncode)
            check(f"ARK_FAILURE_TESTS {mistake!r} files written", files, written)
            if message not in (r.stdout + r.stderr):
                problems.append(f"ARK_FAILURE_TESTS {mistake!r}: message {message!r} not in compiler output")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--typescript-website", required=True, type=Path,
                    help="path to a microsoft/TypeScript-website checkout")
    ap.add_argument("--tsc", help="path to a tsc binary for the behavioral probes -- any version; "
                                   "last re-run against the docs-pinned 6.0.3 and a live 7.0.2, see "
                                   "content/type_checking.py's TS_DOCS_PIN/TSC_LIVE_PIN")
    args = ap.parse_args()

    check_typescript_docs(args.typescript_website)
    if args.tsc:
        run_tsc(args.tsc)
    else:
        skipped.append("tsc behavioral probes (pass --tsc to run them)")
    check_arklight()

    for s in skipped:
        print(f"SKIPPED: {s}")
    if problems:
        print("DRIFT -- content/type_checking.py no longer matches its sources:")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("OK -- content/type_checking.py matches its sources.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
