<table width="100%">
<tr>
<td width="180" valign="middle" align="center">

<img src="https://raw.githubusercontent.com/ARKlight-Ecosystem/ARKlight/main/ARKlight-logo.png" alt="ARKlight">

</td>
<td valign="middle">
<div align="center">

# ARKlight vs. Traditional Frontend Frameworks

**A small comparison site built *in* ARKlight, *about* ARKlight — eleven static pages (bundle-size and adoption charts, a feature table, a TypeScript-vs-ARKlight type-checking comparison, methodology, and an honest verdict page) built entirely from Python, with no hand-written HTML/CSS/JS, shipped as a single sealed `.ark` bundle.**

Motto: **The Site Is the Argument**

[![Built with](https://img.shields.io/badge/built%20with-ARKlight%20alpha-3776AB?style=flat-square&logo=python&logoColor=white)](https://github.com/ARKlight-Ecosystem/ARKlight/tree/alpha)
[![Deploy](https://img.shields.io/badge/deploys%20to-Cloudflare%20Workers-F38020?style=flat-square&logo=cloudflare&logoColor=white)](#deploying-to-cloudflare-workers)
[![Bundle](https://img.shields.io/badge/offline-.ark%20bundle-181717?style=flat-square&logo=github)](ARK/arklight-vs-frontend.ark)
[![Part of](https://img.shields.io/badge/part%20of-ARKlight%20Ecosystem-181717?style=flat-square&logo=github)](https://github.com/ARKlight-Ecosystem)

</div>
</td>
</tr>
</table>

---

It exists as a working example of what ARKlight can and can't do, not
just a write-up describing it. **Note on the paragraph this replaces:**
earlier revisions pointed to a `PLAN.md` for the design brief, frozen
dataset, and source list — that file is not present in this checkout
(confirmed directly: no `PLAN.md` anywhere in the working tree, shallow-
clone history notwithstanding, since a shallow clone still contains the
full HEAD working tree). The dataset itself still exists and is still
the single source of truth, just under a different name than this
README claimed: `content/sources.py` plus the individual `content/*.py`
modules (`adoption.py`, `bundle_size.py`, `type_checking.py`, etc.) are
what `site.py` and `generate_assets.py` actually import from today. Both
`PLAN.md` references below are updated to point there instead of to a
file that no longer resolves.

## ⚠️ Built against ARKlight's `alpha` branch, not `main`

**Current status, verified directly today (see the final entry in this
log below for the full account): this blanket claim is now out of
date.** This project builds end-to-end against a clean
`pip install arklight` (current PyPI main-line, `0.70.2`) as well as
`alpha` (`0.70.6`) -- both actually run, not just checked for
`hasattr`. The one thing that *did* briefly break both builds was
unrelated to `alpha`-vs-`main` entirely: a real style-collision bug in
`services/styles.py`, now fixed (see below). The table immediately
below is kept as the original historical snapshot, same as the rest of
this section's append-only log -- read the bottom entry first if you
only read one.

This project originally targeted ARKlight's **`alpha` branch**, which
was ahead of `main` and was **not** what you'd get from a default
clone or a released package. Concretely, at the time this was built:

| | `main` | `alpha` (used here) |
|---|---|---|
| Version | v0.041 | v0.043 |
| `Site.style(name, rules)` (custom CSS classes) | No | Yes |
| `arklight search <name>` / `arklight --help` | No | Yes |
| `Page(...)` head metadata (`description`, `favicon`, `og_*`) | No | Yes |
| `Backend.postprocess(...)` hook | No | Yes |
| Reactive-core vdom staging (Stage 1-2 of 8) | No | Yes |

None of this is a criticism of `main` -- `alpha` is simply where active
development lands first. But it means **this site will not build
against a `main`-branch checkout or an `arklight` install from PyPI**
if one predates these features. If you're cloning ARKlight yourself to
run this project, clone the `alpha` branch specifically:

```bash
git clone --branch alpha https://github.com/ARKlight-Ecosystem/ARKlight.git
cd ARKlight
pip install -e .
```

Then check `arklight/__init__.py`'s `__version__` (or `pyproject.toml`)
reads `0.043` or later before building this project. If ARKlight has
since merged `alpha` into `main`, or moved further ahead, treat the
table above as a snapshot of what was true when this project was
built, not a live diff.

**Re-verified against ARKlight's `alpha`/`main` HEAD some time later:**
`alpha` had moved to `v0.436` and `main` to `v0.42.3` -- both far past
the versions in the table above, and every `alpha`-only feature this
site depends on (`Site.style`, `Page(...)` head metadata,
`Backend.postprocess`) was still present and still absent from `main`
respectively, so the compatibility guard below still does its job
unmodified. The one thing that *did* change in the interim is the
license-acceptance gate, covered in its own section below.

**Re-verified again, this time against a real feature regression in
this table itself:** `alpha` is now at `v0.062`, `main` at `v0.54.0`
(both re-cloned and re-checked directly, not assumed). `Site.style`,
`Page(...)` head metadata, and `arklight search`/`--help` are now
present on **both** branches -- `main` caught up, so none of those
rows still distinguish the two. What still doesn't exist on `main` at
all, confirmed by grepping `main`'s own `arklight/api.py` rather than
inferring from an old table, is `component(...)`/`Prop`/
`ComponentState` -- the `v0.060` "user-defined, reusable components"
milestone, including component-owned `state=`. This project's
`/playground` page (`pages/playground.py`) now uses exactly that
(`component(state={...})` for independently-instanced cards and
counters), so it's the real reason this project still requires
`alpha` -- not the older `Site.style`/head-metadata rows, which are
now table stakes on either branch. `services/compatibility.py`'s
guard has been updated to check for `component`/`Prop`/
`ComponentState` instead of `Site.style`, and was verified directly
against both a real `alpha` v0.062 install (passes) and a real `main`
v0.54.0 install (fails with a clear message, not a raw
`AttributeError`).

One more thing found this pass, not previously documented: `Predicate`/
`Show`/`Computed`/`Derive` (used on `/bundle-size`'s interactive
budget checker) are implemented in `arklight/api.py` on **both**
branches, but **neither** branch's `arklight/__init__.py` re-exports
them -- `from arklight import Predicate` raises `ImportError` on a
real `alpha` v0.062 install, confirmed directly. This project imports
them from `arklight.api` directly instead (see the top of
`pages/bundle_size.py` and `pages/playground.py`), and doesn't rely on
this guard to catch it, since `hasattr(arklight, ...)` can't
distinguish "not implemented" from "implemented but not exported" --
worth re-checking this import path once a future ARKlight release
closes that `__init__.py` gap.

Also found and fixed while building `/playground`'s refactor: a
component's own `state=` only gets its `Bind(...)`/`on_click=Action.*`/
`bind_class=`/`bind_value=` references rewritten onto its namespaced
state key -- a `Show(Predicate.gt(...))` referencing that same
component-owned state fails a real build with "references state
'count', which isn't declared on this page". Not a docs gap (the
docs' own "Component-owned state" section only ever lists those four
reference kinds as supported), but easy to miss until it's tried.
`pages/playground.py`'s `Counter()` docstring covers this in detail;
`pages/bundle_size.py`'s budget checker uses `Predicate.gt/lt/equals`
against page-level `State`/`Computed` instead, where it's fully
supported.

**Re-verified at alpha `0.066` (`08f30f6`), `main` `0.54.1` and PyPI
`0.54.1`.** Every project module now opens with ARKlight's
`# include <stdlib.ARKlight>` preamble (the documented authoring
style; `from arklight import ...` is retired), which also retired the
`from arklight.api import ...` workaround for `Predicate`/`Show`/
`Computed`/`Derive`. Building before and after that change gives the
same 16 files, byte-identical apart from `sbom.txt`'s build timestamp.
Note that `alpha` has no `v0.067` release yet: it reports `0.066`, with
the first piece of the `v0.067` slot (`Provider`, stage 3/6) already in.

**Re-verified today against current `main` (PyPI `0.70.2`) and current
`alpha` (`0.70.6`, same commit as the dedicated `ARKlight-Alpha` repo --
the two are mirrors of each other now, not two different things).**
This pass went further than `hasattr` checks: both were installed clean
(`pip install arklight==0.70.2` in one venv, a fresh `alpha` clone +
`pip install -e .` in another) and the actual site was built
end-to-end against each.

- `component`/`Prop`/`ComponentState` -- the feature
  `services/compatibility.py`'s guard existed to check -- are now
  present on **both** channels, confirmed by import and by a
  successful build using them (`/playground`, `/bundle-size`). Main
  caught up again, the same pattern as `Site.style`/head-metadata
  before it. The guard's hard `SystemExit` has been removed; it's now
  an informational print, because a gate that can no longer be correct
  in either direction (it might wrongly block a now-working `main`, or
  wrongly pass an install that's missing something else entirely) is
  worse than reporting what's actually installed. See the module
  docstring in `services/compatibility.py` for the full reasoning.
- The one real difference left, found by diffing `arklight/` between
  fresh clones of `ARKlight` and `ARKlight-Alpha` directly rather than
  trusting either README: alpha ships an extra `seo` backend
  (`robots.txt`, `og-image.svg` appear in the build output; main's
  build doesn't produce them). Cosmetic for this project -- nothing in
  `pages/` or `content/` depends on those files existing.
- **A real, currently-reproducing bug was found in the process, on
  both channels equally:** a clean build of this exact repo failed on
  **both** `main` and `alpha` with `site.style('card', ...) collides
  with a built-in utility class of the same name`. ARKlight's base
  stylesheet (`arklight/backend/css/base_stylesheet.py`) now ships
  `.card` and `.nav` as built-in utility classes -- neither existed, or
  at least wasn't enforced this strictly, when `services/styles.py`'s
  glass re-skin was written, and `site.style()` now hard-fails on an
  undeclared name collision instead of silently merging. This wasn't
  an `alpha`-vs-`main` issue at all; it would have broken either
  install. Fixed by adding `allow_redefine=True` to both calls in
  `services/styles.py` -- the file's own comments already describe
  wanting exactly that layered-merge behavior, so this is the intended
  opt-in the error message asks for, not a workaround. Verified by a
  full rebuild on both channels afterward: both now produce a complete
  `ARK/` (`main`: 19 files; `alpha`: 21, the 2 extra being the `seo`
  backend's output), with no further errors.

Net effect: **there is currently no feature this project needs that
only one channel provides.** Pick `alpha` if you want the `seo`
backend's two extra files; otherwise `pip install arklight` is a fully
supported, verified path today, which it was not when this section was
first written.

## The `/type-checking` page

Compares what a failed authoring-time check does to the build in
TypeScript and in ARKlight. TypeScript's side comes from
`microsoft/TypeScript-website` (pinned in `content/type_checking.py`) and
is re-run on a real `tsc` 6.0.2; ARKlight's side is measured on the
alpha compiler. Every figure is frozen in `content/type_checking.py`,
and `tools/check_type_checking_data.py` re-derives each one from its
source and exits non-zero if any has drifted:

```bash
ARKLIGHT_ACCEPT_LICENSE=1 python tools/check_type_checking_data.py \
    --typescript-website ../TypeScript-website --tsc path/to/tsc
```

`--tsc` is optional; without it the two `tsc` behavioral probes are
reported as skipped, not passed. The strict-family chart
(`assets/strict-family-growth.png`) is drawn by `generate_assets.py`
like the others.

## What's in this repo

**Updated against the actual current tree** -- the table this replaces
described an earlier, flatter layout (a single top-level `data.py`, a
single `site.py` with "six pages," and a `PLAN.md`) that no longer
matches what's checked in. The site has since grown into a real
multi-package layout and eleven pages; the table below is what's
actually on disk now.

```
content/              Frozen dataset AND per-page copy, split by
                       concern instead of one data.py -- sources.py
                       (citations), theme.py, type_checking.py, and
                       one module per page's content (adoption.py,
                       bundle_size.py, changelog.py, faq.py,
                       features.py, getting_started.py, playground.py,
                       routes.py). Single source of truth; pages/* and
                       generate_assets.py both import from here.
pages/                 The actual ARKlight site: eleven pages (one
                       module each -- home, adoption, architecture,
                       bundle_size, changelog, faq, getting_started,
                       methodology, playground, type_checking,
                       verdict), all Python, using Table/Meter/Picture/
                       Details and friends from the ARKlight component
                       vocabulary.
components/            Shared, hand-written presentational helpers
                       reused across pages -- cards.py, layout.py,
                       meters.py, tables.py.
services/              compatibility.py (the alpha/main guard below),
                       styles.py, theming.py.
site.py                Thin entry point: wires pages/ and components/
                       together into one Site().
generate_assets.py    One-off matplotlib script. Not part of
                       ARKlight -- ARKlight never touches matplotlib
                       directly, it only ever sees the finished PNGs
                       this script drops into assets/.
docs/CONTAINER-WIDTH-BUG.md   The one standalone design/bug note that
                       does exist in this checkout -- see it directly;
                       there is currently no PLAN.md (see the note at
                       the top of this README).
ARK/arklight-vs-frontend.ark   Final build output -- a sealed ARK
                       Bundle. Double-click/open it directly in a
                       browser; it renders like a normal page even
                       though the rest of the site's files are
                       archived (encrypted) alongside it.
```

## Building it yourself

```bash
./build.sh
```

Runs, in order: chart generation (`generate_assets.py`), `arklight
build site.py -o ARK`, then an *optional* `arklight pack` into
`arklight-vs-frontend.ark`. `site.py` itself checks the installed
ARKlight at import time (see "Compatibility guard" below) and exits
with a clear message rather than a raw traceback if it's not the
`alpha` branch. If you'd rather run the three steps by hand:

```bash
python generate_assets.py                        # needs matplotlib
arklight build site.py -o ARK --verbose           # needs alpha ARKlight
arklight pack ARK -o arklight-vs-frontend.ark     # optional, see below
```

### Compatibility check (what happens if you `pip install arklight`)

**Updated -- this used to say `pip install arklight` can't build this
site. That's no longer true, verified directly, not assumed.**
`arklight` is published on PyPI at `0.70.2` as of this check, which is
the current `main`-line release, and it **does** have `component(...)`,
`Prop`, and `ComponentState` -- confirmed both by `hasattr` on a real
import and by actually running `arklight build site.py -o ARK` to
completion against a clean install. Either install path works today:

```bash
pip install arklight                              # current PyPI main-line -- works
# or, for the extra seo-backend output (robots.txt, og-image.svg):
git clone --branch alpha https://github.com/ARKlight-Ecosystem/ARKlight.git
cd ARKlight && pip install -e . --config-settings=yes-i-agree-to-arklight-license=1
```

`site.py` opens with a small compatibility check
(`services/compatibility.py`) that inspects whatever ARKlight *is*
installed and now **prints what it found instead of gating the
build** -- its original job (fail fast if `component`/`Prop`/
`ComponentState` are missing) no longer has anything to catch, since
both channels have them. Verified directly, in clean environments:

- **`alpha` installed** -- prints version/channel plus a note that the
  `seo` backend will add two extra output files.
- **`main` (PyPI wheel) installed** -- prints version/channel and that
  this is a supported path; build proceeds and completes normally,
  where it used to `SystemExit` here.

One more thing found while testing this: **`main`'s own `pip install
-e .` refuses to build at all** until you accept its license terms --
either `pip install -e . --config-settings=yes-i-agree-to-arklight-license=1`
or `ARKLIGHT_ACCEPT_LICENSE=1 pip install -e .` (read `LICENSE` in the
ARKlight repo first). This is a real, reproducible gate in `main`'s
build backend, not something inferred -- confirmed by actually running
the install and reading the message it prints. `data.py`'s
`PYPI_FINDING` entry records a related claim (a license-acceptance
gate in a PyPI-distributed wheel). That was unconfirmed when this was
written; it is confirmed now -- the PyPI 0.54.1 wheel contains
`arklight/cli/license_gate.py` and references
`ARKLIGHT_ACCEPT_LICENSE` -- so the two are the same gate, not two.

**Update, re-verified against a later ARKlight `alpha` checkout: this
is no longer `main`-only.** `alpha`'s `pip install -e .` now gates on
the same `--config-settings=yes-i-agree-to-arklight-license=1` /
`ARKLIGHT_ACCEPT_LICENSE=1` terms, *and* the `arklight` CLI itself
additionally refuses to run non-interactively (e.g. inside `build.sh`
or CI) without `ARKLIGHT_ACCEPT_LICENSE=1` set in the environment --
two separate checks, not one. `build.sh` and
`.github/workflows/deploy.yml` in this repo both set/require it now.
If you're on an `alpha` checkout old enough to predate this gate, you
won't hit either check -- treat this note the same way as the version
table above, a snapshot rather than a live diff.

### `.ark` bundle failures -- ARK/ is always the fallback

`arklight pack` is the last, optional step in `build.sh`, and its
failure is **not fatal**. If sealing breaks for any reason -- a future
ARKlight release changing the archive format, a filesystem issue, an
edge case `arklight pack` doesn't handle yet -- `build.sh` prints a
warning and exits `0` anyway, because the actual deployable output is
`ARK/` (real files: `index.html`, `styles.css`, `arklight.js`,
`assets/*.png`), not `arklight-vs-frontend.ark`. The `.ark` file is a
single-file convenience artifact for local/offline viewing; it was
never meant to be what a static host serves. This was tested directly
by forcing a pack failure (making the output path unwritable) and
confirming `ARK/index.html` still built and `build.sh` still exited
cleanly.

## Deploying to Cloudflare Workers

This repo includes `wrangler.jsonc`, already pointed at `./ARK` as
static assets -- no Worker script needed, this is a pure static site.

```bash
# 1. Build first (produces ./ARK)
./build.sh

# 2. Install Wrangler if you don't have it, then deploy
npx wrangler deploy
```

That uploads everything in `ARK/` to Cloudflare's edge and prints a
`*.workers.dev` preview URL. `wrangler.jsonc`:

```jsonc
{
  "name": "arklight-vs-frontend",
  "compatibility_date": "2026-08-04",
  "assets": {
    "directory": "./ARK",
    // ARKlight's Link() already emits real relative "page.html"
    // hrefs at build time. "none" was tried here to serve them at
    // their literal path with zero rewrite/redirect layer -- but
    // "none" also disables Cloudflare's "/" -> "/index.html"
    // mapping entirely, which 404s the site's own root URL. Back to
    // Cloudflare's default, "auto-trailing-slash": internal *.html
    // links still work (one extra 307 redirect to the extensionless
    // URL), and "/" resolves correctly. Confirmed by deploying with
    // "none" first and hitting a live 404 on the root path before
    // switching this back.
    "html_handling": "auto-trailing-slash",
    "not_found_handling": "404-page"
  }
}
```

### Deploying via the Cloudflare dashboard (git-connected, no local Wrangler needed)

An alternative to the CLI/`deploy.yml` paths below: Cloudflare's dashboard
can connect directly to this GitHub repo and rebuild/redeploy on every
push, with no Actions workflow or local `wrangler` install required.

1. Cloudflare dashboard -> **Workers & Pages** -> **Ship something new** ->
   **Continue with GitHub** -> select this repo.
2. **Build command**:
   ```
   git clone --branch alpha https://github.com/ARKlight-Ecosystem/ARKlight.git /tmp/ARKlight && pip install -e /tmp/ARKlight && pip install matplotlib && bash build.sh
   ```
   (Cloudflare's Workers Builds image preinstalls Python/pip, so this
   runs with no extra setup -- verified directly, see the build log
   excerpt below.)
3. **Deploy command**: `npx wrangler deploy` (default -- matches
   `wrangler.jsonc` above).
4. **Root directory**: leave as the repo root (`wrangler.jsonc` lives
   there).
5. No environment variables/secrets needed for this path -- the
   dashboard's own GitHub connection handles auth, unlike the
   `deploy.yml` path below which needs the two repo secrets.
6. Confirm **Settings -> Builds -> Production branch** matches the
   branch you actually push to (`main`). Every push to that branch
   then auto-rebuilds and redeploys with no further action -- to force
   a rebuild of the current latest commit without a new push, use
   **Deployments -> Retry deployment** (or **Create deployment** to
   pick a specific branch/commit).

Verified end-to-end against this exact repo: build completed in ~30s
(ARKlight `alpha` clone + install, matplotlib install, chart
generation, `arklight build`, optional `arklight pack`), then
`npx wrangler deploy` uploaded 12 files and printed a live
`*.workers.dev` URL. First deploy 404'd on `/` specifically because of
the `html_handling: "none"` issue documented above -- fixed by editing
`wrangler.jsonc` on GitHub directly and letting the push auto-redeploy,
no rebuild trigger needed.

## Automated deploys (`.github/workflows/deploy.yml`)

Pushing to `main` clones ARKlight's `alpha` branch fresh, installs it,
runs `build.sh`, and deploys via `cloudflare/wrangler-action@v3`. Two
repo secrets are required (GitHub -> Settings -> Secrets and variables
-> Actions):

- `CLOUDFLARE_API_TOKEN` -- Cloudflare dashboard -> My Profile -> API
  Tokens -> "Edit Cloudflare Workers" template.
- `CLOUDFLARE_ACCOUNT_ID` -- Cloudflare dashboard sidebar, Workers &
  Pages overview.

The workflow deliberately does **not** try `pip install arklight` --
PyPI's release is the `main` line, which lacks the `component(...)`
API this site uses, so that command would install something that can't
build it. It clones `alpha` and `pip install -e`'s it instead, the same
as the manual instructions above. Tested end-to-end
in a clean, disposable venv + fresh clone before being committed here
(clone alpha -> install -> install matplotlib -> `bash build.sh`),
not just written and assumed to work.

### A note on an alternative build script

An earlier draft of this pipeline (a `build.py` using
`hasattr(arklight, "backend")`-style introspection to detect `alpha`
vs. stable, plus a Cloudflare Worker script forcing
`Content-Disposition: attachment` on the `.ark` download) was tested
against the real package and reverted. Two concrete problems, checked
directly rather than assumed:

- The introspection returned `False` on *both* branches --
  `hasattr(arklight, "backend")` is `False` even right after `import
  arklight` on a real `alpha` install, since Python doesn't bind a
  submodule onto a package unless something already imported it.
- Forcing `Content-Disposition: attachment` on the bundle download
  reproduces the original Android bug on purpose -- it forces a
  download to a file type the OS still has no app registered for. The
  fix that's actually in this repo does the opposite: `Content-Type:
  text/html` + `Content-Disposition: inline`, so the browser renders
  it instead of downloading it (see "The mobile 'no app to open
  this' problem" above).

Only `ARK/` is deployed -- the sealed `arklight-vs-frontend.ark` bundle
gets included *inside* `ARK/` too (see next section), rather than
uploaded separately, so it's served over real HTTP like everything
else on the site.

### The mobile "no app to open this" problem, and how it's actually fixed

Distributing the raw `.ark` file for someone to download and
double-click relies on their OS recognizing the `.ark` extension and
handing it to a browser -- desktop OSes are often permissive enough
that this works, but on Android there's no registered app for an
unrecognized extension, so the download just sits there with no
"Open with Browser" option. That's a real, reported failure mode, not
a hypothetical one.

The fix isn't a workaround on the phone -- it's not relying on file
association at all. `build.sh` now:

1. Copies the packed bundle into `ARK/arklight-vs-frontend.ark`, so
   it's served over HTTP once deployed, not handed to the OS as a
   downloaded file.
2. Writes `ARK/_headers` (Cloudflare's [custom-headers convention](https://developers.cloudflare.com/workers/static-assets/headers/))
   forcing `Content-Type: text/html` (and `Content-Disposition:
   inline`) specifically on that path:

   ```
   /arklight-vs-frontend.ark
     Content-Type: text/html
     Content-Disposition: inline
   ```

   This works *because* the `.ark` polyglot's front matter is real,
   valid HTML from byte zero, by design (see ARKlight's own README,
   "ARK Bundle"). Wrangler would otherwise guess a generic
   `application/octet-stream` for an unrecognized extension, which is
   exactly what triggers the download-with-no-viewer behavior on
   Android. Forcing `text/html` makes any browser -- desktop or
   mobile -- render it directly in-tab, the moment it's requested over
   HTTP, no OS file-type association involved at all.
3. Links to it from the site's footer ("Download offline bundle
   (.ark)") -- verified in `ARK/index.html`:
   `<a href="arklight-vs-frontend.ark" class="source-note">`.

**Graceful degradation, tested directly:** if `arklight pack` fails
(see the section above), `build.sh` skips steps 1-2 entirely --
`ARK/_headers` and the copied bundle simply aren't written. The
footer's link is still there (it's baked into every page by
`site.py`), but it now resolves through Cloudflare's own
`not_found_handling: 404-page` into a normal, in-browser 404 -- not a
phone-native "no app can open this" dead end. Confirmed by forcing a
real pack failure and inspecting `ARK/`: no `_headers`, no bundle, but
`ARK/index.html` (and the rest of the site) still built and deployed
cleanly.

## The constraint that shapes the whole site

ARKlight has no live charting library and never will -- accepting
arbitrary JS/HTML is a permanent non-goal, not a current gap. So "data
visualization" here comes from exactly two places ARKlight actually
supports: pre-rendered matplotlib PNGs (the bar and pie charts, dropped
into `assets/` and embedded with `Picture`/`Image`), and native
zero-JS widgets ARKlight already has schema support for (`Meter`/
`Progress`, used for the KPI strip). Both are deliberate -- the site
itself demonstrates ARKlight's real ceiling rather than just
describing it. Full reasoning was originally `PLAN.md` Section 1; that
file isn't in this checkout (see the note at the top of this README),
but the same constraint is restated directly on the site's own
Methodology page (`content/sources.py`, `pages/methodology.py`).

## Notes from building this

Some honest, specific observations from actually building a multi-page
site in ARKlight's `alpha` branch, worth keeping alongside the code
rather than filing away:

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
- The schema (`arklight/ir/schema.py`) is small enough to read once
  and then *know*, with certainty, every component's required props
  and nesting rules for the rest of the build -- rather than working
  from statistical pattern-matching against a large, only-partly-
  relevant training corpus (the way generating React/Vue/Svelte code
  from memory tends to work).

**What had a real cost:**
- The chart workaround (matplotlib PNGs, generated offline, then
  wired in as static images) is a genuine two-step process, not a
  stylistic choice -- there's no inline, live `<BarChart data={...}>`
  equivalent, and there won't be, per ARKlight's own non-goals.
- Hit one non-obvious bug specific to ARKlight's two-phase execution
  model: `from data import X` inside a page function behaved
  differently than the same import at module level, because the site
  file's top-level code and its page functions run in different
  compiler stages. Nothing about knowing Python in general predicts
  that -- it came from reading the traceback and reasoning about
  ARKlight's loader specifically, not from recalling a known pattern.

Net take: for a task like this one -- static pages, tables, and
pre-computed data, no live interactivity -- ARKlight's closed-
vocabulary ceiling was rarely a real constraint, except at the charts.
A task that needed genuine client-side interactivity would look
different, and would probably lean on `v0.044`'s in-progress reactive-
core work (see the main ARKlight repo's `docs/DESIGN-NOTES.md`) rather
than this project's approach.

## Sources

The full list -- Stack Overflow Developer Survey 2025, State of JS
2025, js-framework-benchmark, and ARKlight's own repo docs -- used to
live in `PLAN.md` Section 2d; that file isn't in this checkout (see the
note at the top of this README). The citations themselves weren't
lost, just moved: [`content/sources.py`](./content/sources.py)'s
`SOURCES` list is the live version of the same section today, confirmed
directly -- its own docstring still reads `"""PLAN.md Section 2d --
Methodology page sources..."""`, a fossil of exactly the move this
README is now catching up to. ARKlight's own bundle-size
figures were measured directly during this build, not sourced from an
article; the exact commands are documented on the site's own
Methodology page.
