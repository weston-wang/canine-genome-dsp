"""The Spleen line re-approached by the sequence that closed the Histiocyte line (2027-01-01).

Wes, verbatim: "Look at how we re approached the histocyte line to close all escapes, do the same
for lymph and spleen". A METHOD is inherited, never a number: no figure here comes from another
line's branch.

WHAT THE ANSWER TURNS ON (two things, both inputs that were never derived):

 1. HOW AN IMMUNE KILL SCALES WITH THE TUMOUR'S GROWTH RATE. Every kill on this line is carried as
    a multiple of growth. That is right for a cytotoxic (it kills dividing cells) and is a bare
    modelling choice for a macrophage or T-cell kill, which does not depend on the target's cell
    cycle. The slow-tumour stratum is open ONLY under that choice. See scaling().
 2. HOW LONG THE MACROPHAGE ACTIVATOR MAY RUN. It is the one course length every verdict moves
    with, and what capped it was not harm in the dog. See windows() and activator_ceiling().

Neither changes the recorded programme (72 weeks, every kill a multiple of growth). Both are
reported beside it as what the verdict rests on.
"""
from __future__ import annotations

import dataclasses

import numpy as np

from . import hsa_horizon as H
from . import hsa_strata as S


def _setup(n: int, seed: int):
    pc = S._central(S._patient(H.draw(n, seed), seed + 7))
    g = pc["g"]
    lo, hi = S.BOUNDARIES[72]
    return pc, g, (g < lo, (g >= lo) & (g < hi), g >= hi)


def _run(pc, masks, seed, s=None, **kw):
    c = H.simulate(s or H.RECOMMENDED, params={k: v.copy() for k, v in pc.items()}, seed=seed,
                   **kw)["_cleared"]
    return {k: round(float(c[m].mean()), 3) for k, m in zip(("slow", "band", "fast"), masks)}


# ---------------------------------------------------------------------------------------------
# STEP 3. THE DIVISORS: every course length, what ends it, and the verdict at half / at / double
# ---------------------------------------------------------------------------------------------
WHAT_ENDS_EACH_WINDOW = {
    "macrophage activator, 72 weeks": {
        "ended_by": "WHERE THE REPORTS STOP, dressed as harm. Longest course in dogs 8 weeks "
                    "(PMIDs 2733037, 9815908), in people 36 weeks (PMID 23997016). The toxicity "
                    "gate that 'fails' at 112 weeks projects a HUMAN rate (20 of 204, 83% of them "
                    "also on chemotherapy, so an upper bound) at a constant daily hazard, over an "
                    "exposure recorded as 204 x 200 when the course was 252 days.",
        "bounds_the_drug_in_the_dog": False,
        "in_dogs": "no significant toxic effect in 14 dogs beyond a fever of 1-2 C for 2-6 hours "
                   "(MacEwen 1989, PMID 2733037, DOI 10.1093/jnci/81.12.935)",
    },
    "low-dose tablets (brake), 2 years": {
        "ended_by": "documented harm (bladder, 2 of 55 dogs over a median 272 days)",
        "bounds_the_drug_in_the_dog": True},
    "checkpoint antibody, 3 months": {
        "ended_by": "documented harm in dogs (3 events in 4,284 dog-days)",
        "bounds_the_drug_in_the_dog": True},
    "vaccine, 2.31 years": {
        "ended_by": "where the reports stop (23 dogs, boosters every two months, no toxicity)",
        "bounds_the_drug_in_the_dog": False},
    "chemotherapy block, 112 days": {
        "ended_by": "a dose ceiling (the anthracycline's cumulative heart limit)",
        "bounds_the_drug_in_the_dog": True},
}


def windows(n: int = 8000, seed: int = 41) -> dict:
    """Cleared share of each growth stratum at half, at and double each window, central inputs."""
    pc, _, masks = _setup(n, seed)
    R = H.RECOMMENDED
    rep = dataclasses.replace
    out = {"as recorded": _run(pc, masks, seed)}
    for name, half, double in (
            ("activator", rep(R, activator_weeks=36), rep(R, activator_weeks=144)),
            ("brake", rep(R, brake_years=1.0), rep(R, brake_years=4.0)),
            ("vaccine", rep(R, vaccine_years=R.vaccine_years / 2), rep(R, vaccine_years=R.vaccine_years * 2)),
            ("checkpoint", rep(R, checkpoint_months=1), rep(R, checkpoint_months=6))):
        out[name] = {"half": _run(pc, masks, seed, half), "double": _run(pc, masks, seed, double)}
    return out


