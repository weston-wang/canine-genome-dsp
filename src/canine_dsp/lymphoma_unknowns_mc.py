"""Monte Carlo over the unknowns that section M.38 left without a number (docs/LYMPH_NODE_STATUS.md section M.39).

The user: "when i hear measurement, to me that means finite outcomes which should be just a computational model and monte carlo".
So an unknown that is BOUNDED is swept instead of being left as "no backing". Each gets a prior with stated bounds; the joint space
is sampled; for each draw the same deterministic test as `lymphoma_escape_rates.reachable_growing` is run (does any reachable
escape combination grow?). The output is the share of the unknown space in which each programme closes, and which unknown decides it.

READ THIS AS A SENSITIVITY STATEMENT (CLAUDE.md rule 12). It is the fraction of a stated prior, not the odds for a dog. The decidable
result is the threshold on the dominant unknown, which `thresholds()` reports.

PRIORS (every bound has a reason; none is fitted to a result):
  six unsourced escape rates   log-uniform 1e-9 .. 1e-1 per cell, independent. Lower bound: a heritable state cannot plausibly be
                               rarer than one specific base change (the POINT rate, ~1e-9). Upper bound: above 1 cell in 10 the
                               escape would already show in the dog trials the kill rates are calibrated on (complete responses
                               in 73-76% of dogs on doxorubicin, PMID 20691026, require >99% of cells to die).
  somatic mutation rate        log-uniform 2.66e-9 .. 8.1e-9 per base per division (human and mouse measurements, PMID 28485371).
  loss-of-function target      log-uniform 300 .. 1000 bases per gene (an approximation; see lymphoma_escape_rates).
  TP53 clonal at diagnosis     Bernoulli 0.256 (11/43 dogs, PMID 39922874). Also reported per stratum.
  toxicity budget fractions    each agent's whole load profile x an independent log-uniform factor 0.5 .. 2. The fractions are
                               judgement anchored on cited adverse-event rates; a factor of two either way is the widest reading
                               that still respects the anchor (e.g. a 0.3 load would have to mean 0.15 or 0.6 of an organ's
                               tolerance). Organ capacity stays 1.0.
  CAR-T kill kept under        uniform 0 .. 1. 0 = an exhausted cell is not killed by the CAR-T at all, 1 = the armour works
  immune exhaustion            fully (the catalogue's specification). Bounded by definition; no measurement places it, so the
                               two ends are also reported separately.
NOT SWEPT, because no defensible range exists: whether drug kill rates ADD (a structural assumption, not a parameter; the
winner-takes-all alternative is reported in M.34), and the trial-derived potencies themselves (their sampling error is real but
needs the per-dog data).
"""

from __future__ import annotations

from itertools import combinations

import numpy as np

from . import lymphoma_escape_rates as R
from . import lymphoma_grounded_inputs as gi
from . import lymphoma_joint as J
from . import lymphoma_sustained as S
from .core import lymphoma_grounded as G
from .core.lymphoma_catalogue import CNS, SYSTEMIC

UNSOURCED_BOUNDS = (1e-9, 1e-1)
TOX_SCALE_BOUNDS = (0.5, 2.0)
TP53_CLONAL_SHARE = 0.256
PROGRAMMES = {
    "B today": ("B", ()),
    "B + tandem CAR-T": ("B", ("tandem CD19/CD20",)),
    "T today": ("T", ()),
    "T + dual CAR-T + add-back": ("T", ("CD5 + CD7 dual-target", "autologous T-cell add-back")),
}


def agent_pool(ip: str, comp: str = SYSTEMIC) -> dict:
    """Every agent the catalogue offers for this lineage in this compartment, by name. `comp` CNS gives the brain pool, whose
    agents carry the brain's own access and duty (section M.42 reports the two sites separately)."""
    return {a.name: a for a in J._pools(ip, J.CENTRAL["kill"], J.CENTRAL["duty"])[comp].values()}


