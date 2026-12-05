# QA notes -- redesign review pass

Findings from reviewing the site after the dub.link-inspired redesign,
kept here (not folded silently into the code comments) so they're easy
to scan in one place later. Each one was reproduced, not just
suspected.

## 1. Nav pill showed a visible scrollbar in Chrome/Safari (fixed)

`services/styles.py`'s `.nav` rule relied on `scrollbar-width: none`
to hide the scrollbar once its 11 links overflowed the row. That
property is Firefox-only -- Chrome and Safari (WebKit/Blink) need
`::-webkit-scrollbar { display: none }` instead, which isn't in
ARKlight's closed pseudo-element vocabulary
(`arklight/backend/css/selectors.py`'s `PSEUDO_ELEMENTS`:
`before/after/placeholder/selection/marker/first-line/first-letter`
only -- confirmed by trying it, the build rejected it outright with
"has a malformed pseudo-element").

Reproduced with a rendered screenshot of `index.html` at 1440px --
the bar was visible well above any mobile width, so it wasn't just a
narrow-viewport edge case.

**Fix:** let the nav wrap onto a second row (`flex-wrap: wrap`)
instead of forcing a horizontal scroll (`overflow-x: auto`). Intrinsic,
no `@media`, and removes the need to hide a scrollbar on any browser.
Screenshotted again after the change to confirm.

## 2. Liquid-glass surfaces were never actually checked against the
   reference they cited by name

`content/theme.py` and `services/styles.py` described the card/nav/
hero surfaces as "brand-matched... dub.link and peers" and built them
as translucent, blurred glass (`rgba(255,255,255,0.045)` backgrounds +
`backdrop-filter: blur(18px) saturate(140%)`). `dub.link` itself
hadn't actually been cloned yet at that point -- once it was, its own
design system (`packages/tailwind-config/themes.css`'s `.dark` scale)
turned out to be flat, opaque neutral panels with no blur anywhere;
the only non-solid technique it uses is a static/animated gradient
wash behind the page (its Tailwind config's own "aurora" keyframes),
which this site's `bg_gradient` token already does without borrowing
anything new.

**Fix:** replaced every `glass_*` token and the `glass` CSS mixin with
solid-surface equivalents (`surface`/`surface_hover`/`surface_border`),
values taken directly from `dub.link`'s own dark-mode neutral scale
rather than invented. Renamed the `.glass` utility class (used by the
verdict page's `<details>` boxes and the FAQ accordion) to `.panel` so
nothing in the codebase still implies a blur effect that no longer
exists. No visual regression expected beyond the intended removal of
blur/translucency -- rebuilt and confirmed the build still passes
cleanly (`arklight build --debug`, full asset/link check).

## Not a bug, left as-is

- `components/tables.py`'s table wrapper and `services/theming.py`'s
  module docstring both still said "frosted"/"glass surfaces" in
  prose after the code itself changed -- cosmetic doc drift, not a
  functional issue, but fixed alongside the above while in the area.
- The footer's link row (`site-footer-inner`) renders with no visible
  gap between links under `wkhtmltoimage` (the QtWebKit-based renderer
  used for local screenshot QA here) despite `gap: 0.4rem 1.25rem`
  being set. Flexbox `gap` is well-supported in current Chrome/
  Firefox/Safari; QtWebKit's engine predates that support. Not
  reproduced as an issue in a real, current browser -- noted here only
  so it isn't mistaken for a real site bug if someone else hits the
  same rendering artifact while screenshotting with an old WebKit
  tool.

## 3. Dark/light mode: the first design didn't work when actually run

The WIP patch bound the theme class straight onto `Page(...)`, reasoned
from `tag_map.py`/`attrs.py`. Built and tested in Chromium it did nothing:
`localStorage` updated, `body.className` stayed empty. `page_render.py`
only emits state attributes on `<body>` and discards `Page`'s
`bind_class`/`class_name`. **Fix:** bind `theme-light` on a wrapper inside
`<body>` (`Container(class_name="theme-root", bind_class=...)`) and key the
palette swap off `body:has(.theme-light)`. Verified: Light/Dark/Auto each
resolve correctly under both a dark and a light OS, and the choice carries
to other pages.

## 4. Persisted theme was per-page; now sitewide

Plain `State(..., persist=True)` keys storage by page path. alpha's
`scope="global"` drops the path (`localStorage["ark:global:theme_pick"]`).
Verified a Light pick on `/` is still Light on `/bundle-size.html`.

## 5. Charts ignored the theme

The committed chart PNGs were stale (white background, old 0.5 KB / 6.0 KB
figures vs. the table's 1.02 / 9.96 KB) and a baked PNG can't follow a
palette switch anyway. `generate_assets.py` now renders `-dark`/`-light`
variants; `components/charts.py`'s `themed_chart()` shows the one matching
`is_light` with `Show(...)`.

## 6. Layout bugs found while testing at 390px

* `bento-hero` used `grid-column: span 2`, forcing a second implicit column
  on a one-column grid (470px wide at a 390px viewport). Now `1 / -1`.
* The header row was `nowrap`; adding the theme switch pushed the CTA out
  (498px). Now wraps.
* The sticky header was transparent behind the brand/CTA, so content showed
  through while scrolling. Now a solid surface.
* Twelve nav links wrapped to 2-3 rows (sticky header up to 171px tall).
  Six stay visible, the rest are in a native `<details>` "More" menu
  (header 69px on desktop). The menu is left-anchored; right-anchored it ran
  off the left edge on a phone.
* `assets/arklight-logo.png` was generated by `generate_assets.py` but never
  committed, so a fresh clone failed the asset check.

## 7. Known limitation: first-paint flash

State is server-rendered with `is_light = false`, so a light-OS visitor sees
the dark palette until the runtime runs. Measured by delaying `arklight.js`
1.5s: `--ark-surface` stayed `#171717` before, `#fafafa` after. A CSS-only
default isn't expressible: `style_selector` rejects `@media` keys and
`site.media_query` only targets a `.class`, so it can't set variables on
`body`. See PAIN-POINTS.md.

## Code blocks stay dark in light mode

`code_bg`/`code_fg` are deliberately read from `THEME` in both modes (dark
code on a light page is the common docs convention and avoids a third
variant of every highlighted block).

## Site(...) options don't repaint

`bg`, `font`, `max_width` and `button_text` are `Site(...)` kwargs, read
once at build time; there is no second `Site(...)` call a runtime switch
could feed. The page gradient and every surface are CSS variables instead,
so they do switch. `Site(bg=...)` stays the dark value, which is only
visible as overscroll/canvas behind the gradient.
