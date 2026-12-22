# Report 267 — The two universal axes survive independent reconstruction from the named taxonomy

**Claim level:** computationally_predicted (robustness check reusing the external-taxonomy audit; sets no
clearance value, moves no route).
**Scope:** the foundation of the universal-axis arc (report 261), across all 22 ledgers.
**Module:** `canine_onc.escape.the_universal_axes_are_grounded_in_the_named_taxonomy`.

## Why this check

Report 261's central claim — immune evasion and the anatomical sanctuary are the only two escape axes
non-closed in every one of the 22 diseases — was read from the project's *own* ledgers. A ledger's own
route list cannot certify its own completeness (`audit.py`, rules 9/16): asking "what is missing?" while
re-reading the list that shaped the question finds nothing. The platform already carries the fix — rebuild
the candidate universe from an **external taxonomy that does not know about this project** and diff
(`audit.audit_universe`, `EXTERNAL_TAXONOMY` = Hanahan 2022 hallmarks + Holohan 2013 / Vasan 2019 resistance
categories). This report runs that audit across all 22 ledgers and asks two questions of the universal-axis
finding.

## 1 — Is it an enumeration artifact? No.

| metric | result |
|---|---|
| immune axis enumerated | 22 / 22 |
| sanctuary axis enumerated | 22 / 22 |
| `complete_against_taxonomy` | 22 / 22 |
| NEW_GAP on immune | 0 |
| NEW_GAP on sanctuary | 0 |

Every disease's enumeration covers both axes, and the independent audit finds no gap on either. The
universal-axis finding is a real non-closure pattern, not "two axes we happened to list."

## 2 — Are the axes canonical, or idiosyncratic to the 10-route scheme? Canonical.

Both map to **named entries** in the external taxonomy, independent of this project's route tags:

- **immune** ← **H7** "avoiding immune destruction" (Hanahan 2022 hallmark)
- **sanctuary** ← **H6** "invasion & metastasis / sanctuary seeding" (Hanahan 2022 hallmark) **and** **R7**
  "pharmacological sanctuary (CNS / privileged site)" (Holohan 2013 resistance category)

The sanctuary axis is **doubly grounded** — it is both a growth hallmark (how the tumour reaches the
privileged site) and a drug-resistance category (why therapy fails to follow it there). The immune axis is
a single core hallmark. That the two axes a durable programme cannot close are exactly the two an external
hallmark/resistance taxonomy names as central escape categories is independent corroboration of report 261:
the universal blockers are not an artifact of our enumeration; they are the canonical escape categories, and
the atlas simply shows no obtainable canine agent closes them for a population.

## Limitations

- Corroborates that the two axes are real and canonical; says nothing about *closing* them, moves no route.
- The axes are matched against the named Hanahan/Holohan/Vasan set; a different external taxonomy could
  partition escape categories differently.
- `complete_against_taxonomy` means every taxonomy axis is enumerated somewhere in each ledger — not that
  each is closed or exhaustively detailed.
- Reuses `audit_universe` over existing ledgers and the committed `EXTERNAL_TAXONOMY`; introduces no new
  biological value and re-cites no PMID.
- Full limits in `what_this_taxonomy_grounding_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.the_universal_axes_are_grounded_in_the_named_taxonomy import (
    the_independent_audit_across_the_atlas, the_universal_axes_map_to_named_entries)
a = the_independent_audit_across_the_atlas()
assert a["universal_axes_are_not_an_enumeration_artifact"] is True
m = the_universal_axes_map_to_named_entries()
assert {e["tag"] for e in m["sanctuary"]} == {"H6", "R7"}
```

Credit: `audit.audit_universe` and `audit.EXTERNAL_TAXONOMY` (Hanahan 2022 hallmarks; Holohan 2013 / Vasan
2019 resistance), read over `registry.ESCAPE_REGISTRY` live; corroborates report 261.
