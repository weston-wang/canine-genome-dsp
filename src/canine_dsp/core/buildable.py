"""Constructs that do not exist yet but can be BUILT, and what they do to both gates.

WHY THIS EXISTS

The twelve-class screen in `independent_mechanism` only considered products that already exist.
The user's bar is wider: a forward path counts if it is really something that can be made. The
lymph node line is already closing its corners that way. This module screens the buildable
classes, says for each what exists today and what would have to be made, and scores the one that
survives the screen.

WHY A CONSTRUCT IS THE RIGHT ANSWER HERE RATHER THAN ANOTHER DRUG

`ceiling_attribution` shows what now caps the best programme. It is NOT potency and it is not the
proteasome inhibitor. It is one organ:

  * best programme, 18% of draws over budget, ALL of it the licensed microtubule drug's liver;
  * forward-looking programme, 37% over budget, ALL of it the unpublished marrow load of a
    compound nobody has dosed.

Both ceilings are one agent's load on one organ. Neither is lifted by a better small molecule,
because the small molecules that reach brain land on marrow or liver. A cell therapy lands on
neither: its dose-limiting events are immune-mediated, an axis this programme barely touches.
"""

from __future__ import annotations

import math
import random

from .. import pkpd as _pk
from . import edge_monte_carlo as emc
from . import potency_model as pm
from . import pulsed_kill as pulsed
from . import survivable as sv
from .catalogue import CELL_ACCESS, ESCAPES, LEPTOMENINGEAL, PARENCHYMA
from .dormancy import DormancyModel
from .regimen import Agent, Axis, Layer, Regimen
from .toxicity import Organ

SCREEN = {
    "engineered cell therapy against CD204": {
        "exists_today": "The target is the best-evidenced thing here. CD204 was positive in 50 of "
                        "50 canine histiocytic sarcomas and negative in 80 of 81 other canine "
                        "round-cell tumours and pleomorphic sarcomas (PMID 22901707); a canine "
                        "line expresses CD11c, CD14, CD18, CD45, CD172a and CD204 (PMID 29490634). "
                        "The platform exists in dogs: a CD20 CAR was made by RNA electroporation, "
                        "infused into a dog with lymphoma and tolerated (PMID 27401141), and "
                        "canine T cells expand ex vivo to 10^9 (PMID 43062967).",
        "must_be_built": "A caninised binder against CD204, carried on a stable vector rather "
                         "than transient RNA, with armouring for persistence.",
        "parts_demonstrated": "Yes, and the gap is the one the canine authors themselves name: "
                              "their RNA CAR gave transient activity and they concluded stable "
                              "expression is what is needed. That is an engineering gap, not a "
                              "mechanism gap.",
        "verdict": "SCORED BELOW, and it does not help: see the computed result.",
    },
    "engineered cell therapy against CD18": {
        "exists_today": "CD18 is positive in 50 of 50 canine histiocytic sarcomas.",
        "must_be_built": "The same caninised-binder and stable-vector platform.",
        "parts_demonstrated": "The target is demonstrated; the safety of hitting it is not, and "
                              "the inherited-deficiency phenotype argues strongly against it.",
        "verdict": "REJECTED on the target, not the platform. CD18 is on every leukocyte; the "
                   "inherited absence of it is a fatal immunodeficiency, so a persistent CAR "
                   "against it would reproduce that disease. Not scored.",
    },
    "bispecific T-cell engager against CD204": {
        "exists_today": "The same CD204 target evidence as the cell therapy above.",
        "must_be_built": "A caninised bispecific protein binding CD204 and canine CD3.",
        "parts_demonstrated": "Partly. The protein is easier to make than a cell therapy, but it "
                              "is a protein: antibody access to brain behind an intact barrier is "
                              "0.001 in this model against 0.50 for a trafficking cell.",
        "verdict": "REJECTED for the invading edge on delivery. It remains reasonable for the "
                   "blood-side mass, which is already closed.",
    },
    "antibody-drug conjugate against CD204": {
        "exists_today": "The same CD204 target evidence; the payload classes are mature.",
        "must_be_built": "A caninised antibody, a linker and a payload, then conjugation.",
        "parts_demonstrated": "Partly: the antibody and the payload chemistry are mature, the "
                              "caninisation and the brain delivery are not.",
        "verdict": "REJECTED on two counts. Same antibody-delivery problem at the edge, and every "
                   "mature payload class is either a microtubule poison, which is the mechanism "
                   "whose unknown this is meant to avoid, or a DNA damaging agent, whose "
                   "dose-limiting organ is the spent marrow.",
    },
    "targeted radionuclide against CD204": {
        "exists_today": "The same CD204 target evidence; radiolabelling is routine.",
        "must_be_built": "A caninised antibody, a chelator, an isotope supply and licensed "
                         "handling for a radioactive dog.",
        "parts_demonstrated": "Partly: radiolabelling and chelation are routine, the caninised "
                              "antibody and the isotope supply chain are not in place.",
        "verdict": "REJECTED. Antibody delivery again, and the dose-limiting organ of a systemic "
                   "radioconjugate is marrow. *** BOTH HALVES OF THAT REJECTION ARE ABOUT THE "
                   "CARRIER AND NEITHER IS ABOUT THE MECHANISM, AND IT NEVER ASKED ABOUT LET. "
                   "Corrected 2027-01-02: the class SPLITS. A BETA emitter carries the same "
                   "repair-dependent alpha as the field and so can NEVER be a second closer for "
                   "a row that fails on the radiosensitivity, whatever the carrier -- a stronger "
                   "and more general refusal than the one recorded here. An ALPHA emitter does "
                   "NOT inherit it, and is this row's first candidate failing for an unrelated "
                   "reason, its own binding constraint being COVERAGE at one to three cell "
                   "lengths. The delivery and marrow objections above STAND and are why the row "
                   "still does not close. See the_verdicts_as_theorems."
                   "the_radionuclide_class_split_by_linear_energy_transfer. ***",
    },
    "re-engineered agent that failed on delivery or persistence": {
        "exists_today": "Two real cases. The approved proteasome inhibitors fail on brain entry "
                        "rather than mechanism, which is what marizomib already fixes. The canine "
                        "CAR failed on persistence rather than mechanism.",
        "must_be_built": "Stable vector-encoded expression in place of transient RNA.",
        "parts_demonstrated": "Yes, in both cases the failure was engineering rather than "
                              "mechanism.",
        "verdict": "This IS the construct above, arrived at from the other direction.",
    },
}

