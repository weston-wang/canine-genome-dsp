"""Dose as a decision variable: the closure question as a constrained optimization, with shadow prices (section M.43).

The user (2026-12-30): *"I think you are doing a naive brute force search approach the axes right now right? Should this be
treated as a constrained numerical optimization problem..."*. He is right about the shape. Up to M.42 the dose of each agent was
not a variable at all: the engine charged every agent at FULL dose, then, if an organ was oversubscribed, cut every agent on
that organ by the same factor 1/L_j. That is a feasibility repair, not an optimization, and it has a specific blind spot: it
cannot shift budget BETWEEN agents on the same organ, so it never finds the mix where a cheap agent is given full dose and an
expensive one is backed off.

WHAT THIS IS, EXACTLY. For a fixed set of agents the problem is a LINEAR PROGRAM, because kill is linear in dose and each organ
load is linear in dose:

    maximise   t
    subject to t <= sum_{i covers route r} p_i f_i  -  g        for every REACHABLE route combination r
               sum_i L_ij f_i <= 1                             for every organ axis j
               0 <= f_i <= 1

with p_i the agent's full-dose kill per day, L_ij its load on organ j at full dose, g the growth bar. t* > 0 is closure, and t*
is the worst route's margin. Two things follow that the repair rule cannot give:

  * the OPTIMAL dose mix, which is generally not "everyone cut by the same factor";
  * the SHADOW PRICE of each organ budget: the dual variable y_j is the margin per day bought by one more unit of that organ's
    budget. That is the number the user asked for -- what protecting or rescuing an organ is worth -- and it is what says
    whether a marrow rescue, a bladder protectant or a cardioprotectant is worth adding to the programme.

WHAT IS *NOT* CLAIMED. Linearity of kill in dose is the engine's own convention, not a measurement; where a canine dose-response
exists it is sigmoid, so the LP's interior solutions are a first-order statement. The death ledger is NOT in the LP: a fatal
event with no known dose threshold (rabacfosadine's pulmonary fibrosis) cannot be bought down by dose, so it stays a constraint
on the SET of agents, checked outside. The agent set is therefore still combinatorial; the LP is the inner solve over doses.
"""

from __future__ import annotations

import numpy as np
from scipy.optimize import linprog

from . import lymphoma_corner_search as C
from . import lymphoma_escape_rates as R
from . import lymphoma_survivability as SV
from . import lymphoma_unknowns_mc as M
from .core import lymphoma_grounded as G
from .core.lymphoma_catalogue import SYSTEMIC


