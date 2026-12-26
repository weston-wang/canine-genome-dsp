# Report 210 — One access number per arm, for a compartment resolved into four strata

> **REPAIR BUILT by report 219.** The per-stratum `cns_access` this report named as owed is
> built in `l6_access_is_mode_resolved`, with the two further axes reports 216 and 217 showed
> it needs: a **direction** (the canine blood–nerve barrier is measured asymmetric) and a
> **transport mode** (a solute partitions, a leukocyte transmigrates across intact junctions).
> Sixteen cells. The repair's finding is that this report's
> `INEXPRESSIBLE_SHARE_OF_THE_AGGREGATE` understated the problem: the binding stratum's boolean
> is not merely unable to express the trafficking arm's reach, it reports an **unpriced route as
> a measured nil**. This report's `REQUIRED_NERVE_ENGAGEMENT` (0.702128) remains correct for its
> own question — a single arm acting alone — and is not the governing figure (report 218).

> **NARROWED by report 215.** This report's
> `the_endoneurium_is_not_reached_by_trafficking_evidence` refuted the inference from the
> TUMOUR's presence in canine nerve, on the ground that the documented pathomechanism is
> perineural and circumdural contiguous spread (PMID 32468322). That refutation stands
> entirely. It is about the tumour's route and leaves an immune cell's untested: report 215
> reaches that premise and finds macrophages and B and T lymphocytes measured inside canine
> endoneurium, nerve roots and ganglia, phenotyped by immunostaining, with intra-fibre targets
> (PMID 27743643, PMID 12102209, PMID 12243475). The route is INFLAMMATION-CONDITIONAL, no
> series supplies an engagement fraction against this report's 0.702128 requirement, and
> conjoined with report 147 the requirement gets HARDER, not softer: an induced opening is a
> precondition for the trafficking arm rather than an enhancement of it. `binding_stratum_served`
> stays UNMET.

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

## Result 4 — the defect unseats no closure, and the structural reason

An audit finding is only as interesting as its blast radius. If a **closed** route rested on a
compartment-aggregate access, result 1 would have *opened* it and the verdict would have got
worse. `the_defect_is_confined_to_l6()` checks, over-broadly on purpose: it asks whether each
non-L6 route decider references `cns_access` at all, or names any of the nine non-L6 modules that
do.

All nine deciders found. **None references the attribute; none names a tainted module.** The nine
closures are robust to result 1.

The reason is structural, not luck: **L6 is the only route whose closure predicate crosses a
compartment boundary.** L1–L5 and L7–L10 are decided in the systemic compartment, where access is
1.0 by definition and there is no stratum for a scalar to average over. The defect needs a barrier
to hide behind, and only the sanctuary route has one.

## Result 5 — a hypothesis this report tested and the literature refuted

The tempting move, and the one this report set out to make, was that the package's own canine
necropsy evidence settles the trafficking column **by entailment**: lymphoma cells are inside the
canine endoneurium (PMID 27511313 at 16 of 37 dogs; PMID 40702997 intraneural and
intra-ganglionic; PMID 21900543 femoral nerve), those cells are lymphocytes, and a lymphocyte
inside the endoneurium got there. On that reading the third transport column is canine-**measured**
rather than unrepresentable, and `binding_stratum_served` becomes met.

**It is refuted, twice over.**

According to PubMed, PMID 32468322 ([DOI](https://doi.org/10.1007/s00701-020-04417-3), Murthy,
Amrami & Spinner, *Acta Neurochir* 2020) reviewed 22 tumefactive neurolymphomatosis cases and found
bilateral disease in 8 — **every one of them by perineural spread along a dominant nerve toward the
spinal canal and circumdural extension to the contralateral nerve.** That is contiguous spread
along and around existing sheaths. A cell that travels the perineurium from the spinal canal never
crosses the blood–nerve barrier, so its arrival measures no trafficking rate. (Human cohort,
direction-only, and used here solely to *refuse* an inference, never to license one.)

And `l6_site_resolution` already owned the correct reading.
`THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART` records that the proximal root is
CSF-facing while the distal endoneurium is sealed, that PMID 30129396 found nerve bundles
infiltrated "in various organs" which no intrathecal route reaches at all, and that under report
120's rule the sealed part sets the requirement — "crediting the CSF-facing part would be exactly
the averaging report 129 was retracted for."

Even had the route held, it would have settled **existence, not magnitude**: the requirement is an
engagement *fraction*, and a demonstrated route supplies no fraction. Carrying the malignant
clone's trafficking over to a therapeutic effector would additionally be a transfer between **cell
classes** — a seventh transfer class — which is not committed here because the premise fails first.

Recorded because AGENTS.md makes negative results first-class, and so the next report does not
spend itself making the same move.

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
