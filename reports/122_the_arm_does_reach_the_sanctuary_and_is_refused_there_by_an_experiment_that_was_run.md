# 122 — The arm does reach the sanctuary, and is refused there by an experiment that was run

**Status:** computationally_predicted (negative result). No route promoted, no route demoted.
Lymphoma stays 9 CLOSED / 1 PARTIAL (L6) / 0 OPEN; the programme stays **NOT DURABLE**.

## What was asked of this report

Reports 111–121 each left L6 PARTIAL and each named a *missing canine number* as the reason.
Report 121 ended by saying the next move was not a fourth arm but a change to the ledger's
shape: decide the **L5 × L6** and **L7 × L6** couplings, which `coupled_escape` has been able
to express since report 059 and which the lymphoma ledger has never invoked. This is that.

## The question both couplings reduce to

L5 (persister/dormancy) and L7 (clonal heterogeneity) are closed by **the same arm**:
CD47/SIRPα blockade at 0.3289/day, computed by `cd47_phagocytic_arm.net_rate_bracket()` at its
most conservative seeding fraction. Two of the nine CLOSED cells rest on one arm.
`coupled_escape` caps a persister-in-sanctuary at `beta + phi·kp`, so against the guarded bar
of 0.0990/day the arm must reach the compartment at

| dormancy wake rate β (/day) | required reach φ |
|---|---|
| 0.00 (worst case) | **0.30097** |
| 0.01 | 0.27057 |
| 0.03 | 0.20976 |
| 0.05 (generous) | **0.14896** |

So: **does CD47/SIRPα blockade operate inside the CNS compartment at ≥30% (≥15% at a generous
β) of its systemic level?**

## The hypothesis this report set out to confirm — and it was refuted

The prediction, stated before the search: therapeutic-antibody CNS penetration is of order
0.1–0.5 % of serum, 60–300× short, so both couplings are decisively OPEN *by a known
pharmacological fact* — a mechanistic refusal like report 118's radiotherapy refusal, not a
data gap. **The penetration figure was right. The inference from it was wrong, twice.**

According to PubMed, the measured ratios are:

