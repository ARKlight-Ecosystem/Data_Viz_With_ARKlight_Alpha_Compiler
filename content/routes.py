"""
Single source of truth for the site's route list, consumed by both
components/layout.py's nav() (labels + hrefs) and site.py (which
routes actually get a @site.page(...) decorator).

Note: this list alone does NOT register routes -- ARKlight's static
`arklight.parser.discover` only recognizes `@<site_var>.page("/...")`
decorators written directly in the entry file's own source (site.py),
so ROUTES driving nav() and the actual @site.page(...) calls in
site.py have to be kept consistent by hand. Adding an entry here
without a matching decorator in site.py gives a nav link to a page
that was never built; a decorator in site.py without an entry here
just means that route won't show up in the nav (both are mistakes
worth catching in review, not something ARKlight enforces for you).
"""

# How many of ROUTES' leading entries stay visible in the header; the rest
# collapse into a "More" menu (components/layout.py's nav()). Twelve links
# wrapped to 2-3 rows and made the sticky header ~150px tall.
PRIMARY_NAV_COUNT = 6

ROUTES = [
    ("/", "Home"),
    ("/bundle-size", "Bundle Size"),
    ("/adoption", "Adoption"),
    ("/architecture", "Architecture"),
    ("/type-checking", "Type Checking"),
    ("/verdict", "Verdict"),
    ("/getting-started", "Getting Started"),
    ("/methodology", "Methodology"),
    ("/changelog", "Changelog"),
    ("/faq", "FAQ"),
    ("/playground", "Playground"),
    # Markdown-authored, not a @site.page in site.py -- discovered from
    # content/markdown-demo.md by alpha's Markdown-as-content pipeline
    # instead. Listed here so the site's own nav links to it; it does
    # NOT reciprocate -- the page itself renders with alpha's own
    # synthesized nav/footer, not this site's header/footer. See the
    # README's note on the Markdown/Python seam.
    ("/markdown-demo", "Markdown Demo"),
    # Same deal, added as a build-time test fixture for the Markdown-
    # as-content pipeline: exercises every construct in the parser's
    # table, plus cross-page .md link rewriting. Not reader-facing
    # prose -- see the file's own header comment.
    ("/markdown-style-guide", "Markdown Style Guide"),
    # content/notes/nested-route-check.md -- no `route:` override, so
    # this entry's path is also the proof the derivation is right.
    ("/notes/nested-route-check", "Nested Route Check"),
]
