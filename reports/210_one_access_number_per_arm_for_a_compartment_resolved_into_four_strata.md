# Report 210 — One access number per arm, for a compartment resolved into four strata

**Claim level: computationally_predicted.** Derived from quantities the package already owns.
This report measures nothing and closes nothing. **L6 remains PARTIAL and the programme verdict
remains NOT DURABLE.**

## What was asked

Reports 120, 126, 133, 159, 180, 205 and 208 each located L6's obstruction in a *stratum*: the
least accessible sub-population sets the requirement, and the minimum region governs, never a
mean. Report 208 then found where the contradiction actually lived — between a structured
boolean field and a deciding predicate — which is why five reports of prose had never failed a
test.

This report asks the same question one level down, of the quantity every L6 arm is priced with.
`program_simulation.ARM_TABLE` gives each arm a single `cns_access` scalar.
`l6_site_resolution.L6_SUBCOMPARTMENTS` resolves the compartment that scalar names into **four
strata**, each with its own transport booleans. Nothing in the package had checked whether the
two agree.

## Result 1 — the clearance is an aggregate, and 47.28% of it is inexpressible where it binds

`l6_combination_pivot.cns_delivered_rate` sums `kill_per_day * cns_access` over arms and returns
`clears_the_bar`. Over the seven-arm table:

| arm | kill/day | cns_access | compartment delivered | binding stratum |
|---|---|---|---|---|
| rabacfosadine | 0.150 | 0.050 | 0.007500 | 0.000000 |
| verdinexor (XPO1) | 0.270 | 0.050 | 0.013500 | 0.000000 |
| nitrosourea | 0.150 | 0.600 | 0.090000 | 0.000000 |
| prednisolone | 0.100 | 0.400 | 0.040000 | 0.000000 |
| caninized anti-CD20 mAb | 0.099 | 0.002 | 0.000198 | 0.000000 |
| **tandem CD19/CD20 effector** | 0.141 | **1.000** | **0.141000** | **not representable** |
| L-asparaginase + CB-839 | 0.120 | 0.050 | 0.006000 | 0.000000 |
| **total** | | | **0.298198** | **0.000000 representable** |

The aggregate is **3.3133× the 0.090/day bar** — a comfortable clearance. Resolved against the
stratum table it is not a clearance at all. Six arms reach the compartment by partition from
blood, and the binding stratum (peripheral nerve, report 132's enumeration) carries
`reached_systemically=False`; those six deliver a **priced 0.000000/day** there. The seventh
carries `cns_access=1.000` with the comment "a trafficking effector reaches the compartment
(sanctuary)", and cellular trafficking is **neither** of the table's two transport columns — so
its reach there is not zero but **not representable**. That arm carries **47.28%** of the
aggregate.

`ArmAccess.__post_init__` refuses to store a number in the unrepresentable slot. The distinction
is the point: a zero is a priced refusal, a `None` is a quantity the ledger cannot state.
Collapsing the second into the first understates the arm; collapsing it into its compartment
scalar overstates it.

## Result 2 — the averaging audit could not have caught this

`l6_regional_minimum.regional_averaging_audit` returns
`no_closure_predicate_averages_penetration = True`, and that is true of what it scans. It is a
**name-based** detector: it matches assignment targets containing `mean`, `midpoint` or
`average` within two lines of `phi`, `penetration` or `permeab`. The aggregation found here is
bound to `delivered` and sits beside `cns_access`. It carries none of those tokens.

The audit's `True` is **not wrong; it is narrow**. This report does not withdraw it. Widening the
detector to find unnamed aggregations needs the interprocedural kind inference that reports 178,
193, 197, 198, 205, 207, 208 and 209 have each named and none has built — and naming it a ninth
time does not build it either. What this report adds is the first concrete instance a widened
detector would have to catch.

## Result 3 — in the binding stratum the combination is super-additive, and still mostly open

Asked of the stratum rather than the aggregate, the requirement is explicit: the trafficking arm
must engage a fraction `r` of the endoneurial compartment with

    0.141 * r + delta >= 0.099

where `delta` is egress across the blood–nerve barrier. Standing alone, **r\* = 0.702128**.
Crediting report 209's substituting detachment rate of 0.016142/day lowers it only to
**0.587645** — a sixth, not an order of magnitude, the same concavity report 209 found.

| egress/day | required engagement |
|---|---|
| 0.000000 | 0.702128 |
| 0.000010 | 0.702057 |
| 0.000100 | 0.701418 |
| 0.001000 | 0.695035 |
| 0.010000 | 0.631206 |
| 0.016142 (report 209) | 0.587645 |
| 0.100000 | −0.007092 (free) |

Monte Carlo over both axes at once, 200,000 draws, log-uniform:

| | share of the swept space that closes |
|---|---|
| engagement alone | 0.0513 |
| egress alone | 0.0009 |
| union of the marginals | 0.0522 |
| **both together** | **0.0732** |
| **lift** | **1.40×** |

The two are **super-additive** — the first super-additivity in this programme, where report 209
found independence. The reason the two answers differ is structural and both are correct: report
209's three conjuncts are *separate* requirements and a draw must satisfy all three, which makes
near-threshold rescue impossible. Engagement and egress are two terms of **one** requirement, so
a draw short on either can be rescued by the other. The stratum-resolved question is the one
report 120's rule asks.

It is also the first combination result in this programme that *helps*. It leaves **92.68%** of
the swept space short, both axes are undeclared brackets, and the lift is on a space this module
chose.

## What is refused here

Spending report 209's 0.016142/day in this stratum would commit **report 209's own named
defect**. That rate is detachment from the pia-arachnoid in the leptomeningeal stratum; egress
across the blood–nerve barrier is a different quantity, in a different stratum, behind a
different barrier. Report 209 named this form — compartment-class transfer — and refused it. It
is refused here too, against report 209's own number. A rate that substitutes in one stratum does
not substitute in another because both are inside L6.

`r` has no canine bracket at all: report 203 refused the single paper bearing on it (a fold on a
baseline the paper never states as a fraction). `sweep_nerve_engagement()` returns
**PARAMETER_SENSITIVE at 0.0534** over a range this module chose, and says so in all four of its
contingencies.

## A defect this report committed and the detector caught

The first draft declared a private `_GUARDED_BAR_PER_DAY = 0.099`.
`audit_dependent_quantities()` immediately reported it as a **sixth** constant holding 0.099
across five modules — a fresh instance of the defect class reports 178, 190 and 207 each
recorded, introduced in the very report that complains about unowned quantities. The literal was
removed and the value is now imported from `l6_intrathecal_arm`, where the L6 modules that need
it already take it from. The 0.099 duplicate group is back to its pre-existing size.

Two tautological assertions in this report's own tests were caught the same way, by `ruff`
(SIM222) rather than by review.

## Limits

Nine, enumerated in `what_the_access_resolution_does_not_establish()`. The load-bearing ones:

1. It does not close L6; the route keeps all three unmet conjuncts.
2. It does not establish that the trafficking arm reaches the nerve **at all** — "not
   representable" is weaker than "reaches", and is not evidence the quantity is favourable.
3. It does not repair `ARM_TABLE`. Resolving `cns_access` per stratum would change every
   arm-pricing predicate in the package and is a larger act than one report.
4. It does not widen `regional_averaging_audit`.
5. The super-additivity is a property of an additive requirement, not evidence of
   pharmacological synergy in a dog.

## Verdict

`program_closure_summary()` reads **closed = 9, partial = ('L6',), open = (), verdict NOT
DURABLE**, unchanged. `route_moved` is `False`.
