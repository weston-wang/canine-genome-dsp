# Report 312 — melanoma has a hole where osteosarcoma has a decay

Disease 3 of 22. This is the report where the rewiring starts paying: two diseases now fail for
**mechanistically different reasons**, and the difference is derived from the arm specifications
rather than asserted in prose.

## The structural difference

| | non-chemo arms | antigen-dependent? | untouched states | failure mode |
|---|---|---|---:|---|
| osteosarcoma | inhaled IL-2 (NK/LAK), L-MTP-PE (macrophage) | **no** | **0** | potency decay |
| melanoma | Oncept tyrosinase vaccine | **yes** | **16** | coverage hole |

Osteosarcoma's two immune arms are neither chemotherapeutic nor antigen-directed. NK killing is
not MHC-restricted — MHC-low cells are *preferred* NK targets — and macrophage activation is
antigen-non-specific. Coverage is therefore complete, and the verdict turns entirely on whether
the potency persists (report 311).

Melanoma's only non-chemotherapy arm raises a response **against tyrosinase**. Carboplatin and
toceranib both die to the measured cross-resistant tail; the vaccine dies to antigen loss. So a
cell that is **both chemo-resistant and antigen-negative is touched by no arm at all** — all 16
untouched states carry exactly that pair.

## Why this matters: a hole is not a thin margin

The repository's own `missing_arm` states the principle: *"A state with zero kill is not a thin
margin — it is a hole in the program. It grows at the full growth bar forever, so no duration,
potency or schedule reaches it."*

The dynamics confirm it. Melanoma stays open at **every** vaccine efficacy, 0.25 through **1.00**:

| vaccine efficacy | routes open |
|---|---|
| 0.25 | all nine |
| 0.60 | all nine |
| **1.00** | **all nine** |

Contrast osteosarcoma, which closes everything at full potency. Melanoma's failure cannot be
dosed away; osteosarcoma's might be.

## The forward path, derived rather than argued

`missing_arm`'s own answer: *"an arm whose mechanism is neither chemotherapeutic nor
antigen-directed."*

Melanoma needs exactly the arm class osteosarcoma already has — an antigen-independent,
non-chemotherapeutic effector. Inhaled liposomal IL-2 (NK/LAK) and L-MTP-PE (macrophage
activation) are both **licensed-today canine agents with canine precedent**, and neither is
defeated by tyrosinase loss. That is a concrete, buildable, falsifiable prescription produced by
the model, not by analogy.

**Falsifier:** if a tyrosinase-negative canine melanoma population is shown to be cleared by the
vaccine-containing program, the coverage hole is not real and this prescription is wrong.

## Honest limits

- Grosenbaugh 2011 ([PMID 22126691](https://doi.org/10.2460/ajvr.72.12.1631)) measured survival
  against **53 historical controls**, not a randomized concurrent arm. That bounds the canine
  value from above, so the vaccine arm carries `rests_on_a_ceiling` and an efficacy bracket
  graded at its adverse end.
- A PubMed search for a later canine study confirming or contradicting that benefit returned only
  the same paper. **No contradicting result is asserted, because none was found** — per invariant
  7, "not demonstrated in dogs" is not itself a gap. What is encoded is the design the paper
  itself reports.
- Kill rates remain **modelled per-day requirements**, not measurements. The trials establish
  that each agent has activity; the per-day rate is the modelling step, and every `source` says
  so.
- Amelanotic melanoma is a recognised presentation of canine oral melanoma, so the
  antigen-negative state is not hypothetical — but the *fraction* of such cells is swept, not
  measured.