#: Found only by searching in Japanese: a primary intracranial histiocytic sarcoma in a dog,
#: resected and then given LOW-DOSE lomustine, 45 mg/m2 every 4 to 5 weeks, 278 days of dosing to
#: a cumulative 400 mg/m2, surviving 359 days (PMID 39761568, JAAHA 2025). The English-language
#: searches run earlier returned nothing for this. It matters because the screen in
#: `independent_mechanism` rejected lomustine on its FULL-dose neutropenia rate, and this is the
#: same dose-backing-off pattern that made the best programme work.
INTRACRANIAL_LOMUSTINE_CASE = {
    "dose": "45 mg/m2 every 4 to 5 weeks after resection, 278 days of dosing, cumulative "
            "400 mg/m2",
    "outcome": "died day 359; no necropsy, so the cause is not established",
    "marrow": "grade 2 to 3 neutropenia, reversible, no dose reduction or interruption needed "
              "before day 278; thrombocytopenia then ended dosing",
    "liver": "ALT 336 U/L against a reference of 17 to 78 on day 96, managed with "
             "ursodeoxycholic acid and later normal",
    "why_it_changes_the_screen": "Lomustine was rejected at full dose on marrow. At this dose it "
            "ran for nine months in a dog with a BRAIN-SITE tumour of exactly this type, which is "
            "the only canine brain-site outcome for this disease in any of the agents screened.",
}

def _derived_lomustine_marrow():
    """The DERIVED marrow load, replacing a flat 0 to 65% sweep that was still read here.

    `derived_rates.LOMUSTINE_MARROW` was built on 2026-12-30 and only one caller ever consumed it;
    this module, the site verdicts and the ceiling attribution all kept drawing the flat range,
    whose mean rate (32.5%) is higher than the derived median (26.5%) and whose shape carries no
    information from the full-dose observation at all.
    """
    from . import derived_rates as dr
    return dr.DerivedLoad(
        dr.LOMUSTINE_MARROW,
        "Derived from the full-dose canine neutropenia rate (65%, PMID 35249267) by the probit on "
        "log dose, with the brain-site dog that needed no dose reduction for 278 days carried as a "
        "likelihood (PMID 39761568). No rate is published at 45 mg/m2 itself.")


LOW_DOSE_LOMUSTINE_LOADS = (
    _derived_lomustine_marrow(),
    sv.Load(Organ.HEPATIC, 0.0, 0.33, "bounded by the full dose",
            "Hepatotoxicity is lomustine's cumulative limit at full dose (PMID 14765735). The "
            "brain-site dog had a grade 2 to 3 ALT rise at day 96 that resolved on treatment."),
)

#: What a cell therapy costs. Immune-mediated events are the class's dose-limiting toxicity, and
#: the on-target effect is depletion of normal macrophage lineage.
CAR_LOADS = (
    sv.Load(Organ.IMMUNE_MEDIATED, 0.059, 1 / 3, "NONE",
            "No canine CAR against this target exists, so no rate. The low end is the serious-"
            "event rate of the one canine antibody immunotherapy with a published series, 3 of "
            "51 dogs (PMID 42247661); the high end is the whole range a tolerable dose could "
            "have. Cytokine release and on-target depletion of normal macrophages sit here."),
    sv.Load(Organ.MARROW, 0.0, 0.10, "NONE",
            "Lymphodepletion before infusion is standard and loads marrow transiently. No canine "
            "figure. Swept."),
)

