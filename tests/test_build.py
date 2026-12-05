"""
Does `arklight build site.py` actually succeed, and does every route
content/routes.py's nav links to actually produce a file?

This is the single most load-bearing test in this suite: everything
else here checks *data*, this checks the real compiler accepts it.
"""

from __future__ import annotations

from pathlib import Path

from content.routes import ROUTES
from site_config import FAVICON

# ARKlight's own `Link("/foo")` -> `foo.html` convention (home is the
# one exception: "/" -> index.html). Mirrors what a browser actually
# requests, per wrangler.jsonc's "html_handling": "auto-trailing-slash".
def _expected_filename(route: str) -> str:
    if route == "/":
        return "index.html"
    return route.strip("/") + ".html"


def test_build_succeeds(built_site):
    assert built_site.exists()
    assert any(built_site.iterdir()), "arklight build produced an empty output directory"


def test_every_nav_route_has_a_built_page(built_site):
    missing = [
        route for route, _label in ROUTES
        if not (built_site / _expected_filename(route)).exists()
    ]
    assert not missing, f"content/routes.py lists routes with no built page: {missing}"


def test_stylesheet_and_runtime_are_emitted(built_site):
    # Sitewide theme state (Bind/Action.* on every page) guarantees both
    # of these; their absence would mean the build silently fell back to
    # a static-only page despite the site's interactive theme switch.
    assert (built_site / "styles.css").exists()
    assert (built_site / "arklight.js").exists()


def test_favicon_is_where_site_config_says(built_site):
    # FAVICON is an assets/-relative path (see site_config.py); the
    # build copies assets/ alongside the HTML it references them from.
    assert (built_site / FAVICON).exists(), (
        f"site_config.FAVICON={FAVICON!r} does not exist in the build output"
    )


def test_no_orphaned_decorator_routes(built_site):
    # The inverse direction of the nav check above: a @site.page(...) in
    # site.py with no content/routes.py entry would still build (ARKlight
    # doesn't know about ROUTES at all -- it's this project's own file,
    # not an ARKlight concept), so this has to be checked from the build
    # output, not from ARKlight's own validation.
    # Every ROUTES entry gets a real built page (markdown-authored ones
    # included -- see content/routes.py's docstring); only the one
    # that lives in a subdirectory needs excluding from this flat,
    # top-level-only glob.
    nav_files = {
        _expected_filename(route) for route, _label in ROUTES
        if route != "/notes/nested-route-check"
    }
    built_html = {p.name for p in built_site.glob("*.html")}
    orphaned = built_html - nav_files - {"index.html", "404.html"}
    assert not orphaned, (
        f"Pages built with no content/routes.py nav entry: {orphaned} "
        "(if this is a deliberate new page, add it to ROUTES)"
    )
