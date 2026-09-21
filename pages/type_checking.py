# include <stdlib.ARKlight>
from __future__ import annotations

from components.layout import page_shell
from components.meters import labeled_meter
from components.tables import data_table
from content.type_checking import (
    ARK_FAILURE_TESTS,
    ARK_PIN,
    ARK_SCHEMA,
    STRICT_FAMILY,
    STRICT_FLAGS_ADDED_LATER,
    STRICT_FLAGS_AT_UMBRELLA,
    STRICT_UMBRELLA_RELEASE,
    TS_DOCS_PIN,
    TSC_TESTS,
)


def _failure_table():
    """One table, both toolchains: what a failed check does to the build."""
    rows = [
        TableRow(
            TableCell(f"TypeScript {TS_DOCS_PIN['typescript_version']}"),
            TableCell(case),
            TableCell("Type checker"),
            TableCell(str(code)),
            TableCell("Yes -- JavaScript emitted" if emitted else "No"),
        )
        for case, code, emitted in TSC_TESTS
    ]
    rows += [
        TableRow(
            TableCell(f"ARKlight {ARK_PIN['version']} ({ARK_PIN['channel']})"),
            TableCell(mistake),
            TableCell(layer),
            TableCell(str(code)),
            TableCell("Yes" if files else "No -- nothing written"),
        )
        for mistake, layer, code, files, _message in ARK_FAILURE_TESTS
    ]
    return data_table(["Toolchain", "Case", "Caught by", "Exit code", "Output written?"], rows)


def _strict_family_table():
    rows = [
        TableRow(TableCell(Code(flag)), TableCell(f"TypeScript {release}"))
        for flag, release in STRICT_FAMILY
    ]
    return data_table(["Strict-family flag", "Added in"], rows)


def _schema_meters():
    total = ARK_SCHEMA["components"]
    return Container(
        labeled_meter(
            f"At least one required prop ({ARK_SCHEMA['with_required_props']} of {total})",
            ARK_SCHEMA["with_required_props"], 0, total,
        ),
        labeled_meter(
            f"Text-only children ({ARK_SCHEMA['text_only_children']} of {total})",
            ARK_SCHEMA["text_only_children"], 0, total,
        ),
        labeled_meter(
            f"No children allowed ({ARK_SCHEMA['leaf_no_children']} of {total})",
            ARK_SCHEMA["leaf_no_children"], 0, total,
        ),
        labeled_meter(
            f"At least one of the three ({ARK_SCHEMA['any_constraint']} of {total})",
            ARK_SCHEMA["any_constraint"], 0, total,
        ),
        class_name="stack",
    )


def _side_by_side():
    rows = [
        TableRow(
            TableCell(Strong("What is checked")),
            TableCell("Types in the program, under whichever flags are switched on."),
            TableCell(
                f"Page structure against a fixed {ARK_SCHEMA['components']}-type "
                "schema -- not application logic."
            ),
        ),
        TableRow(
            TableCell(Strong("A failed check, by default")),
            TableCell("Reports the error and still emits JavaScript (noEmitOnError is false)."),
            TableCell("Exit code 1 and no files written (three mistakes tested)."),
        ),
        TableRow(
            TableCell(Strong("Can you loosen it?")),
            TableCell("Yes -- strict as a whole, or each strict-family flag on its own."),
            TableCell("Not from the CLI: arklight build --help lists no validation flag."),
        ),
        TableRow(
            TableCell(Strong("What reaches the browser")),
            TableCell("JavaScript, with the types erased once checking is done."),
            TableCell("Static HTML/CSS; JavaScript only if the page declares State(...)."),
        ),
    ]
    return data_table(["Axis", "TypeScript (its docs, re-run on tsc)", "ARKlight (measured)"], rows)


