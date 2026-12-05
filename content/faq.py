# /faq -- questions drawn from building this site and from per-page copy
# already on it, repackaged as Q&A. Checked against ARKlight 0.70.6.
#
# Each entry is (question, answer, tag). `tag` feeds pages/faq.py's
# reactive category-pill filter (State("active_tag", "all") +
# Show(Predicate.one_of("active_tag", ("all", tag)))) -- a fixed,
# enumerable set of literal tags, not a free-text field, since
# Predicate.one_of only ever compares against a literal list
# (arklight.api.Predicate.one_of), never another state's live value.
FAQ_TAGS = ("vocabulary", "design", "tooling", "build", "playground")

FAQ = [
    (
        "Why no live charting library -- Chart.js, D3, Plotly?",
        "Not a current gap -- a design choice. ARKlight's component "
        "vocabulary is closed, and arbitrary JS/HTML is a non-goal of "
        "the core (arklight.ir.schema.SCHEMA lists what exists), so "
        "this site's charts are pre-rendered matplotlib PNGs, drawn by "
        "generate_assets.py outside ARKlight and embedded like any "
        "other image. The one sanctioned way to add hand-written "
        "JavaScript is a gated script extension, which prints a "
        "warning on every build.",
        "vocabulary",
    ),
    (
        "Can Site.style() define hover or focus states?",
        "Yes -- a rules key can be "
        "\":<pseudo>:<property>\" (e.g. site.style(\"card\", "
        "{\":hover:transform\": \"translateY(-2px)\"})), which renders "
        "a real .card:hover { transform: ...; } block. It's a curated "
        "set, not open-ended CSS: only hover, focus, focus-visible, "
        "active, visited, disabled, checked, and first-child/"
        "last-child are accepted (arklight.api.ALLOWED_PSEUDO_CLASSES) "
        "-- an unlisted pseudo-class, or a raw selector string, still "
        "raises CSSSyntaxError rather than reaching the stylesheet. "
        "For anything structural -- bare tags, descendant selectors, "
        ":root custom properties, nth-child -- there is "
        "Site.style_selector(...), which this site uses for its page "
        "background, tables and code blocks. The card hover-lift on "
        "every card grid is a real example, not a mockup.",
        "design",
    ),
    (
        "Does ARKlight support @media queries yet?",
        "Yes, but deliberately gated as EXPERIMENTAL rather than a "
        "first-class primitive -- site.media_query(condition, "
        "class_name, rules) renders a real @media (condition) { "
        ".class_name { ... } } block, and every call prints an "
        "[EXPERIMENTAL FEATURE ACTIVE] warning at build time plus a "
        "summary at the end of the run (see docs/EXPERIMENTAL-APIS.md "
        "-- and the FAQ entry below on why it's gated at all). Today's "
        "*default* responsive layout is still intrinsic-only: "
        ".stack/.switcher/.grid adapt from a container's own available "
        "width via flexbox/grid sizing keywords, with no breakpoint "
        "tied to a device or screen size -- @media is the opt-in exit "
        "from that model, not a replacement for it.",
        "design",
    ),
    (
        "What counts as an 'experimental' ARKlight API, and why gate it instead of just shipping it?",
        "Anything that steps outside ARKlight's intrinsic-layout "
        "model or its closed vocabulary. Each feature is registered in "
        "arklight/experimental.py and, when used, prints a warning at "
        "build time and again in a summary at the end of the run. The "
        "list includes css-media-queries (site.media_query(...) and "
        "per-node responsive_style), experimental-install-pwa "
        "(arklight pwa --install-button, which depends on the "
        "non-standard beforeinstallprompt event), css-import, "
        "script-extension (hand-written JavaScript) and the Provider "
        "features for declaring an external runtime service. None is "
        "blocked outright -- each answers a real constraint a design "
        "can have -- but gating means the tradeoff surfaces at build "
        "time, every time, instead of being discovered later on a "
        "device nobody tested on.",
        "vocabulary",
    ),
    (
        "Is there more to arklight search than a one-shot lookup?",
        "Yes -- arklight search Name is the base case (required props, "
        "whether the component takes children, and typo-tolerant "
        "'did you mean' suggestions). On top of that, --near NAME biases "
        "suggestions toward components structurally close to one this "
        "project has used, --accept records an exact match so future "
        "searches rank it higher, and --serve starts a line-delimited "
        "JSON server over stdio for an editor extension to launch the "
        "way an LSP client launches a language server. Since 0.064 the "
        "same command also reads ARKlight's own docs: arklight search "
        "--retrieve-doc, with --file NAME for one document.",
        "tooling",
    ),
    (
        "Can one on_click fire more than one Action?",
        "No -- on_click takes a single ActionRef or a single behavior "
        "string, never a list, verified directly against "
        "arklight/ir/validate.py's _validate_action. This is why "
        "/playground builds independent "
        "per-card toggles instead of a mutually-exclusive tab switcher.",
        "vocabulary",
    ),
    (
        "Is there a pip install arklight package, and which one builds this site?",
        "Yes. pip install arklight installs the release from PyPI "
        "(0.70.2 when this was checked), and this site builds on it "
        "unchanged -- including component(state={...}), which earlier "
        "releases lacked. The site itself is compiled with the alpha "
        "channel (0.70.6), which now lives in its own repository, "
        "ARKlight-Alpha, and installs with arklight --upgrade-alpha. "
        "The visible difference is that alpha also writes robots.txt "
        "and og-image.svg. Either way, the first arklight command asks "
        "you to accept the license once; set ARKLIGHT_ACCEPT_LICENSE=1 "
        "in CI.",
        "tooling",
    ),
    (
        "Doesn't TypeScript already catch these mistakes?",
        "It catches a different class of mistake, in a different place. "
        "TypeScript type-checks program logic and, by default, still emits "
        "JavaScript when it finds errors (noEmitOnError is false -- "
        "confirmed against tsc 6.0.2). ARKlight validates page structure "
        "and a failed check exits 1 "
        "with nothing written. The Type Checking page has the "
        "measurements and the sources.",
        "build",
    ),
    (
        "What broke while building this site?",
        "One non-obvious bug specific to ARKlight's two-phase "
        "execution model: `from data import X` inside a page function "
        "behaved differently than the same import at module level, "
        "because a site file's top-level code and its page functions "
        "run in different compiler stages. Nothing about knowing "
        "Python in general predicts that -- it came from reading the "
        "traceback and reasoning about ARKlight's loader specifically.",
        "build",
    ),
    (
        "Is /playground's interactivity actually real, or simulated?",
        "Real. Each framework card gets its own State(\"show_detail_"
        "<key>\", False), a Button with on_click=Action.toggle_bool("
        "...), and bind_class=Bind.when(...) on the detail panel -- "
        "compiled to a data-ark-bind-class attribute the shipped "
        "runtime keeps in sync via classList.toggle(...) on every "
        "store change, not a hand-simulated demo. Verified end-to-end "
        "in a headless browser click-through, not just visually.",
        "playground",
    ),
]
