# Report 222 — L6's two priced conjuncts are one inequality at two estimators, and only one is admissible

**Status:** computationally_predicted. **Route:** L6 (sanctuary), canine lymphoma.
**Act:** the adjudication reports 205 and 208 each diagnosed and declined — performed, on a fact
neither of them had. `magnitude` is **MET**. **L6 is not closed.**
**Verdict movement:** none. The programme is **NOT DURABLE**.

```
L6 conjuncts   barrier True | magnitude True | binding_stratum_served False
L6 status      PARTIAL        sweep ROBUSTLY_CLOSED at 1.0
closed   L1 L2 L3 L4 L5 L7 L8 L9 L10
partial  L6     open ()     NOT DURABLE     conjunction_holds False
```

---

## 1. The two predicates are the same inequality

`barrier` asks `φ ≥ bar/rate`. `magnitude` asks `rate·φ ≥ bar`, written as a shortfall from the
cohort's reading. Multiply the first through by `rate` and they are identical — computed on both
sides, **both reduce to φ ≥ 0.66**, equal to machine precision. They are not two requirements that
happen to concern one quantity. They are **one requirement written twice**, differing only in
which estimator supplies the delivered rate:

| | estimator | delivered rate | source |
|---|---|---|---|
| forward | arm rate × measured penetration | **0.133784/day** (penalised pessimistic end) | `ARM_TABLE` × report 220's PMID 810575 |
| backward | inversion of a cohort median | **0.069737/day** | PMID 30022475's 18-dog median |

The cohort rate plus the deficit `magnitude` asks for equals the guarded bar **by construction**
(0.069737 + 0.029263 = 0.099), so "meeting magnitude" and "reaching the guarded bar" are the same
event. The forward estimator reaches it at **1.3514×**, a surplus of 0.034784/day against the
0.029263/day asked.

## 2. Report 205's 31.9% was computed on an estimator report 221 retired

`l6_non_binding_sweep.the_two_estimators_disagree` publishes **0.3194888637697968**. That figure is
`0.150/day × corrected_phi_bracket()[0] = 0.613447`, and that bracket is a function of
`BRAIN_EQUILIBRATION_MINUTES` — documented in `cns_kinetics` as **ASSUMED**. Report 220 measured the
quantity and report 221 wired it into `_decide_l6`. This module **reproduces** 205's figure from its
inputs (so the staleness is checkable, not asserted) and recomputes it:

> **91.8%**, a ratio of **1.9184**. Nearly a factor of two, not a third.

`l6_non_binding_sweep` is therefore the **tenth consumer** of the retired bracket — and the first
found by following a conjunct rather than by grepping for the bracket, which is how the other nine
were found and why this one was missed.

## 3. The cohort cannot both refuse to refute the regimen and set its requirement

L6's own refutation test, read live:

> "…has a finite median but did **NOT** receive that regimen … so by report 179's finding the two
> regimens cannot adjudicate each other and this test does not fire."

