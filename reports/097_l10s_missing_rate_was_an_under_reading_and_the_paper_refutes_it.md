# Report 097 — L10's "missing rate" was an under-reading, and the paper that supplies it refutes the closure

**Status:** computationally_predicted · **Ledger effect:** none; one citation corrected, one blocker
upgraded · **Date:** 2026-12-18

## Why L10 was the last candidate worth checking

Of the six unclosed routes, L10 has by far the smallest requirement — `s > 0.1429`, a 14.3%
suppression of compensatory flux, falling to zero below plasticity 0.8485 — and its agent, CB-839,
is already a priced arm. L4's first coordinate was refuted in report 094 and its second is the
number `closure_guard_audit` red-teams, so L10 was the only route left where a legitimate closure
was plausible.

## The error

Report 067 (`l10_dependency_product`) states the blocker:

> "It is that `s` has no rate anywhere in this repository: CB-839 in canine large-cell alimentary
> lymphoma lines is recorded as 'dose-dependent growth suppression, G0/G1 arrest and apoptosis'
> (PMID 40988645), which is qualitatively far more than 14.3% and **quantitatively nothing**."

According to PubMed, Sakai et al. (*Vet Med Sci* 2025, PMID 40988645,
[DOI](https://doi.org/10.1002/vms3.70601)) report, in section 3.2:

> "The 50% inhibitory concentrations of CB-839 in CLC, Ema and Nody-1 were **2.5 × 10⁻¹ µM,
> > 10 µM and 3.0 × 10⁻² µM**, respectively."

Three canine IC50 values. "Quantitatively nothing" is wrong — the repository had summarised away the
quantitative result of the section it was citing. Not a grading error and not a fabrication: an
under-reading, and one that understated what was already on hand.

## Correcting it does not close L10 — for two reasons

**1. An IC50 is a concentration; `s` is a fraction.** At the IC50 the drug's *total* effect is 0.50
by construction, but `s` multiplies only the compensatory re-routing term, so 0.50 bounds the whole
effect rather than naming that term's share. Reading an IC50 as `s` would be a units error dressed
as evidence, and the module refuses the conversion rather than performing it badly. So the
repository was **wrong that there is no canine number, and right that there is no canine `s`**.

**2. The middle number.** Ema's IC50 is **> 10 µM — above the highest concentration tested.** At
1 µM the same paper reports Ema showed no significant change in any cell-cycle phase fraction and no
significant change in any apoptosis category, while CLC and Nody-1 showed G0/G1 arrest and late
apoptosis. The authors agree it is resistance: *"Future studies should focus on elucidating the
molecular mechanisms underlying CB-839 resistance in Ema cells."*

| line | IC50 | G0/G1 arrest at 1 µM | apoptosis at 1 µM |
|---|---|---|---|
| CLC | 0.25 µM | yes | yes |
| **Ema** | **> 10 µM (censored)** | **no** | **no** |
| Nody-1 | 0.030 µM | yes | yes |

A durability verdict is a conjunction over every dog and every cell, so it is decided at its worst
corner. **That corner is now measured, and it does not respond.** L10's blocker moves from *"no
canine rate exists"* to *"canine rates exist in three lines and one of them is refractory"* — a
stronger OPEN, because an absent number invites a later measurement whereas a refractory line is a
result.

## A transfer gap that is independent of all of this

These are large-cell **alimentary** lymphoma lines, and the same paper notes canine large-cell AL
"shares features including cell morphology, immunophenotype, lesion localisation, biological
behaviour and prognosis with human enteropathy-associated **T-cell** lymphoma". This ledger's disease
is multicentric **B-cell** lymphoma. Using these numbers crosses both anatomical form and lineage,
which invariant 2 requires be graded and justified rather than silently substituted. This module
records what the numbers are and what crossing them would cost; **it does not cross them.**

## What the metabolomics does settle

Report 067 criticised its own model — *"the model gives glutamine no term of its own"* — and that
criticism is now corroborated by canine measurement rather than argued. In Nody-1 cells CB-839
significantly raised intracellular glutamine and significantly lowered succinate, fumarate, malate,
citrate and cis-aconitate, with isocitrate trending down. Glutamine was feeding the TCA cycle
independently, so a model in which it appears only as a rescue route for asparagine is structurally
wrong in the direction report 067 suspected.

One detail cuts the other way, and is recorded for that reason: **2-oxoglutarate did not change
significantly** while the intermediates downstream of it fell. That is the signature of anaplerotic
compensation *at* the 2-oxoglutarate node — precisely the compensatory re-routing `s` is meant to
capture, now observed in a canine cell rather than posited. It supports the model's compensatory
term while the rest of the result undermines its structure.

## Ledger

**4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL (L5, L6, L7, L8, L10) / 1 OPEN (L4) → NOT DURABLE.**
Unchanged.

## Limitations

- Three immortalised cell lines, one laboratory, a 72-h viability endpoint. A cell-line IC50 is not
  an in-vivo rate and carries no persistence, delivery or stromal term.
- Ema's IC50 is **right-censored**. "> 10 µM" is not a value and is not imputed; a test pins that
  `None` can never be silently read as 10. No canine CB-839 pharmacokinetics is cited here, so
  whether any achievable exposure reaches it is neither established nor assumed.
- The susceptible lines' IC50s are potencies, not suppression fractions.
- The structural fix the metabolomics justifies — an independent glutamine-dependency term — is
  justified by these data but **not populated** by them.
