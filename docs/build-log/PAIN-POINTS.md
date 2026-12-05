# Pain points: using ARKlight like a frontend framework (dark/light mode pass)

Written after adding sitewide dark/light/system theming, themed charts and
a responsive header to this site with ARKlight alpha 0.70.6. Every item was
hit while building or testing in headless Chromium, not inferred from docs.
Ordered by how much time it cost.

## What worked well

* `State(..., persist=True, scope="global")` gave a theme choice that
  carries between pages with no JavaScript written.
* `State(..., media="(prefers-color-scheme: light)")` made "follow the OS"
  a declaration, and it tracks live changes.
* `Computed` + `Derive.compare/multiply/max` expressed the "explicit pick
  or system" logic, and `Show(...)` swapped chart variants. Zero
  `script-extension`.
* Server-rendered initial state means the site is complete with JS off.

## 1. `Page(bind_class=..., class_name=...)` is silently dropped

`<body>` only receives state attributes (`page_render.py`). No error, no
warning at build time; the class just never appears. The previous patch
assumed it worked from reading `tag_map.py`. Cost: the whole first design.
**Workaround:** bind the class on a wrapper `Container` and select with
`body:has(.theme-light)`. **Ask:** either support `class_name`/`bind_class`
on `Page`, or fail the build when they are passed.

## 2. No way to affect first paint, so light-OS visitors see a dark flash

State is rendered with `is_light=False`; the runtime flips it after load.
Measured: with `arklight.js` delayed 1.5s the page stays dark, then
switches. The usual fixes are not expressible: `style_selector` rejects
`@media` keys ("needs a non-empty string value"), `site.media_query` only
accepts a `.class` selector so it can't set variables on `body`, and there
is no head-script or pre-paint class hook. **Ask:** an `@media`-capable
`style_selector`, or a first-paint `Site(theme_init=...)`.

## 3. Preference media queries are labelled "experimental / viewport"

`prefers-reduced-motion` and `prefers-color-scheme` aren't layout
breakpoints, but `site.media_query` prints a multi-line experimental banner
per call plus an end-of-build summary. Four reduced-motion rules produced
~30 lines of warnings. I dropped print rules to keep the output readable.
It is also per-class only, so reduced motion needs one call per class.
**Ask:** exempt `prefers-*` and `print` from the experimental gate, and add
a global "reduce motion" switch.

## 4. One class, one boolean, one action

`bind_class=Bind.when(state, cls)` takes a single class driven by a single
truthy state; `on_click` takes a single action. A three-way System/Light/
Dark control therefore needs: one persisted int, three constant states (so
`Derive.compare` has something to compare to), three `pick_is_*` computeds,
`system_and_os_light` (a boolean multiply), and `is_light` (a boolean max).
It works (verified in a browser) but is ten declarations for one switch.
**Ask:** `Bind.when` accepting a predicate/literal compare, and
`Action.set_many`/sequences.

## 5. State declarations aren't shareable between pages

`State`/`Computed` must be direct children of `Page(...)`, so every page
re-declares the theme block (`theme_state()` is spliced in by `page_shell`).
`scope="global"` shares the *value* through localStorage, not the
declaration, and navigation re-initialises state. Fine here (one shell
function) but it will not scale to a larger app.

## 6. `arklight search` doesn't cover everything the docs mention

`arklight search Bind.when` and `Predicate` return "No component named",
and `Action.toggle` suggests `toggle`. I read `arklight/api.py` instead
(`Bind.when` is attached as `Bind.when = _bind_when`). Also: it exits with
the license error unless `ARKLIGHT_ACCEPT_LICENSE=1`, even for read-only
searches.

## 7. Install friction: PyPI is behind what this site needs

`pip install arklight` gives 0.70.2, which can't parse
`# include <markdown.ARKlight>`. The site needs the alpha repo
(`pip install -e` with the license config-setting; 0.70.6 here). The error
("unrecognized include") doesn't say "your compiler is too old".

## 8. Base stylesheet leaks into new components

A `<details>` placed in the nav picked up ARKlight's bordered `details`
box and had to be reset with `allow_redefine=True`. Same family as `.nav`
and `.card` already needing it.

## 9. Not ARKlight, but worth recording

* `assets/arklight-logo.png` is generated but was never committed, so a
  fresh clone failed the asset check. Generated outputs need either
  committing or a documented pre-build step.
* The committed charts were stale against `content/` (old numbers, white
  background). A baked PNG can't follow a theme, so charts are rendered per
  mode; a real SVG chart path would let colors come from CSS variables.
* `grid-column: span 2` overflowed a one-column grid at 390px; `1 / -1` is
  the intrinsic fix. Only found by testing on a narrow viewport.

## 10. Process lesson

The earlier WIP patch was "reasoned from source" and was wrong in its core
assumption (#1). Headless Chromium is available in the sandbox
(`playwright`), and ten minutes of clicking buttons and reading
`getComputedStyle` found what the source reading missed. Build-verify
theming before calling it done.
