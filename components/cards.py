# include <stdlib.ARKlight>
from __future__ import annotations


def card_class(is_hero: bool = False) -> str:
    """
    The "card" vs. "card bento-hero" class-name decision, centralized.
    Three call sites (Home's link grid, Architecture's output-model
    cards, /playground's framework cards) all made this same decision
    independently before this split -- worth naming once rather than
    re-deriving the string each time.

    Also carries `.reveal` (services/styles.py): paired with
    `on_reveal="reveal"` at each call site (CARD_REVEAL below), one
    shared `IntersectionObserver` fades/slides each card up the first
    time it enters the viewport. Centralized here for the same reason
    the card/hero split is -- so a call site can't add one half of the
    pair and forget the other.
    """
    base = "card bento-hero" if is_hero else "card"
    return f"{base} reveal"


# `on_reveal="reveal"` as a kwarg, not folded into `card_class()`'s
# return value -- it's a distinct prop (`data-ark-on-reveal`), not a
# class name, but every `card_class()` call site needs both, so this
# constant keeps `on_reveal=CARD_REVEAL` next to `class_name=card_class(...)`
# at each one instead of repeating the literal string "reveal" three times.
CARD_REVEAL = "reveal"


def card_grid(*cards):
    """
    Wraps already-built card nodes in the `.grid` bento layout.
    Deliberately takes finished nodes rather than raw data + a
    template -- card *content* varies too much across call sites
    (a plain Link, a Heading+Text pair, a full State/Action/Bind.when
    interactive panel) to usefully generalize; only the grid wrapper
    itself is common enough to share.
    """
    return Container(*cards, class_name="grid")
