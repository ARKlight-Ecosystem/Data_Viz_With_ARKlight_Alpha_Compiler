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

# /architecture's second view ("vs React/Svelte"): the three concrete
# seams found while building this site's own interactive pages, not a
# restatement of FEATURES above -- FEATURES compares category-level
# positioning, this compares specific mechanisms a React/Svelte author
# would reach for on reflex. Full detail, source citations and the
# verification method for each row live in
# docs/build-log/REACT-SVELTE-SEAMS.md; this table is the on-site
# summary, not a replacement for it.
SEAM_ROWS = [
    # (mechanism, react_or_svelte, arklight_instead)
    (
        "Filtering a list by a live value",
        "item.includes(searchQuery) -- searchQuery is a live binding, "
        "re-read on every keystroke.",
        "Derive.includes_substring(name, substring)'s substring is a "
        "compile-time Python literal, never a state reference -- true "
        "of every derivation's extra_args. A live filter needs a fixed, "
        "enumerable set of literal choices (this page's own view "
        "toggle, and /faq's category filter, both work this way).",
    ),
    (
        "Per-item record fields in a list",
        "todos.map(todo => <Item text={todo.text} done={todo.done} />) "
        "-- each item is an object with several live fields.",
        "Repeat(name, template=...) keys by the item's own single "
        "scalar value -- its own docstring calls this out directly as "
        "\"not per-field access into a list of records.\" No "
        "{id, text, done}-shaped item exists in the vocabulary today.",
    ),
    (
        "A stateful component per runtime list item",
        "todos.map(todo => <Accordion key={todo.id} />) -- React mounts "
        "one independently-keyed instance per array element, however "
        "many there turn out to be.",
        "component(state={...})'s instance identity is a per-page "
        "counter resolved once, at compile time, from how many times "
        "the call appears in the .py source -- not from a runtime "
        "list's length. Pairing component(state=...) with Repeat(...) "
        "for one instance per item isn't expressible today.",
    ),
]
