# include <stdlib.ARKlight>
from __future__ import annotations

from components.charts import themed_chart

from components.cards import CARD_REVEAL, card_class, card_grid
from components.layout import page_shell
from components.tables import data_table
from content.features import FEATURES, OUTPUT_MODEL_CARDS


def _output_model_cards():
    # Bento grid: one card per category's closest relative, ARKlight's
    # own card as the "hero" -- not because it wins a shared scorecard,
    # but because it's the one card that doesn't belong to any of the
    # other four rows' category in the first place (arklight-alpha's
    # WHAT-ARKLIGHT-IS.md, Section 5).
    return card_grid(*[
        Container(
            Heading(name, level=3),
            Text(desc, class_name="muted"),
            class_name=card_class(is_hero=hero),
            on_reveal=CARD_REVEAL,
        )
        for name, _summary, desc, hero in OUTPUT_MODEL_CARDS
    ])


def _feature_table():
    rows = [
        TableRow(
            TableCell(Strong(category)),
            TableCell(closest_relative),
            TableCell(real_difference),
        )
        for category, closest_relative, real_difference in FEATURES
    ]
    return data_table(["Category", "Closest relative", "The real difference"], rows)


def architecture(theme: dict[str, str]):
    return page_shell(
        Heading("Where ARKlight Sits Against the Rest of the Field"),
        Text(
            "ARKlight's authoring ideas come from frontend-framework "
            "lineage; its compiled output is static-site-generator-shaped. "
            "That combination isn't a recognized category of its own, so "
            "rather than force a six-column bake-off against tools it "
            "isn't actually a peer of, this page compares it against the "
            "nearest relative on each axis it touches -- the same shape "
            "arklight-alpha's own docs use to place it.",
        ),
        Heading("Closest relative per category", level=2),
        _output_model_cards(),
        Heading("Full comparison", level=2),
        _feature_table(),
        Heading("ARKlight's own pipeline", level=2),
        Text(
            "Python Source -> Python AST (static discovery) -> ARK AST "
            "(executed) -> Normalization -> Validation -> Website IR -> "
            "HTML/CSS/JS backends -> static files. No step in this chain "
            "runs in the browser.",
        ),
        themed_chart(
            "pipeline-diagram",
            alt="Diagram of ARKlight's compiler pipeline from Python source to static files",
        ),
        title="Where ARKlight Sits Against the Rest of the Field",
        description="ARKlight compared against its closest relative in each category it touches, not a head-to-head bake-off against peers it doesn't have yet.",
        theme=theme,
    )