def _build(ip: str, extras, agents=None, derived_loads: bool = False, comp: str = SYSTEMIC, agent_objs=None) -> dict:
    """Everything about a programme that does not depend on the draw: agents at FULL dose, their toxicity loads, and for every
    subset of the not-always-present escapes which agents still cover it (with TP53 in or out of the starting set).

    `agents`: an explicit list of agent names, in place of the recorded lawful programme plus `extras`.
    `derived_loads`: replace each axis load the derivation rule could derive (section M.41) with the derived value."""
    pool = S.lawful_pool(ip, comp)
    allag = J._pools(ip, J.CENTRAL["kill"], J.CENTRAL["duty"])[comp]
    if agent_objs is not None:
        # section M.46: a programme may contain an agent that is NOT the catalogue's version of itself -- a dual-target CAR-T
        # in a dog whose tumour carries only one of its two antigens is the same product with one target, which the engine
        # reads off `antigen_targets`. Passing the objects lets that be modelled instead of dropping the agent whole.
        reg = list(agent_objs)
    elif agents is None:
        reg = [[v for k, v in pool.items() if k.startswith(x)][0] for x in S.LAWFUL_PROGRAMS[ip]]
        reg += [next(a for k, a in allag.items() if k.startswith(x)) for x in extras]
    else:
        by_name = agent_pool(ip, comp)
        reg = [by_name[n] for n in agents]
    profs = G.regimen_profiles(reg, gi.EFFLUX_CO_DOSE_MULTIPLIER_CANINE_PROXY)
    loads = [dict(p.load()) for p in profs]
    if derived_loads:
        from . import lymphoma_survivability as SV
        for agent, ld in zip(reg, loads):
            # section M.45: each event is charged to the organ it INJURED, not the mechanism that caused it, so an axis the
            # agent's own profile does not list can be added here (the graft's GVHD moves to skin, the CAR-T's bound is also
            # charged on the CNS axis). Adding an axis can only raise a total, never lower one.
            for ax, frac in SV.derived_loads_for_injured_organ(agent.name).items():
                ld[ax] = frac
    axes = sorted({ax for ld in loads for ax in ld if ax.name != "NONE"}, key=lambda a: a.name)
    axis_names = [[ax.name for ax in ld if ax.name != "NONE"] for ld in loads]
    axis_order = [ax.name for ax in axes]
    load = np.array([[ld.get(ax, 0.0) for ax in axes] for ld in loads])
    esc = J._escapes(ip)
    kinds = [R.basis_for(e.name)[0] for e in esc]
    base = tuple(e for e, k in zip(esc, kinds) if k == R.PRESENT)
    tp53 = next(e for e, k in zip(esc, kinds) if k == R.STRATUM)
    rest = [e for e, k in zip(esc, kinds) if k not in (R.PRESENT, R.STRATUM)]
    # the cytarabine outcome ceiling (section M.41) is applied at the source, in core/lymphoma_grounded and core/lymphoma_universe
    out = {"full": np.array([a.effective_kill for a in reg]),
           "load": load, "names": [a.name for a in reg], "axis_names": axis_names, "axis_order": axis_order,
           "is_car": np.array(["CAR-T" in a.name for a in reg]), "rest": rest, "rest_kinds": [R.basis_for(e.name)[0] for e in rest],
           "rest_values": [R.basis_for(e.name)[1] for e in rest]}
    exh = [i for i, e in enumerate(rest) if e.name.startswith("T-cell exhaustion")][0]
    for label, start, extra_members in (("wt", base, (tp53,)), ("clonal", base + (tp53,), ())):
        members = list(rest) + list(extra_members)             # de-novo candidates in this stratum
        subsets, cover = [], []
        for k in range(len(members) + 1):
            for c in combinations(range(len(members)), k):
                s = start + tuple(members[i] for i in c)
                subsets.append(c)
                # M.228: `reg` is the programme, and passing it is what lets an agent whose value is MULTIPLYING
                # another agent's reach enter the cover matrix the clearing objective reads.
                cover.append([G.covers_conjunction(a, s, programme=reg) for a in reg])
        mem = np.zeros((len(subsets), len(members)), dtype=bool)
        for r, c in enumerate(subsets):
            mem[r, list(c)] = True
        out[label] = {"cover": np.array(cover, dtype=float), "mem": mem, "has_exh": mem[:, exh], "n_members": len(members)}
    return out


