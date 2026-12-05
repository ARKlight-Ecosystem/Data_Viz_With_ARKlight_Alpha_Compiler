# include <stdlib.ARKlight>
from __future__ import annotations


def themed_chart(name: str, alt: str):
    """
    A chart PNG that follows the page's dark/light switch.

    ARKlight has no charting library, so each chart is a baked PNG
    (generate_assets.py). A PNG can't recolor itself, so both variants
    are rendered and `Show(...)` keeps the one matching the `is_light`
    computed that `components/layout.py`'s `theme_state()` declares on
    every page. Server-rendered state is dark, so with JS disabled (or
    before the runtime runs) the dark variant shows.
    """
    return Container(
        Show(
            Predicate.falsy("is_light"),
            Image(src=f"assets/{name}-dark.png", alt=alt, class_name="chart"),
        ),
        Show(
            Predicate.truthy("is_light"),
            Image(src=f"assets/{name}-light.png", alt=alt, class_name="chart"),
        ),
    )
