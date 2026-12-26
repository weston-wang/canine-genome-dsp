# Report 090 — MOMP competence is a population scalar, and averaging it hides 69 logs

**Status:** computationally_predicted. **Ledger effect: none — and that is the point.**
3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) / 1 OPEN (L4) → **NOT DURABLE**.

Reports 085–089 all priced routes *through* `program_simulation`. This report audits the
simulator itself and finds a defect that makes every one of those figures optimistic.

## 1. The defect

`program_simulation` resolves five traits as an explicit 32-state product and then applies
apoptotic competence as a **single population-wide multiplier**, `momp_retention`, identical in
every state. Its docstring flags the other approximation it makes — "initial state occupancies
are the product of the independent trait frequencies, which is the only place independence is
assumed" — but the retention scalar is flagged nowhere, because it does not look like a
distributional assumption.

It is one. `momp_retention = 0.50` asserts that *every* cell in *every* dog retains exactly half
its mitochondrial outer-membrane permeabilisation capacity. No tumour presents that population.

## 2. Why it matters more than it looks

Survival over a horizon is `exp((g − k(m))·t)`, **convex** in the kill rate, so by Jensen

```
E[ exp((g − k(m))·t) ]  ≥  exp((g − E[k(m)])·t)
```

with equality only when `m` is degenerate. The simulator evaluates the right-hand side; a real
population delivers the left. The gap is not a correction factor, because for the
`antigen_negative` state the exponent **changes sign** across the retention range:

| retention `m` | kill/day | net/day | 408-day survival |
|---|---|---|---|
| 0.01 | 0.033496 | **+0.056504** | 1.0281e+10 |
| 0.50 | 0.425303 | −0.335303 | 3.8627e-60 |
| 0.99 | 0.817110 | −0.727110 | 1.4512e-129 |

A population containing *any* MOMP-deficient fraction contains a subpopulation whose exponent is
positive, and after a long enough horizon that subpopulation is the whole tumour. The mean-field
model reports clearance; the population progresses.

## 3. How large, and how fragile is the claim

Holding the mean at 0.50 and sweeping the deficient fraction over all **128** state × compartment
× horizon corners (`corners_that_flip`, `the_gap_is_structural_not_parametric`):

| deficient weight | competent arm | variance | corners cured → progressing | worst gap (logs) |
|---|---|---|---|---|
| **0.001** | 0.5005 | **0.00024** | **9** | 66.43 |
| 0.010 | 0.5049 | 0.00243 | 9 | 67.43 |
| 0.020 | 0.5100 | 0.00490 | 11 | 67.73 |
| 0.100 | 0.5544 | 0.02668 | 11 | 68.43 |
| 0.500 | 0.9900 | 0.24010 | 13 | 69.12 |

**Nine corners flip at one deficient cell in a thousand**, where the variance is 0.00024 and the
mixture is for practical purposes a point mass at the mean. The finding is therefore *structural*,
not an artefact of an extreme variance choice: no refinement of the scalar repairs it, because the
quantity has to be a trait with a frequency rather than a mean. The flip count is monotone in the
weight, as convexity requires.

The four largest flips at the 0.1% weight, all cure → frank progression:

| corner | horizon | mean-field | mixture |
|---|---|---|---|
| `antigen_negative+adherent` | 408 d | 1.921e-04 cells | **1.318e+21** |
| `antigen_negative+plastic` | 408 d | 1.654e-38 | 1.678e+18 |
| `antigen_negative` | 408 d | 3.863e-49 | 1.028e+18 |
| `antigen_negative+plastic` | 180 d | 3.011e-11 | 3.243e+12 |

The worst exceeds the presenting burden of 1e11 by ten orders of magnitude.

## 4. Scope, stated precisely so the result is not oversold

**No route decider consumes `momp_retention`.** `lymphoma_closure_program.py` contains no
reference to it: L1 and L2 close on their own grounds, L9 decides through `_status_from_sweep`.
So this **un-closes nothing and moves no status** — held to the repository by a test that greps
the decider source, so the claim fails loudly if a decider ever starts reading the scalar.

