# include <stdlib.ARKlight>
from __future__ import annotations


from components.layout import page_shell
from content.getting_started import CLI_REFERENCE, GETTING_STARTED_STEPS


def _step_card(title: str, command: str, note: str):
    return Container(
        Heading(title, level=3),
        Pre(Code(command)),
        Text(note, class_name="muted"),
        class_name="card",
    )


def getting_started(theme: dict[str, str]):
    return page_shell(
        Heading("Getting Started"),
        Text(
            "Five commands from nothing to a deployed site. Every command "
            "below was run to build this one.",
            class_name="lead",
        ),
        Container(*[_step_card(*step) for step in GETTING_STARTED_STEPS], class_name="stack"),
        Heading("A complete site.py", level=2),
        Pre(Code(
            "# include <stdlib.ARKlight>\n\n"
            "site = Site()\n\n"
            "@site.page(\"/\")\n"
            "def home():\n"
            "    return Page(\n"
            "        Heading(\"ARKlight\"),\n"
            "        State(\"count\", 0),\n"
            "        Text(Bind(\"count\")),\n"
            "        Button(\"Increment\", on_click=Action.increment(\"count\")),\n"
            "        title=\"Demo\",\n"
            "    )"
        )),
        Text(
            "The first line is not a comment: ARKlight reads it to bring "
            "its component names into scope. Routes must be written as "
            "the literal @site.page(...) decorator in the file you pass "
            "to arklight build -- that file is parsed, not run, to find them.",
            class_name="muted",
        ),
        Heading("More of the CLI", level=2),
        Text(
            "Independent commands you reach for as needed, not a sequence.",
            class_name="muted",
        ),
        Container(*[_step_card(*item) for item in CLI_REFERENCE], class_name="stack"),
        title="Getting Started",
        description="Install ARKlight, build a site and deploy it -- the exact commands, run against ARKlight 0.70.",
        theme=theme,
    )
