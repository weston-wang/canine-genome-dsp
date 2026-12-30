"""The search for a non-tubulin agent that closes the corner `survivable` left open.

THE REQUIREMENT, stated by the model rather than by hand

`survivable.kill_needed_from_an_independent_mechanism()` says 0.054/day at the invading edge on
every computed route. Three filters follow from where the programme fails:

  1. acts through something other than tubulin, so it does not share the cell-type unknown;
  2. reaches cells behind an intact barrier;
  3. its dose-limiting organ is neither marrow nor liver, because both are already spent.

THE SEARCH

Classes with a brain-penetrant member were screened against the three filters. `SCREEN` records
every one and why it passed or failed, so the negative result is auditable.

WHAT CAME BACK

One agent passes all three: marizomib, an irreversible pan-proteasome inhibitor. Its toxicity in a
749-patient randomised trial is neurological and psychiatric, and the haematological and
biochemistry profiles were NOT different from the control arm, which is the organ profile the
budget needs. Its mechanism also has lineage support that tubulin does not: a histiocytic sarcoma
line from another mammal was screened against an FDA-approved library and proteasome inhibitors
came out as the sensitive class.

WHAT STOPS IT BEING SCORED AS A CLOSED ROUTE

  * No plasma concentration at the dose used in the trial could be found, so no kill rate can be
    derived the way RGN3067's and mebendazole's were. This module therefore INVERTS the question
    and computes the concentration the margin requires.
  * The drug is irreversible and pulsed. A sustained-concentration model is the wrong shape for
    it, and nothing here corrects for that.
  * It did not prolong survival in that trial. That is an efficacy result in a different tumour,
    not a statement about rate, but it is the reason this is a lead and not an answer.
"""

from __future__ import annotations

import math
import random

from .. import pkpd as _pk
from . import edge_monte_carlo as emc
from . import potency_model as pm
from . import pulsed_kill as pulsed
from . import survivable as sv
from .catalogue import PARENCHYMA
from .toxicity import Organ

#: Every class considered, and the filter it failed. Recorded so the negative result is auditable.
SCREEN = {
    "proteasome inhibition (marizomib)": "PASSES all three. Scored below.",
    "proteasome inhibition (bortezomib, carfilzomib, ixazomib)":
        "Fails filter 2. These are the agents marizomib was designed to replace: they do not "
        "reach brain, which is why marizomib exists.",
    "nitrosourea alkylation (lomustine)":
        "Fails filter 3. Neutropenia in 65-76% of treated dogs (PMID 35249267, 39467014) would "
        "take the marrow budget on its own, and its kill rate in this model is uncited.",
    "XPO1 inhibition (selinexor, verdinexor)":
        "Fails filter 3. Thrombocytopenia is the class dose-limiting event, on the spent axis.",
    "HDAC inhibition (panobinostat, vorinostat)":
        "Fails filter 3. Thrombocytopenia and neutropenia lead the class.",
    "ClpP agonism (dordaviprone)":
        "Passes 1 to 3 and is already in every phase, but no kill rate can be derived: no unbound "
        "tumour level and no potency in these cells.",
    "PARP inhibition (niraparib)":
        "Fails filter 3 and needs a repair defect this tumour is not shown to have.",
    "CDK4/6 arrest (abemaciclib)":
        "Fails the requirement itself. Arrest scales kill and growth by the same factor, so it "
        "cannot change the sign of a margin.",
    "radiation to the edge":
        "Passes 1 and 2. It is a finite course rather than a sustained rate, and normal-brain "
        "tolerance caps it, so it cannot supply a per-day rate indefinitely.",
    "PI3K/mTOR (paxalisib)":
        "Already in the forward-looking phase; it covers a route rather than supplying edge kill.",
    "MEK inhibition (trametinib)":
        "Conditional on the tumour being MAPK-driven, so it cannot carry every route.",
    "alkylation (temozolomide)": "Fails filter 3. Marrow is its dose-limiting organ.",
}

#: Cytotoxic IC50 of marizomib in human glioblastoma lines, nM (PMID 39204194, LN229 and U118).
MARIZOMIB_GLIOMA_IC50_NM = (241.0, 244.0)
MARIZOMIB_ASSAY_DAYS = (1.0, 2.0)          # the paper read viability at 24 h and 48 h
MARIZOMIB_BRAIN_TO_BLOOD = 0.30            # rat, TOTAL drug (PMID 26681765)

#: A histiocytic sarcoma line of another mammal, screened against an FDA-approved library: the
#: proteasome inhibitors were the sensitive class (PMID 38880614).
HISTIOCYTIC_PROTEASOME_IC50_NM = {"carfilzomib": (10.2, 13.0), "bortezomib": (15.5, 16.0)}

