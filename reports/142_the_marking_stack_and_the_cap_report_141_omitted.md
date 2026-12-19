# Report 142 — The marking stack refused on a shared node, and the cap report 141 omitted

**Status:** computationally_predicted (CP-117). **Route moved:** no. **Programme:** NOT DURABLE
(9 closed / 1 partial / 0 open).

## Summary

Report 141 priced the first combination in the L6 sequence and found the weekly cycle multiplier
to be 1.0449 — the burden grows. That arithmetic is correct and it is not the binding constraint.
This report finds the binding constraint, and in doing so corrects report 141 one report later.

Two findings:

1. **Report 141 did not apply the platform's own cap on the number of fractions.** It reported
   `cycles_to_eradication` as `{'shrinks': True, 'cycles': 367, 'days': 367.0}` for the daily
   schedule. `MAX_TOLERATED_CANINE_FRACTIONS = 25` lives in `l6_target_marking_term`, a module
   report 141 already imports. 367 fractions is **14.68×** the cap. Applying it changes which axis
   binds and inverts report 141's reading of the schedule.
2. **The combination search over marking arms is closed by mechanism, not by enumeration.** The
   requirement under the cap is reachable by stacking mechanisms *if they fail independently*.
   They do not: every in-situ marking modality that reaches the endoneurium routes through
   eIF2α phosphorylation, which is *required* for ecto-calreticulin exposure and is suppressible
   at that single node. Adding arms cannot raise the ceiling.

## 1. Shrinkage is not feasibility

A per-cycle multiplier below one says the burden falls. It does not say the burden reaches
extinction inside a course a dog tolerates. The two criteria select opposite schedules:

| Interval | Marked fraction needed, floor effector rate | Needed at ceiling rate |
|---:|---|---|
| 1.0 d | **impossible at any fraction, including 1.0** | 0.9479 |
| 2.0 d | **impossible** | 0.7395 |
| 3.5 d | **impossible** | 0.7111 |
| 7.0 d | 0.8611 | 0.7764 |
| 10.0 d | 0.8605 | 0.8289 |
| 14.0 d | 0.8894 | 0.8806 |

At short intervals the regrowth over the interval is small, so the multiplier falls comfortably
below one — but each cycle removes too little, and the course runs past 25 fractions however
complete the marking. Report 141 searched for *the largest interval that still shrinks* and
found 6.2 days, pointing at schedule compression. Under the cap the search is for the fewest
fractions, and it selects a **longer** interval: the optimum at the floor effector rate is
**9.6 days / 14 fractions**, and at the ceiling rate 4.2 days / 9 fractions. The weekly schedule
canine evidence demonstrates is close to the floor-rate optimum; the daily schedule report 141
reported as shrinking is infeasible.

This is the **ninth form** of the defect class reports 137 and 140 have been enumerating: *a
quantity reported as a verdict while a cap on that quantity sits in a module the same code already
imports.* Coverage stays at 3 of 9. A checker would need to know which bound governs which
returned quantity, and that mapping is encoded nowhere in the platform. The detector that would
have caught this one: flag any returned count whose module already imports a maximum for it.

## 2. The requirement, and the stack that would meet it

With the cap applied, the per-cycle multiplier must be at most **0.4208** at the larger lethal
burden (2.5 × 10⁹ cells), which at the weekly interval requires a per-fraction marked fraction of
**0.8611** at the floor effector rate. Report 141's requirement was 0.6154. The requirement rose
because the condition is strictly stronger, not because any input changed.

The directive asks for combinations, so the stack is priced. Under independence,
`1 − (1 − q)ⁿ ≥ 0.8611` needs **three mechanisms at q = 0.5** (achieving 0.875). Sweeping the
per-arm probability over (0.05, 0.95) for a three-arm stack gives PARAMETER_SENSITIVE,
469/2002 closed — the inner test genuinely varies, so this is not report 138's degenerate sweep.

## 3. Why the stack is refused

According to PubMed, eIF2α phosphorylation "is required for the pre-apoptotic exposure of the ER
chaperone calreticulin (CALR) on the cell surface, which is a central determinant of ICD"
([PMID 25749194](https://doi.org/10.1016/j.semcancer.2015.02.004)). It is a requirement, not a
correlate. And it is suppressible at that one point: B7-H4 "inhibits doxorubicin-induced cell
death through the suppression of eIF2α phosphorylation required for calreticulin exposure"
([PMID 32938586](https://doi.org/10.1158/2159-8290.CD-20-0402)). Methodological context for
measuring these markers is reviewed in
[PMID 33243969](https://doi.org/10.1038/s41419-020-03221-2).

Radiation, photodynamic and sonodynamic ER stress, proteasome inhibition and anthracyclines are
all upstream of that node. A cell that cannot phosphorylate eIF2α is unmarked by **all of them at
once**. The stack's marked fraction is therefore bounded above by the eIF2α-competent fraction,
whatever that fraction is — so the number of arms is not a lever on this requirement.

**The bypass exists and needs the cells in a dish.** Marking independent of eIF2α is demonstrated:
a mouse calreticulin–vGPCR fusion stably transfected into B16-F1 melanoma is carried to the
surface by the vGPCR membrane-locating domain and raises engulfment by macrophages
([PMID 21270533](https://doi.org/10.4161/cbt.11.6.14414)) and by dendritic cells
([PMID 23166014](https://doi.org/10.3892/or.2012.2142)). In both, cells are transfected in culture
and then injected as a whole-cell vaccine. Neither marks a cell already resident in a tissue. The
only other eIF2α-independent marking is an exogenous opsonin — report 133's unmet term, "opsonin
delivery to the endoneurium of a nerve trunk".

Of the **seven** marking mechanisms now enumerated, **none** is both independent of the node and
able to mark a cell in situ in a nerve trunk.

## 4. The dilemma

L6's marking requirement is blocked on both horns by different named constraints:

- **In-situ marking that reaches the endoneurium** — radiation, whose reach is a field and not a
  transport front — routes through eIF2α phosphorylation, a single suppressible node shared by
  every ICD modality. Stacking modalities cannot raise the marked fraction above the competent
  fraction.
- **Marking independent of that node** — a transfected calreticulin fusion, or an exogenous
  opsonin — has no in-situ route to a nerve trunk.

Neither horn is a missing measurement. Both are structural. This is a sharper statement of why L6
does not close than any report since 111, and the route is still PARTIAL.

## What this report does not claim

No kill credit is taken; no route moves; report 118's refusal of radiation as a kill arm is not
reopened; report 126's corollary is untouched. The eIF2α-competent fraction in the compartment is
deliberately **not** assigned or swept — the ceiling argument holds for every value, so stipulating
a bracket would add a third unowned denominator (after reports 139 and 140) without adding
evidence. The eIF2α requirement itself is a transfer from murine and human cell systems to canine
peripheral nerve, used only to refuse a stack, never to close a route.

## What would falsify this

- Evidence that ecto-calreticulin exposure in canine lymphoma cells does **not** require eIF2α
  phosphorylation — the stack reopens and `independent_mechanisms_required` applies.
- An in-situ marking mechanism independent of the node, i.e. one that marks a cell resident in a
  nerve trunk without ER stress and without a delivered opsonin.
- A canine course tolerating substantially more than 25 fractions, which would relax the cap and
  lower the 0.8611 requirement.
