# Report 164 — Composing the spatial minimum with the time average, and a correction to report 163

**Status:** computationally_predicted. Route L6 remains PARTIAL; the programme remains NOT DURABLE.
**Scope:** canine multicentric / CNS lymphoma, route L6 (sanctuary), chemotherapy-priming +
CD47-blockade arm, MGMT-proficient stratum.
**Corrects:** report 163 (CP-139), which listed report 159's regional minimum as the first and
governing remaining objection to this arm.

## The correction

Report 162 closed with a caution: "time-averaging does not commute with taking a minimum over space,
and this report does not combine the two." Report 163 repeated it and ranked it first among three
remaining objections. **That ranking was wrong and is withdrawn.**

Report 157's surviving corner takes every measured bracket at its simultaneous pessimistic end. One
of those brackets is the polyamine-IgG permeability multiplier, so the corner's multiplier is already
the **low** end — 111×, which is exactly the multiplier report 159 later identified as the worst
region. The spatial minimum is not an objection standing outside the priming chain; it is the chain's
base case, and has been since report 157, two reports before report 159 named it.

`corner_pessimism_audit` checks this against the brackets rather than asserting it:

| quantity | value | bracket | pessimistic end | at that end? |
|---|---|---|---|---|
| polyamine-IgG permeability multiplier | 111.000000 | (111.0, 349.0) | low | yes |
| resident phagocytic rate / day | 0.330400 | (0.3304, 1.0477) | low | yes |
| nitrosourea compartment penetration | 0.223927 | (0.22393, 0.98961) | low | yes |
| backbone kill / day | 0.090000 | (0.09, 0.27) | low | yes |

All four sit at fraction 0.0000 of their bracket. **Every value the corner uses is the hardest its
bracket permits.**

What report 159 contributed, and what stands, is the *reason* the corner's choice is forced rather
than merely cautious: residual burden `Σᵢ Nᵢ exp(−(φᵢk − g)t)` is dominated by `min φᵢ`, so a mean
over regions is structurally wrong, not just optimistic. Report 159 justified a convention report 157
had already adopted.

## The coupling that is real

Something does couple space to time here, and it is a *correlation*, not a non-commuting average.

The drug crosses the same barrier for both purposes. The permeability that sets the delivered
concentration sets the direct kill **and** the rate at which that drug induces the effector's
activated state — because the stimulus for activation is drug-induced calreticulin on targets in that
same region. A region with a third of the delivered concentration does not only kill less directly;
it activates its resident effectors more slowly.

Taking induction rate proportional to delivered concentration — the first-order reading of a
saturating induction term well below saturation, and conservative against a Hill-type response, which
would compress the spread — the worst region's induction half-time is longer than the best region's
by 0.698 / 0.222 = **3.1441×**. The two penalties multiply in the same direction. The worst region is
doubly worst, and the correct composition is the time average taken *with that region's own
induction*.

## What the composition costs

| persistence basis | decay half-life | max worst-region induction t½ | max reference (best-region) induction t½ |
|---|---|---|---|
| cellular ceiling (report 163) | 34.66 d | 4.85 d | **1.54 d** |
| 180-day observation at a 10% residual | 54.19 d | 7.68 d | 2.44 d |
| 90 days | 90.00 d | 12.83 d | 4.08 d |
| 180 days | 180.00 d | 25.73 d | 8.18 d |

At a one-day reference induction half-time and the cellular-ceiling persistence, the worst region
reaches mean activation **0.6015** against a requirement of **0.4997** — it clears with **1.20×**
headroom, after the 3.1441× slowdown is applied.

**The composition does not refuse the arm.** Report 162 item 7's caution, now discharged rather than
deferred, turns out not to have been load-bearing for this chain. What it leaves is a sharper version
of report 162 item 3: the induction half-time is still unmeasured, but it now carries a threshold,
and the threshold sits in the range an in-vitro pretreatment timescale would settle.

## Why the caution was still worth taking

`averaging_the_exposure_manufactures_activation` prices the error it was guarding against — computing
mean activation at the *mean* multiplier and applying it to the worst region:

| reference induction t½ | worst-region Ā | mean-region Ā | overstatement |
|---|---|---|---|
| 0.5 d | 0.7348 | 0.8159 | 1.1103× |
| 1.0 d | 0.6015 | 0.7402 | 1.2306× |
| 2.0 d | 0.4368 | 0.6094 | 1.3950× |

