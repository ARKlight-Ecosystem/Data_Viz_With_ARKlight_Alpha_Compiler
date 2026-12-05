# include <stdlib.ARKlight>
from __future__ import annotations


from components.layout import page_shell


def verdict(theme: dict[str, str]):
    return page_shell(
        Heading("The Honest Verdict"),
        Text(
            "ARKlight and React/Vue/Svelte/Angular are not really "
            "competing for the same job. One question below decides "
            "which category actually applies to you.",
        ),
        Text(
            "This isn't a fringe position in 2026: 'not every project "
            "needs a full SPA architecture' is the exact argument "
            "behind this year's real Python+HTMX discourse (HTMX "
            "itself: widely described as the most admired frontend "
            "tool of the last two years, used by roughly 3% of "
            "developers -- high satisfaction in a small niche, not "
            "broad adoption). ARKlight's actual niche is narrower "
            "still than HTMX's: HTMX ships a server-rendered app with "
            "a live backend behind it; ARKlight's output is fully "
            "static, with no server at all once it's built. Worth "
            "knowing which of the two problems you actually have "
            "before reading either as a React substitute.",
            class_name="muted",
        ),
        Details(
            Summary("Do you need client-side interactivity beyond clicks toggling things?"),
            Text(
                "If yes -- forms with live validation, drag-and-drop, "
                "real-time dashboards -- a traditional framework is the "
                "right tool. ARKlight's JS is a closed, named vocabulary "
                "by design, not a smaller version of a full runtime.",
            ),
            class_name="panel",
        ),
        Details(
            Summary("Is your team already fluent in JS/TS and an existing framework?"),
            Text(
                "If yes, switching costs likely outweigh ARKlight's "
                "benefits today -- it's a young, single-maintainer "
                "project without React/Vue/Svelte's ecosystem.",
            ),
            class_name="panel",
        ),
        Details(
            Summary("Do you write Python, need a handful of static pages, and want zero npm toolchain?"),
            Text(
                "This is ARKlight's actual sweet spot: docs stubs, "
                "internal tools, a landing page templated out of a "
                "script, teaching contexts. Genuinely pleasant there.",
            ),
            class_name="panel",
        ),
        title="The Honest Verdict",
        description="Who should actually use ARKlight, and who shouldn't -- a direct recommendation.",
        theme=theme,
    )
