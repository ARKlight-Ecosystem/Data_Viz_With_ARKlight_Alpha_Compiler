# Version history

## Overview

This directory is the **user-facing** overview of this site's own
milestones -- what changed and why it mattered, for anyone who wants
to know how the site got to its current state without reading
[`docs/build-log/`](../build-log/README.md)'s full, append-only
investigation trail (real bugs hit, real build output, real tracebacks).
`docs/build-log/` is the internal/dev-facing detail; this directory is
the distilled version of it, the same split `ARKlight-Alpha` itself
keeps between its internal `CHANGELOG.md`/`PROGRESS.md` and its own
user-facing `docs/version history/` Based git reflog history.

## What "version" means for a site, not a package

This site has no releases of its own -- it's a single, continuously
deployed thing, not a versioned package someone installs. The
milestones below are instead keyed to **the ARKlight channel and
version the site targeted at the time**, which is also how this
project's own commit history has always framed its progress (`git log`
literally has commits titled "Refactoring it according to v0.062
ARKlight alpha compiler" and "Working on updating it to v0.066"). A
file here marks a point where the site's relationship to ARKlight
itself changed -- a new minimum version, a channel switch, a
compiler-side bug worked around -- not every commit in between.

## Index

| File | ARKlight version targeted | Covers |
| --- | --- | --- |
| [`v0.062.md`](./v0.062.md) | `alpha` v0.062 | Initial build, the Cloudflare Workers deploy pipeline, and the first real ARKlight bug this project hit and documented (the container-width cap). |
| [`v0.066.md`](./v0.066.md) | `alpha` v0.066 | Adopting the `# include <stdlib.ARKlight>` preamble authoring style, replacing `from arklight import ...`. |
| [`v0.70.md`](./v0.70.md) | `alpha` 0.70.6 / `main` 0.70.2 | The "modern standard" rebuild -- dark/light theming, responsive header, scroll-reveal, FAQ filter, the `/architecture` view toggle, Markdown-as-content pages, and the real `main`-vs-`alpha` compatibility findings from building against both channels directly. |

## One file per version, same rule as `ARKlight-Alpha`'s own directory

At most one `.md` file exists here for a given version slot, and a
version with nothing distinct to say about the site's own relationship
to ARKlight gets no file -- not a placeholder. When a later pass
reveals something that changes the story a file here already tells
(the way adding two more Markdown pages in `v0.70`'s own work revealed
that `alpha`'s synthesized nav was never "itself-only," just
under-tested), that file is updated in place, not superseded by a new
one for the same version.
