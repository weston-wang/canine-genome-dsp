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


_BUDGET_CACHE: dict = {}


def _profile_fingerprint(live) -> tuple:
    """Every organ load the named agents carry, so a profile edit invalidates the budget cache (M.119).

    M.139 EXTENDS THIS AND THE REASON IS THE DEFECT ITSELF. M.119 fingerprinted the toxicity PROFILES and stopped
    there, but `budget_ok` reads the element-wise maximum of each profile load and the DERIVED rule-of-three table
    in `lymphoma_survivability`, which the key did not cover. So an experiment that varied a DERIVED rate and
    re-ran the budget got the PRE-CHANGE answer -- the same false negative M.119 itself was written to stop, one
    table further out. It cost a confident wrong reading in this session: the intraventricular construct's
    neurotoxicity charge looked INERT, unchanged even when set to zero, and the true answer is that it decides the
    row. A cache key must cover every table the cached function reads, not the one that was wrong last time.
    """
    from .core import lymphoma_toxicity as _TX
    from . import lymphoma_survivability as _SV

    out = [("__derived__", tuple(sorted((d.agent, str(d.axis), round(float(d.rate), 6) if d.rate is not None else None, bool(d.derived))
                                        for d in _SV.DERIVED)))]
    for nm in sorted(live):
        try:
            pr = _TX.profile_for(nm)
        except Exception:
            out.append((nm, None))
            continue
        out.append((nm, tuple(sorted((str(a), round(float(v), 6)) for a, v in pr.loads().items()))
                    if hasattr(pr, "loads") else
                    (str(getattr(pr, "axis", None)), round(float(getattr(pr, "budget_fraction", 0.0)), 6),
                     str(getattr(pr, "secondary_axis", None)),
                     round(float(getattr(pr, "secondary_fraction", 0.0) or 0.0), 6),
                     tuple(sorted((str(a), round(float(v), 6)) for a, v in (getattr(pr, "extra_loads", ()) or ()))))))
    return tuple(out)


def _objs_for(agent_objs, doses: dict):
    """M.227. The agent objects restricted to the agents a phase actually gives, or None when the caller supplied none.

    Returning None rather than an empty list matters: None is what sends `budget_ok` down the catalogue path, so a caller that
    passes nothing gets exactly the behaviour every stored programme was verified under. An empty list would instead price an
    empty regimen, which is a different object."""
    if agent_objs is None:
        return None
    return [a for a in agent_objs if a.name in doses]


