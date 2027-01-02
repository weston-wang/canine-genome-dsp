# 074 — Can any canine-measured arm meet the conjunction requirement?

**Status:** computationally_predicted. No route status changes. Ledger: 3 CLOSED (L1, L2,
L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) / 1 OPEN (L4) → **NOT DURABLE**.

**Answer: no — and for a reason that is now a number, not a gap.**

---

## 0. The question

Report 073 reduced the whole lymphoma durability question to one scalar: an arm that is
both antigen-independent and resistance-independent, delivering ≥ **0.115967/day**
sustained, lifts all 64 escape corners above the guarded bar. This report asks whether
anything with canine measurement behind it reaches that number.

## 1. Potency was never the constraint

`nk_effector_arm` holds three **measured** canine killing fractions. Converting each to a
first-order rate at the least favourable assay duration the figures admit (24 h):

| source | fraction killed | peak-rate floor (/day) | × requirement |
|---|---|---|---|
| NK 40:1 (PMID 41761154) | 0.9800 | 3.9120 | 33.7× |
| NK 20:1 (PMID 41761154) | 0.7200 | 1.2730 | 11.0× |
| CIK 10:1 (PMID 42526683) | 0.6150 | 0.9545 | 8.2× |

Every one clears the requirement by at least eight-fold. The obstruction was never how
hard these cells kill.

## 2. Two things stood in the way, and only one had been modelled

`sweep_nk_closes_l4` carries four contingencies. Two are now retired by construction —
persistence is swept over its whole 1–1000 day bracket, and the assay duration is priced
at its worst end. A third is a target-cell transfer (K562, D17, CMT1211 → lymphoma),
canine throughout, declarable.

The fourth had never been modelled at all. It read: *"repeat dosing every N days
sustaining the per-cycle log budget, which no canine study demonstrates."* That is a
parameter wearing the clothes of a verdict. Host rejection of a transferred effector,
exhaustion, or loss of cytokine support would all show up as **per-cycle attenuation**:
infusion *n* delivering `r^(n-1)` of the first one's logs.

`sustained_effector_rate` adds that term and reduces exactly to the existing function at
`r = 1`.

## 3. Attenuation caps the schedule — shortening the interval buys nothing

Total logs over the horizon are `per_cycle × (1 − rⁿ)/(1 − r)`, which tends to
`per_cycle/(1 − r)`. **That ceiling does not contain n.** So once `r` is meaningfully
below one, adding cycles by shortening the interval is futile:

| retention | 7 d | 10 d | 14 d | 21 d | spread |
|---|---|---|---|---|---|
| r = 0.50 | 0.010451 | 0.010451 | 0.010449 | 0.010410 | **0.000041** |
| r = 0.90 | 0.048505 | 0.044413 | 0.037498 | 0.029762 | 0.018743 |
| r = 0.99 | 0.116103 | 0.086477 | 0.059371 | 0.040371 | 0.075732 |

At r = 0.50 a three-fold change of interval moves the delivered rate by 4 × 10⁻⁵/day.
This is a structural result, not a numerical one: **no dosing schedule rescues an
attenuating effector.**

## 4. The interval is itself a necessary condition

Ceilings at *perfect* retention, worst corner (CIK fraction, 24-h assay, 1-day persistence):

| interval | cycles | ceiling (/day) | reaches 0.115967/day? | required retention |
|---|---|---|---|---|
| **7 d** | 25 | 0.130641 | **yes** | **r ≥ 0.989899** |
| 10 d | 18 | 0.094062 | no | unreachable at any r |
| 14 d | 12 | 0.062708 | no | unreachable at any r |
| 21 d | 8 | 0.041805 | no | unreachable at any r |

So the closing condition is a conjunction of two things: **a 7-day infusion schedule, and
per-cycle retention ≥ 0.9899** — each infusion losing at most ~1% of the previous one's
delivered logs, sustained across 25 infusions. At 10 days or longer the requirement cannot
be met however well the cells persist.

## 5. Conditioning never reaches unanimity

Drawing the measured fraction, the unreported assay duration, the unmeasured persistence
and the undemonstrated retention jointly, at a 14-day interval:

| retention floor | clearing fraction | verdict |
|---|---|---|
| r ≥ 0.10 | 0.9290 | PARAMETER_SENSITIVE |
| r ≥ 0.50 | 0.9490 | PARAMETER_SENSITIVE |
| r ≥ 0.80 | 0.9855 | PARAMETER_SENSITIVE |
| r ≥ 0.90 | 0.9910 | PARAMETER_SENSITIVE |
| r ≥ 0.95 | 0.9935 | PARAMETER_SENSITIVE |
| r ≥ 0.99 | 0.9965 | PARAMETER_SENSITIVE |

Saturating short of one. Any cell that returns unanimity at the first pass is re-drawn
and dissolves.

## 6. The resolution discipline is now a shared helper

This was the third place the same statistical defect appeared. Unanimity at *n* draws
bounds the failure rate only at `3/n`, and a multiple of a too-small sample is still too
small — reports 072 and 073 both hit a cell unanimous at 300 draws *and* at the 3,000-draw
10× re-check, failing only at 20,000. `rechecked_verdict` now encapsulates both rules
(multiple **and** absolute floor) instead of a fourth copy. `escape.robustness.sweep`
still applies neither.

## 7. What this settles

The lymphoma durability question is now a single falsifiable statement:

> Every escape corner clears if one antigen- and resistance-independent arm sustains
> ≥ 0.115967/day. The best-measured candidate reaches that only on a 7-day schedule with
> ≥ 98.99% per-cycle retention. No canine study reports repeat-infusion retention.

**What would settle it:** serial cytotoxicity on blood drawn before each of several NK
infusions in the same dog — that gives per-cycle retention directly — plus the assay
duration the three published fractions omit. Two in-vitro readouts, on samples a dosing
trial already generates.

No route goes CLOSED, because the governing quantity is a parameter no one has reported
and the joint space never reaches unanimity. What has changed across reports 072–074 is
the shape of the question: from seven per-route requirements, to one rate on one arm, to
one retention figure on one schedule.

## 8. Limitations

The attenuation model is geometric — a constant fractional loss per cycle. Real rejection
kinetics could be sigmoidal (tolerance, then abrupt clearance) or could recover between
doses, neither of which this captures. Peak rates are inverted from fractions under a
first-order killing assumption; the 40:1 figure of 0.98 is not invertible at all and the
0.9800 entry is excluded from every rate calculation here. Persistence enters only through
`logs_delivered`'s exponential-decay window. All three source studies are in vitro and none
is in lymphoma. Nothing here is a clinical recommendation.
