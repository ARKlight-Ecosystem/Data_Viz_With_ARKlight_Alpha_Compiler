"""
Feature / architecture comparison table, shown on /architecture.

Reframed against arklight-alpha's docs/Foundational/WHAT-ARKLIGHT-IS.md
(Section 4, "What ARKlight deliberately is not", and Section 5, "Where
it sits against the rest of the field"): ARKlight is explicitly *not*
a frontend framework in the React/Vue/Svelte/Angular sense -- those
ship a runtime that evaluates author-written expressions at render
time, and ARKlight's compiled output has no expression evaluator for
such a runtime to be compared against at all. A six-column,
axis-by-axis bake-off against four JS frameworks (the previous shape
of this table) quietly assumed ARKlight is a peer in their category.
It isn't one, by the alpha docs' own account -- there isn't a peer
category yet -- so the comparison that's actually fair is the one
Section 5 makes: one *closest relative* per category axis ARKlight
touches, each compared on the specific thing that actually differs,
not a shared column set for all four at once.

(Bundle-size and adoption numbers elsewhere on this site --
content/bundle_size.py, content/adoption.py -- are sourced
measurements against those same JS frameworks and aren't affected by
this reframe; a kilobyte count or a Stack Overflow survey result isn't
a category claim the way a side-by-side feature matrix is.)
"""

FEATURES = [
    # (category, closest_relative, real_difference)
    (
        "Static-site generators",
        "Astro -- component-authored, JS only where needed",
        "Astro accepts any JS framework as an island, and anything past "
        "bare content still needs npm and JS. ARKlight has exactly one "
        "authoring language and a closed vocabulary -- no JS required "
        "anywhere, for an audience Astro isn't built to serve.",
    ),
    (
        "Compiler-first UI frameworks",
        "Svelte -- reactivity resolved at compile time",
        "Svelte still ships a small named runtime and lets you drop into "
        "arbitrary JS inside a component. ARKlight's macro-expanded "
        "components ship zero bytes for the abstraction itself -- there "
        "is no expression evaluator anywhere in the compiled output.",
    ),
    (
        "Native-wrapper tooling",
        "Tauri / Capacitor -- system WebView, not bundled Chromium",
        "Tauri and Capacitor wrap an arbitrary, independently-trusted web "
        "app. ARKlight's native shells package the compiler's own "
        "closed-vocabulary output, so there's no second layer of "
        "arbitrary code to trust in the first place.",
    ),
    (
        "Python-to-native-app tools",
        "Kivy / BeeWare",
        "Both bundle an actual Python interpreter into the shipped app. "
        "ARKlight ships zero Python in any artifact, web or native -- "
        "Python runs only at build time, on the developer's own machine.",
    ),
]

# Reused by the Architecture page's bento-grid "closest relative" cards
# (components/cards.py) and by Stage 8's /playground per-card detail
# panel -- (name, summary, detail, is_hero). Kept next to FEATURES
# since the copy restates that table's "closest relative" column, not
# new content. ARKlight's own card is the hero: not the one with the
# biggest or smallest number, but the one answer that doesn't fit any
# of the other four rows' category at all.
OUTPUT_MODEL_CARDS = [
    ("Astro", "Closest static-site-generator relative", "Closest static-site-generator relative", False),
    ("Svelte", "Closest compiler-first-framework relative", "Closest compiler-first-framework relative", False),
    ("Tauri / Capacitor", "Closest native-wrapper relative", "Closest native-wrapper relative", False),
    ("Kivy / BeeWare", "Closest Python-to-native-app relative", "Closest Python-to-native-app relative", False),
    (
        "ARKlight",
        "No peer category -- compared per-axis above",
        "Doesn't fit any single row above as a peer: a Python-only "
        "closed-vocabulary compiler whose output ships no runtime, no "
        "bundled interpreter, and no second layer of arbitrary code to "
        "trust. That's the actual claim -- not a bigger number on a "
        "shared scorecard, a different category entirely.",
        True,
    ),
]