And `magnitude`'s deficit is `guarded_bar − invert_median(that same cohort's median)`. **One cohort,
two uses, with opposite assumptions**: too unlike the regimen to refute it, like enough to price it.
Both cannot stand.

Which goes is **not a free choice**. Report 179's reasoning is load-bearing where the refutation
test stands — it is what keeps a finite median in a non-matching cohort from forcing L6 OPEN under
report 034's Result 1. The requirement is a duplicate by §1. **Dropping the duplicate costs no
evidence; dropping the falsifier would cost the route its only standing one.**

The defect lives between a `refutation_test` and a `ClosureConjunct` of the **same**
`RouteDecision` — one field pair over from report 208's structured-field-against-predicate defect,
and no detector in this package compares those two objects either.

## 4. The composition correction is not the lever — a negative result

Three of the eighteen dogs received nothing beyond prednisone (two untreated, one on prednisone
alone), so the cohort median is a **mixture statistic**, not the treated subset's median. Their
ranks are unreported. A log-normal is fitted to the published median and maximum — two statistics
fixing two parameters, leaving the third as a residual — and the three dogs are placed at the
shortest, at random, and at the longest ranks:

| placement | treated-only median | inverted rate | guarded deficit |
|---|---|---|---|
| shortest (favourable) | 232 d | 0.075068/day | **0.023932/day** |
| random (the check) | 171 d | 0.069762/day | **0.029238/day** |
| longest (adverse) | 125 d | 0.062263/day | **0.036737/day** |

**Every corner still shows a deficit.** The adverse corner *widens* it by 26%. No reading of the
cohort's composition meets this conjunct — only choosing between the estimators does. The mixture
defect report 205 named is real and **was not what was holding the conjunct**.

The random placement reproducing the live figure to better than a part in five hundred is the
simulation's own check: a random subset's median is an unbiased reading of the same distribution,
so recovering the whole-cohort figure is what licenses reading the other two corners as the bias
they are.

The fit's leftover statistic is a second result. The expected minimum of eighteen draws is **15.06
days** against a published minimum of **1 day** — a 15-fold misfit. The one-day survival is not a
draw from any log-normal consistent with this cohort's median and maximum. That supports placing
*at least one* untreated animal at the shortest rank; it supports one of three, not three of three,
so the adverse corner is reported at equal standing.

## 5. The inversion refuses a member of its own cohort

`CompartmentInversion.__post_init__` refuses any inverted rate outside `(0, bar)`, which makes
survivals below `ln10·depth/bar` — **38.5 days** — structurally inadmissible. The published range
begins at **1 day**, and `invert_median` on it raises. The estimator can be applied to this
cohort's median while refusing at least one of its members. That is a weak basis for a
**requirement** even where it is a fair basis for a description; the median itself, at 171 days, is
well clear of the floor and is not in question.

## 6. What licenses an act two reports declined

Reports 205 and 208 both diagnosed the pairing and declined, on the ground that neither estimator
is wrong for its own question. That reason held. **The new fact is report 220's measurement:**

| | when 205 and 208 declined | now |
|---|---|---|
| forward estimator, pessimistic end | 0.092017/day | **0.133784/day** |
| clears the guarded bar (0.099)? | **No** | **Yes** |

Merging then would have discarded a reading and left the conjunct unmet anyway — a cost with no
benefit. The merge now has a consequence, and the estimator that governs rests on a measurement
rather than on an assumed span. **Nothing is relaxed:** the inequality, the bar, `MARGIN_GUARD`,
report 208's scope restriction and the refutation test are all unchanged. A duplicate is removed.

**Scope safety, declared as the weaker thing it is.** Merging into `barrier` must not smuggle the
binding peripheral-nerve stratum into a met conjunct. PMID 30022475 enrolled **central** nervous
system lymphoma — its title, its MeSH term (*Central Nervous System Neoplasms*) and its CSF-anchored
diagnosis — while L6's binding sub-compartment is peripheral nerve (neurolymphomatosis), which is by
definition not central. **The paper reports no anatomic site distribution**, so this rests on an
*inclusion criterion*, not a reported breakdown. Mixed central-and-peripheral dogs, and proximal
nerve roots inside the dural sac, are not excluded by that criterion.

## 7. What this does not establish

Twelve limits in `what_the_adjudication_does_not_establish()`. The load-bearing ones:

- **It does not close L6.** `binding_stratum_served` is unmet and the gate is monotone downward.
- **It does not supply an arm.** It finds the deficit was computed by a disqualified estimator.
- **It does not show 205 or 208 wrong.** Both diagnosed correctly and declined for a reason that
  held. Report 220's measurement is the new fact, not a better argument.
- It does not make the forward estimator a *measurement of the compartment rate*: it is a systemic
  rate times a penetration fraction, which assumes kill scales with exposure — defensible for an
  alkylator at sub-saturating exposure, and declared as a **model**.
- It does not resolve report 220's three transfers, which carry over through the forward estimator;
  the efflux-to-influx symmetry remains a stipulated input.
- **It does not fix the duplication it names.** `barrier` and `magnitude` remain two
  `ClosureConjunct`s testing one inequality, both now met, because collapsing them changes the
  tuple every consumer reads. `ClosureConjunct` still has no `arm` field.
- It does not withdraw report 205's 31.9%: `l6_non_binding_sweep` still computes it from the
  retired bracket, and adjudicating that reading is a separate act on the same debt as the nine
  other consumers report 201 has yet to adjudicate.

## 8. What now carries the whole of L6's openness

**One conjunct, and inside it one cell of report 219's sixteen:** peripheral nerve, *from blood*,
by *cellular diapedesis* — needing **0.8315% per cycle** at report 218's governing composition,
whose physiological decomposition report 219 formally refused (three of four inputs unowned, the
denominator refused by report 140). Report 219's own `UNTESTED` cell — whether an intrathecally
delivered cellular effector migrates from the subarachnoid space along nerve roots into distal
endoneurium — remains the strongest unexplored avenue.

---

**Provenance.** `estimator_adjudication_claim()` is graded **DERIVED** — an adjudication between two
readings this package already owned — scope `stratum` at 1.0, **two** stipulated inputs (report
220's flux symmetry, and the cohort's inclusion criterion standing in for an unreported site
distribution), tagged `negative-result` and `monte-carlo`.

According to PubMed, the cohort is LaRue et al., *J Small Anim Pract* 59(9):547–552 (2018), PMID
30022475, [DOI](https://doi.org/10.1111/jsap.12868).

**Direction.** Reports 215/216 HARDER · 217 EASIER · 219 NEITHER · 220 EASIER · 221 NEITHER.
This report: **EASIER on one conjunct, NEITHER on the route.** No route moved.