CAR_PHASE = ("marizomib", "CD204 CAR", "dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)",
             )


def lomustine_programme(n: int = 6_000, schedule: str = "weekly, every week of the cycle",
                        seed: int = emc.SEED, include_mebendazole: bool = True) -> dict:
    """Low-dose lomustine added to the best programme. Lomustine is NOT antigen-directed and NOT
    tubulin-binding, so unlike a CAR it can lift the route that binds the edge."""
    from . import independent_mechanism as im
    rng = random.Random(seed)
    pri = {p.name: p for p in emc.PRIORS}
    closes = tol = both = 0
    for _ in range(n):
        kp = pri["kp_uu"].draw(rng)
        kill = pulsed.draw_kill_rate(schedule, rng) * kp
        if include_mebendazole:
            _, lo, hi = pm.MEBENDAZOLE_DOG_CSF_AUC24[100]
            ic50 = 10 ** (math.log10(rng.choice(pm.MEBENDAZOLE_CANINE_GLIOMA_NM))
                          + rng.gauss(0.0, pm.ASSAY_NOISE_SD) + rng.gauss(0.0, pm.LINEAGE_SD))
            csf = math.exp(rng.uniform(math.log(lo), math.log(hi))) / 24.0 / pm.MEBENDAZOLE_MW * 1000
            kill += math.log(1 + csf * kp / ic50) / 3.0
        # Lomustine's kill rate was SWEPT FLAT from nothing to 0.05/day here until 2026-12-31,
        # which is the generous-prior error this project's standing rule forbids, and it was
        # generous in both directions at once: it charged a non-responding dog a kill rate, and it
        # capped a responding one below what the measurement supports. It is now DERIVED from the
        # only efficacy figure on this line measured in this disease in dogs -- an objective
        # response in 46% of 59 dogs (PMID 17338159) -- with the two states drawn separately.
        from . import target_resynthesis as trs
        responds = rng.random() < rng.uniform(*trs.LOMUSTINE_RESPONSE_SHARE)
        kill += trs.lomustine_kill_per_day(rng, responds)
        other = pri["other_agents_scale"].draw(rng)
        e_ok = min(_margins(PARENCHYMA, kill, 0.0, _pk.GROWTH_PER_DAY, other)) > 0
        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        src = [ld for a in ("dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)")
               for ld in sv.LOADS[a]]
        if include_mebendazole:
            src += list(sv.LOADS["mebendazole 100 mg/kg/day"])
        src += list(im.MARIZOMIB_LOADS) + list(LOW_DOSE_LOMUSTINE_LOADS)
        for ld in src:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
        t_ok = all(v * (k if counts[o] > 1 else 1.0) <= 1.0 for o, v in loads.items())
        closes += e_ok
        tol += t_ok
        both += e_ok and t_ok
    return {"edge_closes": round(closes / n, 3), "survivable": round(tol / n, 3),
            "edge_closes_and_survivable": round(both / n, 3),
            "mebendazole_included": include_mebendazole}


def ceiling_attribution(phase: str, n: int = 20_000, seed: int = emc.SEED) -> dict:
    """Which organ, loaded by which agent, is over budget in the draws that fail."""
    from . import independent_mechanism as im
    agents = sv.PHASES[phase]
    rng = random.Random(seed)
    fails: dict = {}
    for _ in range(n):
        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        contrib: dict = {}
        src = [(a, ld) for a in agents for ld in sv.LOADS[a]]
        src += [("the proteasome inhibitor", ld) for ld in im.MARIZOMIB_LOADS]
        for a, ld in src:
            v = ld.draw(rng)
            loads[ld.organ] = loads.get(ld.organ, 0.0) + v
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
            contrib[(ld.organ, a)] = contrib.get((ld.organ, a), 0.0) + v
        for o, v in loads.items():
            if v * (k if counts[o] > 1 else 1.0) > 1.0:
                worst = max((val, a) for (oo, a), val in contrib.items() if oo is o)[1]
                key = (o.value, worst)
                fails[key] = fails.get(key, 0) + 1
    return {f"{o} ({a})": round(c / n, 3)
            for (o, a), c in sorted(fails.items(), key=lambda kv: -kv[1])}


def _car_agent(potency: float, compartment: str) -> Agent:
    return Agent("CD204 CAR", Axis.IMMUNE_EFFECTOR, Layer.RECEPTOR, potency,
                 CELL_ACCESS[compartment], 1.0, False, division_gated=False,
                 antigen_directed=True,
                 note="A trafficking cell crosses actively, so access is 0.50 rather than an "
                      "antibody's 0.001. Not division-gated, so it reaches a persister. Antigen-"
                      "directed, so antigen loss defeats it and it can never be the only arm.")


