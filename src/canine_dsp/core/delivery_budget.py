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
    #: THE MIRROR OF THE FIELD ABOVE, added 2026-12-31 and it should have been there from the start.
    #: What fraction of the route's local gain is felt in the LEPTOMENINGEAL AND SPINAL-FLUID
    #: compartment. The default of 1.0 is right for a route that fills the fluid: an intrathecal
    #: bolus loses nothing to tissue entry, which is why it carries a parenchymal fraction of 0.02 to
    #: 0.15 and a fluid fraction of 1.0. IT IS WRONG FOR A ROUTE AIMED AT TISSUE, and until this
    #: field existed `fluid_compartment_gain` handed a transcranial focused beam its FULL parenchymal
    #: gain in the fluid, which is worth +0.100/day and made the two brain rows read identically to
    #: four decimal places. A beam opens the microvasculature inside the volume it sonicates; it does
    #: not raise bulk drug in the subarachnoid space, and the spinal leptomeninges -- seeded in 19 of
    #: 19 dogs -- are outside the field entirely. This is the defect another line names as the
    #: better-accessed of two bundled compartments speaking for both.
    fluid_fraction: tuple[float, float] = (1.0, 1.0)

    def effective_gain(self, rng: random.Random) -> float:
        """Gain at the invading edge: raw local gain, discounted by duty AND by how much of it
        reaches tissue behind an intact barrier."""
        return (rng.uniform(*self.local_gain) * self.duty
                * rng.uniform(*self.parenchymal_fraction))

    def fluid_compartment_gain(self, rng: random.Random) -> float:
        """Gain in the cerebrospinal fluid. A FLUID route loses nothing to tissue entry; a route
        aimed at tissue delivers little or nothing here, which is what `fluid_fraction` carries."""
        return (rng.uniform(*self.local_gain) * self.duty
                * rng.uniform(*self.fluid_fraction))

    def central_fluid_gain(self) -> float:
        return (sum(self.local_gain) / 2 * self.duty * sum(self.fluid_fraction) / 2)

    def central_parenchymal_gain(self) -> float:
        return (sum(self.local_gain) / 2 * self.duty * sum(self.parenchymal_fraction) / 2)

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
        fluid_fraction=(0.0, 0.3),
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
        fluid_fraction=(0.0, 0.3),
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
        for a in ("dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)"):   # clodronate dropped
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


THE_GAIN_IS_NOT_A_CONSTANT = (
    "Found by the brain-row audit of 2026-12-31, commit 1161dd8. The route's gain was applied to the "
    "oral daily drug's level as a constant, every day of a 278-day course. Three things are wrong "
    "with that, each on this line's own record. (1) DUTY: a536081 gave the ultrasound route duty "
    "1.0 because the implanted device is re-sonicated at each cycle of an INFUSED drug, and 8c7283d "
    "states that a drug cycle benefits only if it has its own sonication. Mebendazole is dosed every "
    "day and the programme pays for six sessions. The barrier is restored within about an hour "
    "(PMID 37142373, full text). (2) CEILING: dd50693 established that the spinal-fluid level is the "
    "unbound plasma level. Opening tight junctions lets tissue equilibrate with unbound plasma and "
    "cannot exceed it, so the tissue level is capped at the spinal-fluid level; the 5.9-fold figure "
    "is carboplatin moving from 2% to 12% of plasma, far below equilibrium. (3) AVERAGING: an "
    "intrathecal bolus gives a high level for a small share of the time, and kill rises with the "
    "logarithm of concentration, so averaging the concentration first overstates the kill."
)

#: Hours the barrier stays open after one sonication. Low end: 'most of BBB integrity is restored
#: within the first hour' (PMID 37142373, full text). High end: the same paper did not characterise
#: the decay beyond 150 minutes. A measured window, swept between its two stated ends.
BARRIER_OPEN_HOURS = (1.0, 2.5)

#: Sonication sessions the programme pays for (net_survival charges six) and the course length.
SESSIONS_PAID_FOR = 6
COURSE_DAYS = 278