def dose_lp(ip: str, agents, *, clonal: bool = True, end: str = "high", unsourced: float = 0.1, car_keep: float = 0.60,
            site: str = SYSTEMIC, derived: bool = True, tox_scale=1.0, agent_objs=None, budget=None) -> dict:
    """Solve the max-min-margin LP over continuous doses for this agent set. Returns the doses, the worst route's margin, and
    the shadow price of every organ budget."""
    b = M._build(ip, (), agents=list(agents), derived_loads=derived, comp=site, agent_objs=agent_objs)
    s = b["clonal" if clonal else "wt"]
    scale = tox_scale if isinstance(tox_scale, np.ndarray) else np.full((len(b["names"]), 1), float(tox_scale))
    load = b["load"] * scale
    p = np.where(b["is_car"], b["full"] * car_keep, b["full"])
    p_noexh = b["full"]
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
    cover = s["cover"][reach]
    exh = s["has_exh"][reach]
    # variables: [f_1..f_n, t]; maximise t  ->  minimise -t
    n = len(b["names"])
    kills = np.where(exh[:, None], cover * p, cover * p_noexh)         # per route, each agent's contribution at full dose
    A_ub = np.hstack([-kills, np.ones((kills.shape[0], 1))])          # t - sum p_i f_i <= -g
    b_ub = np.full(kills.shape[0], -G.GROWTH_PER_DAY)
    A_org = np.hstack([load.T, np.zeros((load.shape[1], 1))])         # sum_i L_ij f_i <= budget_j
    # Section M.50: an organ's budget is not always 1. Where the DISEASE itself consumes part of the organ -- a marrow
    # infiltrated at diagnosis is the case in this line -- the drug may only have what is left, and scoring the two side by
    # side instead of drawing them together is the error the histiocyte line found at its own marrow site. `budget` is
    # {Organ: share still available}, defaulting to 1.0 for every organ not named.
    # `axis_order` holds axis NAMES as strings, so a budget keyed by the Organ enum would silently match nothing and the
    # constraint would pass without binding -- which is exactly the defect class this section is about. Both forms are
    # accepted and an unrecognised key RAISES rather than being ignored.
    _bud = {getattr(k, "name", k): float(v) for k, v in (budget or {}).items()}
    _unknown = set(_bud) - {getattr(ax, "name", ax) for ax in b["axis_order"]}
    if _unknown:
        raise KeyError("budget names no axis of this programme: %s; axes are %s"
                       % (sorted(_unknown), [getattr(ax, "name", ax) for ax in b["axis_order"]]))
    b_org = np.array([_bud.get(getattr(ax, "name", ax), 1.0) for ax in b["axis_order"]])
    res = linprog(c=np.concatenate([np.zeros(n), [-1.0]]), A_ub=np.vstack([A_ub, A_org]),
                  b_ub=np.concatenate([b_ub, b_org]),
                  bounds=[(0.0, 1.0)] * n + [(None, None)], method="highs")
    if not res.success:
        return {"status": res.message, "closed": False}
    f = res.x[:n]
    t = float(res.x[n])
    duals = -res.ineqlin.marginals                                    # highs returns <= 0 for <= constraints
    organ_price = {ax: float(duals[kills.shape[0] + j]) for j, ax in enumerate(b["axis_order"])}
    binding = [ax for ax, v in organ_price.items() if v > 1e-9]
    return {"lineage": ip, "site": "brain" if site != SYSTEMIC else "body", "TP53 clonal": clonal, "mutation-rate end": end,
            "closed": t > 0.0, "worst_margin": round(t, 4),
            "doses": {nm: round(float(x), 4) for nm, x in zip(b["names"], f)},
            "organ_shadow_price_per_day": {k: round(v, 5) for k, v in organ_price.items()},
            "binding_organs": binding,
            "death_probability": SV.death_probability([nm for nm, x in zip(b["names"], f) if x > 1e-6]),
            "n_routes_scored": int(kills.shape[0])}


def compare_with_the_repair_rule(ip: str, agents, **kw) -> dict:
    """What the LP buys over the engine's equal-cut repair, on the same agents and the same inputs."""
    lp = dose_lp(ip, agents, **kw)
    clonal = kw.get("clonal", True)
    end = kw.get("end", "high")
    site = kw.get("site", SYSTEMIC)
    b = C.full_space(ip, kw.get("derived", True), site)
    ts = kw.get("tox_scale", 1.0)
    if isinstance(ts, np.ndarray):                                    # a per-agent vector for the programme, widened to the pool
        by_name = dict(zip(list(agents), ts[:, 0]))
        ts = np.array([[by_name.get(nm, 1.0)] for nm in b["names"]])
    heur = C._score(b, list(agents), clonal, end, ts, kw.get("unsourced", 0.1), kw.get("car_keep", 0.60))
    return {"lp_worst_margin": lp["worst_margin"], "repair_rule_worst_margin": round(heur[1], 4),
            "gain_per_day": round(lp["worst_margin"] - heur[1], 4), "lp_doses": lp["doses"],
            "organ_shadow_price_per_day": lp["organ_shadow_price_per_day"]}


# ---------------------------------------------------------------------------------------------------------------------------
# The optimizer's own failure mode, carried over from the histiocyte line: maximising at the CENTRAL estimate parks the answer
# exactly on the binding constraint, where any adverse draw breaks it. There the optimized programme survived 7% of the swept
# space against 99.7% for the enumerated one. So an LP answer is not reported until it has been swept.
# ---------------------------------------------------------------------------------------------------------------------------