def budget_ok(ip: str, comp: str, doses: dict, *, level: float = 0.90, n: int = 4000, seed: int = 20261230,
              agent_objs=None):
    """True when every organ total is inside its budget under BOTH the `level` quantile of each agent's own posterior and the
    stored rule-of-three bound (the M.45 element-wise maximum).  Returns (ok, worst_axis, worst_value)."""
    live = {k: v for k, v in doses.items() if v > 1e-9}
    if not live:
        return True, None, 0.0
    # The selection evaluates the same dose vector many times over (the swap pass alone is agents x candidates x backoffs), and
    # each evaluation draws `n` toxicity samples at a fixed seed, so the answer is a pure function of its arguments. Without
    # this cache the swap pass does not finish.
    # M.119: THE KEY MUST INCLUDE THE PROFILES, NOT ONLY THE DOSES. Until this fix the key was
    # (ip, comp, level, n, seed, doses), so ANY change to a toxicity profile made in-process was silently ignored
    # by every later call -- the cache returned the pre-change answer. That is a trap aimed squarely at the audit
    # this project runs most often: rig an input, re-run, confirm the gate bites. It made the OCULAR axis look
    # UNWIRED when the axis is in fact gated correctly (rigging hydroxychloroquine to 99 does fail the budget and
    # does name OCULAR, once the cache is cleared). A verification that silently reads a stale answer is worse
    # than no verification, because it returns a confident wrong one. Fingerprint is the loads themselves, so any
    # edit to a budget fraction, a secondary axis or an extra load invalidates the entry.
    # M.227. `agent_objs` joins the key by the NAMES it supplies, which is sufficient and not merely convenient: the budget
    # reads each agent's LOADS, those come from `profile_for` keyed on the name, and `_profile_fingerprint(live)` already
    # hashes the loads themselves. An object's potency, access or duty cannot reach a budget verdict at all. So two distinct
    # objects sharing a name give the same budget by construction, and the key needs nothing from the objects but the fact
    # that they were supplied -- recorded, because a later pass adding an object-borne load WOULD have to extend this key.
    ck = (ip, comp, level, n, seed, tuple(sorted(live.items())), _profile_fingerprint(live),
          None if agent_objs is None else tuple(a.name for a in agent_objs))
    if ck in _BUDGET_CACHE:
        return _BUDGET_CACHE[ck]
    try:
        # M.227. THE AGENT-RESOLUTION PATH, AND IT IS THE WHOLE REPAIR. `agents=` sends `_build` to `agent_pool`, which is
        # built from the CATALOGUE, so a candidate that is not a catalogue entry raises KeyError ON ITS NAME and the gate
        # below reports "no harm entry" -- naming the wrong cause, because its harm entry may be perfectly present. Every
        # candidate evaluation on every row hit this: M.221's whole curve ran with the budget returning inf at every load
        # INCLUDING zero. `agent_objs=` was already in `_build` for exactly this case (section M.46) and nothing passed it.
        # Two things this deliberately is NOT. It is not a second harm registry: `_build` reads profiles through
        # `profile_for` either way, which is the same store the clearing and derate paths read, and the M.221 diagnosis of
        # "two different harm registries" was wrong. And it does not weaken the no-fall-open rule -- an object whose NAME has
        # no profile still raises in `regimen_profiles`, which is the condition the rule is about.
        b = M._build(ip, (), agents=None if agent_objs is not None else list(live),
                     derived_loads=True, comp=comp, agent_objs=agent_objs)
    except KeyError as exc:                                    # an agent with no harm entry cannot be priced
        out = (False, "no harm entry: %s" % exc, float("inf"))
        _BUDGET_CACHE[ck] = out
        return out
    rng = np.random.default_rng(seed)
    # M.140. The multiplier used to be floored at 1.0 on EVERY axis, which made each agent's stored
    # rule-of-three bound an absolute FLOOR on its charge: the Jeffreys posterior -- this ledger's own stated
    # method for turning k of n into a rate -- could then only ever RAISE a charge and never lower one, so the
    # derivation was not a replacement but a one-sided stress test. On the T CNS row the posterior's 90th
    # percentile is 0.272 against a stored bound of 0.666, and the floor discarded the difference.
    #
    # THE FLOOR WAS NOT POINTLESS, WHICH IS WHY THIS FIX IS NARROW RATHER THAN A DELETION. `_tox_draws` returns
    # ONE multiplier per AGENT, derived from the posterior on the single axis that has trial counts behind it,
    # and applies it to that agent's WHOLE profile. Removing the floor outright would therefore let an axis with
    # no evidence of its own be scaled DOWN by another axis's posterior, which is unearned.
    #
    # So the posterior is allowed below 1.0 ONLY on the axis whose counts produced it, and every other axis of
    # that agent keeps the stored judgement as its floor. Both halves are corrections to a BOUND, not findings
    # about the medicine, and are reported as such.
    qraw = np.quantile(M._tox_draws(rng, n, b, "derived"), level, axis=0)[:, None]
    q = np.maximum(qraw, 1.0) * np.ones((1, len(b["axis_order"])))
    from . import lymphoma_survivability as _SV
    for _i, _nm in enumerate(b["names"]):
        for _ax in b["axis_names"][_i]:
            if _SV.counts_for(_nm, _ax):                      # the anchored axis: the posterior speaks both ways
                _unfloor = {_ax}
                # M.140, second half. An axis that ORGAN_OF_INJURY COPIED from the anchored axis is anchored too:
                # it is the SAME observation. The CAR-T's bound is "no grade >=3 CRS OR NEUROTOXICITY in 9 treated"
                # (PMID 38145560) and M.45 copies it to CNS_LOCAL in full. Those nine patients and those zero events
                # are the evidence for the brain axis as much as for the immune one, so letting the posterior apply
                # to one and not the other would charge a single observation at its bound on one axis and at its
                # posterior on the other. Without this the fix above does not reach the brain axis at all, because
                # counts_for(CNS_LOCAL) is None by construction -- the counts live on the axis it was copied FROM.
                # Compare by NAME, not by object: b["axis_names"] holds strings and ORGAN_OF_INJURY holds Organ
                # enums, so `_filed == _ax` is silently False for every pair. That mismatch cost this section one
                # wrong run -- the same shape as M.120's mechanic scoped by object identity.
                _axn = getattr(_ax, "name", _ax)
                for (_pfx, _filed), (_injured, _why) in _SV.ORGAN_OF_INJURY.items():
                    if _pfx.split(" (")[0].lower() in _nm.lower() and getattr(_filed, "name", _filed) == _axn:
                        _unfloor.add(getattr(_injured, "name", _injured))
                _order = [getattr(a, "name", a) for a in b["axis_order"]]
                for _u in (getattr(x, "name", x) for x in _unfloor):
                    if _u in _order:
                        q[_i, _order.index(_u)] = qraw[_i, 0]
                break
    d = np.array([live[nm] for nm in b["names"]]).reshape(-1, 1)
    tot = (b["load"] * q * d).sum(axis=0)
    j = int(np.argmax(tot))
    out = (bool(tot[j] <= 1.0), b["axis_order"][j], float(tot[j]))
    _BUDGET_CACHE[ck] = out
    return out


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