#: Grade 3/4 rates in the randomised trial, marizomib arm vs control arm (PMID 38502052, n=371
#: and n=362). The EXCESS over control is what the drug is charged for, because the control arm
#: was already receiving radiation and an alkylator.
MARIZOMIB_RATES = {
    "nervous system": (0.334, 0.202),
    "psychiatric": (0.143, 0.028),
    "blood and lymphatic": (0.100, 0.094),
    "gastrointestinal": (0.094, 0.033),
}

MARIZOMIB_LOADS = (
    sv.Load(Organ.CNS_LOCAL, 0.334 - 0.202, 0.334, "measured in people",
            "Grade 3/4 nervous-system events 33.4% against 20.2% on the control arm. The low end "
            "charges the excess, the high end the whole rate."),
    sv.Load(Organ.SEIZURE, 0.143 - 0.028, 0.143, "measured in people",
            "Grade 3/4 psychiatric events 14.3% against 2.8%. Carried on the shared CNS-"
            "irritability axis with radiation."),
    sv.Load(Organ.MARROW, 0.0, 0.100 - 0.094, "measured in people",
            "Blood and lymphatic grade 3/4 10.0% against 9.4%: the trial states the "
            "haematological and biochemistry profiles did not differ between arms."),
)


def required_unbound_brain_nM(kill_needed: float | None = None) -> dict:
    """Invert the rate model: what concentration would deliver the missing kill?"""
    if kill_needed is None:
        kill_needed = sv.kill_needed_from_an_independent_mechanism()
    out = {}
    for days in MARIZOMIB_ASSAY_DAYS:
        for ic50 in MARIZOMIB_GLIOMA_IC50_NM:
            out[(days, ic50)] = ic50 * (math.exp(kill_needed * days) - 1.0)
    lo, hi = min(out.values()), max(out.values())
    return {"kill_needed_per_day": kill_needed,
            "unbound_brain_nM_needed": (round(lo, 1), round(hi, 1)),
            "as_a_fraction_of_its_own_ic50": (round(lo / max(MARIZOMIB_GLIOMA_IC50_NM), 3),
                                              round(hi / min(MARIZOMIB_GLIOMA_IC50_NM), 3)),
            "blood_nM_needed_at_the_rat_ratio": (round(lo / MARIZOMIB_BRAIN_TO_BLOOD, 1),
                                                 round(hi / MARIZOMIB_BRAIN_TO_BLOOD, 1)),
            "why_this_is_not_a_closure": (
                "No plasma concentration at the trial dose was found, so whether this is reached "
                "is unknown. The drug is also irreversible and pulsed, so a sustained-"
                "concentration model is the wrong shape for it.")}


def marizomib_is_survivable_with(phase: str, n: int = 20_000, seed: int = emc.SEED) -> dict:
    """Does adding it to a phase stay inside the budget? Its own loads are swept."""
    agents = sv.PHASES[phase]
    rng = random.Random(seed)
    ok = 0
    for _ in range(n):
        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        for a in agents:
            for ld in sv.LOADS[a]:
                loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
                counts[ld.organ] = counts.get(ld.organ, 0) + 1
        for ld in MARIZOMIB_LOADS:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
        ok += all(v * (k if counts[o] > 1 else 1.0) <= 1.0 for o, v in loads.items())
    return {"phase": phase, "share_survivable_with_marizomib_added": round(ok / n, 3),
            "share_survivable_without": sv.phase_report(phase, n=n)["share_of_sweep_survivable"]}


def closes_the_corner(marizomib_kill: float, lineage_fold: float, programme: str =
                      "mebendazole 200, obtainable today", n: int = 4_000,
                      seed: int = emc.SEED) -> float:
    """Share of draws closing at the edge AND survivable, with a tubulin-independent kill added
    at a FIXED rate, at a pinned value of the shared cell-type unknown."""
    cfg = sv.PROGRAMMES[programme]
    agents = sv.PHASES[cfg["phase"]]
    rng = random.Random(seed)
    pri = {p.name: p for p in emc.PRIORS}
    hits = 0
    for _ in range(n):
        lineage = math.log10(lineage_fold)
        kp = pri["kp_uu"].draw(rng)
        occ_e, _, days = sv._occupancy(rng, pri, cfg["use_rgn"], cfg["meb_dose"], lineage, kp)
        kill = math.log(1 + occ_e) / days + marizomib_kill
        duty = pri["duty"].draw(rng)
        other = pri["other_agents_scale"].draw(rng)
        e_ok = min(sv._margins(PARENCHYMA, kill, duty, _pk.GROWTH_PER_DAY, other,
                               cfg["pax"])) > 0
        if not e_ok:
            continue
        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        for a in agents:
            for ld in sv.LOADS[a]:
                loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
                counts[ld.organ] = counts.get(ld.organ, 0) + 1
        for ld in MARIZOMIB_LOADS:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
        hits += all(v * (k if counts[o] > 1 else 1.0) <= 1.0 for o, v in loads.items())
    return round(hits / n, 3)


