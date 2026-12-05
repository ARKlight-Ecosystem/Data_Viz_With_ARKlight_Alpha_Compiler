"""
/changelog content: ARKlight's milestone roadmap, condensed.

Source: docs/Foundational/ARCHITECTURE.md ("Milestones") in the
ARKlight-Alpha repository, read at version 0.70.6. Rows are grouped
where upstream ships a run of versions as one theme; statuses are
upstream's own (DONE / IN PROGRESS / PLANNED). That table is the
canonical roadmap -- this one is a readable summary of it, not a
replacement.
"""

CHANGELOG_VERIFIED_AT = "0.70.6"

CHANGELOG_MILESTONES = [
    # (version, what, status)
    ("v0.001-v0.003", "Python to HTML, the default stylesheet, and the JavaScript helper vocabulary", "DONE"),
    ("v0.0035", "Stateful JS: State, Bind and Action.* as closed registries", "DONE"),
    ("v0.004a", "Project scaffolding: arklight new --template simple|production", "DONE"),
    ("v0.036-v0.037", "ARK Bundles: single-file .ark packaging, sealed by default, plus arklight unpack", "DONE"),
    ("v0.041", "CLI, pipeline and runtime error-handling hardening", "DONE"),
    ("v0.042", "Site.style() custom classes, arklight search, arklight --help", "DONE"),
    ("v0.043", "Optional head metadata on Page(...) and the Backend.postprocess hook", "DONE"),
    ("v0.048", "CSS @media queries (experimental, gated) and structured head/header extension", "DONE"),
    ("v0.054", "Reactive core: Computed, Watch, two-way binding, Repeat, Show, event modifiers, persistence", "DONE"),
    ("v0.060", "User-defined, reusable components, including component-owned state", "DONE"),
    ("v0.061-v0.070", "JS vocabulary ladder: derivations, predicates and runtime primitives, 10 of 10 stages", "DONE"),
    ("v0.064", "arklight search --retrieve-doc: read the docs from the terminal", "DONE"),
    ("capability fixes", "Preamble directives (# include <stdlib.ARKlight>), arklight deploy, Rei the compiler narrator, Provider contract", "DONE"),
    ("v0.071-v0.078", "Project Knowledge: a compiler-owned .arklight/ directory (stage 1 shipped)", "IN PROGRESS"),
    ("v0.079", "arklight assistant, an experimental terminal assistant", "PLANNED"),
    ("v0.080", "Android backend: arklight android packages a build into a native app", "IN PROGRESS"),
    ("v0.100", "Desktop backend: arklight desktop for native Linux apps", "IN PROGRESS"),
    ("v0.081-v0.084", "Erina: a native .rin source language beside Python", "PLANNED"),
    ("v1.0", "Stable compiler", "PLANNED"),
]
