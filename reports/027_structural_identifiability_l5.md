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

---

## Addendum — the sweep across all ten route models

Report 027 closed with the note that this analysis should be run on the other nine
models. It has been. `identifiability.route_identifiability()` classifies each route's
closing parameter by how it relates to what a canine assay can supply:

| Route | Closing parameter | Status | Computable? |
|---|---|---|---|
| L1 efflux | pump level P vs influx | **REFUTED** | no |
| L2 driver | addiction depth δ | under-determined | no |
| L3 bypass | compensatory-flux gain c | under-determined | no |
| **L4 apoptosis** | anti-apoptotic buffer | **DIRECT** | **yes** |
| L5 persister | cap β + kp | under-determined | no |
| **L6 sanctuary** | delivered fraction φ | **DIRECT** | **yes** |
| L7 clonal | worst-subclone growth rate | under-determined | no |
| **L8 niche** | adherent fraction f, protection π | **COMPOSITE_IDENTIFIABLE** | **yes** |
| L9 immune | kill ceiling kmax, relief r | under-determined | no |
| L10 metabolic | plasticity φ | under-determined | no |

Three findings matter.

**L1 is refuted, not unmeasured, and that is stronger.** Both halves of its parameter
exist in dogs and they disagree with closure. According to PubMed, P-gp activity is low
at diagnosis and rises only after chemotherapy (PMID:25600546, PMID:33518631), and
PSC833 "fully reversed" doxorubicin and vincristine resistance in a canine lymphoid line
(PMID:24975508, [DOI](https://doi.org/10.1016/j.tiv.2014.06.004)) — yet the canine
valspodar randomised trial was negative. A measured outcome outranks a favourable model.
Filing this as a data gap would misdescribe it.

**L8 is the cheapest open parameter in the taxonomy, by a wide margin.** Both the
adherent fraction `f` and niche protection `π` are standard in vitro co-culture readouts
— tumour cells on stroma versus suspension at matched exposure. **No live dog, no new
assay technology, no regulatory pathway.** The route's own text concedes it is "unscoped
in dogs (no canine mechanistic data found)": the data has simply never been generated.
Across 10 OPEN cells, this is the highest value-per-cost experiment the analysis
identifies, and it is the concrete recommendation this report ends on.

**L2's denominator is structurally unavailable, not merely missing.** Closing it needs
δ = (1 − λ_treated/g₀)/i. Treated outcomes are measured (toceranib pivotal,
PMID:19470739), but `g₀` is the untreated growth rate — and serially imaging an
untreated canine tumour to obtain it is not an ethical study design. This is a different
kind of blockage from L5's and should not be pooled with it.

**L6 is agent-specific**, which is why it is computable in principle yet stuck in
practice. φ is a site-to-plasma concentration ratio, directly measurable per agent. The
platform's blocking case is stark: according to PubMed, for lomustine — used in dogs for
resistant lymphoma, mast cell tumour, meningioma and histiocytic sarcoma — "there is no
pharmacokinetics information available regarding this compound in dogs"
(PMID:20040134, [DOI](https://doi.org/10.1093/jat/33.9.595)). That is a missing
measurement, not an unmeasurable one.

### A correction this surfaced

PMID:24975508 also reports the resistant canine line was more resistant to doxorubicin
and vincristine **but not to prednisolone**. The multiple-myeloma L1 exclusion had been
justified partly on "glucocorticoids ARE P-glycoprotein substrates", which this canine
result does not support. The exclusion stands — melphalan and cyclophosphamide have no
non-substrate citation — but its stated reason has been narrowed in
`efflux_irrelevance` to what the canine data carries. Verdict unchanged.

### Still no route closed

**144 OPEN / 83 PARTIAL / 23 CLOSED.** Seven of ten routes cannot be closed by any
model on data that exists or could ethically be obtained; one is refuted by outcome; and
of the three that are computable, L4 is already PARTIAL on the venetoclax bound
(PMID:36433867), L6 waits on per-agent PK, and L8 waits on an in vitro experiment nobody
has run. A test asserts the sweep introduces no PMID the repository does not already
carry, so this table re-reads existing evidence rather than adding claims.

---

## Addendum 2 — the last lead, closed by measurement

The sweep left exactly one lead worth chasing: L4 is the only closing parameter in the
taxonomy that an existing canine assay reads off **directly**, canine data was already on
record (PMID:36433867), and one OPEN L4 cell is lymphoid — the rabacfosadine program,
open on *"TP53 loss-of-function (25.6% founder, PMID:39922874) blunts the intrinsic
apoptotic response that cytotoxics rely on."*

The mechanistic case for closure was strong a priori. BH3 mimetics act **downstream of
p53**, displacing BIM/BAX from BCL-2 at the mitochondrion directly, which is precisely
why they retain activity in TP53-aberrant disease. A route open because p53 is lost looks
like the ideal target for an agent that does not need p53.

**The canine measurement refuses it.** According to PubMed
(PMID:36433867, [DOI](https://doi.org/10.1111/jvim.16587)), in 18 dogs with
haematological cancer:

| Compartment | Venetoclax EC₅₀ |
|---|---|
| Neoplastic **T** lymphocytes | **0.023 ± 0.018 μM** (sensitive) |
| Most non-indolent **B**-cell cancers | **288 ± 700 μM** (resistant) |
| Unclassified leukaemias | 0.49 ± 0.66 μM (variable) |

That is roughly **four orders of magnitude** between lineages. The platform's lymphoma
ledgers are B-cell disease — their L2 route is CD20 loss — so the resistant arm is the
one that applies. The single directly-measurable closing parameter in the taxonomy,
applied to the single OPEN lymphoid cell it could bear on, returns a **measured
refusal**. Not absence of data: data saying no.

This is the strongest form the negative result can take, and it is worth more than the
closure would have been. "We have no canine measurement" invites someone to go and
measure. "The canine measurement was taken and the agent does not work in this lineage"
closes the question.

### Two refinements this forced

**The observable is the functional assay, not the immunoblot.** The sweep had recorded
L4's observable as "BH3 profiling / BCL-2-family dependence". The same paper reports that
"[d]etection of BCL2 protein was not associated with VEN sensitivity" — so BCL-2 protein
quantification does **not** read the buffer. L4 remains DIRECT, but only via a functional
EC₅₀ on the tumour's own cells. The row has been corrected; a reader who saw "DIRECT" and
reached for an immunoblot would have been misled.

**A genuine opportunity, recorded as roadmap rather than acted on.** The measured canine
T-lymphocyte EC₅₀ of 0.023 μM is the most favourable closing parameter anywhere in this
entire analysis. But **no T-cell lymphoid disease is enumerated** among the platform's 22
universes. Enumerating canine T-cell lymphoma would create a disease whose L4 could be
decided on measured canine data instead of left open. That is new enumeration work, not a
reclassification of an existing cell, so it is recorded in
`identifiability.T_CELL_OPPORTUNITY` with a test asserting the disease really is absent
(so the note cannot go stale) rather than smuggled in as a closure.

### The search is exhausted

**144 OPEN / 83 PARTIAL / 23 CLOSED.** Every route model in the package has now been
assessed against the canine data that exists:

* **1 refuted by a randomised canine outcome** (L1, valspodar);
* **1 refuted by a measured canine EC₅₀ in the relevant lineage** (L4, B-cell);
* **6 under-determined**, with the blocking unknowns named (L2, L3, L5, L7, L9, L10) —
  and for L2 the blocking quantity cannot ethically be obtained at all;
* **2 computable but ungenerated** (L6, per-agent sanctuary PK; L8, in vitro co-culture).

L8 remains the single highest value-per-cost experiment identified: both its parameters
are in vitro co-culture readouts requiring no live dog, no new assay and no regulatory
pathway, across 10 OPEN cells.

No further model-based closure is available on existing canine data. Further closures
require new measurements, and this analysis now names, per route, exactly which ones.
