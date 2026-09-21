"""
Generates the chart assets referenced by pages/bundle_size.py,
pages/adoption.py and pages/type_checking.py. Run once, before
`arklight build`. Not an ARKlight module -- ARKlight itself never
touches matplotlib; it only ever sees the finished PNGs under assets/.

Ported from main's generate_assets.py for the SoA (Separation of
Areas) branch: the only change is where the two datasets come from --
main's monolithic data.py doesn't exist here, so BUNDLE_SIZE/SO2025
are imported from their real homes, content/bundle_size.py and
content/adoption.py, same values either way (see content/__init__.py:
"frozen, single-source-of-truth data, one module per domain").
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from content.adoption import SO2025
from content.bundle_size import BUNDLE_SIZE
from content.type_checking import (
    STRICT_DEFAULT_IN_6_0,
    STRICT_FAMILY,
    STRICT_UMBRELLA_RELEASE,
)

plt.rcParams.update({
    "font.family": "sans-serif",
    "axes.edgecolor": "#444",
    "axes.labelcolor": "#222",
    "text.color": "#222",
    "xtick.color": "#444",
    "ytick.color": "#444",
})

COLOR_ARK = "#7c3aed"
COLOR_OTHER = "#94a3b8"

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
fig.savefig("assets/bundle-size-bar.png")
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
    startangle=90, wedgeprops={"edgecolor": "white", "linewidth": 1.5},
)
ax.set_title("Relative Share of Current Use\n(React/Vue/Svelte/Angular only, normalized)")
fig.tight_layout()
fig.savefig("assets/adoption-pie.png")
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
                                facecolor="#ede9fe" if i < len(stages) - 1 else "#7c3aed",
                                edgecolor="#7c3aed"))
    ax.text(i, 0.5, label, ha="center", va="center", fontsize=8.5,
             color="#222" if i < len(stages) - 1 else "white")
    if i < len(stages) - 1:
        ax.annotate("", xy=(i + 0.58, 0.5), xytext=(i + 0.42, 0.5),
                     arrowprops=dict(arrowstyle="->", color="#7c3aed"))
ax.set_xlim(-0.6, len(stages) - 0.4)
ax.set_ylim(0, 1)
ax.axis("off")
ax.set_title("ARKlight's Compiler Pipeline -- Nothing to the Right of \"Static Files\" Runs in the Browser", fontsize=10)
fig.tight_layout()
fig.savefig("assets/pipeline-diagram.png")
plt.close(fig)

# ------------------------------------- TypeScript strict family, by release

COLOR_TS = "#3178c6"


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
            bbox=dict(facecolor="white", edgecolor="none", pad=1.0))

umbrella_x = ticks.index(STRICT_UMBRELLA_RELEASE)
ax.axvline(umbrella_x, color=COLOR_OTHER, linestyle="--", linewidth=1)
ax.text(umbrella_x + 0.1, 0.4, f"strict added ({STRICT_UMBRELLA_RELEASE})", fontsize=8.5, color="#444")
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
fig.savefig("assets/strict-family-growth.png")
plt.close(fig)

# --------------------------------------------------------- Favicon

# components/layout.py's page_shell() links assets/favicon.png on every
# page; without this the link 404s. A plain 64x64 mark in the site's
# violet -- deliberately not a logo, just enough that the tab isn't blank.
fig = plt.figure(figsize=(0.64, 0.64), dpi=100)
fig.patch.set_facecolor(COLOR_ARK)
fig.text(0.5, 0.47, "A", color="white", ha="center", va="center",
         fontsize=30, fontweight="bold")
fig.savefig("assets/favicon.png", facecolor=fig.get_facecolor())
plt.close(fig)

print("Wrote assets/bundle-size-bar.png, assets/adoption-pie.png, assets/pipeline-diagram.png, assets/strict-family-growth.png, assets/favicon.png")
