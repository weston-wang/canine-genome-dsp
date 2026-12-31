"""The verdict as discrete routes, not as a share of a sampled space.

Wes: "why is it in percentage? Should it be discrete routes". He is right, and the point is not
presentational. A share of a sampled prior space reads like a probability of cure, which it is not.
The escapes are enumerated, so the verdict is a list of named routes that close or do not, and the
sweep is only a statement of how robust each of those discrete verdicts is to the inputs. That is
also what commit 63151e4 argued, in his own earlier words: "the whole point about looking at all
mechanisms and escapes is to not leave it to odds."

So each route gets two things:

  * a VERDICT at the central estimate of every input, which is the answer; and
  * a ROBUSTNESS, the share of the swept space in which that same verdict holds, which is a
    statement about the inputs and never about the dog.

A route whose verdict is CLOSED at 99% robustness and one at 55% are both closed; the second is
closed on evidence that would change if one input moved.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from . import buildable as bl
from . import catalogue as cat
from . import delivery_budget as db
from . import edge_monte_carlo as emc
from . import independent_mechanism as im
from . import potency_model as pm
from . import brain_access as ba
from . import pulsed_kill as pulsed
from . import reachability as rb
from .catalogue import ESCAPES, LEPTOMENINGEAL, PARENCHYMA

SITES = {
    "invading edge, behind an intact barrier": PARENCHYMA,
    "leptomeninges and cerebrospinal fluid": LEPTOMENINGEAL,
}


def _central_kill(route_name: str, lineage_sd: float, site: str = cat.PARENCHYMA) -> float:
    """Kill rate at the central value of every input, with no sampling.

    SITE-SPECIFIC since 2026-12-31. It used to compute one kill from the route's PARENCHYMAL gain
    and apply it to both brain compartments, which handed a transcranial beam its full tissue gain
    in the spinal fluid -- worth +0.100/day, and the reason the two brain rows used to read
    identically to four decimal places. See `delivery_budget.Route.fluid_fraction`.
    """
    route = db.ROUTES_BY_NAME[route_name]
    gain = (route.central_fluid_gain() if site == cat.LEPTOMENINGEAL
            else route.central_parenchymal_gain())
    kp = _mid((0.31, 1.0))
    kill = pulsed.kill_rate(
        pulsed.SCHEDULES["weekly, every week of the cycle"],
        _mid(pulsed.PEAK_OCCUPANCY), pulsed.central_half_life(),
        _mid(pulsed.REFERENCE_OCCUPANCY_AT_IC50),
        _mid(pulsed.CYTOTOXIC_ASSAY_DAYS)) * ba.central()   # NO barrier discount: see brain_access
    ic50 = rb._gmean(pm.MEBENDAZOLE_CANINE_GLIOMA_NM) * 10 ** (0.0 * lineage_sd)
    _, lo, hi = pm.MEBENDAZOLE_DOG_CSF_AUC24[100]
    oral = math.sqrt(lo * hi) / 24.0 / pm.MEBENDAZOLE_MW * 1000
    in_the_fluid = site == cat.LEPTOMENINGEAL
    # The gain is not a constant on an oral daily drug: delivery_budget.THE_GAIN_IS_NOT_A_CONSTANT.
    # The tissue-entry step does not apply in the fluid, where the drug is measured.
    kill += db.time_averaged_log_effect(
        route, oral, ic50, in_the_fluid, 1.0 if in_the_fluid else kp, gain) / 3.0
    return kill


def _mid(pair) -> float:
    return (pair[0] + pair[1]) / 2.0


def central_verdicts(route_name: str, lineage_sd: float | None = None) -> list[dict]:
    """Route-by-route verdict at the central estimate, for both brain sites."""
    sd = lineage_sd if lineage_sd is not None else _mid(rb.pruned_lineage_sd())
    out = []
    for site_name, site in SITES.items():
        kill = _central_kill(route_name, sd, site)
        margins = bl._margins(site, kill, 0.0, cat.GROWTH_PER_DAY, 1.0)
        for escape, m in zip(ESCAPES, margins):
            out.append({
                "site": site_name,
                "route": escape.name,
                "margin_per_day": round(m, 4),
                "verdict": "CLOSED" if m > 0 else "OPEN",
            })
    return out


def robustness(route_name: str, n: int = 6_000, seed: int = 7,
               lineage_sd: float | None = None) -> dict:
    """For each discrete verdict, the share of the swept space in which it still holds."""
    sd = lineage_sd if lineage_sd is not None else _mid(rb.pruned_lineage_sd())
    route = db.ROUTES_BY_NAME[route_name]
    rng = random.Random(seed)
    pri = {p.name: p for p in emc.PRIORS}
    holds = {(s, e.name): 0 for s in SITES for e in ESCAPES}
    for _ in range(n):
        gains = {cat.PARENCHYMA: route.effective_gain(rng),
                 cat.LEPTOMENINGEAL: route.fluid_compartment_gain(rng)}
        kp = pri["kp_uu"].draw(rng)
        base = pulsed.draw_kill_rate("weekly, every week of the cycle", rng) * ba.transfer(rng)
        ic50 = 10 ** (math.log10(rng.choice(pm.MEBENDAZOLE_CANINE_GLIOMA_NM))
                      + rng.gauss(0.0, pm.ASSAY_NOISE_SD) + rng.gauss(0.0, sd))
        _, lo, hi = pm.MEBENDAZOLE_DOG_CSF_AUC24[100]
        csf = math.exp(rng.uniform(math.log(lo), math.log(hi))) / 24.0 / pm.MEBENDAZOLE_MW * 1000
        other = pri["other_agents_scale"].draw(rng)
        for site_name, site in SITES.items():
            kill = base + db.time_averaged_log_effect(
                route, csf, ic50, site == cat.LEPTOMENINGEAL, kp, gains[site]) / 3.0
            for escape, m in zip(ESCAPES, bl._margins(site, kill, 0.0, cat.GROWTH_PER_DAY, other)):
                if m > 0:
                    holds[(site_name, escape.name)] += 1
    return {k: round(v / n, 3) for k, v in holds.items()}


@dataclass(frozen=True)
class RouteRow:
    site: str
    route: str
    margin: float
    verdict: str
    robustness: float


def report(route_name: str = "transcranial focused ultrasound, volumetric, no implant",
           n: int = 6_000) -> list[RouteRow]:
    rob = robustness(route_name, n)
    rows = []
    for d in central_verdicts(route_name):
        rows.append(RouteRow(d["site"], d["route"], d["margin_per_day"], d["verdict"],
                             rob[(d["site"], d["route"])]))
    rows.sort(key=lambda r: (r.site, r.robustness))
    return rows


def headline(route_name: str = "transcranial focused ultrasound, volumetric, no implant",
             n: int = 6_000) -> dict:
    """The verdict stated as counts of discrete routes, with no share of space in it."""
    rows = report(route_name, n)
    per_site: dict = {}
    for r in rows:
        d = per_site.setdefault(r.site, {"closed": 0, "open": 0, "least_robust": None})
        if r.verdict == "CLOSED":
            d["closed"] += 1
        else:
            d["open"] += 1
        if d["least_robust"] is None or r.robustness < d["least_robust"][1]:
            d["least_robust"] = (r.route, r.robustness)
    return {
        "route_of_administration": route_name,
        "per_site": per_site,
        "how_to_read_the_robustness": "The share of the swept input space in which that route's "
                                      "verdict still holds. It is a statement about the inputs, "
                                      "not a probability that a dog is cured.",
    }