def share_of_the_course_the_barrier_is_open(hours: float | None = None) -> float:
    """Sessions paid for, times how long each opening lasts, over the whole course."""
    h = sum(BARRIER_OPEN_HOURS) / 2 if hours is None else hours
    return SESSIONS_PAID_FOR * h / (COURSE_DAYS * 24.0)


#: Paths that still multiply the oral daily drug's level by a route gain as a constant. Each is a
#: Monte Carlo share or an optimiser objective, not a route verdict; every verdict reads
#: `time_averaged_log_effect`. Listed so the gap is on the record until each is re-scored, and
#: `current_position` reports the count.
STILL_ON_THE_FIRST_SCORING: dict[str, str] = {
    "delivery_budget.regate_with_route": "the 95.3% closes-and-survivable share of section 0h",
    "delivery_budget.penetrant_agent_discount": "the 83.7% to 95.2% discounted-gain sweep",
    "delivery_budget._partial_proteasome_gain": "the partial-exposure sweep for the second agent",
    "delivery_budget.with_the_procedure_charged": "the 93.9% share with the procedure charged",
    "delivery_budget.ultrasound_on_both_agents": "the both-agents comparison",
    "delivery_budget._convection": "the convection-enhanced comparison's ultrasound arm",
    "optimise._kill": "the optimiser's objective, which grants the gain per session over six cycles",
    "interaction_and_states": "the additivity sweep's kill term",
}


def time_averaged_log_effect(route, oral_nM: float, ic50: float, in_the_fluid: bool,
                             entry: float, gain: float, hours: float | None = None) -> float:
    """ln(1 + C/IC50) for an ORAL DAILY drug, averaged over the course, under `route`.

    The oral drug is at `oral_nM * entry` all the time. What a route adds is added for the share of
    the time it acts, and the logarithm is taken BEFORE the average, never after.

    * A route that OPENS THE BARRIER (it does not spare the local nervous system) raises the tissue
      level toward the spinal-fluid level, which is the unbound plasma level, and no further, for
      the share of the course the barrier is open.
    * Any other route with a duty below one delivers `gain / duty` for that share of the time.
    * In the fluid under a barrier-opening route the figure is left as db3c418 set it.
    """
    base = math.log(1 + oral_nM * entry / ic50)
    opens_the_barrier = Organ.CNS_LOCAL in route.does_not_spare
    if opens_the_barrier and not in_the_fluid:
        while_open = min(1.0, max(entry, gain * entry))
        covered = share_of_the_course_the_barrier_is_open(hours)
        return covered * math.log(1 + oral_nM * while_open / ic50) + (1.0 - covered) * base
    duty = route.duty
    if duty >= 1.0 or gain <= duty:
        return math.log(1 + oral_nM * gain * entry / ic50)
    peak = gain / duty
    return duty * math.log(1 + oral_nM * peak * entry / ic50) + (1.0 - duty) * base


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


