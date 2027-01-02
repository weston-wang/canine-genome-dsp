# 181 — The finite course was an eradication

**Status:** computationally_predicted (CP-157). **Route L6 remains PARTIAL. The
programme verdict remains NOT DURABLE.** Nothing here is wired or narrowed.

## Why this report exists

Report 180 observed that L6's only canine evidence on the modelled regimen is a
**finite course** — four nimustine infusions, then no chemotherapy for years — while
the programme prices L6 as a continuous rate. It named the gap and did not price
it. This report prices it.

## The deduction, and it is canine on both sides

A single surviving lymphoma cell growing at the programme's own bar reaches lethal
burden in `ln(burden)/0.090` days: **215 days** at the floor of
`LETHAL_BURDEN_SWEEP`, **240 days** at its top. Both dogs went much longer than that
**off all therapy** — roughly **2430** and **1100** days after their last infusion,
with no CNS relapse (PMID 37756055).

So either the compartment was cleared, or it was not cleared and the compartment
grows far more slowly than the bar. **The second branch is refused by the
repository's other canine source.**

For the 18-dog cohort to die at a median of 171 days from the pinned depth of
1.5048 logs, compartment growth must be at least
`ln(10) × 1.5048 / 171 = 0.020263/day` (22.5% of the bar). Below that the
inversion `k = growth − ln(10)·depth/median` returns a **negative** kill — therapy
adding cells — which no reading of that cohort supports.

| corner | residual cell needs growth ≤ | cohort needs ≥ | compatible? |
|---|---|---|---|
| Case 1, burden 2.5e8 | 0.007958/day (8.8% of bar) | 0.020263/day | **no** |
| Case 1, burden 2.5e9 | 0.008905/day (9.9%) | 0.020263/day | **no** |
| Case 2, burden 2.5e8 | 0.017579/day (19.5%) | 0.020263/day | **no** |
| Case 2, burden 2.5e9 | 0.019672/day (21.9%) | 0.020263/day | **no** |

**Four corners of four.** The two canine observations cannot both hold unless the
burden was driven below one cell.

This is the first step in this chain that rests on two canine datasets and **no
cross-species transfer**. It is also a *count* claim — below one cell — which is the
form report 039's criterion takes and the shape report 034 permits.

## Can the programme's own pricing produce it?

Only in the lower part of its own swept range, which is why this is a narrowing and
not a closure.

The two priced arms give a compartment kill of `0.150×0.60 + 0.100×0.40 =
0.130/day`, a net `+0.040/day` against the bar, so the observed course spans deliver
**+2.293 logs** (132 days) and **+1.807 logs** (104 days).

The depth required depends on the CNS burden at presentation, which
`reversible_antigen_loss` models as a *share* of the presenting burden and sweeps
over three decades: `FLUX_SWEEP_RANGES["cns_seeding_fraction"] = (1e-6, 1e-3)`.
Across that sweep the requirement runs from 0.89 to 4.89 logs.

| course | lethal burden | eradicates iff seeding share ≤ | inside the sweep? |
|---|---|---|---|
| 132 d | 2.5e8 | 2.51e-05 | yes |
| 132 d | 2.5e9 | 2.51e-06 | yes |
| 104 d | 2.5e8 | 8.20e-06 | yes |
| 104 d | 2.5e9 | **8.20e-07** | **no — below the sweep floor** |

So the two dogs put a **one-sided constraint on a parameter the programme currently
sweeps blindly**, and at the least favourable corner the programme cannot reproduce
the outcome anywhere in its own range. Report 120's rule gives the requirement to
that corner. Report 150's rule is satisfied: this test **can** refuse, and across
the upper two decades of the sweep it does.

I want to be exact about the direction here. The eradication itself is forced by
canine data. Whether the *programme's priced arms* are what achieved it is a
separate and weaker question, and the answer is "only at low seeding". Those two
should not be run together.

## What two dogs license about a population

Two eradications in two attempts. Under a uniform prior the posterior is
**Beta(3, 1)**, mean 0.75, whose 5th percentile is `0.05^(1/3) = 0.368`. The
licensed statement is:

> **At least 36.8% of dogs are eradicated by this regimen, at 95% credibility.**

A lower bound from a uniform prior, not a measured response rate.

**A stratum is not a population.** Report 120's rule — the least accessible
sub-population sets the requirement — leaves up to 63% of dogs unaccounted for, so
L6 stays PARTIAL. The claim is graded `MEASURED` with `scope="stratum"` and
`scope_fraction=0.3684`, which is the machinery the repository already has for
exactly this.

What changed is the **character** of the gap. L6's requirement was recorded as
needing "a prospective series reporting the censored fraction" because no
barrier-independent arm had a canine rate. It now has a canine mechanism with the
censored shape report 034 demands, a quantified lower bound on its stratum, and a
single swept parameter — the CNS seeding share — carrying the remaining sensitivity.
That is a better-posed open question than the one this chain started with, and it is
still open.

## Limitations

`what_the_finite_course_does_not_establish()` returns six items. The two that bear
hardest: the pinned depth and the lethal-burden sweep were both set for **systemic**
lymphoma and neither is a canine CNS measurement; and the continuous-rate
approximation stands in for pulsed alkylator kinetics throughout, which report 180
flagged and this report inherits rather than fixes. A schedule-resolved model could
move the reproduction check in either direction.

`FLUX_SWEEP_RANGES` is **not** narrowed in code.

## Sources

According to PubMed:

- Mizutani Y, Inoue Y, Goda Y, Mizutani S, Asanuma T, Miura N, Hidaka Y, Sato R,
  Satoh H. *Successful Treatment of Central Nervous System Lymphoma with
  Combination Therapy of Nimustine and Prednisolone in Two Dogs.* Vet Sci. 2023 Aug
  22;10(9):533. PMID 37756055.
  DOI: [10.3390/vetsci10090533](https://doi.org/10.3390/vetsci10090533)