KILL_GRID = (0.0, 0.02, 0.04, 0.054, 0.08, 0.12)

#: Programmes once the proteasome inhibitor is added, including one that DROPS the forward-looking
#: microtubule agent entirely. That agent has no safety data in any species, so its swept load is
#: most of what keeps the forward-looking programme's survivable share at 64%.
WITH_PROTEASOME = {
    "today's agents plus the proteasome inhibitor":
        "mebendazole 200, obtainable today",
    "today's agents at the lower dose, plus the proteasome inhibitor":
        "mebendazole 100, obtainable today",
    "the same at the full dose, with the weekly agent held back for the liver":
        "mebendazole 200 without dordaviprone",
    "forward-looking agent plus the proteasome inhibitor":
        "RGN3067, forward-looking",
}


def scored(programme: str, schedule: str = "weekly, every week of the cycle",
           lineage_fold: float | None = None, n: int = 6_000, seed: int = emc.SEED) -> dict:
    """Closes at the edge AND survivable, with the proteasome inhibitor's kill drawn from the
    pulsed-occupancy model and its organ loads charged."""
    cfg = sv.PROGRAMMES[programme]
    agents = sv.PHASES[cfg["phase"]]
    rng = random.Random(seed)
    pri = {p.name: p for p in emc.PRIORS}
    closes = tol = both = 0
    for _ in range(n):
        lineage = (math.log10(lineage_fold) if lineage_fold is not None
                   else rng.gauss(0.0, pm.LINEAGE_SD))
        kp = pri["kp_uu"].draw(rng)
        occ_e, _, days = sv._occupancy(rng, pri, cfg["use_rgn"], cfg["meb_dose"], lineage, kp)
        kill = math.log(1 + occ_e) / days + pulsed.draw_kill_rate(schedule, rng) * kp
        duty = pri["duty"].draw(rng)
        other = pri["other_agents_scale"].draw(rng)
        e_ok = min(sv._margins(PARENCHYMA, kill, duty, _pk.GROWTH_PER_DAY, other, cfg["pax"])) > 0
        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        for a in agents:
            for ld in sv.LOADS[a]:
                loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
                counts[ld.organ] = counts.get(ld.organ, 0) + 1
        for ld in MARIZOMIB_LOADS:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
        t_ok = all(v * (k if counts[o] > 1 else 1.0) <= 1.0 for o, v in loads.items())
        closes += e_ok
        tol += t_ok
        both += e_ok and t_ok
    return {"edge_closes": round(closes / n, 3), "survivable": round(tol / n, 3),
            "both": round(both / n, 3)}


def comparison(n: int = 6_000) -> dict:
    return {label: scored(prog, n=n) for label, prog in WITH_PROTEASOME.items()}


def comparison_across_cell_type(n: int = 3_000) -> dict:
    return {label: {f: scored(prog, lineage_fold=f, n=n)["both"]
                    for f in (1.0, 3.0, 10.0, 30.0, 100.0)}
            for label, prog in WITH_PROTEASOME.items()}


def corner_table(programme: str = "mebendazole 200, obtainable today", n: int = 3_000) -> dict:
    """How much of the open corner a tubulin-independent kill of each size would close."""
    return {k: {f: closes_the_corner(k, f, programme=programme, n=n)
                for f in (1.0, 3.0, 10.0, 30.0, 100.0)} for k in KILL_GRID}


def report() -> dict:
    return {"screen": SCREEN, "required": required_unbound_brain_nM(),
            "survivable_added": {p: marizomib_is_survivable_with(p)
                                 for p in ("kill phase, obtainable today",
                                           "kill phase, forward-looking")},
            "corner_table": corner_table(),
            "corner_table_forward": corner_table("RGN3067, forward-looking"),
            "schedules": pulsed.schedule_table(),
            "comparison": comparison(),
            "comparison_across_cell_type": comparison_across_cell_type(),
            "lineage_support": HISTIOCYTIC_PROTEASOME_IC50_NM}
