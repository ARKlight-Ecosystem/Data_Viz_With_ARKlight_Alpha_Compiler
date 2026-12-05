---
title: Nested Route Check
description: No explicit `route:` -- its path under content/ should derive /notes/nested-route-check.
---

# Nested route check

This file has no `route:` line in its front matter, so its route
should be derived from its path under `content/`:
`content/notes/nested-route-check.md` becomes `/notes/nested-route-check`.
It exists to confirm directory-derived routing still works, not just
the explicit `route:` override every other Markdown page on this site
uses.

A link back to the [style guide](../markdown-style-guide.md) from one
directory level down, to confirm the `.md`-link rewrite also resolves
correctly across a directory boundary, not just within one.
