# 085 — Four routes are priced against one agent while the program prices nine

**Status:** computationally_predicted (model result; no new measurement)
**Ledger effect:** none. Lymphoma stands at 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE.
**Date:** 2026-12-18
**Module:** `src/canine_onc/escape/single_agent_pricing.py`

## 1. What this report is

Report 084 found that L6's decision function prices `BACKBONE_KILL_SWEEP`, which tops out at
0.270/day — the best *single* agent (verdinexor) — while the flux model sums the same designed
program to 0.7153/day, 2.649×. That looked like one module's bookkeeping error.

It is not. The same substitution decides **four of the eight Monte-Carlo routes**. In each, the
decision function evaluates a single agent, or pins a second agent's contribution to zero, while
the route's own `mechanism` text describes a combination.

| Route | What the decider prices | What it substitutes for |
|---|---|---|
| L3 | `min_bypass_suppression(...) <= 0.90` | one suppressor's allowance, for the program's suppressor count |
| L6 | `BACKBONE_KILL_SWEEP[1]` = 0.270/day | the best single agent, for nine summed arms (report 084) |
| L8 | `BACKBONE_KILL_SWEEP[1]` = 0.270/day | the best single agent, for nine summed arms |
| L10 | `plasticity_floor(...)`, defined at `s = 0` | zero, for an agent already in the priced table |

## 2. L3 — suppression composes, and two agents clear what one misses

`_decide_l3` grants one suppressor a fractional NF-κB suppression of 0.90 and asks whether the
required suppression stays under it. Suppression acts on *residual* flux, so n independent
suppressors deliver `1 − (1 − s)ⁿ`.

Single-agent requirement at the worst swept compensatory gain (10×):