def ultrasound_on_both_agents(n: int = 10_000, seed: int = 7, raise_marizomib: bool = True,
                              gain: tuple[float, float] | None = None) -> dict:
    """Focused ultrasound applied to BOTH agents, with the price that charges.

    The non-tubulin agent of section 0d is already inside the best programme, so this is not an
    addition; it is the question of whether the route should raise ITS brain exposure too. It cuts
    both ways. More proteasome inhibitor in brain is more kill from a mechanism the tumour's
    potency unknown does not touch, but the agent's budget is spent on LOCAL CNS TOLERANCE, which
    is the one organ a brain-directed route makes worse. Barrier opening raises the concentration
    in normal brain alongside the tumour, so its nervous-system event rate is scaled by the same
    factor the kill is.

    `raise_marizomib=False` is the comparison: open the barrier for the tubulin agent only and
    leave the proteasome inhibitor at its systemic exposure.
    """
    import math as _m

    from . import buildable as bl
    from . import catalogue as _cat
    from . import edge_monte_carlo as emc
    from . import independent_mechanism as im
    from . import potency_model as pm
    from . import pulsed_kill as pulsed
    from .catalogue import PARENCHYMA

    route = ROUTES_BY_NAME["transcranial focused ultrasound, volumetric, no implant"]
    lo_hi = gain or route.local_gain
    rng = random.Random(seed)
    pri = {p.name: p for p in emc.PRIORS}
    closes = tol = both = 0
    edge_only = tox_only = 0
    corner: list[tuple[float, float, float]] = []
    for _ in range(n):
        g = rng.uniform(*lo_hi) * route.duty * rng.uniform(*route.parenchymal_fraction)
        kp = pri["kp_uu"].draw(rng)
        pulse = pulsed.draw_kill_rate("weekly, every week of the cycle", rng) * kp
        marizomib_kill = pulse * (g if raise_marizomib else 1.0)
        _, lo, hi = pm.MEBENDAZOLE_DOG_CSF_AUC24[100]
        ic50 = 10 ** (_m.log10(rng.choice(pm.MEBENDAZOLE_CANINE_GLIOMA_NM))
                      + rng.gauss(0.0, pm.ASSAY_NOISE_SD) + rng.gauss(0.0, pm.LINEAGE_SD))
        csf = _m.exp(rng.uniform(_m.log(lo), _m.log(hi))) / 24.0 / pm.MEBENDAZOLE_MW * 1000 * g
        meb_kill = _m.log(1 + csf * kp / ic50) / 3.0
        kill = marizomib_kill + meb_kill
        other = pri["other_agents_scale"].draw(rng)
        e_ok = min(bl._margins(PARENCHYMA, kill, 0.0, _cat.GROWTH_PER_DAY, other)) > 0

        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        src: list = []
        for a in ("dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)"):   # clodronate dropped
            src.extend(sv.LOADS[a])
        beta = rng.uniform(*dr.BETA_RANGE)
        for ld in sv.LOADS["mebendazole 100 mg/kg/day"]:
            if ld.organ is Organ.HEPATIC:
                p = dr.rate_at_dose(4 / 15, 0.5, beta)
                src.append(sv.Load(Organ.HEPATIC, p, p, "derived", "section 0g probit"))
            else:
                src.append(ld)
        for ld in im.MARIZOMIB_LOADS:
            if raise_marizomib and ld.organ in (Organ.CNS_LOCAL, Organ.SEIZURE):
                # Barrier opening raises normal-brain exposure by the same factor as the tumour's,
                # so the nervous-system rate is scaled, capped below 1.0 to stay a probability.
                src.append(sv.Load(ld.organ, min(0.98, ld.low * g), min(0.99, ld.high * g),
                                   ld.backing, ld.source + " Scaled by the route's gain."))
            else:
                src.append(ld)
        for ld in src:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
        t_ok = all(v * (k if counts[o] > 1 else 1.0) <= 1.0 for o, v in loads.items())
        closes += e_ok
        tol += t_ok
        both += e_ok and t_ok
        if e_ok and not t_ok:
            tox_only += 1
        if t_ok and not e_ok:
            edge_only += 1
            corner.append((round(ic50, 1), round(kp, 3), round(kill, 4)))
    corner.sort()
    mid = corner[len(corner) // 2] if corner else None
    return {
        "proteasome_inhibitor_exposure_also_raised": raise_marizomib,
        "edge_closes": round(closes / n, 3),
        "survivable": round(tol / n, 3),
        "closes_and_survivable": round(both / n, 3),
        "fails_on_the_edge_only": round(edge_only / n, 3),
        "fails_on_toxicity_only": round(tox_only / n, 3),
        "median_failing_corner": (
            None if mid is None else
            {"canine_ic50_nM": mid[0], "kp_uu": mid[1], "total_kill_per_day": mid[2]}),
        "worst_failing_ic50_nM": corner[-1][0] if corner else None,
    }


def how_much_proteasome_exposure_the_budget_affords(n: int = 8_000) -> list[dict]:
    """Raising the proteasome inhibitor's brain exposure closes the edge and fails the gate.

    Neither extreme is the answer, so this sweeps the fraction of the route's gain applied to that
    agent and finds the largest one the nervous-system budget still affords. The gain on the
    tubulin agent is held at the full route value throughout, since nothing it loads is in brain.
    """
    out = []
    base = ROUTES_BY_NAME["transcranial focused ultrasound, volumetric, no implant"]
    for frac in (1.0, 1.15, 1.3, 1.5, 1.75, 2.0, 2.5, 3.0):
        r = _partial_proteasome_gain(frac, base, n)
        r["proteasome_exposure_multiple"] = frac
        out.append(r)
    return out


def _partial_proteasome_gain(frac: float, route: Route, n: int, seed: int = 7) -> dict:
    import math as _m

    from . import buildable as bl
    from . import catalogue as _cat
    from . import edge_monte_carlo as emc
    from . import independent_mechanism as im
    from . import potency_model as pm
    from . import pulsed_kill as pulsed
    from .catalogue import PARENCHYMA

    rng = random.Random(seed)
    pri = {p.name: p for p in emc.PRIORS}
    closes = tol = both = 0
    for _ in range(n):
        g = (rng.uniform(*route.local_gain) * route.duty
             * rng.uniform(*route.parenchymal_fraction))
        kp = pri["kp_uu"].draw(rng)
        kill = pulsed.draw_kill_rate("weekly, every week of the cycle", rng) * kp * frac
        _, lo, hi = pm.MEBENDAZOLE_DOG_CSF_AUC24[100]
        ic50 = 10 ** (_m.log10(rng.choice(pm.MEBENDAZOLE_CANINE_GLIOMA_NM))
                      + rng.gauss(0.0, pm.ASSAY_NOISE_SD) + rng.gauss(0.0, pm.LINEAGE_SD))
        csf = _m.exp(rng.uniform(_m.log(lo), _m.log(hi))) / 24.0 / pm.MEBENDAZOLE_MW * 1000 * g
        kill += _m.log(1 + csf * kp / ic50) / 3.0
        other = pri["other_agents_scale"].draw(rng)
        e_ok = min(bl._margins(PARENCHYMA, kill, 0.0, _cat.GROWTH_PER_DAY, other)) > 0
        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        src: list = []
        for a in ("dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)"):   # clodronate dropped
            src.extend(sv.LOADS[a])
        beta = rng.uniform(*dr.BETA_RANGE)
        for ld in sv.LOADS["mebendazole 100 mg/kg/day"]:
            if ld.organ is Organ.HEPATIC:
                p = dr.rate_at_dose(4 / 15, 0.5, beta)
                src.append(sv.Load(Organ.HEPATIC, p, p, "derived", "section 0g probit"))
            else:
                src.append(ld)
        for ld in im.MARIZOMIB_LOADS:
            if ld.organ in (Organ.CNS_LOCAL, Organ.SEIZURE):
                src.append(sv.Load(ld.organ, min(0.98, ld.low * frac),
                                   min(0.99, ld.high * frac), ld.backing, ld.source))
            else:
                src.append(ld)
        for ld in src:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
        t_ok = all(v * (k if counts[o] > 1 else 1.0) <= 1.0 for o, v in loads.items())
        closes += e_ok
        tol += t_ok
        both += e_ok and t_ok
    return {"edge_closes": round(closes / n, 3), "survivable": round(tol / n, 3),
            "closes_and_survivable": round(both / n, 3)}


#: The thirteenth class the corner would need, and why nothing in the catalogue is it.
WHAT_THE_CORNER_WOULD_TAKE = {
    "requirement": "A kill mechanism that is not tubulin-binding, crosses the intact barrier, and "
                   "whose dose-limiting organ is neither marrow, nor liver, nor brain.",
    "why_nothing_qualifies": "independent_mechanism screened twelve classes on the first three "
                             "conditions and only the proteasome inhibitor passed. Its budget is "
                             "spent on local CNS tolerance, which is the one organ a "
                             "brain-directed route makes worse, so the route and the agent cannot "
                             "both be used at full value.",
    "the_structural_problem": "Barrier opening is not selective between tumour and normal brain. "
                              "It raises both by the same factor, so it scales the kill and the "
                              "nervous-system event rate together.",
    "the_one_route_that_is_selective": "Convection-enhanced delivery infuses into tissue rather "
                                       "than through the vasculature, so it does raise tumour "
                                       "exposure over normal brain. Its defect has always been "
                                       "duty: one infusion is 1/365. An indwelling, repeatably "
                                       "infusable catheter is the forward path, and it is an "
                                       "engineering problem rather than a biological one.",
}


def repeatable_convection_catheter(n: int = 8_000, seed: int = 7) -> list[dict]:
    """The forward path for the corner: convection-enhanced delivery made repeatable.

    Convection infuses into tissue rather than through the vasculature, so unlike barrier opening
    it raises tumour exposure preferentially over normal brain. That is what lets the proteasome
    inhibitor's kill rise without its nervous-system load rising by the same factor. Its only
    defect has ever been duty. This sweeps infusion frequency and reports where the corner closes.

    The selectivity credited here is the honest uncertainty: convection does spread into
    surrounding brain, so the normal-brain load is scaled by a swept fraction of the tumour gain
    rather than by none of it.
    """
    out = []
    for label, duty in (("one infusion", 1 / 365), ("monthly", 1 / 28), ("fortnightly", 1 / 14),
                        ("weekly", 1 / 7), ("twice weekly", 2 / 7), ("continuous infusion", 1.0)):
        r = _convection(duty, n, seed)
        r["schedule"] = label
        r["duty"] = round(duty, 4)
        out.append(r)
    return out


def _convection(duty: float, n: int, seed: int) -> dict:
    import math as _m

    from . import buildable as bl
    from . import catalogue as _cat
    from . import edge_monte_carlo as emc
    from . import independent_mechanism as im
    from . import potency_model as pm
    from . import pulsed_kill as pulsed
    from .catalogue import PARENCHYMA

    ced = ROUTES_BY_NAME["convection-enhanced delivery, single infusion"]
    fus = ROUTES_BY_NAME["transcranial focused ultrasound, volumetric, no implant"]
    rng = random.Random(seed)
    pri = {p.name: p for p in emc.PRIORS}
    closes = tol = both = 0
    for _ in range(n):
        # Convection carries the proteasome inhibitor; ultrasound still carries the oral agent.
        g_ced = rng.uniform(*ced.local_gain) * duty
        g_fus = rng.uniform(*fus.local_gain) * fus.duty * rng.uniform(*fus.parenchymal_fraction)
        # How much of the tumour gain is also felt in normal brain. Swept wide: convection is
        # spatially selective but not perfectly so.
        spill = rng.uniform(0.05, 0.40)
        kp = pri["kp_uu"].draw(rng)
        kill = pulsed.draw_kill_rate("weekly, every week of the cycle", rng) * kp * max(1.0, g_ced)
        _, lo, hi = pm.MEBENDAZOLE_DOG_CSF_AUC24[100]
        ic50 = 10 ** (_m.log10(rng.choice(pm.MEBENDAZOLE_CANINE_GLIOMA_NM))
                      + rng.gauss(0.0, pm.ASSAY_NOISE_SD) + rng.gauss(0.0, pm.LINEAGE_SD))
        csf = _m.exp(rng.uniform(_m.log(lo), _m.log(hi))) / 24.0 / pm.MEBENDAZOLE_MW * 1000 * g_fus
        kill += _m.log(1 + csf * kp / ic50) / 3.0
        other = pri["other_agents_scale"].draw(rng)
        e_ok = min(bl._margins(PARENCHYMA, kill, 0.0, _cat.GROWTH_PER_DAY, other)) > 0

        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        src: list = []
        for a in ("dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)"):   # clodronate dropped
            src.extend(sv.LOADS[a])
        beta = rng.uniform(*dr.BETA_RANGE)
        for ld in sv.LOADS["mebendazole 100 mg/kg/day"]:
            if ld.organ is Organ.HEPATIC:
                p = dr.rate_at_dose(4 / 15, 0.5, beta)
                src.append(sv.Load(Organ.HEPATIC, p, p, "derived", "section 0g probit"))
            else:
                src.append(ld)
        normal_brain = 1.0 + spill * max(0.0, max(1.0, g_ced) - 1.0)
        for ld in im.MARIZOMIB_LOADS:
            if ld.organ in (Organ.CNS_LOCAL, Organ.SEIZURE):
                src.append(sv.Load(ld.organ, min(0.98, ld.low * normal_brain),
                                   min(0.99, ld.high * normal_brain), ld.backing, ld.source))
            else:
                src.append(ld)
        for ld in src:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
        t_ok = all(v * (k if counts[o] > 1 else 1.0) <= 1.0 for o, v in loads.items())
        closes += e_ok
        tol += t_ok
        both += e_ok and t_ok
    return {"edge_closes": round(closes / n, 3), "survivable": round(tol / n, 3),
            "closes_and_survivable": round(both / n, 3)}


#: What a delivery procedure costs on the toxicity budget. The Spleen line reached this first and
#: it applies here unchanged: a local route is not a free dose increase, it substitutes a
#: procedural hazard for a systemic one, and an uncharged procedure is the same generous-prior
#: error as an unmeasured event rate swept flat. Sections 0h and 0i charged nothing, so their
#: figures were overstated. These are the real numbers.
PROCEDURE_RATES = {
    "anaesthesia per session, dog": (0.0005, 0.0133),
    "barrier-opening grade 3, no implant": (0.0, 0.30),
    "implant grade 3 procedure-related, per patient": (0.21, 0.39),
    "implant wound infection": (0.061, 0.061),
}

PROCEDURE_SOURCES = {
    "anaesthesia": "CEPSAF, 98,036 dogs: anaesthetic and sedation-related death 0.17% overall "
                   "(1 in 601), 0.05% in healthy dogs and 1.33% (1 in 75) in SICK dogs, ASA 3 to "
                   "5 (PMID 18466167). A dog with a brain tumour on multi-agent therapy is ASA 3 "
                   "or worse, so the sick-dog figure is the one that applies. Note this is DEATH, "
                   "charged against a budget defined on serious events, which is generous to the "
                   "procedure rather than harsh.",
    "no implant": "Transcranial MR-guided focused ultrasound, 6 patients, 145 barrier-disruption "
                  "trials over 6 cycles at the same targets: no imaging changes related to the "
                  "disruption and no clinical adverse effects (PMID 31899873). Zero of 6 patients "
                  "is weak evidence, so the rate is swept from zero to 30% rather than taken as "
                  "zero.",
    "implant": "Nine-emitter implanted device, 33 patients, 90 monthly sonications: grade 3 "
               "procedure-related events were pre-syncope 3, fatigue 1, WOUND INFECTION 2 and "
               "pain at device connection 7, so 13 grade 3 procedure-related events across 33 "
               "patients (PMID 38396134). Taken as a per-patient rate of 21% to 39% depending on "
               "how many patients had more than one.",
}

#: Sessions over the whole course. Six monthly cycles is what both device trials ran.
SESSIONS = 6


def procedure_load(route_name: str, rng: random.Random, sessions: int = SESSIONS) -> float:
    """The procedural load a route incurs over the whole course."""
    if route_name.startswith("oral"):
        return 0.0
    per_session = rng.uniform(*PROCEDURE_RATES["anaesthesia per session, dog"])
    cumulative_anaesthesia = 1.0 - (1.0 - per_session) ** sessions
    if "implanted multi-emitter" in route_name:
        p = rng.uniform(*PROCEDURE_RATES["implant grade 3 procedure-related, per patient"])
    elif "transcranial" in route_name:
        p = rng.uniform(*PROCEDURE_RATES["barrier-opening grade 3, no implant"])
    elif "depot" in route_name or "convection" in route_name:
        # A craniotomy or a catheter placement, charged as one implant-grade procedure.
        p = rng.uniform(0.05, 0.39)
    elif "intrathecal" in route_name:
        p = 1.0 / 112.0  # about 1 complication in 112 in dogs and cats
    else:
        p = rng.uniform(0.05, 0.30)
    combined = 1.0 - (1.0 - cumulative_anaesthesia) * (1.0 - p)
    return sv.load_from_rate(min(combined, 0.98))


def with_the_procedure_charged(route_name: str, spend: str = "exposure", n: int = 8_000,
                               seed: int = 7, sessions: int = SESSIONS) -> dict:
    """Section 0h re-run with the route paying its own way on the budget."""
    import math as _m

    from . import buildable as bl
    from . import catalogue as _cat
    from . import edge_monte_carlo as emc
    from . import independent_mechanism as im
    from . import potency_model as pm
    from . import pulsed_kill as pulsed
    from .catalogue import PARENCHYMA

    route = ROUTES_BY_NAME[route_name]
    rng = random.Random(seed)
    pri = {p.name: p for p in emc.PRIORS}
    closes = tol = both = 0
    procedural_failures = 0
    for _ in range(n):
        gain = route.effective_gain(rng)
        dose_ratio = 1.0 if spend == "exposure" else min(
            1.0, route.dose_ratio_for_equal_exposure(rng))
        kp = pri["kp_uu"].draw(rng)
        kill = pulsed.draw_kill_rate("weekly, every week of the cycle", rng) * kp
        _, lo, hi = pm.MEBENDAZOLE_DOG_CSF_AUC24[100]
        ic50 = 10 ** (_m.log10(rng.choice(pm.MEBENDAZOLE_CANINE_GLIOMA_NM))
                      + rng.gauss(0.0, pm.ASSAY_NOISE_SD) + rng.gauss(0.0, pm.LINEAGE_SD))
        csf = (_m.exp(rng.uniform(_m.log(lo), _m.log(hi))) / 24.0 / pm.MEBENDAZOLE_MW * 1000
               * gain * dose_ratio)
        kill += _m.log(1 + csf * kp / ic50) / 3.0
        other = pri["other_agents_scale"].draw(rng)
        e_ok = min(bl._margins(PARENCHYMA, kill, 0.0, _cat.GROWTH_PER_DAY, other)) > 0

        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        src: list = []
        for a in ("dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)"):   # clodronate dropped
            src.extend(sv.LOADS[a])
        beta = rng.uniform(*dr.BETA_RANGE)
        for ld in sv.LOADS["mebendazole 100 mg/kg/day"]:
            if ld.organ is Organ.HEPATIC:
                p = dr.rate_at_dose(4 / 15, max(dose_ratio, 1e-4) * 0.5, beta)
                src.append(sv.Load(Organ.HEPATIC, p, p, "derived", "section 0g probit"))
            else:
                src.append(ld)
        src.extend(im.MARIZOMIB_LOADS)
        for ld in src:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
        loads[Organ.PROCEDURAL] = (loads.get(Organ.PROCEDURAL, 0.0)
                                   + procedure_load(route_name, rng, sessions))
        counts[Organ.PROCEDURAL] = counts.get(Organ.PROCEDURAL, 0) + 1
        over = [o for o, v in loads.items() if v * (k if counts[o] > 1 else 1.0) > 1.0]
        t_ok = not over
        if over == [Organ.PROCEDURAL]:
            procedural_failures += 1
        closes += e_ok
        tol += t_ok
        both += e_ok and t_ok
    return {"route": route_name, "spend": spend, "sessions": sessions,
            "edge_closes": round(closes / n, 3), "survivable": round(tol / n, 3),
            "closes_and_survivable": round(both / n, 3),
            "fails_on_the_procedure_alone": round(procedural_failures / n, 3)}


def how_many_sessions_the_budget_affords(route_name: str, n: int = 6_000) -> list[dict]:
    return [with_the_procedure_charged(route_name, "exposure", n, sessions=s)
            for s in (1, 2, 3, 4, 6, 8, 12)]
