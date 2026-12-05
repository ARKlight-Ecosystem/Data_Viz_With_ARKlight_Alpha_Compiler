"""
Registers every piece of CSS this site adds on top of ARKlight's
default stylesheet.

Two mechanisms, both part of ARKlight's public authoring API:

* `site.style(name, rules)` -- a named `.class` this site's components
  opt into with `class_name="..."`. A key of the form
  `":<pseudo>:<property>"` becomes a pseudo-class rule (hover, focus...).
* `site.style_selector(selector, rules)` -- structural selectors: bare
  tags (`body`, `table`), `:root` custom properties, descendant and
  `:nth-child` selectors, and `&`-nested states.

Selectors that collide with one of ARKlight's built-in utility classes
(`.card`, `.nav`) pass `allow_redefine=True`: the intent is to layer
this site's look over the built-in rule property by property.

Dark/light mode (`register_site_styles(site, theme, light_theme)`):
every value that differs between `content/theme.py`'s `THEME` and
`LIGHT_THEME` is emitted here as a `--ark-*` custom property at `:root`
(dark, the default) and re-declared under `body:has(.theme-light)`
(light) -- never duplicated into a second copy of every rule below.
Every rule that uses one of those values reads it through
`var(--ark-*)`, so the whole page repaints from the one `theme-light`
class that `components/layout.py`'s `page_shell()` binds, on a wrapper
element, to the `is_light` computed (see `theme_state()` there: a
sitewide-persisted `theme_pick` plus a live `prefers-color-scheme`
match). See `docs/build-log/QA-NOTES.md` and `PAIN-POINTS.md` for the
write-up, including the first-paint flash this approach can't remove.
A handful of
tokens are intentionally left as plain `theme[...]` literals below
because they're identical in both dicts (`accent`, `accent_hover`,
`mono`, `warn`) or deliberately *not* supposed to re-theme at all
(`code_bg`/`code_fg` -- code blocks stay dark in both modes, see
QA-NOTES.md) -- turning those into custom properties too would add
indirection with no behavior behind it.
"""

from __future__ import annotations


