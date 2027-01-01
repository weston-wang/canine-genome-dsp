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
        "the decay energies were NOT looked up: a CLASS ASSUMPTION, so the "
        "dose is swept 3-12 Gy in alpha_radioligand() and no rate from it enters any catalogue). "
        "A transfer from people at the same activity per kilogram.",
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
    # The per-cycle dose rests on decay energies NOT looked up (CLASS ASSUMPTION), so it is
    # swept well past the derived 5.4-8.1 Gy: 3 to 12 Gy. Floor 0.026 logs/Gy (the mouse volume
    # readout), ceiling a log per 2.3 Gy (class assumption), log-uniform between them.
    dose = r.uniform(3.0, 12.0, n)
    per = 10 ** r.uniform(np.log10(0.026 * dose), np.log10(dose / 2.3))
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


# ---------------------------------------------------------------------------------------------
# THE COURSE LENGTH IS SWEPT, NOT CHOSEN (2027-01-01, later the same day)
# A card asking which single course to record was WITHDRAWN: one stored number for the window
# every verdict moves with is the defect the divisor census exists to catch.
# ---------------------------------------------------------------------------------------------
WHAT_ENDS_THE_36_WEEKS = {
    "the_source": "Anderson 2014, PMID 23997016, DOI 10.1002/pbc.24686: 205 patients, 'twice-"
                  "weekly x12 weeks, then weekly x24 weeks with and without chemotherapy'.",
    "category": "THE PROTOCOL'S DURATION. Not documented harm, not a dose ceiling. It bounds the "
                "EVIDENCE, not the drug, so a longer course is a region the evidence does not "
                "exclude. The 8 weeks in dogs is a protocol duration too.",
    "the_harm": "3,679 infusion-related events after 7,482 infusions, 'very rarely grade 3 or "
                "4', chiefly chills with fever. Within 24 hours of an infusion, so it is charged "
                "PER INFUSION, and to SYSTEMIC INFLAMMATION, which is where this line files it.",
    "is_it_the_agents_own_mechanism": "YES. The agent works by making macrophages release "
        "inflammatory signals (raised in the treated dogs, PMID 9815908). The fever is that "
        "signal. So the harm cannot be engineered away from the effect, and it scales with the "
        "number of infusions, not with calendar time.",
    "where_the_sweep_stops": "where the per-infusion rate exhausts the whole-course limit: 20 "
        "related grade 3-5 events over 7,482 infusions is 0.0027 an infusion AT MOST (patients "
        "with and without chemotherapy; the line's record has 83% on it), so 150 weekly infusions "
        "if every event is the agent's and more if not. Attributable share swept 0.17 to 1.",
}
WEEKS = (36, 54, 72, 104, 140, 200, 280)
PHIS = (0.0, 0.25, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0)


def grid(n: int = 4000, seed: int = 41) -> np.ndarray:
    """Cleared share [week, phi, stratum(slow, band, fast)] at central inputs, fixed patient."""
    pc, g, masks = _setup(n, seed)
    gref = float(np.median(g))
    out = np.zeros((len(WEEKS), len(PHIS), 3))
    for i, w in enumerate(WEEKS):
        s = dataclasses.replace(H.RECOMMENDED, activator_weeks=w)
        for j, phi in enumerate(PHIS):
            c = H.simulate(s, params={k: v.copy() for k, v in pc.items()}, seed=seed,
                           immune_scale=(gref / g) ** (1 - phi))["_cleared"]
            out[i, j] = [c[m].mean() for m in masks]
    return out


def joint_sweep(table: np.ndarray | None = None, n: int = 200_000, seed: int = 23) -> dict:
    """Course length and scaling swept TOGETHER. Robustness of each stratum's verdict."""
    from scipy.interpolate import RegularGridInterpolator
    table = grid() if table is None else table
    r = np.random.default_rng(seed)
    f = r.uniform(0.17, 1.0, n)
    top = np.minimum(280.0, 150.0 / f)
    weeks = r.uniform(36.0, top)
    phi = r.uniform(0.0, 1.0, n)
    out = {}
    for k, name in enumerate(("slow", "band", "fast")):
        v = RegularGridInterpolator((WEEKS, PHIS), table[:, :, k])(np.c_[weeks, phi])
        out[name] = {"share_of_joint_prior_where_every_dog_clears": round(float((v >= 0.995).mean()), 3),
                     "at_the_recorded_72_weeks_and_phi_1": round(float(table[WEEKS.index(72), -1, k]), 2)}
    out["what_the_window_decides"] = {
        "fast": "only below about 54 weeks. From 54 weeks up it is closed at every scaling.",
        "band": "closed from 104 weeks at every scaling; at 72 weeks it needs the immune kill no "
                "more than about 80% tied to growth.",
        "slow": "the SCALING decides it more than the window: closed from 54 weeks if the immune "
                "kill is at most half tied to growth, and not closed for every dog even at 280 "
                "weeks if fully tied.",
        "brain deposit": "NOT decided by the window at all. Open on every reading.",
    }
    return out


# ---------------------------------------------------------------------------------------------
# FOUND BEFORE RUPTURE / FOUND AFTER: a named stratum, each with its own verdict
# ---------------------------------------------------------------------------------------------
def rupture_strata(n: int = 4000, seed: int = 41) -> dict:
    pc, _, masks = _setup(n, seed)
    rows = {}
    for lower in (0, 1, 2):        # logs of residual fewer, if nothing spilled (CLASS ASSUMPTION)
        q = {k: v.copy() for k, v in pc.items()}
        q["log_left"] = q["log_left"] - lower
        rows[lower] = _run(q, masks, seed)
    return {
        "found after rupture": {"operative death": "13.6% (the cohort every figure here is from)",
                                "tumour verdicts": "as computed on this line"},
        "found before rupture (the standing 'early detection' case)": {
            "operative death": "0.7%, 1 of 136 dogs without abdominal bleeding",
            "tumour verdicts": "THE SAME, stratum by stratum. Starting with up to 100 times fewer "
                               "cells moves no stratum, because what decides each one is the "
                               "rate, not the starting count.",
            "by_logs_fewer_at_the_start": rows},
        "so": "rupture decides whether the dog survives the operation; it does not decide "
              "whether the tumour is cleared.",
    }


# ---------------------------------------------------------------------------------------------
# THE ANTHRACYCLINE'S DEPTH, DERIVED instead of left on an unread paper
# ---------------------------------------------------------------------------------------------
def anthracycline_block_depth(n: int = 20_000, seed: int = 41) -> dict:
    p = H.draw(n, seed)
    end = p["log_death"] - p["g"] * (p["block_ratio"] * p["days"] - H.BLOCK_DAYS) / np.log(10)
    d = p["log_left"] - end
    return {"logs_removed_over_the_block_median": round(float(np.median(d)), 2),
            "p5_p95": [round(float(q), 2) for q in np.quantile(d, [0.05, 0.95])],
            "share_of_draws_where_the_block_shrinks_the_tumour": round(float((d > 0).mean()), 3),
            "derived_from": "OUTCOME: disease-free time on the block against surgery alone (1.5 "
                            "to 2.6 times). The block SLOWS the tumour; in 93% of draws it is "
                            "larger at the end of the block than at the start.",
            "the_unread_paper": "Sloan 2018 (PMID 29359968) has a colony assay for this drug in "
                                "a canine line of this tumour; abstract only, no number. NOTHING "
                                "is credited or ruled out on it. A lab kill curve could not raise "
                                "this figure anyway: the outcome in dogs already bounds what the "
                                "drug does at its tolerated dose.",
            "grade": "DERIVED (outcome-calibrated). Counts toward no closure."}
