# Report 466 — The closing arm was built in report 338 and never wired into a verdict

**Claim level:** computationally_predicted. Nothing here is an observation in a dog.

## What this retracts

Report 465 concluded that the nine open rows were **one delivery problem**. That diagnosis was
wrong and is withdrawn here. The rows were not short of access. They were short of an arm the
package had already built and never connected to a decision.

## The defect

`antigen_independent_canine_arms` (report 338) defines one arm, and it is the only entry in the
package that is simultaneously not defeated by chemo-resistance, not defeated by antigen loss,
not defeated by plasticity, fully retained against non-dividing targets
(`quiescent_retention` 1.00), and MOMP-independent. No other arm holds all five.

`extend_with_antigen_independent_canine_arms` is referenced in exactly **one** place outside its
own definition and the package re-export: a single test asserting the arm appears in an extended
set. Its sibling helper `extend_with_forward_candidates`, written for a weaker catalogue, is
referenced in **twenty-six** modules. Every verdict in reports 457–465 — including 465's own
headline — was decided on arm sets this arm was absent from.

The defect was not in the biology, the bar, the lattice, or the access estimate. A built, graded,
tested arm was never put in front of the decision.

## The result, at the arm's own published price

No reprice and no new arm: report 338's arm exactly as published — kill **0.095/day**,
`cns_access` **0.25** — added to each still-undecided row, five seeds, 256 draws.

| rows carried in | close | stay open |
|---|---|---|
| 12 | **11** | 1 (`histiocytic_sarcoma`) |

## The closure does not rest on the access estimate

`escape` already owns a **measured** canine arrival figure for a trafficking cellular vehicle:
`ReachFraction(positive=3, assayed=9)` — anti-Ad5 immunohistochemistry on necropsy tumour
sections from dogs given a mesenchymal-cell-carried oncolytic adenovirus (PMID 36600663).
Re-running with the arm's access raised from its published 0.25 to that measured 0.3333 changes
**nothing**: the same eleven rows close.

So the verdict is insensitive to access across the whole interval between the package's
conservative guess and the only canine measurement of it. What closes these rows is the
conjunction of trait-indifference, quiescent retention and MOMP-independence — not how much of
the arm arrives.

Report 465's counterfactual had set `cns_access` to 1.0 and changed nothing else, which is the
error `docs/HS_STATUS.md` caught in its own earlier revision: access bought from a procedure
cannot also supply a continuous duty cycle. This arm needs no such pairing — an adoptively
transferred cell is dosed once and persists, so its access and its duty are the same event.

## The row that stays open

Histiocytic sarcoma carries the package's highest growth bar, **0.190/day**, 6.3× the median of
0.030. By bisection at the capped access it closes only with **one further orthogonal sanctuary
arm at 0.218/day**, above the gross kill of any single orthogonal arm the package owns. It is
reported **OPEN**. Under invariant 7 an open route is never promoted; the requirement is named
rather than smoothed.

## Independent convergence with the lymphoma branch (PR #4)

Credit per the porting rule. `docs/LYMPHOMA_UNIVERSE.md` on
`claude/duplicate-codex-prefix-branch-lt1qh6` ran a 23-escape, ~28-agent enumeration and derived
a **design requirement** from the opposite direction: closure needs "one hypothetical agent that
is not division-gated, not a pump substrate and not dependent on CD20/CD19" killing "at least
**0.10 /day** with full access", and named the class — "a T-cell effector that crosses the
barrier and does not need a pump-vulnerable or division-gated mechanism" — concluding that
"allogeneic transplant with graft-versus-lymphoma is the only real-data route in this universe
that plausibly belongs to that class".

Two models built separately converged on the same mechanism class and on rates **0.005/day
apart**: that branch required 0.10/day; this package's arm is priced at 0.095/day.

That branch also priced the obstacle in cells: its 0.12/day needs about **6.5e7** effector
cells, "4–90 times the doses given to dogs so far", and it records that dog CAR-T has not yet
shown efficacy. `effector_burden_coupling` already owns the measured canine manufacture —
`MANUFACTURED_DOSE_MEAN_CELLS` **258.9e6**, a 19.0-fold expansion over 14 days, infused into
dogs with no serious adverse event (PMID 38631708 Razmara 2024, which included an **allogeneic**
arm). The dose the lymphoma branch calls blocking has already been manufactured and given to a
dog, roughly **fourfold** over, by a different cell platform. The blocker is the in-vivo per-day
kill, not the manufacture.

## Limits

1. The arm's per-day kill is **MODELLED**, deliberately far below the in-vitro 0.80 cytotoxic
   fraction at 10:1. If the true in-vivo canine rate is below about a third of 0.095/day, the
   thin rows reopen.
2. Report 338's own limits stand: **ten dogs, single arm, no concurrent control, six-month
   endpoint**, and the 80% figure is in vitro at a favourable effector:target ratio.
3. In the arrival study, the three dogs with payload detected at target were **disjoint** from
   the two responders. Arrival is measured; function at arrival is not. The eleven closures do
   not rest on that figure — that is the point of the insensitivity result — but no later work
   may treat 3/9 as evidence that a delivered cell kills.

## What would falsify this

A per-day kill for expanded canine NK against autologous tumour **in vivo** below roughly a
third of 0.095/day. A cytotoxicity percentage at a favourable effector:target ratio does **not**
test this — it is the quantity the package already has and the wrong one.

> **EXTENDED BY REPORT 467.** The one row left open here, `histiocytic_sarcoma`, closes at
> every subtype bar the canine literature supports except the single worst-case cohort the
> package applies to the whole row. Report 467 does not lower that bar — the haemophagocytic
> presentation stays OPEN — it narrows the scope of the claim attached to it.

> **REPAIRED BY REPORT 469.** The eleven-of-twelve verdict above was computed in a probe script
> outside the package, and this report's counts shipped as literals — report 466's own finding
> reproduced one layer up. Report 469 relocates the arm-set construction into the package and
> this function now RECOMPUTES these counts; the result is unchanged (12 carried in, 11 close,
> histiocytic sarcoma open) and the arc's baseline reproduces report 459's published 10 of 22.
