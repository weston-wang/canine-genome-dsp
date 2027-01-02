# Report 177 — The interface, not the domain

Status: computationally_predicted (CP-153). Route L6: **unchanged, still PARTIAL**.
Programme verdict: **NOT DURABLE** (9 closed / L6 partial / 0 open).

## Why this report exists

Report 176 refused the transfer of report 171's 12.16-fold synaptic brake because
its physical determinant — the CD47–SIRPα interaction — sits on the most divergent
part of the axis. It justified that with **whole-domain** identities: CD47
Ig-like V-type 64.2 %, SIRPα Ig-like V-type 79.2 %.

That was the wrong statistic, and I should have caught it in 176. An Ig-like
V-type domain carries variable loops well away from its binding face, so a
domain-level number is a *proxy* for interface conservation, not a measurement of
it. This report replaces the proxy with the interface, computed from coordinates.

## Method

Three independent crystal forms of the human complex were used — `2JJS` (1.85 Å,
two copies), `2JJT` (2.3 Å, two copies) and `4CMM` (1.92 Å, one copy). The
CD47-side interface reproduces across all of them (20–21 residues, identical
core). Interface residues were computed at a 4.5 Å heavy-atom cutoff; salt
bridges between formally charged side-chain atoms within 4.0 Å.

**Two numbering traps were caught and fixed, not assumed away.**

1. Construct chains are numbered by mature protein. A strict global alignment of
   the 115-residue SIRPα IgV fragment against the 504-residue protein **scattered
   its C-terminal residues** (chain 93→147, 96→186, 100→238 — a 39-position jump
   across three residues). Those were alignment artefacts, and my first pass at
   the SIRPα interface substitutions contained them.
2. A contiguous placement shows a **single-residue indel just past the interface**:
   chain 1–100 map at +30, chain 102–116 at +31. Every interface residue falls in
   the clean +30 window, so the corrected positions are 60–130.

## Finding 1 — the proxy erred in both directions

| | interface | whole domain |
|---|---:|---:|
| CD47 | **16/21 = 76.2 %** | 70/109 = 64.2 % |
| SIRPα | **14/22 = 63.6 %** | 84/106 = 79.2 % |

On the CD47 side the interface is **better** conserved than its domain; on the
SIRPα side it is **worse**. The two errors do not cancel — they **relocate** the
divergence. Report 176's domain figures said CD47 was the divergent partner; the
interface says SIRPα is, which is the opposite conclusion.

That is mechanistically coherent: SIRPα is the polymorphic partner of the pair.
Both figures agree across every canine annotation (5 for CD47, 2 for SIRPα).

**The refusal itself still stands.** Correcting which side carries the divergence
does not turn the brake magnitude into a canine measurement.

## Finding 2 — the calibration humans provide

SIRPα's CD47-binding face is polymorphic in humans, and every human allele engages
CD47. The crystal allele differs from the UniProt reference at **2 of 22**
interface positions (9.1 %) — and at one of them (position 96) **dog matches the
crystal allele rather than the reference**. Dog differs from *both* human alleles
at 7 of 22 positions (31.8 %).

So the canine figure should be read against ~9 % intra-human variation at the same
face, not against zero. Canine divergence is roughly 3.5× the human allelic
divergence — material, but not categorical.

## Finding 3 — the electrostatic core is largely intact

Eight salt bridges in the human interface, each scored on **both** sides:

| SIRPα | CD47 | verdict |
|---|---|---|
| K83 → K | E115 → E | PRESERVED |
| K83 → K | E124 → E | PRESERVED |
| **E84 → G** | **K24 → I** | **LOST** |
| H86 → H | E124 → E | PRESERVED |
| R99 → R | E53 → E | PRESERVED |
| R99 → R | E118 → E | PRESERVED |
| K126 → K | E115 → E | PRESERVED |
| D130 → ? | K57 → K | AMBIGUOUS |

**6 of 8 preserved. The one clear loss is symmetric** — both partners substituted
simultaneously, which leaves no buried unpaired charge and is the signature of a
co-evolving pair.

The eighth cannot be scored: human SIRPα carries a tandem Asp-Asp where dog
carries a single Asp (`SPDDVEF` vs `SPD-DVE`). Gap placement inside a homopolymer
run is arbitrary, so the bridging aspartate **is present in dog** at an
undetermined index. It is reported AMBIGUOUS and is never counted as lost; the
Monte Carlo samples it both ways so no conclusion depends on resolving it.

## Finding 4 — the consequence is NOT bounded, and I had assumed it would be

I wrote this module's verdict expecting the predicted shift to sit inside the
±2× band over which report 176 showed the engagement requirement to be
insensitive. **The computation refused that.** Sampling the stipulated per-bridge
energy (0.5–2.0 kcal/mol) and the stipulated human occupancy regime (0.10–0.95),
4000 draws:

| | brake fold vs human | implied canine magnitude |
|---|---:|---:|
| p05 | 0.005 | 0.07 |
| median | **0.144** | **1.75** |
| p95 | 0.639 | 7.77 |

Only **11.5 %** of draws fall inside the ±2× band. So `the_model_can_refuse` is
**true** and `consequence_is_bounded_by_report_176s_band` is **false**. I had the
verdict written before the model ran, and the model contradicted it; the verdict
now states what was computed.

## Self-check — this report's model can only move one way

A second defect, in my own model, reported rather than buried. It prices **lost
salt bridges and nothing else**. It has no term for a substitution that *adds*
affinity, and **31 of the 43 interface residues make no salt bridge at all**, so
their substitutions are invisible to it. Every draw therefore predicts a weaker
canine brake — which makes the predicted *direction* partly an artefact of what
was modelled. This is report 150's rule in another guise: a model that cannot
produce the opposite answer is reporting its own structure.

This matters for direction-of-bias. A **weaker** canine brake needs **less**
relief, so it makes the arm *easier*. Charging the symmetric loss full price is
therefore the arm-**favourable** choice, not a conservative one, and the
arm-pessimistic reading (fold = 1) lies outside the model's entire range.
Treat the magnitude as a sensitivity statement and the direction as unestablished.

## What this report does not settle

Six named limits from `what_the_interface_does_not_settle()`: a canine Kd; a
canine brake magnitude; the ambiguous bridge; canine synaptic surface densities;
whether the brake scales with engaged SIRPα; and the 31 non-bridging interface
residues.

## Verdict

The interface is the right statistic and it relocates the divergence to SIRPα.
The electrostatic core is largely intact in dog and the single clear loss is
symmetric. But the consequence of report 176's refused transfer is **not** bounded
by the band that would have made it harmless, and this report's own model is
structurally one-directional. `decide_interface_resolution()` returns
`transfer_now_licensed: False`, `arm_closes: False`, `route_moved: False`.
**L6 stays PARTIAL; the programme stays NOT DURABLE.**
