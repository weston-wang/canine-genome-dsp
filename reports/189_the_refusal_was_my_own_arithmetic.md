# 189 — The refusal was my own arithmetic

> **Corrected by report 190.** The scrambled fraction swept here is **measured** in the
> mechanism's own source: seven conditions, two cell lines, maximum 0.52 (0.24 without a
> transfection) against the 0.8558 requirement derived below. Sweeping it was report 150's
> defect in a third form, and the arm is **refuted on measured data**. The corrected
> operator and its thresholds stand; only the treatment of the fraction as unmeasured goes.

**Route:** L6 (sanctuary), lymphoma. **Sub-compartment:** peripheral nerve
(neurolymphomatosis) — the binding one, per report 187.
**Module:** `canine_onc.escape.l6_marking_window_correction`
**Claim level:** computationally_predicted (CP-163). **Corrects:** CP-162 / report 188.
**Route status after this report: PARTIAL. Programme verdict: NOT DURABLE.**

## What report 188 got wrong

Report 188 established something real: the dilemma in report 142 rested on a false
premise. Three mechanistically distinct routes to a surface eat-me signal exist, two of
them bypass eIF2α, and one is delivered as a field rather than a transport front. That
finding stands.

It then priced the third corner with

```
effective_marked_fraction = scrambled_fraction × duty_cycle × engagement
```

and compared it against `binding_marking_requirement()['required_at_floor_rate'] = 0.8611`.
That comparison is wrong twice over, and I found it by re-reading my own module rather
than by any detector in this repository catching it.

**Error 1 — the engagement factor is a double-count.** `l6_axis_exhaustion`'s operator is

```
needed(r) = (1 − cap·e^(−g·dt)) / (1 − e^(−r·dt))
```

The denominator *is* the fraction of marked cells the resident effector clears in one
interval. The effector's engagement efficiency is therefore already inside the 0.8611
figure. Multiplying a separate engagement term on top charges the effector twice. The
companion figure 0.5792 is the `r → ∞` limit of the same operator, so it grants perfect
engagement by construction; discounting *that* by engagement is not merely conservative,
it is incoherent.

**Error 2 — the duty cycle was in the wrong place.** Surface phosphatidylserine exposure
is reversible (PMID 21107324). Reversibility does not scale how many cells carry the
mark; it shortens the window in which the effector can act on a marked cell. The
physically coherent form puts it inside the exponent:

```
needed(r, d, dt) = (1 − cap·e^(−g·dt)) / (1 − e^(−r·d·dt))
```

Growth runs for the whole interval `dt`. Clearance runs only for `d·dt`. The asymmetry is
the whole content of the correction.

**The verdict is withdrawn.** Report 188's `ROBUSTLY_OPEN at the binding corner` was
produced by the double-count together with a duty-cycle floor of 0.05 that I stipulated
with no source. That is report 150's defect running in the refusing direction: a bracket
chosen so wide it must refuse measures the choice of range, not the biology. I recorded
report 150's rule and then committed its mirror image eleven reports later.

## What the corrected operator says

| Corner | Feasible above duty | Required scrambled fraction | Best interval |
|---|---|---|---|
| floor rate 0.3304/day | **0.3075** | **0.8558** | 8.4 days |
| ceiling rate 1.0477/day | 0.0970 | 0.7093 | 3.2 days |

Report 120's least-accessible rule makes the floor rate the corner that binds, so 0.3075
and 0.8558 are the operative numbers.

Monte Carlo over the scrambled fraction (log-uniform, 2002 samples, endpoints included):

| Corner | closed fraction | verdict |
|---|---|---|
| floor, sustained marking | 0.0355 | PARAMETER_SENSITIVE |
| floor, half duty | 0.0090 | PARAMETER_SENSITIVE |
| ceiling, sustained marking | 0.0794 | PARAMETER_SENSITIVE |
| ceiling, half duty | 0.0544 | PARAMETER_SENSITIVE |

No corner is unanimous in either direction. `unanimity_anywhere: False`. The arm is
neither closed nor refused.

## The interval optimum is a check, not a finding

The requirement over interval length at the floor rate is interior and shallow: 0.9052 at
5 days, 0.8611 at 7, a minimum of 0.8586 near 9.6, then rising — 0.8737 at 12, 0.9373 at
21, and 1.0000 (infeasible) beyond about 112. Growth at the guarded bar of 0.09/day
outruns the clearance gain past roughly ten days.

`l6_marking_independence` already reported an optimum at 9.6 days at the floor rate. The
corrected operator reproduces it. That is a consistency check on the correction, not a new
result, and it is reported as such.

## What this changes

The obstruction is now a **named threshold** rather than an unbounded unknown. A duty
cycle below about 0.31 refutes this arm outright at the binding rate, whatever the
scrambled fraction. That is a falsification test the arm did not previously have — which
is the point of invariant 3, and the first thing report 188's pricing destroyed by making
the arm unreachable at *every* fraction.

The arm is no longer **structurally** refused. That is a weaker statement than closed and
is not a step toward closure by itself.

## What this does not establish

Seven limits are carried in
`what_the_window_correction_does_not_establish()`. The substantive ones:

1. **No canine evidence for this arm.** `canine_evidence_for_this_arm: 0`. Every
   mechanism underneath it is human or murine in vitro.
2. **Neither number is measured in any species for this compartment.** Both the duty cycle
   of reversible surface phosphatidylserine after a field pulse and the scrambled fraction
   a field achieves in a *treated population* (rather than a sorted subline) are swept.
3. **Fluence feasibility is UNDETERMINED.** Sustaining a duty cycle above 0.31 implies a
   cumulative exposure, and no fluence figure exists for a mechanical, non-sensitised
   modality. `l6_mechanoptotic_marking_arm` enforces the 100 mJ/cm² nerve-sheath ceiling
   as a refusal condition but assigns no fluence to this arm, and none is invented here.
4. **The resident rate bracket is transferred**, not canine-measured in nerve.
5. **The correction does not move the route.** `route_moved: False`,
   `route_status: PARTIAL`, `programme_verdict: NOT DURABLE`.

## Status

`program_closure_summary()` is unchanged and was read, not asserted: 9 of 10 lymphoma
routes closed, `partial = ('L6',)`, `open = ()`, verdict **NOT DURABLE**.

What falsifies this report: a duty cycle below 0.31 at the binding rate, measured by
Annexin V flow cytometry on a treated population after a field pulse. What would support
it: a duty cycle above 0.31 together with a population scrambled fraction above 0.8558.
