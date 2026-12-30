"""Closing the whole space, not a share of it: a survivable programme for every corner (section M.41).

The user, on another line and meant for all three: naming a measurement that would settle something is not an answer, and
neither is a partial share of the space. So for each lineage, each TP53 stratum, each end of the mutation-rate bracket and each
reading of the toxicity loads, this searches the catalogue for a programme that (a) closes every reachable escape combination,
(b) stays inside every organ-axis budget after de-rating, and (c) keeps the probability of killing or maiming the dog under a
stated cap (`lymphoma_survivability.DEATHS`). A corner that no real combination can close is named, with the reason.

ALGORITHM, stated plainly: greedy forward selection with a swap pass, not an exhaustive search. 26 agents give 67 million
subsets, so the search starts from the empty programme and repeatedly adds the agent that most improves the worst margin over
all reachable escape combinations, refusing any agent that would breach the death cap, until the programme closes or nothing
improves it; then it tries removing each agent in turn, keeping the removal if the programme still closes. Greedy can miss an
optimum, so a programme it finds is a WITNESS that the corner closes, and a corner it fails to close is reported as "not closed
by this search", never as "cannot be closed".
"""

from __future__ import annotations

import numpy as np

from . import lymphoma_escape_rates as R
from . import lymphoma_survivability as SV
from . import lymphoma_unknowns_mc as M
from .core import lymphoma_grounded as G
from .core.lymphoma_catalogue import SYSTEMIC

#: Agents whose stored toxicity load has NO backing at all (section M.41 `lymphoma_survivability.not_derivable`). Excluding
#: them answers: what closes if an agent may only be used when its organ cost is derived from data?
UNBACKED_LOAD = ("cytarabine CRI (q7d)", "tandem CD19/CD20 CAR-T", "anti-CD20 monoclonal antibody")

#: Agents that exist only as a specification and have no clinical evidence of the mechanism anywhere: excluded under rule 13.
THEORETICAL = ("persistence-engineered canine-binder CAR-T (specification)", "CD5/CD52-directed cellular effector")


_FULL: dict = {}


def full_space(ip: str, derived: bool = True, site: str = SYSTEMIC) -> dict:
    """Build the coverage and reachability machinery ONCE for the whole catalogue of this lineage, so a programme is just a
    subset mask over it. Rebuilding per candidate made the search quadratic and slow."""
    key = (ip, derived, site)
    if key not in _FULL:
        names = [n for n in M.agent_pool(ip, site) if n not in THEORETICAL]
        _FULL[key] = M._build(ip, (), agents=names, derived_loads=derived, comp=site)
        _FULL[key]["index"] = {n: i for i, n in enumerate(names)}
    return _FULL[key]


def _mask(b, names):
    m = np.zeros(len(b["names"]), dtype=bool)
    for n in names:
        m[b["index"][n]] = True
    return m


def _scale_label(tox_scale):
    """A per-agent vector cannot go in a report field as a number, so name what it is."""
    import numpy as _np
    if isinstance(tox_scale, _np.ndarray):
        return "per-agent posterior 97.5th percentile (x%.2f to x%.2f)" % (float(tox_scale.min()), float(tox_scale.max()))
    return tox_scale


def _score(b, names, clonal, end, tox_scale, unsourced, car_keep):
    """(closed, worst margin, graded penalty). The penalty sums the shortfall over every reachable escape combination, so the
    greedy step has a gradient even where the worst margin is pinned at -growth."""
    m = _mask(b, names)
    load = b["load"] * tox_scale
    load[~m] = 0.0
    totals = load.sum(axis=0)
    cuts = np.where(totals > 1.0, 1.0 / np.maximum(totals, 1e-12), 1.0)
    factor = np.array([cuts[load[i] > 0].min() if (load[i] > 0).any() else 1.0 for i in range(load.shape[0])])
    kill = b["full"] * factor * m
    kill = np.where(b["is_car"], kill * car_keep, kill)
    kill_exh = kill
    s = b["clonal" if clonal else "wt"]
    rates = _rates(b, end, unsourced, clonal)
    reach = (np.log(R.division_budget()) + s["mem"] @ np.log(rates)) >= 0.0
    margin = np.where(s["has_exh"][:, None], s["cover"] @ kill_exh[:, None], s["cover"] @ kill[:, None]).ravel() \
        - G.GROWTH_PER_DAY
    mr = margin[reach]
    return bool(mr.min() > 0.0), float(mr.min()), float(np.minimum(mr, 0.0).sum())


