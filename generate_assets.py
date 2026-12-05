"""
Generates the chart images used by pages/bundle_size.py, pages/adoption.py,
pages/architecture.py and pages/type_checking.py, plus the real favicon
and the resized header logo.

    python generate_assets.py

Run it before `arklight build` whenever the data in content/ changes, or
whenever content/theme.py's palette changes (every color below is a
literal copy of a content/theme.py value, not re-derived from it --
this script has no import path back to Site(...)/ARKlight, see the
module docstring below, so re-pasting is the honest tradeoff, not
drift by accident).
Not an ARKlight module: ARKlight has no charting library (and will not
get one), so charts are drawn here with matplotlib and the compiler only
ever sees the finished PNGs under assets/.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

from content.adoption import SO2025
from content.bundle_size import BUNDLE_SIZE
from content.type_checking import (
    STRICT_DEFAULT_IN_6_0,
    STRICT_FAMILY,
    STRICT_UMBRELLA_RELEASE,
)

# Two chart sets, one per theme mode. A chart is a baked PNG, so it cannot
# follow the page's dark/light switch by itself: components/charts.py
# (themed_chart) renders both and shows whichever matches `is_light`.
# Values are content/theme.py's THEME / LIGHT_THEME tokens, re-pasted
# (this script has no import path back to Site(...)).
PALETTES = {
    "dark": dict(bg="#121214", ink="#f3f1ee", muted="#9d9ca3", other="#5a5a62", box="#1f1f24", wedge_edge="#121214"),
    "light": dict(bg="#fafafa", ink="#171717", muted="#737373", other="#a3a3a3", box="#ececec", wedge_edge="#fafafa"),
}
COLOR_ARK = "#e21f2b"    # content/theme.py["accent"] -- the badge's own red, same in both modes

for MODE, P in PALETTES.items():
    COLOR_BG, COLOR_INK, COLOR_MUTED = P["bg"], P["ink"], P["muted"]
    COLOR_OTHER, COLOR_BOX = P["other"], P["box"]
    plt.rcParams.update({
        "font.family": "sans-serif",
        "axes.edgecolor": COLOR_MUTED,
        "axes.labelcolor": COLOR_INK,
        "text.color": COLOR_INK,
        "xtick.color": COLOR_MUTED,
        "ytick.color": COLOR_MUTED,
        "figure.facecolor": COLOR_BG,
        "axes.facecolor": COLOR_BG,
        "savefig.facecolor": COLOR_BG,
    })

    # ---------------------------------------------------------- Bar chart

    names = [n for n, *_ in BUNDLE_SIZE]
    mids = [(lo + hi) / 2 for _, lo, hi, _ in BUNDLE_SIZE]
    colors = [COLOR_ARK if "ARKlight" in n else COLOR_OTHER for n in names]

    order = sorted(range(len(names)), key=lambda i: mids[i])
    names = [names[i] for i in order]
    mids = [mids[i] for i in order]
    colors = [colors[i] for i in order]

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=160)
    bars = ax.barh(names, mids, color=colors)
    for bar, val in zip(bars, mids):
        ax.text(bar.get_width() + 0.8, bar.get_y() + bar.get_height() / 2,
                 f"{val:.1f} KB", va="center", fontsize=9)
    ax.set_xlabel("Gzipped JavaScript, minimal app (KB) -- midpoint of sourced range")
    ax.set_title("Shipped JavaScript: ARKlight vs. Traditional Frameworks")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(f"assets/bundle-size-bar-{MODE}.png")
    plt.close(fig)

    # ---------------------------------------------------------- Pie chart

    pie_names = [n for n, *_ in SO2025]
    pie_vals = [pop for _, pop, _, _ in SO2025]
    total = sum(pie_vals)
    pie_pct = [v / total * 100 for v in pie_vals]
    pie_colors = ["#61dafb", "#dd0031", "#42b883", "#ff3e00"]  # React/Angular/Vue/Svelte brand-ish tones

    fig, ax = plt.subplots(figsize=(6, 6), dpi=160)
    wedges, texts, autotexts = ax.pie(
        pie_pct, labels=pie_names, colors=pie_colors, autopct="%1.0f%%",
        startangle=90, wedgeprops={"edgecolor": P["wedge_edge"], "linewidth": 2.5},
        textprops={"color": COLOR_INK},
    )
    for autotext in autotexts:
        autotext.set_color("#0c0c0e")
        autotext.set_fontweight("bold")
    ax.set_title("Relative Share of Current Use\n(React/Vue/Svelte/Angular only, normalized)")
    fig.tight_layout()
    fig.savefig(f"assets/adoption-pie-{MODE}.png")
    plt.close(fig)

    # --------------------------------------------------- Pipeline diagram

    stages = [
        "Python\nSource", "Python\nAST", "ARK\nAST", "Normalize", "Validate",
        "Website\nIR", "HTML/CSS/JS\nBackends", "Static\nFiles",
    ]
    fig, ax = plt.subplots(figsize=(11, 2.2), dpi=160)
    x = list(range(len(stages)))
    for i, label in enumerate(stages):
        ax.add_patch(plt.Rectangle((i - 0.42, 0), 0.84, 1, fill=True,
                                    facecolor=COLOR_BOX if i < len(stages) - 1 else COLOR_ARK,
                                    edgecolor=COLOR_ARK))
        ax.text(i, 0.5, label, ha="center", va="center", fontsize=8.5,
                 color=COLOR_INK if i < len(stages) - 1 else "white")
        if i < len(stages) - 1:
            ax.annotate("", xy=(i + 0.58, 0.5), xytext=(i + 0.42, 0.5),
                         arrowprops=dict(arrowstyle="->", color=COLOR_ARK))
    ax.set_xlim(-0.6, len(stages) - 0.4)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.set_title("ARKlight's Compiler Pipeline -- Nothing to the Right of \"Static Files\" Runs in the Browser", fontsize=10)
    fig.tight_layout()
    fig.savefig(f"assets/pipeline-diagram-{MODE}.png")
    plt.close(fig)

    # ------------------------------------- TypeScript strict family, by release

    COLOR_TS = "#3178c6"  # TypeScript blue, kept so the series reads as TypeScript


    def _release_key(release):
        return tuple(int(part) for part in release.split("."))


    # Every release worth a tick: each one that added a strict-family flag,
    # the one that added `strict` itself, and 6.0 (where strict became the default).
    ticks = sorted(
        {r for _flag, r in STRICT_FAMILY} | {STRICT_UMBRELLA_RELEASE, "6.0"},
        key=_release_key,
    )
    totals = [sum(1 for _f, r in STRICT_FAMILY if _release_key(r) <= _release_key(t)) for t in ticks]
    xs = list(range(len(ticks)))

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=160)
    ax.step(xs, totals, where="post", color=COLOR_TS, linewidth=2)
    ax.plot(xs, totals, "o", color=COLOR_TS)
    for x, total in zip(xs, totals):
        ax.text(x, total + 0.35, str(total), ha="center", fontsize=9,
                color=COLOR_INK,
                bbox=dict(facecolor=COLOR_BG, edgecolor="none", pad=1.0))

    umbrella_x = ticks.index(STRICT_UMBRELLA_RELEASE)
    ax.axvline(umbrella_x, color=COLOR_OTHER, linestyle="--", linewidth=1)
    ax.text(umbrella_x + 0.1, 0.4, f"strict added ({STRICT_UMBRELLA_RELEASE})", fontsize=8.5, color=COLOR_MUTED)
    if STRICT_DEFAULT_IN_6_0:
        default_x = ticks.index("6.0")
        ax.axvline(default_x, color=COLOR_ARK, linestyle="--", linewidth=1)
        ax.text(default_x - 0.1, 0.4, "strict on by default (6.0)", fontsize=8.5,
                color=COLOR_ARK, ha="right")

    ax.set_xticks(xs)
    ax.set_xticklabels(ticks)
    ax.set_ylim(0, len(STRICT_FAMILY) + 1.5)
    ax.set_xlabel("TypeScript release (evenly spaced, not to a time scale)")
    ax.set_ylabel("Flags in the strict family")
    ax.set_title("TypeScript's strict family keeps growing, then becomes the default")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(f"assets/strict-family-growth-{MODE}.png")
    plt.close(fig)


# ----------------------------------------- Favicon + header logo mark

# components/layout.py's page_shell() links assets/favicon.png on every
# page, and components/layout.py's brand() puts assets/arklight-logo.png
# next to the "ARKlight" wordmark in the header. Both are resized from
# assets/arklight-logo-source.png -- a vendored, unmodified copy of the
# real ARKlight-logo.png (same vendoring precedent as
# assets/arklight-badge.svg) -- rather than a placeholder mark, now that
# there's a real mascot/logo to use. The source PNG has a genuinely
# transparent background (confirmed: corner alpha == 0), so no
# background fill or masking is needed -- it already reads correctly
# over this site's dark theme as-is.
_logo_source = Image.open("assets/arklight-logo-source.png").convert("RGBA")

_header_logo = _logo_source.resize((256, 256), Image.LANCZOS)
_header_logo.save("assets/arklight-logo.png")

# Browsers render favicons small (16-48px in most tab bars); the
# mascot's fine linework (hair strands, thin red accents) turns to mush
# at that size straight off a 256px resize, so favicon.png gets its own
# smaller, slightly sharpened-by-resampling target size instead of
# reusing the header logo file.
_favicon = _logo_source.resize((128, 128), Image.LANCZOS)
_favicon.save("assets/favicon.png")

print(
    "Wrote assets/{bundle-size-bar,adoption-pie,pipeline-diagram,"
    "strict-family-growth}-{dark,light}.png, "
    "assets/arklight-logo.png, assets/favicon.png"
)
