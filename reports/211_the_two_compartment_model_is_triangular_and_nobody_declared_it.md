# Report 211 — The two-compartment model is triangular, nobody declared it, and the assumption holds

**Claim level: computationally_predicted.** Derived arithmetic on quantities the package already
owns. Nothing is measured. **L6 remains PARTIAL and the programme verdict remains NOT DURABLE.**

## The assumption

`l6_intrathecal_arm` states the CNS/systemic system as

    dC/dt = (g − k_cns) · C + σ · S
    dS/dt = (g − k_sys) · S

and draws its central structural conclusion from the **shape**. The matrix is triangular, so its
eigenvalues are exactly `g − k_cns` and `g − k_sys`, the compartment cannot decline faster than
the systemic compartment whatever `k_cns` is, and a large intrathecal kill buys a lower
quasi-steady *floor* rather than a faster *decline*. `A_LARGE_RATE_BUYS_A_FLOOR_NOT_A_DECLINE`
states it in the package's own words, and reports 113 through 209 take it as given.

Triangularity is an **assumption**, and it is specifically the assumption that **the sanctuary
cannot re-export**. Nothing in `canine_onc` declares it, tests it or sweeps it; there is no
back-seeding term anywhere in the package. It is an assumption about biology wearing the clothes
of a matrix shape.

## Why the question got asked

Report 210 recorded a refuted hypothesis, and the refutation came from PMID 32468322, whose 8 of
22 bilateral tumefactive neurolymphomatosis cases spread by perineural extension **along a
dominant nerve toward the spinal canal** and then circumdurally. Read for *direction* rather than
for mechanism, that paper describes disease moving **out of** nerve and into the neuraxis — the
direction the triangular model sets to zero. The paper measures no rate, is human, and concerns
contiguous tissue extension rather than cellular egress into blood. It licenses the **question**,
not a value.

## Result 1 — the critical back-seeding rate factorises exactly

With a back-seeding term the matrix is `[[g − k_cns, σ], [ρ, g − k_sys]]`, whose dominant
eigenvalue is

    λ₊ = g − (k_cns + k_sys)/2 + √( ((k_sys − k_cns)/2)² + σρ )

Setting `λ₊ = 0`, the difference of squares collapses:

> **σ · ρ\* = (k_cns − g) · (k_sys − g)**

Exact, not approximate. The cross terms cancel; nothing is dropped. Verified two ways — against
the analytic eigenvalue (|λ₊| < 1e-12 at every probe) and against `program_simulation`'s own
`two_by_two_expm`, whose 30-day spectral radius is 1.0 at every one of the eight probes.

It says something the triangular form hides: **eradication under two-way coupling is governed by
the product of the two seeding rates against the product of the two kill margins.** Neither
compartment's margin can be read on its own. The triangular form makes the systemic margin the
whole answer.

## Result 2 — the assumption is safe by at least 109-fold

Over the declared corners — `k_cns` 0.594017–2.970086/day from the intrathecal bracket, `k_sys`
from `BACKBONE_KILL_SWEEP` above the bar, `σ` 1e-8 to 1e-4/day:

| k_sys | k_cns | σ | ρ\* /day | margin over fastest owned egress |
|---|---|---|---|---|
| 0.180 | 0.5940 | 1e-4 | **453.6** | **109.1×** |
| 0.180 | 0.5940 | 1e-8 | 4.536e6 | 1.09e6× |
| 0.180 | 2.9701 | 1e-4 | 2592 | 623× |
| 0.180 | 2.9701 | 1e-8 | 2.592e7 | 6.23e6× |
| 0.270 | 0.5940 | 1e-4 | 907.2 | 218× |
| 0.270 | 0.5940 | 1e-8 | 9.072e6 | 2.18e6× |
| 0.270 | 2.9701 | 1e-4 | 5184 | 1247× |
| 0.270 | 2.9701 | 1e-8 | 5.184e7 | 1.25e7× |

The fastest egress rate the package owns anywhere is report 121's drugged detachment at a 4-hour
half-life, **4.1589/day**. The worst corner leaves **109.07×**. And 453.6/day is a mean residence
time of **3.17 minutes** — no cell leaves a sequestered compartment that fast, and the fastest
the package has ever seen is a 4-hour half-life *under a mobilising drug*.

## Result 3 — the one corner where it would bite already fails

At `k_sys = g = 0.090/day`, the bottom of the declared `BACKBONE_KILL_SWEEP`, the factorisation
gives **ρ\* = 0**: *any* back-seeding at all prevents eradication. That looks alarming and is not.
The triangular model already returns `λ₊ = 0` there, because `g − min(k_cns, k_sys) = 0`, so the
package already reports no decline at that corner for an independent reason. **An assumption can
only hide a failure where the model otherwise succeeds.** That the sweep's own floor is a
no-eradication corner is report 113's finding, not this one's.

## Verdict

An undeclared structural assumption, now **declared, tested, and found to change no verdict
anywhere in the declared parameter space**. The check could have unseated closures — if
back-seeding had broken eradication at a reachable rate, every closed route priced on a systemic
decline rate would have needed re-pricing. It does not.

`sweep_back_seeding_rate()` returns **ROBUSTLY_CLOSED at 1.0**, which here means *the triangular
assumption survives the swept range*, explicitly **not** that the sanctuary compartment closes —
guarded in the docstring, in all four sweep contingencies, in the claim's note and in a dedicated
test.

## What this is not

- It is **not** evidence that ρ is zero, or small, or anything. ρ is unmeasured in every species.
  This report bounds the **critical** rate, which is a different quantity.
- The comparison against report 121's detachment rates is a comparison of **scale** between two
  quantities of the same kind — per-day egress from a sequestered compartment into circulation —
  and is **not** a transfer of report 121's value into ρ.
- It checks a **2×2** system. Report 210 resolves L6 into four strata, and a four-compartment
  model could couple in ways a 2×2 cannot express. That generalisation is named here, not built.
- The eigenvalue test is asymptotic and says nothing about time to clearance.
- A negative result on a structural assumption is weaker than a positive result on a mechanism.
  This report removes a doubt; it supplies no closure evidence.

`program_closure_summary()` reads **closed = 9, partial = ('L6',), open = (), verdict NOT
DURABLE**, unchanged. `route_moved` is `False`.
