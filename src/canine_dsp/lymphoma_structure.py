"""Two structural assumptions tested directly, instead of being replaced by a richer model that the data cannot feed
(section M.43).

The user asked whether a Lotka-Volterra formulation should carry drug and disease interactions, and whether a Markov or hidden
semi-Markov formulation should carry the latent states. Both are the right instinct about the shape of the problem. Neither is
built here, and each refusal comes with a count or a proof rather than an opinion.

1. INTERACTIONS. A Lotka-Volterra system over this programme needs an interaction coefficient for every ordered pair it
   contains. The reported T-cell programme carries 6 agents and the escape ladder defines at least 4 competing subclones
   (TP53-lost, antigen-low, efflux-high, nucleoside-activation-lost), which is 6x6 agent-agent cross-effects, 4x4 clone-clone
   competition and 6x4 agent-clone selectivity: about 76 coefficients, NONE of which is measured in dogs, for a model whose
   verdict currently rests on 3 measured kill rates. That trades a stated assumption for 76 invented constants, which is the
   failure this project spent the day removing. What IS worth doing is testing the assumption the interactions would replace:
   closure has always assumed the kills ADD. `additivity_sweep` replaces addition with a one-parameter family that runs from
   full addition to winner-takes-all, and reports where the verdict breaks.

2. LATENT STATES. Movement between compartments conserves cells, so in the sum of the compartment equations every transition
   term cancels: if every compartment is declining, the total declines whatever the transition rates are, and the Markov
   structure cannot change a closure verdict. That argument has ONE exception, and it is exactly the case this line already
   models: a compartment that NO agent in the programme kills. A dormant cell is not killed by a division-gated agent at all, so
   its equation has no negative term, the cancellation does not help, and the chain's rates decide whether the reservoir drains.
   `core/lymphoma_dormancy.py` already solves that case exactly (the dominant eigenvalue of the 2x2 awake/dormant system, swept
   over the dwell time). `latent_state_check` confirms the general claim numerically on the three-compartment chain
   (awake / dormant / sanctuary) and names which compartment, if any, has no killing term.
"""

from __future__ import annotations

import numpy as np

from . import lymphoma_escape_rates as R
from . import lymphoma_unknowns_mc as M
from .core import lymphoma_grounded as G
from .core.lymphoma_catalogue import SYSTEMIC

#: q = 1 is full addition; q -> infinity is winner-takes-all. The combined kill of a route's covering agents is
#: (sum_i k_i^q)^(1/q), which is >= max_i k_i and <= sum_i k_i for q >= 1.
ADDITIVITY_SWEEP = (1.0, 1.25, 1.5, 2.0, 3.0, 5.0, 10.0, float("inf"))


def _combine(k: np.ndarray, q: float) -> np.ndarray:
    """Row-wise combination of each route's agent kills under the additivity exponent q."""
    if q == float("inf"):
        return k.max(axis=1)
    return (np.power(k, q).sum(axis=1)) ** (1.0 / q)


