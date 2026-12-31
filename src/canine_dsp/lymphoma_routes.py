"""The verdict as DISCRETE ROUTES, site by site, not as a share of a sampled space (section M.42).

The user (2026-12-30), on another line and adopted on all three: *"why is it in percentage? Should it be discrete routes"*.
A share of a sampled input space reads like a probability of cure, which it is not: it is a statement about the inputs, and the
repo's own rule 12 already forbids reporting closure as odds. So the headline here is route by route, at the CENTRAL estimate of
every input, with five distinct marks that must never be collapsed into one:

  CLOSED            a reachable escape route the programme covers: margin over growth stays positive in every reachable
                    combination that contains it.
  OPEN              a reachable route it does not cover.
  NOT APPLICABLE    resistance to a drug class this programme does not use. It costs nothing, but nothing was closed either;
                    it is "not open", which is a different statement from "closed".
  NOT REACHABLE     a route whose de-novo rate, multiplied out over the division budget, gives under one expected cell. The
                    tumour cannot occupy it, so no agent has to cover it.
  NOT A KILL TEST   an item that is not a kill-versus-growth question at all (a stratum the dog is in or is not, a gate on a
                    test result, a persistence or manufacturing requirement). Listed so it is not mistaken for coverage.

The swept share is still computed, but only as the ROBUSTNESS of each discrete verdict, and it is labelled as a statement about
the inputs.
"""

from __future__ import annotations

import numpy as np

from . import lymphoma_escape_rates as R
from . import lymphoma_survivability as SV
from . import lymphoma_unknowns_mc as M
from .core import lymphoma_grounded as G
from .core.lymphoma_catalogue import CNS, SYSTEMIC

CLOSED = "CLOSED"
OPEN = "OPEN"
NOT_APPLICABLE = "NOT APPLICABLE (class not used)"
NOT_REACHABLE = "NOT REACHABLE (under one expected cell)"
NOT_A_KILL_TEST = "NOT A KILL TEST"

#: Section M.52. These rows USED TO READ "gated on a test" -- flow cytometry on the dog's own tumour -- and they still read
#: that way for several hours after section M.46 had already replaced every one of those gates with a stated prior plus a
#: sweep. The prose retired the gate; this table kept the gated label; and this table is what generates
#: `docs/LYMPH_NODE_ROUTES.md`, which is the published verdict table. That is the defect: a prose section can retire a gate
#: while the code keeps the old wording, and only generating the page FROM the code exposes it.
#:
#: The repair is not to retype the labels. GATES is now DERIVED from `lymphoma_ungated.PRIORS` and `lymphoma_ungated.RETIRED`,
#: so a condition cannot be described here in terms that the module resolving it no longer uses. If a gate were ever
#: reintroduced there, this table would say so by itself; if one is retired there, it is retired here in the same commit.
RESOLVED_BY_A_PRIOR = "resolved by a prior, not by a test"
RETIRED_WITH_ITS_AGENT = "retired with its agent"


def _gates() -> dict:
    """Built from the module that actually resolves these conditions, never typed here (section M.52)."""
    from . import lymphoma_ungated as UG
    out = {}
    for condition, spec in UG.PRIORS.items():
        lo, hi = spec["bounds"]
        for agent in spec["drop"]:
            out.setdefault(agent.split(" (")[0].split(" [")[0], (RESOLVED_BY_A_PRIOR, (
                "NOT gated on a test being run. The condition is \"%s\", carried as a prior over %.3f-%.3f and swept jointly "
                "with the others; the verdict is computed with this agent present AND with it removed "
                "(`lymphoma_ungated.both_ways`). It is marked NOT A KILL TEST because it is a condition on the programme "
                "rather than a route the tumour mutates into, not because anything is waiting to be measured." % (
                    condition, lo, hi))))
    for condition, why in UG.RETIRED.items():
        out.setdefault(condition.split(" (")[0], (RETIRED_WITH_ITS_AGENT, why))
    return out


