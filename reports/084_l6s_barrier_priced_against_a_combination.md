# 084 — L6's barrier side, priced against a combination

**Status:** computationally_predicted. **Ledger effect: none** — 3 CLOSED / 6 PARTIAL / 1 OPEN →
NOT DURABLE. L6 stays PARTIAL, but **its open site moves**, and three of report 068's findings
stop being load-bearing.

---

## 0. Why L6, and why now

Report 083 established that every route verdict is exact in its swept parameter. That makes the
threshold worth **bisecting** rather than sampling, and bisecting all eight put L6 last by a
wide margin:

| route | closing margin (decades of its range) |
|---|---|
| L10 | 1.929 of 1.996 |
| L3 | 1.897 of 2.000 |
| L8 | 1.806 of 1.996 |
| L4 | 1.000 of 1.279 |
| L7 | 0.455 of 1.279 |
| L5 | 0.422 of 0.699 |
| **L6** | **0.079 of 0.477** |

L6's threshold is **0.225/day of systemic kill** inside a sweep running only to 0.270/day. It is
the narrowest margin in the ledger, so it is where a combination has the most to buy.

## 1. An inconsistency the bisection exposed

`cns_kinetics.BACKBONE_KILL_SWEEP` documents itself as *"the designed program's systemic-kill
sweep"* and runs **(0.090, 0.270)** — the growth bar at one end and the best **single** agent
(verdinexor, 0.2700/day) at the other. It prices no combination at all. The flux model used
throughout reports 072–082 sums the same designed program Bliss-independently and gets
**0.7153/day** at `momp_retention = 0.50` — **2.649×** the sweep's top (3.945× at
`momp_retention = 1.00`).

Two modules price the same quantity an order of magnitude apart. **Neither figure is adopted
here**, because each is wrong in a different direction: the sweep prices one agent where L6's
mechanism names two, and the flux sum assumes nine simultaneous full doses that no protocol
delivers — report 082's deliverability objection, applied to simultaneity instead of duration.
So this report prices the question at the dose L6's own mechanism names.

## 2. At its own named dose, L6's barrier does not close

The mechanism is a lipophilic nitrosourea given **with** prednisolone:

```
0.1500 + 0.1000 = 0.2500/day   →   required phi = bar/k = 0.3600
derived phi bracket (report 068) = (0.19384, 0.99426)
fraction of the bracket meeting it = 79.24%     → PARAMETER_SENSITIVE
```

Close to report 068's independently computed 76.787%, by a different route. **The route's own
named dose leaves the pessimistic fifth of the bracket open.**

## 3. Three arms retire the penetration question entirely

The *whole* derived bracket closes once systemic kill reaches `bar/phi_lo` = **0.4643/day**.
The minimal subsets of the nine priced arms reaching that have **three** members — **15 of them
do**, e.g. verdinexor + rabacfosadine + nitrosourea at 0.5700/day. Above that threshold no
penetration assumption is load-bearing at all.

## 4. And the barrier already clears without the unpriced quantity

The strongest finding needs no `phi` derivation whatever. Summing each arm's kill against its
**own** priced CNS access:

| arm set | CNS-delivered | × bar |
|---|---|---|
| all nine priced arms | 0.3333/day | **3.70×** |
| **excluding both φ-dependent arms** | **0.2033/day** | **2.26×** |
| chemo-resistance-independent carriers only (4 arms) | 0.1763/day | 1.96× |

The tandem CD19/CD20 effector (access 1.00), the oncolytic virus (1.00, measured intracranially,
PMID 36600663) and radiation (1.00, physically unavoidable) each carry an access of their own.
Drop the nitrosourea and prednisolone — the two arms whose access rests on the unpriced `phi` —
and the compartment still receives **2.26× the bar**.

**So three of report 068's four findings stop being load-bearing on L6's verdict:**

1. the hardcoded `phi = 0.40` (the wiring defect);
2. the single 0.225/day pivot (the point artifact);
3. the derivation's inability to price the glucocorticoid (the structural defect).

None of them can change a verdict that holds without `phi` at all. That is a better outcome than
wiring the bracket in would have been: the quantity is not corrected, it is **removed from the
critical path**.

## 5. Why the route still does not close

**Arithmetic was never L6's reason for being PARTIAL.** The decision records it plainly: n=2
censored case reports cannot establish a population closure, and the countervailing canine data
is real — lomustine added *at* CNS progression did not rescue (PMID 41495378), and systemic
lomustine in resistant lymphoma gave 11/43 durable responses at a median of 86 days
(PMID 10499719). A combination that settles the barrier supplies no population closure.

And the arms carrying the φ-independent 0.2033/day are **precisely report 082's four carriers** —
a trial-stage tandem effector whose engraftment decays at 0.75 per dose over ≤26 doses, an
oncolytic measured in a different disease, and a radiation bracket floor that rests on a
ceiling. The compartment is reached by exactly the arms that cannot be sustained.

> **What changes is which site is open.** It was *the barrier* — does anything reach the CNS at
> the bar? It is now *the population evidence, and the deliverability of the arms that reach the
> compartment*. That is a narrower and better-named gap, and it is the same gap report 082 ended
> on, which is itself a consistency check: two independent lines arrived at the same residual.

## 6. Limitations

Bliss-independent summation matches `escape_flux.state_kill_per_day`, which every result in
reports 072–082 uses, so no new liberty is imported — but it inherits that model's assumption
that each arm is delivered at the full dose its own study used, which a real multi-agent protocol
would dose-reduce, and §1 is explicit that this is why the flux figure is not adopted either.
Each arm's `cns_access` is itself a priced quantity: 1.00 for the oncolytic rests on a measured
intracranial rate transferred across disease, and 1.00 for the tandem effector is a design claim
about a trial-stage product, not a measurement in dogs. The 0.60 carried for the nitrosourea is
the φ-dependent figure §4 exists to exclude. The derived φ bracket is `cns_kinetics`', unchanged.

## 7. Reproducing this

```python
from canine_onc.escape import (
    EXTENDED_ARM_TABLE, named_mechanism_requirement, minimal_subsets_reaching,
    cns_delivered_rate, PHI_DEPENDENT_ARMS, PHI_RETIRING_KILL_PER_DAY,
)
named_mechanism_requirement(EXTENDED_ARM_TABLE)["fraction_of_bracket_meeting_it"]  # 0.7924
minimal_subsets_reaching(EXTENDED_ARM_TABLE, PHI_RETIRING_KILL_PER_DAY)["minimal_size"]  # 3
cns_delivered_rate(EXTENDED_ARM_TABLE, exclude=PHI_DEPENDENT_ARMS)["multiple_of_bar"]  # 2.26
```
