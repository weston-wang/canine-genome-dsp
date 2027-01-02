# Report 156 — The anaemia is an occupancy, and the marrow can absorb it

**Status:** computationally_predicted (withdraws one prediction of report 155).
**Route:** lymphoma L6 (sanctuary). **Route verdict: PARTIAL. Programme verdict: NOT DURABLE.**
**Module:** `canine_onc.escape.l6_erythroid_reserve` (19 exports, 11 tests).

## 1. What this report corrects

Report 155 ended with a prediction I made and did not check:

> engineering an anti-CD47 agent for better nervous-system penetration will not widen its
> therapeutic index, because the dose and the anaemia are both set by erythrocyte CD47 and the
> modification does not touch it.

That is wrong, and it is wrong for a reason the platform had already written down. Two different
quantities were collapsed into one:

- the **dose** is set by the sink's **molar quantity** — enough antibody must exist to titrate
  747.24 nM of erythrocyte CD47 whatever else is true;
- the **anaemia** is set by the sink's **fractional occupancy**, `free / (free + K_D)`, which is
  what report 153's own `sink_occupancy_at_target` named as the mechanism of the published anaemia.

They move in opposite directions, because occupancy is sub-linear in free concentration and the
molar requirement is not. Over the measured 1 → 349-fold permeability range of report 155:

| permeability multiplier | dose (mg/kg) | free (nM) | erythrocyte CD47 occupancy |
|---|---|---|---|
| 1 (unmodified) | 28.483 | 624.633 | 0.9953 |
| 111 (measured floor) | 10.357 | 5.627 | 0.6584 |
| 349 (measured ceiling) | 5.948 | 1.790 | 0.3800 |

The dose falls **4.789-fold**; the occupancy falls **2.619-fold**. Both fall, so the therapeutic
index widens on both axes at once. Report 155's prediction is **withdrawn**
(`the_prediction_in_report_155_was_wrong()`), and CP-130 is annotated as corrected by CP-131.

The failure mode is worth naming because it is not a modelling error. The quantity that refuted the
prediction was already computed inside the platform, three reports earlier, by a function whose name
says what it is. I priced the dose and did not read the occupancy.

## 2. A theorem that makes the correction sharper, and narrower

If the required free concentration is proportional to the dissociation constant — which it is, since
both the target occupancy and the sink occupancy are functions of `free / K_D` — then with
`free = c·K_D`,

```
total = free · (1 + sink / (free + K_D)) = c·K_D + c·sink/(1 + c)  →  c·sink   as K_D → 0
```

With `c = 0.42783`, which is exactly the coefficient that reproduces report 151's blocked fraction
of 0.29964 (`c/(1+c)`), the asymptote is **319.69 nM**. Checked across a **500-fold** span of
affinity (K_D 0.1 → 50 nM), the total dose moves by only **1.0953-fold**:

| K_D (nM) | free (nM) | total (nM) |
|---|---|---|
| 0.1 | 0.043 | 223.94 |
| 2.92 (canine) | 1.249 | 225.15 |
| 50.0 | 21.392 | 245.29 |

So **affinity cannot lower the molar dose either** — a tighter binder still has to titrate the same
number of CD47 molecules. What affinity *does* lower is the free concentration, and therefore the
occupancy, and therefore the anaemia. Dose and toxicity decouple: the dose is sink-floored, the
toxicity is not. This both strengthens the correction in §1 and bounds it — penetration and affinity
buy safety, not dose.

## 3. The erythroid mass balance

The question the correction raises is whether a 0.658 or 0.380 occupancy is actually survivable, and
that is answerable by simulation rather than by assertion. Red-cell mass under partial blockade:

```
k(θ)   = k_base · (1 + S·θ)                     clearance accelerates with occupancy
P      ≤ R · P_base                             production is capped by erythropoietic reserve
M_ss / M_base = min(1, R / (1 + S·θ))           steady state
no anaemia  ⟺  θ ≤ (R − 1) / S
```

