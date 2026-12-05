"""
Design tokens for the whole site -- pure data, no behavior.

The look is "paper and ink with a rust accent": a warm off-white page,
near-black ink, one saturated accent (rust, deliberately not the
indigo ARKlight ships by default and not any framework's brand color
in the adoption chart), and soft frosted surfaces for cards and the
nav so the page gradient shows through.

How these values reach the page is in services/styles.py, which turns
them into `Site(...)` options and `site.style_selector(...)` rules.
Nothing here is read by ARKlight itself.
"""

THEME = {
    # -- Site(...) options: ARKlight takes these directly ---------------
    "bg": "#f6f0e6",  # solid page color; --ark-bg is typed <color>, so no gradients here
    "font": (
        'ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, '
        '"Helvetica Neue", Arial, sans-serif'
    ),
    "mono": 'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace',
    # Modern SaaS marketing sites (dub.link and peers) run noticeably
    # wider than a classic prose measure -- 70rem (~1120px) reads as a
    # blog/docs column, not a product site. ARKlight's own
    # CONTAINER-WIDTH-BUG.md fix already made max_width a real,
    # reachable Site(...) kwarg for exactly this reason ("a real site
    # could plausibly want a wider layout" -- CONFIGURABILITY.md's
    # reachability rule); this is that override exercised, not a new
    # mechanism. 90rem (~1440px) matches the content width most 2026
    # SaaS marketing sites ship at, with room for the hero to breathe
    # on large monitors without the nav/footer losing their own
    # internal max-width-based grouping.
    "max_width": "min(100% - 2.5rem, 90rem)",
    # -- --ark-* custom properties (set on :root) -----------------------
    "ink": "#1c1611",
    "muted": "#6a5d50",
    "accent": "#b8480f",
    "accent_hover": "#8f3709",
    "border": "rgba(74, 48, 24, 0.16)",
    # -- page backdrop: warm blooms over the solid color above ----------
    "bg_gradient": (
        "radial-gradient(1000px circle at 8% -8%, #ffe2c0 0%, transparent 55%), "
        "radial-gradient(900px circle at 96% 2%, #ffd6dc 0%, transparent 52%), "
        "radial-gradient(1000px circle at 50% 112%, #d8efe2 0%, transparent 58%), "
        "linear-gradient(165deg, #fbf7f1 0%, #f6f0e6 100%)"
    ),
    # -- frosted surfaces ------------------------------------------------
    "glass_bg": "rgba(255, 255, 255, 0.60)",
    "glass_bg_hover": "rgba(255, 255, 255, 0.78)",
    "glass_border": "rgba(255, 255, 255, 0.70)",
    "glass_blur": "blur(18px) saturate(170%)",
    "glass_shadow": "0 1px 2px rgba(90, 52, 20, 0.06), 0 10px 30px rgba(90, 52, 20, 0.08)",
    "glass_shadow_hover": "0 2px 4px rgba(90, 52, 20, 0.08), 0 18px 40px rgba(90, 52, 20, 0.14)",
    # -- accents derived from the main one -------------------------------
    "accent_soft": "rgba(184, 72, 15, 0.10)",
    "accent_line": "rgba(184, 72, 15, 0.35)",
    # -- code blocks -----------------------------------------------------
    "code_bg": "#221b15",
    "code_fg": "#f4e9db",
    # -- status colors (changelog) --------------------------------------
    "ok": "#3f6212",
    "warn": "#9a3412",
}
