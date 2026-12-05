"""
Single place for this site's own cross-cutting decisions -- the small
constants that used to live wherever happened to need them first
(content/routes.py, services/theming.py, components/layout.py) rather
than in one file a contributor could find by name. Pure data, no
behavior, and no ARKlight import, so it's as safe to import from
generate_assets.py (which deliberately has no import path back to
Site()/ARKlight -- see that module's own docstring) as it is from
site.py.

What deliberately stays OUT of here: content/theme.py's THEME/
LIGHT_THEME (a design-token dict, already its own documented single
source of truth) and every content/*.py module's per-page data. Those
already have an owner; this module is only for the decisions that
didn't.
"""

from __future__ import annotations

# -- Build output ----------------------------------------------------------
# What `arklight build site.py -o ...` is told to write to, and what
# wrangler.jsonc's own "directory" key serves from. Not read by either
# the CLI invocation or wrangler.jsonc directly -- neither is Python --
# but named here once as the one place that says what "ARK" means, so a
# rename is a deliberate, documented decision instead of a grep-and-
# replace across README.md, docs/foundational/DEPLOYMENT.md,
# wrangler.jsonc and .github/workflows/deploy.yml.
OUTPUT_DIR = "ARK"

# ARKlight's own license-acceptance gate -- both `alpha`'s editable
# install and the `arklight` CLI itself check this environment
# variable. See the root README.md's "Which ARKlight this needs" for
# the full story.
LICENSE_ENV_VAR = "ARKLIGHT_ACCEPT_LICENSE"

# -- Navigation --------------------------------------------------------------
# How many of content/routes.py's ROUTES stay visible in the header
# before the rest collapse into components/layout.py's "More" menu.
# Moved from content/routes.py, which owns ROUTES itself and nothing
# past it -- twelve links wrapped to 2-3 rows and made the sticky
# header ~150px tall before this split existed.
PRIMARY_NAV_COUNT = 6

# -- Site()-level options that aren't theme colors ---------------------------
# Everything content/theme.py's THEME/LIGHT_THEME dicts don't cover:
# grid/stack spacing and the one hardcoded button text color. These used
# to be inline literals inside services/theming.py's site_options();
# every non-color Site(...) decision now has one home instead of two.
SITE_EXTRA_OPTIONS = {
    "button_text": "#ffffff",
    "grid_min": "15rem",
    "stack_space": "1.1rem",
}

# -- Shared assets + external links -------------------------------------------
# Previously literal strings duplicated inside components/layout.py.
FAVICON = "assets/favicon.png"
DEFAULT_OG_IMAGE = "assets/bundle-size-bar-dark.png"

REPO_URL = "https://github.com/ARKlight-Ecosystem/ARKlight"
SOURCE_URL = "https://github.com/ARKlight-Ecosystem/Data_Viz_With_ARKlight_Alpha_Compiler"

# Theme-switch control: (state key, label, integer written to the
# sitewide `theme_pick` state). Moved from components/layout.py, which
# owns rendering the switch, not deciding what's in it.
THEME_OPTIONS = (("system", "Auto", 0), ("light", "Light", 1), ("dark", "Dark", 2))
