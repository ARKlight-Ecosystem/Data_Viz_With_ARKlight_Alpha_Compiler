<table width="100%">
<tr>
<td width="180" valign="middle" align="center">

<img src="https://raw.githubusercontent.com/ARKlight-Ecosystem/ARKlight/main/ARKlight-logo.png" alt="ARKlight">

</td>
<td valign="middle">
<div align="center">

# ARKlight vs. Traditional Frontend Frameworks

**A small comparison site built *in* ARKlight, *about* ARKlight — twelve static pages (bundle-size and adoption charts, a feature table, a TypeScript-vs-ARKlight type-checking comparison, methodology, a Markdown-authoring demo, and an honest verdict page) built almost entirely from Python, with no hand-written HTML/CSS/JS.**

Motto: **The Site Is the Argument**

[![Built with](https://img.shields.io/badge/built%20with-ARKlight%20alpha-3776AB?style=flat-square&logo=python&logoColor=white)](https://github.com/ARKlight-Ecosystem/ARKlight-Alpha)
[![Deploy](https://img.shields.io/badge/deploys%20to-Cloudflare%20Workers-F38020?style=flat-square&logo=cloudflare&logoColor=white)](#deploying-to-cloudflare-workers)
[![Part of](https://img.shields.io/badge/part%20of-ARKlight%20Ecosystem-181717?style=flat-square&logo=github)](https://github.com/ARKlight-Ecosystem)

</div>
</td>
</tr>
</table>

---

This site exists as a working example of what ARKlight can and can't do,
not just a write-up describing it. The dataset and citations it's built
from live in [`content/sources.py`](./content/sources.py) plus the
individual `content/*.py` modules (`adoption.py`, `bundle_size.py`,
`type_checking.py`, etc.) -- `site.py` and `generate_assets.py` both
import from there, and it's the single source of truth for every number
on the site.

Curious how a specific decision here was reached, or why something used
to work differently? See [`docs/build-log/`](./docs/build-log/) for the
full history -- this README only describes the site as it stands today.

## Which ARKlight this needs

This project needs **ARKlight's `alpha` channel**, now published as its
own repo, [`ARKlight-Alpha`](https://github.com/ARKlight-Ecosystem/ARKlight-Alpha)
(it used to be a branch of the main `ARKlight` repo -- that's since been
split out). The reason used to be `component(...)`/`Prop`/`ComponentState`
(used by `/playground`'s independently-instanced, stateful cards), but a
real side-by-side build against both channels (PyPI `main` 0.70.2 and
`ARKlight-Alpha` 0.70.6) confirmed that feature is now on **both** --
that's no longer what's blocking a `main` build. Two things actually are,
confirmed the same way (a real build against each, not a `hasattr` guess):

- **`# include <markdown.ARKlight>`** (this file's own second line,
  required by the Markdown-as-content pages under `content/*.md` --
  see "Markdown authoring" below) -- `main` 0.70.2 doesn't recognize it
  at all: `unrecognized '# include <markdown.ARKlight>' -- expected
  '<stdlib.ARKlight>' or '<acc.<dotted.module.path>>'`.
- **`State(..., scope="global")`** (`components/layout.py`'s
  `theme_state()`, the sitewide theme persistence) --
  `main` 0.70.2 raises `TypeError: State() got an unexpected keyword
  argument 'scope'`.

Check
[`docs/build-log/ARKLIGHT-COMPATIBILITY-LOG.md`](./docs/build-log/ARKLIGHT-COMPATIBILITY-LOG.md)
for the full history and this latest pass's details.

```bash
git clone https://github.com/ARKlight-Ecosystem/ARKlight-Alpha.git
cd ARKlight-Alpha
ARKLIGHT_ACCEPT_LICENSE=1 pip install -e .   # read LICENSE first
```

`alpha` gates both the editable install and the `arklight` CLI itself on
license acceptance (GPLv3 plus attribution terms -- read `LICENSE` in
that repo before setting the env var in your own fork).

## What's in this repo

```
content/                   Frozen dataset AND per-page copy, split by
                            concern -- sources.py (citations), theme.py,
                            type_checking.py, routes.py, and one module
                            per page's content. Single source of truth;
                            pages/* and generate_assets.py import from
                            here.
content/markdown-demo.md   One page authored as plain Markdown instead
                            of Python -- see "Markdown authoring demo"
                            below.
pages/                     The actual ARKlight site: eleven Python
                            pages (home, adoption, architecture,
                            bundle_size, changelog, faq,
                            getting_started, methodology, playground,
                            type_checking, verdict), using Table/Meter/
                            Picture/Details and friends from ARKlight's
                            component vocabulary.
components/                Shared, hand-written presentational helpers
                            reused across pages -- cards.py, layout.py,
                            meters.py, tables.py.
services/                  styles.py, theming.py.
site.py                    Thin entry point: wires pages/ and
                            components/ together into one Site().
generate_assets.py         One-off matplotlib script. Not part of
                            ARKlight -- ARKlight never touches
                            matplotlib directly, it only ever sees the
                            finished PNGs this script drops into
                            assets/.
docs/build-log/            History of how this site got here -- see
                            its own README.
ARK/                       Build output. Gitignored, not committed --
                            regenerated fresh by `arklight build`
                            every time (see "Building it yourself").
```

## Design & interaction

Beyond the twelve content pages, the site carries a small layer of
sitewide interaction, built entirely on ARKlight's `State`/`Bind`/
`Computed`/`Show` vocabulary -- no hand-written JavaScript anywhere in
it:

- **Dark / light / system theme**, picked explicitly or following the
  OS (`prefers-color-scheme`), persisted across pages and reloads, and
  applied to every chart as well as the page chrome -- so a figure
  rendered for dark mode isn't just a dark page around a light PNG.
- **A responsive header** that collapses into a wrapping nav on narrow
  viewports instead of a horizontal scrollbar.
- **Scroll-reveal** on every card grid (home, `/architecture`,
  `/playground`) -- cards fade and slide in on first entering the
  viewport, skipped entirely for visitors with `prefers-reduced-motion`
  set.

None of this was free of friction: the theme system in particular ran
into several real limits in ARKlight's current vocabulary --
[`docs/build-log/PAIN-POINTS.md`](./docs/build-log/PAIN-POINTS.md) has
the specifics, including one known, unresolved issue (a brief
flash of the wrong theme on first paint for light-OS visitors, with no
pre-paint hook currently available to prevent it). `/playground` (below)
is the fuller, dedicated tour of ARKlight's reactive-core vdom beyond
what this sitewide layer exercises. Separately,
[`docs/build-log/REACT-SVELTE-SEAMS.md`](./docs/build-log/REACT-SVELTE-SEAMS.md)
documents three places where building this interaction layer surfaced a
real gap between ARKlight's closed vocabulary and what React or Svelte
make trivial -- a derivation's extra arguments always being compile-time
literals, `Repeat` keying by scalar value rather than per-field record
access, and a component instance's identity being fixed at compile
time rather than assigned per runtime list item.

## Building it yourself

```bash
python generate_assets.py                 # needs matplotlib
ARKLIGHT_ACCEPT_LICENSE=1 arklight build site.py -o ARK --verbose
```

That's the whole pipeline -- chart generation, then compile. There's no
wrapper script; both commands are safe to run by hand or from CI exactly
as shown.

## Markdown authoring demo

`alpha` also supports a Markdown-as-content mode: drop a `.md` file
under `content/`, add `# include <markdown.ARKlight>` to `site.py`'s
preamble, and ARKlight discovers, parses, and builds it through the same
pipeline as a hand-written Python page. [`content/markdown-demo.md`](./content/markdown-demo.md)
(built as `/markdown-demo`, linked from the site's own nav) is a small,
real demo of it -- headings, inline formatting, a fenced code block, a
table, and a cross-link, all from one Markdown file and zero Python.

**It's a genuinely useful feature, and also clearly not a mature one
yet** -- worth knowing going in, not discovered the hard way:

- **Markdown and Python pages don't share a layout.** A Markdown-
  discovered page gets a minimal nav/footer ARKlight synthesizes for it
  automatically; it has no hook into this project's own
  `components/layout.py`, so it looks visibly different from every
  other page on the site. Open `/markdown-demo` next to any other page
  to see it directly.
- **The two authoring modes don't know about each other at build time.**
  This project's own nav-consistency check in `site.py` (which normally
  catches a stale link between `content/routes.py` and `site.py`'s
  `@site.page(...)` decorators) has no way to see Markdown-discovered
  routes -- they're found later in the pipeline, after `site.py` is
  already imported. The check now has a small, hand-maintained
  carve-out (`_MARKDOWN_DISCOVERED_ROUTES` in `site.py`) for exactly
  this reason; it's a manual bridge, not a real integration.
- **The link is one-directional.** `content/routes.py` was edited by
  hand to add a nav entry pointing at `/markdown-demo`; the Markdown
  page's own synthesized nav only ever lists itself, so there's no
  automatic way for it to link back into the rest of the site's nav.

None of this is a defect in the feature as shipped -- it's exactly what
you'd expect from two features that were built and tested independently,
with the connective tissue between them (shared layout, shared route
bookkeeping) not yet part of either one's contract. Treat it as a
preview, not a finished authoring path, until that seam gets its own
design pass upstream.

**Three more build-time test fixtures**, added to exercise the rest of
the parser's construct table and the local-reference rewriting rules
`content/markdown-demo.md` alone didn't reach -- not reader-facing
prose, each file says so in its own header:

- [`content/markdown-style-guide.md`](./content/markdown-style-guide.md)
  (`/markdown-style-guide`) -- every remaining construct (lists,
  blockquote, image, horizontal rule) plus a relative `.md` cross-link
  to `markdown-demo.md` and a `../assets/...`-spelled local image, both
  confirmed in a real build to rewrite to `markdown-demo.html` and
  `assets/arklight-logo.png` respectively.
- [`content/markdown-draft-check.md`](./content/markdown-draft-check.md)
  -- `draft: true`, intentionally not in `content/routes.py` or
  `_MARKDOWN_DISCOVERED_ROUTES`: confirms a draft page gets no route
  and produces no output file at all.
- [`content/notes/nested-route-check.md`](./content/notes/nested-route-check.md)
  (`/notes/nested-route-check`) -- no `route:` override, to confirm a
  nested `content/` path still derives the right route, and that a
  `.md` cross-link still resolves correctly one directory level down.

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
  [`docs/build-log/REACT-SVELTE-SEAMS.md`](./docs/build-log/REACT-SVELTE-SEAMS.md),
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

## Deploying to Cloudflare Workers

This repo includes `wrangler.jsonc`, pointed at `./ARK` as static
assets -- no Worker script needed, this is a pure static site.

```bash
# 1. Build first (produces ./ARK)
python generate_assets.py
ARKLIGHT_ACCEPT_LICENSE=1 arklight build site.py -o ARK

# 2. Install Wrangler if you don't have it, then deploy
npx wrangler deploy
```

### Automated deploys (`.github/workflows/deploy.yml`)

Pushing to `main` clones `ARKlight-Alpha` fresh, installs it, runs both
build steps directly, and deploys via `cloudflare/wrangler-action@v3`.
Two repo secrets are required (GitHub -> Settings -> Secrets and
variables -> Actions):

- `CLOUDFLARE_API_TOKEN` -- Cloudflare dashboard -> My Profile -> API
  Tokens -> "Edit Cloudflare Workers" template.
- `CLOUDFLARE_ACCOUNT_ID` -- Cloudflare dashboard sidebar, Workers &
  Pages overview.

The workflow deliberately does not `pip install arklight` from PyPI --
see "Which ARKlight this needs" above for why this repo pins to a fresh
`ARKlight-Alpha` clone instead.

### Deploying via the Cloudflare dashboard (git-connected, no local Wrangler needed)

An alternative to the CLI/`deploy.yml` path above: Cloudflare's dashboard
can connect directly to this GitHub repo and rebuild/redeploy on every
push, with no Actions workflow or local `wrangler` install required.

1. Cloudflare dashboard -> **Workers & Pages** -> **Ship something new**
   -> **Continue with GitHub** -> select this repo.
2. **Build command**:
   ```
   git clone https://github.com/ARKlight-Ecosystem/ARKlight-Alpha.git /tmp/ARKlight-Alpha && ARKLIGHT_ACCEPT_LICENSE=1 pip install -e /tmp/ARKlight-Alpha && pip install matplotlib && python generate_assets.py && arklight build site.py -o ARK
   ```
   (Cloudflare's Workers Builds image preinstalls Python/pip, so this
   runs with no extra setup.)
3. **Deploy command**: `npx wrangler deploy` (default -- matches
   `wrangler.jsonc` above).
4. **Root directory**: leave as the repo root (`wrangler.jsonc` lives
   there).
5. No environment variables/secrets needed for this path -- the
   dashboard's own GitHub connection handles auth, unlike the
   `deploy.yml` path above, which needs the two repo secrets.
6. Confirm **Settings -> Builds -> Production branch** matches the
   branch you actually push to (`main`).

## The constraint that shapes the whole site

ARKlight has no live charting library and never will -- accepting
arbitrary JS/HTML is a permanent non-goal, not a current gap. So "data
visualization" here comes from exactly two places ARKlight actually
supports: pre-rendered matplotlib PNGs (the bar and pie charts, dropped
into `assets/` and embedded with `Picture`/`Image`), and native zero-JS
widgets ARKlight already has schema support for (`Meter`/`Progress`,
used for the KPI strip). Both are deliberate -- the site itself
demonstrates ARKlight's real ceiling rather than just describing it.
The same constraint is restated directly on the site's own Methodology
page (`content/sources.py`, `pages/methodology.py`).

## Notes from building this

Some honest, specific observations from actually building a multi-page
site in ARKlight, worth keeping alongside the code:

**What worked well:**
- Staying in Python the entire time, start to finish -- the data
  (`content/`), the chart generation (`generate_assets.py`), and the
  page structure (`pages/`, wired together by `site.py`) all share the
  same syntax and mental model. No JSX context-switch, no `.vue` file
  sections, no bundler config.
- ARKlight's validation is genuinely useful, not just strict. Nesting
  something invalid inside a text-only component fails the build with
  an exact node path, before any file is written -- rather than a
  broken render that has to be debugged visually after the fact.
- The schema (`arklight/ir/schema.py`) is small enough to read once and
  then know, with certainty, every component's required props and
  nesting rules for the rest of the build.

**What had a real cost:**
- The chart workaround (matplotlib PNGs, generated offline, then wired
  in as static images) is a genuine two-step process, not a stylistic
  choice -- there's no inline, live `<BarChart data={...}>` equivalent,
  and there won't be, per ARKlight's own non-goals.
- Hit one non-obvious bug specific to ARKlight's two-phase execution
  model: `from data import X` inside a page function behaved
  differently than the same import at module level, because the site
  file's top-level code and its page functions run in different
  compiler stages.
- The Markdown-authoring/Python-authoring seam (see above) -- workable,
  but visibly unfinished where the two features meet.

Net take: for a task like this one -- static pages, tables, and
pre-computed data, no live interactivity -- ARKlight's closed-vocabulary
ceiling was rarely a real constraint, except at the charts.

## Sources

The full source list -- Stack Overflow Developer Survey 2025, State of
JS 2025, js-framework-benchmark, and ARKlight's own repo docs --
lives in [`content/sources.py`](./content/sources.py). ARKlight's own
bundle-size figures were measured directly during this build, not
sourced from an article; the exact commands are documented on the
site's own Methodology page.
