# Report 332 — the simulation decides every disease

Capstone of reports 310–331. All 22 diseases now have a mechanistically specified arm table, and
**no route verdict in the table below is typed by hand** — each is read out of that disease's own
dynamics at that disease's own growth bar.

## What was wrong before

Two defects, both found by building rather than by auditing:

1. **The simulator was referenced by no disease ledger.** Per-disease verdicts were *asserted*;
   `simulate_program` existed and nothing consulted it. Reports 310–331 wired each disease.
2. **The growth bar was disease-agnostic** (report 316). A single hard-coded `_BAR = 0.090`/day
   was applied to all 22 diseases while `per_disease_bars_19` held five distinct bars spanning
   0.02–0.12/day and was referenced **zero times**. CTVT — the one disease with a documented
   93–98.9% complete response — came back **open on seven routes** until the correct bar
   (0.030/day) was wired in.

## The table

| disease | bar | arms | holes | open | verdict |
|---|---:|---:|---:|---:|---|
| agasaca | 0.030 | 4 | 16 | 7 | L1,L3,L5,L6,L7,L8,L10 |
| **cns_tumour** | 0.030 | 4 | 0 | **0** | **all routes closed** |
| **ctvt** | 0.030 | 4 | 0 | **0** | **all routes closed** |
| gastric_intestinal_carcinoma | 0.030 | 3 | 16 | 7 | L1,L3,L5,L6,L7,L8,L10 |
| hemangiosarcoma | 0.090* | 3 | 16 | 9 | all nine |
| hepatocellular_carcinoma | 0.020 | 3 | 16 | 7 | L1,L3,L5,L6,L7,L8,L10 |
| histiocytic_sarcoma | 0.090* | 4 | 8 | 7 | L1,L3,L5,L6,L7,L8,L10 |
| insulinoma | 0.020 | 3 | 16 | 7 | L1,L3,L5,L6,L7,L8,L10 |
| **leukemia** | 0.120 | 3 | 0 | **0** | **all routes closed** |
| lymphoma | 0.090* | 7 | 16 | 8 | L1,L2,L3,L5,L7,L8,L9,L10 |
| mammary | 0.030 | 2 | 24 | 7 | L1,L3,L5,L6,L7,L8,L10 |
| mct | 0.050 | 5 | 0 | 7 | L1,L3,L5,L6,L7,L8,L10 |
| melanoma | 0.050 | 3 | 16 | 9 | all nine |
| multiple_myeloma | 0.040 | 3 | 0 | 7 | L1,L3,L5,L6,L7,L8,L10 |
| nasal_carcinoma | 0.020 | 3 | 16 | 7 | L1,L3,L5,L6,L7,L8,L10 |
| oral_scc | 0.030 | 3 | 24 | 7 | L1,L3,L5,L6,L7,L8,L10 |
| osteosarcoma | 0.030 | 4 | 0 | 9 | all nine |
| **pheochromocytoma** | 0.020 | 3 | 8 | **0** | **all routes closed** |
| **pulmonary_carcinoma** | 0.020 | 3 | 0 | **0** | **all routes closed** |
| soft_tissue_sarcoma | 0.040 | 3 | 24 | 7 | L1,L3,L5,L6,L7,L8,L10 |
| **thyroid_carcinoma** | 0.030 | 4 | 8 | **0** | **all routes closed** |
| urothelial | 0.030 | 3 | 0 | 7 | L1,L3,L5,L6,L7,L8,L10 |

\* no entry in the 19-disease bar table; keeps the global default rather than an invented bar.

**6 fully closed, 16 with an open route.**

## The six closures reduce to two mechanism classes

This is the interpretation, and it is what makes the table a model rather than a list.

**Class 1 — an arm the disease cannot escape by losing one thing.**
- **CTVT**: a transmissible *allograft*. A melanoma cell switches off tyrosinase; a CTVT cell
  cannot stop being genetically foreign, and MHC-I loss to evade CD8⁺ T cells makes it a
  preferred NK target by missing-self. The escape is self-limiting.
- **leukemia**: graft-versus-leukemia. The disparity is genome-wide, not one gene product —
  report 312's argument inverted. Report 307 had already shown no irradiation schedule
  out-kills this disease (7.54 logs against an 11.80–12.95 log burden); the closure is by
  *replacement*, not log-kill.

**Class 2 — an arm that reaches the whole disease.**
- **thyroid** (I-131) and **pheochromocytoma** (I-131-MIBG): systemic targeted radionuclides.
  Trait-indifferent *kill* with systemic *delivery* — exactly the archetype report 313 said did
  not exist in the canine armamentarium. Two instances make it a class.
- **CNS tumour** and **pulmonary carcinoma**: the sanctuary compartment *is* the primary site, so
  a local arm aimed into it has high access rather than zero. "Sanctuary" is a relation between a
  disease and a compartment, not a property of the compartment.

## The sixteen that stay open share a signature

Thirteen of the sixteen show exactly `L1,L3,L5,L6,L7,L8,L10` open with **L2/L9 closed**. That is
not a template — it is derived, and it means the same thing in each: **no arm in those programs
targets an antigen, so losing one gains the cell nothing** (report 313 established the reason is
quantitative, not binary — my first structural explanation of it was refuted by a probe). What
escapes instead is everything else, because those programs are chemotherapy plus local therapy,
and a chemo-resistant cell beyond the field is reached by nothing.

The three exceptions are the diseases carrying an antigen-directed arm: melanoma and
hemangiosarcoma (L2/L9 **open**, nine routes) and lymphoma (eight).

## Standing caveats, carried in the data structure

- Kill rates are **modelled per-day requirements**. No canine study reports a per-day log-kill.
- The trait lattice carries **one antigen axis**, so a multi-antigen arm is **understated**
  (report 315) — HSA's nine open routes are a *lower bound* on a dual-antigen design, not a
  refutation of it.
- A "hole" count is only meaningful when robust to how arms are grouped (report 314). Melanoma's
  is; MCT's vanished on splitting a bundled regimen; HSA's is a lattice artefact.
- Not a prognosis and not a probability.

## What this does not settle

The six closures are closures *in this model*, under these arm specifications. Each names its
falsifier in its own report. The sixteen open results identify what each program lacks — and for
thirteen of them the missing piece is the same: an arm that is simultaneously systemic and
trait-indifferent. Thyroid and pheochromocytoma show that such an arm exists in canine medicine;
the gap for the rest is a **delivery target**, not a physics model, and this repository already
carries the dosimetry (reports 303–307) to price one.