def verify_over_the_sweep(ip: str, doses: dict, *, site: str = SYSTEMIC, clonal: bool = True, n: int = 2000,
                          seed: int = 20261230, car_keep: str | float = "modelled", tox_prior: str = "derived",
                          derived: bool = True) -> dict:
    """Share of the swept input space in which a FIXED dose vector still closes every reachable route AND keeps every organ
    inside budget. Doses are held at the values the LP chose; the unknowns move."""
    rng = np.random.default_rng(seed)
    names = [n_ for n_, v in doses.items() if v > 1e-6]
    f = np.array([doses[n_] for n_ in names])
    b = M._build(ip, (), agents=names, derived_loads=derived, comp=site)
    s = b["clonal" if clonal else "wt"]
    nu = M.n_unsourced_for(b)
    lo, hi = np.log10(M.UNSOURCED_BOUNDS)
    draws = {"unsourced": 10 ** rng.uniform(lo, hi, (n, nu)),
             "mu": 10 ** rng.uniform(np.log10(R.MU_PER_BP_PER_DIVISION["low"]),
                                     np.log10(R.MU_PER_BP_PER_DIVISION["high"]), n),
             "target": 10 ** rng.uniform(np.log10(300.0), np.log10(1000.0), n),
             "tox": M._tox_draws(rng, n, b, tox_prior),
             "car_keep": M._car_keep_draws(rng, n, car_keep)}
    closed = 0
    inside = 0
    both = 0
    for i in range(n):
        load = (b["load"] * draws["tox"][i][:, None]) * f[:, None]
        ok_budget = bool((load.sum(axis=0) <= 1.0 + 1e-9).all())
        kill = b["full"] * f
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
        ok_close = bool(margin[reach].min() > 0.0)
        closed += ok_close
        inside += ok_budget
        both += ok_close and ok_budget
    return {"n": n, "share_closed": closed / n, "share_inside_budget": inside / n, "share_both": both / n,
            "note": "a statement about the inputs, not a probability for a dog"}


def chance_constrained(ip: str, agents, *, level: float = 0.90, site: str = SYSTEMIC, clonal: bool = True, end: str = "high",
                       car_keep: float = 0.60, unsourced: float = 0.1, derived: bool = True, n: int = 20_000,
                       seed: int = 20261230, agent_objs=None, budget=None) -> dict:
    """Maximise the worst route's margin subject to every organ budget holding in at least `level` of the sampled space, rather
    than at the central estimate.

    Each agent's load enters at the `level` quantile of its OWN posterior multiplier. Because the organ total is a sum of
    independent per-agent draws, the quantile of the sum is BELOW the sum of the quantiles, so this is conservative: the
    realised share is at least `level`, and `verify_over_the_sweep` reports what it actually is."""
    rng = np.random.default_rng(seed)
    b = M._build(ip, (), agents=list(agents), derived_loads=derived, comp=site, agent_objs=agent_objs)
    tox = M._tox_draws(rng, n, b, "derived")
    # The chance constraint is one of two readings the solution has to satisfy. The other is the STORED load, which is a
    # deliberately conservative rule-of-three bound and can be HIGHER than the posterior's 90th percentile for an agent whose
    # trial saw no events. Taking the element-wise maximum makes the dose vector feasible under both, so a programme cannot be
    # feasible only under the reading that flatters it (section M.45, found when the corrected organ filing put two CAR-T
    # products 1.66x over the brain budget at the stored loads while the chance-constrained solve called it feasible).
    scale = np.maximum(np.quantile(tox, level, axis=0)[:, None], 1.0)
    out = dict(dose_lp(ip, agents, clonal=clonal, end=end, unsourced=unsourced, car_keep=car_keep, site=site,
                       derived=derived, tox_scale=scale, agent_objs=agent_objs, budget=budget))
    out["level"] = level
    out["load_quantile_used"] = {nm: round(float(scale[i, 0]), 3) for i, nm in enumerate(b["names"])}
    return out


