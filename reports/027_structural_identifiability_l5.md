# 027 — Why L5 stays open: a structural identifiability result, not a data gap

**Claim level: computationally_predicted (a model-based negative result).**
Nothing here is a clinical recommendation.

## The question this answers

The standing instruction on this work is that model-based closure is acceptable where
the model is high-fidelity and trustworthy. Reports 024–026 closed routes by *scoping*
arguments (irrelevance) and established that lever's boundary at two routes. The fair
remaining objection is that **no route has been closed by a quantitative model**, and
that "no canine measurement exists" is a weak reason for leaving 140 cells open — it
does not distinguish a parameter nobody has bothered to measure from one that *cannot*
be recovered from the data that exists.

This report settles that distinction for the largest OPEN block.

## The model layer already exists

`canine_onc.escape` carries one quantitative model per route — `efflux_kinetics` (L1),
`driver_addiction` (L2), `bypass_kinetics` (L3), `apoptotic_priming` (L4), `persister`
(L5), `sanctuary` (L6), `clonal_coverage` (L7), `niche_protection` (L8),
`immune_dynamics` (L9), `metabolic_dependency` (L10). The calibration ledger reports
their state across the 144 OPEN cells:

| State | Cells |
|---|---|
| CALIBRATED (measured canine closing parameter) | **0** |
| BOUNDED (a measured canine quantity constrains the timescale) | **4** |
| UNCALIBRATED (no canine measurement) | **140** |

The four BOUNDED cells are lymphoma L5 (×3 programs) and osteosarcoma L10. L5 is the
best target: 24 OPEN cells, a model with a derived closure condition, and a measured
canine quantity attached.

## What the model says closure requires

`persister` derives the load-bearing result. For the two-state system (proliferating
`P`, quiescent `Q`) the on-therapy eradication rate is **capped at `beta + kp`**
regardless of cytotoxic dose, where `beta` is the dormancy-exit (wake-up) rate and `kp`
a persister-directed kill. Dose escalation cannot out-run deep dormancy. **Closing L5
therefore requires knowing `beta`.**

## What the measured data actually constrains

According to PubMed, the cited source (PMID:42847792,
[DOI](https://doi.org/10.4142/jvs.25370)) reports that MRD assessment by ASO-PCR and NGS
"enables detection of molecular relapse **42-168 days before clinical manifestation** in
canine lymphoma."

That is a **lead time**, not a time from end-of-therapy to relapse — and the distinction
decides the result. The calibration note previously described it as bounding "the
persister timescale", which is too loose; it has been corrected. Off therapy,

    dP/dt = (g - alpha)P + beta·Q,    dQ/dt = alpha·P - beta·Q

with dominant eigenvalue

    lambda_off = [ (g - alpha - beta) + sqrt((g - alpha - beta)² + 4·beta·g) ] / 2

and `t_lead = ln(10)·L / lambda_off` for an assay gap of `L` decades. `beta` *does*
appear here (as `beta → 0`, `lambda_off → g - alpha`; as `beta → ∞`, `lambda_off → g`),
so this is **not** a case of the parameter being absent from the observable. It is
under-determination: one measured number against three unknowns, with `L` itself not
measured by the source.

## Result: non-identifiable, robustly

`escape.identifiability` sweeps the consistent set. A `beta` counts as consistent if
*any* nuisance combination reproduces a lead time inside the measured window — the
correct test, since a parameter is only pinned when no nuisance value can rescue the
alternatives.

| Assay gap (decades) | `beta` consistent with 42–168 d | Decades spanned |
|---|---|---|
| 3.0 | 0.001 – 5.0 /day | 3.7 |
| 3.5 | 0.001 – 5.0 /day | 3.7 |
| 4.0 | 0.001 – 5.0 /day | 3.7 |
| 4.5 | 0.001 – 5.0 /day | 3.7 |
| 5.0 | 0.001 – 5.0 /day | 3.7 |

**Every value in the grid is consistent, at every assay gap.** The cap `beta + kp`
therefore has no useful lower bound, and **L5 cannot be decided on this observable** —
not for want of more of it, but because it is the wrong observable. Fixing `g` and
`alpha` at exact values still leaves `beta` spanning 2 decades, so the failure is
intrinsic to the measurement rather than an artefact of sweeping nuisance parameters.

**The method is not vacuous.** A positive control generates synthetic data from a known
`beta = 0.05 /day` with nuisances fixed and a tight window, and recovers it exactly
(0.00 decades spanned). A procedure that answered NON_IDENTIFIABLE unconditionally would
prove nothing; this one returns IDENTIFIED when the data genuinely pins the parameter.
The synthetic data is used only to verify the software and is not canine evidence
(AGENTS.md invariant 1).

## What would close it (AGENTS.md invariant 3)

The model names its own decisive experiment. The on-therapy decline rate converges to
`-(beta + kp)`, so **serial MRD sampled during remission** measures the cap directly,
whereas MRD sampled at relapse measures off-therapy regrowth and cannot. The required
change is a **sampling schedule on an assay that already exists** (ASO-PCR/NGS), not a
new assay: quantify the MRD decay slope across successive on-therapy cycles in dogs in
clinical remission.

* A slope steeper than the growth bar would **close** L5.
* A plateau would **confirm it open** and measure how deep the dormancy is.

## Honest accounting

This report closes **no route**. The verdict stands at **144 OPEN / 83 PARTIAL /
23 CLOSED**. What it changes is the *status of the reason*: for the largest open block,
"we lack a measurement" becomes "this measurement provably cannot answer the question,
and here is the one that can, on existing equipment". Per AGENTS.md, negative results
are first-class outputs, and a model that honestly reports it cannot close a route is
doing the job the model exists for — `persister_closure` already refuses to emit CLOSED
on an unmeasured basis, and this report explains why that refusal is correct rather than
merely conservative.

The same analysis should be run on the remaining nine route models. Where a closing
parameter turns out to be identifiable from data that exists, that is a closure waiting
to be computed; where it does not, the cell gets a named experiment instead of a shrug.
