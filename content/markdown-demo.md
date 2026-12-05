---
title: Markdown Authoring Demo
description: A page written as plain Markdown instead of Python, to show alpha's Markdown-as-content mode.
route: /markdown-demo
---

# Markdown authoring demo

Every other page on this site is a Python function returning `Page(...)`
nodes. This one is just this file -- `alpha` discovers it under
`content/`, parses it, and builds it through the same pipeline.

## What this proves

- **Headings, bold, *italics*, and `inline code`** all map to real IR
  nodes, not just HTML string interpolation.
- A [link back to the home page](/) resolves the same way an
  `@site.page`-registered link does.
- An external link -- like the
  [live deployment of this site](https://arklight.horizonarkstudio.workers.dev/)
  -- renders fine too, but only to some extent: Markdown-as-content
  links are plain anchors, so an internal route gets no active-link
  highlighting and an external one gets no `rel`/target handling
  beyond whatever the fenced-in HTML itself does.

A fenced block:

```python
print("rendered from a .md file, not a .py one")
```

| Construct | Source |
|---|---|
| This page | Markdown, `content/markdown-demo.md` |
| Every other page | Python, `pages/*.py` |

## What this does *not* prove

This page does not share this site's header, footer, or theme --
`alpha`'s Markdown pipeline synthesizes its own minimal nav/footer
per page rather than calling into `components/layout.py`. See the
README's note on the Markdown/Python seam for why.
