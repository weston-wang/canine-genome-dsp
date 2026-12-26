# Report 070 — L5 audited: two burden scales, an exact tie, and a missing guard

> **Superseding note (report 202).** This report's claim that "L6, L8 and L10 all test against
> bar*(1+MARGIN_GUARD)" was false when made -- `guard_consistency` exists partly as that
> correction -- and is **true of L6 as of report 202**, which brought the route into the guard
> set. A claim made right by a later act is still a claim that was wrong; both facts are
> recorded in `the_correction_to_report_070()`.

**Status:** completed (model audit; the status is right, the reasoning is not)
**Module:** `canine_onc.escape.l5_burden_scale`
**Date:** 2026-12-18

## Target

L5 (drug-tolerant persister / dormancy) requires `kp ≥ 0.0284/day`, computed "to clear
3 logs in 180 days at a wake rate of 0.01/day", and decides the route by sweeping the
transferred quiescent:cycling kill ratio over 0.10–0.50.

## 1. The requirement reads only three of the five parameters

`min_persister_kill` is `max(0, ln(10)·L/T − β)`. Neither `alpha` (entry into
persistence) nor `tau` (residual sensitivity) appears — verified over nine
`(α, τ)` combinations, all returning 0.028376/day.

The `PersisterKinetics(alpha=0.01, tau=1.0)` built at the decision site is therefore
inert at the point the threshold is set. They are not dead parameters — they drive
`on_therapy_rate` and `eradication_rate_cap` — but constructing a full five-field
object to compute a three-field threshold obscures which quantities the verdict
depends on.

## 2. A fourth collapse

The requirement depends on `L/T`, the clearance **demand** in logs per day, not on
burden and horizon separately: `L=3, T=180` and `L=6, T=360` give the same number.

It is also linear in `β` with slope **−1**, so a **higher wake rate makes closure
easier**, and the route retires entirely at

```
β ≥ ln(10)·L/T = 0.038376/day
```

That inverts the intuition that dormancy is the enemy: cells that never wake are also
cells the division-gated backbone never has to beat.

## 3. Two burden scales for one disease

| scale | logs | grade | source | used by |
|---|---|---|---|---|
| derived lethal-burden ceiling | **1.9543** | `DERIVED` | `bar·MST/ln10` from the measured 50-day prednisone-monotherapy median (PMID 34125606, 109 dogs, 15 institutions) | L4 (reports 059–060) |
| L5's coded burden | **3.0** | `ASSUMED` | appears at the `_decide_l5` call site and nowhere else | L5 |

L4 and L5 ask the same question for the same disease and answer it differently. The
program text cites the derived ceiling by name when discussing L4 ("36.1% of the
derived 1.9543-log ceiling"). Repricing L5 on it lowers the requirement by **1.8918×**,
from 0.028376 to **0.015000/day**.

**This report does not impose that correction.** The derived 1.9543 is the
diagnosis-to-lethal *headroom* implied by the prednisone median, not the absolute
burden at presentation. An eradication claim arguably needs the latter, which would be
far **larger** than 3.0 logs and would *raise* the requirement. The two candidate
corrections point in opposite directions, so "the requirement is wrong" does not imply
"the route is closeable" — which is why no status moves.

## 4. An exact tie from two independent chains

At the derived ceiling:

```
chain A:  ln(10)·L_max/T = (bar·MST/ln10)·ln(10)/T = bar·MST/T = 0.090×50/180 = 0.0250
          minus β 0.0100                                                      → 0.0150
chain B:  ratio_lo × cycling_kill = 0.10 × 0.15                               → 0.0150
```

They agree to **1.735e-18**. At that requirement the sweep returns
`PARAMETER_SENSITIVE` with **2001 of 2002 samples closing** — the single failure is the
endpoint, missing by 1.735e-18.

That is a floating-point artifact at an exact tie. It is **neither evidence of closure
nor evidence of sensitivity**, and must not be read as either. A verdict that turns on
whether a comparison is `>=` or `>` at an exact tie is the least robust position
available.

## 5. L5 omits `MARGIN_GUARD` — as do seven other routes

> **Corrected by report 071.** This section originally read "L5 is the one route that
> omits `MARGIN_GUARD`" and said L6 applies it. L6 does **not**: `_bar()` carries no
> guard and `min_penetration` returns `bar/systemic`. Only **L8 and L10** apply the
> guard, in executable code; eight routes test against the bare bar. The error was made
> by reading L6's requirement text, which discusses margins, instead of its predicate,
> which applies none.

`L8` and `L10` test against `bar·(1+MARGIN_GUARD)` or discount the bar by it. L5 tests
`nitrosourea_persister_kill(ratio) >= required_kp_per_day` **bare**.

| burden | bare verdict | bare pivot | bare failures | guarded pivot | guarded failures |
|---|---|---|---|---|---|
| L = 3.0 (as coded) | PARAMETER_SENSITIVE | 0.1892 | 774/2002 | 0.2081 | 904/2002 |
| L = 1.9543 (derived) | PARAMETER_SENSITIVE | 0.1000 | **1/2002** | 0.1100 | **142/2002** |

The guard is what converts a 1.7e-18 artifact into a real failing interval. The status
is `PARTIAL` with and without it at both burden figures, so this is a correction to the
reasoning, not the verdict.

## Joint Monte Carlo over (L, T, β, ratio)

The live sweep varies the ratio alone. All four quantities are unmeasured in dogs, so
all four are sampled, with the guard applied and both corners included. The burden axis
spans both candidate scales rather than choosing between them.

| | |
|---|---|
| closing fraction | **0.68068** |
| verdict | PARAMETER_SENSITIVE |
| worst corner closes | False |
| best corner closes | True |
| fraction needing **no** persister agent | **0.12594** |

## Verdict

**L5 remains PARTIAL — under every reading.** The headline:

> L5's status is correct and its reasoning is not. It survives the burden-scale
> inconsistency only because the error happens to land on a tie, and it would survive a
> corrected burden only because of a guard it is not currently applying.

**What should change, neither of which is the status:**

1. Reconcile the burden scale with L4's derived ceiling, or state why L5 uses a
   different one — noting that the other candidate reading points the opposite way.
2. Apply `MARGIN_GUARD` to L5's closure test, so `PARTIAL` rests on an interval rather
   than on 1.7e-18. Recorded rather than applied here: changing a live closure test is
   a decision for the route's own module — and per report 071 the guard question is
   better settled for all ten routes at once than for L5 alone.

## The pattern across 067–070

The fourth consecutive route whose closure test collapses to fewer quantities than it
appears to use, and the fourth whose sweep varies something other than what governs.
Here the sweep varies the one quantity that is honestly transferred — the
quiescent:cycling ratio — while the three that set the threshold are pinned at
unjustified values.

Ledger unchanged: **3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) /
1 OPEN (L4)** → **NOT DURABLE**.

## Limitations

- The 180-day horizon is as ungrounded as the 3-log burden and is swept here (90–365 d)
  without being resolved.
- The transfer chain remains two deep: the 0.15/day cycling kill it scales is itself a
  borrowed class-level figure, already named in `delivery_calibration` as the weakest
  input of the designed-program sum.
- The joint sweep's burden axis spans [1.9543, 3.0]; if the absolute-burden reading is
  correct the true axis extends far above 3.0 and the closing fraction falls.