def _rates(b, end, unsourced, clonal):
    out, j = [], 0
    for kind, value in zip(b["rest_kinds"], b["rest_values"]):
        if kind == R.FRACTION:
            out.append(value)
        elif kind == R.GENE_LOSS:
            out.append(R.MU_PER_BP_PER_DIVISION[end] * (1000.0 if end == "high" else 300.0))
        elif kind == R.POINT:
            out.append(R.MU_PER_BP_PER_DIVISION[end] / 3.0)
        else:
            out.append(unsourced); j += 1
    if not clonal:
        out.append(R.MU_PER_BP_PER_DIVISION[end] * (1000.0 if end == "high" else 300.0))
    return np.array(out)


def _evaluate(ip, names, clonal, end, tox_scale, unsourced, car_keep, derived):
    b = M._build(ip, (), agents=list(names), derived_loads=derived)
    return M._closes(b, clonal, R.MU_PER_BP_PER_DIVISION[end], 1000.0 if end == "high" else 300.0,
                     np.full(M.n_unsourced_for(b), unsourced), np.full(len(b["names"]), tox_scale), car_keep)


def search(ip: str, *, clonal: bool, end: str = "high", tox_scale: float = 1.0, unsourced: float = 0.1,
           car_keep: float = 0.60, death_cap: float = SV.DEATH_CAP_DEFAULT, derived: bool = True,
           max_agents: int = 9, beam: int = 4, exclude=(), site: str = SYSTEMIC) -> dict:
    """Find a survivable programme that closes this corner, or report that this search could not."""
    b = full_space(ip, derived, site)
    pool = [n for n in b["index"] if not any(x.lower() in n.lower() for x in exclude)]
    frontier = [((), -9.9, -9e9)]
    best = None
    for _ in range(max_agents):
        cand = {}
        for names, _, _ in frontier:
            for n in pool:
                if n in names:
                    continue
                trial = tuple(sorted(names + (n,)))
                if trial in cand or SV.death_probability(trial) > death_cap:
                    continue
                ok, worst, pen = _score(b, trial, clonal, end, tox_scale, unsourced, car_keep)
                cand[trial] = (ok, worst, pen)
                if ok and (best is None or len(trial) < len(best)):
                    best = trial
        if best is not None or not cand:
            break
        frontier = [(t, v[1], v[2]) for t, v in sorted(cand.items(), key=lambda kv: (-kv[1][2], -kv[1][1]))[:beam]]
    if best is None:
        top = max(cand.values(), key=lambda v: v[1]) if cand else (False, -9.9, 0.0)
        names = frontier[0][0] if frontier else ()
        return {"lineage": ip, "TP53 clonal": clonal, "mutation-rate end": end, "toxicity loads x": _scale_label(tox_scale),
                "closed": False, "worst_margin": round(top[1], 4), "programme": list(names),
                "death_probability": SV.death_probability(names), "death_cap": death_cap,
                "total_load_at_full_dose": round(_total_load(ip, names, derived, site), 3)}
    for n in list(best):                                   # drop any agent the programme does not need
        rest = tuple(x for x in best if x != n)
        if rest and _score(b, rest, clonal, end, tox_scale, unsourced, car_keep)[0]:
            best = rest
    ok, worst, _ = _score(b, best, clonal, end, tox_scale, unsourced, car_keep)
    return {"lineage": ip, "site": "brain" if site != SYSTEMIC else "body", "TP53 clonal": clonal, "mutation-rate end": end, "toxicity loads x": _scale_label(tox_scale),
            "closed": True, "worst_margin": round(worst, 4), "programme": list(best),
            "death_probability": SV.death_probability(best), "death_cap": death_cap,
            "total_load_at_full_dose": round(_total_load(ip, best, derived, site), 3)}


def _total_load(ip, names, derived, site=SYSTEMIC):
    if not names:
        return 0.0
    b = full_space(ip, derived, site)
    return float(b["load"][_mask(b, names)].sum(axis=0).max())


def every_corner(*, death_cap: float = SV.DEATH_CAP_DEFAULT, car_keep: float = SV.__dict__.get("_", 0.60),
                 tox_scales=(1.0, 2.0), derived: bool = True) -> list:
    """The whole space: both lineages x TP53 x mutation-rate end x each reading of the toxicity loads."""
    out = []
    for ip in ("B", "T"):
        for clonal in (False, True):
            for end in ("low", "high"):
                for ts in tox_scales:
                    out.append(search(ip, clonal=clonal, end=end, tox_scale=ts, car_keep=0.60,
                                      death_cap=death_cap, derived=derived))
    return out


