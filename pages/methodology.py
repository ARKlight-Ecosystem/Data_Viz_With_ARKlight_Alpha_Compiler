# include <stdlib.ARKlight>
from __future__ import annotations


from components.layout import page_shell
from content.sources import BUILD_FACTS, SOURCES


def methodology(theme: dict[str, str]):
    f = BUILD_FACTS
    return page_shell(
        Heading("Methodology & Sources"),
        Text("Every figure on this site traces back to one of the following.", class_name="lead"),
        OrderedList(*[Item(s) for s in SOURCES]),
        Heading("How ARKlight's own numbers were measured", level=2),
        Text(
            "Two one-page sites were built with arklight build: one "
            "declaring no State(...), and one using State, Bind and "
            "Action.increment. Each build's arklight.js was measured with "
            "gzip -c | wc -c. On ARKlight "
            f"{f['version_alpha']} that is {f['static_page_bytes_gz']:,} bytes "
            f"for the static page and {f['stateful_page_bytes_gz']:,} for the "
            f"stateful one; the PyPI release {f['version_pypi']} gives the same "
            f"static figure and {f['stateful_page_bytes_gz_pypi']:,} for the "
            "stateful page. Nothing here is quoted from a third-party "
            "article. Figures on the site round 1 KB to 1,000 bytes.",
        ),
        Heading("What built this site", level=2),
        Text(
            f"ARKlight {f['version_alpha']}, from the separate ARKlight-Alpha "
            f"repository, installed with arklight --upgrade-alpha. The "
            f"code also builds unchanged on the PyPI release "
            f"{f['version_pypi']}; alpha additionally writes robots.txt and "
            "og-image.svg, which nothing here depends on.",
        ),
        Heading("The license gate", level=2),
        Container(
            Text(f["license_summary"]),
            class_name="card",
        ),
        DescriptionList(
            DescriptionTerm("Skip the prompt in CI"),
            DescriptionDetails(Code(f"{f['env_var']}=1")),
            DescriptionTerm("Acceptance recorded at"),
            DescriptionDetails(Code(f["marker_path"])),
        ),
        title="Methodology & Sources",
        description="Where every number on this site comes from, including how ARKlight's own bundle sizes were measured.",
        theme=theme,
    )