`S` is the one calibrated quantity and the one stipulation. PMID 27856424 reports "moderate anemia
… in mice and cynomolgus monkeys" at essentially full blockade; `S` is obtained by inverting the
steady state at θ = 0.9953 for a nadir read as 0.65–0.85 of baseline. **That reading of the word
"moderate" is a stipulation, not a measurement, and it is cross-species.** It is swept, not fixed,
and reserve is swept over 2–6.

Over the four corners of (reserve, severity reading):

| reserve | nadir read | S | θ_max | nadir at 111× | nadir at 349× |
|---|---|---|---|---|---|
| 2.0 | 0.65 | 2.087 | 0.479 | 0.843 ✗ | 1.000 ✓ |
| 2.0 | 0.85 | 1.359 | 0.736 | 1.000 ✓ | 1.000 ✓ |
| 6.0 | 0.65 | 8.269 | 0.605 | 0.931 ✗ | 1.000 ✓ |
| 6.0 | 0.85 | 6.087 | 0.821 | 1.000 ✓ | 1.000 ✓ |

**2 of 4 corners fully compensate at the measured permeability floor; 4 of 4 at the ceiling.** Where
compensation fails it fails gently — the worst corner holds 0.843 of baseline, which is milder than
the "moderate" the calibration was read from. Sampling the interior rather than the corners
(20 000 draws over multiplier, reserve, severity and red-cell lifespan): full compensation in
**92.47%** of draws, median 1.000, 5th percentile 0.979, worst case **0.854**. Absolute clearance
rises from a 105-day baseline of 0.0095/day to a median of **0.0306/day** and a maximum of
**0.0669/day**.

Note that the steady-state *fraction* is independent of red-cell lifespan — baseline production and
clearance both scale with it and the ratio cancels — so the lifespan sample reports the absolute
rate and nothing else. This is stated in the code so the sample is not mistaken for a driver.

## 4. The sweep that could have refused, and does

`sweep_occupancy_under_calibration()` returns **PARAMETER_SENSITIVE, closed fraction 0.4186** over
2002 samples. This is the **first informative sweep on this arm since report 153**, and it matters
for a methodological reason: report 155 had to declare *both* its sweeps uninformative under report
150's rule, because neither bracket could have produced a refusal. This one can and does — 58% of
the occupancy range exceeds the calibrated tolerance. The engineering target is therefore not
"improve penetration" but "reach θ ≤ (R−1)/S", a threshold this module states in closed form.

## 5. What this does not do

`decide_erythroid_reserve()` returns `rate_assigned: None`, `route_moved: False`,
`route_verdict: "PARTIAL"`, `programme_verdict: "NOT DURABLE"`,
`blockers_remaining_on_the_delivered_route: 1`.

Report 153 placed two blockers on the delivered anti-CD47 arm: the molar dose, and the anaemia at
the dose. This report removes the second **conditionally** — conditional on the severity stipulation
in §3, on reserve in a marrow that may be infiltrated, and on a steady state rather than a nadir.
`what_the_simulation_does_not_show()` lists five such limits in the module itself.

It does not remove report 155's blocker, which is binary and unresolved: **whether a
polyamine-modified anti-CD47 Fc fusion still binds canine CD47.** Nothing in an erythroid mass
balance can answer that, and I am not going to construct a prior over it and call the route closed.
Report 126's corollary `L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM` still stands; this report improves
the arm's safety case without touching the corollary.

**L6 remains PARTIAL. Nine routes closed, one partial, zero open. The programme verdict is
NOT DURABLE.**

## 6. Falsification

- A canine haematocrit time-course under any CD47-blocking agent would replace the stipulated
  severity reading with a measurement and could refute `S` in either direction.
- A reticulocyte response measured in a lymphoma-bearing dog would replace the swept reserve.
- Binding of a polyamine-modified anti-canine-CD47 construct to canine erythrocytes would settle
  report 155's blocker; a loss of binding would refute the whole delivered arm, not just this report.
