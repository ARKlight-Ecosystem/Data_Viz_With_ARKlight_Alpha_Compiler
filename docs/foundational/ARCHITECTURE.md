# Architecture

## The four-way split: `content/`, `pages/`, `components/`, `services/`

- **`content/`** -- the frozen dataset and per-page copy: `sources.py`
  (citations), `routes.py` (the nav's single source of truth),
  `theme.py` (the `THEME`/`LIGHT_THEME` palettes), and one module per
  page (`adoption.py`, `bundle_size.py`, `type_checking.py`, etc.).
  Both `pages/*.py` and `generate_assets.py` import from here; nothing
  in `content/` imports back from either.
- **`pages/`** -- one module per route, the actual visual tree for
  that page, built from `content/` data plus `components/` helpers.
  Eleven Python-authored pages; a twelfth, `/markdown-demo`, is
  authored as Markdown instead (see "Two authoring modes" below).
- **`components/`** -- shared, hand-written presentational helpers
  reused across more than one page: `cards.py` (the card/hero/reveal
  class decision), `layout.py` (nav, header, footer, the theme switch,
  `page_shell()`), `meters.py`, `tables.py`. Not page-specific, and not
  data -- a component here takes already-shaped content as arguments.
- **`services/`** -- the two modules that talk to ARKlight's own
  `Site(...)` configuration surface rather than rendering anything
  themselves: `theming.py` (the handful of keyword arguments
  `Site(...)` accepts directly) and `styles.py` (every
  `site.style`/`site.style_selector`/`site.media_query` call the site
  makes). See "Theming" below for why that's two files, not one.
- **`config.py`** -- the site's own cross-cutting decisions that
  aren't page content, a theme color, or a build/deploy step: the nav
  "More" menu split count, the non-color `Site(...)` options, shared
  asset paths (favicon, default Open Graph image), and the repo/source
  links the footer uses. These used to be inline literals duplicated
  across `content/routes.py`, `services/theming.py`, and
  `components/layout.py`; each of those modules now imports them from
  here instead of owning its own copy. Pure data, no ARKlight import --
  safe to import from `generate_assets.py` too, which deliberately has
  no import path back to `Site()`.

## `site.py`: composition root, not a page

`site.py` is the only file ARKlight's static discovery
(`arklight.parser.discover`) actually reads to find `Site()` and
`@<site_var>.page("/route")` decorators. Every decorated function in it
is a thin, zero-argument shim -- the real page logic lives in `pages/`,
built from `content/` + `components/` + `services/` -- because
discovery only needs to *see* the decorator here, not the page body.

`content/routes.py`'s `ROUTES` list drives `components/layout.py`'s
`nav()` independently of the `@site.page(...)` decorators in `site.py`,
and nothing in ARKlight keeps the two in sync automatically. `site.py`
catches a drift between them at import time with an assertion, before
a stale nav link or an orphaned route ships silently -- with one
deliberate carve-out, `_MARKDOWN_DISCOVERED_ROUTES`, for the routes
that come from Markdown instead (see below).

## Build pipeline

```bash
python generate_assets.py                 # needs matplotlib
ARKLIGHT_ACCEPT_LICENSE=1 arklight build site.py -o ARK --verbose
```

Chart generation runs first and is a completely separate, non-ARKlight
step (see "Asset pipeline" below); the compiler itself only ever sees
the finished PNGs it drops into `assets/`. `ARKLIGHT_ACCEPT_LICENSE=1`
is required because `alpha` gates both the editable install and the
CLI on license acceptance. `ARK/` is the build output -- gitignored,
regenerated fresh every run, never hand-edited.

## Two authoring modes, and the seam between them

Most of the site is Python pages, decorator-discovered as described
above. `/markdown-demo`, `/markdown-style-guide`, and
`/notes/nested-route-check` are Markdown instead: a `.md` file under
`content/`, discovered and built by `alpha`'s Markdown-as-content
pipeline (`arklight.content.discovery`) as a separate step that runs
*after* `site.py` is already imported. That ordering is the source of
every rough edge at the seam between the two modes:

- **No shared layout.** A Markdown-discovered page gets a minimal
  nav/footer ARKlight synthesizes for it automatically, with no hook
  into this project's own `components/layout.py` -- it looks visibly
  different from every Python-authored page.
- **No shared route-consistency check.** `site.py`'s own
  `ROUTES`-vs-decorators assertion (above) has no way to see
  Markdown-discovered routes, since they don't exist yet when that
  assertion runs. `_MARKDOWN_DISCOVERED_ROUTES` is a small,
  hand-maintained list carved out of the check for exactly this
  reason -- a manual bridge, not a real integration.
- **The link is one-directional.** `content/routes.py` was edited by
  hand to add nav entries pointing at the Markdown pages; alpha's own
  synthesized nav for those pages has no equivalent way to link back.

See [`MARKDOWN-AUTHORING.md`](./MARKDOWN-AUTHORING.md) for the fuller
write-up, including the three build-time test fixtures that exercise
this seam directly.

## Theming

**The container-width bug (the first real ARKlight bug this project
hit, `v0.062`).** A wide desktop viewport used to render every page as
a narrow, centered column: `body` was capped at `720px` by ARKlight's
own base stylesheet (`--ark-max-width`, a literal constant), with no
public API at the time to override it. The fix, now load-bearing
throughout the site: `content/theme.py`'s `THEME`/`LIGHT_THEME` set
`max_width: "none"`, so `body` itself no longer caps width at all, and
`.container` (`services/styles.py`) is a separate, narrower wrapper
used *inside* full-bleed bands (header, hero, footer, and every page's
own main content) so a band's background can still run edge to edge
while its content stays at a readable measure. See
[`docs/version-history/v0.062.md`](../version-history/v0.062.md) for
the original investigation.

**Dark / light / system mode.** `content/theme.py`'s `THEME` (dark,
the default) and `LIGHT_THEME` dicts feed two different places,
deliberately kept in two different files:

