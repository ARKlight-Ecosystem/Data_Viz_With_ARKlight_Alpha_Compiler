# Where ARKlight stops behaving like React/Svelte

Three places this project's own state/derivation/component needs ran
into a hard edge of ARKlight's closed vocabulary -- not bugs, but
design boundaries someone coming from React or Svelte will expect to
not exist. Each is confirmed against the installed package's actual
source (`arklight` 0.70.2, PyPI `main` line -- see the version note at
the bottom), not inferred from the docs' prose or silence. None of
these are things this site currently needs; they're the seams that
would surface the moment it tried to do something slightly more
dynamic than it does today.

## 1. A derivation's extra args are always compile-time literals, never another state's live value

`Derive.includes_substring(name, substring)` reads like
`item.includes(searchQuery)` in React -- a value that lives in a box
and can change. It isn't. Its signature is
`includes_substring(name: str, substring: str) -> DerivationRef`
(`arklight/api.py`), and it compiles straight into
`DerivationRef(kind="includes_substring", names=(name,), args={"substring": substring})`.
Only `names` is ever a live `State`/`Computed` reference; `args` is
inert JSON baked into the page's config at build time. The generated
runtime fragment confirms it reads the two completely differently:

```js
includes_substring: function (state, names, args) {
  return String(state[names[0]]).includes(args.substring);
}
```

(`arklight/backend/js/derivations/includes_substring.py`) --
`state[names[0]]` is a live lookup; `args.substring` is a plain
property read off a literal object with no `state` involved at all.
`arklight/ir/schema.py`'s registry entry
(`"includes_substring": DerivationSpec(min_names=1, max_names=1, extra_args=("substring",))`)
is what enforces that split for every derivation, not just this one:
`pad_start`/`pad_end`'s `length`/`fill`, `slice_string`'s
`start`/`end`, `replace_all`'s `search`/`replacement`, `list_any`/
`list_all`'s `op`/`value` -- every `extra_args` name on every
derivation in that file is a literal, full stop. There is no derivation
in the current vocabulary that lets one reactive value parametrize
another the way `item.includes(searchQuery)` trivially does in React
or Svelte. A live "filter this list by what's typed in that box" needs
either a fixed, enumerable set of literal filters (what `pages/faq.py`'s
category pills use below) or dropping to `script-extension`.

**Ask:** a derivation variant whose "extra arg" accepts a `Bind(...)`-
style state reference in addition to a literal, the same way `names`
already does.

## 2. `Repeat` keys by the item's own value, not by a per-field record id

`Repeat("todos", template=...)` genuinely renders a dynamic list with
real add/remove/reorder diffing through the vendored `snabbdom`
`patch()` -- this is further than a purely static framework goes. But
its own docstring (`arklight/api.py`) says directly: it's "scoped to a
*single* dynamic value per item (whatever `name`'s list elements
themselves are, typically a string/number), **not per-field access
into a list of records**." There's no `{id, text, done}`-shaped item
where a template reads `item.text` and binds a checkbox to `item.done`
the way `todos.map(todo => ...)` does in React -- `RepeatItem.value()`
hands back the one scalar, full stop, and `RepeatItem.index()` exists
only to feed `Action.*(...)` calls, not to index back into a parallel
array of other fields. The project's own `REFACTOR-INDEX.md` lists
per-field record access as a future-version item (row 15), confirming
this is a known, intentional gap rather than an oversight nobody
noticed.

**Ask:** a `Repeat` variant over a list of `{field: value}` dicts, with
`RepeatItem.field("name")` resolving per-item inside the template --
mirroring what `State`/`Bind` already do for scalar page state.

## 3. A component instance's identity is a compile-time call-site counter, not a runtime key

`component(state={...})` instances really are independent --
`_namespaced_state_name(component_name, instance_id, local_name)`
(`arklight/ir/components.py`) gives each call site its own namespaced
state key, confirmed in this project by `pages/playground.py`'s two
side-by-side `Counter(...)` calls never sharing a `count`. The gap is
*where `instance_id` comes from*: the same file states it plainly --
"`instance_id` comes from a per-page counter[,] ... unique per
`(component_name, instance_id)` pair." That counter increments once
per `@component`-decorated call *as written in the source*, at
expansion time, before the page ever runs. There's no equivalent of
React mounting a new, independently-keyed `<Accordion key={item.id}>`
instance for each element of a runtime-determined list -- every
instance ARKlight will ever have on a page is fixed the moment the
`.py` file is parsed. Pairing `component(state=...)` with `Repeat(...)`
to get one stateful instance per list item isn't expressible today:
`Repeat`'s template is called exactly once at compile time (seam #2
above), so it can produce at most one component call site, which is at
most one `instance_id` -- not one per eventual item.

**Ask:** a documented pattern (or new primitive) for a `Repeat`-driven,
per-item component instance -- today the two features' compile-time
assumptions don't compose.

## Not covered here

These are the three seams actually hit and verified while building
this project's interactive pages (`playground.py`, and the filter/
toggle work in this same patch). They are not an exhaustive audit of
every React/Svelte idiom ARKlight can't express -- see
[`PAIN-POINTS.md`](./PAIN-POINTS.md) for the separate, unrelated set of
gaps hit while building the theme system (`bind_class`/`Page` dropping
a class, no pre-paint hook, one-class-one-action).

## Version note

Verified against `arklight` 0.70.2 installed from PyPI (the `main`
channel), by reading `api.py`, `ir/schema.py`, `ir/components.py` and
the matching `backend/js/derivations/` fragment directly -- not this
project's pinned `alpha` 0.70.6. The `alpha` editable install normally
used for this repo (`ARKLIGHT_ACCEPT_LICENSE=1 pip install -e .`) was
skipped this round since accepting a license via an unattended env var
isn't something to do without a human actually reading
`LICENSE` first; a `main`-vs-`alpha` build-output diff for these three
specific mechanisms is still open. All three are core `ir`/`api`
mechanisms untouched by the markdown-content work that's `alpha`-only
today (see
[`ARKLIGHT-COMPATIBILITY-LOG.md`](./ARKLIGHT-COMPATIBILITY-LOG.md)), so
they're expected, but not yet confirmed, to hold identically on
`alpha`.
