# 105 — The last route had a case report where a population exists

**Status:** computationally_predicted. **L6 does not move: PARTIAL before, PARTIAL after.** The
lymphoma program still reads 9 CLOSED / 1 PARTIAL / 0 OPEN → NOT DURABLE. What changes is the
evidence under the one remaining route, and the one wiring defect in the program is paid.

## Why L6 is now load-bearing for the whole verdict

After report 104 the conjunction fails on **one route**. While four routes were non-closed, L6's
evidence was one of several reasons. It is now the only one, so its quality determines the
verdict's quality. That is the reason to go back to it rather than to leave it as the honest
residual.

## 1. A canine population where the cell was resting on two dogs

`_decide_l6` justified PARTIAL with "n=2 case reports cannot establish a population closure" and
asked for a series. According to PubMed, one exists and was not in this repository: a
**multi-centre retrospective of 18 dogs with CNS lymphoma across seven institutions, 2001–2015**,
diagnosed on CSF analysis, histopathology, flow cytometry or cytology with correlated imaging,
**median survival 171 days (range 1–1942)**, 15 of 18 treated beyond prednisone across surgery,
chemotherapy and radiotherapy (PMID 30022475,
[DOI](https://doi.org/10.1111/jsap.12868)).

Inverted on report 094's pinned lethal-burden depth, `k = bar − ln(10)·depth/median`:

| | days | implied kill /day | % of bar | deficit /day |
|---|---|---|---|---|
| cohort median | 171 | 0.069737 | 77.5% | 0.020263 |
| cohort longest survival | 1942 | 0.088216 | 98.0% | 0.001784 |

**The 98.0% is not a near miss and must not be read as one.** The inversion is
`k = bar − ln(10)·depth/median`, so `k < bar` for *every finite median*, however long. A longer
survival moves the figure asymptotically towards the bar and never reaches it. That is arithmetic,
and it is precisely why report 034 permits closure only on a **censored** survival shape — and why
the two-dog report (censored beyond 2583 and 1218 days, PMID 37756055) was the only canine
evidence that could ever have closed this cell.

So the eighteen-dog cohort is **better evidence about what the compartment achieves and worse
evidence for closure, at the same time.** Both are recorded.

The route's open requirement sharpens accordingly, from a shape to a quantity *and* a shape:
**0.0203/day of additional compartment kill (0.0293/day under the margin guard), demonstrated
with a censored survival distribution rather than a median.**

## 2. Report 068's bench number, bounded from one side

Report 068 reduced the barrier side of L6 to one physicochemical quantity: the whole swept
equilibration range clears the requirement iff the nitrosourea's chemical half-life is at least
**20.794 minutes** (`τ_eq ≤ 2.8854·t½`), and called it the cheapest unresolved number in the
program.

Two PubMed records bear on it. Nimustine's decomposition at pH 7.4 is **spontaneous** —
intramolecular cyclisation to a pyrimido-pyrimidinone with simultaneous liberation of the
alkylating moiety, shown with ¹⁴C label in phosphate buffer (PMID 3863922,
[DOI](https://doi.org/10.1248/bpb1978.8.409)) — which is exactly the mechanism the derivation's
symmetric `k_dec` rests on. **The paper reports no rate.** A half-life does exist in a different
matrix: **0.2–1.1 h (12–66 min) in human CSF** during CSF perfusion chemotherapy, by HPLC
(PMID 9754986, [DOI](https://doi.org/10.1007/s002280050485)).

That value is used **in one direction only.** A disappearance half-life from perfused CSF is the
sum of chemical decomposition and physical clearance — perfusion drainage, bulk CSF flow, transfer
to plasma — so it bounds the chemical half-life **from below** and never from above. The usable
inference is `t½ ≥ 12 min`, which does **not** reach 20.794 min. Substituting the measured bracket
for the swept (10, 120) narrows φ:

| | φ bracket | required φ at the backbone top |
|---|---|---|
| swept | 0.19384 – 0.99426 | 0.33333 |
| measured bound | 0.22393 – 0.98961 | 0.33333 |

Tighter, still straddling. **L6 stays PARAMETER_SENSITIVE for a measured reason rather than an
unmeasured one.** That is the whole gain and it is stated as such. The bench measurement report
068 asked for — a hydrolysis half-life in buffer at physiological pH — is still owed.

## 3. The wiring defect is paid

Report 068's finding 1 was the only gap in the program that needed **no new measurement**:
`_decide_l6` hardcoded the delivered penetration at a single point while `cns_kinetics` already
derived it as a bracket from two-compartment mass balance. A test asserted the import's *absence*
so the finding could not go stale silently.

It is now wired. The deciding sweep is φ itself, over the measured-bounded bracket, at the top of
the backbone sweep. The superseded systemic-kill sweep is **retired**, so exactly one sweep still
decides each route (`n_swept_parameters` 8).

**The status did not change — 1479 of 2002 samples close, PARAMETER_SENSITIVE — which is what the
finding predicted:** the point 0.40 was unrepresentative, not wrong. What it concealed is now
visible. At the pessimistic end of the measured bracket L6's pivot is **0.4019/day** against a
backbone sweep topping out at 0.270/day, so the pessimistic corner sits **outside** the sweep
entirely; the retired point put the pivot at 0.225/day, comfortably inside. The absence test is
replaced by a presence test, and `the_derivation_is_not_wired_in` now reads the verdict module's
source rather than hardcoding `False`, so neither the defect nor its fix can be asserted stale.

**Report 068's second L6 finding is not paid and survives the fix.** The derivation still cannot
price prednisolone, the second agent the closing mechanism names: chloroethylnitrosoureas
decompose spontaneously, prednisolone is cleared metabolically, so the symmetry the derivation
rests on fails for it. The corrected form is specified (`φ = (PS/V_b)/(PS/V_b + k_brain)`, no
spontaneous-decomposition term) and not built, because `k_brain` for prednisolone is not reported
in dogs.

## 4. Two consequences elsewhere in the program

**L6 is the only route still pivoting on the backbone.** L7 and L8 pivoted on it until reports 103
and 104 closed them against an arm that is not the backbone. `dominant_unknown` now reports one
pivoting route, keeps the other two as `routes_that_used_to_pivot_on_it`, and names L6 as the
binding one.

**And the binding threshold rose when L7 closed** — from L7's 0.300/day to L6's 0.401916/day.
That puts it level with the eradication requirement from `cyclical_interception`, 0.401741/day.
The two agree to **0.000175/day, 0.04%**, out of unrelated chains: a nadir-count model on one side
and `bar/φ` on the other. **That is a coincidence and is recorded as one.** The sign of the
difference carries no information at that separation, so the test pins the agreement and the
reversal, not a claim that either requirement is now the stricter.

## Why the route is still not closed

Not because the deficit is large — it is 22.5% of the bar — but because **no barrier-independent
arm in this repository has a canine rate.** Three mechanism classes answer a sanctuary route
without crossing the barrier pharmacologically, and all three are unpriced:

- **Radiotherapy.** Photon dose is not attenuated by the barrier at all, so its penetration is not
  a parameter — the only arm in the enumeration for which that is true, and therefore the
  strongest candidate. Five of the eighteen dogs received it, and the cohort's authors explicitly
  decline to attribute outcome to modality ("further studies are needed to elucidate the
  importance of specific treatment modalities"). No per-modality rate is extractable and none is
  invented.
- **Intraventricular or intrathecal delivery**, which inverts the gradient rather than crossing
  it: in the same perfusion study plasma concentrations were "much lower than those in CSF". Human,
  three patients, no canine rate.
- **Cellular effectors**, which cross an intact barrier by a mechanism small molecules do not use.
  The ledgers' prior CNS entry rested on "trial-stage CD20 CAR-T + craniospinal RT on assumed
  potencies"; assumed potencies are what this platform refuses.

## Verification

- `PYTHONPATH=src pytest` — **753 passed, 2 skipped**.
- `ruff check src/canine_onc tests/test_onc_*.py scripts/run_phase1_lymphoma.py scripts/build_disease_explorer.py` — clean.
- `audit_route_sweeps(grid_points=401)` — `all_monotone True`, `interior_bands ()`,
  `n_swept_parameters 8`; `_decide_l6` is still the only route with a transition.
- `audit_closure_guards()` — `all_guarantees_hold True`, `regressions ()`.
- `the_derivation_is_not_wired_in()["imports_cns_kinetics"]` — now `True`, read from source.

## What would falsify this

1. **A hydrolysis half-life for nimustine in buffer at physiological pH below 20.794 min.** The
   barrier side fails across the whole equilibration range and L6 moves towards OPEN.
2. **A canine CNS lymphoma series with a censored survival distribution and a modality
   breakdown.** This is the one measurement that could close the route, and the direction it
   moves it is not predictable from the cohort median.
3. **A per-modality rate for craniospinal radiotherapy in canine CNS lymphoma.** If it exceeds
   0.0203/day as an addition, the route closes on a barrier-independent arm and the program
   becomes a conjunction that holds — the only path to DURABLE currently visible.
4. **A measured `k_brain` for prednisolone in dogs.** It would let the corrected asymmetric model
   be built and could move φ in either direction.
