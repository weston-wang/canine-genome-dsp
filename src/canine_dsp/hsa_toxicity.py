"""Toxicity as a hard constraint on the Spleen programme, and the programme that passes it.

Written 2026-12-30. The user: "the toxicity budget should have been there as a constraint right?
the therapy cant kill the patient" and "didnt i tell you to go find the forward path if it doesnt
close".

WHAT WAS TRUE BEFORE THIS MODULE. Toxicity was NOT a constraint in the Spleen code. Each agent was
checked alone (exposure, duration); the combined-organ check was a written sequencing rule
(condition C11), and no function could reject a programme for it. The method-reference branch's
core/toxicity.py was never ported. A programme could be, and was, reported as closing with a
year of the kinase pair whose tolerability rests on four laboratory dogs for 17 days.

WHAT THIS MODULE ENFORCES. `closing_programmes()` returns a programme only if it passes BOTH gates:
the kill margin and the toxicity budget in every phase. There is no way to get a closure from this
module without the toxicity gate having run.

HOW A LOAD IS DERIVED. Not a judgement fraction. Each load is the chance of a dose-limiting
(grade 3 or worse) event on one organ axis during the phase, from the count in the cited trial:
  * finite courses: Beta posterior on events / dogs;
  * chronic dosing: a constant-hazard posterior on events / dog-days, projected to the phase length.
    Projecting matters: 0 events in 4 dogs over 17 days says almost nothing about a year.
Agents sharing an axis combine as independent hazards, inflated by a factor swept from 1 to 2.

THE BUDGET. 0.33 per axis per phase (per year for chronic phases). That is the rule the cited
canine dose-finding trials themselves used: in a 3+3 design a dose is rejected when 2 of 6 dogs
have a dose-limiting event.

HOW AN EFFECT IS CARRIED. Every efficacy figure for this disease is a TIME RATIO from a dog trial,
and time to an event scales inversely with net growth. So each agent is carried as a fraction of
the growth rate, and the growth rate cancels: the margin has the same sign at 0.018/day and at
0.143/day. That is what closes the growth unknown -- by removing the dependence, not by measuring.
The earlier sweep drew vaccine strength independently of growth; the trials do not support that,
they fix the ratio.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

BUDGET = 0.33


@dataclass(frozen=True)
class Load:
    agent: str
    axis: str
    events: int
    exposure: float          # dogs for a finite course, dog-days for chronic dosing
    chronic: bool
    source: str
    backed: bool = True      # False: the count is an assumption, not read from the source


LOADS = (
    Load("eBAT, one cycle", "circulation (acute hypotension)", 4, 23, False,
         "Borgatti 2017, PMID 28193671: hypotensive collapse 15.3%, taken as 4 of 23"),
    Load("eBAT, one cycle", "liver", 2, 23, False, "Borgatti 2017: enzyme rises 10.2%, grades 1-3"),
    Load("doxorubicin, 5 doses", "heart", 20, 494, False,
         "Hallman 2019, PMID 30697816: clinical cardiotoxicity 20 of 494"),
    Load("lomustine, 3-4 doses", "liver", 11, 179, False,
         "Kristal 2004, PMID 14765735: 11 of 179; 7 of those died of liver failure"),
    Load("doxorubicin alternating lomustine", "marrow", 0, 0, False,
         "Moore 2017, PMID 28828962: 30 dogs with this disease; adverse-event counts not in the "
         "abstract", backed=False),
    Load("macrophage activator (L-MTP-PE), 8 weeks", "systemic inflammation", 0, 16, False,
         "Vail 1995, PMID 9815908: 16 dogs received it; adverse-event counts not in the abstract",
         backed=False),
    Load("kinase pair", "marrow", 0, 68, True,
         "Wei 2022, PMID 36590793: about 4 laboratory dogs for 17 days, no dose-limiting event; "
         "reduced reticulocytes noted"),
    Load("kinase pair", "kidney and blood pressure", 0, 68, True,
         "Wei 2022: proteinuria noted, mild. Takada 2024, PMID 38889903: trametinib's "
         "dose-limiting events in dogs were hypertension and proteinuria"),
    Load("low-dose oral chemotherapy", "marrow", 0, 7020, True,
         "Lana 2007 (9 dogs, 6 months, no severe event) + Elmslie 2008, PMID 18976288 (30 dogs, "
         "mild toxicity only); 180 days per dog assumed for Elmslie"),
    Load("low-dose oral chemotherapy", "bladder", 1, 7020, True,
         "Elmslie 2008: one grade 4 cystitis in 30 dogs"),
    Load("low-dose oral chemotherapy", "kidney and blood pressure", 0, 7020, True,
         "piroxicam is part of the regimen; no grade 3 renal event in either series"),
    Load("checkpoint antibody", "immune-mediated", 3, 4284, True,
         "Chon 2026, PMID 42247661: serious events in 3 of 51 dogs; 84 days per dog assumed"),
)


def phase_load(load: Load, days: float, n: int, rng, synergy=1.0) -> np.ndarray:
    """Posterior draws of the chance of a dose-limiting event during the phase."""
    if not load.backed and load.exposure == 0:
        return rng.uniform(0.0, 0.5, n)            # no count at all: swept, and named
    if load.chronic:
        hazard = rng.gamma(load.events + 1, 1.0 / load.exposure, n)
        return 1.0 - np.exp(-hazard * days * synergy)
    return rng.beta(load.events + 1, load.exposure - load.events + 1, n)


@dataclass(frozen=True)
class Phase:
    name: str
    days: float
    agents: tuple


@dataclass(frozen=True)
class Programme:
    name: str
    phases: tuple
    brakes: tuple            # growth-arrest agents in the holding phase
    killers: tuple           # immune killers in the holding phase
    exposed_to_vaccine_blunting: bool
    tier: str


CLEARANCE = Phase("clear what surgery left (about 16 weeks)", 112,
                  ("eBAT, one cycle", "doxorubicin, 5 doses", "lomustine, 3-4 doses",
                   "doxorubicin alternating lomustine"))
CLEARANCE_WITH_MTP = Phase("clear what surgery left, with the macrophage activator", 112,
                           CLEARANCE.agents + ("macrophage activator (L-MTP-PE), 8 weeks",))
LIFE = Phase("hold for life (per year)", 365, ("checkpoint antibody",))

PROGRAMMES = (
    Programme("A. plan as recorded: vaccine, kinase pair for a year",
              (CLEARANCE, Phase("induction year", 365, ("kinase pair", "checkpoint antibody")), LIFE),
              ("pair",), ("vaccine",), True, "exists today / near-future (TORC1/2 inhibitor)"),
    Programme("B. plan plus low-dose oral chemotherapy",
              (CLEARANCE, Phase("induction year", 365,
                                ("kinase pair", "low-dose oral chemotherapy", "checkpoint antibody")),
               LIFE),
              ("pair", "ldc"), ("vaccine",), True, "exists today / near-future"),
    Programme("C. low-dose oral chemotherapy replaces the kinase pair",
              (CLEARANCE, Phase("holding years (per year)", 365,
                                ("low-dose oral chemotherapy", "checkpoint antibody")), LIFE),
              ("ldc",), ("vaccine",), False, "exists today"),
    Programme("D. as C, plus the macrophage activator with the chemotherapy block",
              (CLEARANCE_WITH_MTP, Phase("holding years (per year)", 365,
                                         ("low-dose oral chemotherapy", "checkpoint antibody")), LIFE),
              ("ldc",), ("vaccine", "mtp"), False,
              "exists today (L-MTP-PE is licensed for people in Europe, trialled in dogs)"),
)

EFFECTS = {
    "vaccine": "kill as a share of growth, uniform 0.42-0.58. 0.42 = 1 - 136/235, the eVim trial's "
               "median survivals (Engbersen 2025, PMID 41009669); 0.58 = the record's 0.030 against "
               "its 0.0515 bar.",
    "vaccine_levers": "multiplier uniform 1.0-1.4 (the graded 0.012/day increment at the top, "
                      "nothing at the bottom); 1.0-1.3 where losartan is dropped.",
    "ldc": "growth arrest uniform 0.52-0.66 (178 days to relapse against 60-86 untreated).",
    "pair": "growth arrest = dog exposure fraction of the graft result; IC50 11 +/- 6 nM.",
    "mtp": "kill as a share of growth = 1 - hazard ratio. The abstract gives P = 0.029 on overall "
           "survival in 32 randomised dogs, which implies a hazard ratio of about 0.45 "
           "(ln HR = -0.80, s.e. 0.37 at ~30 deaths). Medians are not in the abstract. Acts "
           "whether or not the cell shows the vaccine's target.",
    "how_agents_combine": "swept from 'the weaker adds nothing' to 'fully independent'.",
}


def toxicity_gate(programme: Programme, n: int = 20_000, seed: int = 5) -> dict:
    rng = np.random.default_rng(seed)
    by = {}
    for l in LOADS:
        by.setdefault(l.agent, []).append(l)
    out, passes, unbacked = {}, True, set()
    for ph in programme.phases:
        axes: dict = {}
        for a in ph.agents:
            for l in by[a]:
                axes.setdefault(l.axis, []).append(l)
                if not l.backed:
                    unbacked.add(a)
        row = {}
        for axis, ls in axes.items():
            # Same undeclared interaction assumption as hsa_horizon; see
            # hsa_stated_vs_consumed.THE_SYNERGY_MULTIPLIER. An assumption of 1 to 2, not a
            # measurement, and it only raises loads.
            synergy = rng.uniform(1.0, 2.0, n) if len(ls) > 1 else 1.0
            survive = np.ones(n)
            for l in ls:
                survive *= 1.0 - phase_load(l, ph.days, n, rng, synergy)
            p = 1.0 - survive
            row[axis] = {"expected": round(float(p.mean()), 3),
                         "chance_within_budget": round(float((p <= BUDGET).mean()), 3),
                         "agents": [l.agent for l in ls]}
            if p.mean() > BUDGET:
                passes = False
        out[ph.name] = row
    return {"passes": passes, "phases": out, "agents_on_an_unbacked_load": sorted(unbacked)}


def margin_gate(programme: Programme, n: int = 200_000, seed: int = 9) -> dict:
    """Net growth as a share of the growth rate. Negative means shrinking; growth rate cancels."""
    rng = np.random.default_rng(seed)
    residual = np.ones(n)
    arrests = []
    if "pair" in programme.brakes:
        ic50 = np.clip(rng.normal(11.0, 6.0, n), 2.0, 30.0)
        arrests.append(16.25 / (16.25 + ic50))
    if "ldc" in programme.brakes:
        arrests.append(rng.uniform(0.52, 0.66, n))
    if arrests:
        strongest = np.max(arrests, axis=0)
        independent = 1.0 - np.prod([1.0 - a for a in arrests], axis=0)
        mix = rng.uniform(0.0, 1.0, n)
        residual = 1.0 - (strongest + mix * (independent - strongest))
    top = 1.3 if "ldc" in programme.brakes and "pair" not in programme.brakes else 1.4
    vaccine = rng.uniform(0.42, 0.58, n) * rng.uniform(1.0, top, n)
    mtp = np.zeros(n)
    if "mtp" in programme.killers:
        mtp = np.clip(1.0 - np.exp(rng.normal(-0.80, 0.37, n)), 0.0, 0.95)
    mixk = rng.uniform(0.0, 1.0, n)
    kill_visible = np.maximum(vaccine, mtp) + mixk * np.minimum(vaccine, mtp)
    visible = residual - kill_visible
    invisible = residual - mtp
    blunted = None
    if programme.exposed_to_vaccine_blunting:
        blunted = residual - kill_visible * rng.uniform(0.0, 1.0, n)
    # deterministic worst corner of the stated ranges
    worst_res = 1.0
    if "ldc" in programme.brakes:
        worst_res = 0.48
    elif "pair" in programme.brakes:
        worst_res = 1.0 - 16.25 / (16.25 + 30.0)
    worst = worst_res - 0.42
    return {
        "share_visible_clone_shrinks": round(float((visible < 0).mean()), 3),
        "share_if_pair_blunts_vaccine_0_to_100pct": (None if blunted is None
                                                     else round(float((blunted < 0).mean()), 3)),
        "share_invisible_clone_shrinks": round(float((invisible < 0).mean()), 3),
        "median_net_share_of_growth": round(float(np.median(visible)), 3),
        "worst_corner_net_share_of_growth": round(worst, 3),
        "worst_corner_closes": worst < 0,
    }


def closing_programmes() -> dict:
    """Every programme through BOTH gates. A programme failing toxicity is not reported as closing."""
    out = {}
    for p in PROGRAMMES:
        tox, mar = toxicity_gate(p), margin_gate(p)
        out[p.name] = {"tier": p.tier, "toxicity": tox, "margin": mar,
                       "closes": bool(tox["passes"] and mar["share_visible_clone_shrinks"] >= 0.999
                                      and mar["worst_corner_closes"])}
    return out


def what_closes_the_worst_corner() -> dict:
    """What it takes for the worst corner (every effect at its floor, every pair of agents fully
    redundant) to go negative."""
    return {
        "the_corner": "low-dose chemotherapy at its floor (52% arrest), vaccine at its floor (0.42 of "
                      "growth), the vaccine's add-on levers adding nothing, and every further agent "
                      "fully redundant with one already there",
        "net_there": "+0.06 of the growth rate: slow regrowth, 16-fold slower than untreated",
        "closes_if_any_one_of": (
            "the low-dose arrest is 58% or more (its derived range is 52-66%)",
            "the vaccine levers add 15% or more (the record grades them at up to 40%)",
            "the macrophage activator adds 0.06 of growth beyond the vaccine, i.e. is at least "
            "one-eighth independent of it at its central estimate",
            "a second brake that is at least 25% independent of the first (thalidomide: 15 dogs "
            "with this disease, median survival 172 days, Bray 2018, PMID 29210452)",
        ),
        "why_no_combination_closes_it_as_stated": "the corner ASSUMES every added agent is fully "
            "redundant. Under that assumption adding agents cannot help by construction, so the "
            "corner is closed only by a single agent strong enough, and none has a floor that high.",
    }
