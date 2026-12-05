# include <stdlib.ARKlight>
# include <markdown.ARKlight>
"""
Composition root.

This is the only file ARKlight's static discovery
(arklight.parser.discover) actually reads to find `Site()` and
`@<site_var>.page("/route")` decorators -- see pages/__init__.py and
content/routes.py for why that means route registration can't live
inside pages/ itself, no matter how tempting it is to put
`@site.page(...)` next to each page function. Every decorated function
below is a thin, zero-argument shim: discovery only needs to *see* the
decorator here, the real page logic still lives in pages/, built from
content/ + components/ + services/ exactly as the rest of this split
already does.

Kept in the order content.routes.ROUTES lists them, and checked against
that list at import time (see the bottom of this file) -- ROUTES drives
components.layout.nav() independently of the decorators here, and
nothing in ARKlight itself keeps the two in sync automatically (see
content/routes.py's own docstring).

Cross-cutting decisions that aren't page content or theme colors (nav
split count, extra Site(...) options, shared asset paths, repo links)
live in config.py, not scattered across the modules that consume them.
"""


import pages.adoption
import pages.architecture
import pages.bundle_size
import pages.changelog
import pages.faq
import pages.getting_started
import pages.home
import pages.methodology
import pages.native_wrappers
import pages.playground
import pages.type_checking
import pages.verdict
from content.routes import ROUTES
from content.theme import LIGHT_THEME, THEME
from services.styles import register_site_styles
from services.theming import site_options

site = Site(**site_options(THEME))
register_site_styles(site, THEME, LIGHT_THEME)


@site.page("/")
def home():
    return pages.home.home(THEME)


@site.page("/bundle-size")
def bundle_size():
    return pages.bundle_size.bundle_size(THEME)


@site.page("/adoption")
def adoption():
    return pages.adoption.adoption(THEME)


@site.page("/architecture")
def architecture():
    return pages.architecture.architecture(THEME)


@site.page("/type-checking")
def type_checking():
    return pages.type_checking.type_checking(THEME)


@site.page("/methodology")
def methodology():
    return pages.methodology.methodology(THEME)


@site.page("/verdict")
def verdict():
    return pages.verdict.verdict(THEME)


@site.page("/getting-started")
def getting_started():
    return pages.getting_started.getting_started(THEME)


@site.page("/changelog")
def changelog():
    return pages.changelog.changelog(THEME)


@site.page("/faq")
def faq():
    return pages.faq.faq(THEME)


@site.page("/playground")
def playground():
    return pages.playground.playground(THEME)


@site.page("/native-wrappers")
def native_wrappers():
    return pages.native_wrappers.native_wrappers(THEME)


# --------------------------------------------------------------------
# content/routes.py warns that ROUTES (nav()'s source of truth) and the
# @site.page(...) decorators above (ARKlight's source of truth) have to
# be kept consistent by hand -- nothing here enforces it for you. Catch
# a drift between the two at import time, before a stale nav link or an
# orphaned route ships silently.
#
# `/markdown-demo` is the one deliberate exception: it's not a
# @site.page(...) route at all -- it's discovered later in the
# pipeline, from content/markdown-demo.md, by alpha's Markdown-as-
# content stage (arklight.content.discovery), which this file's own
# static decorator scan knows nothing about. There's no API today for
# this module to ask "what markdown routes exist" at import time --
# discovery for those runs as its own pipeline step, after site.py is
# already imported -- so this is a manual, hand-maintained carve-out,
# not a real integration between the two authoring modes. See the
# README's note on the Markdown/Python seam.
_MARKDOWN_DISCOVERED_ROUTES = {
    "/markdown-demo",
    "/markdown-style-guide",
    "/notes/nested-route-check",
}
_registered_routes = set(site.routes.keys())
_nav_routes = {route for route, _label in ROUTES} - _MARKDOWN_DISCOVERED_ROUTES
assert _registered_routes == _nav_routes, (
    "content.routes.ROUTES and site.py's @site.page(...) decorators "
    f"disagree: {_registered_routes.symmetric_difference(_nav_routes)}"
)
