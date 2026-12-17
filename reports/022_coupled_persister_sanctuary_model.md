# 022 — Coupled escape model: persister-in-sanctuary (L5 × L6)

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

## Verification

- `pytest tests/test_onc_escape.py` → 70 passed (2 new coupled-model tests: the cap is
  strictly below either single route and scales as `1/phi`; the closure refuses every
  unmeasured input and is harder than either single-route gate). Full suite 193 passed
  / 2 skipped.
- `ruff check src/canine_onc` → clean.
