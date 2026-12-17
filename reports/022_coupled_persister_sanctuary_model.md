# 022 — Coupled escape models: persister-in-sanctuary (L5 × L6) and clonal-persister (L5 × L7)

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

## Verification

- `pytest tests/test_onc_escape.py` → 71 passed (3 coupled-model tests: the L5xL6 cap is
  strictly below either single route and scales as `1/phi`; the closure refuses every
  unmeasured input; and the L5xL7 worst-cap subclone is not the worst-proliferating one). Full suite 194 passed
  / 2 skipped.
- `ruff check src/canine_onc` → clean.
