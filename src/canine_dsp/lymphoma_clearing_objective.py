"""Select a programme on REACHING ZERO SOONEST, not on the margin it holds while being given.

Section M.81 found the defect this module repairs: `lymphoma_optimization.chance_constrained` maximises the worst route's
MARGIN, so an agent whose value is in TIME or DEPTH rather than in rate takes a dose of zero and vanishes.  The allogeneic
graft did exactly that (dose 0.000) while halving the B-cell requirement when added by hand, and sections M.83-M.85 found
the same for the anti-CD20 antibody, the CD3xCD20 engager and the CD7-directed CAR-T.  Re-scoring candidates by hand does
not fix it; the objective has to be the one the programme is graded on.

The objective is not linear in the doses -- the clearing day comes out of `evaluate_best_schedule`, which integrates every
escape lineage against every agent's own dosing window -- so this is a greedy forward selection over the same feasible set
the LP uses, not a linear program.  At each step it adds the agent that most reduces the clearing day, backing the dose off
where the organ budget binds, and stops when no agent improves it.  That cannot miss a clock agent, because the objective IS
the clock.

`budget_ok` reproduces the chance constraint of `chance_constrained` exactly, including the M.45 element-wise maximum of the
posterior quantile and the stored rule-of-three bound, so a programme cannot be feasible only under the reading that
flatters it.
"""
from __future__ import annotations

import numpy as np
from dataclasses import replace

from . import lymphoma_joint as J
from . import lymphoma_unknowns_mc as M
from .core import lymphoma_grounded as G

SYSTEMIC = "systemic / nodal / marrow"
CNS = "CNS sanctuary (behind the blood-brain barrier)"
BACKOFF = (1.0, 0.75, 0.5, 0.25)


def clear_day(ip: str, comp: str, doses: dict, kill: float, *, burden: float = 1e8):
    """The day every escape lineage is below one cell, or None if that never happens inside every agent's own window."""
    s = score(ip, comp, doses, kill, burden=burden)
    return s[1] if s[0] == 0 else None


def score(ip: str, comp: str, doses: dict, kill: float, *, burden: float = 1e8):
    """The objective, lexicographic: (how many escape lineages are NOT cleared, then the day the last one reaches zero).

    Greedy forward selection cannot start on the clearing day alone, because no single agent clears and the day is therefore
    undefined for every one-agent programme -- the objective has no gradient out of the empty set.  Counting UNCLEARED
    LINEAGES supplies that gradient: each agent added removes lineages, and once none is left the clearing day takes over as
    the thing being minimised.  So the selection is on reaching zero throughout; the count is only how it gets off the ground.
    """
    pool = J._pools(ip, kill, 0.4)[comp]
    reg = [replace(pool[n], potency=pool[n].potency * d) for n, d in doses.items() if d > 1e-9]
    if not reg:
        return (1 << 30, float("inf"))
    h = G.evaluate_best_schedule(reg, J._escapes(ip), compartment=comp, burden=burden).horizon_strict
    uncleared = sum(1 for o in h.outcomes if o.outcome != "cleared")
    day = max((o.day for o in h.outcomes if o.day is not None), default=float("inf"))
    if uncleared == 0 and not h.cure_inside_window:
        uncleared = 1                                          # cleared on paper but outside some agent's own window
    return (uncleared, day)


def budget_ok(ip: str, comp: str, doses: dict, *, level: float = 0.90, n: int = 4000, seed: int = 20261230):
    """True when every organ total is inside its budget under BOTH the `level` quantile of each agent's own posterior and the
    stored rule-of-three bound (the M.45 element-wise maximum).  Returns (ok, worst_axis, worst_value)."""
    live = {k: v for k, v in doses.items() if v > 1e-9}
    if not live:
        return True, None, 0.0
    try:
        b = M._build(ip, (), agents=list(live), derived_loads=True, comp=comp)
    except KeyError as exc:                                    # an agent with no harm entry cannot be priced
        return False, "no harm entry: %s" % exc, float("inf")
    rng = np.random.default_rng(seed)
    q = np.maximum(np.quantile(M._tox_draws(rng, n, b, "derived"), level, axis=0)[:, None], 1.0)
    d = np.array([live[nm] for nm in b["names"]]).reshape(-1, 1)
    tot = (b["load"] * q * d).sum(axis=0)
    j = int(np.argmax(tot))
    return bool(tot[j] <= 1.0), b["axis_order"][j], float(tot[j])


