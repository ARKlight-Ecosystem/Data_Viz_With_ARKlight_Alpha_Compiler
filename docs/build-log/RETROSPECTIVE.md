# Notes from building this

Some honest, specific observations from actually building a multi-page
site in ARKlight, worth keeping alongside the code.

**What worked well:**
- Staying in Python the entire time, start to finish -- the data
  (`content/`), the chart generation (`generate_assets.py`), and the
  page structure (`pages/`, wired together by `site.py`) all share the
  same syntax and mental model. No JSX context-switch, no `.vue` file
  sections, no bundler config.
- ARKlight's validation is genuinely useful, not just strict. Nesting
  something invalid inside a text-only component fails the build with
  an exact node path, before any file is written -- rather than a
  broken render that has to be debugged visually after the fact.
- The schema (`arklight/ir/schema.py`) is small enough to read once and
  then know, with certainty, every component's required props and
  nesting rules for the rest of the build.

**What had a real cost:**
- The chart workaround (matplotlib PNGs, generated offline, then wired
  in as static images) is a genuine two-step process, not a stylistic
  choice -- there's no inline, live `<BarChart data={...}>` equivalent,
  and there won't be, per ARKlight's own non-goals.
- Hit one non-obvious bug specific to ARKlight's two-phase execution
  model: `from data import X` inside a page function behaved
  differently than the same import at module level, because the site
  file's top-level code and its page functions run in different
  compiler stages.
- The Markdown-authoring/Python-authoring seam (see
  [`../foundational/MARKDOWN-AUTHORING.md`](../foundational/MARKDOWN-AUTHORING.md))
  -- workable, but visibly unfinished where the two features meet.

Net take: for a task like this one -- static pages, tables, and
pre-computed data, no live interactivity -- ARKlight's closed-vocabulary
ceiling was rarely a real constraint, except at the charts.