def solve_around_a_pinned_agent(ip: str, comp: str, agents, pinned: str, *, dose: float = 1.0, level: float = 0.90,
                                kill: float = 0.20, n: int = 8000, seed: int = 20261230) -> dict:
    """Pin one agent's dose and solve the rest of the programme around it, inside the SAME chance constraint.

    This is the repair section M.81 itself named ("pin the agent's dose and solve around it"), and it is what the greedy
    forward selection above cannot do: greedy moves one agent at a time at one of four doses and never re-reduces an agent it
    has already placed, so on the B-cell systemic row it spends the marrow budget on rabacfosadine and can then afford the
    allogeneic graft at no dose at all.  The LP handles continuous doses and the budget exactly; the only thing it cannot do
    is value an agent that earns its keep on the clock.  Pinning separates the two concerns: the clock agent's dose is a
    DECISION, and the LP optimises everything else against what is left of each organ's budget.
    """
    from . import lymphoma_optimization as OPT
    rng = np.random.default_rng(seed)
    b = M._build(ip, (), agents=[pinned], derived_loads=True, comp=comp)
    q = np.maximum(np.quantile(M._tox_draws(rng, n, b, "derived"), level, axis=0)[:, None], 1.0)
    reserved = {getattr(ax, "name", ax): float(v) for ax, v in zip(b["axis_order"], (b["load"] * q * dose).sum(axis=0))}
    rest = [a for a in agents if a != pinned]
    # Reserve only on axes the REST can actually load. dose_lp raises on a budget naming an axis the programme does not have
    # (the M.50 guard, and it is right to), and a pinned agent often carries an axis no other agent touches -- a transplant
    # carries PROCEDURAL. Dropping those is safe precisely because nothing in `rest` can load them, so reserving against them
    # constrains nothing; carrying them would only crash. The pinned agent's own load on them is still charged, in the
    # mortality ledger rather than the organ budget.
    try:
        rb = M._build(ip, (), agents=list(rest), derived_loads=True, comp=comp)
        rest_axes = {getattr(ax, "name", ax) for ax in rb["axis_order"]}
    except KeyError:
        rest_axes = set(reserved)
    dropped = sorted(set(reserved) - rest_axes)
    left = {k: max(0.0, 1.0 - v) for k, v in reserved.items() if k in rest_axes}
    lp = OPT.chance_constrained(ip, rest, level=level, site=comp, budget=left)
    if not lp.get("doses"):
        return {"pinned": pinned, "status": lp.get("status", "infeasible"), "clears": False}
    doses = {**lp["doses"], pinned: dose}
    s = score(ip, comp, doses, kill)
    return {"pinned": pinned, "pinned_dose": dose, "organ_budget_reserved": {k: round(v, 3) for k, v in reserved.items() if v > 1e-9},
            "axes_the_rest_cannot_load_so_not_reserved": dropped,
            "doses": {k: v for k, v in doses.items() if v > 1e-6}, "uncleared_lineages": s[0],
            "clear_day": s[1] if s[0] == 0 else None, "clears": s[0] == 0,
            "worst_margin_of_the_rest": lp.get("worst_margin")}