_CACHE: dict = {}


def _programme(name: str) -> dict:
    if name not in _CACHE:
        _CACHE[name] = _build(*PROGRAMMES[name])
    return _CACHE[name]


def _closes(b: dict, clonal: bool, mu: float, target: float, unsourced: np.ndarray, tox: np.ndarray, car_keep: float,
            slope: float | None = None) -> tuple:
    """`slope` not None switches the de-rating from linear to the probit tolerance curve of section M.41."""
    load = b["load"] * tox[:, None]
    totals = load.sum(axis=0)
    cuts = np.where(totals > 1.0, 1.0 / np.maximum(totals, 1e-12), 1.0)
    factor = np.array([cuts[load[i] > 0].min() if (load[i] > 0).any() else 1.0 for i in range(load.shape[0])])
    if slope is not None:
        from . import lymphoma_survivability as SV
        cap = SV.RULE_REVERSIBLE_CAP
        for _ in range(20):                                # the cut is now implicit: solve P(event at f) summing to the budget
            # a load is a share of the axis, i.e. rate / cap. Convert to a rate, read the tolerance curve at the cut dose,
            # convert back. Doing the probit on the share itself (as the first draft did) saturates and cuts everything to zero.
            charged = np.array([[SV.load_at_dose(min(load[i, j] * cap, 0.999), factor[i], slope) / cap
                                 for j in range(load.shape[1])] for i in range(load.shape[0])])
            over = charged.sum(axis=0)
            if (over <= 1.0 + 1e-9).all():
                break
            axis_cut = np.where(over > 1.0, 1.0 / np.maximum(over, 1e-12), 1.0)
            factor = factor * np.array([axis_cut[load[i] > 0].min() if (load[i] > 0).any() else 1.0
                                        for i in range(load.shape[0])])
    kill = b["full"] * factor
    rates, j = [], 0
    for kind, value in zip(b["rest_kinds"], b["rest_values"]):
        if kind == R.FRACTION:
            rates.append(value)
        elif kind == R.GENE_LOSS:
            rates.append(mu * target)
        elif kind == R.POINT:
            rates.append(mu / 3.0)
        else:
            rates.append(unsourced[j]); j += 1
    s = b["clonal" if clonal else "wt"]
    if not clonal:
        rates.append(mu * target)                              # TP53 arises de novo as one gene loss
    expected = np.log(R.division_budget()) + s["mem"] @ np.log(np.array(rates))
    reach = expected >= 0.0
    k_exh = np.where(b["is_car"], kill * car_keep, kill)
    margin = np.where(s["has_exh"], s["cover"] @ k_exh, s["cover"] @ kill) - G.GROWTH_PER_DAY
    worst = margin[reach].min()
    return bool(worst > 0.0), float(worst)


def n_unsourced_for(b: dict) -> int:
    return sum(1 for k in b["rest_kinds"] if k == R.UNSOURCED)


def n_unsourced(name: str) -> int:
    return sum(1 for k in _programme(name)["rest_kinds"] if k == R.UNSOURCED)


def unsourced_names(name: str) -> list:
    b = _programme(name)
    return [e.name for e, k in zip(b["rest"], b["rest_kinds"]) if k == R.UNSOURCED]


