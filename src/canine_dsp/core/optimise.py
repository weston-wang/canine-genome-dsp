"""The programme as a constrained optimization, not an enumeration over drug subsets.

Wes: "I think you are doing a naive brute force search approach the axes right now right? Should
this be treated as a constrained numerical optimization problem". He is right about what the
model does. `combination_search` enumerates subsets of up to four agents at their nominal doses,
`deterministic_closure` picks the best tolerable one, and the Monte Carlo sweeps the inputs around
whatever that enumeration chose. Dose and schedule were only ever enumerated choices.

That is why section 0e's best result arrived by accident. Backing the liver-limiting drug off and
letting a second mechanism carry the kill was found by trying one alternative, not by solving for
it. An INTERIOR optimum of that kind is exactly what enumeration misses and what an optimizer
finds directly.

THE PROBLEM, stated properly:

    maximise   min over routes and sites of the margin
    over       a continuous dose multiplier for each agent, and the delivery gain
    subject to every organ's whole-course load being at most 1.0

Kill is concave in dose, because it goes as log(1 + C/IC50). Load is convex in dose, because it
goes through the probit of section 0g. A concave objective under convex constraints has a single
interior optimum, so coordinate ascent with restarts finds it; no gradient library is needed and
none is available here.

WHAT THE OPTIMIZER GIVES THAT ENUMERATION CANNOT. The Lagrange multiplier on each organ's budget
is that organ's SHADOW PRICE: the margin per day bought by one more unit of its budget. That is
the number section 0k was missing when it argued for organ protection as the strongest unworked
axis. It says exactly what a protective agent, or a delivery route that spares an organ, is worth
on this programme, in the units the verdict is stated in.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from . import buildable as bl
from . import catalogue as cat
from . import delivery_budget as db
from . import derived_rates as dr
from . import independent_mechanism as im
from . import potency_model as pm
from . import pulsed_kill as pulsed
from . import reachability as rb
from . import route_verdict as rv
from . import survivable as sv
from .catalogue import LEPTOMENINGEAL, PARENCHYMA
from .toxicity import Organ

#: Continuous decision variables, with their bounds.
BOUNDS = {
    "mebendazole_dose": (0.05, 1.0),      # fraction of the 200 mg/kg/day studied dose
    "marizomib_dose": (0.20, 1.50),       # fraction of the trial dose
    "adjuncts": (0.0, 1.0),               # dordaviprone, anti-PD-1 and clodronate together
    "delivery_gain": (1.0, 5.9),          # 1.0 is no route; 5.9 is the measured ceiling
    "sessions": (0.0, 12.0),              # sonication sessions over the course
}

ROUTE = "transcranial focused ultrasound, volumetric, no implant"

#: Drug cycles over the course. Both device trials ran six monthly cycles.
CYCLES = 6


def effective_gain(raw_gain: float, sessions: float, cycles: int = CYCLES) -> float:
    """The delivery gain actually realised, given how many cycles get a barrier opening.

    THE CONSTRAINT THE OPTIMIZER EXPOSED. The first version of this module granted the full gain
    if any session happened at all, while charging the procedural load per session. The optimizer
    did the obvious thing and drove sessions to the floor, taking the gain for free. That is not
    how the route works: barrier opening is transient, so a drug cycle benefits only if it has its
    own sonication. With S sessions over C cycles, S of them see the raised concentration and the
    rest see the systemic one, so the realised gain is the burden-weighted average and sessions
    stop being free.
    """
    if raw_gain <= 1.0 or sessions < 1.0:
        return 1.0
    covered = min(1.0, sessions / cycles)
    return covered * raw_gain + (1.0 - covered) * 1.0


def _kill(x: dict, site) -> float:
    """Total kill per day at the central estimate of every input, given the decisions."""
    kp = rv._mid((0.31, 1.0))
    raw = x["delivery_gain"]
    if site is PARENCHYMA:
        raw = 1.0 + (raw - 1.0) * rv._mid(db.ROUTES_BY_NAME[ROUTE].parenchymal_fraction)
    gain = effective_gain(raw, x["sessions"])
    marizomib = pulsed.kill_rate(
        pulsed.SCHEDULES["weekly, every week of the cycle"],
        rv._mid(pulsed.PEAK_OCCUPANCY), rv._mid(pulsed.RECOVERY_HALF_LIFE_DAYS),
        rv._mid(pulsed.REFERENCE_OCCUPANCY_AT_IC50),
        rv._mid(pulsed.CYTOTOXIC_ASSAY_DAYS)) * kp * x["marizomib_dose"]
    ic50 = rb._gmean(pm.MEBENDAZOLE_CANINE_GLIOMA_NM)
    _, lo, hi = pm.MEBENDAZOLE_DOG_CSF_AUC24[100]
    # The tabulated concentration is for 100 mg/kg, which is 0.5 of the studied dose.
    conc = (math.sqrt(lo * hi) / 24.0 / pm.MEBENDAZOLE_MW * 1000
            * (x["mebendazole_dose"] / 0.5) * gain)
    return marizomib + math.log(1 + conc * kp / ic50) / 3.0


def worst_margin(x: dict) -> float:
    kills = {s: _kill(x, s) for s in (PARENCHYMA, LEPTOMENINGEAL)}
    worst = math.inf
    for site, kill in kills.items():
        worst = min(worst, min(bl._margins(site, kill, 0.0, cat.GROWTH_PER_DAY,
                                           max(x["adjuncts"], 1e-6))))
    return worst


def organ_loads(x: dict, budgets: dict | None = None) -> dict:
    """Mid-estimate load on each organ, given the decisions."""
    loads: dict = {}
    beta = sum(dr.BETA_RANGE) / 2.0
    # Mebendazole: liver through the probit, marrow from its own entry, both scaled by dose.
    p_liver = dr.rate_at_dose(4 / 15, max(x["mebendazole_dose"], 1e-4), beta)
    loads[Organ.HEPATIC] = sv.load_from_rate(min(p_liver, 0.98))
    for ld in sv.LOADS["mebendazole 100 mg/kg/day"]:
        if ld.organ is not Organ.HEPATIC:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + sv.load_from_rate(
                min(0.98, rv._mid((ld.low, ld.high)) * x["mebendazole_dose"] / 0.5))
    # Marizomib: its nervous-system load scales with its dose, and with the delivery gain only if
    # the route is also carrying it, which section 0i established it must not.
    for ld in im.MARIZOMIB_LOADS:
        loads[ld.organ] = loads.get(ld.organ, 0.0) + sv.load_from_rate(
            min(0.98, rv._mid((ld.low, ld.high)) * x["marizomib_dose"]))
    for a in ("dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)", "liposomal clodronate"):
        for ld in sv.LOADS[a]:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + sv.load_from_rate(
                min(0.98, rv._mid((ld.low, ld.high)) * x["adjuncts"]))
    # The procedure, charged as in section 0j.
    if x["sessions"] >= 1.0:
        per = rv._mid(db.PROCEDURE_RATES["anaesthesia per session, dog"])
        cum = 1.0 - (1.0 - per) ** int(round(x["sessions"]))
        opening = rv._mid(db.PROCEDURE_RATES["barrier-opening grade 3, no implant"])
        scale = (x["delivery_gain"] - 1.0) / 4.9 if x["delivery_gain"] > 1.0 else 0.0
        combined = 1.0 - (1.0 - cum) * (1.0 - opening * scale)
        loads[Organ.PROCEDURAL] = loads.get(Organ.PROCEDURAL, 0.0) + sv.load_from_rate(
            min(0.98, combined))
    return loads


def feasible(x: dict, budgets: dict | None = None) -> bool:
    b = budgets or {}
    return all(v <= b.get(o, 1.0) for o, v in organ_loads(x).items())


#: Tie-break weight. Beyond the point where extra sessions stop raising the realised gain, the
#: margin is flat while the procedural load keeps compounding, so two points can score identically
#: on the objective while one of them is strictly worse for the dog. A dominated point should never
#: be returned, so a negligible preference for fewer sessions is added to break exactly those ties.
#: It is far below any margin difference that matters and never changes which point wins on merit.
SESSION_TIE_BREAK = 1e-6


def objective(x: dict, budgets: dict | None = None) -> float:
    """Worst margin, or minus infinity outside the budget. The gate stays hard."""
    if not feasible(x, budgets):
        return -math.inf
    return worst_margin(x) - SESSION_TIE_BREAK * x["sessions"]


def optimise(budgets: dict | None = None, restarts: int = 12, seed: int = 4) -> dict:
    """Coordinate ascent with shrinking steps and random restarts."""
    rng = random.Random(seed)
    best_x, best_v = None, -math.inf
    for r in range(restarts):
        x = {k: (rv._mid(v) if r == 0 else rng.uniform(*v)) for k, v in BOUNDS.items()}
        step = {k: (v[1] - v[0]) / 4.0 for k, v in BOUNDS.items()}
        for _ in range(60):
            improved = False
            for k in BOUNDS:
                for direction in (1, -1):
                    trial = dict(x)
                    trial[k] = min(BOUNDS[k][1], max(BOUNDS[k][0], x[k] + direction * step[k]))
                    if objective(trial, budgets) > objective(x, budgets):
                        x, improved = trial, True
            if not improved:
                for k in step:
                    step[k] /= 2.0
                if max(step.values()) < 1e-4:
                    break
        v = objective(x, budgets)
        if v > best_v:
            best_x, best_v = x, v
    return {"decisions": {k: round(v, 4) for k, v in best_x.items()},
            "worst_margin_per_day": round(worst_margin(best_x), 4),
            "organ_loads": {o.value: round(v, 3) for o, v in sorted(
                organ_loads(best_x).items(), key=lambda kv: -kv[1])}}


def shadow_prices(delta: float = 0.10, restarts: int = 8) -> list[dict]:
    """What one more unit of each organ's budget is worth, in margin per day.

    This is the number section 0k needed and did not have: it prices the organ-protection axis
    directly, in the units the verdict is stated in.
    """
    base = optimise(restarts=restarts)["worst_margin_per_day"]
    out = []
    for organ in (Organ.HEPATIC, Organ.MARROW, Organ.CNS_LOCAL, Organ.SEIZURE,
                  Organ.PROCEDURAL, Organ.IMMUNE_MEDIATED):
        relaxed = optimise({organ: 1.0 + delta}, restarts=restarts)["worst_margin_per_day"]
        out.append({"organ": organ.value,
                    "margin_gain_per_day": round(relaxed - base, 5),
                    "shadow_price_per_unit_budget": round((relaxed - base) / delta, 4)})
    out.sort(key=lambda d: -d["shadow_price_per_unit_budget"])
    return out


@dataclass(frozen=True)
class Comparison:
    enumerated_margin: float
    optimised_margin: float
    improvement: float


def against_the_enumerated_programme() -> Comparison:
    """Was the enumerated best programme at the optimum, or only near it?"""
    enumerated = {"mebendazole_dose": 0.5, "marizomib_dose": 1.0, "adjuncts": 1.0,
                  "delivery_gain": rv._mid((4.0, 5.9)), "sessions": 6.0}
    e = objective(enumerated)
    o = optimise()["worst_margin_per_day"]
    return Comparison(round(e, 4), round(o, 4), round(o - e, 4))


def survivable_share(x: dict, n: int = 1_200, seed: int = 9) -> float:
    """Share of the swept space in which these decisions stay inside every organ's budget.

    The optimizer above maximises the margin at the CENTRAL estimate, and a maximiser under
    inequality constraints sits ON the binding constraint by construction. A solution on the
    boundary is only as good as the inputs that put it there, which is exactly what the sweep
    measures. So the optimum must be reported with this number beside it, never alone.
    """
    rng = random.Random(seed)
    beta_lo, beta_hi = dr.BETA_RANGE
    ok = 0
    for _ in range(n):
        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        beta = rng.uniform(beta_lo, beta_hi)
        p = dr.rate_at_dose(4 / 15, max(x["mebendazole_dose"], 1e-4), beta)
        loads[Organ.HEPATIC] = sv.load_from_rate(min(p, 0.98))
        counts[Organ.HEPATIC] = 1
        for ld in sv.LOADS["mebendazole 100 mg/kg/day"]:
            if ld.organ is not Organ.HEPATIC:
                r = min(0.98, rng.uniform(ld.low, ld.high) * x["mebendazole_dose"] / 0.5)
                loads[ld.organ] = loads.get(ld.organ, 0.0) + sv.load_from_rate(r)
                counts[ld.organ] = counts.get(ld.organ, 0) + 1
        for ld in im.MARIZOMIB_LOADS:
            r = min(0.98, rng.uniform(ld.low, ld.high) * x["marizomib_dose"])
            loads[ld.organ] = loads.get(ld.organ, 0.0) + sv.load_from_rate(r)
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
        for a in ("dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)", "liposomal clodronate"):
            for ld in sv.LOADS[a]:
                r = min(0.98, rng.uniform(ld.low, ld.high) * x["adjuncts"])
                loads[ld.organ] = loads.get(ld.organ, 0.0) + sv.load_from_rate(r)
                counts[ld.organ] = counts.get(ld.organ, 0) + 1
        if x["sessions"] >= 1.0:
            per = rng.uniform(*db.PROCEDURE_RATES["anaesthesia per session, dog"])
            cum = 1.0 - (1.0 - per) ** int(round(x["sessions"]))
            scale = (x["delivery_gain"] - 1.0) / 4.9 if x["delivery_gain"] > 1.0 else 0.0
            opening = rng.uniform(*db.PROCEDURE_RATES["barrier-opening grade 3, no implant"])
            loads[Organ.PROCEDURAL] = sv.load_from_rate(
                min(0.98, 1.0 - (1.0 - cum) * (1.0 - opening * scale)))
            counts[Organ.PROCEDURAL] = 1
        ok += all(v * (k if counts[o] > 1 else 1.0) <= 1.0 for o, v in loads.items())
    return ok / n


def optimise_chance_constrained(required: float = 0.90, restarts: int = 10,
                                seed: int = 4, n: int = 900) -> dict:
    """Maximise the margin subject to the budget holding in `required` of the swept space.

    This is the formulation the problem actually has. The budget is not a known number, it is a
    distribution over the inputs, so the constraint belongs in probability and not at the mean.
    """
    rng = random.Random(seed)
    best_x, best_v = None, -math.inf
    for r in range(restarts):
        x = {k: (rv._mid(v) if r == 0 else rng.uniform(*v)) for k, v in BOUNDS.items()}
        step = {k: (v[1] - v[0]) / 4.0 for k, v in BOUNDS.items()}

        def score(y: dict) -> float:
            if survivable_share(y, n=n) < required:
                return -math.inf
            return worst_margin(y) - SESSION_TIE_BREAK * y["sessions"]

        cur = score(x)
        for _ in range(35):
            improved = False
            for k in BOUNDS:
                for direction in (1, -1):
                    trial = dict(x)
                    trial[k] = min(BOUNDS[k][1], max(BOUNDS[k][0], x[k] + direction * step[k]))
                    v = score(trial)
                    if v > cur:
                        x, cur, improved = trial, v, True
            if not improved:
                for k in step:
                    step[k] /= 2.0
                if max(step.values()) < 1e-3:
                    break
        if cur > best_v:
            best_x, best_v = x, cur
    return {"required_survivable_share": required,
            "decisions": {k: round(v, 4) for k, v in best_x.items()},
            "worst_margin_per_day": round(worst_margin(best_x), 4),
            "realised_delivery_gain": round(
                effective_gain(best_x["delivery_gain"], best_x["sessions"]), 2),
            "survivable_share": round(survivable_share(best_x, n=2500), 3)}
