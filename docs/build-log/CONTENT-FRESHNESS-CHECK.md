# Content freshness check (Dec 2026): adoption figures and the Verdict page's framing

A pass checking two separate things against the live internet rather
than assuming either was still current: whether `content/adoption.py`'s
cited survey figures still match their source, and whether
`/verdict`'s own framing ("ARKlight vs. a traditional framework isn't
really a fair fight, here's who each one is actually for") still
matches how developers are talking about this exact tradeoff in 2026.

## `content/adoption.py`: verified accurate, source now partially superseded

Every number in `SO2025` was checked against the published 2025
results directly:

- Popularity -- React 44.7%, Angular 18.2%, Vue.js 17.6%, Svelte
  7.2% -- matches exactly.
- Desired -- React 30.7%, Vue.js 15.3%, Angular 12.6%, Svelte 11.1% --
  matches exactly.
- Admired -- Svelte 62.4%, React 52.1%, Vue.js 50.9%, Angular 44.7% --
  matches exactly.

No correction needed there. What's changed since: a **2026** Stack
Overflow survey now exists (survey.stackoverflow.co/2026), confirmed
live with partial technology-chapter results (~10,300 respondents on
that chapter, smaller than 2025's ~49,000 -- plausibly still filling
in). Its "web frameworks and technologies" question no longer isolates
frontend UI frameworks the way 2025's did -- React, Vue.js and Angular
now sit in one combined list alongside Node.js, FastAPI and ASP.NET
Core, each reported as a share of all respondents rather than of
frontend-framework users specifically (React 24.2% desired/46.7%
admired of all respondents, versus 2025's 30.7%/52.1% of a frontend-
framework-using subset -- not directly comparable numbers). Until a
2026 breakdown comparable to 2025's actually publishes, swapping
`SO2025`'s figures for the partial 2026 ones would silently change
what the percentages even measure. Left as a forward-pointer in
`content/sources.py` instead of an early, mismatched swap.

## `/verdict`: checked against 2026's actual Python-vs-SPA discourse

The page's central claim -- a full JS framework and a Python-authored,
zero-npm static site are solving different problems, not competing
for the same one -- turns out to track a real, current debate rather
than being this site's own invention. 2026 saw substantial coverage
of Python+HTMX as a deliberate alternative to React-style SPA
architecture for exactly the "a handful of pages/dashboards, no
genuine client-side app" case ARKlight's own Getting Started page
already scopes itself to -- "not every project needs a full SPA
architecture" is argued directly, and HTMX is independently described
as the most admired frontend tool of the last two years while sitting
at roughly 3% real usage: high satisfaction concentrated in a small,
deliberate niche, not broad adoption. That's the same shape `/verdict`
already draws for ARKlight, which is why the page's framing didn't
need rewriting -- it needed one clarifying addition: ARKlight's own
niche is narrower than HTMX's. HTMX pages are server-rendered against
a live backend; ARKlight's build output is fully static once
`arklight build` finishes, with no server in the picture at all. The
page now says this directly rather than leaving a reader to assume
"Python instead of a JS framework" means the same thing in both cases.

## Sources checked this pass

- `survey.stackoverflow.co/2025` -- 2025 Developer Survey, full
  results (the site's own existing citation, re-verified).
- `survey.stackoverflow.co/2026` -- 2026 Developer Survey, confirmed
  live with partial technology-chapter data as of this check.
- Current (2026) coverage of Python+HTMX as a deliberate SPA
  alternative, and of HTMX's admiration-vs-usage gap specifically,
  across multiple independent 2026 posts -- treated as converging
  signal on a real trend, not quoted from any single one.
