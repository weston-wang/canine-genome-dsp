# Report 101 — The remaining ratio was in the experiment's other arm

**Status:** computationally_predicted · **Ledger effect:** none; the magnitude question is
settled, one retention term remains · **Date:** 2026-12-18

## What report 100 left, and where it actually was

Report 100 reduced the phagocytic arm to `ε ≥ 0.077–0.273` and recorded it as unmeasured. **The
control arm of the same experiment measures it**, and the clean part of the derivation needs no
effector quantity whatsoever.

According to PubMed, Weiskopf et al. (*Cancer Immunol Res* 2016, PMID 27856424,
[DOI](https://doi.org/10.1158/2326-6066.CIR-16-0105)) ran two arms from one 100,000-cell
injection: untreated animals reached morbidity in about three weeks, treated animals went to
extinction inside the fourteen treated days. If the only thing treatment changed is the rate at
which macrophages remove tumour cells, then the **added clearance is the difference of the two net
rates**:

```
added  =  g_untreated  +  r_treated
```

No effector density, no throughput, no growth fraction. Two measured arms, subtracted. Over the
whole admissible region — seeding fraction across three orders of magnitude, lethal burden across
a decade — that difference is **1.0305 to 1.3046 per day**, a spread of only **26.6%** of the
floor. It is stable because the two terms trade off: a smaller seeding fraction lowers the treated
rate and raises the untreated one by nearly the same amount. The floor alone is **11.4× the
0.090/day bar.**

## Transferring a ratio instead of a rate

The objection reports 098–100 kept raising is that a murine-host rate is not a canine rate. The
answer is to transfer a **dimensionless fold-increase**:

```
response_ratio  =  added_clearance / spontaneous_clearance  =  (g + r) / (b − g)
```

The denominator is report 100's identity applied to the xenograft. Dividing normalises out exactly
what differs between the hosts — effector abundance, per-macrophage throughput, compartment — and
leaves the fold-increase that blocking the CD47 axis produces. Multiplying by the **dog's own**
spontaneous clearance gives a canine rate.

| quantity | value |
|---|---|
| response ratio, floor over the region | **1.3465** |
| canine spontaneous clearance, slowest admissible | 0.330/day |
| **canine added clearance, floor** | **0.4443/day = 4.94× bar** |
| canine added clearance at the fast cycle | 1.5754/day = 17.5× bar |

**The upper tail is discarded, not used.** Ratios up to 39.5 appear where the xenograft's birth
rate barely exceeds its net growth, so the spontaneous clearance being divided by approaches zero
(0.0288/day at the extreme). That is an unstable quotient, not a large effect — the same
unphysical-endpoint discipline report 094 applied to report 059's zero-depth sampling and report
098 applied to its own single-cell seeding tail. The **minimum** over the region is what is
transferred.

## A correction report 100 owes

Report 100 called `b − g` the clearance **capacity**. It is not: it is the clearance the
compartment **performs**, which bounds capacity from below. The direction is harmless — a lower
bound on capacity makes report 100's `ε` threshold an *upper* bound on what is required, so its
conclusion stands — but the distinction is load-bearing here. A response ratio above 1.0 is
coherent only because the spontaneous flux was not capacity-limited: blockade recruits spare
capacity. The module docstring and the constant now say so.

## What it does at the corner that decides five routes

At report 095's corner — `antigen_negative + quiescent + adherent`, MOMP retention 0.01 — the
nine-arm program delivers **0.004339/day, 4.8% of the bar**, and L4, L5, L6, L7 and L8 all fail
there together.

| stroma retention | program with the arm | × bar | clears |
|---|---|---|---|
| 1.00 (mechanistic) | 0.4487/day | 4.99 | yes |
| **0.80 (this repo's immune-effector value)** | **0.3598/day** | **4.00** | **yes** |
| 0.50 | 0.2265/day | 2.52 | yes |
| 0.20 | 0.0932/day | 1.04 | yes |
| threshold | — | 1.00 | **0.1928** |

0.80 is not invented for this arm: both the caninised anti-CD20 mAb and the tandem CD19/CD20
effector carry it in `ARM_TABLE`, so the phagocytic arm is held to a convention this repository
already applies. A test asserts that.

**No double-count:** the *added* clearance is the right quantity to add rather than the total,
because the dog's spontaneous clearance is already embedded in the measured net growth rate that
*defines* the bar. Adding the total would count it twice.

## Why this still does not close the route

One load-bearing claim remains ASSUMED: **how much of a macrophage's engulfment survives against a
niche-held lymphoma cell.** The corner fails only if that retention is below **0.1928** — that is,
only if a resident macrophage loses more than 80.7% of its engulfment to being in the niche it
lives in.

The mechanistic case against that is strong and was recorded in report 098: `adherent_retention`
encodes CAM-DR, a resistance of *apoptosis*, which engulfment does not use; and PMID 34438760
measures macrophages as resident in all 25 dogs and densest in exactly this stratum. **Both are
arguments, not measurements**, so the term stays swept and this module changes no route status.
Statuses are `ClosureLedger`'s to set on graded evidence.

The blocker across five reports:

| report | blocker |
|---|---|
| 093 | "no unpriced arm class supplies the kill" |
| 098 | the fraction of M2 capacity blockade restores |
| 099 | macrophages per hundred tumour cells, published as a figure |
| 100 | ε ≥ 0.077–0.273 |
| **101** | **one stroma retention, failing only below 0.193** |

## Ledger

**4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL (L5, L6, L7, L8, L10) / 1 OPEN (L4) → NOT DURABLE.**
Unchanged.

## Limitations

- **The one assumption in the clean step** is that treatment changed the clearance rate and not
  the birth rate. That is what a phagocytic mechanism asserts, and the source makes no
  antiproliferative claim — but it is an assumption, and a treatment that also slowed
  proliferation would inflate the derived added clearance.
- **Ratio conservation across the effector species is a stipulation**, declared as such. Argued
  upward (the blocker was engineered against *canine* CD47 and meets its cognate higher-affinity
  axis in the dog; the NSG host lacks lymph nodes entirely) but not measured.
- The canine spontaneous clearance inherits every limitation of report 100: swept cell cycle time,
  a growth fraction from a 2% histotype, steady state, and Ki-67 read as a cycling rate.
- The murine spontaneous clearance uses the **canine** growth fraction for CLBL-1 *in vivo*, which
  is a transfer inside the derivation. It sits in the ratio's denominator, so a lower true murine
  growth fraction would raise the ratio — the non-conservative direction — and this is the input
  most worth checking.
- **The stroma retention is unmeasured** and is the whole remaining gap.
- Report 098's limitations stand: eradication demonstrated at 10⁵ cells with no survival benefit
  against established burden, so this is a residual-disease arm on the evidence; and the
  effector-modifying partner remains unpriceable in this program model.
