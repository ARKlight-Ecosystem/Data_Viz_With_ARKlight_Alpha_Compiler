"""
Design tokens for the whole site -- pure data, no behavior.

Brand-matched: pulled from assets/arklight-badge.svg's own gradients
(near-black panel, `#e21f2b` red, a silver-to-slate metallic border
gradient). Surfaces are solid now, not frosted/blurred glass -- the
earlier "dark glass" pass (translucent `rgba(255,255,255,0.045)`
panels + `backdrop-filter: blur(18px)`) was written before
`dub.link` (the actual reference this site's comments had been
citing by name) was ever cloned and looked at, so it drifted into a
liquid-glass look nothing in the real reference supports. Re-pulled
from `dub.link/packages/tailwind-config/themes.css`'s own `.dark`
neutral scale instead (`--bg-default/-muted/-subtle/-emphasis`,
`--border-muted/-subtle/-default/-emphasis`) -- flat, opaque panels,
no blur anywhere, with ARKlight's own red accent and off-white ink
kept on top of that neutral base rather than dub.link's pure
grayscale ink. The one dub.link technique that *is* kept is its own
non-blur gradient wash (their Tailwind config ships an animated
"aurora" background) -- `bg_gradient` below is the same idea, static,
as the page backdrop.

How these values reach the page is in services/styles.py, which turns
them into `Site(...)` options and `site.style_selector(...)` rules.
Nothing here is read by ARKlight itself.
"""

THEME = {
    # -- Site(...) options: ARKlight takes these directly ---------------
    "bg": "#0c0c0e",  # solid page color; --ark-bg is typed <color>, so no gradients here
    "font": (
        'ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, '
        '"Helvetica Neue", Arial, sans-serif'
    ),
    "mono": 'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace',
    # -- edge-to-edge override --------------------------------------------
    # ARKlight's own default (docs/Foundational/AUTHORING-GUIDE.md,
    # "Site-wide layout width & background") is
    # `min(100% - 3rem, 75rem)` -- a fluid cap around 1200px, tuned for
    # a prose/docs column, not a product marketing site. An earlier
    # revision of this file widened that cap to `90rem` (~1440px,
    # still centered with large empty side gutters on big monitors).
    # That's a half-measure: a real 2026 SaaS site (dub.link and peers)
    # doesn't cap `body` at all -- full-bleed hero/nav/footer bands,
    # edge to edge, with readable measure enforced *inside* those bands
    # instead (see `content_width` below + `.container` in
    # services/styles.py). `max_width` is a real, reachable
    # `Site(...)` kwarg precisely so a site can override the default
    # this completely (CONFIGURABILITY.md's reachability rule -- "a
    # real site could plausibly want a wider layout"; this is that
    # override pushed all the way to its logical end, not a new
    # mechanism). `"none"` is a valid CSS `max-width` value: body's own
    # left/right padding (ARKlight's base stylesheet, `1.5rem` either
    # side) is what keeps content off the literal browser edge.
    "max_width": "none",
    # Readable inner measure for section content now that `body` itself
    # is unconstrained -- used by `.container` (services/styles.py) so
    # nav/hero/footer *backgrounds* still run edge to edge while their
    # *content* doesn't stretch into unreadable full-viewport lines on
    # an ultrawide monitor. Not an ARKlight `Site(...)` kwarg -- this
    # one's already reachable via an ordinary site-authored class, so
    # CONFIGURABILITY.md's rule says it should stay exactly that
    # (reachable through an existing mechanism), not grow a parallel
    # bespoke kwarg.
    "content_width": "90rem",
    # -- --ark-* custom properties (set on :root) -----------------------
    # Pulled from assets/arklight-badge.svg: `bgGrad` (#121214 ->
    # #1b1b1f), the badge's own outline red (#e21f2b), and
    # `borderGrad`'s silver/slate stops (#c0c0c8 / #8a8a92).
    "ink": "#f3f1ee",
    "muted": "#9d9ca3",
    "accent": "#e21f2b",
    "accent_hover": "#ff4450",
    "border": "rgba(192, 192, 200, 0.18)",
    # -- page backdrop: dark panel with the same red/silver blooms the
    # badge's own gradients use, instead of the old warm-cream blooms --
    "bg_gradient": (
        "radial-gradient(1000px circle at 8% -8%, rgba(226, 31, 43, 0.16) 0%, transparent 55%), "
        "radial-gradient(900px circle at 96% 2%, rgba(192, 192, 200, 0.10) 0%, transparent 52%), "
        "radial-gradient(1000px circle at 50% 112%, rgba(138, 138, 146, 0.12) 0%, transparent 58%), "
        "linear-gradient(165deg, #121214 0%, #0c0c0e 100%)"
    ),
    # -- solid surfaces (opaque panels, no blur/translucency) ------------
    # Values are dub.link's own dark-mode neutral scale
    # (packages/tailwind-config/themes.css's `.dark`), not re-derived
    # or approximated: `--bg-muted` (23,23,23) for the resting panel,
    # `--bg-subtle` (38,38,38) on hover, `--border-subtle` (64,64,64)
    # for the hairline. Opaque, so no page gradient shows through --
    # that's the point of dropping glass, not a side effect of it.
    "surface": "#171717",
    "surface_hover": "#262626",
    "surface_border": "#404040",
    "surface_shadow": "0 1px 2px rgba(0, 0, 0, 0.3), 0 10px 30px rgba(0, 0, 0, 0.35)",
    "surface_shadow_hover": "0 2px 4px rgba(0, 0, 0, 0.35), 0 18px 40px rgba(226, 31, 43, 0.16)",
    # -- accents derived from the main one -------------------------------
    "accent_soft": "rgba(226, 31, 43, 0.12)",
    "accent_line": "rgba(226, 31, 43, 0.45)",
    # -- code blocks -----------------------------------------------------
    "code_bg": "#000000",
    "code_fg": "#e9e7e3",
    # -- status colors (changelog) --------------------------------------
    "ok": "#4ade80",
    "warn": "#e21f2b",
}
