# Foundational

## Overview

The core reading for understanding what this site is and why it's
built the way it is -- its purpose, and its architecture. This is
reference material for the project as a whole, not a record of a
single in-flight task.

**These docs are not deletable.** Unlike [`docs/build-log/`](../build-log/README.md),
which is the append-only history of how the site got here, files in
this folder are the permanent record of what the site *is*. They get
updated in place as the site evolves, but a file in this folder should
never simply be deleted once its "purpose" is fulfilled -- there is no
expiry condition for foundational project knowledge. (Modeled on
`docs/Foundational/` in the `ARKlight-Alpha` repo itself, which uses
the same not-deletable rule for the same reason.)

## Index

| File | Covers |
| --- | --- |
| [`WHAT-THIS-SITE-IS.md`](./WHAT-THIS-SITE-IS.md) | What this project is and isn't, who it's for, and the "the site is the argument" framing -- the site's own definition of itself, the way `ARKlight-Alpha`'s `WHAT-ARKLIGHT-IS.md` does for the compiler. |
| [`ARCHITECTURE.md`](./ARCHITECTURE.md) | The `content/`/`pages/`/`components/`/`services/` split, `site.py`'s role as the composition root, the build pipeline, the two authoring modes (Python pages and Markdown-as-content) and where their seam lives, the theming mechanism, and the asset pipeline. |

## Why only two files

`ARKlight-Alpha`'s own `docs/Foundational/` covers a compiler with
multiple backends, an experimental-API policy, a CLI, a public
component API, and a whole accepted/staged-proposal lifecycle
(`docs/Proposals/`, `docs/Implementation/`) -- this site has none of
that. It's twelve static pages with one build target and one deploy
target. Two files is proportionate to what there actually is to say;
adding a third here should mean a third *kind* of permanent fact has
shown up, not that one of these two got too long to read.