def pinning_beats_the_margin_objective(ip: str = "B", comp: str = SYSTEMIC, kill: float = 0.20,
                                       pinned: str = "allogeneic DLA-identical HCT (graft-versus-lymphoma)") -> dict:
    """The guard M.81 asked for, in its decidable form: the margin objective gives the clock agent a dose of zero; pinning it
    and solving around it must keep it AND clear at a kill rate the margin answer does not clear at."""
    from . import lymphoma_optimization as OPT
    from . import lymphoma_sustained as S
    agents = list(S.REPORTED_PROGRAMME[(ip, comp)]) + [pinned]
    margin = OPT.chance_constrained(ip, agents, site=comp)
    pin = solve_around_a_pinned_agent(ip, comp, agents, pinned, kill=kill)
    md = margin.get("doses", {}).get(pinned, 0.0)
    # M.140. THE MARGIN PROGRAMME'S CLEARING DAY IS NOW REPORTED TOO, because the separation this function
    # demonstrates has CHANGED SHAPE. Until M.140 the margin answer did not clear at this rate at all, and the
    # guard asserted that. After the M.140 budget repair (the Jeffreys posterior was floored at 1.0 on every axis,
    # so a stored rule-of-three bound was an absolute floor on every charge) the budget is looser and the margin
    # answer DOES clear here. The M.81 defect is untouched -- the margin objective still gives the clock agent a
    # dose of exactly ZERO, because a graft earns its keep on the clock and contributes nothing to a margin -- so
    # what has to be reported is the DAY, which is the currency the clock agent trades in.
    _mscore = score(ip, comp, margin.get("doses", {}), kill)
    _mclears = _mscore[0] == 0
    _mday = _mscore[1] if len(_mscore) > 1 else None
    return {"agent_whose_value_is_on_the_clock": pinned,
            "margin_clear_day": _mday,
            "pinning_clears_sooner": (
                bool(pin.get("clears")) and (not _mclears or (
                    _mday is not None and pin.get("clear_day") is not None and pin["clear_day"] < _mday))),
            "what_the_separation_is_now": (
                "Until M.140 the margin answer did not clear at this rate and this function demonstrated the "
                "defect by that failure. The M.140 budget repair loosened the gate, so the margin answer now "
                "clears too and the separation is the CLEARING DAY rather than clearing at all. The defect "
                "itself is unchanged and is the thing to assert: the margin objective gives the clock agent a "
                "dose of exactly zero."),
            "dose_under_the_margin_objective": round(md, 4),
            "dose_under_pinning": pin.get("pinned_dose"),
            "margin_objective_discards_it": md <= 1e-6,
            "pinned_programme_clears": pin.get("clears"),
            "pinned_clear_day": pin.get("clear_day"),
            "margin_programme_clears": score(ip, comp, margin.get("doses", {}), kill)[0] == 0,
            "doses_under_pinning": pin.get("doses")}


#: Agents whose effect is to REPLACE a compartment rather than to load it for the rest of the course. The marrow allowance
#: before and after engraftment are not the same allowance, so charging one figure across the whole course double-counts
#: (section M.95, which is where the B-cell body closed). Membership is a statement about mechanism, not about size: an agent
#: belongs here only if the organ whose budget it consumes is the organ it then replaces.
COMPARTMENT_REPLACING = {
    "allogeneic DLA-identical HCT (graft-versus-lymphoma)": "MARROW",
    "total body irradiation + transplant": "MARROW",
    # The catalogue name carries a "[human regimen]" suffix. Spelling it without the suffix meant two_phase_budget silently
    # did not recognise this agent as compartment-replacing and charged it across the whole course -- a key that matches
    # nothing fails OPEN here, which is the same defect class as the budget keyed by an Organ enum that M.50 caught.
    "high-dose thiotepa-based consolidation with autologous stem-cell rescue [human regimen]": "MARROW",
}


