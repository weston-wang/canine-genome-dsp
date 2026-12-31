"""Section M.55. THE GUARD WAS READING A DIFFERENT POOL FROM THE ONE THE OPTIMISER USES.

This is the most consequential finding of the session and it was found in my own M.54 work, one pass later, which is
exactly the thing CLAUDE.md rule and the night's running lesson both warn about: an audit written in the same pass as
the fix is worth very little.

`unpinned()` certified every figure as pinned by reading `core.lymphoma_grounded.grounded_agents`. The linear program
reads `lymphoma_unknowns_mc.agent_pool`, which is built from `lymphoma_joint._pools(ip, J.CENTRAL["kill"], ...)`. For
three agents the two disagree, and for the two CAR-Ts the disagreement decides the verdict:

| agent | the record says | the optimiser uses |
|---|---|---|
| tandem CD19/CD20 CAR-T | 0.12 /day, the LOW end of Kimmel 2021 (PMID 33757357) | **0.35 /day, the CENTRAL value** |
| CD5 + CD7 dual-target CAR-T | 0.12 /day, the LOW end | **0.35 /day, the CENTRAL value** |
| prednisolone | 0.10 /day | 0.0098 /day, the low end of its bracket |

What that does to the verdict, measured by re-solving with the CAR-T potency set to the figure the record states and
nothing else changed (the probe reproduces the baseline exactly when it changes nothing, so this is not a probe artefact):

| | reported, at the CENTRAL kill | at the LOW end the record states |
|---|---|---|
| B-cell body | +0.1092 CLOSES | **-0.0183 OPEN** |
| T-cell body | +0.0626 CLOSES | **-0.0183 OPEN** |
| B-cell brain | +0.0383 CLOSES | **-0.0307 OPEN** |
| T-cell brain | +0.0304 CLOSES | **-0.0294 OPEN** |

**All four reported closures depend on the CAR-T being credited with the central human-model kill rather than the low
end.** The threshold is between 0.12 and 0.18 /day: B-cell body runs -0.0183 / +0.0177 / +0.0417 / +0.0657 / +0.0897 /
+0.1092 at 0.12 / 0.18 / 0.22 / 0.26 / 0.30 / 0.35, and T-cell body the same at the bottom and flatter above
(+0.0395 at 0.22, +0.0626 at 0.35).

Neither value is wrong in itself -- 0.12, 0.35 and 1.1 are the low, central and high of one published human model. What
is wrong is that the RECORD and the REPORTED VERDICT disagree about which is in force, and that the disagreement was
invisible because the guard read a pool the optimiser does not use. Section M.40's "the floor clears all four thresholds"
argument was made about the 0.60 retained-kill fraction under exhaustion, which is a different quantity and is not
affected; but it reads as reassurance about the CAR-T's rate, and it is not.

This module reports the disagreement rather than resolving it. Deciding whether the central value may be used is a
judgement about how far a human CAR-T model transfers to a dog, and it belongs to the person whose bar this is.
"""
from __future__ import annotations


def disagreements() -> list:
    """Agents whose potency in the LP's pool differs from the catalogue record's."""
    from .core import lymphoma_grounded as G
    from .core.lymphoma_catalogue import CNS, SYSTEMIC
    from .lymphoma_unknowns_mc import agent_pool

    out = []
    for ip in ("B", "T"):
        for comp in (SYSTEMIC, CNS):
            lp = agent_pool(ip, comp)
            rec = {a.name: a for a in G.grounded_agents(comp, ip)}
            for n in sorted(set(lp) & set(rec)):
                if abs((lp[n].potency or 0.0) - (rec[n].potency or 0.0)) > 1e-9:
                    out.append({"agent": n, "lineage": ip, "site": comp,
                                "the_optimiser_uses": round(lp[n].potency, 5),
                                "the_record_states": round(rec[n].potency, 5)})
    return out


def the_verdict_at_the_rate_the_record_states() -> dict:
    """Re-solve each reported programme with the CAR-T potency set to the figure its own record states."""
    from dataclasses import replace

    from . import lymphoma_optimization as OP
    from . import lymphoma_sustained as S
    from .lymphoma_unknowns_mc import agent_pool

    out = {}
    for (ip, site), doses in S.REPORTED_PROGRAMME.items():
        names = list(doses)
        by = agent_pool(ip, site)
        passthrough = OP.chance_constrained(ip, names, site=site, clonal=True, end="high",
                                            agent_objs=[by[n] for n in names])
        objs = [replace(by[n], potency=0.12) if "CAR-T" in n else by[n] for n in names]
        low = OP.chance_constrained(ip, names, site=site, clonal=True, end="high", agent_objs=objs)
        out[(ip, site)] = {"reported": S.REPORTED_PROGRAMME_RESULT[(ip, site)]["worst_margin"],
                           "probe_passthrough": round(passthrough["worst_margin"], 4),
                           "at_the_recorded_rate": round(low["worst_margin"], 4),
                           "still_closes": low["worst_margin"] > 0}
    return out
