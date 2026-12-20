# Report 113 — The measured ceiling that convicts the rate, and the third arm that survives it

> **Report 211 declares and tests this report's triangularity assumption.** The conclusion that a large compartment kill buys a quasi-steady floor and not a faster decline rests on the system matrix being triangular -- that is, on the sanctuary being unable to re-export. Nothing had declared, tested or swept that. Relaxing it, the critical back-seeding rate factorises exactly as `sigma*rho* = (k_cns - g)(k_sys - g)`, which over every declared corner above the bar runs 453.6 to 5.18e7/day -- a 109.07-fold margin at the worst corner over the fastest egress rate the package owns. **The assumption holds and this report's conclusion stands.** At `k_sys = g` the critical rate is zero, but this report already returns zero decline there, so the relaxation adds nothing.


**Status:** computationally_predicted. L6 remains **PARTIAL**; the lymphoma programme remains
**NOT DURABLE**. What changes is the quantity the route depends on and the cost of settling it.

## Summary

Report 112 graded L6's compartment rate CONTRADICTED by auditing the provenance of
`CYTOLOGIC_CLEARANCE_DAYS = (2.0, 10.0)`: the window is annotated as clearance after intrathecal
chemotherapy **plus CNS radiotherapy**, five of seven dogs carry `had_radiotherapy = True`, no
tabulated case reports clearance as an endpoint, and the slow end coincides with a euthanasia
interval. That left report 111's verdict standing — L6 not closable on the present evidence — and
named a prospective canine trial as the blocking study.

This report reaches the same verdict about that rate **from kinetics rather than provenance**, and
then finds the combination that survives it.