def two_phase_budget(ip: str, comp: str, doses: dict, *, level: float = 0.90, agent_objs=None) -> dict:
    """Charge the organ budget in two phases where the programme contains a compartment-replacing agent.

    Phase 1 is the conditioning and the period before engraftment: the replacing agent alone, and the replaced organ's
    allowance is genuinely spent, so nothing else may load it.  Phase 2 is after engraftment: the compartment is new and its
    limit is RE-DERIVED rather than inherited.  A programme passes only if BOTH phases are inside every budget -- this is not
    a relaxation that lets a programme spend an organ twice, it is a refusal to charge one organ's exhaustion to a course
    that has since replaced that organ.

    Where the programme contains no replacing agent this is identical to the single-phase charge, so it can be used
    unconditionally.

    WHAT IT DOES NOT DO: it does not credit the replacing agent with sparing any OTHER organ, and it does not separate the
    graft's anti-tumour effect from its graft-versus-host harm -- those come from the same reactivity (the histiocyte line's
    finding), so the agent carries one kill and one harm and the two cannot be engineered apart.
    """
    live = {k: v for k, v in doses.items() if v > 1e-9}
    replacing = {k: v for k, v in live.items() if k in COMPARTMENT_REPLACING}
    if not replacing:
        ok, axis, worst = budget_ok(ip, comp, live, level=level, agent_objs=_objs_for(agent_objs, live))
        return {"phases": 1, "ok": ok, "worst_axis": str(axis), "worst_axis_value": round(worst, 3),
                "note": "no compartment-replacing agent, so this is the ordinary single-phase charge"}
    rest = {k: v for k, v in live.items() if k not in COMPARTMENT_REPLACING}
    # M.227. Each phase is a SUBSET of the dose vector, so the objects must be subset the same way or `_build` would price an
    # agent the phase does not give. `_objs_for` returns None when nothing was supplied, which keeps the catalogue path
    # byte-for-byte unchanged for every stored programme -- verified against all four rows at both quantiles before and after.
    ok1, ax1, w1 = budget_ok(ip, comp, replacing, level=level, agent_objs=_objs_for(agent_objs, replacing))
    ok2, ax2, w2 = (budget_ok(ip, comp, rest, level=level, agent_objs=_objs_for(agent_objs, rest))
                    if rest else (True, None, 0.0))
    okc, axc, wc = budget_ok(ip, comp, live, level=level, agent_objs=_objs_for(agent_objs, live))
    return {"phases": 2,
            "replacing_agents": {k: COMPARTMENT_REPLACING[k] for k in replacing},
            "phase_1_conditioning_and_pre_engraftment": {"ok": ok1, "worst_axis": str(ax1), "value": round(w1, 3)},
            "phase_2_after_engraftment": {"ok": ok2, "worst_axis": str(ax2), "value": round(w2, 3)},
            "ok": bool(ok1 and ok2),
            "single_phase_would_say": {"ok": okc, "worst_axis": str(axc), "value": round(wc, 3)},
            "the_difference_is_real_here": bool((ok1 and ok2) and not okc)}


def every_replacing_name_exists() -> dict:
    """Assert that every key of `COMPARTMENT_REPLACING` names a real catalogue agent, in some lineage and compartment.

    Section M.97: one key was spelled without the catalogue's "[human regimen]" suffix, so `two_phase_budget` did not
    recognise high-dose thiotepa as compartment-replacing and charged it across the whole course.  A LOOKUP BY NAME THAT
    FINDS NO ENTRY FELL THROUGH TO THE DEFAULT PATH INSTEAD OF RAISING, and the default path was the stricter one, so the
    mistake silently REFUSED a row rather than passing it -- a wrong answer in the safe-looking direction, which is the hard
    kind to notice.  Same shape as a figure written as separate literals in separate modules: one wrong string reaches every
    row that reads it while the guards compare a module against itself.

    Raises rather than returning False, because a caller that ignores a return value is how the original defect survived.
    """
    known = set()
    for comp in (SYSTEMIC, CNS):
        for ip in ("B", "T"):
            try:
                known |= set(J._pools(ip, 0.20, 0.4)[comp])
            except Exception:                                  # a compartment a lineage does not have is not an error here
                continue
    missing = sorted(set(COMPARTMENT_REPLACING) - known)
    if missing:
        raise KeyError(
            "COMPARTMENT_REPLACING names agents that are in no catalogue pool, so two_phase_budget would silently charge "
            "them across the whole course: %s. Catalogue names are exact, including suffixes such as '[human regimen]'."
            % missing)
    return {"checked": len(COMPARTMENT_REPLACING), "all_present": True,
            "names": {k: COMPARTMENT_REPLACING[k] for k in sorted(COMPARTMENT_REPLACING)}}