- `services/theming.py`'s `site_options()` -- the four values ARKlight
  exposes as `Site(...)` keyword arguments (page background, font,
  content width, button text color). `Site(...)` is called exactly
  once, at build time, before any page renders, so `LIGHT_THEME` never
  reaches this function -- there's no second call it could feed a
  light variant into.
- `services/styles.py`'s `register_site_styles(site, theme,
  light_theme)` -- everything else (accent, ink, borders, panel
  surfaces, the page gradient). Every value that differs between the
  two dicts is emitted as an `--ark-*` custom property at `:root`
  (dark) and re-declared under `body:has(.theme-light)` (light,
  `:has()` rather than a plain class on `body` because `Page(...)`
  drops `bind_class=`/`class_name=` on `<body>` itself -- see
  `components/layout.py`'s `page_shell()`).

The runtime switch itself is `components/layout.py`'s `theme_state()`
(spliced into every page by `page_shell()`): a persisted `theme_pick`
state, a live `os_light` media-query state, and a chain of `Computed`/
`Derive` values collapsing both into one `is_light` boolean, bound via
`bind_class=Bind.when("is_light", "theme-light")` onto a wrapper
`Container` inside `<body>` -- the one element that actually can carry
the class. The whole switch happens in CSS, with no second
`Site(...)` call involved. See
[`docs/build-log/QA-NOTES.md`](../build-log/QA-NOTES.md) and
[`PAIN-POINTS.md`](../build-log/PAIN-POINTS.md) for the friction this
surfaced, including the known first-paint flash this approach can't
remove.

## Asset pipeline

`generate_assets.py` is a standalone matplotlib script, not an
ARKlight module -- it has no import path back to `Site(...)`/ARKlight,
so every color it uses is a literal re-paste of a `content/theme.py`
value rather than a re-derivation of it (an honest, explicit tradeoff,
not drift by accident). It renders two palette variants (dark and
light) of every chart used by `pages/bundle_size.py`,
`pages/adoption.py`, `pages/architecture.py`, and
`pages/type_checking.py`, plus the favicon and a resized header logo,
and drops them into `assets/` as static PNGs before `arklight build`
ever runs. A PNG can't recolor itself, so `components/charts.py`'s
`themed_chart()` renders both variants into the page and wraps each in
its own `Show(Predicate.truthy/falsy("is_light"), ...)`, keyed off the
same `is_light` computed the theme switch uses -- so exactly one shows
at a time, and a chart repaints with the rest of the page instead of
staying a light image on a dark background. Server-rendered state is
dark, so the dark variant is what shows with JS disabled or before the
runtime runs.

## The `/playground` page

A dedicated, live tour of ARKlight's reactive-core vdom (`docs/
Foundational/DESIGN-NOTES.md`'s 8-stage "Reactive-core vdom staging" --
real client-side diffing through a vendored `snabbdom` `patch()`, not a
full-page re-render on every state change), rather than a single
pattern repeated across sections:

- **Component-owned state + reactive class binding** (Stages 1-2) --
  a card grid where every card is the same `FrameworkCard` component
  (`component(state=...)`) called multiple times, each with its own
  independent `open` state, and two independent `Counter` instances
  proving neither shares the other's count.
- **`Computed`/`Derive`, `Watch`, two-way `bind_value`, and `Repeat`/
  `Show`** (Stages 4-7) -- a live task list: type into a two-way-bound
  `Input`, `Watch(...)` clears it after each add, `Repeat(...)` patches
  just the list, and `Show(Predicate.is_empty(...))` covers the
  zero-items case. Deliberately a list of plain strings, not
  `{text, done}`-shaped records -- see
  [`../build-log/REACT-SVELTE-SEAMS.md`](../build-log/REACT-SVELTE-SEAMS.md),
  seam 2, for why `Repeat` doesn't support per-field record access yet.
- **Event-dispatch modifiers** (Stage 3) -- the same
  `Action.increment(...)`/`Action.reset(...)` behind three buttons with
  different `.debounce(...)`/`.throttle(...)`/`.with_modifiers("once")`
  timing, so the difference is something you click through rather than
  read about.
- **State persistence** (Stage 8) isn't re-demoed on this page -- it's
  already running sitewide, in the dark/light/system theme switch in
  the header (`State(..., persist=True)`, `components/layout.py`).

## The `/type-checking` page

Compares what a failed authoring-time check does to the build in
TypeScript and in ARKlight. TypeScript's side comes from
`microsoft/TypeScript-website` (pinned in `content/type_checking.py`) and
is re-run on a real `tsc`; ARKlight's side is measured on the `alpha`
compiler. Every figure is frozen in `content/type_checking.py`, and
`tools/check_type_checking_data.py` re-derives each one from its source
and exits non-zero if any has drifted:

```bash
ARKLIGHT_ACCEPT_LICENSE=1 python tools/check_type_checking_data.py \
    --typescript-website ../TypeScript-website --tsc path/to/tsc
```

`--tsc` is optional; without it the two `tsc` behavioral probes are
reported as skipped, not passed.
