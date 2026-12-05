# include <stdlib.ARKlight>
from __future__ import annotations


from components.layout import page_shell
from components.tables import data_table
from content.changelog import CHANGELOG_MILESTONES, CHANGELOG_VERIFIED_AT

# Page-local presentation mapping (not a service -- used only here,
# nothing cross-cutting about it).
_STATUS_CLASS = {
    "DONE": "status-done",
    "PLANNED": "status-planned",
    "IN PROGRESS": "status-in-progress",
}


def changelog(theme: dict[str, str]):
    rows = [
        TableRow(
            TableCell(Code(version)),
            TableCell(what),
            TableCell(status, class_name=_STATUS_CLASS.get(status, "")),
        )
        for version, what, status in CHANGELOG_MILESTONES
    ]
    done_count = sum(1 for *_, status in CHANGELOG_MILESTONES if status == "DONE")

    return page_shell(
        Heading("Changelog"),
        Text(
            f"ARKlight's milestone roadmap, as of version {CHANGELOG_VERIFIED_AT}: "
            f"{done_count} of {len(CHANGELOG_MILESTONES)} rows shipped. "
            "Condensed from docs/Foundational/ARCHITECTURE.md in the "
            "ARKlight-Alpha repository, which stays the canonical copy.",
            class_name="lead",
        ),
        data_table(["Version", "What", "Status"], rows),
        Text(
            "ARKlight is pre-1.0. Rows marked IN PROGRESS or PLANNED are "
            "intentions, not promises, and the compiler's own warnings "
            "say so at build time.",
            class_name="muted",
        ),
        title="Changelog",
        description="ARKlight's milestone history, shipped and planned, as of 0.70.6.",
        theme=theme,
    )
