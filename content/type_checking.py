"""
/type-checking -- TypeScript's authoring-time checks vs. ARKlight's
Validation stage. Frozen data; both sides are pinned to a specific
version so the page can say exactly what it was measured against.

TypeScript side
---------------
Read from a checkout of microsoft/TypeScript-website (commit 4d5141c3,
2026-12-04). That repo's own docs build still pins `typescript-for-docs`
to 6.0.3 (packages/tsconfig-reference/package.json) -- one patch ahead
of this page's previous 6.0.2 pin, otherwise unchanged -- even though
real-world `tsc` has since moved to a from-scratch native port: 7.0
shipped 2026-07-08 and 7.1 is in RC as of this check. The two behaviors
below were re-run against both the docs-pinned line *and* a real `tsc`
7.0.2 (current npm `typescript` latest) to see whether the native
rewrite changed anything observable here; it didn't (see TSC_TESTS) --
re-verified via tools/check_type_checking_data.py --tsc <path>,
2026-12-05.

  STRICT_FAMILY, STRICT_UMBRELLA_RELEASE
      packages/tsconfig-reference/scripts/tsconfigRules.ts --
      `relatedTo` for which flags belong to `strict`, and
      `releaseToConfigsMap` for the release each one was added in.
  NO_EMIT_ON_ERROR_DEFAULT
      packages/tsconfig-reference/copy/en/options/noEmitOnError.md
      ("This defaults to `false`").
  STRICT_DEFAULT_IN_6_0
      packages/documentation/copy/en/release-notes/TypeScript 6.0.md
      ("`strict` is now `true` by default").

ARKlight side
-------------
Measured, not quoted, against ARKlight alpha 08f30f6 (installed as
arklight 0.66):

  ARK_SCHEMA
      Counts over `arklight.ir.schema.SCHEMA` (each entry a NodeSpec:
      required_props / text_only_children / allow_children).
  ARK_FAILURE_TESTS
      Three deliberately broken one-page sites built with
      `arklight build`; exit status, files written, and the message.

tools/check_type_checking_data.py re-derives every value below from
the two source trees and fails if any of them has drifted.
"""

# ------------------------------------------------------------ TypeScript

TS_DOCS_PIN = {
    "repo": "microsoft/TypeScript-website",
    "commit": "4d5141c3",
    "date": "2026-12-04",
    "typescript_version": "6.0.3",
}

# Independent behavioral re-check, same two probes, against the real
# compiler a developer gets from `npm install typescript` today -- a
# full native (Go) port, not the docs-pinned 6.0.3 line above. No
# drift found: TSC_TESTS and TSC_STRICT_DEFAULT_TESTS below passed
# unchanged against this binary too.
TSC_LIVE_PIN = {
    "typescript_version": "7.0.2",
    "note": "npm `typescript@latest` as of this check; native port, "
            "first shipped as 7.0 on 2026-07-08 (7.1 in RC).",
}

# (flag, TypeScript release that added it), oldest first.
STRICT_FAMILY = [
    ("noImplicitAny", "1.0"),
    ("noImplicitThis", "2.0"),
    ("strictNullChecks", "2.0"),
    ("alwaysStrict", "2.1"),
    ("strictFunctionTypes", "2.6"),
    ("strictPropertyInitialization", "2.7"),
    ("strictBindCallApply", "3.2"),
    ("useUnknownInCatchVariables", "4.4"),
    ("strictBuiltinIteratorReturn", "5.6"),
]

STRICT_UMBRELLA_RELEASE = "2.3"   # the release that added `strict` itself
STRICT_DEFAULT_IN_6_0 = True      # `strict` defaults to true from TypeScript 6.0
NO_EMIT_ON_ERROR_DEFAULT = False  # tsc still emits JS when type errors exist


def _release_key(release: str) -> tuple[int, ...]:
    return tuple(int(part) for part in release.split("."))


# Cumulative strict-family size at each release that added a flag --
# (release, flags so far). Derived from STRICT_FAMILY so the two can't
# disagree; generate_assets.py plots this, pages/type_checking.py cites it.
STRICT_GROWTH: list[tuple[str, int]] = []
for _count, (_flag, _release) in enumerate(STRICT_FAMILY, start=1):
    if STRICT_GROWTH and STRICT_GROWTH[-1][0] == _release:
        STRICT_GROWTH[-1] = (_release, _count)
    else:
        STRICT_GROWTH.append((_release, _count))

STRICT_FLAGS_AT_UMBRELLA = sum(
    1 for _flag, r in STRICT_FAMILY if _release_key(r) <= _release_key(STRICT_UMBRELLA_RELEASE)
)
STRICT_FLAGS_ADDED_LATER = [
    flag for flag, r in STRICT_FAMILY if _release_key(r) > _release_key(STRICT_UMBRELLA_RELEASE)
]

# Re-run against a real `tsc` 6.0.2 (files passed on the command line,
# so no tsconfig.json is involved and every option is at its default
# unless the row says otherwise). (case, exit code, .js emitted?)
TSC_TESTS = [
    ("Type error, default options", 2, True),
    ("Type error, --noEmitOnError", 1, False),
]
# Same probe for the 6.0 default change: an implicit-`any` parameter is
# only an error under the strict family. (case, exit code)
TSC_STRICT_DEFAULT_TESTS = [
    ("Implicit `any` parameter, default options", 2),
    ("Implicit `any` parameter, --strict false", 0),
]

# ---------------------------------------------------------------- ARKlight

ARK_PIN = {
    "commit": "08f30f6",
    "version": "0.66",   # `arklight --version`; pyproject.toml spells it 0.066
    "channel": "alpha",
}

ARK_SCHEMA = {
    "components": 90,
    "with_required_props": 10,
    "text_only_children": 37,
    "leaf_no_children": 11,
    "any_constraint": 51,   # the union of the three above -- they overlap
}

# (mistake, caught by, exit code, files written, message)
ARK_FAILURE_TESTS = [
    (
        "Link(\"...\") with no href",
        "Validation",
        1,
        0,
        "'Link' at page://Link[0] is missing required prop 'href'.",
    ),
    (
        "Heading(Text(\"...\")) -- a component inside a text-only component",
        "Validation",
        1,
        0,
        "'Heading' at page://Heading[0] can only contain text (or Bind(...)), "
        "but found a nested 'Text' component",
    ),
    (
        "Sparkle(\"...\") -- a name that isn't ARKlight vocabulary",
        "Python name lookup, before Validation",
        1,
        0,
        "name 'Sparkle' is not defined",
    ),
]