def activator_ceiling() -> dict:
    """The inflammation load at the source's own denominator, and with the upper bound swept."""
    key = ("macrophage activator", "inflammation")
    orig = H.LOADS[key]
    out = {}
    try:
        for weeks in (72, 104, 140, 200):
            s = dataclasses.replace(H.RECOMMENDED, activator_weeks=weeks)
            row = {"as consumed (204 x 200)": H.cumulative_toxicity(s)["axes"]["inflammation"]["expected"]}
            H.LOADS[key] = (20, 204 * 252, "daily", orig[3])
            row["source's own course (204 x 252)"] = H.cumulative_toxicity(s)["axes"]["inflammation"]["expected"]
            H.LOADS[key] = (10, 204 * 252, "daily", orig[3])
            row["half the events attributable"] = H.cumulative_toxicity(s)["axes"]["inflammation"]["expected"]
            H.LOADS[key] = orig
            out[weeks] = row
    finally:
        H.LOADS[key] = orig
    out["limit"] = H.BUDGET
    return out


# ---------------------------------------------------------------------------------------------
# STEP 5. DERIVE, NEVER BLANK: how the immune kills scale with growth
# ---------------------------------------------------------------------------------------------
SCALING_PRIOR = {
    "phi": "kill = m x g**phi x g_trial**(1 - phi). phi = 1 is the line's standing choice (a "
           "multiple of the tumour's own growth). phi = 0 is a fixed per-day kill, the same in a "
           "slow tumour as in a fast one.",
    "mechanism": "a cytotoxic needs a dividing target, so phi = 1 is right for the chemotherapy "
                 "and the tablets, and they are LEFT at phi = 1. A macrophage or a T cell kills "
                 "on contact whatever the target's cell cycle, so for the activator and the "
                 "vaccine the mechanism points at phi near 0.",
    "against": "resting, non-dividing tumour cells can be harder for T cells to reach and kill; "
               "that argues for phi above 0, not for phi = 1.",
    "the_calibration_is_untouched": "the activator's kill was read off its trial as a ratio to "
                                    "growth IN THE TRIAL'S DOGS, so at the trial's median growth "
                                    "rate both readings give the same number. They differ only "
                                    "away from that median.",
    "prior": "flat on 0 to 1. No measurement separates the readings (the two canine trials of "
             "this agent are in tumours with similar growth), so that is the finding, and it is "
             "ROBUSTNESS of the verdict, not a share of dogs.",
    "grade": "DERIVED from mechanism. Not measured.",
}


def scaling(n: int = 8000, seed: int = 41, weeks=(72, 104, 140)) -> dict:
    pc, g, masks = _setup(n, seed)
    gref = float(np.median(g))
    out = {}
    for w in weeks:
        s = dataclasses.replace(H.RECOMMENDED, activator_weeks=w)
        out[w] = {phi: _run(pc, masks, seed, s, immune_scale=(gref / g) ** (1 - phi))
                  for phi in (1.0, 0.9, 0.8, 0.7, 0.6, 0.5, 0.0)}
    return out


# ---------------------------------------------------------------------------------------------
# STEP 7. THE THIRD ROUTE OF THE BAR: a residual too small to regrow
# ---------------------------------------------------------------------------------------------
def too_small_to_regrow(n: int = 8000, seed: int = 41) -> dict:
    """Birth-and-death extinction. Division rate from the growth fraction (Ki-67 51%, PMID
    38214328, swept 0.3-0.7) and a cell-cycle time of 1-3 days (CLASS ASSUMPTION)."""
    pc, g, masks = _setup(n, seed)
    r = np.random.default_rng(5)
    b = np.maximum(np.log(2) * r.uniform(0.3, 0.7, n) / r.uniform(1.0, 3.0, n), 1.05 * g)
    return {"without": _run(pc, masks, seed), "with": _run(pc, masks, seed, birth_rate=b),
            "median_division_rate_per_day": round(float(np.median(b)), 3),
            "reading": "worth a few points in the band and almost nothing in the slow stratum: "
                       "what is left there is thousands of cells, not a handful. It accounts for "
                       "the chance share; it closes nothing."}