def __getattr__(name):
    """GATES is built LAZILY. Building it at import time created a circular import -- `lymphoma_ungated` imports this module,
    so calling `_gates()` at module level worked only when this module happened to be imported first, and broke when
    `lymphoma_ungated` was imported first. Caught by importing them in the other order; worth the note because the test that
    was supposed to cover this passed either way."""
    if name == "GATES":
        return _gates()
    raise AttributeError(name)

#: Not a kill-versus-growth question, carried so the table is complete.
STRUCTURAL = (
    ("TP53 clonal at diagnosis", "a stratum the dog is in or is not (25.6% of dogs, PMID 8646690), not a route to be closed. "
     "Both strata are reported separately."),
)

#: SECTION M.69. Routes that are neither closed nor excused. "CAR-T persistence in the dog" sat in STRUCTURAL above, filed
#: as NOT A KILL TEST on the reasoning that "persistence sets the DUTY of a CAR agent, which is an input to its kill, not an
#: escape route the tumour mutates into". Section M.65 overturned that. The second half is true and does not matter: an
#: escape does not have to be a tumour mutation to defeat an agent. Persistence failing takes the agent off the board
#: entirely, which is precisely what an escape does, and it is a WHOLE-ANIMAL event that no compartment can decline. Filed
#: as not-a-kill-test, no route ever had to be closed against it -- and the agent it removes carries 0.95 of the B-cell body
#: dose and all of the B-cell brain dose, in the two programmes that clear in under 1% of the prior. It is reported OPEN.
UNMODELLED = (
    ("CAR-T persistence in the dog", "OPEN, not excused (section M.69). The first canine CD20 CAR-T failed on PERSISTENCE, "
     "not on checkpoint drag (doi 10.1016/j.ymthe.2025.12.010), and the group running the dog trials reports expansion, "
     "persistence and activity in dogs as limited (PMID 42969556). It is swept as a duty term in lymphoma_cart_transfer, "
     "which scales the kill, but NO AGENT IN THE CATALOGUE COVERS THE ROUTE IF THE CELLS DO NOT LAST. The measured canine "
     "path upward is bendamustine lymphodepletion before infusion (880 -> 310 cells/uL in 11 dogs, no dose-limiting "
     "toxicity, 8 of 11 with a nodal fall, PMID 42969556); until an agent carries it, this route is open."),
)


def _affected(b, i_escape: int, stratum: str, reach) -> list:
    """Which agents of this programme ever lose coverage BECAUSE of this route: for every reachable combination containing it,
    the same combination without it is scored, and any agent that covers the second but not the first is named. Testing the
    route alone is not enough, because a dual-target CAR-T is defeated only by losing both antigens, so a single antigen loss
    looks harmless on its own while being half of a defeating conjunction. Empty means the programme uses no agent the route
    can defeat in any combination, which is NOT APPLICABLE rather than CLOSED."""
    s = b[stratum]
    rows = {tuple(r): k for k, r in enumerate(s["mem"])}
    hit = set()
    for k, r in enumerate(s["mem"]):
        if not (r[i_escape] and reach[k]):
            continue
        without = list(r)
        without[i_escape] = False
        k0 = rows[tuple(without)]
        for j, n in enumerate(b["names"]):
            if s["cover"][k0][j] > s["cover"][k][j]:
                hit.add(n)
    return sorted(hit)


