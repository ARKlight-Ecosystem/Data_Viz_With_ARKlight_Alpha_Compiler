# Docs Index

This folder is the documentation index for this site. Start here, then
follow the links below into the subfolder for the topic you need. The
root [`README.md`](../README.md) covers a quick start only -- everything
beyond that is rooted here.

## Folder guide

### [`docs/foundational/`](foundational/README.md) -- permanent

What this site is, its full architecture, the Markdown-authoring seam,
both page tours (`/playground`, `/type-checking`), and the Cloudflare
deploy paths. **Not deletable** -- updated in place as the site
evolves, the same rule `ARKlight-Alpha` itself uses for its own
`docs/Foundational/`. See that folder's own `README.md` for the full
index and descriptions.

### [`docs/build-log/`](build-log/README.md) -- append-only history

Version-by-version compatibility checks against ARKlight's `main` and
`alpha` channels, real bugs hit and fixed along the way, retired
features, and a retrospective on what the build got right and wrong.
Nothing here is required reading to build or deploy the site -- it's
background for anyone curious how a specific decision was reached.

### [`docs/version-history/`](version-history/README.md) -- permanent

The **user-facing** overview of this site's own milestones, keyed to
the ARKlight channel and version targeted at the time -- the distilled
version of `docs/build-log/`'s full investigation trail.

## Contributing to the docs

If you add a new doc file, add a row for it in the relevant table in
that folder's own `README.md` so this index stays accurate.