def additivity_sweep(ip: str, doses: dict, *, site: str = SYSTEMIC, clonal: bool = True, end: str = "high",
                     unsourced: float = 0.1, car_keep: float = 0.60, derived: bool = True, tox_scale=1.0) -> dict:
    """Worst-route margin as the combination rule moves from full addition to winner-takes-all. If the verdict survives at
    q = infinity, the programme does not depend on the kills adding, and interaction coefficients cannot overturn it."""
    names = [n for n, v in doses.items() if v > 1e-6]
    f = np.array([doses[n] for n in names])
    b = M._build(ip, (), agents=names, derived_loads=derived, comp=site)
    s = b["clonal" if clonal else "wt"]
    scale = tox_scale if isinstance(tox_scale, np.ndarray) else np.full((len(names), 1), float(tox_scale))
    load = (b["load"] * scale) * f[:, None]
    totals = load.sum(axis=0)
    if (totals > 1.0 + 1e-9).any():                       # keep the comparison inside the budget
        cuts = np.where(totals > 1.0, 1.0 / np.maximum(totals, 1e-12), 1.0)
        f = f * np.array([cuts[load[i] > 0].min() if (load[i] > 0).any() else 1.0 for i in range(load.shape[0])])
    kill = b["full"] * f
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
    cover = s["cover"][reach]
    exh = s["has_exh"][reach]
    per_route = np.where(exh[:, None], cover * kill_exh, cover * kill)
    out, penalty = {}, {}
    for q in ADDITIVITY_SWEEP:
        m = _combine(per_route, q) - G.GROWTH_PER_DAY
        key = "winner-takes-all" if q == float("inf") else f"q={q:g}"
        out[key] = round(float(m.min()), 4)
        penalty[key] = round(float(np.minimum(m, 0.0).sum()), 4)
    return {"lineage": ip, "site": "brain" if site != SYSTEMIC else "body", "TP53 clonal": clonal,
            "worst_margin_by_combination_rule": out, "summed_shortfall_by_combination_rule": penalty,
            "survives_winner_takes_all": out["winner-takes-all"] > 0,
            "note": "q=1 is full addition, the engine's standing assumption; q=inf credits only the single strongest agent on "
                    "each route. A verdict that holds at q=inf cannot be overturned by interaction terms, because no "
                    "interaction can make a combination weaker than its strongest member acting alone"}


def latent_state_check(ip: str, doses: dict, *, clonal: bool = True, end: str = "high", unsourced: float = 0.1,
                       car_keep: float = 0.60, derived: bool = True,
                       dwell_days=(1.0, 10.0, 100.0), awake_fraction=(0.05, 0.20, 0.40)) -> dict:
    """Does carrying the latent states as a Markov chain change the closure verdict? Builds the three-compartment generator
    (awake / dormant / sanctuary) under this programme and reports the dominant eigenvalue over the swept dwell times, beside
    the compartment-by-compartment rates. The cancellation argument says the chain cannot flip a verdict where every
    compartment declines; the sweep is what shows whether one does not."""
    names = [n for n, v in doses.items() if v > 1e-6]
    f = np.array([doses[n] for n in names])
    pool = M.agent_pool(ip)
    from .core.lymphoma_catalogue import CNS
    cns_pool = M.agent_pool(ip, CNS)
    kills = {"awake": 0.0, "dormant": 0.0, "sanctuary": 0.0}
    for nm, d in zip(names, f):
        a = pool[nm]
        k = a.effective_kill * d * (car_keep if "CAR-T" in nm else 1.0)
        kills["awake"] += k
        if not getattr(a, "division_gated", True):
            kills["dormant"] += k
        if nm in cns_pool:                                 # the same agent, scored with the brain's own access and duty
            b = cns_pool[nm]
            kills["sanctuary"] += b.effective_kill * d * (car_keep if "CAR-T" in nm else 1.0)
    g = G.GROWTH_PER_DAY
    rows = {}
    worst = -9e9
    for dwell in dwell_days:
        for fa in awake_fraction:
            b_rate = 1.0 / dwell                           # awake -> dormant
            a_rate = b_rate * fa / (1.0 - fa)              # dormant -> awake, holding the awake share at fa
            seed = G.CNS_SEED_FRACTION / max(dwell, 1e-9) if hasattr(G, "CNS_SEED_FRACTION") else 0.0
            A = np.array([[g - kills["awake"] - b_rate - seed, a_rate, 0.0],
                          [b_rate, -kills["dormant"] - a_rate, 0.0],
                          [seed, 0.0, g - kills["sanctuary"]]])
            lam = float(np.linalg.eigvals(A).real.max())
            rows[f"dwell {dwell:g} d, awake {fa:g}"] = round(lam, 4)
            worst = max(worst, lam)
    no_kill = [c for c, v in kills.items() if v <= 1e-12]
    return {"lineage": ip, "per_compartment_kill_per_day": {k: round(v, 4) for k, v in kills.items()},
            "growth_per_day": g,
            "compartments_with_no_killing_term": no_kill,
            "dominant_rate_by_sweep": rows, "worst_dominant_rate": round(worst, 4),
            "verdict_unchanged": worst < 0.0,
            "note": "the chain cannot flip a verdict where every compartment declines, because transitions conserve cells and "
                    "cancel in the sum; it decides the verdict only for a compartment with no killing term at all"}


