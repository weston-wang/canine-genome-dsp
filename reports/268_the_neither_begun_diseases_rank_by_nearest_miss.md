# Report 268 — The sixteen neither-begun diseases, ranked by nearest-miss on the two universal axes

**Claim level:** computationally_predicted (cross-cut over live ledgers; sets no clearance value, moves no
route).
**Scope:** the 16 diseases that have begun neither universal axis, across the 22-disease atlas.
**Module:** `canine_onc.escape.the_neither_begun_diseases_rank_by_nearest_miss`.

## The question

Reports 265 and 266 characterised the diseases that have *begun* to close a universal axis (sanctuary:
five; immune: two). Report 264 identified **sixteen** that have begun *neither* — both immune and sanctuary
fully OPEN — the furthest from a durable programme. Of those sixteen, where would effort most plausibly
move durability?

## The nearest-miss grade

An OPEN universal-axis route graded **MEASURED** carries a *nearest-miss*: an obtainable agent already
measurably engages the axis but meets the bar at no site ("measured engagement, no site where it is met").
An OPEN route with no measured grade has *nothing engaged* — closing it needs a de-novo effector, a harder
ask. Read live, the sixteen split:

| tier | n | diseases (axis · nearest-miss agent) |
|---|---:|---|
| **engaged but sub-bar** (highest-value targets) | **4** | hemangiosarcoma (immune · anti-eVim vaccine + doxorubicin), mct (immune · gilvetmab anti-PD-1), melanoma (immune · Oncept + gilvetmab), urothelial (sanctuary · local trigonal/obstructive-compartment modalities) |
| **nothing engaged on either axis** | 12 | agasaca, cns_tumour, gastric_intestinal_carcinoma, histiocytic_sarcoma, leukemia, lymphoma, multiple_myeloma, nasal_carcinoma, oral_scc, pheochromocytoma, pulmonary_carcinoma, soft_tissue_sarcoma |

## Reading

Among the sixteen furthest-from-durable diseases, the two universal axes are **not uniformly blank**: four
carry a measured foothold on one axis (three immune, one sanctuary). Those four are the **highest-value
real-world targets**, because the hard step — engaging the universal axis at all — is already measured; the
task is to push a measured-but-sub-bar signal over the bar, not to find an effector. The other twelve are
further still: closing a universal axis for them needs a de-novo tumour-directed effector or a
sanctuary-crossing modality that does not exist in the current canine evidence.

Note the asymmetry mirrors reports 265/266: three of the four footholds are on the **immune** axis (PD-1
blockade / therapeutic vaccines engage measurably but sub-bar), and only one on the sanctuary axis — the
immune axis is where measured engagement is most available even among the not-begun, yet still closes
nowhere.

All sixteen remain **OPEN on both universal axes.** This ranks the open frontier; it closes nothing.

## Limitations

- A measured nearest-miss is a foothold, not a closure — the ranking moves no route.
- "Highest-value" ranks tractability of the *first* step (engaging the axis), not likelihood of closure; a
  measured engagement that meets the bar at no site may never reach it.
- "Nothing engaged" is the current obtainable-evidence state; a new agent would move a disease into the
  nearest-miss tier.
- The grade is MEASURED-vs-not on an OPEN route — a coarse ordering, not a within-tier rank.
- Read live; returned agent descriptors have PMIDs stripped, so the module adds and re-cites no citation.
- Full limits in `what_this_ranking_does_not_establish()`; the last asserts the report **sets no clearance
  value and moves no route.**

## Reproduce

```python
from canine_onc.escape.the_neither_begun_diseases_rank_by_nearest_miss import (
    decide_the_neither_begun_ranking)
d = decide_the_neither_begun_ranking()
assert d == {"n_neither_begun": 16, "n_immune_nearest_miss": 3, "n_sanctuary_nearest_miss": 1,
             "n_no_engaged_effector": 12, "route_moved": False}
```

Credit: `registry.ESCAPE_REGISTRY` immune/sanctuary routes read live via the report-261 reader; membership
via `the_universal_binding_axes`; completes the two-axis atlas with reports 264/265/266.
