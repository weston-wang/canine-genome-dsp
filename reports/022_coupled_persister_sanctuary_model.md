# 022 — Coupled escape models: L5×L6, L5×L7, L6×L9, L1×L3, L8×L4, L9×L7; triple L5×L6×L7

Computational higher-fidelity upgrade. The ten route models each decide one escape
mechanism in isolation; that is a real simplification, because two routes acting
together are strictly harder to close than either alone. This module
(`canine_onc.escape.coupled_escape`) composes the persister/dormancy model (L5) and
the sanctuary/access model (L6) into the joint condition for the escape every branch
leaves open: a **drug-tolerant persister pool sitting inside a pharmacological
sanctuary** — dormant micrometastatic cells behind a penetration barrier (lung, CNS,
marrow niche).

## The derivation (no new biology)

- Persister model: on-therapy eradication is capped at `beta + kp` as the
  division-gated cytotoxic `kc → ∞` (`tau = 0`); dose escalation cannot beat the
  dormancy wake rate `beta` plus a persister-directed kill `kp`.
- Sanctuary model: an effector reaches the compartment at fraction `phi ∈ (0,1]` of
  its systemic level — unless it is a *trafficking* effector (`phi = 1` by
  construction).

Put the persister pool **in** the sanctuary and the persister-directed agent is
itself penetration-limited there. The joint cap is

```
coupled_cap = beta + phi · kp        (per day, tau = 0 worst case)
```

**What both single-route models miss.** Each is individually too optimistic: the
persister model implicitly assumes `phi = 1` (full delivery of `kp` to the pool); the
sanctuary model decides a *proliferating* compartment by `phi·systemic > bar` and
ignores the dormancy floor (a perfectly delivered cytotoxic still cannot beat
`beta`). The coupled cap sits below the reach of either. Closure needs
`beta + phi·kp > bar`, and the decision boundary
`min_sanctuary_persister_kill = (bar − beta)/phi` scales as `1/phi`: a
penetration-limited sanctuary demands a proportionally larger systemic `kp`. The only
way to recover the full `kp` in the sanctuary is a **trafficking** persister-directed
effector (`phi → 1`) — precisely what dose escalation cannot buy.

## Honesty guards (invariants 1, 2, 7), all tested

1. `coupled_closure` emits CLOSED only when `beta` (persister basis), `phi` (sanctuary
   reach basis) and `kp` are each bar-meeting **and** the composed cap beats the bar;
   any illustrative/absent input → OPEN, naming which input is missing.
2. Two caps, not one: the result can exceed neither the dormancy ceiling nor the
   delivered persister kill.
3. The module registers **no** route and changes **no** verdict (still 140 OPEN /
   90 PARTIAL / 10 CLOSED). It is an analysis primitive; closing L5×L6 says nothing
   about antigen loss or clonal escape, which stay separately OPEN.

## Second coupling: persister × clonal heterogeneity (L5 × L7)

Same composition principle, a different pair. The clonal model asks every subclone's
*proliferating* rate to beat the bar (ignoring dormancy); the persister model asks the
dormancy cap to beat the bar for *one* population (ignoring heterogeneity). Coupled,
each subclone carries its own persister compartment, so its best achievable eradication
rate is its own cap `beta_i + kp_i`. The mixture is dominated by the **smallest** cap:

```
population cap = min_i (beta_i + kp_i)      coverage requires it to beat the bar
```

**What both single-route models miss.** The worst-capped subclone — the hidden escape —
need not be the worst-*proliferating* one. A subclone a cytotoxic clears fast can still
harbour a deeply dormant pool (small `beta`, weak delivered `kp`) whose cap falls below
the bar, keeping the route open at a tiny population fraction. `clonal_persister_closure`
is a boolean conjunction over named subclones (never odds, invariant 7), reports the
uncovered subclones by name, and refuses to close on any illustrative subclone basis or
without a bar-meeting `kp`.

## Third coupling: sanctuary × immune privilege (L6 × L9)

