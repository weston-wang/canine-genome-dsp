# Report 141 — The combination priced, and an omission in report 134's own arithmetic

**Status:** computationally_predicted (negative result + correction). **Route unchanged: L6 PARTIAL.**
Programme verdict: **NOT DURABLE.**
**Module:** `canine_onc.escape.l6_cycle_conjunction`
**Corrects:** report 134's course arithmetic (omitted interval regrowth, in the unsafe direction).

## The combination the sequence never priced

Reports 134–140 priced L6 arms **one at a time**. The standing instruction is to close routes by
*combination*, and this session's own findings opened one:

- **report 138** — the photodynamic class **escapes the dose-budget cap**; selectivity is a
  pharmacological retention ratio, not an integral dose, so the cycle count is not capped.
- **report 137** — the marked fraction is a **floor** near 0.4922, not a ceiling at 0.50. Report 135
  had the inference inverted.
- **report 133** — a **resident** nerve-compartment effector rate of 0.3304–1.0477/day, already over
  the bar at its floor, with no modifier required.

Put together these invite an obvious conclusion: if marking is ≥0.49 per cycle and the cycle count
is unbounded, completeness follows by repetition and the resident effector supplies the rate. A
first pass says 32 cycles leave no cell unmarked, which looks comfortable.

**That conclusion is wrong.**

## Marking is not killing, and the interval is not free

The first pass conflates two steps. A marked cell is *cleared at a finite rate*, and the population
*grows throughout*. The correct per-cycle operator over interval `dt` is

```
N → N · [ (1 − p) + p·exp(−r·dt) ] · exp(g·dt)
```

— the bracket being survival of one cycle's marking and clearance, the exponential being what the
tumour puts back.

| interval | multiplier @ r_lo | cycles | days | multiplier @ r_hi | cycles | days |
|---|---|---|---|---|---|---|
| 1.0 d | 0.9426 | 367 | 367 | 0.7445 | 74 | 74 |
| 3.5 d | 0.9080 | 225 | 788 | 0.7131 | **64** | **224** |
| **7.0 d** | **1.0449** | **never** | — | 0.9541 | 461 | 3227 |
| 14.0 d | 1.8072 | never | — | 1.7902 | never | — |

**At the weekly interval canine evidence actually demonstrates, the multiplier is 1.0449 — above
one. The burden grows under the combination.** Repetition cannot fix a multiplier above one,
however many times it is applied.

The combination shrinks only at intervals below **6.2 days** (floor effector rate) or **7.5 days**
(ceiling). Even then the cost is **64–367 cycles over 224–367 days**, against the **four** weekly
treatments the canine focused-ultrasound series demonstrated (PMID 28912896) and the unspecified
handful in the canine photodynamic series.

And the requirement lands back in the blind spot: the minimum marking fraction that merely *holds
the burden level* weekly is **0.5188** — above report 137's floor of 0.4922 and **inside report
137's censored region**, where no value of the published statistic decides the question. The
combination analysis rediscovers that obstruction independently, from a different direction.

`sweep_marking_fraction_at_the_canine_schedule()` → **PARAMETER_SENSITIVE, 0.3931** closed.

## An omission in report 134, running towards closure

`l6_target_marking_term.unmarked_fraction_after_course(p, n)` computes `(1 − p)ⁿ`, and
`required_per_fraction_marking_probability` inverts it. **Both omit interval regrowth entirely.**
That holds only while a course is short against the doubling time, and over the 25 fractions report
134 priced it does not.

Including the growth bar over a 25-day course:

| | required per-fraction marking probability |
|---|---|
| without regrowth (report 134) | **0.5792** |
| with regrowth | **0.6154** |

Report 134 **understated its own requirement by 0.0362**. The direction is what matters: **the
omission made closure look easier**. An error running towards the conclusion being sought is the
one that must be found — and it was found by pricing the combination, not by re-reading the module.

## This is not a closure, and the direction of every term says so

Everything here moves the verdict **away** from closure: the combination grows the burden at the
schedule canine evidence supports; the cycle counts it would need are undemonstrated by an order of
magnitude; the marking fraction it would need is unidentifiable; and a prior report's arithmetic was
optimistic. **L6 stays PARTIAL. The programme stays NOT DURABLE.**

## A note on what makes this result trustworthy

The independence assumption — that marking is uncorrelated between cycles — is **conservative in
the direction that matters for a refusal**. Correlated marking, the same cells marked each time,
would make the result worse, never better. That is the opposite of report 135's error, where a
conservative-for-closure assumption was used to support a refusal. Here the assumption's safety
direction matches the use.

## Falsifiers

- If a marking modality achieves a per-cycle fraction above 0.5188 *and* that fraction is
  identifiable from a reported statistic, the weekly schedule shrinks the burden and this refusal
  fails.
- If a resident effector rate above the report 133 ceiling is measured, the interval threshold
  moves past 7.5 days and weekly becomes viable.
- If 64 or more treatment cycles are demonstrated tolerable in dogs for either modality, the cost
  objection fails and only the identifiability obstruction remains.