def _tox_draws(rng, n, b, tox_prior):
    """Multipliers on each agent's stored load. "flat" is the M.39 uniform 0.5x-2x. "derived" REPLACES the stored judgement on
    the axis that has trial counts behind it with a draw from the Jeffreys posterior Beta(k+0.5, n-k+0.5) on those counts,
    divided by the axis cap; an agent with no anchor in any species gets its class range; anything else keeps the flat sweep
    (section M.41). Note what the posterior does to a zero: 0 of 9 keeps real mass above 20%, 0 of 300 does not."""
    from . import lymphoma_survivability as SV
    na = len(b["names"])
    if tox_prior != "derived":
        return 10 ** rng.uniform(np.log10(TOX_SCALE_BOUNDS[0]), np.log10(TOX_SCALE_BOUNDS[1]), (n, na))
    out = 10 ** rng.uniform(np.log10(TOX_SCALE_BOUNDS[0]), np.log10(TOX_SCALE_BOUNDS[1]), (n, na))
    axis_names = b["axis_names"]
    for i, name in enumerate(b["names"]):
        hit = None
        for axis in axis_names[i]:
            kn = SV.counts_for(name, axis)
            if kn:
                hit = (kn, axis)
                break
        if hit is not None:
            (k, m), axis = hit
            col = b["axis_order"].index(axis)
            stored = b["load"][i, col]
            if stored > 0:
                drawn_load = rng.beta(k + SV.BETA_JEFFREYS, m - k + SV.BETA_JEFFREYS, n) / SV.RULE_REVERSIBLE_CAP
                out[:, i] = drawn_load / stored            # the whole profile moves with its anchored axis
            continue
        for key, (lo, hi, _) in SV.CLASS_ASSUMPTION.items():
            if key.split(" (")[0].lower() in name.lower():
                peak = max(b["load"][i].max(), 1e-9)
                out[:, i] = rng.uniform(lo, hi, n) / peak
                break
    return out


def run(n: int = 20000, seed: int = 20261230, car_keep: str | float = "prior", tox_prior: str = "flat") -> dict:
    """Sample the joint prior `n` times. `car_keep`: "prior" (uniform 0..1, the M.39 ignorance prior), "modelled" (the
    triangular prior derived from measurement in `lymphoma_cart_exhaustion`, section M.40), "unarmoured" (the same, with no
    armour credit), or a fixed number."""
    rng = np.random.default_rng(seed)
    out = {}
    for name in PROGRAMMES:
        b = _programme(name)
        nu, na = n_unsourced(name), len(b["names"])
        lo, hi = np.log10(UNSOURCED_BOUNDS)
        draws = {"unsourced": 10 ** rng.uniform(lo, hi, (n, nu)),
                 "mu": 10 ** rng.uniform(np.log10(R.MU_PER_BP_PER_DIVISION["low"]), np.log10(R.MU_PER_BP_PER_DIVISION["high"]), n),
                 "target": 10 ** rng.uniform(np.log10(300.0), np.log10(1000.0), n),
                 "clonal": rng.random(n) < TP53_CLONAL_SHARE,
                 "tox": _tox_draws(rng, n, b, tox_prior),
                 "slope": (10 ** rng.uniform(np.log10(0.5), np.log10(2.0), n)) if tox_prior == "derived" else None,
                 "car_keep": _car_keep_draws(rng, n, car_keep)}
        closed = np.zeros(n, dtype=bool)
        worst = np.zeros(n)
        for i in range(n):
            closed[i], worst[i] = _closes(b, bool(draws["clonal"][i]), draws["mu"][i], draws["target"][i], draws["unsourced"][i],
                                          draws["tox"][i], draws["car_keep"][i],
                                          None if draws["slope"] is None else draws["slope"][i])
        out[name] = {"n": n, "share_closed": float(closed.mean()),
                     "share_closed_tp53_wild_type": float(closed[~draws["clonal"]].mean()),
                     "share_closed_tp53_clonal": float(closed[draws["clonal"]].mean()),
                     "median_worst_margin": float(np.median(worst)),
                     "variance_share": _variance_shares(name, draws, closed), "_draws": draws, "_closed": closed}
    return out


def _car_keep_draws(rng, n: int, car_keep):
    from . import lymphoma_cart_exhaustion as X
    if car_keep == "prior":
        return rng.uniform(0.0, 1.0, n)
    if car_keep in ("modelled", "unarmoured"):
        lo, mode, hi = X.ARMOURED if car_keep == "modelled" else X.UNARMOURED
        return rng.triangular(lo, mode, hi, n)
    return np.full(n, float(car_keep))