1. **A measured canine ceiling.** Intrathecal cytarabine and methotrexate are *both* S-phase
   specific, so their kill cannot exceed the rate at which cells enter S phase. According to
   PubMed, PMID 10598945 ([DOI](https://doi.org/10.1080/026567399285477)) measured that in **42
   dogs with previously untreated lymphoma** by flow-cytometric BrdUrd: median potential doubling
   time **Tpot = 3.4 d**, S-phase duration **Ts = 7.23 h**, labelling index **LI = 12.49%**. Since
   Tpot is the doubling time at zero cell loss, the per-cell birth rate — and hence the rate of
   S-phase passage — is `ln2/Tpot = ` **0.20387/day, 2.27× the growth bar**.
2. **The ceiling independently convicts the clearance bracket.** Report 107's
   0.5940–2.9701/day is **2.91× to 14.57× a rate that S-phase agents cannot exceed**. Something
   killing cells outside S must have contributed, and the one non-cycle-specific modality in those
   cases is the radiotherapy report 112 found in the annotation. **Provenance and kinetics convict
   the same number by unrelated routes.**
3. **The ceiling alone leaves the route on the unmeasured quantity.** Against report 112's own
   combination it clears the requirement at σ ≤ 1e-5 and fails at 1e-4; the decision boundary sits
   at **σ = 2.54e-5/day, inside the declared four-decade sweep**.
4. **The third arm was in report 109's own table.** The ceiling binds only because both agents are
   S-phase specific. A compartment agent that kills outside S needs supply only **0.00924/day —
   10.3% of the bar** — at the worst corner. Glucocorticoid lymphoid apoptosis is transcriptional
   (NR3C1 → BIM) and is not cycle-gated, and PMID 11354696
   ([DOI](https://doi.org/10.2165/00128072-200103040-00001)) records hydrocortisone given with
   methotrexate and cytarabine as **triple intrathecal chemotherapy** for meningeal leukaemia.
   Placed in the compartment its access is **1.0 by construction**.
5. **Reports 109–111's three objections are dissolved, not overridden.** Every parameter report 111
   refused to fix favourably — the nitrosourea penetration midpoint, the steroid efflux edge, the
   no-induction assumption — is a *barrier-penetration* parameter. **None of them applies to a drug
   placed in the CSF.**

## The arithmetic

With the glucocorticoid arm at this repository's existing systemic price of 0.100/day the
three-arm compartment rate is **0.30387/day**:

| σ (/day) | required (/day) | S-phase alone | days to <1 cell | procedures at 7-d spacing |
|---|---|---|---|---|
| 1e-8 | 0.19202 | closes | 76.0 | 11 |
| 1e-7 | 0.19212 | closes | 79.5 | 12 |
| 1e-6 | 0.19304 | closes | 90.5 | 13 |
| 1e-5 | 0.19887 | closes | 105.0 | 15 |
| **1e-4** | **0.21311** | **fails** | **119.0** | **17** |

Every corner finishes inside the reservoir's own **158.3 days**, so the compartment arm adds no
treatment duration by report 111's criterion. Report 112's conventional-cytarabine schedule needed
**31** procedures (0.277 expected complications at the 1-in-112 canine rate); this needs **11–17**
(0.098–0.152). Continuous saturating exposure is what makes the 7-day interval meaningful: PMID
19492871 ([DOI](https://doi.org/10.2165/00003088-200948040-00004)) measured free and encapsulated
liposomal cytarabine above the 0.1 µg/mL cytotoxic level for **7–14 days** after a single 25 mg
intraventricular dose.

**Sweeps.** `sweep_seeding_at_three_arm_rate` → ROBUSTLY_CLOSED 2002/2002 across all four declared
decades. `sweep_backbone_at_three_arm_rate` → ROBUSTLY_CLOSED 2002/2002 over 0.6×–1.4× the declared
backbone. The glucocorticoid term may be discounted to **9.24%** of its systemic price and still
close — a 10.8× margin, which is what makes the site transfer tolerable rather than the transfer
itself.

## Why the route is still PARTIAL

The deciding sweep is **Tpot**, and it has to be. The seeding and backbone sweeps both come back
ROBUSTLY_CLOSED; electing either of them as the deciding sweep would be choosing the sweep that
produces the verdict. The closure rests on Tpot, so Tpot is swept, over its whole admissible range
— bounded below by Ts (0.301 d, a cell cannot double faster than it replicates DNA) and above by
`ln2/bar = 7.702 d` (a net 0.090/day at zero cell loss). `sweep_tpot` returns
**PARAMETER_SENSITIVE**.

The combination closes for any **Tpot ≤ 6.128 d**. Restated as the quantity it actually is:

| Tpot | birth rate | cell-loss factor | |
|---|---|---|---|
| 3.400 d | 0.20387/day | **55.9%** | measured canine median, n=42 |
| 6.128 d | 0.11311/day | **20.4%** | the closure ceiling |
| 7.702 d | 0.09002/day | 0.0% | zero cell loss (absolute bound) |

**The combination closes iff the cell-loss factor is at least 20.4%, against 55.9% at the measured
median.** The failing window is high-grade lymphoma in which four of every five cells born survive.
That is not what a 0.090/day net rate with these kinetics describes — but this repository holds no
measured canine cell-loss factor, so the window is reported open rather than argued shut.

## What changed about the cost

- Report 111 named **a canine CSF:plasma ratio for lomustine**. Not used by this mechanism.
- Report 112 named **serial CSF cytology through a multi-dose canine intrathecal schedule without
  concurrent radiotherapy, dogs alive at the end** — a prospective trial.
- **The blocking quantity is now the fraction of canine high-grade lymphomas with Tpot above
  6.128 d.** Two studies have already measured Tpot in **97 dogs** between them: PMID 10598945
  (42 dogs, median 3.4 d) and PMID 8647231 (55 dogs, Tpot by BrdU delayed biopsy, predictive of
  first remission duration, p=0.017). The distributions are in those papers, not in their
  abstracts. **That is a literature retrieval, not an experiment.**

### Where the gap actually sits

`Tpot = lambda * Ts / LI`, so a ceiling on Tpot is a **floor on the labelling index** — the
flow-cytometry number a laboratory actually reports. The combination fails below **LI = 4.92%**
(λ=1; 3.41% at λ=0.693), against a **measured median of 12.49%** in the same cohort, a 2.5× margin.
PMID 10598945's own stratification is LI ≥ 20% versus LI < 20%, and the ≥ 20% group sits at
**Tpot ≤ 1.506 d** — far inside the ceiling.

**So the dogs this mechanism does not close are the slowly proliferating ones** — the same dogs
that paper found to have *longer* remission duration on chemotherapy alone. The residual L6 risk
sits in the indolent tail, not in the aggressive disease the programme is designed against. That
locates the gap; it does not close it, and the module says so in those words.

**Access.** Both cohorts return a bare PMID with no PMCID, so neither full text is reachable from
this environment. The distributions are published and the numbers exist; obtaining them is a
journal-access problem rather than a new-animal problem. That distinction is the whole change
report 113 makes to the cost of this cell.

It also makes L6 decidable **per dog**: PMID 8647231 reports that Tpot by BrdU delayed biopsy "was
readily applied in the dog". A patient whose Tpot measures at or below 6.128 d has this route
closed; one above does not.

## A guard that did its job

The first draft of this report's claim was scoped `stratum` on the strength of that per-dog
result. `Provenance.__post_init__` refused it: *"a STRATUM-scoped claim must state what fraction of
the population it covers — otherwise it reads as a population claim."* The fraction is exactly what
is missing, and inventing one would have breached invariant 1. The claim is scoped `population`
instead, because the ceiling bounds a **mechanism** — for every dog, an S-phase arm is capped by
that dog's own `ln2/Tpot` — and the Tpot requirement is carried in the statement as a requirement.
The per-dog result is reported in `per_dog_closure()` and is deliberately **not** a claim. A
regression test now pins that the guard still bites.

## Limitations

- The intrathecal glucocorticoid rate is a **transfer of this repository's systemic canine
  glucocorticoid price to the compartment**. It assumes CNS-resident canine lymphoma cells retain
  the glucocorticoid sensitivity of their systemic counterparts — canine to canine, same disease,
  different site, but still a site transfer. The 10.8× margin is what carries it.
- **Intrathecal glucocorticoid is not attested in the canine CNS lymphoma record at all.** The
  seven-dog series used cytarabine and methotrexate without a steroid. The practice is transferred
  from human paediatric leukaemia.
- Saturating exposure is transferred from **six children under three years**. The ceiling itself is
  kinetic and does not depend on it; the achievement of continuous exposure does.
- The ceiling bounds kill on the **cycling** population. Cells that never enter S are untouched by
  an S-phase agent at any exposure — that is L5's route, closed separately, and not re-closed here.
- Only Tpot's **median** is in hand. The cell-loss restatement is arithmetic on that same median,
  not a second measurement.
- `tpot_from_labelling_index()` cross-checks the median against the same paper's Ts and LI and
  comes out **shorter** (2.412 d at λ=1, 1.671 d at λ=0.693), which would *raise* the ceiling. The
  reported median is used throughout as the conservative input; a ratio of medians is not the
  median of a ratio, so this is a consistency check rather than a competing value.

## Negative result recorded

Five reports (109–113) have now failed to close L6, and the reason has changed each time. This one
fails on the upper tail of a distribution that already exists in the literature — which is the
closest the route has come, and the first time the blocking quantity has not required new animals.

## Verification

`ruff check` clean on CI's scope. `program_closure_summary()` unchanged: 9 closed, `('L6',)`
partial, `()` open, `conjunction_holds False`, verdict `NOT DURABLE`.