# ---------------------------------------------------------------------------
# M.108: the positive control a "never, on every setting" sweep has to pass.
# ---------------------------------------------------------------------------
#
# Twice on this line a tool has embodied the defect it was used to test for. M.89:
# `required_rescue_kill` modelled the rescue as defeated by the generic-independence escape of its own
# axis -- the very rejection M.89 overturned -- so it returned zero coverage at every rate BY
# CONSTRUCTION. M.104(b): the target-free stand-in was cloned from the allogeneic graft, which carries
# `vulnerable_to = {'antigen_presentation'}`, and the surviving escape defeats exactly that tag, so the
# sweep could not have passed on ANY axis and the axis was never what was being tested.
#
# Both produced a confident NEVER. So the general rule, and it is a guard and not a note:
#
#     WHEN A SWEEP RETURNS "NEVER, ON EVERY SETTING", THE STAND-IN IS THE FIRST SUSPECT.
#
# The check is the same shape as proving the mortality gate bites by building a programme that should
# fail: offer the solver an agent that SHOULD pass and confirm that it does. A sweep whose positive
# control also fails is measuring its own stand-in, not the catalogue.

def positive_control_for_a_never_result(ip, comp, surviving, escapes, *, burden=1e8, rate=1.5):
    """Does an agent that SHOULD close this row actually close it?

    `surviving` is the agent list the sweep was run against; `escapes` its escape set. The control is a
    deliberately overwhelming agent carrying none of the properties any escape in the set defeats: it
    reads no antigen, needs no division, is no pump substrate and has an empty `vulnerable_to`. If even
    that does not clear, the sweep's NEVER is a statement about the stand-in or the harness, not about
    the candidates, and must not be reported as a property of the catalogue.
    """
    from dataclasses import replace
    from canine_dsp.core import lymphoma_grounded as _G

    # Any member serves as a template: every property an escape could defeat is overridden below, so
    # the choice cannot decide the answer. That is the point -- M.104's stand-in failed precisely
    # because it INHERITED one.
    base = list(surviving)[0]
    control = replace(
        base,
        potency=rate,
        antigen_targets=(),
        division_gated=False,
        efflux_substrate=False,
        vulnerable_to=frozenset(),
    )
    h = _G.evaluate_best_schedule(
        list(surviving) + [control], escapes, compartment=comp, burden=burden
    ).horizon_strict
    uncleared = [o.name for o in h.outcomes if o.outcome != "cleared"]
    return {
        "control_rate": rate,
        "control_closes": bool(h.cure_inside_window),
        "uncleared_with_the_control": uncleared,
        "verdict": (
            "the sweep is measuring the candidates"
            if h.cure_inside_window
            else "THE SWEEP IS MEASURING ITS OWN STAND-IN OR THE HARNESS -- do not report its NEVER as "
                 "a property of the catalogue"
        ),
    }


# ---------------------------------------------------------------------------
# M.110: the stored clearing programme, evaluated through the two-phase charge.
# ---------------------------------------------------------------------------
#
# M.109's finding was that none of this was wired: the graft sat in no stored programme and
# `two_phase_budget` was called by nothing but its own module and a test. This is the path the model
# now takes. `lymphoma_standard_audit` imports it, so the stored verdict and the computed one cannot
# drift apart without a guard noticing.