def price_of_the_mortality_cap(ip: str, *, site: str = SYSTEMIC, clonal: bool = True, end: str = "high",
                               caps=(0.05, 0.10, 0.20, 1.00), car_keep: float = 0.60, derived: bool = True) -> dict:
    """What the death cap costs in margin. Deaths are charged per AGENT and cannot be bought down by dose, so this is a
    discrete price: the best achievable worst-route margin as the cap is relaxed, with the agents the relaxation lets in."""
    ratios = C.posterior_ratios(ip, site=site)
    pool_all = [n for n in M.agent_pool(ip, site) if n not in C.THEORETICAL]
    out = {}
    for cap in caps:
        pool = [n for n in pool_all if SV.death_probability([n]) <= cap]
        lp = dose_lp(ip, pool, clonal=clonal, end=end, car_keep=car_keep, site=site, derived=derived,
                     tox_scale=C.scale_vector(ratios, pool))
        used = {k: v for k, v in lp["doses"].items() if v > 1e-6}
        out[cap] = {"worst_margin": lp["worst_margin"], "death_probability": SV.death_probability(list(used)),
                    "agents": used, "binding_organs": lp["binding_organs"],
                    "organ_shadow_price_per_day": {k: v for k, v in lp["organ_shadow_price_per_day"].items() if v > 0}}
    return out


#: How much of the marrow's capacity the DISEASE has already taken in a dog presenting with marrow involvement, as a prior
#: rather than a point. Stage V (marrow) disease is a recognised stage of canine high-grade lymphoma and the cohort this
#: line's cytarabine toxicity is anchored on was selected for it (PMID 31769013, "dogs with high-grade non-Hodgkin lymphoma
#: with bone marrow or CNS involvement"). No series reports the FRACTION of marrow capacity consumed, so the range is swept:
#: the low end is minimal infiltration detectable on cytology, the high end is the point at which a dog is cytopenic.
MARROW_CONSUMED_BY_DISEASE = (0.10, 0.50)


def with_the_marrow_the_disease_leaves(ip: str, *, site: str = SYSTEMIC, clonal: bool = True, end: str = "high",
                                       consumed=(0.0, 0.15, 0.30, 0.50), level: float = 0.90) -> dict:
    """Section M.50. What a dog ARRIVING with its marrow already partly consumed does to the programme, with the disease's
    own consumption of the organ and the drug load drawn together instead of scored side by side.

    For each share the disease has taken, the chance-constrained dose problem is solved again with the marrow budget reduced
    to what is left. The answer is the dose vector and the margin a dog in that state can actually be given, not a note that
    the stored doses go over."""
    from . import lymphoma_sustained as S
    from .core.lymphoma_toxicity import Organ
    names = list(S.REPORTED_PROGRAMME[(ip, site)])
    rows = []
    for c in consumed:
        r = chance_constrained(ip, names, level=level, site=site, clonal=clonal, end=end,
                               budget={Organ.MARROW: max(1.0 - c, 1e-6)})
        if "doses" not in r:
            rows.append({"disease_took": c, "closed": False, "margin": None, "status": r.get("status")})
            continue
        rows.append({"disease_took": c, "closed": bool(r["closed"]), "margin": r["worst_margin"],
                     "doses": {k: v for k, v in r["doses"].items() if v > 1e-6},
                     "death": r["death_probability"],
                     "marrow_price_per_day": r["organ_shadow_price_per_day"].get(Organ.MARROW, 0.0)})
    worst = [x for x in rows if not x["closed"]]
    return {"lineage": ip, "site": "brain" if site != SYSTEMIC else "body", "prior_on_consumption":
            MARROW_CONSUMED_BY_DISEASE, "rows": rows,
            "closes_at_every_level": not worst,
            "fails_from": worst[0]["disease_took"] if worst else None}