# ---------------------------------------------------------------------------------------------
# STEP 2. EVERY MODALITY THE PROGRAMME GIVES
# ---------------------------------------------------------------------------------------------
MODALITIES = {
    "splenectomy": "CREDITED as the starting condition (the residual the simulation begins from).",
    "pericardectomy with right-auricular resection": "CREDITED as the closure of the heart site, "
                                                     "in the 8.7% of dogs that have it; charged "
                                                     "only to them (hsa_course_length).",
    "chemotherapy block (anthracycline + targeted toxin)": "CREDITED in the kill arithmetic.",
    "low-dose tablets": "CREDITED as an arrest (swept from nothing).",
    "macrophage activator": "CREDITED in the kill arithmetic.",
    "vaccine": "CREDITED in the kill arithmetic.",
    "checkpoint antibody": "CREDITED only as a multiplier on the vaccine for its three months.",
    "palliative bone radiotherapy": "ZERO in the kill arithmetic, ON PURPOSE: it treats a "
                                    "consequence and is not a closure. Its harm is charged.",
    "whole-brain preventive radiation": "NOT in the programme. Assessed (hsa_brain_prophylaxis): "
                                        "2-3 logs, closes brain deposits up to a few hundred "
                                        "cells. Its kill and its harm are both outside the totals.",
}
KILL_AGENTS_IN_THE_SIMULATION = frozenset(
    {"eBAT", "doxorubicin", "cyclophosphamide tablets with furosemide", "chlorambucil tablets",
     "macrophage activator", "checkpoint antibody", "vaccine"})


def the_kill_set_is_the_programmes_own_set() -> dict:
    given = {"eBAT", "doxorubicin", *H.RECOMMENDED.days()}
    return {"charged_for_harm": sorted(given), "credited_with_kill": sorted(KILL_AGENTS_IN_THE_SIMULATION),
            "same": given == set(KILL_AGENTS_IN_THE_SIMULATION),
            "no_operation_or_field_lost": "unlike the line this method came from, no modality "
                                          "here has its harm charged and its kill dropped."}


# ---------------------------------------------------------------------------------------------
# STEP 4. REJECTIONS RE-SCORED. A rejection is valid only for the model that produced it.
# The screen in hsa_horizon.CORNER_SCREEN asked for "a kill above 1.3 times growth for 18 months".
# The model now asks a different question: a growth-independent removal of ~3 logs (band) or ~6
# (slow stratum), once.
# ---------------------------------------------------------------------------------------------
REJECTIONS_RESCORED = {
    "pegylated or abdominal liposomal anthracycline; more anthracycline": "STANDS. Measured, in "
        "this disease: no added time. Model-independent.",
    "weekly paclitaxel": "STANDS on harm (8 of 30 grade 3-5).",
    "second targeted-toxin cycle": "STANDS on harm (circulation 0.36).",
    "dendritic-cell therapy; mushroom extract; mycobacterial stimulant": "STAND. Randomised "
        "negatives, read as negatives for those arms.",
    "tumour-lysate vaccine": "STANDS for the reason given (same clone as the vaccine in use).",
    "oncolytic virus": "STANDS as bounded (moves a median 12% into the long tail).",
    "marrow graft": "RE-SCORED 2026-12-31 (hsa_marrow_graft): obtainable; fails on depth.",
    "preventive whole-brain radiation": "SCORED for the first time 2026-12-31.",
    "arrest then senolytic": "SCORED 2026-12-31 (hsa_senolytic): partner.",
    "radionuclide: 'NOT DERIVABLE, no dosimetry'": "OVERTURNED. That was a blank. Derived below "
        "as a dose, on the forward track.",
    "longer activator course ('fails inflammation at 112 weeks')": "OVERTURNED as a harm bound: "
        "see activator_ceiling().",
    "metabolic dependency": "IN THE CATALOGUE as a class (hsa_platform_imports). The one node "
        "named is asparagine made from glutamine inside the cell, which is exactly what "
        "depleting asparagine in the blood does not reach. No agent that never has to arrive "
        "exists for this tumour on the record. OPEN as a search, not as a closure.",
}