The error grows as induction slows — the direction that matters — and it favours closure every time.
The caution was right about the shape of the mistake; it was wrong only about whether this chain had
made it.

## Robustness

`sweep_reference_induction_half_time` over 0.1–20 days, evaluated at the **worst** region and the
cellular-ceiling persistence: **PARAMETER_SENSITIVE**, closed fraction **0.5185** over 2002 samples.
The bracket refuses at the ceiling (induction slower than the dosing interval) and clears at the
floor, so it measures the biology.

`space_time_monte_carlo`: 20 000 samples, reference induction log-uniform over 0.1–20 d and decay
half-life log-uniform over 1–180 d, always evaluated at the worst region. **31.75%** meet the
governing stratum; median headroom 0.5250, minimum 0.0047. Restricted to draws above the cellular
ceiling, **67.88%** meet it — a figure that refuses, unlike report 163's, because the induction prior
extends past the threshold. The module names the induction prior as the prior-sensitive input and
points to the threshold grid as the publishable quantity.

## What moves, and what does not

**What moves:** report 162 item 7's deferred composition is discharged and does not refuse the arm.
Report 163's first listed objection is withdrawn. The platform gains a detector —
`corner_pessimism_audit` — that mechanically verifies a closure chain took the hardest value each
bracket permits, which is the check whose absence produced report 163's error.

**What does not move:** the route. Two objections stand where report 163 named three:

1. **The readout mismatch.** What persists for six months (PMID 29643512) is epigenetic
   reprogramming and an inflammatory transcriptional phenotype. What the requirement is on is a
   phagocytic index against an opsonised target. No published work ties their decay constants. This
   is now the binding objection.
2. **Site transfer inside the resident myeloid compartment**, refused once by PMID 30794653 (bovine
   circulating cells trained, resident alveolar macrophages not).

Route L6: **PARTIAL**. Programme: 9 closed / L6 partial / 0 open → **NOT DURABLE**.

## A platform fix that came out of it

`largest_reference_induction_half_time` is a bisection, the same shape report 145 triages against
`required_compartment_rate` as a **LATENT RISK**: a search that returns a bracket endpoint on
failure, so "the answer is the bracket top" and "nothing in the bracket works" are the same return
value. Here both endpoints are tested before the search runs — the lower returns `None`, the upper
raises — so no saturated endpoint can be returned as an answer, and `saturation_scan` does not flag
the function at all. That mirrors report 145's own domain-guard fix, which removed
`tpot_closure_ceiling_days` from the flagged list.

The unguarded sibling is untouched and still flagged. Applying the same guard to it is a one-line
change this report deliberately does not make, because it would alter a function another route's
closure chain reads.

## Falsification

- A measured induction half-time above 1.54 days in a well-perfused region, together with
  persistence no better than the cellular ceiling, would refuse the composition outright.
- A demonstration that induction follows a saturating (Hill-type) response already near saturation
  at the worst region's concentration would compress the 3.1441× slowdown toward 1 and make the
  threshold far easier; the linear reading is conservative, so this would move the result in the
  closing direction.
- A finer regional partition of PMID 8627316's spread would not change which region governs (report
  159's rule) but would change how much burden sits there, and so the arm's whole-compartment effect.
- Any corner value shown not to be at its bracket's pessimistic end would invalidate this report's
  central correction; `corner_pessimism_audit` is the standing test for that.

## Attribution

According to PubMed, the persistence and turnover figures this report consumes come from Askew et
al., *Cell Reports* 18(2):391–405 (2017),
[10.1016/j.celrep.2016.12.041](https://doi.org/10.1016/j.celrep.2016.12.041) and Wendeln et al.,
*Nature* 556(7701):332–338 (2018),
[10.1038/s41586-018-0023-4](https://doi.org/10.1038/s41586-018-0023-4), with the resident-pool
counter-finding from Guerra-Maupome et al., *PLoS ONE* 14(2):e0212751 (2019),
[10.1371/journal.pone.0212751](https://doi.org/10.1371/journal.pone.0212751). The priming mechanism
is von Roemeling et al., *Nature Communications* 11:1508 (2020),
[10.1038/s41467-020-15129-8](https://doi.org/10.1038/s41467-020-15129-8). The regional permeability
spread is carried forward from report 159 (PMID 8627316).

## Code

`src/canine_onc/escape/l6_space_time_composition.py` — 19 exports, 6 tests in
`tests/test_onc_escape.py`.
