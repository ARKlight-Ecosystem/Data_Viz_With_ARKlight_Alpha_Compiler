# include <stdlib.ARKlight>
from __future__ import annotations


from components.layout import page_shell
from content.faq import FAQ, FAQ_TAGS

# Category filter: State("active_tag", "all") + Action.set picks
# one literal tag at a time, and each entry's Show(Predicate.one_of(
# "active_tag", ("all", tag))) stays mounted whenever the current pick
# is "all" or that entry's own tag. Predicate.one_of only ever compares
# against a fixed list of literals (arklight.api.Predicate.one_of) --
# never another state's live value -- so this is the shape a filter
# takes here: one Show(...) per fixed tag, not a single dynamic
# "does this entry match whatever's typed" check. See
# docs/build-log/REACT-SVELTE-SEAMS.md, seam 1, for why a free-text
# search box over this same list isn't expressible the same way.

_TAG_LABELS = {
    "vocabulary": "Closed vocabulary",
    "design": "CSS & design",
    "tooling": "CLI & tooling",
    "build": "Build quirks",
    "playground": "Playground",
}


def _filter_button(label: str, tag: str):
    # `btn-compact`, not a new "pill" class -- services/styles.py
    # already retired that name for real Button(...) components once
    # the dub.link reference turned out to use a button radius, not a
    # pill, for its actual Button primitive. No active-state highlight
    # here on purpose, either: `Bind.when(state, cls)` only ever tests
    # a state's truthiness, not equality against one literal among
    # several -- the same one-class-one-boolean limit PAIN-POINTS.md's
    # item 4 already paid for once, with a persisted int plus five
    # Computed values, just to get a 3-way toggle highlighted. Six
    # tags' worth of that workaround for a cosmetic active state isn't
    # worth repeating; the filter itself (which tag is selected) is the
    # real, working interactivity here.
    return Button(label, on_click=Action.set("active_tag", tag), class_name="btn-compact")


def faq(theme: dict[str, str]):
    entries = [
        Show(
            Predicate.one_of("active_tag", ("all", tag)),
            Details(Summary(question), Text(answer), class_name="panel"),
        )
        for question, answer, tag in FAQ
    ]
    filters = Container(
        _filter_button("All", "all"),
        *[_filter_button(_TAG_LABELS[tag], tag) for tag in FAQ_TAGS],
        class_name="cluster",
    )
    return page_shell(
        Heading("FAQ"),
        Text(
            "Nothing new invented for this page -- every answer below "
            "is repackaged from this project's own README or existing "
            "copy elsewhere on this site, as a zero-JS Details/Summary "
            "accordion. Filtering by category below is real State/"
            "Action/Show interactivity, same as /playground.",
        ),
        filters,
        Container(*entries, class_name="stack"),
        title="FAQ",
        description="Answers to the honest edge cases found while building this site -- no live charts, @media gated as experimental, and why PyPI's release isn't enough.",
        theme=theme,
        state=[State("active_tag", "all")],
    )