# ---------------------------------------------------------------------------------------------
# THE RADIONUCLIDE, DERIVED AS A DOSE (forward track; cannot move the in-hand verdict)
# ---------------------------------------------------------------------------------------------
ALPHA_RADIOLIGAND = {
    "lesion_dose_of_the_licensed_beta_version": "median 4.17 Gy/GBq in people (Kamaldeep 2021, "
        "PMID 32379495, DOI 10.1089/cbr.2020.3640), i.e. about 31 Gy a cycle at 7.4 GBq.",
    "alpha_version_per_cycle": "5.4 to 8.1 Gy absorbed, DERIVED by scaling that figure by the "
        "ratio of energy released per decay and of activity given (about 7 MBq against 7.4 GBq; "
        "decay energies are physical constants, stated from general knowledge and not looked up "
        "here). A transfer from people at the same activity per kilogram.",
    "what_that_dose_does": "two bounds. FLOOR: in mice 23.5 Gy gave 75% growth inhibition and "
        "delay, not eradication (Cai 2026, PMID 42038301, DOI 10.3389/fphar.2026.1807913); a "
        "volume readout, so it licenses only a floor, 0.14-0.21 logs a cycle. CEILING: if every "
        "cell in a deposit takes the dose, alpha radiation removes a log for roughly every "
        "2.3 Gy (CLASS ASSUMPTION for high-energy-transfer radiation), 2.3-3.5 logs a cycle.",
    "why_the_gap_is_so_wide": "uneven uptake. Alpha particles travel two or three cell widths, "
                              "so a cell far from any target-bearing cell is missed. That is the "
                              "DOMINANT UNKNOWN, and a deposit of a few cells is where it is "
                              "smallest.",
    "target": "detected in every canine sample of this tumour examined (PMID 30601866).",
    "harm": "7 of 106 haematologic in people (PMID 35384462), already on the record; salivary "
            "glands are the dose-limiting organ in mice (PMID 42038301).",
}


def alpha_radioligand(n: int = 200_000, seed: int = 17, cycles: int = 4) -> dict:
    r = np.random.default_rng(seed)
    per = 10 ** r.uniform(np.log10(0.14), np.log10(3.5), n)      # log-uniform between the bounds
    total = per * cycles
    return {"median_logs_over_four_cycles": round(float(np.median(total)), 2),
            "p5_p95": [round(float(q), 2) for q in np.quantile(total, [0.05, 0.95])],
            "share_of_prior_closing_the_band": round(float((total >= 3.0).mean()), 3),
            "share_of_prior_closing_the_slow_stratum": round(float((total >= 6.0).mean()), 3),
            "track": "FORWARD. To build for the dog. Cannot move the in-hand verdict."}


# ---------------------------------------------------------------------------------------------
# STEP 8. TREATMENT MORTALITY, and the standing assumption it was not using
# ---------------------------------------------------------------------------------------------
MORTALITY = {
    "already_computed_per_episode": "hsa_net_survival.treatment_mortality and "
                                    "hsa_course_length.mortality_by_stratum: each operation and "
                                    "agent with its own denominator.",
    "what_the_ledger_charges": "splenectomy FOR A RUPTURED MASS, 13.6% a dog. It is the largest "
                               "term for a dog without heart involvement.",
    "the_standing_assumption_it_does_not_use": "Wes's standard is 'assuming early detection'. A "
        "spleen found early comes out before it ruptures. The record holds that rate (0.7% in "
        "136 dogs without abdominal bleeding) and parked it as 'a question for Wes'. Under his "
        "stated assumption it is the applicable rate, and it is reported here BESIDE the ruptured "
        "figure, which stays as the answer for a dog found late.",
    "grade": "the programme is not passed for beating standard care. A dog found early without "
             "heart involvement: the operation term falls from about 0.14 to about 0.01. A dog "
             "with heart involvement still pays about 0.15 for that operation on day zero; the "
             "early-curve deficit there stands.",
}


THE_VERDICT = {
    "in hand, as recorded (72 weeks, every kill a multiple of growth)":
        {"fast (doubling under ~11 days)": "CLOSED", "band": "OPEN, not deep enough (0.73)",
         "slow (over ~21 days)": "OPEN, not deep enough", "brain deposit": "OPEN, not deep enough"},
    "which route of the bar each closure takes": "zero by the last dose in most fast-stratum "
        "dogs; the activator's effect outlasting its last dose carries the rest (persistence "
        "swept; in dogs, 4 of 14 were free of disease a year after an 8-week course, PMID "
        "2733037, another tumour, indirect). The too-small-to-regrow route accounts only for the "
        "chance share.",
    "what would close the band and the slow stratum with the agents in hand": (
        "EITHER the immune kills are less than about 60-70% tied to growth (then 72 weeks closes "
        "every stratum), OR the activator runs about 140 weeks and they are no more than about "
        "80% tied. At fully tied (the recorded choice) even 280 weeks leaves 5% of the slow "
        "stratum."),
    "what stays open on every reading": "a brain deposit above a few hundred cells.",
    "robustness, not a share of dogs": "every closed verdict still needs the activator to remove "
                                       "at least as much as the tumour grows, as its own 32-dog "
                                       "trial measured.",
}
