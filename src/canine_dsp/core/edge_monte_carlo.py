"""Sweep the invading edge's bounded unknowns instead of waiting on an assay.

WHY THIS EXISTS

The corrected model left the invading edge at breakeven and named two laboratory measurements that
would decide it. The user, 2026-12-30: "when i hear measurement, to me that means finite outcomes
which should be just a computational model and monte carlo". A measurement that has not been made
is a bounded unknown, and a bounded unknown can be swept. This module puts a stated prior on each
one, draws from the joint space, runs the SAME margin model on every draw, and reports how often
every route at the edge closes and which unknown carries the variance.

WHAT THIS IS NOT

It is not the ten-year odds `emergence.py` produced and the user rejected. The enumerated routes and
the closing agents are fixed; the only things drawn are INPUT NUMBERS that no one has measured. The
output is "the fraction of the plausible input space in which the inequality holds".

THE MECHANISM THAT REPLACES "UNBOUND FRACTION IN BRAIN TISSUE"

The earlier write-up named brain-tissue binding as the deciding assay. The quantity that acts is the
UNBOUND concentration in brain, and by the free-drug principle

    C_unbound,brain = Kp,uu x C_unbound,plasma = Kp,uu x fu_plasma x C_total,plasma

So tissue binding itself drops out: what is unknown is Kp,uu, the unbound brain:plasma ratio, and
that is bounded by transport physics. A compound that crosses passively and is not pumped out sits
near 1; net efflux pulls it below 1. RGN3067's measured efflux ratio is 0.61 (not a substrate), so
the ceiling is 1.0 and the floor is taken from a confirmed non-substrate with a measured value.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from .. import pkpd as _pk
from . import microtubule_route as mr
from .catalogue import ESCAPES, LEPTOMENINGEAL, PARENCHYMA
from .dormancy import DormancyModel
from .regimen import Agent, Regimen

N_DRAWS = 40_000
SEED = 20261230


@dataclass(frozen=True)
class Prior:
    """One bounded unknown: its bounds, the shape drawn from, and why the bounds are what they are."""

    name: str
    low: float
    high: float
    shape: str            # "uniform" or "log-uniform"
    basis: str            # where the bounds come from
    grade: str            # "measured range", "mechanistic bound", or "judgement"

    def draw(self, rng: random.Random) -> float:
        if self.shape == "log-uniform":
            return math.exp(rng.uniform(math.log(self.low), math.log(self.high)))
        return rng.uniform(self.low, self.high)


PRIORS: tuple[Prior, ...] = (
    Prior("fu_plasma", *_pk.RGN3067_FRACTION_UNBOUND_RANGE, "uniform",
          "Plasma protein binding of RGN3067 reported as 97.4-98.2% (PMID 38398008).",
          "measured range"),
    Prior("kp_uu", 0.31, 1.0, "log-uniform",
          "Unbound brain:plasma ratio. Ceiling 1.0 is passive equilibrium for a compound that is "
          "not pumped (efflux ratio 0.61). Floor 0.31 is paxalisib's value, a confirmed "
          "non-substrate, used as the low end for the class of oral non-substrates; that 0.31 was "
          "NOT re-verified at source, so `floor_sensitivity()` repeats the run with the floor at "
          "0.10. Consistent with the source's own finding that total brain equals total plasma. "
          "Log-uniform because the quantity is a ratio.",
          "mechanistic bound"),
    Prior("ic50_nM", 117.0, 616.0, "log-uniform",
          "IC50 in the target cells. Bounds are the lowest and highest values the source reports "
          "across six human glioblastoma lines (PMID 38398008). No canine histiocytic value "
          "exists; those cells are measured as highly sensitive to the class (vincristine about "
          "3 nM, PMID 25715778), so the true value may lie BELOW this range, which would only "
          "help. Log-uniform because potencies are log-distributed.",
          "measured range"),
    Prior("assay_days", 3.0, 6.0, "uniform",
          "Days over which an IC50's effect accrues. The source used 72 h for the established "
          "lines and 144 h for the patient-derived ones.",
          "measured range"),
    Prior("duty", 0.60, 1.0, "uniform",
          "Fraction of time on drug. The exposure is already a time-average over twice-daily "
          "dosing, so this is only dose holds and missed doses. The model's 0.80 is uncited; "
          "0.60-1.0 brackets it.",
          "judgement"),
    Prior("growth_per_day", 0.0095, 0.055, "uniform",
          "Net tumour growth. Low end is the slowest regrowth implied by the canine cohort "
          "(PMID 19453368, range 0.0095-0.0344/day); high end is the model's deliberately "
          "conservative bar.",
          "measured range"),
    Prior("other_agents_scale", 0.0, 2.0, "uniform",
          "Multiplier on the uncited kill rates of the carried-over agents (clodronate, "
          "hydroxychloroquine, anti-PD-1). 0 means they contribute nothing; 2 doubles them.",
          "judgement"),
)

#: Unknowns with NO defensible range, so they are not drawn. Each is shown as a sweep instead.
NOT_DRAWN = {
    "exposure in a dog relative to the mouse study":
        "No canine pharmacokinetics exist for RGN3067 and allometry from one mouse dose is not a "
        "range. It is also a design choice (the dose), not a fact of nature. Reported as a sweep "
        "over exposure multiples.",
    "kill-rate interference between drugs":
        "The arrest drug protecting cells from the mitotic poison has a direction but no "
        "published magnitude. Handled by the kill-first, hold-second schedule, not drawn.",
    "dordaviprone's kill rate":
        "No unbound tumour concentration and no canine-cell potency. It contributes zero here, "
        "which is conservative.",
}


def _margins(compartment: str, kill: float, duty: float, growth: float, other_scale: float) -> list:
    base = mr.build(compartment, duty=duty, potency=kill, access=mr.RGN3067_BRAIN_TO_PLASMA)
    agents = [a if a.name not in mr.CARRIED_OVER else
              Agent(a.name, a.axis, a.layer, a.potency * other_scale, a.access, a.duty,
                    a.obtainable, a.division_gated, a.antigen_directed, a.note)
              for a in base.agents]
    reg = Regimen(base.name, agents)
    d = DormancyModel()
    return [(d.margin(reg, e, growth) if "persister" in e.name
             else reg.effective_kill_against(e) - growth) for e in ESCAPES]


def _kill(x: dict, exposure_multiple: float) -> float:
    d = _pk.PARAMS["rgn3067"]
    conc = d.cmax_nM * d.average_over_peak * x["fu_plasma"] * x["kp_uu"] * exposure_multiple
    return _pk.emax_kill_rate(x["ic50_nM"], conc, x["assay_days"])


def _correlation_ratio(xs: list, ys: list, bins: int = 20) -> float:
    """First-order share of the variance of y explained by x alone (variance of bin means)."""
    order = sorted(range(len(xs)), key=xs.__getitem__)
    n = len(xs)
    mean = sum(ys) / n
    total = sum((y - mean) ** 2 for y in ys)
    between = 0.0
    for b in range(bins):
        idx = order[b * n // bins:(b + 1) * n // bins]
        m = sum(ys[i] for i in idx) / len(idx)
        between += len(idx) * (m - mean) ** 2
    return between / total if total else 0.0


def run(n: int = N_DRAWS, seed: int = SEED, exposure_multiple: float = 1.0,
        fixed: dict | None = None, bounds: dict | None = None) -> dict:
    """Joint Monte Carlo over PRIORS. `fixed` pins named unknowns (e.g. growth at the bar);
    `bounds` replaces a prior's (low, high) to test how much a bound itself matters."""
    rng = random.Random(seed)
    fixed = fixed or {}
    priors = tuple(Prior(p.name, *bounds[p.name], p.shape, p.basis, p.grade)
                   if bounds and p.name in bounds else p for p in PRIORS)
    draws = {p.name: [] for p in priors}
    edge, csf = [], []
    for _ in range(n):
        x = {p.name: fixed.get(p.name, p.draw(rng)) for p in priors}
        k = _kill(x, exposure_multiple)
        args = (k, x["duty"], x["growth_per_day"], x["other_agents_scale"])
        edge.append(min(_margins(PARENCHYMA, *args)))
        csf.append(min(_margins(LEPTOMENINGEAL, *args)))
        for name, v in x.items():
            draws[name].append(v)

    def summary(ms: list) -> dict:
        s = sorted(ms)
        q = lambda f: round(s[min(len(s) - 1, int(f * len(s)))], 4)  # noqa: E731
        return {"p_every_route_closes": round(sum(1 for m in ms if m > 0) / len(ms), 3),
                "worst_margin_median": q(0.5), "worst_margin_5th": q(0.05),
                "worst_margin_95th": q(0.95)}

    share = {name: round(_correlation_ratio(v, edge), 3)
             for name, v in draws.items() if name not in fixed}
    return {"draws": n, "seed": seed, "exposure_multiple": exposure_multiple, "fixed": fixed,
            "invading_edge": summary(edge), "spinal_fluid": summary(csf),
            "variance_share_edge": dict(sorted(share.items(), key=lambda kv: -kv[1]))}


