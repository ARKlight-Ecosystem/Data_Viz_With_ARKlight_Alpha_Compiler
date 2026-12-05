# Build log

The main [README](../../README.md) describes the site as it stands today.
This directory keeps the append-only history of how it got there --
version-by-version compatibility checks against ARKlight's `main` and
`alpha` channels, real bugs hit and fixed along the way, and retired
features -- for anyone who wants the full account rather than just the
current state.

- [`ARKLIGHT-COMPATIBILITY-LOG.md`](./ARKLIGHT-COMPATIBILITY-LOG.md) --
  the full `main`-vs-`alpha` feature/version investigation, from this
  project's original `alpha`-only requirement through both channels
  converging, plus the license-acceptance gate's own history.
- [`QA-NOTES.md`](./QA-NOTES.md) and [`PAIN-POINTS.md`](./PAIN-POINTS.md) --
  review findings, and the friction hit while adding dark/light mode.
- [`REACT-SVELTE-SEAMS.md`](./REACT-SVELTE-SEAMS.md) -- three places
  where ARKlight's closed vocabulary stops behaving like React or
  Svelte, each confirmed against the installed package's own source.
- [`RETROSPECTIVE.md`](./RETROSPECTIVE.md) -- honest, specific notes on
  what worked well and what had a real cost, from actually building a
  multi-page site in ARKlight.
- [`NATIVE-WRAPPERS-LOG.md`](./NATIVE-WRAPPERS-LOG.md) -- a real pass
  through ARKlight's in-progress `arklight android`/`arklight desktop`
  packaging backends: what scaffolded, built, and launched, and what
  wasn't attempted. Backs the `/native-wrappers` page.
- [`RETIRED-ARK-BUNDLE-PIPELINE.md`](./RETIRED-ARK-BUNDLE-PIPELINE.md) --
  the `.ark` single-file bundle, `arklight pack`, and the Android
  "no app to open this" problem it was built to solve. This whole
  pipeline was removed when `build.sh` was removed; kept here for
  context, not because it still runs.

Nothing in this directory is required reading to build or deploy the
site -- it's background for anyone curious how a specific decision was
reached.