The sanctuary model's one structural escape from penetration limits is a *trafficking*
effector (φ=1 by construction). But the effector that traffics is an immune cell, so its
kill in the compartment is governed by the immune model's saturating ceiling, which the
local microenvironment can suppress. Composed, the delivered immune kill is

```
delivered = phi · kmax·(1 + relief)      closure needs it ≥ g + bar
```

and the required checkpoint relief is the immune boundary inflated by `1/phi`:
`r_min = max(0, (g+bar)/(phi·kmax) − 1)`.

**The trade neither single-route model sees.** The sanctuary model treats the kill as a
fixed input (so φ=1 always looks decisive); the immune model assumes full access (so it
ignores penetration). Coupled, the φ=1 trafficking advantage is **worthless in an
immune-privileged compartment** (small `kmax` → large `r_min` even at φ=1), and a high
local ceiling is worthless if a non-trafficking agent cannot reach it. `immune_sanctuary_closure`
closes only when `kmax`, `phi` and a checkpoint-relief are each bar-meeting and the
delivered kill beats `g + bar`.

## Fourth coupling: efflux × bypass (L1 × L3)

The bypass model closes L3 by suppressing the compensatory node to `s ≥ s_min` with a
bypass inhibitor. If that inhibitor is itself an ABCB1/P-gp substrate, the efflux pump
(L1) throttles its intracellular level, so the *achievable* suppression is capped at the
efflux intracellular fraction `phi(q)` at efflux-inhibition `q`. Composed, closure needs

```
phi(q) ≥ s_min      with boundary  q_min = 1 − (1/s_min − 1)/(rho·P)
```

**What neither single-route model sees.** The bypass model assumes the inhibitor is
fully present; the efflux model only tracks the primary cytotoxic. Coupled, a strongly
MDR+ tumour (large `rho·P`) must be **nearly fully efflux-blocked before the bypass
inhibitor engages at all** — the two resistance routes compound. The test shows `phi(0) =
1/13 ≪ s_min` for a `rho·P = 12` pump, `q_min` rising toward 1 as the pump strengthens,
and `achievable = s_min` exactly at `q_min`. `coupled_efflux_bypass_closure` closes only
when both kinetic bases and a bar-meeting combination are present and `phi(q) ≥ s_min`.

## Fifth coupling: niche × apoptosis — CAM-DR (L8 × L4)

The apoptosis model (L4) decides whether a BH3-mimetic delivers enough neutralisation to
breach the anti-apoptotic buffer; it calibrates that buffer in *suspension*. But cell-
adhesion-mediated drug resistance (CAM-DR) is exactly that stromal contact raises the
buffer. Composed, the adherent subpopulation's buffer is

```
cam_dr_buffer = buffer · (1 + pi·(1 − d))      closure needs delivered neutralisation > it
```

where `pi` is the niche protection (L8) and `d ∈ [0,1]` a niche-disruptor effect.

**What neither single-route model sees.** The apoptosis model (suspension buffer) is
systematically too optimistic for an adherent tumour by the factor `1 + pi(1−d)`; the
niche model tracks a kill rate, not the apoptotic threshold. Coupled, a BH3-mimetic
calibrated in suspension underestimates the adherent requirement, and the only ways to
close are more neutralisation or a niche disruptor (`d → 1` collapses the buffer back to
suspension). The test shows a suspension buffer `1.0` rising to `1.5` at `pi=0.5, d=0`,
an agent delivering `1.2` breaching suspension but **not** the adherent buffer (→ OPEN),
and a disruptor `d=1` relaxing it so the same agent closes.
`coupled_niche_apoptosis_closure` closes only when both kinetic bases and a bar-meeting
BH3-mimetic are present and the tolerable delivered neutralisation breaches the adherent
buffer.

## Sixth coupling: immune × clonal — antigen loss (L9 × L7)

