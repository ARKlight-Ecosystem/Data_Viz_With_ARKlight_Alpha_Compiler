# ARKlight `main` vs. `alpha` compatibility log

This project originally targeted ARKlight's **`alpha` branch**, which was
ahead of `main` and not what a default clone or released package gave
you. At the time this was first built:

| | `main` | `alpha` (used here) |
|---|---|---|
| Version | v0.041 | v0.043 |
| `Site.style(name, rules)` (custom CSS classes) | No | Yes |
| `arklight search <n>` / `arklight --help` | No | Yes |
| `Page(...)` head metadata (`description`, `favicon`, `og_*`) | No | Yes |
| `Backend.postprocess(...)` hook | No | Yes |
| Reactive-core vdom staging (Stage 1-2 of 8) | No | Yes |

None of that was a criticism of `main` -- `alpha` is simply where active
development lands first. It just meant this site wouldn't build against
a `main` checkout or a PyPI install that predated these features.

**Re-verified later:** `alpha` had moved to v0.436, `main` to v0.42.3 --
every `alpha`-only feature above was still alpha-only.

**Re-verified again, against a real feature regression in the table
itself:** `alpha` at v0.062, `main` at v0.54.0. `Site.style`, `Page(...)`
head metadata, and `arklight search`/`--help` were now on **both**
branches -- `main` had caught up, so those rows stopped distinguishing
the two. What `main` still didn't have, confirmed by reading `main`'s own
`arklight/api.py` directly: `component(...)`/`Prop`/`ComponentState`, the
v0.060 "user-defined, reusable components" milestone, including
component-owned `state=`. This project's `/playground` page uses exactly
that, so it became the real reason this project still required `alpha`.

A smaller finding from the same pass: `Predicate`/`Show`/`Computed`/
`Derive` existed in `arklight/api.py` on both branches, but neither
branch's `arklight/__init__.py` re-exported them -- `from arklight import
Predicate` raised `ImportError` on a real `alpha` v0.062 install. This
project imported them from `arklight.api` directly instead. Also found
while building `/playground`: a component's own `state=` only gets its
`Bind`/`on_click=Action.*`/`bind_class=`/`bind_value=` references
rewritten onto its namespaced state key -- a `Show(Predicate.gt(...))`
referencing that same component-owned state failed a real build with
"references state 'count', which isn't declared on this page." Not a
docs gap, just easy to miss until you hit it.

**Re-verified at alpha v0.066, `main` v0.54.1 and PyPI v0.54.1.** Every
module in this project now opens with ARKlight's `# include
<stdlib.ARKlight>` preamble -- the documented authoring style, replacing
the older `from arklight import ...`.

**Re-verified against current `main` (PyPI 0.70.2) and current `alpha`
(0.70.6, now mirrored in its own `ARKlight-Alpha` repo rather than a
branch of `ARKlight`).** This pass went further than `hasattr` checks:
both were installed clean and the site was built end-to-end against
each.

- `component`/`Prop`/`ComponentState` are now present on **both**
  channels, confirmed by import and by a successful `/playground` and
  `/bundle-size` build. The compatibility guard this project used to
  carry (`services/compatibility.py`) has since been removed entirely --
  a gate that can no longer be correct in either direction (it might
  wrongly block a now-working `main`, or wrongly pass an install missing
  something else) was worse than just letting the build run and fail on
  its own terms if something's actually missing.
- The one real remaining difference, found by diffing `arklight/`
  between fresh clones of `ARKlight` and `ARKlight-Alpha` directly:
  alpha ships an extra `seo` backend (`robots.txt`, `og-image.svg`).
  Cosmetic for this project -- nothing here depends on those files
  existing.
- **A real, reproducing bug was found on both channels equally:** a
  clean build of this repo failed with `site.style('card', ...) collides
  with a built-in utility class of the same name`. ARKlight's base
  stylesheet now ships `.card` and `.nav` as built-in utility classes,
  and `site.style()` now hard-fails on an undeclared name collision
  instead of silently merging. Not an `alpha`-vs-`main` issue -- it broke
  either install equally. Fixed by adding `allow_redefine=True` to the
  relevant calls in `services/styles.py`.

Net effect, as of that pass: there was no feature this project needed
that only one channel provided. `pip install arklight` was a fully
supported path. That has since changed again -- see the main README's
"Which ARKlight this needs" for the current, live answer.

## The license-acceptance gate's own history

`main`'s `pip install -e .` refused to build at all until its license
terms were accepted -- `pip install -e . --config-settings=yes-i-agree-to-arklight-license=1`,
or `ARKLIGHT_ACCEPT_LICENSE=1` set in the environment, after actually
reading `LICENSE` first. Confirmed by running the install and reading
the message it printed, not inferred.

That gate later spread to `alpha` too: `alpha`'s `pip install -e .` gates
on the same terms, and the `arklight` CLI itself additionally refuses to
run non-interactively (e.g. in CI) without `ARKLIGHT_ACCEPT_LICENSE=1`
in the environment -- two separate checks, not one. This repo's CI
workflow sets it for both.
