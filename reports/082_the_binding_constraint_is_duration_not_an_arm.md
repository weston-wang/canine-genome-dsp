# 082 — The binding constraint is duration, not an arm

**Status:** computationally_predicted. Ledger unchanged: 3 CLOSED / 6 PARTIAL / 1 OPEN →
**NOT DURABLE**. This report **corrects report 081's closing specification**, which was wrong.

---

## 0. Report 081 said the residual needs an arm. It does not.

081 ended: *"the residual needs an ARM — CNS-accessing, not defeated by chemo-resistance, at
0.110/day — not another favourable parameter."* The way to test that claim is to look at the
draws that fail, which I had not done. They are not scattered. All **11 failures out of 60,000**
sit in one corner:

| quantity | failing median | closing median | ratio | failing range |
|---|---|---|---|---|
| `adherence_on_per_day` | 0.3981 | 0.02279 | **17.47** | [0.326, 0.476] |
| `resistant_fraction` | 0.2407 | 0.02994 | **8.04** | [0.188, 0.285] |
| `adherence_off_per_day` | 0.00124 | 0.02239 | **0.055** | [0.00109, 0.00176] |
| `alpha_quiescence_per_day` | 0.001638 | 0.01008 | 0.162 | [0.00108, 0.00333] |

No failure leaves that corner: `adherence_on` never below 0.326 against a range top of 0.5,
`adherence_off` never above 0.00176 against a range floor of 0.001, `resistant_fraction` never
below 0.188. The adherent compartment is near-absorbing and a quarter of the cells start
chemo-resistant.

**And in that state the arms are already above the bar.** `CNS:chemo_resistant+adherent`
receives **0.130512/day** against the 0.090/day bar — **1.45×**, net clearance 0.040512/day.

```
start  = 1e11 × 1e-6 (CNS cap) × 0.2853 (resistant) = 2.85e4 cells
days to one cell = ln(2.85e4) / 0.040512 = 253.2 d      ← and the conjunction scored at 180
```

The state was never under-killed. It was **under-timed**, and 081's arm specification was an
answer to a question the model was not asking.

## 1. Extending the horizon closes it — at 2,000 draws

Report 080's configuration, *no CNS intervention at all*:

| horizon | 180 d | 270 d | 365 d | 540 d | 730 d |
|---|---|---|---|---|---|
| closing fraction | 0.8475 | 0.9975 | 1.0000 | 1.0000 | 1.0000 |
| worst residual | 2,612 | 8.28 | 0.022 | 0.0007 | 0.0007 |

So reports 079–081's CNS manipulations — intrathecal access, seeding blockade, baseline
cytoreduction — bought **nothing that time does not buy**, and the ÷10⁹ blockade and 1e−6 cap
can be retired.

## 2. But a program that attenuates cannot buy time

Report 072's retention model is the constraint: total delivered logs over *n* cycles are
`per_cycle · (1 − rⁿ)/(1 − r)`, which **ceilings at `per_cycle/(1 − r)` independently of n**.
Divide a ceilinged log budget by a longer horizon and the sustained rate falls as 1/T. Two
effects then oppose each other and **both** scale as 1/T:

* the rate needed to clear in T days: `ln(N₀)/T + bar`;
* the rate an attenuating schedule sustains: `k · A(T, r)`, `A → interval/(T(1−r))`.

So there is a **delivery window**, not a threshold — and below a retention floor it is empty.
The simulated ladder (7-day cycles, retention applied to all nine arms, 400 draws) shows the
predicted non-monotonicity:

| retention \ horizon | 180 d | 270 d | 365 d | 540 d | 730 d |
|---|---|---|---|---|---|
| 1.000 | 0.8350 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| 0.999 | 0.7950 | 0.9975 | 1.0000 | 1.0000 | 1.0000 |
| **0.990** | 0.5175 | 0.8050 | **0.9200** | 0.9100 | **0.7175** |
| 0.980 | 0.2625 | 0.3450 | 0.3100 | 0.2175 | 0.1325 |
| 0.950 | 0.0400 | 0.0325 | 0.0275 | 0.0100 | 0.0075 |
| 0.900 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

At r = 0.990 the peak is interior (450 d, 0.9325) and more time is then strictly worse. The
analytic window agrees in structure and bounds it from below: `T_min = 253 d`,
`T_max = (k·Δ/(1−r) − ln N₀)/b`, non-empty only when `1 − r ≤ Δ(k−b)/ln N₀ = 0.0276`, i.e.
**r ≥ 0.9724**. The single-state form is necessary, not sufficient — it ignores inflow from the
other 63 states, which is why the 64-state sweep fails at retentions it admits.

## 3. At resolution, only perfect retention survives

Every cell below read **unanimous at 400 draws**. At 20,000 draws × 3 seeds:

