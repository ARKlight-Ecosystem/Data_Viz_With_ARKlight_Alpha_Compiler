---
title: Draft Check
description: Should never appear in a build -- draft:true test fixture.
draft: true
---

# This should never be built

If this page's route ever appears in `arklight build`'s output listing,
or an `assets`/HTML file for it ever lands on disk, `draft: true`
handling has regressed. It is intentionally left out of
`content/routes.py` and `site.py`'s `_MARKDOWN_DISCOVERED_ROUTES` --
a draft page gets no route at all, so there is nothing to list.
