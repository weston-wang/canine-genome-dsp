# Report 095 — L7's efflux axis is measured, and five routes share one corner

**Status:** computationally_predicted · **Ledger effect:** none to the status line; L7's *reason*
changes, and the remaining gap collapses to one requirement · **Date:** 2026-12-18

## Why the quantity became measurable

Report 091 left L7 9.7% short: the resistant subclone must retain ≥ 0.3291 of backbone sensitivity
against a mean **assumed** at 0.30. An assumption sitting just *below* its own requirement is what
held P(a dog closes) to 0.007–0.25 — and under invariant 7 an assumed grade cannot close a route
regardless.

Report 094 pinned the lethal-burden depth at 1.5048 logs. That converts **any** canine lymphoma
median survival into a derived course-averaged kill, `k(T) = g − ln(10)·L/T`, with no free
parameter left. Before 094 every such inversion was a function of a swept scalar. This is the first
use of that.

According to PubMed, Vajdovich et al. (*Acta Vet Hung* 2018, PMID 29958524,
[DOI](https://doi.org/10.1556/004.2018.028)) stratify 33 dogs with multicentric lymphoma on
CHOP ± L-asparaginase by P-glycoprotein immunohistochemistry: median overall survival **240 d** at
Pgp positivity ≥ 35% versus **428 d** below it (relapse-free period 95 d vs 232 d; 18 of 33 dogs
Pgp-positive).

| endpoint | k(resistant) | k(sensitive) | retained | paired with the depth? |
|---|---|---|---|---|
| overall survival | 0.075563/day | 0.081904/day | **0.9226** | yes |
| relapse-free period | 0.053526/day | 0.075065/day | 0.7131 | **no** — see below |

All four derived kills land strictly inside (0, 0.090), which is a real self-consistency check: a
treated arm must show positive kill below the untreated bar, and nothing was tuned to make that so.

The RFP inversion is reported but not used as primary. The depth is defined presentation-to-death
and was derived from untreated *survival*, so pairing it with a relapse endpoint computes the rate
needed to traverse the full lethal depth in the time to relapse, which is not a kill rate. It is
reported because silently discarding the less favourable reading would be the wrong instinct — and
at 0.7131 it still clears the requirement by 2.17×.

## What the measurement does, and what it does not

The central value moves from 0.30 (below its requirement) to **0.9226 — 2.80× the requirement**,
and the implied population mean to 0.9578. The exact Beta tail, computed analytically rather than
by Monte Carlo because the quantity at issue is far smaller than any feasible sample can resolve:

| | P(a dog fails) |
|---|---|
| assumed mean 0.30, κ = 20 | **6.333e-01** |
| measured mean 0.9578, κ = 20 | **3.378e-10** |
| measured mean 0.9578, κ = 50 | 3.542e-22 |
| measured mean 0.9578, κ = 200 | 1.617e-81 |

Twenty-two orders of magnitude at κ = 50, on canine data rather than an assumption.

**L7 still does not close, and the reason is model *form*, not biology.** Retained sensitivity is
modelled as a Beta on (0, 1), which has positive mass below any threshold at every finite
concentration. The failing region is therefore never empty; the 0.0 reached at κ = 1000 is
double-precision underflow, not an exact zero. Invariant 7 makes durability a conjunction and never
odds, and 3.4e-10 per dog is odds. Report 058 recorded the same lesson — unanimity over a finite
sample is not emptiness of the region — so this module refuses the promotion rather than rounding
the tail away.

## The mechanistic floor, which needs no distribution

A Beta tail can be escaped by bounding the quantity *mechanically*. P-glycoprotein (ABCB1) effluxes
hydrophobic small molecules of roughly 300–2000 Da. Three arms are not pump cargo **on molecular
grounds** — a stronger claim than a literature lookup, because it depends on no assay:

- caninized anti-CD20 mAb — a ~150 kDa IgG acting extracellularly on CD20
- tandem CD19/CD20 effector — a protein/cell effector engaging from outside the membrane
- oncolytic virus — receptor-mediated entry and replication, not an effluxable solute

Those three alone deliver **0.2655/day = 2.950× the bar**, and all three are MOMP-independent, so
the figure holds at the deficient corner report 090 showed a conjunction must be decided at. The six
small-molecule arms are conservatively treated as *possible* substrates and excluded, making this a
lower bound.

**Efflux-mediated resistance does not defeat this program** — consistent with L1 already being
CLOSED. L7's requirement on the efflux axis is met with a 2.95× margin.

## The finding that outranks L7

Adding one further trait destroys it. With `antigen_negative` set, both antibody arms are defeated
and the non-effluxable set collapses to the oncolytic alone at **0.0255/day = 0.283× the bar**. At
the worst corner — antigen-negative **and** quiescent **and** adherent — the full nine-arm program
delivers **0.004339/day, 4.8% of the bar**.

So L7's residual was never retained sensitivity. It is antigen loss, and it is **the same corner
that blocks L4, L5, L6 and L8**. Five of the six unclosed routes fail at one shared state: the
antigen-negative, non-cycling, matrix-adherent cell. Every arm surviving antigen loss is either
MOMP-dependent — and so dies at the deficient corner — or is the single oncolytic at 28.3% of the
bar.

**That reframes what the program needs: not five mechanisms, one.** A MOMP-independent,
antigen-independent, division-independent arm delivering ≥ 0.090/day moves L4, L5, L6, L7 and L8
together. Report 093's census found no unpriced modality supplying it among the nine examined, so
the gap is now a single well-specified requirement rather than six diffuse ones — the most useful
form a negative result on this program has taken.

## Ledger

**4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL (L5, L6, L7, L8, L10) / 1 OPEN (L4) → NOT DURABLE.**
Unchanged.

## Limitations

- 33 dogs, single centre, IHC with a 35% cut chosen in that study; the stratum medians carry no
  published confidence interval, so none is propagated.
- **The depth is assumed equal in both Pgp strata.** The ratio is sensitive to it and the
  assumption is unverifiable from the published summary. Across the full admissible depth range
  (1.5048–1.9543 logs) the OST-derived retained sensitivity moves only 0.9226 → 0.8964, so the
  conclusion is robust even though the point value is not.
- The measurement is between-dog, not within-tumour. It answers "does the program still kill when
  the resistant phenotype dominates a tumour", which is what L7 needs, but it is not a subclone
  competition measurement.
- P-glycoprotein is one resistance axis; a subclone resistant by another mechanism is not covered
  by the non-substrate floor. Antigen loss is exactly such a mechanism, which is this report's
  main result.
