# 089 — L5 rests on three arms, and L7's artifact was the pricing

**Status:** computationally_predicted (re-pricing of existing assumptions; no new measurement)
**Ledger effect:** none. Lymphoma stands at 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE.
**Date:** 2026-12-18
**Module:** `src/canine_onc/escape/l5_l7_combination_pricing.py`

## 1. The two routes nothing had examined

Reports 085–088 worked L3, L4, L6, L8 and L10. L5 and L7 had not been touched. Both are instances
of the same single-agent pricing defect, and each yields a different kind of finding — one a
factual error in a route's own text, the other a reversal of a recorded conclusion.

## 2. L5 — the route's text is wrong about its arm count

`_decide_l5`'s `candidate_mechanism` states that *"the route currently rests on one arm, so a
tolerability failure on the nitrosourea takes the whole route with it"*, and its mechanism field
that *"every other arm priced here is division-gated"*. Against the route's own requirement of
`kp ≥ 0.0284/day`, the arm table contradicts both:

| arm | kill | `q_ret` | quiescent kill | antigen-dep | clears alone |
|---|---|---|---|---|---|
| tandem CD19/CD20 effector | 0.1410 | **1.00** | **0.1410** | yes | yes |
| caninized anti-CD20 mAb | 0.0990 | **1.00** | **0.0990** | yes | yes |
| nitrosourea | 0.1500 | 0.30 | 0.0450 | no | yes |
| verdinexor (XPO1) | 0.2700 | 0.10 | 0.0270 | no | no |
| prednisolone | 0.1000 | 0.20 | 0.0200 | no | no |
| rabacfosadine | 0.1500 | 0.00 | 0.0000 | no | no |

Three arms clear individually, not one. The two immune arms carry `quiescent_retention = 1.00`
with the table's own justification *"ADCC/CDC do not require division"* — exactly the property L5
needs — and deliver **3.1×** and **2.2×** the priced nitrosourea's quiescent kill. Rabacfosadine
is the genuinely division-gated arm, at 0.0000.

**But correcting the count makes L5's position worse, not better**, because both rescuing arms are
antigen-dependent and the priced nitrosourea is chemo-resistance-dependent:

| state (momp 0.50) | kill | vs bar | clears bar | clears persister req. |
|---|---|---|---|---|
| quiescent only | 0.3021/day | 3.36× | yes | yes |
| quiescent + antigen-negative | 0.0621/day | 0.69× | no | yes |
| quiescent + antigen-negative + chemo-resistant | **0.0101/day** | **0.11×** | no | **no** |

In the triple state the route delivers a ninth of the bar and fails even the modest 0.0284/day
requirement. L5 is priced against a single trait while its residual is a triple conjunction — the
same shape report 086 found in L4.

**Its open site is renamed, not closed**: not *"no second persister-directed mechanism"* (there
are two, both better retained than the priced one) but *"no persister-directed mechanism that is
also antigen-independent **and** chemo-resistance-independent"*.

## 3. L7 — the artifact was the pricing, and the heterogeneity story inverts

`_decide_l7` requires the resistant subclone to retain `bar/k` of backbone sensitivity, with `k`
from `BACKBONE_SWEEP` — again topping out at one agent:

| pricing | required retained sensitivity |
|---|---|
| backbone top, 0.270/day (verdinexor alone) | 0.3333 |
| nine-arm combination, 0.6653/day (momp 0.50) | **0.1353** |
| nine-arm combination, 1.0651/day (momp 1.00) | 0.0845 |

**The point value report 056 called an artifact closes at the combination.** 056 argued that
holding retained sensitivity at a constant 0.30 gives `0.30 × k < bar` across the whole backbone
range, so the closeable stratum is empty, and that the emptiness was an artifact of the
point-value *form*. At the combination the constant needs no rescuing:

- `0.30 × 0.270 = 0.0810/day` — just under a 0.090 bar. Hence 056's "artifact".
- `0.30 × 0.6653 = 0.1996/day` — **2.22× the bar.**

The stratum was empty because 0.30 was multiplied by a single agent, not because it was a point
value. Nothing about the distribution was needed to rescue it.

And the stratum moves from a minority tail to a majority:

| κ (homogeneous → heterogeneous) | backbone sweep | combination 0.6653 | combination 1.0651 |
|---|---|---|---|
| 200.0 | 0.0070 | **1.0000** | 1.0000 |
| 20.0 | 0.0592 | 0.9630 | 0.9966 |
| 5.0 | 0.1316 | 0.7826 | 0.8833 |
| 1.0 | 0.2213 | 0.5241 | 0.5883 |

**The sign of the heterogeneity effect inverts.** Under single-agent pricing spread *helped* —
0.0070 rising to 0.2213 — because only an upper tail could reach the bar. Under combination
pricing spread *hurts* — 1.0000 falling to 0.5241 — because the requirement now sits below the
mean and only a lower tail can miss it. Report 056's framing, that allowing the quantity to vary
is what creates the stratum, is specific to single-agent pricing and **reverses** under the
combination. That is a correction to a recorded conclusion, not a refinement of it.

## 4. Why neither route is promoted

**L7 stays PARTIAL.** Closure needs every dog to clear — a stratum of exactly 1.0000. That holds
at κ = 200 and fails at 20, 5 and 1, and κ is unmeasured because the route's own citation
(PMID 38961691) reports associations rather than a distribution. A stratum of 0.9630 leaves 3.7%
of dogs uncovered, which is PARTIAL by `ClosureStatus`'s definition. The improvement is large and
real, and it is not a closure.

**L5 stays PARTIAL** with a more precisely named open site, per §2.

This report computes and reports; it does **not** re-price either decider. Changing
`BACKBONE_SWEEP` in `_decide_l7` would move a recorded status, and that belongs in a reported
finding rather than a silent edit — the same discipline reports 085–088 followed.

## 5. Reproducing this

```python
from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
from canine_onc.escape.l5_l7_combination_pricing import (
    heterogeneity_helps_only_under_single_agent_pricing,
    l5_arms_clearing_the_persister_requirement,
    l5_binding_state_is_a_triple_conjunction,
    the_point_value_closes_under_combination_pricing,
)

l5_arms_clearing_the_persister_requirement(EXTENDED_ARM_TABLE)   # 3, not 1
l5_binding_state_is_a_triple_conjunction(EXTENDED_ARM_TABLE)      # 0.11x at the triple state
the_point_value_closes_under_combination_pricing(EXTENDED_ARM_TABLE)  # 2.22x
heterogeneity_helps_only_under_single_agent_pricing(EXTENDED_ARM_TABLE)  # the_sign_inverts: True
```

## 6. Limitations

- **Nothing here is newly measured.** This re-prices existing assumptions against the program the
  platform already models.
- L5's quiescent retentions are transfers: report 040's 0.10–0.50 class bracket for the
  nitrosourea, and the 1.00 for ADCC/CDC is a **mechanistic claim, not a canine measurement**.
- L7's mean retained sensitivity (0.30) is the ledger's own assumed value, held fixed exactly as
  report 056 held it so the comparison isolates the pricing rather than the central estimate. Both
  it and the spread are unmeasured in dogs.
- The 0.6653/day combination inherits report 084's full-dose simultaneity assumption: nine arms
  summed Bliss-independently as if all were delivered at full dose at once. If real protocols
  cannot deliver that, L7's requirement sits between 0.1353 and 0.3333 rather than at 0.1353.
- κ is swept over report 056's own four values; no distribution for it exists.
