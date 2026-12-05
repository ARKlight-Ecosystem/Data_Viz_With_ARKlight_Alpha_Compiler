# include <stdlib.ARKlight>
from __future__ import annotations

from content.routes import PRIMARY_NAV_COUNT, ROUTES

THEME_OPTIONS = (("system", "Auto", 0), ("light", "Light", 1), ("dark", "Dark", 2))

REPO_URL = "https://github.com/ARKlight-Ecosystem/ARKlight"
SOURCE_URL = "https://github.com/ARKlight-Ecosystem/Data_Viz_With_ARKlight_Alpha_Compiler"


def nav():
    primary, more = ROUTES[:PRIMARY_NAV_COUNT], ROUTES[PRIMARY_NAV_COUNT:]
    return Nav(
        *[Link(label, href=route) for route, label in primary],
        # Native <details>: opens/closes with no JS, keyboard-operable,
        # and its links are still `.nav a`, so ARKlight's own
        # active-route highlighting reaches them.
        Details(
            Summary("More"),
            Container(*[Link(label, href=route) for route, label in more], class_name="nav-more-menu"),
            class_name="nav-more",
        ),
        class_name="nav",
    )


def brand():
    """
    Logo mark + wordmark, both pointing home. `Link()` is text-only
    (gotcha #5 -- SKILL.md), so the logo image can't sit *inside* the
    "ARKlight" link; instead it gets its own stretched invisible link
    over the image, exactly the `.badge-box` pattern `footer()` already
    uses below for the same reason.
    """
    return Container(
        Container(
            Image(src="assets/arklight-logo.png", alt="", class_name="brand-logo"),
            Link("ARKlight", href="/"),
            class_name="badge-box brand-logo-box",
        ),
        Link("ARKlight", href="/", class_name="brand"),
        class_name="brand-group",
    )


def theme_switch():
    """
    System / Light / Dark segmented control. Each button writes one
    integer to the sitewide-persisted `theme_pick` state (0 system, 1
    light, 2 dark); `is_light` (see `theme_state()`) is what
    `page_shell()` binds onto `<body>`. A single `on_click=` takes one
    action, which is why this is three buttons writing one value rather
    than one cycling button reading and writing two.
    """
    return Container(
        *[
            Button(
                label,
                on_click=Action.set("theme_pick", value),
                bind_class=Bind.when(f"pick_is_{key}", "theme-opt-on"),
                class_name="theme-opt",
                aria_label=f"{label} theme",
            )
            for key, label, value in THEME_OPTIONS
        ],
        class_name="theme-switch",
        role="group",
        aria_label="Color theme",
    )


def theme_state():
    """
    Declarations for dark/light/system mode, spliced into every page by
    `page_shell()`. `State`/`Computed` may only be direct children of
    `Page(...)`, and nothing is shared between pages automatically, so
    every page re-declares this same block.

    * `theme_pick` -- the visitor's choice, persisted in `localStorage`
      under one sitewide key (`scope="global"`), so it carries from page
      to page instead of being per-path.
    * `os_light` -- live `prefers-color-scheme: light` match.
    * `is_light` -- what `<body>` actually binds: an explicit light pick,
      or "system" while the OS is in light mode.
    """
    return [
        State("theme_pick", 0, persist=True, scope="global"),
        State("os_light", False, media="(prefers-color-scheme: light)"),
        State("k_system", 0),
        State("k_light", 1),
        State("k_dark", 2),
        Computed("pick_is_system", deps=("theme_pick", "k_system"), derive=Derive.compare("theme_pick", "k_system", "eq")),
        Computed("pick_is_light", deps=("theme_pick", "k_light"), derive=Derive.compare("theme_pick", "k_light", "eq")),
        Computed("pick_is_dark", deps=("theme_pick", "k_dark"), derive=Derive.compare("theme_pick", "k_dark", "eq")),
        Computed("system_and_os_light", deps=("pick_is_system", "os_light"), derive=Derive.multiply("pick_is_system", "os_light")),
        Computed("is_light", deps=("pick_is_light", "system_and_os_light"), derive=Derive.max("pick_is_light", "system_and_os_light")),
    ]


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
        brand(),
        nav(),
        theme_switch(),
        Link("Get Started", href="/getting-started", class_name="cta nav-cta"),
        class_name="site-header-inner container",
    )


def footer():
    """Site footer, carrying the 'Built with ARKlight' badge verbatim from
    the ARKlight repo (assets/arklight-badge.svg, unmodified)."""
    return Footer(
        Container(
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
            class_name="site-footer-inner container",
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

    `Main`'s own direct children are wrapped in one `.container` div so
    every page's content sits at the same readable measure as the
    header/footer bands, now that `body` itself runs edge to edge
    (content/theme.py's `max_width: "none"`).
    """
    return Page(
        *theme_state(),
        *(state or []),
        # `Page(bind_class=...)` is silently dropped (page_render.py only
        # puts state attributes on <body>), so the theme class lives on
        # this wrapper; services/styles.py keys the palette swap off
        # `body:has(.theme-light)`.
        Container(
            Link("Skip to content", href="#main", class_name="skip-link"),
            Header(header(), class_name="site-header"),
            Main(Container(*children, class_name="container"), class_name="page", id="main"),
            footer(),
            class_name="theme-root",
            bind_class=Bind.when("is_light", "theme-light"),
        ),
        title=title,
        description=description,
        favicon="assets/favicon.png",
        og_title=title,
        og_description=description,
        og_image=og_image or "assets/bundle-size-bar-dark.png",
    )
