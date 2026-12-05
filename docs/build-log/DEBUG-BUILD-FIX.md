# `arklight build --debug` pass: one real bug found and fixed

A real `--debug` build (not a dry-read of the source) against this
repo's own `site.py`, on a clean install of `ARKlight-Alpha` 0.70.6,
failed immediately:

```
arklight.compiler.pipeline.CompileError: Error while running site.py:
cannot import name 'LIGHT_THEME' from 'content.theme'
```

## Root cause

Two consecutive commits ("Bringing the site to modern standard update
part 9", then "Bringing the site docs upto date, part 4") relocated
this project's design-token data (`THEME`/`LIGHT_THEME`, ~160 lines)
out of `services/theming.py` and into `content/theme.py` -- a correct,
intentional move, since `content/theme.py` is the right home for pure
data and `services/theming.py` for the function that maps it to
`Site(...)` options.

The second commit, however, didn't stop there: `content/theme.py`'s
freshly-relocated `THEME`/`LIGHT_THEME` content was itself clobbered,
replaced wholesale by a near-duplicate of `services/theming.py`'s own
`site_options()` function (right down to the docstring). Nothing
imports `site_options` from `content.theme` -- `site.py` only ever
imports `THEME`/`LIGHT_THEME` from there, and gets `site_options` from
`services.theming` -- so this wasn't a second valid copy, it was dead
code sitting where the real design tokens used to be, and `site.py`'s
own `from content.theme import LIGHT_THEME, THEME` had nothing left to
import.

## Fix

- `content/theme.py` restored to the last commit where it genuinely
  held `THEME`/`LIGHT_THEME` (pre-clobber), confirmed by
  `git log -p --follow` against both files to establish which one was
  supposed to hold which content after the "part 9" relocation.
- `services/theming.py`'s `site_options()` was *also* carrying a
  smaller, non-crashing version of the same drift: `site_config.py`'s
  own docstring says `SITE_EXTRA_OPTIONS` (`button_text`/`grid_min`/
  `stack_space`) replaced three literals that "used to live inside
  services/theming.py's site_options()" -- but `services/theming.py`
  was never actually updated to read it, so the dict sat there unused
  while the three values stayed hardcoded a second time. Fixed to
  import and spread `SITE_EXTRA_OPTIONS`, matching what `site_config.py`
  already claims is true.

## Verified

- `ARKLIGHT_ACCEPT_LICENSE=1 arklight build site.py -o ARK --debug`:
  clean build, 32 files written, asset check passed (11/11), link
  check passed (260/260 internal links resolve). Only output is the
  five already-documented, already-accepted `css-media-queries`
  experimental-feature banners (see `PAIN-POINTS.md` -- known noise,
  not a new issue).
- `--ark-accent: #e21f2b;` (the real brand red, not the base
  stylesheet's generic default) confirmed present in the built
  `styles.css`, i.e. the restored `THEME` dict is actually reaching
  the page.
- `grep` for `Error`/`Traceback` across the built HTML turns up only
  this site's own content about TypeScript/ARKlight error handling
  (`/faq`, `/changelog`, `/type-checking`), not build failures.

No other `--debug` issues surfaced on this pass.
