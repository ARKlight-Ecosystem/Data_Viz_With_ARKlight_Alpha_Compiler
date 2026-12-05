"""
Maps content.theme.THEME onto ARKlight's own `Site(...)` options.

Only the four values ARKlight exposes as `Site` keyword arguments live
here (page color, font, content width, button text color). Everything
else -- accent, ink, borders, panel surfaces, the page gradient -- is
CSS and goes through services/styles.py.

Earlier revisions of this site had to wrap every page in a themed
`Container` with negative margins to repaint the background, because
nothing could reach `body` or `:root`. `Site.style_selector(...)` can,
so that wrapper (and the layout arithmetic it needed) is gone.

`content.theme.LIGHT_THEME` is the site's one runtime-switchable
alternate palette (dark/light mode). It never reaches `site_options()`
below: `Site(...)` is called exactly once, at build time, before any
page renders, so there is no second call this function could feed a
light variant into. Instead, `services/styles.py`'s
`register_site_styles(site, theme, light_theme)` turns both dicts into
CSS custom properties -- `theme`'s at `:root`, `light_theme`'s as a
`body:has(.theme-light)` override. The shipped runtime toggles that
class on a wrapper element via `Bind.when(...)` on the `is_light`
computed (`components/layout.py`'s `theme_state()`/`page_shell()`;
`Page(...)` itself can't carry the class) -- so the switch happens
entirely in CSS, with no second `Site(...)` options dict ever involved.
See `docs/build-log/QA-NOTES.md`, "Site(...) options don't repaint",
for the fuller write-up of that limitation and why it doesn't apply to
the dark/light switch itself.
"""

from __future__ import annotations

from site_config import AUTHOR, BASE_URL, SITE_EXTRA_OPTIONS


def site_options(theme: dict[str, str]) -> dict[str, str]:
    """Keyword arguments for `Site(...)`.

    Only `bg`/`font_family`/`max_width` are theme colors, read from
    `content.theme.THEME`. `site_config.SITE_EXTRA_OPTIONS` carries
    every other non-color `Site(...)` decision (`button_text`,
    `grid_min`, `stack_space`) -- see that module's docstring for why
    those moved out of here instead of staying as literals.

    `author`/`base_url` are read by `arklight.backend.seo.SEOBackend`
    (always-on: robots.txt + a default og-image.svg are written either
    way) -- `author` adds a sitewide `<meta name="author">` and the
    og-image byline; `base_url`, while unset (see site_config.py), means
    sitemap.xml stays un-generated rather than built from a guessed
    origin.
    """
    return {
        "bg": theme["bg"],
        "font_family": theme["font"],
        "max_width": theme["max_width"],
        **SITE_EXTRA_OPTIONS,
        "author": AUTHOR,
        "base_url": BASE_URL,
    }
