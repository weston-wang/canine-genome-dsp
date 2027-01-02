# Report 069 — L8 audited: the sweep froze the parameter that governs

**Status:** completed (model audit; structural result)
**Module:** `canine_onc.escape.l8_shielded_compartment`
**Date:** 2026-12-18

## Target

L8 (CAM-DR niche protection) sweeps the adherent fraction `f` over [0.01, 0.99] with
protection pinned at `π = 0.99` as the worst case, and reports *"closed only while the
adherent fraction stays under ~0.63."*

Pinning `π` high **is** conservative for the model as written — higher protection
makes closure harder. The defect is not the direction.

## 1. The collapse

Closure is `k·(1 − f·π) ≥ bar·(1+G)`, i.e.

```
f·π  ≤  1 − (1+G)/κ,        κ = k/bar
```

Both rates collapse into one dimensionless ratio `κ`, and the two parameters enter
only as their **product**. Third instance of this pattern: depth `L` cancels in L4,
`g0` and the bar cancel in L10, `bar` and `k` collapse here.

| k (/day) | κ | ceiling on f·π |
|---|---|---|
| 0.090 | 1.000 | **−0.100** (no shielding tolerable) |
| 0.135 | 1.500 | +0.267 |
| 0.180 | 2.000 | +0.450 |
| 0.225 | 2.500 | +0.560 |
| 0.270 | 3.000 | +0.633 |

Below `κ = 1+G = 1.10` no shielding at all is tolerable — which is why the sweep floor
fails at every `f`.

## 2. The inversion — the governing condition is on π, and is free of f

`k·(1 − f·π)` is a **population average** over a shielded stratum of size `f` killed
at `k(1−π)` and a free stratum of size `1−f` killed at `k`. A two-stratum population
does not decline as one exponential at the mean rate; it declines as a sum of two, and
the slower term dominates. Resolving the compartments:

```
shielded stratum clears  ⟺  k·(1−π) ≥ bar·(1+G)  ⟺  π ≤ 1 − (1+G)/κ
```

**independent of f.** At the sweep top that ceiling is `π ≤ 0.6333`, while the sweep
pins `π = 0.99`, where the shielded stratum is killed at

```
0.270 × 0.01 = 0.0027/day   vs a 0.099/day requirement — short by 36.7×
```

So under the conjunction, which is decided on the worst stratum rather than the mean,
**L8 turns on the protection coefficient — and the live decision froze exactly that
parameter while sweeping the one that drops out.**

The audit does not re-derive the averaged figure: `averaged_kill_matches_the_live_model`
confirms it reproduces `protected_kill_ceiling` to 1e-12. At the quoted pivot the two
readings disagree — averaged 0.10071/day closes, shielded 0.0027/day does not.

## 3. The pivot is an initial condition, not a requirement

The strata are killed at `k(1−π)` and `k`, so the shielded one gains share at
`k·π = 0.2673/day` and the odds ratio grows exponentially:

```
t = ln[ (q/(1−q)) / (f/(1−f)) ] / (k·π)
```

Credited to `cell_therapy.antigen_negative_takeover_days`, which this repository
already applies to L2's antigen-negative compartment.

| starting f | days to 99% of burden |
|---|---|
| 0.01 | **34.4** |
| 0.10 | 25.4 |
| 0.6333 (the quoted pivot) | **15.2** |
| 0.90 | 9.0 |

All inside any plausible treatment window. *"The adherent fraction stays under ~0.63"*
is a statement about a quantity that undoes itself within weeks.

## Joint Monte Carlo over (f, π, k)

20,002 draws, both corners included:

| reading | closing fraction | verdict |
|---|---|---|
| averaged (live model) | **0.62359** | PARAMETER_SENSITIVE |
| compartment-resolved | **0.33292** | PARAMETER_SENSITIVE |

The readings disagree in **29.067%** of draws, and the shielded reading is verified
never more optimistic (asserted exhaustively over a 4×7×6 grid as well as in the
sample). Not a probability: the ledgers record this route as having **no canine
mechanistic data at all**, so this is the geometry of the box.

## 4. A smaller inconsistency, recorded because accuracy is cheap

The requirement text computes the pivot as `1 − bar·(1+G)/k = 0.633333`, which solves
the closure condition at `π = 1`, while the sweep that sets the status uses `π = 0.99`,
whose pivot is `0.639731`. The reported figure is the **stricter** of the two, so
nothing is overstated — they should still agree. Fix: divide by `π`, or say the pivot
is quoted at `π = 1`.

## Verdict

**L8 remains PARTIAL**, and this audit changes the *requirement*, not the status.

- **Not promoted:** the compartment-resolved reading is worse than the averaged one,
  not better.
- **Not demoted to OPEN:** `π` has no canine value in *either* direction. A demotion
  resting on an assumed `π` would be as unfounded as a closure resting on one.

What should change is the requirement text: it should name the protection coefficient
and the takeover time, not a bound on a fraction that rises at 0.2673/day. What would
settle it is unchanged — the adherent/stroma-contacted fraction **and** the protection
it confers, both flow-cytometry questions rather than trials.

The route's existing note stands and is sharpened: the program contains no
niche-disrupting arm, so this route is decided by arithmetic rather than by an agent.

## The pattern across 067–069

A third variant of one defect:

| Report | Route | The model cannot represent… |
|---|---|---|
| 067 | L10 | glutamine as a dependency in its own right — one of the two arms named |
| 068 | L6 | a metabolically-cleared agent — one of the two arms named |
| **069** | **L8** | **the stratification its own parameters describe** |

In all three the defect was invisible while the route was judged on a point value of
one parameter.

## Limitations

- The takeover arithmetic assumes the shielded and free strata exchange slowly
  relative to `k·π`. Adhesion is reversible, and a fast-exchange regime would blunt
  the takeover; no canine exchange rate is reported, so the slow-exchange reading is
  stated as the assumption it is.
- `π` remains unmeasured, so the compartment reading identifies the governing
  parameter without valuing it.
- The route's ledger status is unchanged, so no downstream conjunction moves.

Ledger: **3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) / 1 OPEN (L4)**
→ **NOT DURABLE**.