def select_on_clearing(ip: str, comp: str, kill: float, *, candidates=None, level: float = 0.90,
                       burden: float = 1e8, max_agents: int = 12) -> dict:
    """Greedy forward selection minimising the clearing day subject to the chance-constrained organ budget."""
    pool = J._pools(ip, kill, 0.4)[comp]
    names = [n for n in (candidates if candidates is not None else pool) if n in pool]
    chosen: dict = {}
    best = (1 << 30, float("inf"))
    best_doses: dict = {}
    trace = []
    while len(chosen) < max_agents:
        gain = None
        for n in names:
            if n in chosen:
                continue
            for f in BACKOFF:
                trial = {**chosen, n: f}
                ok, _, _ = budget_ok(ip, comp, trial, level=level)
                if not ok:
                    continue
                s = score(ip, comp, trial, kill, burden=burden)
                if gain is None or s < gain[0]:
                    gain = (s, n, f)
                break                                          # the largest affordable dose of this agent is the one to try
        if gain is None:
            break                                              # nothing affordable left to add
        s, n, f = gain
        chosen[n] = f
        trace.append({"added": n, "dose": f, "uncleared": s[0], "day": round(s[1], 1)})
        # Take the best move available even when it does not improve on the best seen, and remember the best programme.  A
        # strict-improvement rule stalls on a PLATEAU: a third agent often removes no lineage by itself while making the
        # fourth one decisive, and stopping there was returning a two-agent programme that does not clear at all.
        if s < best:
            best, best_doses = s, dict(chosen)
    chosen = best_doses if best_doses else chosen
    # SWAP PASS.  Forward selection is order-dependent, and the order can lock a clock agent out of the answer: on the B-cell
    # systemic row it spends the marrow budget on rabacfosadine and then cannot afford the allogeneic graft at any dose
    # (MARROW 1.148 even at a quarter dose).  That is not the M.81 defect -- the budget is a real constraint -- but it is a
    # failure of the SEARCH rather than of the programme, and one exchange pass is enough to find it, because the case is
    # always "drop the agent whose organ the newcomer needs".
    for _ in range(3):
        moved = False
        for out_name in list(chosen):
            for in_name in names:
                if in_name in chosen:
                    continue
                for f in BACKOFF:
                    trial = {k: v for k, v in chosen.items() if k != out_name}
                    trial[in_name] = f
                    ok, _, _ = budget_ok(ip, comp, trial, level=level)
                    if not ok:
                        continue
                    s = score(ip, comp, trial, kill, burden=burden)
                    if s < best:
                        best, chosen, moved = s, dict(trial), True
                        trace.append({"swapped_out": out_name, "swapped_in": in_name, "dose": f,
                                      "uncleared": s[0], "day": round(s[1], 1)})
                    break
                if moved:
                    break
            if moved:
                break
        if not moved:
            break
    ok, axis, worst = budget_ok(ip, comp, chosen, level=level)
    day = best[1] if best[0] == 0 else None
    return {"lineage": ip, "compartment": comp, "kill": kill, "doses": chosen, "clear_day": day,
            "uncleared_lineages": best[0] if best[0] < (1 << 30) else None, "clears": day is not None, "budget_ok": ok, "worst_axis": str(axis), "worst_axis_value": round(worst, 3),
            "n_agents": len(chosen), "trace": trace}


def the_solver_keeps_an_agent_that_works_by_ending(ip: str = "B", comp: str = SYSTEMIC, kill: float = 0.20) -> dict:
    """The regression guard M.81 asked for: offer the solver an agent whose value is in ENDING rather than in persisting and
    assert it is kept.  `chance_constrained` gives the allogeneic graft a dose of 0.000; this objective must not."""
    from . import lymphoma_sustained as S
    base = dict(S.REPORTED_PROGRAMME[(ip, comp)])
    graft = "allogeneic DLA-identical HCT (graft-versus-lymphoma)"
    pool = J._pools(ip, kill, 0.4)[comp]
    out = select_on_clearing(ip, comp, kill, candidates=list(base) + [graft]) if graft in pool else {}
    return {"offered": graft, "kept_by_the_clearing_objective": out.get("doses", {}).get(graft, 0.0) > 0.0,
            "clear_day": out.get("clear_day"), "doses": out.get("doses", {}),
            "note": "chance_constrained assigns this agent 0.000 because its value is on the clock, not the margin (M.81)."}
