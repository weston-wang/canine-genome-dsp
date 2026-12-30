"""Delivery as the variable, with the toxicity budget as the thing it buys.

Wes, after several passes that varied the drug: "i thought it closed it by thinking out of the box
and looking at delivery rather than different drugs." He is right about the history. Commit
63151e4 found that every route at both brain sites is OPEN on systemically dosed obtainable agents
and closed under local delivery, so the binding constraint was delivery, not drug discovery.
Commit a536081 then answered it with chemistry instead of hardware and set the devices aside.

WHY THAT REASONING NO LONGER HOLDS. `delivery_answer` scored every route on ONE question: does it
raise access enough to meet a kill requirement. On that question the devices lose on their own
measured numbers, and the arithmetic there is still correct. But it never credited the other thing
a local route buys, because at the time nothing turned on it: **the systemic exposure it avoids.**
A route that puts drug at the tumour without putting it through the whole dog raises local
concentration AND lets the systemic dose come down, and after section 0g the dose is exactly what
the toxicity load is a function of. Two further things changed since a536081:

  * The gate is now hard and two-sided (section 0c), so a saved organ budget is worth as much as
    added potency, and section 0e showed it is usually worth more.
  * Section 0g makes the load a derivable function of dose rather than a flat sweep, so "cut the
    systemic dose by the local enhancement factor" now has a computable consequence.

THE MODEL. A route with local enhancement M lets the systemic dose fall by up to M while holding
the same local exposure. So one route supplies two effects, and which one is worth taking depends
on what is binding:

  * spend M on EXPOSURE: hold the dose, take M-fold more drug at the tumour, raise the kill;
  * spend M on BUDGET: hold the local exposure, cut the dose M-fold, re-derive the organ load
    through the probit of section 0g;
  * or split it.

`duty` is still the honest discount and still kills the one-shot procedures, exactly as a536081
found. That part of the old reasoning survives unchanged.

WHAT A LOCAL ROUTE CANNOT DO. It cannot help an agent whose limiting organ is the brain itself.
Marizomib's budget is spent on local CNS tolerance, so raising its brain concentration moves its
load the WRONG way. This is checked rather than assumed, in `route_helps_agent`.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass, field

from . import derived_rates as dr
from . import survivable as sv
from .toxicity import Organ


@dataclass(frozen=True)
class Route:
    """A delivery route, scored on local gain AND on the systemic exposure it avoids."""

    name: str
    #: Fold increase in local (tumour) concentration for the same systemic dose. Range, swept.
    local_gain: tuple[float, float]
    #: Fraction of the systemic exposure still incurred when the route delivers the drug, at the
    #: dose that holds local exposure constant. 1.0 means the route saves nothing systemically.
    systemic_fraction: tuple[float, float]
    #: Fraction of the dosing interval during which the route is actually delivering.
    duty: float
    exists_today: str
    must_be_built: str
    parts_demonstrated: str
    source: str
    #: Organs whose load this route does NOT reduce, because the route raises exposure there.
    does_not_spare: tuple[Organ, ...] = field(default_factory=tuple)
    #: What fraction of the route's local gain is actually felt at the INVADING PARENCHYMAL EDGE,
    #: which is tissue behind an intact barrier and is the site that binds this line. A route that
    #: fills the cerebrospinal fluid does not thereby fill parenchyma: penetration from the fluid
    #: into tissue is a few millimetres, so most of a large fluid-compartment gain is not available
    #: at a diffusely invading edge. `delivery_answer` handled this by assigning intrathecal
    #: delivery to the fluid compartment only; this field is the same correction made quantitative.
    parenchymal_fraction: tuple[float, float] = (1.0, 1.0)

    def effective_gain(self, rng: random.Random) -> float:
        """Gain at the invading edge: raw local gain, discounted by duty AND by how much of it
        reaches tissue behind an intact barrier."""
        return (rng.uniform(*self.local_gain) * self.duty
                * rng.uniform(*self.parenchymal_fraction))

    def fluid_compartment_gain(self, rng: random.Random) -> float:
        """Gain in the cerebrospinal fluid, where a fluid route loses nothing to tissue entry."""
        return rng.uniform(*self.local_gain) * self.duty

    def dose_ratio_for_equal_exposure(self, rng: random.Random) -> float:
        """How far the systemic dose can come down while holding local exposure."""
        return max(1e-4, rng.uniform(*self.systemic_fraction))


ROUTES: tuple[Route, ...] = (
    Route(
        "oral, systemic (the current best programme)",
        (1.0, 1.0), (1.0, 1.0), 1.0,
        "Everything in the best programme is oral or a routine injection.",
        "Nothing.",
        "Yes, it is what every number in sections 0a to 0g is computed on.",
        "Baseline.",
    ),
    Route(
        "implanted multi-emitter ultrasound, re-sonicated each cycle",
        (4.0, 5.9), (0.17, 0.25), 1.0,
        "SonoCloud-9: nine 1-MHz emitters, median BBB-disruption depth 64 mm, up to six monthly "
        "cycles, 90 per-protocol sonications across 33 patients, no dose-limiting toxicities, and "
        "a MEASURED 5.9-fold increase in absolute brain carboplatin. Phase 3 SONOBIRD running. "
        "Canine transcranial feasibility shown separately: BBB opened in 10 of 10 aged beagles, no "
        "tissue damage, dog skull 3.2 mm against 6.4 mm human.",
        "A canine-sized implant and a veterinary approval path. The emitter array, the surgical "
        "placement and the sonication protocol all exist.",
        "Yes, and in dogs for the opening itself.",
        "Nat Commun 2024, PMC10891097; canine feasibility recorded in delivery_answer.",
        does_not_spare=(Organ.CNS_LOCAL,),
    ),
    Route(
        "transcranial focused ultrasound, volumetric, no implant",
        (4.0, 5.9), (0.17, 0.25), 1.0,
        "Exablate 4000 Type 2 class: up to 64 subspots on a 3-mm grid, treated volume 20.5 +/- "
        "4.63 cc, near-subtotal brain coverage in a 150 mm envelope, session down to 1 h 17 min.",
        "Nothing structural for a dog beyond scheduling repeated sessions under anaesthesia; the "
        "enhancement figure is TRANSFERRED from the implanted device, not measured for this one.",
        "Partly: geometry and safety yes, the magnitude figure is transferred.",
        "Recorded in delivery_answer as TRANSFERRED provenance.",
        does_not_spare=(Organ.CNS_LOCAL,),
    ),
    Route(
        "intrathecal bolus into the cisterna magna",
        (100.0, 200.0), (0.01, 0.10), 0.07,
        "Routine in dogs and cats at about 1 complication in 112. Diffuse, which matches meningeal "
        "enhancement in 19 of 19 dogs. About six canine cases in the literature, all multimodal, "
        "none in this disease.",
        "Nothing. It is obtainable today.",
        "Yes for the route; no agent in this programme has canine intrathecal safety data.",
        "Genoni, Vet Comp Oncol 2016; recorded in delivery_answer.",
        parenchymal_fraction=(0.02, 0.15),
    ),
    Route(
        "convection-enhanced delivery, single infusion",
        (30.0, 50.0), (0.001, 0.02), 1 / 365,
        "The best canine evidence of any device here: phase I in 17 dogs with spontaneous glioma, "
        "no dose-limiting toxicity at six times prior human doses, median target coverage 70%, at "
        "least 65% volumetric reduction in half the dogs.",
        "Nothing for a single infusion. A repeatable or indwelling catheter is what would have to "
        "be built, and that is the whole question.",
        "Yes for one infusion in dogs; no for repeated delivery.",
        "PMID 32812637.",
    ),
    Route(
        "implanted depot at the resection margin",
        (20.0, 60.0), (0.0, 0.05), 5.0 / 42.0,
        "Carmustine wafer is a licensed implanted depot that releases locally with systemic levels "
        "at or below detection, so the format is proven in human brain surgery.",
        "A depot loaded with an agent from this programme, and its release kinetics. The polymer, "
        "the surgical placement and the regulatory precedent exist; the loading does not.",
        "Format yes, this payload no.",
        "Licensed-product precedent; release duration taken as about five days of a six-week cycle.",
        parenchymal_fraction=(0.3, 1.0),
    ),
    Route(
        "intra-arterial with osmotic barrier opening",
        (2.0, 10.0), (0.3, 0.8), 1.0 / 28.0,
        "Mannitol barrier opening with intra-arterial infusion is long established in human "
        "neuro-oncology.",
        "A canine catheterisation protocol and repeat-session safety. The procedure exists.",
        "Partly; the first-pass gain for these agents specifically is not measured.",
        "Class-level, no agent-specific figure, so the gain range is wide and labelled as such.",
        does_not_spare=(Organ.CNS_LOCAL,),
    ),
)

ROUTES_BY_NAME = {r.name: r for r in ROUTES}


def route_helps_agent(route: Route, limiting_organ: Organ) -> bool:
    """A local route is no help to an agent whose budget is spent on the brain itself."""
    return limiting_organ not in route.does_not_spare


def exposure_or_budget(route: Route, n: int = 20_000, seed: int = 5) -> dict:
    """The two ways one route's enhancement can be spent, and what each is worth."""
    rng = random.Random(seed)
    gains, ratios = [], []
    for _ in range(n):
        gains.append(route.effective_gain(rng))
        ratios.append(route.dose_ratio_for_equal_exposure(rng))
    gains.sort()
    ratios.sort()
    g = gains[n // 2]
    ratio = ratios[n // 2]
    # What spending it on budget is worth, through the probit of section 0g, on the organ that
    # actually binds the best programme.
    liver = dr.rate_at_dose(4 / 15, max(ratio, 1e-4) * 0.5, 1.0)
    return {
        "route": route.name,
        "median_local_gain_after_duty": round(g, 3),
        "spent_on_exposure": ("raises local concentration "
                              f"{g:.2f}x" if g > 1.0 else
                              f"LOSES exposure ({g:.2f}x) once duty is applied"),
        "median_systemic_dose_ratio": round(ratio, 4),
        "spent_on_budget_liver_rate_at_beta_1": f"{liver * 100:.2f}%",
        "obtainable_for_a_dog_today": route.must_be_built.startswith("Nothing"),
    }


def table(n: int = 20_000) -> list[dict]:
    return [exposure_or_budget(r, n) for r in ROUTES]


def regate_with_route(route_name: str, spend: str = "exposure", n: int = 8_000,
                      seed: int = 7) -> dict:
    """Re-run both gates for the best programme with a delivery route as the variable.

    `spend` is "exposure" (hold the dose, take the local gain as kill), "budget" (hold local
    exposure, cut the dose and re-derive the load) or "split" (square root of the gain to each).
    """
    import math as _m

    from . import buildable as bl
    from . import catalogue as _cat
    from . import edge_monte_carlo as emc
    from . import independent_mechanism as im
    from . import potency_model as pm
    from . import pulsed_kill as pulsed
    from .catalogue import PARENCHYMA

    route = ROUTES_BY_NAME[route_name]
    if spend not in {"exposure", "budget", "split"}:
        raise ValueError("spend must be exposure, budget or split")

    rng = random.Random(seed)
    pri = {p.name: p for p in emc.PRIORS}
    closes = tol = both = 0
    for _ in range(n):
        # Local concentration scales as (route gain) x (dose ratio). Spending the gain on
        # exposure means holding the dose; spending it on budget means cutting the dose by the
        # gain so local exposure is unchanged; splitting takes the square root of each.
        gain = route.effective_gain(rng)
        if spend == "exposure":
            dose_ratio = 1.0
        elif spend == "budget":
            dose_ratio = min(1.0, route.dose_ratio_for_equal_exposure(rng))
        else:
            dose_ratio = 1.0 / _m.sqrt(gain) if gain > 1.0 else 1.0
        exposure_gain = gain

        kp = pri["kp_uu"].draw(rng)
        # Marizomib's exposure is NOT raised by a route that spares the brain's own budget, and
        # raising it would cost CNS_LOCAL budget, so it is left at its systemic value.
        kill = pulsed.draw_kill_rate("weekly, every week of the cycle", rng) * kp
        _, lo, hi = pm.MEBENDAZOLE_DOG_CSF_AUC24[100]
        ic50 = 10 ** (_m.log10(rng.choice(pm.MEBENDAZOLE_CANINE_GLIOMA_NM))
                      + rng.gauss(0.0, pm.ASSAY_NOISE_SD) + rng.gauss(0.0, pm.LINEAGE_SD))
        csf = (_m.exp(rng.uniform(_m.log(lo), _m.log(hi))) / 24.0 / pm.MEBENDAZOLE_MW * 1000
               * exposure_gain * dose_ratio)
        kill += _m.log(1 + csf * kp / ic50) / 3.0
        other = pri["other_agents_scale"].draw(rng)
        e_ok = min(bl._margins(PARENCHYMA, kill, 0.0, _cat.GROWTH_PER_DAY, other)) > 0

        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        src: list = []
        for a in ("dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)", "liposomal clodronate"):
            src.extend(sv.LOADS[a])
        beta = rng.uniform(*dr.BETA_RANGE)
        for ld in sv.LOADS["mebendazole 100 mg/kg/day"]:
            if ld.organ is Organ.HEPATIC:
                # Derived through the probit, at the dose the route allows.
                p = dr.rate_at_dose(4 / 15, max(dose_ratio, 1e-4) * 0.5, beta)
                src.append(sv.Load(Organ.HEPATIC, p, p, "derived", "section 0g probit"))
            else:
                src.append(ld)
        src.extend(im.MARIZOMIB_LOADS)
        for ld in src:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
        t_ok = all(v * (k if counts[o] > 1 else 1.0) <= 1.0 for o, v in loads.items())
        closes += e_ok
        tol += t_ok
        both += e_ok and t_ok
    return {"route": route_name, "spend": spend, "edge_closes": round(closes / n, 3),
            "survivable": round(tol / n, 3), "closes_and_survivable": round(both / n, 3),
            "obtainable_for_a_dog_today": route.must_be_built.startswith("Nothing")}


def best_route(n: int = 6_000) -> list[dict]:
    out = []
    for r in ROUTES:
        for spend in ("exposure", "budget", "split"):
            out.append(regate_with_route(r.name, spend, n))
    out.sort(key=lambda d: -d["closes_and_survivable"])
    return out


WHY_THE_OLD_ANSWER_WAS_RIGHT_THEN = (
    "delivery_answer's arithmetic is unchanged and still correct: against an ACCESS requirement of "
    "0.196 in parenchyma, 5.9 x 0.021 = 0.124 falls short, and convection-enhanced delivery at a "
    "duty of 1/365 gives an effective 0.14x. Those conclusions are not reversed here. What is "
    "added is the second thing a local route buys, the systemic exposure it avoids, which was "
    "worth nothing when the gate was one-sided and is worth a great deal now that the load is a "
    "function of dose."
)


def penetrant_agent_discount(n: int = 6_000) -> list[dict]:
    """The 5.9-fold figure was measured for CARBOPLATIN, which barely crosses on its own.

    Tight-junction opening adds less to an agent that already crosses, so the gain credited to
    mebendazole (brain:plasma 0.82 for polymorph C, PMID 25862759) may be smaller. This sweeps a
    discounted gain and reports where the conclusion stops holding.
    """
    import dataclasses

    base = ROUTES_BY_NAME["transcranial focused ultrasound, volumetric, no implant"]
    out = []
    for lo, hi in ((1.2, 1.5), (1.5, 2.5), (2.0, 3.0), (3.0, 4.5), (4.0, 5.9)):
        probe = dataclasses.replace(base, name=f"FUS, gain {lo} to {hi}x", local_gain=(lo, hi))
        ROUTES_BY_NAME[probe.name] = probe
        try:
            out.append(regate_with_route(probe.name, "exposure", n))
        finally:
            del ROUTES_BY_NAME[probe.name]
    return out
