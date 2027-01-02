# 016 — Efflux (L1) and clonal-heterogeneity (L7): higher-fidelity models

Reports 008/009/014/015 modelled four routes (L5/L6/L3/L4). This report corrects an
overstatement from those reports — that the remaining routes "do not admit a closed-form
model" — by building rigorous models for the two that in fact do: **L1 efflux/MDR** and
**L7 clonal heterogeneity**. Both keep their routes OPEN under current canine evidence
and hand a trial designer a quantified condition.

## 1. L1 — drug efflux / MDR (`canine_onc.escape.efflux_kinetics`)

The margin test applies a kill rate at the *extracellular* exposure; an ABCB1/P-gp
substrate is killed by the *intracellular* concentration, which an over-expressed pump
holds down. Pump-vs-influx steady state gives

    C_in/C_out = 1 / (1 + ρ·P·(1-q))

with `ρ` the efflux-to-passive ratio, `P` the pump level (MDR over-expression), `q` the
efflux-inhibitor block. **Derived floor:** the best achievable intracellular drug is
`C_max/(1+ρ·P)`; at high `P` it sits below the cytotoxic threshold `θ_c` and *no tolerable
dose* kills. Closing L1 needs an efflux inhibitor blocking at least
`q_min = max(0, 1 − (C_max/θ_c − 1)/(ρ·P))`.

Grounded in the measured canine datum: tariquidar (MDR1 inhibitor) reverses doxorubicin
resistance in canine bladder/prostate sublines in vitro, MDR1 over-expression the common
driver, 3/9 sublines retaining non-MDR1 resistance ([Packeiser 2023](https://doi.org/10.3390/ijms24098136),
PMID 37175843). Because the canine pump level is in-vitro only, `efflux_closure` returns
OPEN, naming the floor and `q_min`. Wired onto urothelial L1.

## 2. L7 — clonal heterogeneity (`canine_onc.escape.clonal_coverage`)

L7 is the route where a single-population model fails: a mixture of subclones is cleared
only if *every* subclone is cleared. The honest arithmetic is a **boolean conjunction over
subclones, never a probability** — AGENTS.md invariant 7 forbids answering durability with
odds, and the classic Goldie-Coldman "probability a resistant cell pre-exists" is exactly
such an odds. For subclones with net on-therapy rates `r_i`, a mixture of exponentials is
asymptotically dominated by its largest exponent:

    population_rate = max_i r_i,   covered  ⇔  ∀i  r_i < −bar

**Derived result:** a therapy can look curative on the bulk while one uncovered subclone
with `r_i ≥ −bar` keeps the conjunction OPEN; closing L7 means driving the *worst*
subclone past the bar, not suppressing the sensitive majority harder.
`clonal_closure` reports the uncovered subclones *by name* and never emits a probability.

Grounded in the measured clonality datum: canine urothelial BRAF V595E is highly clonal
(~4% intratumour heterogeneity, Aeschlimann et al. 2024, Vet Comp Oncol, PMID 38659202) —
a *favourable* subclone structure — yet L7 stays OPEN there because the
driver and efflux subclones are themselves OPEN (every subclone must clear). Wired onto
urothelial L7.

## 3. Honesty guards (invariants 1, 2, 7) — tested

Both modules refuse to close on illustrative/in-vitro inputs and return OPEN naming the
condition; a closure is DERIVED and is *not* closure of the whole conjunction (L1 restores
exposure; L7 covers heterogeneity — each leaves the other routes separate). L7 computes a
conjunction, never odds. Four new tests pin the efflux floor + `q_min`, the worst-subclone
`population_rate`, and each refusal (56 escape tests, 179 full suite).

## 4. The modelling set, stated honestly

Six routes now carry a derived-condition model: **L1** (efflux), **L3** (bypass), **L4**
(apoptosis), **L5** (persister), **L6** (sanctuary), **L7** (heterogeneity). The four
unmodelled routes are unmodelled for a *stated reason*, not neglect:

- **L2** is a binary driver-availability question (is there an obtainable, canine-
  corroborated agent) — a yes/no, not a dynamical system (report 011);
- **L8** (niche / CAM-DR) is **isomorphic to the persister two-state model** (free vs
  niche-protected pool; the niche-disruptor plays the role of `kp`) — a separate module
  would duplicate, not add;
- **L10** (metabolic dependency) is **isomorphic to the bypass compensatory-flux model**
  (a compensating metabolic route is the bypass node) — likewise;
- **L9** (immune) admits a predator–prey model with antigen-loss escape; it is named here
  as the one genuine future model not yet built, rather than claimed impossible.

This retracts the earlier "unmodellable" phrasing: the honest statement is that L1/L3/L4/
L5/L6/L7 are modelled, L8/L10 are covered by isomorphism, L2 is a binary, and L9 is a named
open modelling target. No ledger status changed; the conjunction stays a faithful OPEN
across all 22 cancers; no new platform-vs-branch discrepancy.
