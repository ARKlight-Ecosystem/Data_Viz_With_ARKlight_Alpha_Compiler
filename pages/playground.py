# include <stdlib.ARKlight>
from __future__ import annotations


from components.cards import CARD_REVEAL, card_class, card_grid
from components.layout import page_shell
from content.playground import PLAYGROUND_CARDS, TASK_SEED

# `Predicate`/`Show`/`Computed`/`Derive` come from the `# include
# <stdlib.ARKlight>` preamble above, same as every other name on this
# page -- see pages/bundle_size.py's note on the same point. All of
# them are page-level here (`_task_list()` below), which is the fully
# supported path; component-owned state does not support them (see
# Counter()'s own docstring further down).

# --------------------------------------------------------------------
# v0.060 "User-defined, reusable components" (shipped in full as of
# alpha v0.062 -- see docs/Foundational/USER-DEFINED-COMPONENTS.md)
# replaces the old hand-wired approach below: previously every
# expand/collapse card needed its own State(f"show_detail_{key}", ...)
# declared up at page_shell's state= param, plumbed through a `key`
# string threaded from content/playground.py just to keep each card's
# name collision-free. component(state={...}) does that hoisting
# itself now -- every FrameworkCard(...) call site gets its own
# independent, instance-scoped "open" value with zero manual plumbing,
# confirmed directly against the Stage 4 implementation (each instance
# is namespaced onto the page under a unique key at expansion time,
# before Validation ever runs).
# --------------------------------------------------------------------


@component(
    props={
        "name": Prop(),
        "summary": Prop(),
        "detail": Prop(),
        "is_hero": Prop(default=False),
    },
    state={"open": False},
)
def FrameworkCard(name=None, summary=None, detail=None, is_hero=False):
    return Container(
        Heading(name, level=3),
        Text(summary, class_name="muted"),
        Button("Toggle details", on_click=Action.toggle_bool("open"), class_name="btn-compact"),
        Container(
            Text(detail),
            class_name="playground-panel",
            bind_class=Bind.when("open", "playground-panel-open"),
        ),
        class_name=card_class(is_hero=is_hero),
        on_reveal=CARD_REVEAL,
    )


@component(
    props={"label": Prop(default="Live counter"), "start": Prop(default=0)},
    state={"count": 0, "milestone": 5},
)
def Counter(label="Live counter", start=0):
    """
    Two independent `Counter()` instances appear on this page (see
    playground() below) specifically to demonstrate what "instance-
    scoped" component state actually means in practice: each one owns
    its own "count"/"milestone" pair, so clicking one's buttons never
    touches the other's readout -- verified directly against a build
    with two instances side by side, not assumed from the docs alone.

    `milestone` is declared but deliberately unused by any Show(...)
    here -- tried first, and reverted after an actual build error:
    `_rewrite_component_state_refs` (arklight/ir/components.py, v0.060
    Stage 4) only retargets `Bind(...)`/`Action.*(...)`/`bind_class=`/
    `bind_value=` references onto a component instance's namespaced
    state key -- exactly the four kinds
    docs/Foundational/USER-DEFINED-COMPONENTS.md's "Component-owned
    state" section lists as working, and no more. A `Show(Predicate.gt(
    "count", "milestone"))` inside this same render function fails the
    real build with "references state 'count', which isn't declared on
    this page" -- Show/Predicate against component-owned state isn't
    (yet) one of the rewritten reference kinds, confirmed by actually
    building it, not inferred from the docs' silence on the point. See
    pages/bundle_size.py for `Predicate.gt` used against page-level
    State(...) instead, where it's fully supported.
    """
    return Container(
        Heading(label, level=3),
        Heading(Bind("count"), level=2, class_name="kpi-value"),
        Container(
            Button("-1", on_click=Action.decrement("count"), class_name="btn-compact"),
            Button("Reset", on_click=Action.reset("count"), class_name="btn-compact"),
            Button("+1", on_click=Action.increment("count"), class_name="btn-compact"),
            class_name="cluster",
        ),
        class_name="card",
    )


