# Report 264 — Distance to a durable programme is the two-axis blockade; only CTVT has begun on both

**Claim level:** computationally_predicted (capstone meta-analysis over live ledgers; sets no clearance
value, moves no route).
**Scope:** all 22 enumerated escape universes.
**Module:** `canine_onc.escape.the_distance_to_durable_is_the_two_axis_blockade`.

## The question the arc implies

Report 261 found that immune and sanctuary are the only two escape axes non-closed in every disease.
Reports 262 and 263 showed each closes only in a subset on its most tractable case. This capstone asks
what those three together imply: how far is each disease from a durable programme, measured by how many
of the two universal axes it has even *begun* to close?

## The metric

For each disease, read its ledger live and record the status of its immune and sanctuary axes. An axis
is **begun** when it is PARTIAL rather than fully OPEN — some obtainable agent already shows MEASURED
partial closure (reports 262, 263). Count, per disease, how many of the two are begun (0, 1, or 2).

## The result — the atlas stratifies 1 / 5 / 16

| universal axes begun | n diseases | diseases |
|---|---:|---|
| **2 of 2** | **1** | CTVT |
| 1 of 2 | 5 | osteosarcoma (immune); hepatocellular, insulinoma, mammary, thyroid (sanctuary) |
| 0 of 2 | 16 | the rest |

- **CTVT is the only disease begun on both.** This is not a coincidence of the positive control — it is
  its mechanism. Vincristine cures the immunocompetent host (the immune axis is already near-solved) and
  CTVT metastasises only rarely (the sanctuary is already near-solved), so the two universal blockers are
  the two furthest along. That is why CTVT closes 7 of 10 routes while no other disease closes more than
  three. Report 260 showed even CTVT stays PARTIAL on both; *begun is not closed*.
- **Five diseases are begun on one** — the single-universal-axis frontier (reports 262 and 263 are the
  worked examples at each end of it).
- **Sixteen are begun on neither** — both universal axes fully OPEN, no obtainable agent showing even
  partial closure of either. These are the furthest from durable, whatever their other routes do.

## The organizing principle

Distance to a durable programme is **not** set by the many potency-answerable axes (apoptosis, bypass,
target, metabolic, …), which a better or combined drug can address. It is set by the two
host-state / compartment-access axes, and a disease's position in the atlas is read off how many of
those two it has begun. Durability requires closing **both** for the population; only CTVT is on the
board for both, and even it does not finish. That is the honest, atlas-wide answer to "will any
enumerated programme hold": none does, and the reason is the two-axis blockade.

## Limitations

- No disease is durable, or close. "Begun on both" (CTVT) still means PARTIAL on both (report 260).
- One axis begun leaves the other fully OPEN plus every other open route; it marks the frontier, not
  proximity to a cure.
- "Begun" is a status (PARTIAL vs OPEN), not a magnitude; it orders the atlas, it does not grade within a
  stratum.
- The strata are read live; a new obtainable agent, or a taxonomy change, could reclassify a disease.
- Full limits in `what_this_stratification_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.the_distance_to_durable_is_the_two_axis_blockade import (
    the_atlas_stratifies_by_universal_axis_progress)
s = the_atlas_stratifies_by_universal_axis_progress()
assert s["counts"] == {"both": 1, "one": 5, "neither": 16}
assert s["both_begun"] == ("ctvt",)
```

Credit: `registry.ESCAPE_REGISTRY` read live via `the_universal_binding_axes._axis_status_by_disease`;
CTVT / osteosarcoma / thyroid detail from reports 260 / 262 / 263.