def _margins(compartment: str, cytotoxic_kill: float, car_potency: float, growth: float,
             other_scale: float) -> list:
    base = sv._margins  # noqa: F841  (kept for symmetry; the regimen is rebuilt here)
    from . import microtubule_route as mr
    built = mr.build(compartment, duty=0.80, potency=cytotoxic_kill,
                     access=mr.RGN3067_BRAIN_TO_PLASMA)
    agents = []
    for a in built.agents:
        if a.name.startswith("hydroxychloroquine") or a.name == "paxalisib":
            continue
        if a.name in mr.DROPPED_FROM_THE_CURRENT_PROGRAMME:
            continue   # see microtubule_route.DROPPED_FROM_THE_CURRENT_PROGRAMME
        if a.name in mr.CARRIED_OVER:
            a = Agent(a.name, a.axis, a.layer, a.potency * other_scale, a.access, a.duty,
                      a.obtainable, a.division_gated, a.antigen_directed, a.note)
        agents.append(a)
    agents.append(_car_agent(car_potency, compartment))
    reg = Regimen("proteasome inhibitor plus CAR", agents)
    d = DormancyModel()
    return [(d.margin(reg, e, growth) if "persister" in e.name
             else reg.effective_kill_against(e) - growth) for e in ESCAPES]


def scored(car_potency: float, lineage_fold: float | None = None, n: int = 6_000,
           schedule: str = "weekly, every week of the cycle", seed: int = emc.SEED) -> dict:
    """Both gates for the construct programme. No liver-loading microtubule drug in it at all."""
    rng = random.Random(seed)
    pri = {p.name: p for p in emc.PRIORS}
    closes = tol = both = csf = 0
    for _ in range(n):
        kp = pri["kp_uu"].draw(rng)
        kill = pulsed.draw_kill_rate(schedule, rng) * kp
        growth = _pk.GROWTH_PER_DAY
        other = pri["other_agents_scale"].draw(rng)
        e_ok = min(_margins(PARENCHYMA, kill, car_potency, growth, other)) > 0
        c_ok = min(_margins(LEPTOMENINGEAL, pulsed.draw_kill_rate(schedule, rng),
                            car_potency, growth, other)) > 0
        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        from . import independent_mechanism as im
        src = [ld for a in ("dordaviprone 625 mg weekly", "anti-PD-1 (gilvetmab)")
               for ld in sv.LOADS[a]]
        src += list(im.MARIZOMIB_LOADS) + list(CAR_LOADS)
        for ld in src:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
        t_ok = all(v * (k if counts[o] > 1 else 1.0) <= 1.0 for o, v in loads.items())
        closes += e_ok
        tol += t_ok
        both += e_ok and t_ok
        csf += c_ok and t_ok
    return {"edge_closes": round(closes / n, 3), "survivable": round(tol / n, 3),
            "edge_closes_and_survivable": round(both / n, 3),
            "spinal_fluid_closes_and_survivable": round(csf / n, 3),
            "independent_of_the_cell_type_unknown": lineage_fold is None}


CAR_POTENCY_GRID = (0.0, 0.05, 0.10, 0.15, 0.20, 0.30)


def potency_grid(n: int = 4_000) -> dict:
    return {p: scored(p, n=n) for p in CAR_POTENCY_GRID}


def minimum_car_potency(target: float = 0.95, n: int = 4_000) -> float | None:
    for p in CAR_POTENCY_GRID:
        if scored(p, n=n)["edge_closes"] >= target:
            return p
    return None


WHY_THE_CELL_TYPE_UNKNOWN_DISAPPEARS = (
    "Neither agent in this programme binds tubulin, so the shared potency unknown that drove 42% "
    "of the variance is simply absent from it. There is no column for it to vary along.",
    "What replaces it is a different unknown: the CAR's own kill rate, which no canine construct "
    "has yet produced. That is swept over the grid above rather than assumed, and the grid says "
    "what it must reach.",
)

WHAT_THIS_STILL_DOES_NOT_CLOSE = (
    "Antigen loss. A CAR is antigen-directed, so the route where the tumour stops displaying the "
    "target defeats it by construction. The proteasome inhibitor, which is not antigen-directed, "
    "is what covers that route, and it is the reason the CAR can never be the only arm.",
    "Manufacture. An autologous cell therapy takes weeks per dog, which the surgery and radiation "
    "window has to absorb. Nothing here models that delay.",
    "The on-target cost. CD204 is a macrophage receptor, so a persistent CAR against it depletes "
    "normal macrophage lineage for as long as it persists. That is charged on the immune axis at "
    "a swept rate, because no canine figure exists.",
)