def exposure_sweep(multiples: tuple = (0.5, 1.0, 1.5, 2.0), n: int = 10_000) -> dict:
    """The one unknown with no defensible prior, shown as a sweep instead of drawn."""
    return {m: run(n=n, exposure_multiple=m)["invading_edge"]["p_every_route_closes"]
            for m in multiples}


def floor_sensitivity(n: int = 10_000) -> dict:
    """How much the answer leans on the least certain bound: the Kp,uu floor, and an IC50 ceiling
    twice the worst reported value."""
    bar = {"growth_per_day": _pk.GROWTH_PER_DAY}
    out = {}
    for label, b in (("kp_uu floor 0.10", {"kp_uu": (0.10, 1.0)}),
                     ("ic50 ceiling 1232 nM", {"ic50_nM": (117.0, 1232.0)})):
        out[label] = {
            "joint": run(n=n, bounds=b)["invading_edge"]["p_every_route_closes"],
            "at_the_bar": run(n=n, bounds=b, fixed=bar)["invading_edge"]["p_every_route_closes"]}
    return out


def report() -> dict:
    """Everything the write-up quotes, from one place."""
    bar = _pk.GROWTH_PER_DAY
    return {
        "joint": run(),
        "at_the_conservative_growth_bar": run(fixed={"growth_per_day": bar}),
        "exposure_sweep": exposure_sweep(),
        "exposure_sweep_at_the_bar": {
            m: run(n=10_000, exposure_multiple=m,
                   fixed={"growth_per_day": bar})["invading_edge"]["p_every_route_closes"]
            for m in (0.5, 1.0, 1.5, 2.0)},
        "floor_sensitivity": floor_sensitivity(),
        "priors": [{"name": p.name, "low": p.low, "high": p.high, "shape": p.shape,
                    "grade": p.grade, "basis": p.basis} for p in PRIORS],
        "not_drawn": NOT_DRAWN,
    }
