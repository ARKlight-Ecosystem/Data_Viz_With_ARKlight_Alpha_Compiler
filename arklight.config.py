"""
ARKlight project configuration -- optional, and separate from
site_config.py (see that module's docstring for why the two aren't
the same file). This one is read by `arklight.config.load_config`,
`exec`'d the same way `site.py` itself is, and must define a single
top-level `CONFIG = {...}` dict -- full schema in `arklight.config`
(ARKlight-Alpha source); unrecognized section/key names print a
build-time "did you mean ...?" warning rather than being rejected.

Every section is commented out by default, matching every `arklight
new` template's own scaffolded copy of this file -- this project only
uncomments the one setting it has an actual, documented reason to set.
"""

CONFIG = {
    # This project leans on `alpha`-only features throughout --
    # `# include <markdown.ARKlight>` and `State(..., scope="global")`,
    # both documented at length in
    # docs/build-log/ARKLIGHT-COMPATIBILITY-LOG.md as the reasons this
    # repo needs ARKlight-Alpha rather than the PyPI `main` release.
    # That reliance is deliberate and already fully written up, so the
    # per-build "heavy reliance on an escape hatch" nudge
    # (arklight.experimental.heavy_reliance_nudge) would only repeat
    # what the build-log already says -- silenced here rather than
    # printed on every `arklight build`. `devtools_console_reminder`
    # is left at its default (True): that one warns a page's own
    # visitor, in their browser console, not this project's own CI
    # output, and nothing about this project's reliance on alpha
    # features changes who should see that.
    "experimental": {
        "heavy_reliance_nudge": False,
    },

    # Settings for `arklight live-streaming` (the dev server that
    # rebuilds and live-reloads on save). Only read with --subscribe;
    # irrelevant to a plain `arklight build`.
    # "live_streaming": {
    #     "host": "127.0.0.1",
    #     "port": 8347,
    #     "poll_interval": 0.5,
    # },

    # Force the Content-Security-Policy on/off for every build from
    # this project, regardless of what any individual
    # `Site(strict_csp=...)` says. `None` (the default) means "no
    # override" -- left unset: this project's one `Site(...)` call
    # (services/theming.py) doesn't set strict_csp either, so there's
    # no existing per-site decision for a project-wide override to
    # conflict with yet.
    # "csp": {"strict_csp": None},

    # Default build narration when no --verbose/--narrate flag is
    # passed: "plain", "verbose", or "narrate".
    # "rei": {"default_mode": "plain"},
}