def _task_list():
    """
    Page-level State/Computed/Show/Repeat, the fully-supported path
    Counter()'s own docstring says component-owned state can't reach
    (a Show(Predicate...)) against a component's own state fails the
    build; see pages/bundle_size.py's BudgetRow() for the same
    page-level-only finding). Covers four of the reactive-core vdom
    stages (docs/Foundational/DESIGN-NOTES.md, "Reactive-core vdom
    staging") at once:

    * Stage 4 (`Computed`/`Derive.count`) -- `task_count` below.
    * Stage 5 (`Watch`) -- clears the draft input after each add.
    * Stage 6 (`bind_value=Bind.model(...)`) -- the two-way-bound
      `Input` itself.
    * Stage 7 (`Repeat`/`Show`) -- the list re-renders through real
      add/remove diffing (the vendored `snabbdom` `patch()`, Stage 1),
      not a full-page re-render; `Show(Predicate.is_empty("tasks"))`
      covers the zero-items case.

    `tasks` holds plain strings, not `{text, done}` records -- `Repeat`
    is scoped to one scalar value per item, not per-field record
    access (docs/build-log/REACT-SVELTE-SEAMS.md, seam 2), so this is
    the shape the feature actually supports today, not a simplification
    for the demo's sake.
    """
    # Watch(...), like State(...)/Computed(...), may only be declared as
    # a direct child of Page(...) -- not nested inside a visual
    # Container -- so it travels in page_state below, not in the
    # returned node tree (confirmed against arklight/ir/validate.py's
    # `vdom-5` check, which raises exactly if it isn't).
    page_state = [
        State("tasks", list(TASK_SEED)),
        State("draft", ""),
        Computed("task_count", deps=("tasks",), derive=Derive.count("tasks")),
        Watch("tasks", then=Action.reset("draft")),
    ]

    return page_state, Container(
        Heading("Live task list", level=2),
        Text(
            "Type a task and press Add -- Watch(...) clears the box "
            "afterward, and Repeat(...) patches just the list, not the "
            "whole page. Remove any item independently.",
            class_name="muted",
        ),
        Container(
            Input(
                bind_value=Bind.model("draft"),
                placeholder="Add a task...",
                aria_label="New task",
                class_name="field",
            ),
            Button("Add", on_click=Action.append("tasks", Bind("draft")), class_name="btn-compact"),
            class_name="cluster",
        ),
        Text(Bind("task_count"), " task(s)", class_name="muted"),
        Show(
            Predicate.is_empty("tasks"),
            Text("No tasks yet -- add one above.", class_name="muted"),
        ),
        Repeat(
            "tasks",
            template=lambda: Container(
                Text(RepeatItem.value()),
                Button(
                    "Remove",
                    on_click=Action.remove("tasks", RepeatItem.index()),
                    class_name="btn-compact",
                ),
                class_name="cluster",
            ),
        ),
        class_name="card",
    )


def _rate_limited_actions():
    """
    Stage 3 (event modifiers) -- `.debounce(...)`/`.throttle(...)`/
    `.with_modifiers(...)` on an `ActionRef`, the one stage none of
    this page's other demos exercise. Click rapidly to see the
    difference: debounce only fires once input settles (good for "stop
    typing" triggers); throttle fires at most once per window
    regardless of click rate (good for rate-limiting something cheap
    but frequent, like this demo button). The third button's
    `with_modifiers("once")` makes it inert after its first click --
    deliberately, so this demo makes the behavior visible rather than
    looking broken: that's exactly what the modifier does.
    """
    page_state = [State("pulses", 0)]

    return page_state, Container(
        Heading("Rate-limited actions", level=2),
        Text(
            "Same Action.increment(\"pulses\")/Action.reset(\"pulses\"), "
            "three different dispatch-timing modifiers. Click fast to "
            "tell them apart.",
            class_name="muted",
        ),
        Heading(Bind("pulses"), level=2, class_name="kpi-value"),
        Container(
            Button(
                "+1 (debounced 400ms)",
                on_click=Action.increment("pulses").debounce(400),
                class_name="btn-compact",
            ),
            Button(
                "+1 (throttled 400ms)",
                on_click=Action.increment("pulses").throttle(400),
                class_name="btn-compact",
            ),
            Button(
                "Reset (fires once)",
                on_click=Action.reset("pulses").with_modifiers("once"),
                class_name="btn-compact",
            ),
            class_name="cluster",
        ),
        class_name="card",
    )


def playground(theme: dict[str, str]):
    cards = card_grid(*[FrameworkCard(name=name, summary=summary, detail=detail, is_hero=is_hero)
                         for _key, name, summary, detail, is_hero in PLAYGROUND_CARDS])
    task_state, task_list = _task_list()
    pulse_state, rate_limited_actions = _rate_limited_actions()

    return page_shell(
        Heading("Playground"),
        Text(
            "Everything on this page is real, compiled State/Bind/"
            "Action interactivity -- not a mockup. Each section below "
            "exercises a different piece of ARKlight's reactive-core "
            "vdom (docs/Foundational/DESIGN-NOTES.md's 8-stage staging): "
            "component-owned state and reactive class binding first, "
            "then page-level Computed/Watch/two-way-binding/Repeat, "
            "then event-dispatch modifiers. The one stage with no demo "
            "of its own here is state persistence (Stage 8) -- it's "
            "already running sitewide, in the theme switch in the "
            "header above.",
        ),
        Heading("Framework cards -- component state + reactive class binding", level=2),
        Text(
            "Every card is the SAME component (FrameworkCard, "
            "component(state=...)) called multiple times; each call "
            "gets its own independent \"open\" state, and its expanded "
            "panel is shown via bind_class=Bind.when(...) -- Stage 2 of "
            "the vdom staging, reactive class binding.",
            class_name="muted",
        ),
        cards,
        Heading("Counters -- independent instance-scoped state", level=2),
        Text(
            "Two calls to the same Counter(...) component. Watch how "
            "incrementing one never moves the other.",
            class_name="muted",
        ),
        Container(
            Counter(label="Counter A", start=0),
            Counter(label="Counter B", start=0),
            class_name="grid",
        ),
        task_list,
        rate_limited_actions,
        title="Playground",
        description="A live reactive-core vdom demo -- component state, Computed/Watch/Repeat, two-way binding, and event modifiers, running entirely on ARKlight's closed-vocabulary JS runtime.",
        theme=theme,
        state=[*task_state, *pulse_state],
    )
