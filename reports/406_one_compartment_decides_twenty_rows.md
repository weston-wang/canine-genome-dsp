# Report 406 — The compartment correction, carried across all 22

**Status:** completed. **Routes closed: 0.** Report 403 found the defect; this report repairs it everywhere and reports the cost.

## Two defects, pushing opposite ways

1. **The access values are too high.** `Arm.cns_access` was populated from the well-perfused *systemic* constants (0.85, 0.90). The measured per-modality parenchymal access is 40–48× smaller.
2. **The compartment is asserted for everyone.** `simulate_program` seeds a CNS reservoir in **all 22 diseases** at 1e-5–1e-3 of an 1e11-cell burden — **10⁶–10⁸ brain founders in every modelled animal**, for canine insulinoma and for a transmissible venereal tumour alike.

Fixing only the first collapses the headline **21/22 → 2/22**. That is not a discovery about canine oncology. **It is the second defect becoming visible once the first stops masking it.** Two errors had been cancelling.

## The signature that gives it away

Under corrected access, 22 diseases produce **only two distinct open-route signatures**: twenty open the *identical* seven routes (L1, L3, L5, L6, L7, L8, L10), two open none.

**Twenty different cancers do not fail in exactly the same seven ways.** That uniformity is one compartment failing with seven route tags reading through it — the same templating artefact this project was called out for before. It is reported as one finding, not twenty.

## All 22 under both readings

| | as shipped | corrected access |
|---|---|---|
| closed | **21/22** | **2/22** |
| survivors | — | `cns_tumour`, `leukemia` |

**Both survivors close because their catalogues already contain an arm delivered *into* the compartment**, not through the barrier. That is the sibling branch's own lesson arriving independently: stop rescuing poorly-penetrant drugs; cost an agent selected for CNS exposure.

## What is decided, and what is not

**Decided** — for the **7** diseases where a canine CNS route is a recognised clinical feature, corrected access is the figure that must be met. **2 close. 5 remain open:** hemangiosarcoma, histiocytic sarcoma, lymphoma, melanoma, nasal carcinoma.

**Not decided, and not resolved by fiat** — whether the blanket CNS reservoir is defensible for the other **15**. Removing it would restore all fifteen closures at a stroke, which is exactly the move invariant 7 forbids absent a per-disease basis, and per-disease canine brain-involvement frequencies are not in hand. **The 15 are reported closed-as-shipped with the route declared ungrounded — neither closed nor open.**

## What closing the five would take

One compartment-delivered, **non-division-gated** agent closes four of five, at these intracranial potencies — **a requirement, not a closure**:

| disease | bar (/day) | required intracranial potency (/day) |
|---|---|---|
| nasal carcinoma | 0.020 | **0.08** |
| melanoma | 0.050 | **0.15** |
| lymphoma | 0.090 | **0.20** |
| hemangiosarcoma | 0.090 | **0.20** |

These are steep — the largest is one agent halving the brain burden every few days.

**Histiocytic sarcoma closes at no potency probed**, and an ablation shows **no single arm property is load-bearing**: every property individually restored still leaves all seven routes open. Against a 0.19/day bar with the rest of the program delivering ~0.021 of its kill into the parenchyma, the deficit is **arithmetic, not mechanistic**. It remains the one row open on its own merits.

## A correction of my own earlier framing

I first ran the division-gating probe with `quiescent_retention=0.0`, which gives an agent no kill against non-dividing cells, and read the resulting failures as a finding. It was my bug. Corrected, four of five close. The negative that survives is histiocytic sarcoma's.

## Limitations

Modality is read from each arm's catalogue name, so an unusually named arm is priced as a small molecule — the most pessimistic class, not always the right one. The ported access figures are a sibling branch's, and only the leptomeningeal small-molecule figure there is marked measured. Recognised-route membership is a coarse clinical judgement, not a frequency.

> **Extended by report 407.** The requirement table above is tested there against the
> best oral brain penetrance on record and **fails in all five** — the deficit is not
> answered by engineering a more penetrant drug. Report 407 also explains why the two
> survivors above survive: they are the only two whose catalogues contain an arm
> delivered *into* the compartment, and for lymphoma that absence turns out to be an
> enumeration defect rather than a biological one.

> **Advanced by report 409.** Four of the seven route memberships asserted above are
> now grounded in canine case series, and the compartment is found to be misspecified
> in **kind** as well as value: the engine seeds it from circulation, while every
> documented canine case either **arises in** the compartment or reaches it by
> **contiguous extension**. Correcting that closes nasal carcinoma (7 routes → 0) and
> rescues nothing else, taking the corrected-access headline to 3 of 22.

> **Advanced by report 410.** The per-disease canine brain-involvement frequencies named
> above as missing are published. They **ground** hemangiosarcoma and melanoma (taking
> grounded memberships to 6 of 7), **refute** osteosarcoma, mast cell tumour and multiple
> myeloma, which appear nowhere in a 58-dog brain-metastasis series, and leave CTVT,
> insulinoma and phaeochromocytoma undecided as too rare for absence to count.

> **The cause is named in report 413.** The identical seven-route signature across twenty rows
> comes from one line — `cns_seeding_fraction=10 ** rng.uniform(-5, -3)` — applied to every
> disease with no citation, derivation or note. Report 413 grades it bare `ASSUMED`, builds a
> mechanistic replacement, and **refutes the replacement** on an out-of-sample test. The defect
> is diagnosed; it is not fixed.
