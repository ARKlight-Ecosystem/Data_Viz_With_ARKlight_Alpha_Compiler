"""
/playground content.

Per-card expand/collapse data, one entry per framework, reusing
content.features.OUTPUT_MODEL_CARDS (the same copy already used on
/architecture) rather than inventing new text for the same claim --
(key, name, summary, detail, is_hero).

`key` is kept even though pages/playground.py's FrameworkCard no
longer needs it for a State(...) name (component(state=...), alpha
v0.062, namespaces each call site's state automatically) -- it's
still a stable, lowercase identifier useful as a dict/loop key
elsewhere, and dropping the tuple shape would be more diff than it's
worth for a field nothing else currently requires removing.
"""

from content.features import OUTPUT_MODEL_CARDS

PLAYGROUND_CARDS = [
    (name.lower(), name, summary, detail, is_hero)
    for name, summary, detail, is_hero in OUTPUT_MODEL_CARDS
]

# Seed rows for the task-list demo (pages/playground.py's `_task_list()`).
# Plain strings, not `{text, done}`-shaped records: `Repeat(...)` is
# scoped to one scalar value per item, not per-field access into a list
# of records (docs/build-log/REACT-SVELTE-SEAMS.md, seam 2) -- so the
# demo itself is written the way the feature actually works today,
# rather than reaching for a shape it can't express.
TASK_SEED = [
    "See the list re-render without a page reload",
    "Add one of your own below",
]
