# Report 265 — The sanctuary axis is PARTIAL by four distinct mechanisms, unified by one wall

**Claim level:** computationally_predicted (mechanistic cross-cut over live ledgers; sets no clearance
value, moves no route).
**Scope:** the five sanctuary-PARTIAL diseases of the 22-disease atlas.
**Module:** `canine_onc.escape.the_sanctuary_axis_is_partial_by_four_mechanisms_one_wall`.

## The question

Report 261 named the sanctuary axis one of the two universal blockers; report 263 worked one sanctuary
case (thyroid, radioiodine); report 264 found the sanctuary axis is PARTIAL in five diseases. Are those
five PARTIAL by the *same* mechanism or different ones — i.e. is "the sanctuary axis" one barrier or a
family?

## The result — four mechanisms, read live

All five sanctuary routes are **L6, PARTIAL, MEASURED, bar-meeting**, and they close their partial slice by
four mechanistically distinct routes (each classified from the ledger's live closing-mechanism string; a
ledger edit that changed a mechanism would fail the match and force this analysis to be re-examined):

| mechanism family | disease(s) | what it handles | what it leaves |
|---|---|---|---|
| **escape-by-rarity** | CTVT, hepatocellular | resectable/clearable primary; metastasis uncommon | the rare established reservoir |
| **systemic cytostatic interval-control** | insulinoma | delays metastatic progression (toceranib) | a controlled-not-cleared reservoir |
| **perioperative-window antimetastatic prophylaxis** | mammary | limits *new* surgical seeding (desmopressin) | the already-seeded reservoir |
| **biological-targeting delivery** | thyroid | reaches iodine-avid distant disease (radioiodine) | the non-avid subtype |

## One wall

Five diseases, four mechanisms, **one wall.** Every route is PARTIAL and none is CLOSED, because none of the
four eradicates the **established macrometastatic reservoir** for the population — each handles a different
slice (primary/bulk, interval, perioperative window, avid subtype) but not the established distant disease.

That shared wall is *why* the sanctuary axis is universal in report 261: its irreducibility is
**mechanism-independent**. Four unrelated partial strategies all stop at the same place, so the barrier is
not "one missing modality" — it is the general problem of eradicating established distant disease
subtype-agnostically. This is a stronger claim than report 263's single case: the thyroid ceiling is not a
peculiarity of radioiodine; it recurs under three other mechanisms.

## Consequence and falsifier

Closing the sanctuary axis for a population requires a modality that **eradicates established distant
disease subtype-agnostically** — none of the four obtainable mechanisms does. A modality that did (in any
of the five diseases) would breach the wall and close the axis for that disease. That is the explicit,
falsifiable target; the platform encodes it rather than asserting the wall is permanent.

## Limitations

- All five routes are PARTIAL; this explains why they stop short, it moves none of them.
- The four families are read from five live mechanism strings — descriptive of the current atlas, not a
  closed taxonomy; a sixth sanctuary-PARTIAL disease or a re-grounded mechanism could add or merge a family.
- The shared wall is the current obtainable-evidence boundary, not a proof of impossibility.
- The classification re-cites no PMID and introduces no new biological value.
- Full limits in `what_this_family_analysis_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.the_sanctuary_axis_is_partial_by_four_mechanisms_one_wall import (
    the_four_partial_mechanisms, the_shared_wall_is_the_established_macrometastatic_reservoir)
assert len(the_four_partial_mechanisms()) == 4
w = the_shared_wall_is_the_established_macrometastatic_reservoir()
assert w["all_partial"] and w["none_closed"] and w["irreducibility_is_mechanism_independent"]
```

Credit: `registry.ESCAPE_REGISTRY` sanctuary routes read live via the report-261 reader; CTVT / thyroid
detail from reports 260 / 263; distance metric from report 264.