def table(ip: str, programme, *, site: str = SYSTEMIC, clonal: bool = True, end: str = "high", unsourced: float = 0.1,
          car_keep: float = 0.60, tox_scale=1.0, derived: bool = True, agent_objs=None) -> dict:
    """One row per route, at the central estimate of every input. `tox_scale` may be a scalar or a per-agent column vector."""
    b = M._build(ip, (), agents=list(programme), derived_loads=derived, comp=site, agent_objs=agent_objs)
    stratum = "clonal" if clonal else "wt"
    s = b[stratum]
    scale = tox_scale if isinstance(tox_scale, np.ndarray) else np.full((len(b["names"]), 1), float(tox_scale))
    load = b["load"] * scale
    totals = load.sum(axis=0)
    cuts = np.where(totals > 1.0, 1.0 / np.maximum(totals, 1e-12), 1.0)
    factor = np.array([cuts[load[i] > 0].min() if (load[i] > 0).any() else 1.0 for i in range(load.shape[0])])
    kill = b["full"] * factor
    kill_exh = np.where(b["is_car"], kill * car_keep, kill)
    rates = []
    for kind, value in zip(b["rest_kinds"], b["rest_values"]):
        if kind == R.FRACTION:
            rates.append(value)
        elif kind == R.GENE_LOSS:
            rates.append(R.MU_PER_BP_PER_DIVISION[end] * (1000.0 if end == "high" else 300.0))
        elif kind == R.POINT:
            rates.append(R.MU_PER_BP_PER_DIVISION[end] / 3.0)
        else:
            rates.append(unsourced)
    if not clonal:
        rates.append(R.MU_PER_BP_PER_DIVISION[end] * (1000.0 if end == "high" else 300.0))
    reach = (np.log(R.division_budget()) + s["mem"] @ np.log(np.array(rates))) >= 0.0
    margin = np.where(s["has_exh"], s["cover"] @ kill_exh, s["cover"] @ kill) - G.GROWTH_PER_DAY

    members = list(b["rest"]) + ([] if clonal else [None])
    rows = []
    for i, e in enumerate(members):
        name = e.name if e is not None else "TP53 loss arising de novo"
        here = s["mem"][:, i]
        if not reach[here].any():
            rows.append({"route": name, "status": NOT_REACHABLE, "worst_margin": None,
                         "why": "expected cells carrying it over the whole division budget is under one"})
            continue
        hit = _affected(b, i, stratum, reach)
        worst = float(margin[here & reach].min())
        if not hit:
            rows.append({"route": name, "status": NOT_APPLICABLE, "worst_margin": round(worst, 4),
                         "why": "this programme uses no agent the route defeats"})
            continue
        rows.append({"route": name, "status": CLOSED if worst > 0 else OPEN, "worst_margin": round(worst, 4),
                     "why": "loses " + ", ".join(hit), "carried_by": [n for j, n in enumerate(b["names"])
                                                                     if s["cover"][np.argmax(here & reach)][j] > 0]})
    base_row = int(np.argmax(~s["mem"].any(axis=1)))       # the combination with no de-novo route added
    base_margin = float(margin[base_row])
    for name in [e.name for e in M.J._escapes(ip) if R.basis_for(e.name)[0] == R.PRESENT]:
        rows.append({"route": name, "status": CLOSED if base_margin > 0 else OPEN,
                     "worst_margin": round(base_margin, 4),
                     "why": "present in every dog from the start, so it is inside every combination scored; the margin shown "
                            "is the starting state, before any de-novo route is added"})
    for agent in b["names"]:
        for key, (kind, why) in _gates().items():
            if key.split(" (")[0].lower() in agent.lower():
                rows.append({"route": "%s: %s" % (agent, kind), "status": NOT_A_KILL_TEST, "worst_margin": None, "why": why})
                break
    for name, why in STRUCTURAL:
        rows.append({"route": name, "status": NOT_A_KILL_TEST, "worst_margin": None, "why": why})
    for name, why in UNMODELLED:
        if any("CAR-T" in n for n in b["names"]):
            rows.append({"route": name, "status": OPEN, "worst_margin": None, "why": why})
    return {"lineage": ip, "site": "brain" if site == CNS else "body", "TP53 clonal": clonal, "mutation-rate end": end,
            "programme": list(programme), "death_probability": SV.death_probability(programme),
            "closes": bool(margin[reach].min() > 0) and not any(r["status"] == OPEN for r in rows),
            "closes_on_the_scored_routes": bool(margin[reach].min() > 0),
            "worst_margin": round(float(margin[reach].min()), 4),
            "rows": rows,
            "counts": {k: sum(1 for r in rows if r["status"] == k)
                       for k in (CLOSED, OPEN, NOT_APPLICABLE, NOT_REACHABLE, NOT_A_KILL_TEST)}}