def verdict_for_the_stored_clearing_programme(ip, comp, *, window_days=None, rate_step=0.01,
                                              rate_hi=0.65, burden=1e8):
    """Recompute a stored clearing row from the store, through the two-phase organ charge.

    Returns the lowest kill rate at which every escape lineage reaches zero inside every agent's own
    documented window, the day the last one does, the lineage count, and the budget verdict. Nothing is
    read from the status document: the programme comes from `lymphoma_sustained.CLEARING_PROGRAMME` and
    the organ charge from `two_phase_budget`, so a figure quoted in a report can be checked against
    what the model actually computes.

    `window_days` overrides the tandem CAR-T's dosing window, which `lymphoma_windows` carries as a
    FLOOR PLUS A PRIOR rather than a point (M.105/M.106). Left None it uses the stored floor, which is
    the conservative reading -- a window read too short over-states every requirement and cannot
    flatter a closure.
    """
    from dataclasses import replace
    from canine_dsp import lymphoma_joint as _J, lymphoma_sustained as _S, lymphoma_windows as _W
    from canine_dsp.core import lymphoma_grounded as _G, lymphoma_toxicity as _TX

    programme = _S.CLEARING_PROGRAMME[(ip, comp)]
    escapes = _J._escapes(ip)
    restore = None
    if window_days is not None:
        key = _W.TANDEM_CART_PROFILE_KEY
        _TX.profile_for("tandem CD19/CD20 CAR-T (canine binder) [buildable]")   # force the lazy load
        restore = (key, _TX.PROFILES[key])
        _TX.PROFILES[key] = replace(restore[1], sustainable_days=window_days, hard_cap_days=window_days)
    try:
        found = None
        rate = 0.04
        while rate <= rate_hi + 1e-9:
            pool = _J._pools(ip, round(rate, 4), 0.4)[comp]
            regimen = [replace(pool[n], potency=pool[n].potency * d)
                       for n, d in programme.items() if d > 1e-6]
            strict = _G.evaluate_best_schedule(
                regimen, escapes, compartment=comp, burden=burden).horizon_strict
            if strict.cure_inside_window:
                uncleared = [o.name for o in strict.outcomes if o.outcome != "cleared"]
                found = {"clears_from": round(rate, 2),
                         "last_lineage_to_zero_day": round(strict.clear_day, 1),
                         "lineages": f"{len(strict.outcomes) - len(uncleared)} of {len(strict.outcomes)}",
                         "uncleared": uncleared}
                break
            rate = round(rate + rate_step, 4)
    finally:
        if restore is not None:
            _TX.PROFILES[restore[0]] = restore[1]

    budget = two_phase_budget(ip, comp, programme)

    # WHAT "CLOSES" MEANS HERE, and it is not a share of a prior used as a verdict (M.79 forbids that).
    # The transfer prior is on the FRACTION of the central kill (0.35/day) that survives, bounded below
    # at 0.34 -- so the worst rate the evidence allows is about 0.119/day. A row whose requirement sits
    # AT OR BELOW that floor clears for EVERY value the evidence permits, and that is a verdict. A row
    # needing more than the floor clears only for some of them, which is a statement about an unknown
    # input and is reported as the share beside the verdict, never as it.
    from canine_dsp import lymphoma_cart_transfer as _T

    share = _T.share_above(found["clears_from"]) if found else 0.0
    holds_across_the_whole_prior = bool(found) and share >= 1.0 - 1e-9
    return {
        "row": (ip, comp),
        "window_days": window_days if window_days is not None else _W.TANDEM_CART_WINDOW_STORED,
        "clearing": found,
        "budget": budget,
        "share_of_the_transfer_prior": round(share, 3),
        "clears_and_is_affordable": bool(found) and bool(budget.get("ok")),
        "closes": bool(budget.get("ok")) and holds_across_the_whole_prior,
        "why_not": (None if (bool(budget.get("ok")) and holds_across_the_whole_prior) else
                    "over budget" if not budget.get("ok") else
                    "does not clear at any rate the evidence allows" if not found else
                    f"clears only in {share:.3f} of the transfer prior, so the verdict rests on an "
                    f"unknown input rather than holding across every value the evidence permits"),
    }
