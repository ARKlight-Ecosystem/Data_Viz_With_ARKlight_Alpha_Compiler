"""
Maps content.theme.THEME onto ARKlight's own `Site(...)` options.

Only the four values ARKlight exposes as `Site` keyword arguments live
here (page color, font, content width, button text color). Everything
else -- accent, ink, borders, glass surfaces, the page gradient -- is
CSS and goes through services/styles.py.

Earlier revisions of this site had to wrap every page in a themed
`Container` with negative margins to repaint the background, because
nothing could reach `body` or `:root`. `Site.style_selector(...)` can,
so that wrapper (and the layout arithmetic it needed) is gone.
"""

from __future__ import annotations


def site_options(theme: dict[str, str]) -> dict[str, str]:
    """Keyword arguments for `Site(...)`."""
    return {
        "bg": theme["bg"],
        "font_family": theme["font"],
        "max_width": theme["max_width"],
        "button_text": "#ffffff",
        "grid_min": "15rem",
        "stack_space": "1.1rem",
    }
