# include <stdlib.ARKlight>
from __future__ import annotations


def data_table(headers: list[str], rows: list[TableRow]):
    """
    Header row + body, wrapped in a scrollable solid-panel container so wide
    tables scroll inside their card on narrow screens instead of
    stretching the page. Pages build their own `TableRow`s (with whatever
    per-cell formatting they need); this owns only the structure.
    """
    return Container(
        Table(
            TableHead(TableRow(*[TableHeaderCell(h) for h in headers])),
            TableBody(*rows),
        ),
        class_name="table-wrap",
    )
