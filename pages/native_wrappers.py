# include <stdlib.ARKlight>
from __future__ import annotations

from components.layout import page_shell
from components.tables import data_table
from content.native_wrappers import NATIVE_WRAPPERS_INTRO, WRAPPERS

# Same status-badge vocabulary changelog.py already uses -- reused, not
# reinvented, so "IN PROGRESS" reads identically everywhere on the site.
_STATUS_CLASS = {
    "DONE": "status-done",
    "PLANNED": "status-planned",
    "IN PROGRESS": "status-in-progress",
}


def _result_cell(confirmed: bool):
    # content/native_wrappers.py's own rule: confirmed means this exact
    # command was run against this repo's build output during a real
    # pass, not documented-but-unexercised upstream behavior.
    label = "Confirmed" if confirmed else "Not confirmed here"
    return TableCell(label, class_name="status-done" if confirmed else "status-planned")


def _steps_table(steps):
    rows = [
        TableRow(
            TableCell(Strong(title)),
            TableCell(Pre(Code(command))),
            TableCell(note),
            _result_cell(confirmed),
        )
        for title, command, note, confirmed in steps
    ]
    return data_table(["Step", "Command", "Note", "Result"], rows)


def _wrapper_card(wrapper: dict):
    # wrapper["status"] is "IN PROGRESS -- scaffold confirmed, ..." --
    # only the leading word matches _STATUS_CLASS, the rest is the
    # human-readable detail that stays in the text itself.
    status_key = wrapper["status"].split(" -- ", 1)[0].strip()
    return Container(
        Heading(wrapper["name"], level=2),
        Text(wrapper["status"], class_name=_STATUS_CLASS.get(status_key, "")),
        Text(wrapper["summary"]),
        _steps_table(wrapper["steps"]),
        Heading("Caveats", level=3),
        List(*[Item(c) for c in wrapper["caveats"]]),
        class_name="card",
    )


def native_wrappers(theme: dict[str, str]):
    return page_shell(
        Heading("Native Wrappers"),
        Text(NATIVE_WRAPPERS_INTRO, class_name="lead"),
        Container(*[_wrapper_card(w) for w in WRAPPERS], class_name="stack"),
        Text(
            "Full investigation notes -- exact environment, every "
            "command's raw output -- are in "
            "docs/build-log/NATIVE-WRAPPERS-LOG.md.",
            class_name="muted",
        ),
        title="Native Wrappers",
        description=(
            "ARKlight alpha's in-progress Android and Linux desktop "
            "packaging backends, run for real against this site's own "
            "build output -- what's confirmed and what isn't."
        ),
        theme=theme,
    )