def _eta2(x: np.ndarray, y: np.ndarray, bins: int = 10) -> float:
    """Share of the variance of the closed/open outcome explained by one unknown alone (correlation ratio, decile bins)."""
    var = y.var()
    if var == 0:
        return 0.0
    if x.dtype == bool:
        groups = [y[x], y[~x]]
    else:
        edges = np.quantile(x, np.linspace(0, 1, bins + 1))
        idx = np.clip(np.searchsorted(edges, x, side="right") - 1, 0, bins - 1)
        groups = [y[idx == k] for k in range(bins)]
    between = sum(len(g) * (g.mean() - y.mean()) ** 2 for g in groups if len(g)) / len(y)
    return float(between / var)


def _variance_shares(name: str, draws: dict, closed: np.ndarray) -> dict:
    y = closed.astype(float)
    b = _programme(name)
    shares = {}
    for j, nm in enumerate(unsourced_names(name)):
        shares[f"rate: {nm}"] = _eta2(np.log10(draws["unsourced"][:, j]), y)
    for j, nm in enumerate(b["names"]):
        shares[f"toxicity load: {nm}"] = _eta2(np.log10(draws["tox"][:, j]), y)
    shares["mutation rate"] = _eta2(np.log10(draws["mu"]), y)
    shares["loss-of-function target size"] = _eta2(np.log10(draws["target"]), y)
    shares["TP53 clonal at diagnosis"] = _eta2(draws["clonal"], y)
    if draws["car_keep"].std() > 0 and b["is_car"].any():
        shares["CAR-T kill kept under exhaustion"] = _eta2(draws["car_keep"], y)
    return dict(sorted(shares.items(), key=lambda kv: -kv[1]))


def thresholds(result: dict, name: str, unknown: str, bins: int = 10) -> list:
    """Share closed in each decile of one unknown: where along its range the programme flips. (decile low, high, share closed)"""
    d, y = result[name]["_draws"], result[name]["_closed"].astype(float)
    b = _programme(name)
    if unknown == "CAR-T kill kept under exhaustion":
        x = d["car_keep"]
    elif unknown.startswith("rate: "):
        x = d["unsourced"][:, unsourced_names(name).index(unknown[6:])]
    elif unknown.startswith("toxicity load: "):
        x = d["tox"][:, b["names"].index(unknown[15:])]
    elif unknown in ("mutation rate", "loss-of-function target size"):
        x = d["mu"] if unknown == "mutation rate" else d["target"]
    else:
        raise KeyError(f"no continuous range for: {unknown}")
    edges = np.quantile(x, np.linspace(0, 1, bins + 1))
    idx = np.clip(np.searchsorted(edges, x, side="right") - 1, 0, bins - 1)
    return [(float(edges[k]), float(edges[k + 1]), float(y[idx == k].mean())) for k in range(bins)]


def car_keep_threshold(name: str, clonal: bool, unsourced: float = 0.1, tox_scale: float = 1.0) -> float | None:
    """The DECIDABLE form of the result: the smallest share of CAR-T kill that must survive immune exhaustion for the programme
    to close, at the pessimistic corner of the other unknowns (high mutation rate, 1000-base target, every unsourced escape at
    `unsourced`, toxicity loads as catalogued x `tox_scale`). None if it does not close even with the armour working fully."""
    b = _programme(name)
    args = (R.MU_PER_BP_PER_DIVISION["high"], 1000.0, np.full(n_unsourced(name), unsourced), np.full(len(b["names"]), tox_scale))
    if not _closes(b, clonal, *args, 1.0)[0]:
        return None
    if _closes(b, clonal, *args, 0.0)[0]:
        return 0.0
    lo, hi = 0.0, 1.0
    for _ in range(30):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if _closes(b, clonal, *args, mid)[0] else (mid, hi)
    return round(hi, 3)
