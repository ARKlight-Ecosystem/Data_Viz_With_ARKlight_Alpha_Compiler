"""PLAN.md Section 2d -- Methodology page sources, and the PyPI license-gate finding."""

SOURCES = [
    "Stack Overflow Developer Survey 2025 (~49,000 respondents) -- popularity/desired/admired figures.",
    "State of JS 2025 (2025.stateofjs.com) -- satisfaction/retention framing.",
    "js-framework-benchmark (Stefan Krause) and multiple independent 2026 bundle-size roundups -- React/Vue/Svelte/Angular gzip figures, given as ranges since sources vary.",
    "ARKlight's own repository (README.md, CHANGELOG.md, PROGRESS.md, docs/DESIGN-NOTES.md, docs/ARCHITECTURE.md) -- all architecture/feature claims.",
    "ARKlight bundle-size figures -- measured directly by building real pages with the alpha-branch compiler and running gzip -c arklight.js | wc -c.",
    "TypeScript's own docs -- microsoft/TypeScript-website at 042c248f (docs for TypeScript 6.0.2): tsconfig-reference/scripts/tsconfigRules.ts, options/noEmitOnError.md, and the TypeScript 6.0 release notes -- strict-family membership, release history and defaults on the Type Checking page.",
    "The Type Checking page's failure-behavior tables -- tsc 6.0.2 and the alpha compiler (arklight 0.66) run directly on deliberately broken inputs. content/type_checking.py's figures are re-derived from those sources by tools/check_type_checking_data.py.",
]

# Discovered while cross-checking the published package against the
# alpha-branch source used to build this site. Verified directly by
# installing `arklight` from PyPI into a clean venv and reading the
# shipped source, not inferred or assumed.
PYPI_FINDING = {
    "version_pypi": "0.54.1",
    "version_alpha_branch": "0.066",
    "gate_module": "arklight/cli/license_gate.py",
    "env_var": "ARKLIGHT_ACCEPT_LICENSE",
    "marker_path": "~/.arklight/license-accepted",
    "terms_summary": (
        "The PyPI package (0.54.1) enforces a one-time interactive "
        "license-acceptance gate on first CLI use, tied to GPLv3 "
        "Section 7 additional terms bundled in its LICENSE file. Those "
        "terms require conveyed copies of ARKlight's own source (or a "
        "work based on it) to keep a visible 'Based on ARKlight' / "
        "'Powered by ARKlight' attribution, and require the "
        "attribution comment in ARKlight's own embedded runtime file "
        "(arklight.js) to stay intact. The terms are explicit that "
        "they do not apply to a site's own source or to the HTML/CSS "
        "output arklight build produces -- only to ARKlight's own code "
        "and runtime files."
    ),
    "discrepancy": (
        "Update: this gate was originally recorded here as undocumented "
        "on alpha. It is documented now -- docs/Foundational/"
        "CLI-REFERENCE.md, \"One-time license gate\" -- and the same "
        "arklight/cli/license_gate.py module is in both the alpha source "
        "this site builds with (0.066) and the PyPI 0.54.1 wheel "
        "(checked directly in both)."
    ),
}
