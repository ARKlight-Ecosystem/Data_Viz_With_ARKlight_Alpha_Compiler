"""
Compatibility check -- downgraded from a hard gate to an informational
report, because the premise it used to enforce is no longer true.

History, so the next person doesn't have to re-derive this: this guard
originally raised SystemExit unless `component`/`Prop`/`ComponentState`
(the v0.060 "user-defined, reusable components" milestone, which
/playground and /bundle-size's budget checker depend on) were present,
on the theory that main never had them and only alpha did. That theory
is now false, checked directly rather than assumed: a clean
`pip install arklight==0.70.2` (current PyPI, the main-line release)
exposes all three (`hasattr` on a real import, not inferred from
`arklight/api.py`'s source), and a real `arklight build site.py -o ARK`
against that install completes successfully end-to-end. Main caught up,
the same way it previously caught up on `Site.style(...)` and `Page(...)`
head metadata -- see README.md's version-history section for that
pattern repeating.

What *does* still differ, confirmed by diffing `arklight/` between a
fresh clone of this repo's `ARKlight` (main) and `ARKlight-Alpha`
directly: alpha ships an extra `seo` backend (`robots.txt`,
`og-image.svg` in the build output) that main does not. That's
cosmetic for this site, not load-bearing -- nothing in `pages/` or
`content/` requires those files to exist, and the main build above
produced a complete, correct `ARK/` without them. So there is currently
no feature this project actually needs that only one channel provides;
this function no longer has anything honest to gate on, and a stale
gate that doesn't match reality is worse than no gate, so it just
reports instead.

Kept as its own service module (not inline in site.py) for the same
reason as before -- "what did we build against" is infrastructure, not
site content or routing.
"""

from __future__ import annotations


def check_arklight_compatibility() -> None:
    """Print what ARKlight is actually installed. Never raises -- see module docstring for why this is no longer a gate."""
    import arklight

    installed_version = getattr(arklight, "__version__", "unknown")
    channel = getattr(arklight, "CHANNEL", "unknown")
    has_components = all(hasattr(arklight, f) for f in ("component", "Prop", "ComponentState"))

    print(
        f"[compatibility] ARKlight {installed_version} (channel={channel!r}). "
        f"component()/Prop/ComponentState present: {has_components}. "
        + (
            "Building on 'alpha': expect an extra seo backend pass "
            "(robots.txt, og-image.svg) that 'main' doesn't produce -- "
            "cosmetic only, not required by this site."
            if channel == "alpha"
            else "Building on 'main': this is a supported path as of "
            "this check -- verified directly against a clean "
            "pip install, not assumed."
        )
    )
    if not has_components:
        # Kept as a real warning, not a historical artifact: if a
        # future release of either channel ever *regresses* this
        # (rather than the other direction this guard was originally
        # written for), /playground and /bundle-size will fail with a
        # much less legible AttributeError a few frames deeper. Still
        # not a hard exit -- see module docstring on why a gate that
        # can be wrong in either direction is worse than a warning.
        print(
            "[compatibility] WARNING: component()/Prop/ComponentState "
            "not found on this install. /playground and /bundle-size's "
            "budget checker use them and will likely fail below."
        )