def register_site_styles(site, theme: dict[str, str], light_theme: dict[str, str] | None = None) -> None:
    t = theme

    # Solid, opaque panel -- no `backdrop-filter`, no translucency.
    # Was `glass` (translucent white over a blurred page gradient);
    # dropped per-request once dub.link -- the reference these
    # comments had named without yet having cloned it -- turned out to
    # use flat neutral panels, not glassmorphism, anywhere in its own
    # design system.
    #
    # Each value here is a `var(--ark-*)` reference, not a literal `t[...]`
    # string, specifically so this one dict stays correct under
    # `body.theme-light` too -- every caller below that splices `surface`
    # into its own rules repaints with it, with no per-caller light-mode
    # duplicate needed.
    surface = {
        "background": "var(--ark-surface)",
        "border": "1px solid var(--ark-surface-border)",
        "box-shadow": "var(--ark-surface-shadow)",
    }

    # ---- Page foundation ------------------------------------------------
    # Every custom property a `theme[...]`/`light_theme[...]` pair can
    # actually disagree on lives here, dark values first -- `body.
    # theme-light` below re-declares the same names, nothing more. Kept
    # in the same order as content/theme.py's THEME dict so the two are
    # easy to eyeball against each other.
    site.style_selector(":root", {
        "--ark-text": t["ink"],
        "--ark-muted": t["muted"],
        "--ark-accent": t["accent"],
        "--ark-accent-hover": t["accent_hover"],
        "--ark-border": t["border"],
        "--ark-code-bg": t["accent_soft"],
        "--ark-mono": t["mono"],
        "--ark-bg-gradient": t["bg_gradient"],
        "--ark-surface": t["surface"],
        "--ark-surface-hover": t["surface_hover"],
        "--ark-surface-border": t["surface_border"],
        "--ark-surface-shadow": t["surface_shadow"],
        "--ark-surface-shadow-hover": t["surface_shadow_hover"],
        "--ark-accent-soft": t["accent_soft"],
        "--ark-accent-line": t["accent_line"],
        "--ark-ok": t["ok"],
        "color-scheme": "dark",
    })
    if light_theme is not None:
        lt = light_theme
        # `body:has(.theme-light)`, not `body.theme-light`: `Page(...)`
        # renders as `<body>`, but ARKlight drops `bind_class=`/
        # `class_name=` on `Page` (page_render.py emits only state
        # attributes on <body>; reproduced -- the class never appeared).
        # So `components/layout.py`'s `page_shell()` binds `theme-light`
        # on a wrapper inside <body>, and `:has()` lets the override
        # land on `body` itself, which the page gradient, the canvas
        # color and every descendant read. One override block is
        # enough; no selector below needs a `.theme-light` variant.
        site.style_selector("body:has(.theme-light)", {
            "--ark-text": lt["ink"],
            "--ark-muted": lt["muted"],
            "--ark-border": lt["border"],
            "--ark-bg-gradient": lt["bg_gradient"],
            "--ark-surface": lt["surface"],
            "--ark-surface-hover": lt["surface_hover"],
            "--ark-surface-border": lt["surface_border"],
            "--ark-surface-shadow": lt["surface_shadow"],
            "--ark-surface-shadow-hover": lt["surface_shadow_hover"],
            "--ark-accent-soft": lt["accent_soft"],
            "--ark-accent-line": lt["accent_line"],
            "--ark-ok": lt["ok"],
            "color-scheme": "light",
        })
    site.style_selector("html", {"scroll-behavior": "smooth"})
    site.style_selector("body", {
        "background": "var(--ark-bg-gradient)",
        "background-attachment": "fixed",
        "padding-top": "1rem",
        "font-size": "1.02rem",
        "-webkit-font-smoothing": "antialiased",
    })
    # ---- Edge-to-edge content container ----------------------------------
    # `body` itself no longer caps width at all (content/theme.py's
    # `max_width: "none"` -- the edge-to-edge override). `.container`
    # is the readable-measure wrapper used *inside* full-bleed bands
    # (header, hero, footer) so their background still runs the full
    # width of the viewport while their actual content doesn't stretch
    # into unreadable full-viewport-wide rows on an ultrawide monitor --
    # the same "full-bleed band, constrained content" split a 2026 SaaS
    # marketing site (dub.link and peers) uses.
    site.style("container", {
        "width": "100%",
        "max-width": t["content_width"],
        "margin": "0 auto",
    })
    site.style_selector("::selection", {"background": "var(--ark-accent-line)"})
    site.style_selector("h1, h2, h3", {"letter-spacing": "-0.025em"})
    site.style_selector("h2", {
        "font-size": "1.6rem",
        "margin-top": "2.4em",
    })
    site.style_selector(
        "a:focus-visible, button:focus-visible, summary:focus-visible, input:focus-visible",
        {
            "outline": f"2px solid {t['accent']}",
            "outline-offset": "3px",
            "border-radius": "6px",
        },
    )

    # ---- Header, nav, brand ---------------------------------------------
    site.style("site-header", {
        "position": "sticky",
        "top": "0.75rem",
        "z-index": "20",
        "margin-bottom": "1.75rem",
    })
    # A plain flex row: brand, then the pill nav, then a CTA button --
    # the brand/nav/CTA layout almost every 2026 SaaS marketing site
    # ships (dub.link included), replacing the old lone full-width nav
    # pill. `flex-wrap: wrap` is the only concession to narrow
    # viewports -- intrinsic, no @media -- so a phone-width header
    # drops the CTA to its own row instead of overflowing.
    site.style("site-header-inner", {
        "display": "flex",
        "align-items": "center",
        "flex-wrap": "wrap",
        "gap": "0.75rem 1rem",
        # `<header>` itself is a flex container by ARKlight's base
        # stylesheet (`header { display: flex; flex-wrap: wrap }`) with
        # this div as its one and only child. A lone flex item defaults
        # to `min-width: auto` -- its own unshrunk content size -- so
        # without an explicit width/min-width here, this row refused to
        # shrink below the combined width of the brand, the un-wrapped
        # nav pill, and the CTA, and pushed the whole page into
        # horizontal overflow on a narrow viewport. Not an ARKlight
        # defect (checked arklight-alpha's issue register and
        # CHANGELOG.md: nothing matching an overflow/min-width bug is
        # logged there) -- just this new header markup needing the same
        # "flex item that must be allowed to shrink" treatment `.nav`
        # already gets below.
        "width": "100%",
        "min-width": "0",
        # Solid bar: the header is `position: sticky`, and before this it
        # was transparent except for the nav pill, so page content
        # (chart labels, meter bars) scrolled visibly *behind* the brand
        # and CTA. Same opaque-surface vocabulary as every other panel.
        "background": "var(--ark-surface)",
        "border": "1px solid var(--ark-surface-border)",
        "border-radius": "16px",
        "padding": "0.5rem 0.75rem",
        "box-shadow": "var(--ark-surface-shadow)",
    })
    site.style("brand-group", {
        "display": "flex",
        "align-items": "center",
        "gap": "0.55rem",
        "flex": "0 0 auto",
        "margin-right": "0.25rem",
    })
    site.style("brand-logo-box", {
        "width": "1.9rem",
        "height": "1.9rem",
        "border-radius": "7px",
        "overflow": "hidden",
        "flex": "0 0 auto",
    })
    site.style("brand-logo", {
        "width": "100%",
        "height": "100%",
        "object-fit": "cover",
        "display": "block",
    })
    site.style("brand", {
        "flex": "0 0 auto",
        "font-size": "1.15rem",
        "font-weight": "800",
        "letter-spacing": "-0.02em",
        "color": "var(--ark-text)",
        ":hover:color": t["accent"],
        ":hover:text-decoration": "none",
    })
    site.style("nav", {
        "background": "none",
        "border": "none",
        "box-shadow": "none",
        "display": "flex",
        # `flex-wrap: wrap` -- ARKlight's own base `.nav` rule already
        # sets this, so `allow_redefine=True` would leave it alone
        # even unstated; named explicitly anyway as the one property
        # this block actively depends on (see the scrollbar note
        # below), not left to an inherited default a future edit here
        # could silently drop. No `overflow-x`/scrollbar handling
        # needed with wrapping on: an 11-link pill wraps onto a second
        # row instead of overflowing, on every browser, with no
        # `::-webkit-scrollbar` escape hatch required.
        "flex-wrap": "wrap",
        "gap": "0.3rem 0.15rem",
        "padding": "0.4rem",
        "margin": "0",
        "flex": "1 1 18rem",
        "min-width": "0",
        # Was `999px` (full pill). Checked against the actual reference
        # once dub.link was cloned, not just its palette file: its own
        # nav/sidebar containers use `rounded-xl` (`sidebar-nav.tsx`),
        # never a full pill -- `rounded-full` there is reserved for
        # `Badge` (`packages/ui/src/badge.tsx`) and avatar-style
        # elements, not nav chrome. `14px` matches this site's own
        # existing `panel` radius, so the nav reads as "a panel", the
        # same vocabulary dub.link's container uses.
        "border-radius": "14px",
    }, allow_redefine=True)
    # No `overflow-x: auto` + `scrollbar-width: none`: a rendered
    # screenshot of index.html at 1440px showed a visible native
    # scrollbar under the nav pill once all 11 links stopped fitting
    # on one row. `scrollbar-width: none` only hides that bar in
    # Firefox -- Chrome/Safari need `::-webkit-scrollbar`, which isn't
    # in ARKlight's closed pseudo-element vocabulary
    # (`arklight/backend/css/selectors.py`'s `PSEUDO_ELEMENTS`) and,
    # per `docs/Foundational/CONFIGURABILITY.md`, isn't a gap worth
    # reaching `script-extension` for over one scrollbar. Letting the
    # pill wrap onto a second row instead -- an intrinsic, no-@media
    # fix, exactly the kind `css-media-queries`' "deliberate permanent
    # tradeoff" section says to prefer -- removes the need to hide a
    # scrollbar at all, on every browser.
    site.style_selector(".nav a", {
        "white-space": "nowrap",
        "font-size": "0.92rem",
        "font-weight": "600",
        "padding": "0.45rem 0.65rem",
        # Was `999px`. dub.link's own nav items (`sidebar-nav.tsx`) use
        # `rounded-lg` (8px); `10px` keeps this site's slightly larger
        # scale (its buttons below are `10px` too) without reverting to
        # a pill shape the reference never uses for a clickable link.
        "border-radius": "10px",
        "color": "var(--ark-text)",
        "transition": "background 0.15s ease, color 0.15s ease",
        "&:hover": {"background": "var(--ark-accent-soft)", "text-decoration": "none"},
        "&.is-active": {"background": t["accent"], "color": "#ffffff"},
    }, allow_redefine=True)
    site.style_selector("details.nav-more", {
        # ARKlight's base `details` rule draws a bordered box; the More
        # trigger should look like its sibling links instead.
        "position": "relative",
        "border": "none",
        "background": "none",
        "box-shadow": "none",
        "padding": "0",
        "margin": "0",
    }, allow_redefine=True)
    site.style_selector(".nav-more summary", {
        "list-style": "none",
        "cursor": "pointer",
        "font-size": "0.92rem",
        "font-weight": "600",
        "padding": "0.45rem 0.65rem",
        "border-radius": "10px",
        "color": "var(--ark-text)",
        "&:hover": {"background": "var(--ark-accent-soft)"},
    })
    # Opaque popover under the summary. Anchored to the trigger's left edge:
    # on desktop "More" is the last item so it opens rightwards into free
    # space; on a phone the trigger sits near the left, where a right-anchored
    # menu ran off the screen edge (seen at 390px).
    site.style("nav-more-menu", {
        "position": "absolute",
        "left": "0",
        "top": "calc(100% + 0.4rem)",
        "z-index": "30",
        "display": "flex",
        "flex-direction": "column",
        "min-width": "12rem",
        "padding": "0.35rem",
        "background": "var(--ark-surface)",
        "border": "1px solid var(--ark-surface-border)",
        "border-radius": "12px",
        "box-shadow": "var(--ark-surface-shadow)",
    })
    site.style("nav-cta", {
        "flex": "0 0 auto",
        "padding": "0.55rem 1.1rem",
        "font-size": "0.92rem",
        "box-shadow": "none",
    })

    # ---- Surfaces -------------------------------------------------------
    site.style("card", {
        **surface,
        "border-radius": "16px",
        "padding": "1.25rem 1.4rem",
        "margin": "0",
        "transition": "transform 0.18s ease, box-shadow 0.18s ease, background 0.18s ease",
        ":hover:transform": "translateY(-2px)",
        ":hover:box-shadow": "var(--ark-surface-shadow-hover)",
        ":hover:background": "var(--ark-surface-hover)",
        ":hover:text-decoration": "none",
    }, allow_redefine=True)
    site.style_selector("a.card", {
        "display": "block",
        "font-weight": "600",
        "color": "var(--ark-text)",
        "&:hover": {"color": t["accent"]},
    })
    site.style("bento-hero", {
        # `span 2` forces a 2nd implicit column on a 1-column (phone) grid and
        # overflowed the viewport (470px at 390px wide); `1 / -1` spans
        # however many columns exist.
        "grid-column": "1 / -1",
        "background": "linear-gradient(135deg, var(--ark-accent-soft), var(--ark-surface))",
        "border-color": "var(--ark-accent-line)",
    })
    site.style("panel", {
        **surface,
        "border-radius": "14px",
        "padding": "0.9rem 1.15rem",
        "margin": "0.75rem 0",
    })
    site.style_selector("details.panel[open]", {"background": "var(--ark-surface-hover)"})
    site.style_selector("summary", {"font-size": "1.02rem"})
    site.style("hero", {
        **surface,
        "border-radius": "24px",
        "padding": "clamp(1.75rem, 5vw, 3.25rem) clamp(1.25rem, 4vw, 3rem)",
        "margin-bottom": "1.5rem",
        "background": (
            "radial-gradient(700px circle at 100% 0%, var(--ark-accent-soft) 0%, transparent 60%), "
            "var(--ark-surface)"
        ),
    })
    site.style("eyebrow", {
        "display": "inline-block",
        "font-size": "0.78rem",
        "font-weight": "700",
        "letter-spacing": "0.12em",
        "text-transform": "uppercase",
        "color": t["accent"],
        "background": "var(--ark-accent-soft)",
        "padding": "0.3rem 0.7rem",
        # Left at `999px`, unlike the buttons/nav above: this is a
        # non-interactive label, the same role as dub.link's own
        # `Badge` (`packages/ui/src/badge.tsx`), which is `rounded-full`
        # there too. Checked, not missed.
        "border-radius": "999px",
        "margin-bottom": "1rem",
    })
    site.style("hero-title", {
        # Upper end raised from 3.4rem now that the page itself can run
        # to 90rem wide (content/theme.py) -- the old ceiling was tuned
        # for a 70rem column and looked small once the container grew.
        "font-size": "clamp(2.1rem, 5.6vw, 4.1rem)",
        "line-height": "1.05",
        "letter-spacing": "-0.035em",
        "margin": "0 0 1.1rem",
        "max-width": "24ch",
    })
    site.style("lead", {
        "font-size": "clamp(1.08rem, 1.6vw, 1.3rem)",
        "color": "var(--ark-muted)",
        "max-width": "62ch",
        "margin-bottom": "1.75rem",
    })
    site.style("cta", {
        "display": "inline-block",
        "background": t["accent"],
        "color": "#ffffff",
        "font-weight": "600",
        "padding": "0.7rem 1.3rem",
        # Was `999px`. dub.link's actual `Button` primitive
        # (`packages/ui/src/button.tsx`) is `rounded-md`/`rounded-lg`
        # (6-8px) in every variant, including its own primary CTA --
        # `rounded-full` on that site is `Badge`'s radius
        # (`packages/ui/src/badge.tsx`), not a button's. `10px` matches
        # this site's `cta-ghost` and nav-link radius below.
        "border-radius": "10px",
        "box-shadow": "0 6px 18px rgba(226, 31, 43, 0.35)",
        "transition": "transform 0.15s ease, background 0.15s ease",
        ":hover:background": t["accent_hover"],
        ":hover:color": "#ffffff",
        ":hover:transform": "translateY(-1px)",
        ":hover:text-decoration": "none",
    })
    site.style("cta-ghost", {
        "display": "inline-block",
        "font-weight": "600",
        "padding": "0.7rem 1.3rem",
        # Was `999px` -- see `cta` above for why this is now a button
        # radius, not a pill.
        "border-radius": "10px",
        "border": "1px solid var(--ark-accent-line)",
        "color": t["accent"],
        ":hover:background": "var(--ark-accent-soft)",
        ":hover:text-decoration": "none",
    })
    site.style("kpi-value", {
        "font-size": "2.4rem",
        "font-weight": "800",
        "letter-spacing": "-0.04em",
        "line-height": "1",
        "margin": "0.2rem 0 0.5rem",
        "color": t["accent"],
    })
    # Was named `pill` at `999px`. It's applied only to real
    # `Button(...)` components (the +/-/reset controls on
    # `/bundle-size` and `/playground`), not to any badge-like element
    # -- so both the shape and the name were wrong once dub.link's
    # actual `Button` primitive (not just its palette) was checked:
    # buttons there are `rounded-md`/`rounded-lg`, full pill is
    # `Badge`'s radius. Renamed `btn-compact` to stop implying a shape
    # this site no longer uses; callers updated in the same patch.
    site.style("btn-compact", {"border-radius": "10px"})
    site.style("source-note", {"font-size": "0.85rem", "color": "var(--ark-muted)"})
    # First `Input(...)` on the site (the /playground task list below).
    # ARKlight's base stylesheet has no opinion on form controls beyond
    # the generic `.nav`/`.card` vocabulary, so this gives it the same
    # opaque-surface look as everything else rather than leaving it as
    # unstyled browser chrome.
    site.style("field", {
        **surface,
        "border-radius": "10px",
        "padding": "0.55rem 0.8rem",
        "font-size": "0.95rem",
        "color": "var(--ark-text)",
        "font-family": "inherit",
    })

    # ---- Tables -----------------------------------------------------------
    site.style("table-wrap", {
        **surface,
        "border-radius": "16px",
        "overflow-x": "auto",
        "margin": "1rem 0",
    })
    site.style_selector("table", {
        "width": "100%",
        "border-collapse": "collapse",
        "font-size": "0.95rem",
    })
    site.style_selector("th", {
        "text-align": "left",
        "font-size": "0.76rem",
        "letter-spacing": "0.08em",
        "text-transform": "uppercase",
        "color": "var(--ark-muted)",
        "padding": "0.85rem 1rem",
        "border-bottom": "1px solid var(--ark-border)",
        "white-space": "nowrap",
    })
    site.style_selector("td", {
        "padding": "0.75rem 1rem",
        "vertical-align": "top",
        "border-bottom": "1px solid var(--ark-border)",
    })
    site.style_selector("tbody tr:last-child td", {"border-bottom": "none"})
    site.style_selector("tbody tr:hover", {"background": "var(--ark-accent-soft)"})

    # ---- Code -------------------------------------------------------------
    site.style_selector("pre", {
        "background": t["code_bg"],
        "color": t["code_fg"],
        "border-radius": "12px",
        "padding": "1rem 1.15rem",
        "overflow-x": "auto",
        "font-size": "0.88rem",
        "line-height": "1.55",
        "box-shadow": "inset 0 0 0 1px rgba(255, 255, 255, 0.06)",
    })
    site.style_selector("pre code", {
        "background": "none",
        "color": "inherit",
        "padding": "0",
        "font-family": t["mono"],
    })
    site.style_selector("code", {"font-family": t["mono"], "font-size": "0.9em"})

    # ---- Charts and figures -------------------------------------------------
    # Charts are now generated (generate_assets.py) with a dark
    # figure/axes background matching this theme, so the wrapper
    # behind them is a solid dark panel too instead of the old white
    # card -- a white box around a dark chart image read as a
    # mismatched crop, not a deliberate frame.
    site.style("chart", {
        **surface,
        "max-width": "100%",
        "height": "auto",
        "border-radius": "16px",
        "padding": "0.75rem",
        "display": "block",
    })
    site.style_selector("meter", {"width": "100%", "height": "0.8rem", "accent-color": t["accent"]})

    # ---- Footer -------------------------------------------------------------
    site.style("site-footer", {
        "margin-top": "3.5rem",
        "padding-top": "1.5rem",
        "border-top": "1px solid var(--ark-border)",
    })
    site.style("site-footer-inner", {
        "display": "flex",
        "flex-wrap": "wrap",
        "align-items": "center",
        "justify-content": "space-between",
        "gap": "1rem 2rem",
    })
    site.style("footer-links", {
        "display": "flex",
        "flex-wrap": "wrap",
        "gap": "0.4rem 1.25rem",
        "font-size": "0.9rem",
    })
    site.style("badge", {"height": "48px", "width": "auto", "border-radius": "0", "display": "block"})
    site.style("badge-box", {"position": "relative", "display": "inline-block", "line-height": "0"})
    site.style_selector(".badge-box a", {
        "position": "absolute",
        "top": "0",
        "left": "0",
        "right": "0",
        "bottom": "0",
        "font-size": "0",
    })

    # ---- Changelog status ---------------------------------------------------
    site.style("status-done", {"color": "var(--ark-ok)", "font-weight": "600"})
    site.style("status-planned", {"color": "var(--ark-muted)"})
    site.style("status-in-progress", {"color": t["warn"], "font-weight": "600"})

    # ---- /playground detail panel --------------------------------------------
    # Site.style() classes are emitted sorted by name, so "playground-panel"
    # (collapsed) is written before "playground-panel-open" and the latter
    # wins when both classes are on the element.
    site.style("playground-panel", {
        "max-height": "0",
        "overflow": "hidden",
        "opacity": "0",
        "transition": "max-height 0.25s ease, opacity 0.2s ease",
    })
    site.style("playground-panel-open", {"max-height": "400px", "opacity": "1"})

    # ---- Theme switch (System / Light / Dark) -----------------------------
    # Same solid-surface vocabulary as `.nav`; the active option reuses the
    # nav's own "filled accent" look so the two controls read as one family.
    site.style("theme-switch", {
        **surface,
        "display": "inline-flex",
        "gap": "0.15rem",
        "padding": "0.25rem",
        "border-radius": "12px",
        "flex": "0 0 auto",
    })
    site.style("theme-opt", {
        "background": "transparent",
        "color": "var(--ark-muted)",
        "box-shadow": "none",
        "border": "none",
        "font-size": "0.82rem",
        "font-weight": "600",
        "padding": "0.35rem 0.7rem",
        "border-radius": "9px",
        "cursor": "pointer",
        "transition": "background 0.15s ease, color 0.15s ease",
        ":hover:background": "var(--ark-accent-soft)",
        ":hover:color": "var(--ark-text)",
    })
    # Defined after `theme-opt`; classes are emitted sorted by name and
    # "theme-opt-on" > "theme-opt", so it wins when both are present.
    site.style("theme-opt-on", {"background": "var(--ark-surface-hover)", "color": "var(--ark-text)"})

    # ---- Skip link ---------------------------------------------------------
    # Off-screen until focused (keyboard users), then pinned top-left.
    site.style("skip-link", {
        "position": "absolute",
        "left": "-999px",
        "top": "0.5rem",
        "z-index": "100",
        "background": t["accent"],
        "color": "#ffffff",
        "padding": "0.5rem 1rem",
        "border-radius": "10px",
        "font-weight": "600",
        ":focus:left": "0.75rem",
    })

    # ---- Scroll reveal --------------------------------------------------
    # `on_reveal="reveal"` (stable since v0.063, not one of the 7 gated
    # experimental features -- see arklight/ir/schema.py's REVEAL_REGISTRY)
    # adds a toggle class (default "is-visible", left as-is rather than
    # overridden with `toggle_class=` on every call site) the first time
    # an element enters the viewport, via one shared IntersectionObserver
    # the shipped runtime wires up -- no script-extension needed. A
    # one-shot fade/slide-up: the un-revealed state only exists above the
    # fold's own scroll position, so it never fights `.card:hover`'s own
    # transform once revealed.
    site.style("reveal", {
        "opacity": "0",
        "transform": "translateY(14px)",
        "transition": "opacity 0.5s ease, transform 0.5s ease",
    })
    site.style_selector(".reveal", {"&.is-visible": {"opacity": "1", "transform": "none"}}, allow_redefine=True)

    # ---- Reduced motion -----------------------------------------------------
    # Class-keyed @media blocks are the only form `site.media_query` takes;
    # these are the "preference" kind (a11y), not viewport breakpoints,
    # the one use the experimental-API docs say justifies it.
    for cls in ("card", "cta", "theme-opt", "playground-panel"):
        site.media_query("prefers-reduced-motion: reduce", cls, {"transition": "none"})
    # A reduced-motion visitor still needs to see the content: without this,
    # "no transition" would mean "stuck at opacity: 0" forever, since the
    # reveal class is still added by the IntersectionObserver -- it would
    # just no longer animate into view.
    site.media_query("prefers-reduced-motion: reduce", "reveal", {"opacity": "1", "transform": "none"})
