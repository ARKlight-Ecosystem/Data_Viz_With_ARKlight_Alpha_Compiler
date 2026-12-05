# include <stdlib.ARKlight>
from __future__ import annotations


from components.cards import CARD_REVEAL, card_class, card_grid
from components.layout import page_shell
from components.meters import kpi_card


def home(theme: dict[str, str]):
    kpis = Container(
        kpi_card("1.0 KB", "ARKlight, static page -- just nav highlighting and click dispatch", "ARKlight static", 1.02, 0, 50),
        kpi_card("10 KB", "ARKlight, a page using State/Bind/Action", "ARKlight stateful", 9.96, 0, 50),
        kpi_card("42-48 KB", "React + ReactDOM baseline, before app code", "React baseline", 45, 0, 50),
        class_name="switcher",
    )
    return page_shell(
        Container(
            Text("Python in · static files out", class_name="eyebrow"),
            Heading("ARKlight vs. traditional frontend frameworks", class_name="hero-title"),
            Text(
                "Python compiles to plain static HTML on one side. Runtime "
                "JavaScript frameworks -- React, Vue, Svelte, Angular -- on "
                "the other. Real, sourced numbers, including bundle sizes "
                "ARKlight measured on itself.",
                class_name="lead",
            ),
            Container(
                Link("Read the verdict", href="/verdict", class_name="cta"),
                Link("See the numbers", href="/bundle-size", class_name="cta-ghost"),
                class_name="cluster",
            ),
            class_name="hero",
        ),
        Heading("At a glance", level=2),
        kpis,
        Heading("Where to go from here", level=2),
        # Bento grid: six cards in an auto-fit .grid, one "hero" card
        # (the verdict -- the actual answer most visitors want) spans
        # two tracks via card_class(is_hero=True). `.grid`'s own
        # auto-fit/minmax sizing means this degrades safely on a
        # narrow viewport (a 1-column grid just clamps the span to
        # what exists) with no @media query, consistent with
        # ARKlight's intrinsic-only responsive model.
        card_grid(
            Link("Bundle Size & Performance", href="/bundle-size", class_name=card_class(), on_reveal=CARD_REVEAL),
            Link("Market Share & Developer Sentiment", href="/adoption", class_name=card_class(), on_reveal=CARD_REVEAL),
            Link("Where ARKlight Sits Against the Field", href="/architecture", class_name=card_class(), on_reveal=CARD_REVEAL),
            Link("Try It -- Live State/Bind/Action Demo", href="/playground", class_name=card_class(), on_reveal=CARD_REVEAL),
            Link("Methodology & Sources", href="/methodology", class_name=card_class(), on_reveal=CARD_REVEAL),
            Link("The Honest Verdict -- who should (and shouldn't) use ARKlight", href="/verdict", class_name=card_class(is_hero=True), on_reveal=CARD_REVEAL),
        ),
        title="ARKlight vs. Traditional Frontend Frameworks",
        description="A sourced comparison of ARKlight against React, Vue, Svelte, and Angular.",
        theme=theme,
    )
