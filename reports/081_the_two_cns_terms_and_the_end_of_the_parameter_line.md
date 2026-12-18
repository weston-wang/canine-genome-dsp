# 081 — The two CNS terms, and the end of the parameter line

**Status:** computationally_predicted. Ledger unchanged: 3 CLOSED / 6 PARTIAL / 1 OPEN →
**NOT DURABLE**. This report closes the *line of enquiry*, not the route.

---

## 0. Two CNS quantities, not one

Report 080 left the binding state at `CNS:chemo_resistant`. Two distinct CNS quantities live
in this model and they are **not interchangeable**:

* `cns_seeding_per_day` — the rate at which the systemic compartment feeds the CNS *during*
  treatment. This is what prophylaxis addresses. Mechanistically, VLA-4-dependent
  transmigration across the blood–brain barrier is the canonical target (it is natalizumab's
  entire mode of action in multiple sclerosis).
* `cns_seeding_fraction` — the share of the presenting burden **already in the CNS at
  diagnosis**. No prophylaxis touches this; only cytoreduction does.

I tested both, with report 080's two transition modifiers active throughout.

## 1. Each alone saturates

| configuration | closing fraction (2,000 draws) | worst residual |
|---|---|---|
| neither CNS term addressed | 0.8475 | 2,612 |
| **baseline burden capped at 1e−6, seeding realistic** | **0.8715** | 2,599 |
| **ongoing seeding abolished (÷10⁹), baseline up to 1e−3** | **0.9665** | 405 |
| both | 1.0000 | 0.990 |

The baseline-cap ladder at realistic seeding is nearly flat across **three orders of
magnitude**:

| baseline cap | 1e−3 | 3e−4 | 1e−4 | 3e−5 | 1e−5 | 3e−6 | 1e−6 |
|---|---|---|---|---|---|---|---|
| closing fraction | 0.8475 | 0.8530 | 0.8625 | 0.8685 | 0.8710 | 0.8715 | 0.8715 |

Clearing the CNS at diagnosis buys almost nothing if seeding continues — the compartment
refills. And abolishing seeding entirely leaves 0.9665, because the compartment is **already
seeded at presentation**. Beyond a ÷1000 blockade, further reduction buys literally zero
(0.9665 at ÷1000 and at ÷10⁹).

> **A correction to my own first reading.** I initially recorded the baseline burden as
> decisive. It was measured with ongoing seeding already abolished. Separating the terms shows
> neither is decisive alone — which is the whole point of separating them.

## 2. And the conjunction is not unanimous either

Both CNS terms addressed, both transition modifiers active, nine priced arms, every other
quantity swept:

| draws | seed 21 | seed 4242 | seed 31337 | verdict |
|---|---|---|---|---|
| 2,000 | 2,000/2,000 | — | — | *apparent* ROBUSTLY_CLOSED |
| **20,000** | **19,997** | **19,995** | **19,997** | **PARAMETER_SENSITIVE** |

Worst residual 2.4–4.6 cells, surviving in `CNS:chemo_resistant+adherent`.

The 2,000-draw unanimity was false. A 2,000-draw bound on the failure rate is 3/2,000 =
0.0015 and the true rate is about 1.5 × 10⁻⁴, so 2,000 draws cannot see it. **Sixth resolution
catch in this programme.**

## 3. What this ends

Reports 079–081 took the problem as far as parameters can:

| report | intervention | result |
|---|---|---|
| 079 | enumerate arm properties | 4 necessary; 0 of 9 arms qualify; need 0.175/day |
| 080 | antigen re-expression × niche mobilisation | requirement → **0.110/day**; 0.3510 → 0.8475 |
| 081 | + both CNS terms | 0.8475 → **0.99985**, still sensitive |

Four favourable conditions, two of which (antigen re-expression, niche mobilisation) have
candidate agents with canine-grounded mechanism and two of which (ongoing CNS seeding ≈ 0,
baseline CNS burden ≤ 1e−6) have **no agent at all** and are properties of the disease at
presentation — and the program still fails about 1.5 draws in 10,000.

> **The residual needs an arm, not another favourable parameter:** CNS-accessing, not defeated
> by chemo-resistance, at 0.110/day. The priced table offers the tandem CD19/CD20 effector
> (0.1410/day, antigen-dependent, which re-expression addresses), the oncolytic virus
> (0.0255/day) and the mitotic share of radiation (0.0096/day, on a ceiling) — and all three
> are already counted in the 0.99985.

**L4 stays OPEN.** I am not recording otherwise. Invariant 7 requires a named mechanism whose
evidence meets the bar; four stacked favourable model parameters, two of them with no
candidate agent, are not that — and the sweep does not even reach unanimity.

## 4. What would settle it

The quantity the CNS term now turns on is an **observable, not an abstraction**: the fraction
of canine multicentric lymphoma burden resident in the CNS at diagnosis. The model's threshold
is ≤ 1e−6 *in conjunction with* seeding blockade. Searches for canine CSF burden quantitation
in multicentric lymphoma returned nothing — but fluid-based flow cytometry with PCR for
antigen receptor rearrangement is already demonstrated feasible in dogs on a body fluid
(PMID 32128847, urine, [DOI](https://doi.org/10.1111/vcp.12825)). So this is an **unperformed**
measurement, not an unmeasurable one, and it is the single highest-value experiment this
programme has identified.

## 5. Reproducing this

```python
from canine_onc.escape import (
    EXTENDED_ARM_TABLE, ModifierConfiguration, sweep_with_cns_terms,
    HEADLINE_REEXPRESSION_PER_DAY, HEADLINE_MOBILISATION_FOLD,
)
cfg = ModifierConfiguration(
    antigen_reexpression_per_day=HEADLINE_REEXPRESSION_PER_DAY,   # 0.10/day
    mobilisation_fold=HEADLINE_MOBILISATION_FOLD,                 # 100x
)
# every 2,000-draw figure above, on CNS_SWEEP_SEED = 21
sweep_with_cns_terms(EXTENDED_ARM_TABLE, cfg, draws=2000)                       # 0.8475
sweep_with_cns_terms(EXTENDED_ARM_TABLE, cfg, baseline_cns_cap=1e-6, draws=2000)  # 0.8715
sweep_with_cns_terms(EXTENDED_ARM_TABLE, cfg, seeding_blockade_fold=1e9, draws=2000)  # 0.9665
# and the catch
for seed in (21, 4242, 31337):
    sweep_with_cns_terms(EXTENDED_ARM_TABLE, cfg, seeding_blockade_fold=1e9,
                         baseline_cns_cap=1e-6, draws=20000, seed=seed)
# -> 19997 / 19995 / 19997, worst residual 4.6057 / 2.4220 / 3.8774 cells
```

Defaults reproduce `sweep_with_modifiers` exactly (fold 1.0, no cap), so report 080's cell is
the zero-intervention corner of this function rather than a separate calculation.

## 6. Limitations

The ÷10⁹ seeding blockade and the 1e−6 baseline cap are parameter manipulations, not arms: no
agent in any species abolishes CNS seeding by that factor, and the comparison is included to
show that **even the limiting case fails**, which is a stronger statement than any realistic
intervention would support. The two transition modifiers carry report 080's limitations
unchanged (both magnitudes swept and unmeasured in lymphoma). Closure is this package's
per-state criterion (report 039).
