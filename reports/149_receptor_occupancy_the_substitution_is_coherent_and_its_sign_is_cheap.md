# Report 149 — receptor occupancy: the substitution is coherent, and its sign is cheap to settle

**Claim level:** computationally_predicted. **Route moved:** none. **Programme verdict:** NOT DURABLE
(9 closed / 1 partial (L6) / 0 open).

Report 148 replaced report 146's payload: what belongs on a resident effector is **disruption of
SIRPα**, not a CAR. It asserted that on the grounds that the two are "the two sides of one
receptor–ligand pair." That is exactly the kind of assertion report 148 was itself correcting, so this
report checks it.

## The model, and why it invents nothing

CD47 and SIRPα bind **1:1**. The inhibitory signal is carried by the complexes, so the quantity to
compare is the complex count at the contact. Mass action gives a closed form:

```
C = ( (T + S + Kd) − sqrt( (T + S + Kd)² − 4·T·S ) ) / 2
```

the exact root of `C² − (T+S+Kd)C + T·S = 0`. **No constitutive law is introduced.** The only physical
input is 1:1 stoichiometry, which is what the pair is. That matters: a "high-fidelity model" whose core
relation were invented would be fabrication under invariant 1, and the reason to reach for mass action
here is precisely that it is not. The suite verifies the closed form satisfies its own quadratic rather
than trusting the algebra.

## The identity that makes the substitution coherent

`C` is **symmetric in T and S** — swap the densities and the complex count is unchanged. Verified over
**108 combinations, zero violations.** So the inhibitory signal does not care *which* partner is
removed, only how many complexes remain. Removing SIRPα and removing CD47 act on the same scalar.

That is the thing report 148 asserted, and it holds.

## But equal fractional removals are not equivalent — and the asymmetry is favourable

Inverting the model: what fractional SIRPα knockdown reproduces a given CD47 blockade, at a given
density ratio?

| CD47:SIRPα | 50% blockade | 90% blockade | 99% blockade |
|---:|---:|---:|---:|
| 0.1 | 87.21% | 98.09% | 99.82% |
| 0.3 | 78.43% | 96.28% | 99.64% |
| **1.0** | **50.00%** | **90.00%** | **99.00%** |
| 3.0 | 9.54% | 72.62% | 97.19% |
| 10.0 | 1.34% | **26.23%** | 90.90% |
| 100.0 | 0.10% | 1.00% | 26.94% |

Two readings:

1. **At ratio 1 the substitution is exactly one-for-one** — 50/50, 90/90, 99/99. That row is the
   symmetry identity showing itself, and it checks the inversion's arithmetic.
2. **Away from 1 the scarcer partner limits the count.** When CD47 is in excess — *the regime the whole
   axis is premised on, because tumour cells overexpress CD47* — a **small** SIRPα knockdown reproduces
   a **large** CD47 blockade. At tenfold excess, 90% blockade is matched by **26% knockdown**; at
   hundredfold, by **1%**.

So in the regime the arm operates in, the substitution is not merely coherent, it is **favourable**.

## The useful part: it is a sign test, not a magnitude

Every favourable cell in that table has ratio > 1 and every unfavourable one has ratio ≤ 1 — the suite
asserts this across all 18 cells, because if favourability ever depended on the blockade fraction too,
the central claim would be wrong.

Deciding whether the substitution helps needs **the sign of one comparison**: does CD47 surface density
exceed SIRPα surface density at the contact? It needs **neither absolute density, nor Kd** — both cancel
out of the direction, which the suite demonstrates by re-running at Kd spanning four orders of
magnitude.

And it is measurable on cells **already in hand**: canine CLBL-1 and canine monocyte-derived
macrophages, the two types PMID 27856424 used. Compare that with ε, the gap report 148 left, which is a
ratio of two engulfment efficiencies. **A sign is a far weaker thing to establish.**

## Why I am labelling my own Monte Carlo uninformative

Convention here is to sweep an unmeasured parameter and report the closing fraction.
`sweep_density_ratio()` returns **PARAMETER_SENSITIVE at 0.5005**.

That number is not evidence. The bracket 0.01–100 is log-symmetric about 1, and the answer is a sign
test, so a log-uniform sweep returns approximately the measure of **the bracket I chose** — half of it
lies above 1. The 0.5005 is a property of my bracket, not of the biology. Sweeping is the right
instrument for a magnitude and the wrong one for a sign.

I am reporting it with that label rather than quoting it as support, because a figure that looks like
robustness evidence and is actually an artefact of a chosen range is the same defect class as report
146's wrong reference condition: a correct number computed against the wrong question.

## What breaks the model

Named, not buried: **cis** CD47–SIRPα interaction on one membrane, which a two-density trans-only form
does not represent; **avidity** from SIRPα clustering, which makes effective affinity density-dependent
and breaks the clean inversion; **cooperativity**, excluded by 1:1 binding by construction; **SIRPα's
other ligands** including the surfactant proteins, which a knockdown removes and a blockade does not —
*the substitution is not conservative on specificity*; **receptor turnover** over the days this arm
acts, against an instantaneous equilibrium; and that **phagocytic commitment is a threshold on
signalling, not a linear readout of complex count** — equal complex counts are the right comparison
only if the downstream transfer function is shared, which it is for one receptor, and is the single
assumption here beyond 1:1 binding.

## What would falsify this

A measured CD47:SIRPα density ratio below 1 on the canine pairing would make the substitution
unfavourable and send report 148's arm back to needing a delivered antagonist. Evidence that SIRPα
avidity makes effective affinity strongly density-dependent would invalidate the inversion while
leaving the symmetry identity intact. And a demonstration that SIRPα knockdown and CD47 blockade give
different phagocytic indices at matched complex counts would falsify the shared-transfer-function
assumption directly — on the assay PMID 27856424 already ran.

## What this does to L6

**Nothing, and that is stated plainly.** It removes a reason to doubt report 148's substitution and
converts one of the route's open questions into a sign test on cells already in use. It does **not**
supply ε, does not build the construct, and does not touch report 147's spatial term. L6 remains
PARTIAL.