def robustness(ip: str, programme, *, site: str = SYSTEMIC, clonal: bool = True, n: int = 2000, seed: int = 20261230,
               car_keep: str | float = "modelled", tox_prior: str = "derived", derived: bool = True) -> dict:
    """Share of the swept input space in which EACH DISCRETE VERDICT still holds, route by route. This is a statement about
    the inputs, not about a dog: it says how much of the defensible range of each unknown the route's verdict survives, and it
    is reported beside the discrete verdict, never in place of it."""
    rng = np.random.default_rng(seed)
    b = M._build(ip, (), agents=list(programme), derived_loads=derived, comp=site)
    s = b["clonal" if clonal else "wt"]
    nu = M.n_unsourced_for(b)
    lo, hi = np.log10(M.UNSOURCED_BOUNDS)
    draws = {"unsourced": 10 ** rng.uniform(lo, hi, (n, nu)),
             "mu": 10 ** rng.uniform(*np.log10(list(R.MU_PER_BP_PER_DIVISION.values())[:2]), n)
             if False else 10 ** rng.uniform(np.log10(R.MU_PER_BP_PER_DIVISION["low"]),
                                             np.log10(R.MU_PER_BP_PER_DIVISION["high"]), n),
             "target": 10 ** rng.uniform(np.log10(300.0), np.log10(1000.0), n),
             "tox": M._tox_draws(rng, n, b, tox_prior),
             "car_keep": M._car_keep_draws(rng, n, car_keep)}
    members = list(b["rest"]) + ([] if clonal else [None])
    held = np.zeros(len(members)); seen = np.zeros(len(members)); whole = 0
    for i in range(n):
        load = b["load"] * draws["tox"][i][:, None]
        totals = load.sum(axis=0)
        cuts = np.where(totals > 1.0, 1.0 / np.maximum(totals, 1e-12), 1.0)
        factor = np.array([cuts[load[k] > 0].min() if (load[k] > 0).any() else 1.0 for k in range(load.shape[0])])
        kill = b["full"] * factor
        kill_exh = np.where(b["is_car"], kill * draws["car_keep"][i], kill)
        rates, j = [], 0
        for kind, value in zip(b["rest_kinds"], b["rest_values"]):
            if kind == R.FRACTION:
                rates.append(value)
            elif kind == R.GENE_LOSS:
                rates.append(draws["mu"][i] * draws["target"][i])
            elif kind == R.POINT:
                rates.append(draws["mu"][i] / 3.0)
            else:
                rates.append(draws["unsourced"][i, j]); j += 1
        if not clonal:
            rates.append(draws["mu"][i] * draws["target"][i])
        reach = (np.log(R.division_budget()) + s["mem"] @ np.log(np.array(rates))) >= 0.0
        margin = np.where(s["has_exh"], s["cover"] @ kill_exh, s["cover"] @ kill) - G.GROWTH_PER_DAY
        whole += int(margin[reach].min() > 0)
        for k in range(len(members)):
            here = s["mem"][:, k] & reach
            if not here.any():
                continue
            seen[k] += 1
            held[k] += int(margin[here].min() > 0)
    return {"n": n, "note": "share of the sampled input space, not a probability for a dog",
            "whole_programme": whole / n,
            "per_route": {(e.name if e is not None else "TP53 loss arising de novo"):
                          (None if seen[k] == 0 else held[k] / seen[k]) for k, e in enumerate(members)},
            "share_of_draws_route_is_reachable": {(e.name if e is not None else "TP53 loss arising de novo"): seen[k] / n
                                                  for k, e in enumerate(members)}}