def type_checking(theme: dict[str, str]):
    return page_shell(
        Heading("What Gets Checked Before Anything Ships"),
        Text(
            "Bundle size and adoption say nothing about how each toolchain "
            "catches mistakes before they ship. TypeScript is the obvious "
            "reference point, so this page reads TypeScript's own "
            f"documentation ({TS_DOCS_PIN['repo']} at {TS_DOCS_PIN['commit']}, "
            f"describing TypeScript {TS_DOCS_PIN['typescript_version']}), "
            "re-runs the behaviors that matter on a real tsc, and measures "
            "ARKlight's Validation stage the same way on the alpha compiler "
            f"this site is built with (arklight {ARK_PIN['version']}).",
        ),
        Text(
            "It compares where checks run and what happens when one fails. "
            "It does not claim ARKlight's validator is as expressive as "
            "TypeScript's type system: TypeScript checks the logic of a "
            "program, ARKlight checks the structure of a page.",
            class_name="muted",
        ),
        Heading("What a failed check does to the build", level=2),
        _failure_table(),
        Text(
            "TypeScript documents this default: noEmitOnError is false, "
            "which its docs justify by watch-style workflows where you want "
            "to see the effect of a change before every error is resolved. "
            "tsc exited 2 when it still emitted and 1 when it did not. "
            "ARKlight's build has no counterpart -- its exit status and "
            "output directory both say the build did not happen.",
        ),
        Text(
            "One row is not like the others: an unknown component name "
            "fails as an ordinary Python NameError while the site file "
            "loads, before the Validation stage ever runs. The other two "
            "are genuine Validation-stage rejections.",
            class_name="muted",
        ),
        Heading("TypeScript's strict flag is a moving target", level=2),
        Text(
            f"strict switches on a whole family of checks -- "
            f"{len(STRICT_FAMILY)} flags in these docs. It arrived in "
            f"TypeScript {STRICT_UMBRELLA_RELEASE} covering "
            f"{STRICT_FLAGS_AT_UMBRELLA} of them; "
            f"{len(STRICT_FLAGS_ADDED_LATER)} more are in the family today. "
            "The docs warn that upgrading TypeScript can therefore surface "
            "new type errors, and TypeScript 6.0 flips the default: strict "
            "is now on unless you set it to false. Re-run on tsc 6.0.2, an "
            "implicit-any parameter is an error by default and stops being "
            "one with --strict false.",
        ),
        Image(
            src="assets/strict-family-growth.png",
            alt=(
                "Step chart: the number of flags in TypeScript's strict family "
                "grows from 1 at release 1.0 to 9 at release 5.6, with strict "
                "itself added at 2.3 and switched on by default in 6.0"
            ),
            style={"max-width": "100%", "height": "auto"},
        ),
        _strict_family_table(),
        Heading("What ARKlight's Validation stage checks", level=2),
        Text(
            "Before any backend runs, ARKlight validates the page tree "
            "against a fixed schema (arklight.ir.schema.SCHEMA). In alpha "
            f"{ARK_PIN['version']} it has {ARK_SCHEMA['components']} "
            "component types, and most carry at least one structural rule:",
        ),
        _schema_meters(),
        Text(
            "The rules overlap -- Image needs a src and takes no children -- "
            "so the union is smaller than the sum of the three.",
            class_name="muted",
        ),
        Heading("Side by side", level=2),
        _side_by_side(),
        Text(
            "TypeScript's side is read from its documentation and re-run on "
            f"tsc {TS_DOCS_PIN['typescript_version']}. ARKlight's side is "
            f"one compiler build (alpha {ARK_PIN['commit']}) and three "
            "hand-picked mistakes: a demonstration of behavior, not a "
            "coverage benchmark. Every figure here is re-derived from its "
            "source by tools/check_type_checking_data.py, which fails if "
            "one has drifted.",
            class_name="muted",
        ),
        title="What Gets Checked Before Anything Ships",
        description="TypeScript's documented and re-run authoring-time checks compared with what ARKlight's Validation stage measurably does when a build has a mistake in it.",
        og_image="assets/strict-family-growth.png",
        theme=theme,
    )
