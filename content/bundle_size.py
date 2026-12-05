"""
Gzipped JavaScript, minimal app, in KB (1 KB = 1000 bytes).

ARKlight's two rows are measured, not quoted: build a one-page site with
`arklight build`, then `gzip -c arklight.js | wc -c`. Measured on
ARKlight 0.70.6 (alpha) -- a static page is 1,016 bytes and a page
declaring State/Bind/Action is 9,964. The PyPI release 0.70.2 measures
1,016 and 9,645. The other rows are ranges from third-party sources
(see content/sources.py).
"""

BUNDLE_SIZE = [
    # (name, low_kb, high_kb, note)
    ("ARKlight (static page)", 1.02, 1.02, "Measured on 0.70.6 -- no State() declared"),
    ("ARKlight (with State/Bind/Action)", 9.96, 9.96, "Measured on 0.70.6 -- vendored vdom core included"),
    ("Svelte 5", 1.6, 5.0, "State of JS 2025 / 2026 benchmark roundups"),
    ("Vue 3/4", 16.0, 35.0, "Vue perf docs / 2026 comparisons"),
    ("React 19 + ReactDOM", 42.0, 48.0, "js-framework-benchmark / 2026 sources"),
    ("Angular (core)", 50.0, 80.0, "2026 Angular performance roundups"),
]

# pages/bundle_size.py's interactive "Budget checker" widget -- one
# entry per tool it tracks, (state_key, display_label, mid_kb). Kept
# as its own small list rather than reusing BUNDLE_SIZE directly
# because `state_key` has to be a clean, unique Python-identifier-ish
# token (it becomes `f"{key}_kb"`/`f"{key}_overage"`/`f"{key}_ratio"`
# State/Computed names), which BUNDLE_SIZE's free-text `name` strings
# (e.g. "ARKlight (with State/Bind/Action)") aren't. `mid_kb` is each
# tool's BUNDLE_SIZE range midpoint, rounded to one decimal.
BUDGET_CHECK_TOOLS = [
    ("arklight", "ARKlight (interactive page)", 10.0),
    ("svelte", "Svelte 5", 3.3),
    ("vue", "Vue 3/4", 25.5),
    ("react", "React 19 + ReactDOM", 45.0),
    ("angular", "Angular (core)", 65.0),
]