| agent / condition | CSF:serum | source |
|---|---|---|
| rituximab, intact barrier, CNS involvement | ≤ 0.55 / 400 µg·mL⁻¹ = 0.00138 | PMID 11697503, [DOI](https://doi.org/10.3109/10428190109099335) |
| rituximab, CNS lymphoma, 2 patients | 0.2–0.6 µg/mL in CSF | PMID 15678918 |
| trastuzumab, intact barrier | 1/420 = 0.00238 | PMID 17159499, [DOI](https://doi.org/10.1097/01.cad.0000236313.50833.ee) |
| trastuzumab, after radiotherapy | 1/76 | PMID 17159499 |
| trastuzumab, meningeal carcinomatosis + RT | **1/49 = 0.02041** | PMID 17159499 |

Against the linear demand that is short by **14.75×** at β = 0 even with the barrier maximally
disrupted, and by **126×** with it intact.

### Error 1 — a concentration ratio is not a rate ratio for a blockade arm

`SanctuaryReach` carries one linear `phi` and a `trafficking` boolean. That is correct for a
cytotoxic whose kill tracks exposure. A **checkpoint antibody's** effect tracks fractional
occupancy `C/(C+K_D)`, which **saturates**: a CSF concentration two to three orders of
magnitude below serum can still occupy most of the target. `phi·kp` therefore understates a
blockade arm by however far it sits up the binding curve, and reporting the 14.7–126× as the
refusal would have been **a false refusal produced by a type**. The module states
`occupancy()` explicitly so the argument is checkable, and grants the canine construct no
`K_D`, because none has been measured here.

### Error 2 — the effector was assumed absent, and it is resident

The structural worry was real: CD47 blockade is an **opsonisation** arm. The engulfment
machinery is the phagocyte's; the target only supplies surface ligands. An opsonin delivered
into an acellular compartment kills nothing however well it is delivered — and CSF is nearly
acellular (the canine reference ceiling of 5 nucleated cells/µL this platform already owns
from PMID 37732143, corroborated independently by PMID 16511805).

That worry is **answered for brain parenchyma**. According to PubMed, Hutter *et al.*
(PMID 30602457, [DOI](https://doi.org/10.1073/pnas.1721434116)) built orthotopic glioma
xenografts in mice with lineage-colour-coded macrophages (`Ccr2^RFP`) and microglia
(`Cx3cr1^GFP`) and measured in-vivo tumour-cell phagocytosis under anti-CD47:

* microglia, macrophages present: **2.7 % → 13.3 %** (P < 0.0001)
* microglia, **`Ccr2`-null, peripheral macrophage recruitment genetically ablated**:
  **0.9 % → 8.7 %** (P = 0.0019), with a significant survival benefit (**P = 0.049**)
* macrophages, same experiment: 1.7 % → 5.2 %

Microglia dominate the pool (**+367 %** over macrophages; TAMs are 30–50 % of cells in
glioma), a direct antiproliferative effect was excluded in two glioma lines, and the result
held in an immunocompetent syngeneic model. **Resident microglia are a sufficient effector for
this arm.** The companion paper (PMID 28298418,
[DOI](https://doi.org/10.1126/scitranslmed.aaf2968)) shows the same axis is efficacious in
patient-derived orthotopic xenografts of five etiologically distinct pediatric brain tumours,
and that **intraventricular** delivery further enhances activity against *disseminated
leptomeningeal* disease — the exact sub-compartment report 120's conjunction argument says
sets the requirement.

So the arm is delivered well enough to act, and the effector is there.

## The refusal that survives, and it is a measurement

**Every animal in every arm of that orthotopic experiment reached morbidity.** The mice were
treated "until they reached morbidity"; the Kaplan–Meier curves report significance
(P = 0.01 with macrophages, P = 0.049 without) and **no censored survivor in any arm**. The
authors state the bound themselves: *"A limitation of our study is the modest efficacy of
anti-CD47 treatment alone."*

Report 034 fixed this platform's inference rule in the only safe direction: **a finite median
refutes; only censored survival can close.** The canine systemic result that licensed
0.3289/day *was* censored — 50 % with no evidence of disease at 200 days (PMID 27856424). The
in-compartment result is not.

**For eleven reports L6's shortfall rested on a number nobody had measured. It now rests on an
experiment that was run.** That is the single thing this report changes.

## The independent model agrees, and lands on the bar

The in-compartment rate is derived from the measured phagocytic index, not asserted:

```
clearance (per target per day) = (E:T) · Δf / τ
```

Δf is a *steady-state occupancy* of the effector — the fraction of microglia scoring
tumour-positive at one timepoint — so Δf/τ is a per-effector throughput and multiplying by E:T
converts it to a per-target rate. E:T comes from the measured TAM fraction and the measured
microglial dominance: **0.353 – 0.824**. τ, the engulf→degrade→re-arm cycle, is **not measured
in dog or mouse** and is swept over 0.25–1.0 d.

| | /day |
|---|---|
| worst corner (microglia-only Δf, lowest E:T, slowest τ) | 0.02753 |
| best corner (Δf with macrophages, highest E:T, fastest τ) | 0.34922 |
| guarded bar | **0.09900** |

20 000 draws (E:T uniform on its bracket, Δf uniform between the ablated and intact values,
τ log-uniform): min 0.0288, p05 0.0480, **median 0.1049**, p95 0.2288, max 0.3281; 54.1 % of
draws above the guarded bar. The sweep over τ at the most favourable measured corner is
**PARAMETER_SENSITIVE**, 1809/2002.

**The median lands essentially on the bar.** A rate sitting at the bar is exactly what produces
a significant survival benefit with no cures. The model and the survival data were derived
independently and agree. Per invariant 7 the 54 % is reported as a region, not a probability:
a region with mass above a threshold is not a closed route at any mass — and a simulation
cannot overturn a measurement taken in the same compartment, so this one does not try.

Two biases in the derivation both inflate the rate (a tumour-positive effector may be scoring
trogocytosis or debris rather than whole-cell engulfment; the treated index is not corrected
for effectors that acquired signal without completing a cycle), so the refusal is conservative.

## Where the deficit actually is — and it is a combination requirement

The same paper names the mechanism, and it is neither delivery nor effector density:

> *"The blockade of CD47 is only effective in combination with the presence of prophagocytic
> signals such as calreticulin and phosphatidylserine."*

CD47 blockade **releases a brake. It does not supply an accelerator.** Engulfment still needs
a pro-phagocytic ligand on the target surface. The in-compartment deficit is that signal.

Three named partners, none priced, each with its reason:

1. **Low-dose neuraxis radiation** — ER stress → calreticulin translocation. Report 118 refused
   radiotherapy for canine lymphoma on MOMP-dependence and division gating. That refusal is
   about radiation **as a kill arm**. Calreticulin translocation requires neither MOMP nor
   division — a cell that exposes calreticulin and does not die is precisely the useful outcome
   for a phagocytic partner. **Report 118 still stands and its scope is narrower than the
   ledger has been treating it.** What is missing is a canine dose-to-surface-calreticulin
   relation; the priming dose is not the cytotoxic dose report 118 priced.
2. **The nitrosourea already inside L6's PARTIAL cell (nimustine)** — alkylation → ER stress →
   calreticulin exposure, at φ ≈ 0.40. It may already be supplying priming in the two index
   dogs, which would mean the PARTIAL cell's own evidence is a *primed combination* rather than
   a monotherapy. Unresolvable from a two-dog case report, and recorded as such rather than
   assumed either way.
3. **A phosphatidylserine-exposing agent** — no canine agent, no canine rate, no CNS reach.

## The fourth instance of one structural defect

Every `ARM_TABLE` entry in this platform is a kill rate per day. A priming partner changes a
**surface signal** and kills nothing, so it has no row:

| report | the thing the table cannot hold |
|---|---|
| 118 | radiation used for something other than killing |
| 121 | a transport coefficient (mobilisation) |
| 121 | a detachment rate |
| **122** | **a pro-phagocytic surface signal** |

## Also fixed: a namespace collision this report would have created

Three sibling L6 modules now carry a "this does not close L6" note. Adding a third
`this_does_not_close_l6` to the package namespace would have made
`canine_onc.escape.this_does_not_close_l6` resolve to whichever import came last — the
symbol-level analogue of report 119's duplicate-ownership defect, which the detector does not
look for. This report's sentinel is named `the_effector_reach_does_not_close_l6`, and a test
pins each sibling's note to its own module. **Report 121's module was checked and had not
introduced the collision**; the near-miss was this report's own.

## What this does not establish

* It does not close L6, L5 × L6 or L7 × L6. Both couplings are decided **OPEN**, for the
  surviving reason.
* It does not demote L5 or L7. The single-route ledger decides each route in isolation — the
  documented simplification — and `coupled_escape` "registers no route and changes no verdict".
  The honest consequence is stated instead: **two of the nine CLOSED cells rest on one arm, and
  inside L6 that arm is measured sub-bar. The ten-cell conjunction cannot express this.**
* It does not transfer the canine 0.3289/day into the compartment. The compartment evidence is
  murine-host with human and murine tumours; the rate is canine cells with canine macrophage
  effectors. Neither alone is an in-compartment canine lymphoma rate, and the module does not
  combine them into one. `reach_claim()` is graded TRANSFERRED with the direction declared and
  `load_bearing=False`.
* It does not price any priming partner, give one a rate, or reuse report 118's radiation rate
  for the priming use.

## Verification

* `PYTHONPATH=src pytest` — 979 passed, 2 skipped (15 new tests).
* `ruff check src/canine_onc tests/test_onc_*.py scripts/run_phase1_lymphoma.py
  scripts/build_disease_explorer.py` — all checks passed. Wider `ruff check src tests`: 56
  errors, all pre-existing in `canine_dsp`, none in any file this report touched.
* `program_closure_summary()` — 9 CLOSED, `('L6',)` PARTIAL, `()` OPEN, `conjunction_holds`
  False, **NOT DURABLE**.
* `audit_route_sweeps(grid_points=401)['n_swept_parameters']` — 8, unchanged.
* `audit_closure_guards()['all_guarantees_hold']` — True.
* `guard_consistency_audit()['matches_the_pinned_expectation']` — True.
* `defect_class_audit.audit_dependent_quantities()` — 18 findings (1 unowned / 13 duplicate /
  4 prose), unchanged: **the new module introduces no instance of the defect class.**
* `canine_onc.escape.__all__` — 1387 names, zero duplicates, zero unresolved.

## The binding measurements, updated

1. **A phagocytic cycle time** (engulf → degrade → re-arm) for microglia or canine macrophages.
   It is the one parameter that decides the derived in-compartment rate.
2. **A censored-survival result for a primed combination** — CD47/SIRPα blockade plus a
   calreticulin-exposing partner — in an orthotopic or canine CNS setting. A finite median
   refutes; this is the shape that could close.
3. **A canine dose-to-surface-calreticulin relation**, without which no priming partner can be
   priced as anything.

Superseded as binding: a bar-meeting canine dormancy wake rate β. L5's own mechanism text says
CD47 blockade has no cell-cycle gate, so dormancy does not further discount the in-compartment
rate, and β enters only by *lowering* the reach requirement. It was never the obstacle.
