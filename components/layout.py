# include <stdlib.ARKlight>
from __future__ import annotations

from content.routes import ROUTES

REPO_URL = "https://github.com/ARKlight-Ecosystem/ARKlight"
SOURCE_URL = "https://github.com/ARKlight-Ecosystem/Data_Viz_With_ARKlight_Alpha_Compiler"


def nav():
    return Nav(
        *[Link(label, href=route) for route, label in ROUTES],
        class_name="nav",
    )


def header():
    """
    Brand + nav + CTA row, the layout a 2026 SaaS marketing site (dub.link
    and peers) uses instead of a lone full-width pill of links.

    The brand wordmark and CTA are deliberately siblings of `nav()`'s
    `<nav class="nav">`, not children of it: ARKlight's shipped runtime
    auto-highlights every `.nav a` whose href matches the current route
    (`highlightActiveNavLink`, arklight/backend/js/runtime/nav.py) -- fine
    for the route links themselves, but it would also silently flip the
    CTA button to the "is-active" fill color on /getting-started, and the
    brand link to it on /. Keeping both outside `.nav` opts them out of
    that behavior without touching ARKlight's own runtime.
    """
    return Container(
        Link("ARKlight", href="/", class_name="brand"),
        nav(),
        Link("Get Started", href="/getting-started", class_name="cta nav-cta"),
        class_name="site-header-inner",
    )


def footer():
    """Site footer, carrying the 'Built with ARKlight' badge verbatim from
    the ARKlight repo (assets/arklight-badge.svg, unmodified)."""
    return Footer(
        # Link() accepts text only, so the badge image can't sit inside
        # it. The link is stretched over the image instead (see
        # `.badge-box` in services/styles.py); its text stays in the DOM
        # for screen readers.
        Container(
            Image(
                src="assets/arklight-badge.svg",
                alt="Built with ARKlight",
                class_name="badge",
            ),
            Link("Built with ARKlight", href=REPO_URL),
            class_name="badge-box",
        ),
        Container(
            Link("Source on GitHub", href=SOURCE_URL),
            Link("ARKlight", href=REPO_URL),
            Link("Methodology", href="/methodology"),
            class_name="footer-links",
        ),
        class_name="site-footer",
    )


def page_shell(*children, title, description, theme, og_image=None, state=None):
    """
    Shared chrome every page routes through: nav, main, footer.

    `theme` is accepted so a page can be re-themed by whatever calls it;
    all current styling is sitewide (services/styles.py) and does not
    read it here.

    `state` is an optional list of `State(...)` nodes. ARKlight only
    allows `State(...)` as a direct child of `Page(...)`, so these are
    spliced in as siblings of the visual tree rather than nested in it;
    the Buttons and Binds that use them can live anywhere below.
    """
    return Page(
        *(state or []),
        Header(header(), class_name="site-header"),
        Main(*children, class_name="page"),
        footer(),
        title=title,
        description=description,
        favicon="assets/favicon.png",
        og_title=title,
        og_description=description,
        og_image=og_image or "assets/bundle-size-bar.png",
    )