The immune model (L9) lifts a single kill ceiling `kmax` with checkpoint relief; the
clonal model (L7) asks every subclone to decline. But immune kill is antigen-dependent,
so an antigen-negative subclone has `kmax_i = 0` and is **invisible** to the effector — no
checkpoint relief raises a zero ceiling. Coverage is a conjunction over subclones:

```
every subclone:  kmax_i·(1 + relief) ≥ g + bar      (never odds, invariant 7)
```

**The escape neither single-route model sees.** The immune model sees one antigen-positive
population (so relief always looks sufficient); the clonal model has no immune mechanism.
Coupled, an antigen-loss variant at any fraction keeps the route OPEN at any relief —
`uncovered_antigen_subclones` lists it by name and flags it as antigen-loss. The test
shows a `kmax=0` subclone uncovered even at relief `100×`, the route OPEN naming it, and
closure only when every subclone retains the antigen with a sufficient ceiling and a
bar-meeting relief is in hand.

## Apex: triple persister × sanctuary × clonal (L5 × L6 × L7)

The one three-way coupling with a distinct, clinically real mechanism the pairs miss:
**subclonal minimal residual disease seeded in a pharmacological sanctuary** (CNS, marrow
niche). Each subclone carries its own dormant persister compartment (`beta_i`, L5) and its
own persister-directed kill `kp_i`, that kill is throttled to the sanctuary-delivered
fraction `phi` (L6), and coverage is a conjunction over subclones (L7). So each subclone's
achievable eradication cap is `beta_i + phi·kp_i`, and the population is dominated by the
smallest:

```
population cap = min_i (beta_i + phi · kp_i)      closure needs it to beat the bar
```

**Why a triple earns its place (and why only this one).** The six pairwise couplings are not
calibrated either; each earns its place by capturing a distinct named interaction with
honesty guards and a monotonicity proof. By that same standard this triple qualifies: it is
strictly harder than *every* constituent pair — vs L5×L7 (full delivery) `phi ≤ 1` throttles
each `kp_i`; vs L5×L6 (one population) the `min` over subclones can only lower the cap; vs
L6×L7 it adds the dormancy floor `beta_i` — and the degenerate limits recover the pairs
exactly (`phi=1 → L5×L7`, a single subclone `→ L5×L6`), both asserted by test. The escape it
exposes: a subclone that clears the bar **at full delivery** can reappear OPEN once the
sanctuary throttles its persister agent (e.g. `0.02 + 0.20 = 0.22 > bar` but
`0.02 + 0.25·0.20 = 0.07 < bar`) — a route no pair sees jointly. Other triples have no
mechanism the pairs miss, so building them would be illustration, not fidelity; this is the
terminus of the composition layer. `triple_persister_sanctuary_clonal_closure` is a boolean
conjunction over named subclones (never odds, invariant 7) and abstains to OPEN on any
illustrative subclone basis, unmeasured sanctuary reach, or absent `kp`.

## Verification

- `pytest tests/test_onc_escape.py` → 79 passed. Coupled-model tests: the L5×L6 cap is
  strictly below either single route and scales as `1/phi`; the closure refuses every
  unmeasured input; the L5×L7 worst-cap subclone is not the worst-proliferating one; the
  L6×L9 φ=1 advantage trades off against local immune suppression; the L1×L3 pump throttles
  the bypass inhibitor so high MDR forces near-complete efflux block; the L8×L4 CAM-DR
  buffer exceeds the suspension buffer and a niche disruptor relaxes it; the L9×L7
  antigen-loss subclone defeats any checkpoint relief; the **triple L5×L6×L7** cap is below
  every constituent pair (with the degenerate limits recovering the pairs) and its closure
  exposes a subclone that only full delivery would hide. A swept **coupling-monotonicity
  invariant** asserts across the whole layer that composition is never easier than either
  parent. Full suite 202 passed / 2 skipped.
- `ruff check src/canine_onc` → clean.
- Live verdict unchanged: **140 OPEN / 90 PARTIAL / 10 CLOSED** — every coupling (pairs and
  the triple) registers no route and changes no verdict; each is an analysis primitive that
  makes closure *harder*, never easier.
