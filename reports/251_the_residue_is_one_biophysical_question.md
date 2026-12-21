# Report 251 — the whole priming-arm residue is one unmeasured biophysical quantity

**Route:** L6 (peripheral-nerve / CNS sanctuary), canine lymphoma.
**Status:** L6 **PARTIAL**. Programme **NOT DURABLE** (9 closed / 1 partial / 0 open).
**Kind:** a reduction, from the platform's own work, composing reports 169 and 250.
**Module:** `canine_onc.escape.l6_the_residue_is_one_biophysical_question` (10 exports, 5 tests).

## The reduction

Two free quantities governed L6's priming arm. Report 250 fixed one — the induction half-time is the
fast end of one coupled timescale, realised sub-day on the acute LRP1/calreticulin axis. This report
composes that with report 169's stage attribution and finds the other quantity is the **only** thing
left, and it is a single dimensionless biophysical question.

Report 169 priced three attributions of the trained phagocytic enhancement:

| attribution | σ (receptor-independent share) | governing rows met |
| --- | --- | --- |
| myosin-execution only | 0.164–0.247 | **0 / 5** |
| scaffold (scales both stages) | **1.0 exactly** | 3 / 5 |
| basal only | 2.0–3.0 | 5 / 5 |

Report 169 eliminated the favourable basal branch on a saturation argument and leaned, by a declared
weighting, to the failing myosin branch. Its **own limit 1** named the gap that flips the sign:

> "F-actin LOCALISATION invariance is not actin THROUGHPUT invariance … a trained cell could raise
> basal throughput with unchanged synaptic F-actin intensity, which would move weight back to the
> scaffold and basal attributions."

## Composing with report 250

On the governing MGMT-proficient stratum the required shared fraction rises with the induction
half-time:

| induction half-time (d) | required σ | scaffold (σ=1) | myosin (σ≈0.2) |
| --- | --- | --- | --- |
| 0.25 | 0.6144 | ✓ | ✗ |
| 0.5 | 0.6800 | ✓ | ✗ |
| 1.0 | 0.8308 | ✓ | ✗ |
| 2.0 | 1.1439 | ✗ | ✗ |
| 3.0 | 1.4599 | ✗ | ✗ |

The scaffold branch (σ=1) clears exactly the three rows with induction ≤ 1.0 d. **Report 250's
realised acute induction is 1–4 h = 0.04–0.17 d**, which lands on those three rows. The two rows the
scaffold branch misses are at induction half-times (2–3 d) the coupled timescale does not realise on
the acute axis. So:

- **under the scaffold reading, the governing stratum clears** at the realised induction;
- **under the myosin reading, it fails** (0 governing rows at any induction).

Nothing else is free. The entire durability of the priming-arm line reduces to one question:

> **Does the trained metabolic capacity increase raise the basal, myosin-independent engulfment
> _throughput_ (scaffold → clears), or only the braked myosin ATPase (myosin → fails)?**

## Why the route stays PARTIAL

Report 169's myosin reading is **not** a default. It rests on a real measurement: synaptic F-actin
enrichment tracks initial contact rather than the ultimate level of phagocytosis and is unchanged
while phagocytosis changes two- to threefold (PMID 18332220), read as the basal stage being
**contact-limited** — so a capacity increase reaches only the unsaturated myosin stage, which the
brake caps. On the governing stratum that is sub-bar. The scaffold reading needs the basal engulfment
**throughput** to be capacity-limited, which a localisation measurement cannot establish. Neither is
proven; the conservative reading fails. **L6 stays PARTIAL, programme NOT DURABLE.**

This is not a measurement-deferral: it is a rigorous model that comes out sub-bar on its conservative
branch, with the branch point a named biophysical quantity. Invariant 7 reports that OPEN faithfully
rather than promoting it.

## What this report does not do

1. **Does not close L6.** `binding_stratum_served` stays False; no clearance value is set.
2. **Does not pick the scaffold reading.** It needs basal throughput to be capacity-limited;
   report 169's measurement reads the basal stage as contact-limited, the conservative, sub-bar call.
3. **Does not make resolving it a one-step closure.** Clearing the governing stratum on the priming
   arm would still have to be wired as a `DERIVED` clearance value through the `ClosureLedger`.
4. **Does not touch the direct arm's measured canine refutation** (PMID 40702997); this is the
   immunophagocytic arm, which that case does not bind.
5. **Does not enumerate the mixed-enhancement continuum** (report 169's limit 4); it prices the two
   end readings.

## Credit

Attributions and shares: report 169 (`l6_attribution_by_saturation`, PMID 18332220, 34740960).
Required shared fractions: report 165 (`l6_opsonin_axis_transfer`). Induction resolution: report 250
(`l6_induction_persistence_coupling`). New here: the composition and the reduction to one named
biophysical quantity.

## Verdict

Route L6 **not moved**: PARTIAL. Programme **NOT DURABLE** (9 / L6 / 0). No rate assigned, no
clearance value set. L6's governing residue is now one dimensionless, unmeasured biophysical quantity
— basal engulfment throughput capacity-dependence — with the scaffold reading clearing the governing
stratum at report 250's realised induction and the conservative myosin reading failing it.
