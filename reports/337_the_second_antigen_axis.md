# 337 — The second antigen axis: worth everything, or nothing

**Status:** completed, computationally_predicted. Closes the single-antigen-lattice limitation
carried since report 315 and promoted to top priority by report 336.

## 1. Why this was the last open item

Report 315 set `THE_LATTICE_UNDERSTATES_DUAL_ANTIGEN_DESIGNS = True`: the trait lattice carries
one antigen axis, so a design aimed at two independent antigens is charged with defeat by a single
loss event. Report 336 then showed by property-level ablation that **antigen independence is the
only load-bearing property in the entire forward tier** — the one arm whose removal re-opens
routes does so for that property alone, and its eponymous adhesion property and its kill rate can
both be discarded without effect. On that axis, potency is not the lever; **target multiplicity
is**. Which made the single-axis limitation the thing standing between the package and an honest
account of its own weakest link.

## 2. A parallel lattice, not a wider `TRAITS`

Widening `program_simulation.TRAITS` from five to six would change every state count in the
package — the per-disease untouched-state counts pinned by reports 311–332, the
`2 ** len(TRAITS)` arithmetic, and some two thousand assertions — and would silently restate every
earlier verdict under new assumptions. The second axis therefore lives in
`dual_antigen_lattice`, the two lattices are reported side by side, and neither is merged.
`len(TRAITS) == 5` is now itself an assertion.

## 3. The arithmetic

A single antigen-negative founder is priced at the Goldie–Coldman-style frequency
`mu² · ln(N)² / 2`. At `mu = 1e-6`, `N = 1e11` that is ≈3e-10 — but ×1e11 cells is **≈32 founder
cells**, which is why the antigen axis is a real route and not a rounding error.

Two components are then distinguished. A **correlated** loss removes every target at once (MHC-I
or β2-microglobulin loss, antigen-processing defects, dedifferentiation). An **independent** loss
needs two separate lesions, so its frequency is the *product*.

| correlated fraction ρ | 1-target founders | 2-target founders | escape founder exists? | fold reduction |
|---|---|---|---|---|
| **1.0** | 32.1 | **32.1** | yes | **1× — nothing** |
| 0.5 | 32.1 | 16.0 | yes | 2× |
| 0.1 | 32.1 | **3.21** | **yes** | 10× |
| **0.0** | 32.1 | 1.03e-08 | **no** | 3.1e9× |

Two readings, and the second is the non-obvious one:

- At **full correlation a second target buys exactly nothing.** One lesion takes both.
- At **full independence the axis is abolished**, not improved: no double-negative cell exists in
  a tumour of 1e11.
- But at ρ = 0.1 — targets that are *90 % independent* — a founder still exists (≈3 cells). **The
  route closes only in the limit.** Any appreciable shared-loss mechanism keeps it open.

So the second target is worth everything or nothing, and which one depends on a quantity nobody
has measured in a dog. `CORRELATED_LOSS_SWEEP` leads with ρ = 1.0 for that reason.

## 4. Report 315's suspicion, settled

`hemangiosarcoma_dual_antigen_recheck()` runs the comparison the old lattice could not:

| lattice | vaccine credited with | untouched states | of 128 |
|---|---|---|---|
| single axis (64 states) | 1 antigen | 16 | — |
| dual axis | 1 antigen | **32** | control |
| dual axis | **2 antigens** | **16** | — |

The middle row is the control: doubling the state space doubles the holes when the vaccine still
covers only one antigen, so the improvement in the third row is attributable to target
multiplicity and nothing else.

And of the 16 surviving holes, **zero require only one antigen lost; all 16 require both.**

**The artefact was real. The conclusion is qualified.** Under one axis those holes were reachable
by a founder that demonstrably exists (≈32 cells). Under two axes with genuine dual targeting,
every remaining hole needs a double-negative founder — which exists unless loss is near-perfectly
independent. The hole did not disappear; **it moved to a conditional state**, and §3 shows the
condition is demanding.

## 5. What this says about the therapy classes

- **Two antibody-derived targets on distinct surface proteins** sit near the independent end. A
  tandem antibody or a genuine dual-antigen vaccine does better than this package's single-axis
  lattice credits it with — report 315 was right to suspect its own result.
- **Two peptide targets behind the same MHC-I machinery** sit at the correlated end, where the
  second target buys nothing. That is consistent with report 312's canine melanoma tyrosinase
  vaccine staying open at *every* efficacy including 1.00, and with report 336's finding that
  potency is not the lever on this axis.

The two cases are not distinguished by how many antigens are named. They are distinguished by
whether one lesion can remove both — which is a biological question about the targets, not a
design parameter.

## 6. Limitations

- **The correlated fraction is swept, not fitted.** No canine study reports a double-antigen-
  negative frequency in a spontaneous tumour. Everything in §3 is conditional on it.
- The second axis inherits the first's mutation-supply model rather than validating it
  independently.
- Founder counts assume the two loss processes act on the same cell population at the same rate.
- `AntigenTargeting` enforces agreement between `targets` and `defeated_by_antigen_loss`, so an
  arm cannot be silently credited with independence — but nothing enforces that a two-target arm's
  two targets are *really* independent. That is what the sweep is for.
- Not a probability of cure, and not a measurement.