| retention | horizon | 20,000-draw counts | verdict |
|---|---|---|---|
| 0.995 | 450 d | 19,971 / 19,963 / 19,974 | PARAMETER_SENSITIVE |
| 0.997 | 365 d | 19,984 / 19,976 / 19,988 | PARAMETER_SENSITIVE |
| 0.999 | 365 d | 19,997 / 19,997 / 19,998 | PARAMETER_SENSITIVE |
| **1.000** | 365 d | 19,999 / **20,000** / 19,999 | PARAMETER_SENSITIVE |
| **1.000** | **408 d** | **20,000 / 20,000 / 20,000** | **ROBUSTLY_CLOSED** |
| **1.000** | 452 d | 20,000 / 20,000 / 20,000 | ROBUSTLY_CLOSED |
| **1.000** | 540 d | 20,000 / 20,000 / 20,000 | ROBUSTLY_CLOSED |
| **1.000** | 730 d | 20,000 / 20,000 / 20,000 | ROBUSTLY_CLOSED |

Bisected on the horizon, each endpoint at 20,000 draws × 3 seeds: **open at 365 d, closed at
408 d** — 58 weekly cycles.

Three more resolution catches (seventh, eighth, ninth), and at 365 d one seed of three reads
20,000 while the other two do not — report 079's multi-seed discipline earning its keep again.

**The 408-day cell is the first in reports 077–082 to survive the resolution discipline**, and
it is not marginal: worst residual **0.19 cells** at 408 d and 0.0011 at 540 d against a
one-cell criterion, across 60,000 draws each.

## 4. Which arms matter — and it is not the chemotherapy

With the two modifiers active, attenuating all nine arms and attenuating only the four
chemo-resistance-independent arms give **identical closing fractions to four decimals**. The
deciding state is chemo-resistant, so the five arms `defeated_by_chemo_resistance` deliver
nothing in it however they are scheduled. The program's durability rests entirely on:

| carrier arm | mechanism against per-cycle retention |
|---|---|
| caninized anti-CD20 mAb | anti-drug antibody — reduced by caninization, not abolished |
| tandem CD19/CD20 effector | engraftment decay — report 078 swept **0.75/dose over ≤26 doses** |
| oncolytic virus | neutralising antiviral immunity within 1–2 weeks of re-dosing |
| radiation (mitotic share) | cumulative normal-tissue tolerance — a **physical** ceiling |

**This irrelevance is bought, not inherent.** Without antigen re-expression the deciding state
is antigen-negative instead; the chemo arms are antigen-*independent* and so do deliver in it,
and the two columns separate (0.1000 vs 0.1083 at 120 draws). I checked this because the test
of the identity failed on the bare configuration — the claim is conditional on report 080's
modifiers, and stating it unconditionally would have been wrong.

## 5. Why this is not a closure

The model now says the residual **is** clearable: 408 days of undiminished delivery closes it
across 60,000 draws. What it does not say is that 408 days of undiminished delivery exists.
**58 consecutive weekly cycles** with zero attenuation is contradicted for every carrier arm,
and for radiation it is not a parameter at all — 58 weekly craniospinal fractions is not a
schedule that can be written down.

Invariant 7 wants a named mechanism whose evidence meets the bar. The named mechanism here is
58 weeks of undiminished nine-arm delivery, and the evidence runs **against** it. Evidence
against a mechanism does not close a route. **L4 stays OPEN.**

## 6. What the 077–082 sequence actually achieved

The question began as "which of ten escape routes is open, and why". It now reduces to **one
scalar with four named mechanisms opposing it**:

> sustained per-cycle retention of four named arms over 58 weekly cycles, needing > 0.999,
> against a canine-side anchor of 0.75 per dose.

That is a falsifiable engineering target, not a gap in the literature. What would falsify the
OPEN verdict is specific: a CNS-accessing, chemo-resistance-independent arm whose delivered
rate does not attenuate over 58 cycles — a product whose persistence is the *design objective*
rather than a byproduct — sustaining ≥ 0.130/day in `CNS:chemo_resistant+adherent` for 408
days. What would confirm it is cheaper: measure per-cycle retention of any one carrier arm over
even 10 cycles in dogs.

## 7. Limitations

A single uniform retention factor stands in for dose delays, cumulative toxicity, anti-drug
antibody and host rejection, which differ by arm and are measured for none of them in a
nine-arm canine program; §4 shows the decomposition does not change the verdict, but it does
not make the uniform factor correct. The horizon extension assumes every arm is delivered for
the whole window, which §5 is about. The two transition modifiers carry report 080's
limitations unchanged (both magnitudes swept, neither measured in canine lymphoma). The
closed-form window prices one state in isolation and is a lower bound only. Closure is this
package's per-state criterion (report 039).

## 8. Reproducing this

```python
from canine_onc.escape import (
    EXTENDED_ARM_TABLE, ModifierConfiguration, sweep_with_horizon,
    HEADLINE_REEXPRESSION_PER_DAY, HEADLINE_MOBILISATION_FOLD,
)
cfg = ModifierConfiguration(
    antigen_reexpression_per_day=HEADLINE_REEXPRESSION_PER_DAY,
    mobilisation_fold=HEADLINE_MOBILISATION_FOLD,
)
for seed in (21, 4242, 31337):                      # -> 20000/20000 each
    sweep_with_horizon(EXTENDED_ARM_TABLE, cfg, horizon_days=408.0, draws=20000, seed=seed)
sweep_with_horizon(EXTENDED_ARM_TABLE, cfg, horizon_days=365.0,
                   per_cycle_retention=0.999, draws=20000)   # -> 19997/20000
```
