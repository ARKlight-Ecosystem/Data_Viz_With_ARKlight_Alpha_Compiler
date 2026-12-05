---
title: Markdown Style Guide
description: Every construct alpha's Markdown-as-content parser understands, in one file, as a build-time test fixture.
route: /markdown-style-guide
---

# Markdown style guide

This page exists to exercise `content/markdown.py`'s full construct
table in one place -- a build-time fixture, not reader-facing prose.
If a future `arklight` upgrade changes how any of these render, a
rebuild of this page is the fastest way to see it.

## Inline constructs

A paragraph can hold **bold**, *italic*, and `inline code` all at
once, plus a [link back to the home page](/) and an
[external link](https://arklight.horizonarkstudio.workers.dev/) in
the same run.

## Cross-linking between Markdown pages

This line links to [the original Markdown demo](./markdown-demo.md),
a relative `.md` link in the same `content/` directory -- Stage M4
should rewrite it to that page's own route rather than leaving the
`.md` extension in the output.

## Lists

Unordered:

- Headings, `#` through `######`
- Emphasis and inline code
- Links, images, lists, tables

Ordered:

1. Parse the front matter
2. Parse the body into IR nodes
3. Hand the tree to the normal compiler pipeline

## A local image

The on-disk spelling for an image referenced from a top-level
`content/` file, resolved against `assets/`:

![ARKlight logo](../assets/arklight-logo.png)

## A blockquote

> Markdown-as-content is not Python-page parity -- it's the construct
> table above, styled by `ark-md-*` hooks, and nothing more.

## A fenced code block

```python
# language info strings are read and then discarded --
# there's no schema slot for them yet.
print("built from content/markdown-style-guide.md")
```

## A table

| Construct | IR node(s) |
|---|---|
| Heading | `Heading(level=1..6)` |
| Fenced block | `Pre(Code(...))` |
| Table | `Table`/`TableHead`/`TableBody`/... |

---

The horizontal rule above this line is its own construct, not a
section break added by the renderer.