def search_under_winner_takes_all(ip: str, *, site: str = SYSTEMIC, clonal: bool = True, end: str = "high",
                                  unsourced: float = 0.1, car_keep: float = 0.60, death_cap: float = 0.10,
                                  derived: bool = True, max_agents: int = 8) -> dict:
    """Is there a survivable programme that closes even if the kills do NOT add -- if each route is credited only its single
    strongest surviving agent? This is the strongest possible statement against interaction terms: no interaction can make a
    combination weaker than its best member alone, so a programme that closes here closes under every interaction model."""
    from . import lymphoma_corner_search as C
    from . import lymphoma_survivability as SV
    pool = [n for n in M.agent_pool(ip, site) if n not in C.THEORETICAL and SV.death_probability([n]) <= death_cap]
    chosen: list = []
    best = None
    for _ in range(max_agents):
        cand = []
        for n in pool:
            if n in chosen:
                continue
            trial = chosen + [n]
            if SV.death_probability(trial) > death_cap:
                continue
            r = additivity_sweep(ip, {x: 1.0 for x in trial}, site=site, clonal=clonal, end=end, unsourced=unsourced,
                                 car_keep=car_keep, derived=derived)
            # drive the greedy on the SUMMED shortfall, which has a gradient where the worst margin is pinned at -growth
            cand.append((r["summed_shortfall_by_combination_rule"]["winner-takes-all"],
                         r["worst_margin_by_combination_rule"]["winner-takes-all"], n))
        if not cand:
            break
        cand.sort(reverse=True)
        score, worst_m, n = cand[0]
        if best is not None and score <= best:
            break
        chosen, best = chosen + [n], score
        if worst_m > 0:
            break
    r = additivity_sweep(ip, {x: 1.0 for x in chosen}, site=site, clonal=clonal, end=end, unsourced=unsourced,
                         car_keep=car_keep, derived=derived)
    return {"lineage": ip, "site": "brain" if site != SYSTEMIC else "body", "programme": chosen,
            "worst_margin_winner_takes_all": r["worst_margin_by_combination_rule"]["winner-takes-all"],
            "worst_margin_additive": r["worst_margin_by_combination_rule"]["q=1"],
            "closes_without_additivity": r["worst_margin_by_combination_rule"]["winner-takes-all"] > 0,
            "death_probability": SV.death_probability(chosen)}


def stored_programme_under_each_additivity(ip: str, comp=None, *, clonal: bool = True, end: str = "high") -> dict:
    """The REPORTED programme's worst-route margin under each member of the additivity family (section M.46). M.43 asked this
    of the optimizer's solution; the caveat only bites if it is applied to the number that is actually published, which is the
    stored programme, at its stored doses and at each agent's own posterior loads."""
    from . import lymphoma_corner_search as C
    from . import lymphoma_sustained as S
    comp = SYSTEMIC if comp is None else comp
    doses = S.REPORTED_PROGRAMME[(ip, comp)]
    sc = C.scale_vector(C.posterior_ratios(ip, site=comp), list(doses))
    r = additivity_sweep(ip, doses, site=comp, clonal=clonal, end=end, tox_scale=sc)
    return {"lineage": ip, "site": r["site"], "margins": r["worst_margin_by_combination_rule"],
            "survives_winner_takes_all": r["survives_winner_takes_all"]}