What it does invalidate is the *optimism of the combination figures* computed through the scalar
in **twelve** analysis modules — `arm_profile_requirements`, `combination_closure_search`,
`coverage_limited_arms`, `effector_burden_coupling`, `escape_flux`, `horizon_attenuation`,
`l4_conjunction_pricing`, `l5_l7_combination_pricing`, `l6_combination_pivot`,
`program_simulation`, `radiation_orthogonality`, `single_agent_pricing` — the last five written
for reports 085–089. Their headline rates (0.6653/day at `m = 0.50`, L7's 2.22×, L5's 0.0101/day
triple state) are mean-field rates that overstate the program against a heterogeneous population.

## 5. The same error class as report 089, one level down

Report 089 found that averaging retained *sensitivity* inverts the sign of the heterogeneity
effect. This finds that averaging MOMP *competence* understates survival by up to 69 logs. Both
arise from evaluating a nonlinear function at a mean instead of taking the mean of the function,
and in both the direction is set by the curvature rather than by the biology. That is now a
pattern across two reports, not a coincidence, and it is the strongest methodological result of
the 085–090 arc: **the platform's optimism lives in its averages, not in its parameters.**

## 6. A second finding of the same family: founder occupancy

Report 089 priced L5's residual as the triple state `quiescent + antigen_negative +
chemo_resistant` at 0.0101/day, 0.11× the bar. Whether that state can *gate a verdict at all* is
an occupancy question — the rule report 087 established when its own complement test caught an
empty stratum gating a verdict.

Over most of the swept space it cannot. The crossing (`critical_mu_for_one_founder`):

| chemo-resistant fraction | critical `mu_antigen` | inside the (1e-7, 1e-6) sweep? |
|---|---|---|
| 0.01 | 2.4970e-06 | no |
| 0.03 | 1.4417e-06 | no |
| **0.10** | **7.8963e-07** | **yes** |

and the occupancy itself: 0.0160 cells at `mu = 1e-7`, 0.1443 at 3e-7, 0.9999 at the crossing,
**1.6038 at 1e-6** with chemo-resistance at the top of its bracket.

**Two caveats keep this from being relief, and they are the whole of it.** Quiescence is *entered
dynamically* at `alpha = 0.01`/day rather than inherited, so the reachable pool is the
`antigen_negative + chemo_resistant` **double** state — twice the triple figure, 3.2076 cells at
the sweep ceiling. And one surviving cell is not a small residual but a relapse: at +0.079948/day
it doubles every 8.67 days and regrows to 1e11 in **316.8 days**, inside the 408-day closing
horizon. So the honest statement is that **L5's verdict depends on `mu_antigen`, which is
unmeasured in canine lymphoma** — not that L5 is better than report 089 said.

## 7. Limitations

- Nothing here is newly measured. Arm rates, the growth bar, the Luria–Delbrück founder form and
  the quiescence exchange rates are inherited unchanged from the modules cited above.
- The two-point mixture is a **shape** choice. Bimodality is the right shape for lymphoma, where
  BCL2-translocated and TP53-null cells sit near zero competence and the remainder near full, but
  neither the weight nor the endpoints are measured in canine lymphoma — which is why the weight
  is swept and the conclusion is stated as "flips at 0.1%" rather than at a preferred value.
- The mean is held at `program_simulation`'s own 0.50 throughout, so the comparison isolates the
  **averaging** rather than the central estimate.
- `DEFICIENT_RETENTION = 0.01` rather than 0: `state_kill_per_day` requires retention in (0, 1].
  The limiting case is approached, not evaluated.
- The mixture treats MOMP competence as **heritable** over the horizon. That is right for genetic
  lesions (TP53, BCL2) and wrong for fast-fluctuating transcriptional states; mean-field is
  correct in the fast-fluctuation limit. The finding therefore bounds the error attributable to
  the heritable component, and does not claim the full 69 logs are realised.
- `momp_heterogeneity` does not re-price any decider. Changing `program_simulation`'s retention
  scalar into a trait would move recorded figures across twelve modules, and that belongs in a
  reported finding rather than a silent edit — the discipline of reports 085–089.

## 8. What would change the verdict

A canine lymphoma measurement of the **distribution** of apoptotic competence — BH3 profiling
across cells within a tumour, not a mean — would replace the swept weight with a frequency and
turn the bound into a figure. Nothing else in this report needs data; the convexity argument is
exact.

**Module:** `canine_onc.escape.momp_heterogeneity`. **Tests:** 21.