# ---------------------------------------------------------------------------------------------------------------------------
# Is the open corner a state a real dog can be in? (section M.42)
#
# The one corner this search leaves open is defined by `tox_scale = 2.0`: every organ load twice the catalogued value. That
# factor is a PRIOR BOUND chosen for safety, not a measured state, and a bound chosen for safety is not the same as a tumour a
# dog can actually have. So before searching further, the factor is tested against the counts the loads were derived from: for
# each agent carrying the corner, what posterior probability does its own trial give to a load twice the stored one, and what is
# the largest load its trial still allows? If the corner needs loads the data exclude, the corner is not occupiable and the
# search does not have to close it.
# ---------------------------------------------------------------------------------------------------------------------------

def occupiable(agent_names, scale: float = 2.0, n: int = 200_000, seed: int = 20261230) -> dict:
    """Posterior probability that every named agent's anchored load is at least `scale` times its stored value, with the per
    agent 97.5th percentile load. Agents with no anchor in any species are reported separately: a class assumption cannot
    exclude anything, so it is never counted as evidence that the corner is reachable."""
    rng = np.random.default_rng(seed)
    per, unanchored, joint = {}, [], np.ones(n, dtype=bool)
    for name in agent_names:
        loads = SV.derived_loads_for(name)
        hit = None
        for axis, stored in loads.items():
            kn = SV.counts_for(name, getattr(axis, "name", axis))
            if kn and stored > 0:
                hit = (getattr(axis, "name", axis), stored, kn)
                break
        if hit is None:
            unanchored.append(name)
            continue
        axis, stored, (k, m) = hit
        drawn = rng.beta(k + SV.BETA_JEFFREYS, m - k + SV.BETA_JEFFREYS, n) / SV.RULE_REVERSIBLE_CAP
        ratio = drawn / stored
        per[name] = {"axis": axis, "stored_load": stored, "counts": (k, m),
                     "p_at_least_scale": float((ratio >= scale).mean()),
                     "load_p97_5": float(np.quantile(drawn, 0.975)),
                     "ratio_p97_5": float(np.quantile(ratio, 0.975))}
        joint &= ratio >= scale
    return {"scale": scale, "per_agent": per, "unanchored": unanchored,
            "p_all_at_least_scale": float(joint.mean()),
            "occupiable": bool(joint.mean() > 1e-4),
            "max_anchored_ratio_p97_5": max([v["ratio_p97_5"] for v in per.values()], default=float("nan"))}


def posterior_ratios(ip: str, derived: bool = True, q: float = 0.975, n: int = 200_000, seed: int = 20261230,
                     site: str = SYSTEMIC) -> dict:
    """{agent name: load multiplier at the `q` quantile of its own posterior}, over the whole catalogue of this lineage."""
    vec, notes = posterior_bound_scale(ip, derived, q, n, seed, site)
    b = full_space(ip, derived, site)
    return {name: float(vec[i, 0]) for i, name in enumerate(b["names"])}


def scale_vector(ratios: dict, names, default: float = 1.0):
    """A per-agent column vector for a programme, from the catalogue-wide ratios."""
    return np.array([[ratios.get(n, default)] for n in names])


def posterior_bound_scale(ip: str, derived: bool = True, q: float = 0.975, n: int = 200_000, seed: int = 20261230,
                          site: str = SYSTEMIC):
    """Per-agent load multipliers at the `q` quantile of each agent's OWN posterior, in place of a flat factor. An agent with
    an anchor gets the ratio its trial supports (mostly BELOW 1: linear de-rating and the stored judgement both overcharge);
    an agent with a class assumption and no anchor anywhere gets the top of its class range; an agent with neither keeps 1.0,
    which is the stored judgement and is flagged, not hidden."""
    rng = np.random.default_rng(seed)
    b = full_space(ip, derived, site)
    out = np.ones((len(b["names"]), 1))
    notes = {}
    for i, name in enumerate(b["names"]):
        anchored = False
        for axis in b["axis_names"][i]:
            kn = SV.counts_for(name, axis)
            if not kn:
                continue
            stored = b["load"][i, b["axis_order"].index(axis)]
            if stored <= 0:
                continue
            k, m = kn
            drawn = rng.beta(k + SV.BETA_JEFFREYS, m - k + SV.BETA_JEFFREYS, n) / SV.RULE_REVERSIBLE_CAP
            out[i, 0] = float(np.quantile(drawn, q) / stored)
            notes[name] = "anchored on %d of %d (%s), x%.2f" % (k, m, axis, out[i, 0])
            anchored = True
            break
        if anchored:
            continue
        for key, (lo, hi, _why) in SV.CLASS_ASSUMPTION.items():
            if key.split(" (")[0].lower() in name.lower():
                peak = max(b["load"][i].max(), 1e-9)
                out[i, 0] = hi / peak
                notes[name] = "class assumption at its ceiling, x%.2f" % out[i, 0]
                break
        else:
            if b["load"][i].max() > 0:
                notes[name] = "stored judgement, no anchor: kept at x1.00"
    return out, notes
