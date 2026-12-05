# What this site is

## The motto, taken literally

**The Site Is the Argument.** This isn't a write-up that happens to be
hosted as a webpage -- it's a comparison of ARKlight against React and
Svelte that is itself built entirely *in* ARKlight, with no hand-written
HTML, CSS, or JS anywhere in the output. If ARKlight can't actually
build a reasonably ambitious twelve-page site -- dark/light theming, a
responsive header, scroll-reveal, a filterable FAQ, a deep-linkable
view toggle, charts, and a Markdown-authoring mode alongside the
Python-authored pages -- this site itself is the counter-evidence,
sitting right there instead of in a separate bug tracker. Every claim
the site makes about ARKlight is backed by the fact that the page
making the claim was built the same way.

## What it is

A twelve-page static site (eleven Python-authored pages plus a
Markdown-authored demo page) that:

- Presents a dataset -- bundle size, framework adoption, a TypeScript-
  vs-ARKlight type-checking comparison -- with citations, from
  [`content/sources.py`](../../content/sources.py) and the per-page
  `content/*.py` modules, which are the single source of truth every
  number on the site reads from.
- Documents its own construction as it goes: [`docs/build-log/`](../build-log/README.md)
  is the append-only record of real bugs hit (and fixed) against
  ARKlight's own `main` and `alpha` channels, not a sanitized retelling
  after the fact.
- Exercises ARKlight's two authoring modes side by side -- hand-written
  Python pages (`pages/*.py`) and Markdown-as-content pages
  (`content/*.md`) -- deliberately, so the seam between them is visible
  rather than smoothed over. See [`ARCHITECTURE.md`](./ARCHITECTURE.md).

## Who it's for

Someone evaluating ARKlight against the frontend framework they already
use, who wants to see a real build rather than a feature list -- the
same way a framework's own "built with X" showcase page is more
convincing than its marketing copy. Secondarily, anyone contributing to
*this* site needs to know what it's actually arguing before changing
how it argues it.

## What it deliberately is not

- **Not a tutorial.** [`docs/foundational/ARCHITECTURE.md`](./ARCHITECTURE.md)
  and the root [`README.md`](../../README.md) explain how this site is
  built so a contributor can work on it, not so a newcomer can learn
  ARKlight from scratch -- that's `ARKlight-Alpha`'s own
  `docs/Foundational/GETTING-STARTED.md` and `AUTHORING-GUIDE.md`.
- **Not a neutral benchmark.** It's an argument, made by the project
  that benefits from it. The honesty is in showing real friction (see
  [`docs/build-log/PAIN-POINTS.md`](../build-log/PAIN-POINTS.md) and
  [`REACT-SVELTE-SEAMS.md`](../build-log/REACT-SVELTE-SEAMS.md)) rather
  than in pretending to be disinterested.
- **Not ARKlight's own documentation.** This site links out to
  `ARKlight-Alpha`'s docs rather than duplicating them; a fact that
  belongs to the compiler itself (what a given API does) has exactly
  one home, and it isn't here.
