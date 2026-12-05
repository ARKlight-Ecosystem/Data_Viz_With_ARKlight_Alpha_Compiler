# Re-verification pass (2026-12-05): ARKlight main/alpha, the org index, and the Type Checking page

A scheduled "does everything this site claims still hold" pass, run the
same way `CONTENT-FRESHNESS-CHECK.md` was: check live sources directly,
only change something that's actually confirmed to have drifted, and
record what was checked even where nothing needed to change.

## ARKlight `main` and `alpha`: version numbers unchanged

Checked a fresh clone of each against this repo's existing claims:

- `ARKlight-Ecosystem/ARKlight` (`main`) -- `068035b`, `pyproject.toml`
  still reads `0.070.2`. Matches `BUILD_FACTS["version_pypi"]` and the
  root README exactly. No change.
- `ARKlight-Ecosystem/ARKlight-Alpha` -- `6b8da4b`, `pyproject.toml`
  still reads `0.070.6`. Matches `BUILD_FACTS["version_alpha"]`
  exactly, even though `6b8da4b` is several commits ahead of the
  `4621f16` the org `.github` repo's `Docs/Readme.md` had pinned as of
  this same morning -- `alpha` moved (an unreleased `ScriptExtension`
  JS-syntax-check fix, and a docs-only, not-yet-accepted
  component-owned-styling proposal; see that repo's `CHANGELOG.md`),
  but neither change bumped the version number or touched anything
  this site depends on. No change here either.
- The two features this project's README names as the actual reason
  it needs `alpha` over `main` (`# include <markdown.ARKlight>`,
  `State(..., scope="global")`) -- re-checked directly against `main`
  `068035b`: both still absent (`unrecognized` directive error;
  `TypeError: unexpected keyword argument 'scope'`). The README's
  "Which ARKlight this needs" section is still accurate as written.

## Org `.github` repo: read, nothing to change here

`profile/README.md` and `Docs/Readme.md` both already list this repo
correctly (description, license, the `alpha`-requirement framing) and
already state the same two version numbers above. `Docs/Readme.md`'s
own "Verified against" line is a snapshot of *its* last check, not a
claim that `alpha` stands still -- see the version-number paragraph
above for why a later `alpha` commit doesn't make that line wrong.

## `content/type_checking.py`: real drift found and fixed

This page's ARKlight-side data is pinned to `alpha` **0.66**
(`08f30f6`) on purpose -- re-run against live `alpha` 0.70.6 via
`tools/check_type_checking_data.py`, it still passes unchanged
(`ARK_SCHEMA`'s counts and all three `ARK_FAILURE_TESTS` messages are
identical four minor versions later). That half needed no change.

The TypeScript side did: `TS_DOCS_PIN` pointed at a `TypeScript-website`
commit from 2026-09-18 and `typescript_version: "6.0.2"`. Re-cloned the
same repo at its current `4d5141c3` (2026-12-04) and re-ran the check:

- The website's own doc build still pins `typescript-for-docs` to
  `6.0.3` -- one patch ahead of this page's old pin, nothing else
  different. `STRICT_FAMILY`, `STRICT_UMBRELLA_RELEASE`,
  `NO_EMIT_ON_ERROR_DEFAULT` and `STRICT_DEFAULT_IN_6_0` all still
  match exactly.
- Separately, and worth recording on its own: real-world `tsc` has
  moved far past what this page's framing implied. TypeScript 7.0 --
  a from-scratch native port (Go), not an incremental release --
  shipped 2026-07-08, with 7.1 in RC as of this check. Installed
  `npm install typescript` (resolves to `7.0.2`) and re-ran both
  behavioral probes (`TSC_TESTS`, `TSC_STRICT_DEFAULT_TESTS`) against
  it directly: identical exit codes and emitted-file behavior to the
  docs-pinned line. The native rewrite changed none of what this page
  measures.

Updated `content/type_checking.py`'s docstring and `TS_DOCS_PIN` to the
new commit/date/version, added a `TSC_LIVE_PIN` recording the 7.0.2
re-check as its own fact rather than silently folding it into the
existing pin, updated `content/sources.py`'s two TypeScript-related
citations to match, and generalized
`tools/check_type_checking_data.py --tsc`'s help text, which used to
hardcode "(TypeScript 6.0.2)" as if that were the only binary the probe
could ever be pointed at.

## Method note

Same rule `CONTENT-FRESHNESS-CHECK.md` already established: a page's
own claim about what it was "measured against" is itself a fact that
goes stale, independent of whether the measured *values* have drifted.
Both can be true at once, like here -- the numbers held, the pin
describing them didn't.