| `primary_frac` reading | required `s` | per-agent at n=2 | per-agent at n=3 |
|---|---|---|---|
| 0.581 (per-dog TRAF3 prevalence, PMID 39922874) | 0.9197 | 0.7167 | 0.5686 |
| 1.000 (flux share — report 065's correction) | **0.9500** | **0.7764** | 0.6316 |

Two agents at the *same* 0.90 the route already grants deliver **0.9900**, which clears both
readings. A second suppressor is already in the priced table: **prednisolone**, whose
GR-mediated IκBα induction and p65 transrepression act at a node distinct from verdinexor's IκB
nuclear retention.

Stated as a requirement rather than an allowance, the named experiment's target falls from
**0.9500 to 0.7764** per agent.

## 3. L8 — the governing parameter is protection depth, not protected share

Report 069 already resolved L8's strata and found the compartment-resolved condition to be
`π ≤ 1 − bar(1+G)/k`, which **does not involve the adherent fraction at all**. The sweep varies
the adherent fraction and pins `π = 0.99`; the decision is governed by the pinned parameter.

This corrects the module's own first pass. CXCR4 mobilisation (report 079, PMID 16105977) was
the obvious combination, and it is the wrong agent class: mobilisation reduces the protected
*share*, and the condition has no share in it. Only agents acting on protection *depth* —
integrin/VLA-4–VCAM-1 or β1-integrin signalling blockade — move L8's governing parameter.

Required reduction in protection depth against the pinned `π = 0.99`:

| Clearance requirement | at 0.270/day (single agent) | at 0.7153/day (nine arms) | at 1.0651/day (momp 1.00) |
|---|---|---|---|
| margin-guarded rate only | 32.66% | 11.70% | 7.53% |
| clear to one cell in 730 d | 45.64% | 16.60% | 10.82% |
| clear to one cell in 408 d | **55.88%** | **20.47%** | 13.41% |
| clear to one cell in 180 d | 85.30% | 31.57% | 20.87% |

The 408-day row is report 082's closing horizon. The combination cuts what the niche disruptor
must achieve by **2.73×**.

Two things the table does not permit. First, the rate condition is not sufficient: at the
margin-guarded pivot the shielded stratum clears the *bare* bar by only 0.0090/day and reaches
one cell in **2,815 days**. That is report 082's duration constraint reappearing on a different
route. Second, no kill rate this program can reach clears `π = 0.99` outright — that needs
**9.90/day**, against a best priced 1.0651/day.

## 4. L10 — the second agent is already in the program, and the decider zeroes it

`_decide_l10` calls `plasticity_floor`, whose docstring defines it as the floor *"as primary
inhibition saturates (m→1, **s=0**)"*. `s` is the compensatory co-inhibitor's fractional
inhibition. The route's own mechanism text says it closes "by covering two dependencies rather
than one", and the decision function sets the second one to zero.

Allowing it to act, with the margin guard applied, the closed form is
`s ≥ 1 − 0.848485/φ`, where 0.848485 is `(1/(1+G) − (1−p))/p` at `p = 0.60` — numerically
identical to the sweep threshold report 084 bisected.

| φ | floor at s=0 | closes at s=0 | min `s` | growth at that `s` |
|---|---|---|---|---|
| 0.6000 | 0.068400 | yes | 0.000000 | — |
| 0.8485 | 0.081818 | at the boundary | 0.000000 | — |
| 0.9000 | 0.084600 | no | 0.057239 | 0.081818 |
| 0.9500 | 0.087300 | no | 0.106858 | 0.081818 |
| 0.9900 | 0.089460 | no | **0.142945** | 0.081818 |

So the whole swept plasticity range closes at **s ≥ 0.1429**, and CB-839 is already priced in
this program as `L-asparaginase + CB-839` at 0.1200/day. No third metabolic dependency is
needed — an earlier reading of this route held that one was, and that reading was wrong.

## 5. Why none of this promotes a route

The arithmetic improves on all four. The ledger does not move, and the reasons are not
arithmetic.

- **L3.** `contingent_on` is non-empty either way. A second suppressor does not remove the
  contingency — it adds a second one, because prednisolone's own fractional NF-κB suppression in
  dogs is as unmeasured as verdinexor's. Asserting a value for either would be fabrication
  (invariant 1). What moves is the target, not the evidence.
- **L6.** Report 084: the barrier arithmetic is settled, and the open site moved to the
  population evidence (n=2 censored case reports) and carrier deliverability.
- **L8.** `π = 0.99` is a pinned worst case with no canine measurement, and the 408-day horizon
  that makes 20.47% sufficient carries report 082's retention requirement `r ≥ 0.9724` across 58
  weekly cycles. The route's stated deficiency — "the program contains no niche disruptor" — is
  now wrong twice over, but a filled gap in the *program* is not a filled gap in the *evidence*.
- **L10.** This is the one route where closing the arithmetic makes the conflict with measured
  canine data **worse**. PMID 32064697 measured L-asparaginase added to rabacfosadine — exactly
  this program's backbone pairing — at MPFS 63 d versus 108 d for rabacfosadine alone. A model
  that now closes the route more easily is a model disagreeing more loudly with the only canine
  clinical measurement the route has. That conflict is the result, not a detail to smooth over.

A general note on the pattern. Single-agent pricing is *conservative* for a closure claim, so
nothing previously recorded was over-claimed by it. What it distorts is the **experiment**: it
sets each route's named threshold against a program nobody would give, so the measurements the
platform asks for are harder than the ones the program would need. That is the correctable
error here, and it is corrected in thresholds, not in statuses.

## 6. A self-correction recorded

Two readings in this analysis were wrong before they were checked, and both are recorded rather
than quietly amended:

1. **CXCR4 mobilisation was proposed for L8 and is the wrong agent class.** It reduces the
   adherent fraction; report 069's condition is independent of that fraction. An earlier working
   figure put the required mobilisation at ×100, then at ×40.16 on exact solution — both
   irrelevant, because the parameter they move does not enter the decision.
2. **L10 was read as needing a third metabolic dependency the platform does not supply.** It
   needs the second one already priced, un-zeroed.

## 7. Reproducing this

```python
from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
from canine_onc.escape.escape_flux import state_kill_per_day
from canine_onc.escape.single_agent_pricing import (
    l3_per_agent_suppression,
    l8_protection_ceiling,
    l10_compensatory_requirement,
    the_same_substitution_decides_four_routes,
    what_the_combination_does_not_buy,
)

naive = {"chemo_resistant": False, "antigen_negative": False, "quiescent": False,
         "adherent": False, "plastic": False}
k = state_kill_per_day(EXTENDED_ARM_TABLE, naive, in_cns=False, momp_retention=0.50)

the_same_substitution_decides_four_routes(EXTENDED_ARM_TABLE)  # 4 of 8 routes, fold 2.6493
l3_per_agent_suppression(primary_fraction=1.0, comp_gain=10.0, agents=2)  # 0.9500 -> 0.7764
l8_protection_ceiling(0.270, horizon_days=408.0)  # blockade 0.5588
l8_protection_ceiling(k, horizon_days=408.0)      # blockade 0.2047
l10_compensatory_requirement(plasticity=0.99)     # min s 0.142945
what_the_combination_does_not_buy()                # ledger_effect: none
```

## 8. Limitations

- Independent suppressors are composed multiplicatively on residual flux — Bliss independence
  stated on a fraction. Verdinexor and prednisolone converge on nuclear p65, so the true
  composition is **weaker** than the product and 0.7764 is optimistic.
- Every per-agent fractional suppression, protection depth and compensatory inhibition named
  here is unmeasured in dogs. This report lowers thresholds for named experiments; it supplies
  no measurement.
- L8's clearance times use the single-exponential closed form at `N0 = 1e11` presenting cells,
  which ignores the retention attenuation report 082 priced separately.
- The 0.7153/day combination figure inherits report 084's full-dose simultaneity assumption:
  nine arms are summed as if all were delivered at full dose at once.
