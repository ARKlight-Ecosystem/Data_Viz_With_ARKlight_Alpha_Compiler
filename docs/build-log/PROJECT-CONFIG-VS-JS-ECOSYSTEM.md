# Does ARKlight have a `next.config.js`-style project config? (And why `arklight.config.py` can't be site_config.py)

Prompted by a real question raised while splitting this project's own
constants out of `components/layout.py`/`content/theme.py`: the JS
ecosystem settled, years ago, on "one canonical, conventionally-named
file at the project root holds the project's cross-cutting decisions"
-- `next.config.js`, `vite.config.ts`, `tailwind.config.js`,
`package.json`'s own `"config"` field, even `package-lock.json` (a
different job -- pinning *dependency* versions for reproducible
installs, not project settings -- but the same instinct: one file,
one name everyone's tooling already knows, checked into the repo).
That's a genuinely good pattern. This logs what's actually true of
ARKlight's version of it, checked against the installed `alpha`
source rather than assumed from the `next.config.js` analogy.

## What's real in ARKlight: `arklight.config.py`

`arklight/config.py` (ARKlight-Alpha, 0.70.6) does exactly what a
`next.config.js` does for **tool policy**: one file, found by a fixed
name next to `site.py`, read by the compiler itself before it does
anything else, holding decisions a project wants to set once rather
than repeat per invocation or per `Site(...)` call --
`live_streaming.host`/`port`, a project-wide `csp.strict_csp`
override, `rei.default_mode` (the no-flag-passed build narration
level), `experimental.heavy_reliance_nudge`, and the bare `overdrive`
flag. `arklight new` scaffolds this file, fully commented out, for
every template (`arklight/cli/templates/_common.py`'s
`ARKLIGHT_CONFIG_PY`) -- the same "ship it disabled, let the project
opt in" posture `tailwind.config.js`'s scaffolded defaults use.

## Where the analogy breaks: it can't *also* be an app-constants file

A `next.config.js` export isn't just read by Next's own build --
`next/config`'s `getConfig()` hands `publicRuntimeConfig` straight to
application code at request time, and nothing stops a project from
`import`-ing `next.config.js` directly for a constant it wants shared.
One file, two audiences: the tool, and the app. `arklight.config.py`
only ever has the first audience, for two separate, both-confirmed
reasons:

1. **The loader throws away everything except `CONFIG`.**
   `arklight.config.load_config()` `exec`s the file into a throwaway
   namespace dict and returns `namespace.get("CONFIG")` -- nothing
   else in that namespace survives the call. A project-specific
   constant sitting next to `CONFIG = {...}` in the same file isn't
   merely unread by the compiler (forward-compatible, like an unknown
   `CONFIG` section) -- it's unreachable by anything, because nothing
   keeps a reference to that namespace once `load_config()` returns.

2. **The name itself collides with the installed package.** Even
   setting (1) aside: `arklight.config.py` sitting at a project's
   root is not a Python *package* (`arklight/config.py` inside an
   `arklight/` directory) -- it's a flat file with literal dots in its
   name, which Python's import system has no notion of importing via
   `import arklight.config`. That statement, written anywhere in this
   project's own `pages/`/`components/`/`content/`, resolves to the
   real, pip-installed `arklight` package's own `arklight/config.py`
   -- the exact module this doc already quotes from
   (`CONFIG_FILENAME`, `load_config`, `ConfigError`) -- because that
   package already owns the `arklight` namespace in `sys.modules`.
   Confirmed directly: `from arklight.config import PRIMARY_NAV_COUNT`
   would raise `ImportError`, not return this project's value, no
   matter what this project's own `arklight.config.py` contains.
   `arklight.parser.loader`'s project-local import hook (`pages/`,
   `components/`, `content/` importing each other) is scoped to the
   project directory and doesn't change this -- it never installs a
   finder for `arklight.config.py` as a project module in the first
   place; `load_config()` reads that file by direct path, outside the
   hook entirely.

So, concretely: `next.config.js` is one file serving two audiences
because JS's module system lets *any* file be `import`ed by anything
that knows its path, with no reserved namespace in the way.
`arklight.config.py` only reaches one of those two audiences --
the compiler -- because its loader discards everything but one key,
and the filename itself is pre-claimed by the installed library in
Python's own import system. Neither is a design flaw exactly; they're
consequences of the two ecosystems' different module-resolution
rules, and ARKlight's own `CONFIG` schema is itself a legitimate,
working instance of the "one file, tool reads it, project opts into
sections" pattern `next.config.js`'s *build-config* half already is.

## The actual gap

What doesn't exist: ARKlight's equivalent of `next/config`'s
`publicRuntimeConfig` -- a sanctioned way for one config file's values
to reach both the compiler *and* ordinary project code. Today that's
two files by necessity, not preference: `arklight.config.py` for the
compiler, `site_config.py` (an ordinary, directly-`import`-able
module -- see its own docstring) for everything `pages/`/
`components/`/`content/` read. A future ARKlight could close this by
having `load_config()` also register its `CONFIG` dict somewhere
project code can reach it (e.g. an `arklight.project_config` the
loader populates at site-load time) -- genuinely useful, and genuinely
not there yet in 0.70.6.
