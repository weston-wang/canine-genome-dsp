# 022 — Coupled escape models: L5×L6, L5×L7, L6×L9, L1×L3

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

## Verification

- `pytest tests/test_onc_escape.py` → 73 passed (5 coupled-model tests: the L5xL6 cap is
  strictly below either single route and scales as `1/phi`; the closure refuses every
  unmeasured input; and the L5xL7 worst-cap subclone is not the worst-proliferating one; and the L6xL9 phi=1 advantage trades off against local immune suppression; and the L1xL3 pump throttles the bypass inhibitor so high MDR forces near-complete efflux block). Full suite 196 passed
  / 2 skipped.
- `ruff check src/canine_onc` → clean.
