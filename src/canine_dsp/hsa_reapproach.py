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

from . import hsa_brain_prophylaxis as BP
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
    """Birth-and-death extinction. Division rate from the growth fraction and a cell-cycle time
    of 1-3 days (CLASS ASSUMPTION).

    CORRECTED by hsa_proofs P59: the growth fraction was swept 0.3-0.7 around a Ki-67 median of
    51%, which is the median of the dataset's GRID COUNT column, not of the index. The 31 measured
    per-case indices (median 26.0%) are resampled instead, single-sourced from
    hsa_proofs.KI67_INDEX_PER_CASE. DIRECTION, UNFAVOURABLE: for a fixed NET growth rate a lower
    birth rate means a lower death rate too, so stochastic extinction becomes LESS likely, not
    more. Applied rather than noted.
    """
    from canine_dsp.hsa_proofs import cycling_share_draw
    pc, g, masks = _setup(n, seed)
    r = np.random.default_rng(5)
    b = np.maximum(np.log(2) * cycling_share_draw(r, n) / r.uniform(1.0, 3.0, n), 1.05 * g)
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
    "chemotherapy block (anthracycline + targeted toxin)": "IN the arithmetic as a SLOWING. Contributes ZERO to every closure, with the reason in ANTHRACYCLINE_RECORD; its harm stays charged.",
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
    "target": "PSMA. CORRECTED 2027-01-02 -- the previous entry read 'detected in every canine "
              "sample of this tumour examined (PMID 30601866)', which is TRUE AND IS A TUMOUR "
              "DENOMINATOR. See TARGET_BEARING_FRACTION_CORRECTED below: the requirement is a "
              "fraction of CELLS and the paper measures one.",
    "harm": "7 of 106 haematologic in people (PMID 35384462), already on the record; salivary "
            "glands are the dose-limiting organ in mice (PMID 42038301). *** INCOMPLETE FOR THE "
            "DOG: see THE_CANINE_NORMAL_TISSUE_PATTERN_DIFFERS_IN_THE_ORGAN_THAT_BINDS. ***",
}


# ---------------------------------------------------------------------------------------------
# P80. THE RADIOLIGAND'S TARGET, READ IN FULL. THREE CORRECTIONS, ALL UNFAVOURABLE, ALL APPLIED.
# ---------------------------------------------------------------------------------------------
# Relayed from two lines on 2027-01-02: an alpha emitter is the one candidate that inherits nothing
# from a replication or repair ceiling, which is what P63(3) used to exclude every other class on
# this row by proof; its own limit is a 50-100 um range, so the binding unknown becomes the
# TARGET-BEARING FRACTION; and the caution was that a canine staining result reading "n of n
# tumours positive" says how many TUMOURS are positive where the requirement needs CELLS.
#
# RULE 1 FIRST, AND IT CHANGED THE TASK: this class is NOT unassessed here. hsa_agent_tiers.
# ASSESSED_SINCE already points at alpha_radioligand(), it is already an ALPHA and not a beta (so
# the relay's pruning argument is already honoured), and the dose is already swept 3-12 Gy because
# the decay energies were never looked up. ITS OWN ENTRY ALREADY NAMES THE GEOMETRY INVERSION:
# "a cell far from any target-bearing cell is missed. That is the DOMINANT UNKNOWN, and a deposit
# of a few cells is where it is smallest." So the work owed was not to find the class; it was to
# read the one paper its dominant unknown rests on. THE CAUTION WAS EXACTLY RIGHT.
#
# According to PubMed, Dowling, Samuelson, Fadl-Alla, Pondenis, Byrum, Barger & Fan, PLoS One
# 14(1):e0210297, PMID 30601866, PMC6314605, doi 10.1371/journal.pone.0210297, READ IN FULL.
TARGET_BEARING_FRACTION_CORRECTED = {
    "the_cell_fraction_was_in_the_paper_all_along__INSIDE_THE_SCORING_PROTOCOL": (
        "the IHC score is DEFINED in cell terms: 0 = no staining; 1 = WEAK staining in <= 50% OF "
        "CELLS; 2 = STRONG staining in <= 50% OF CELLS *OR* weak staining in > 50%; 3 = STRONG "
        "staining in > 50% OF CELLS. So the quantity the coverage theorem needs is not absent and "
        "never was -- it is the score's own definition, and reading the paper for 'what fraction of "
        "cells' instead of 'is it positive' finds it immediately. THIS IS RULE 14 ONE LEVEL IN: "
        "the proxy was not a different assay, it was the SAME assay read at its own definition."),
    "the_scores__34_samples_from_27_dogs": {
        "spleen": {"score_1": 4, "score_2": 9, "score_3": 2},
        "liver": {"score_1": 5, "score_2": 5, "score_3": 1},
        "lung": {"score_1": 2, "score_2": 5, "score_3": 1},
        "totals": {"score_1": 11, "score_2": 19, "score_3": 4, "n_samples": 34, "n_dogs": 27},
    },
    "what_that_means_for_coverage__AND_IT_IS_THE_WHOLE_FINDING": (
        "ONLY SCORE 3 GUARANTEES STRONG STAINING IN MORE THAN HALF THE CELLS, AND THAT IS 4 OF 34 "
        "SAMPLES (11.8%). Score 1, 11 of 34 (32.4%), is WEAK staining in HALF THE CELLS OR FEWER. "
        "Score 2 is ambiguous BY CONSTRUCTION between strong-in-<=50% and weak-in->50%, so it "
        "cannot be read as either without choosing. Against the relayed requirement -- about 10% of "
        "cells at a 100 um range and about 94% at 50 um -- THE LONG-RANGE END IS PLAUSIBLY MET IN "
        "MOST SAMPLES AND THE SHORT-RANGE END IS MET IN NONE. So the isotope's range is not a "
        "detail of the construct, it decides whether the class has a target at all."),
    "and_the_paper_says_the_heterogeneity_is_WITHIN_samples_too": (
        "its words: PSMA staining was 'variable and heterogeneous across AND WITHIN tumor samples'. "
        "A between-sample spread could be handled by selecting dogs; WITHIN-sample heterogeneity is "
        "precisely what a 50-100 um range cannot tolerate, because the missed cells sit beside the "
        "hit ones. This is the unfavourable half of the same geometry that makes a SMALL deposit "
        "favourable, and both halves are now carried."),
    "the_selectivity_RATIO_is_three_different_numbers_and_the_per_cell_one_is_the_lowest": (
        "gene expression 2.4-5.3x over normal endothelium; western blot 2.8-5.7x, average 4.2x; "
        "CONFOCAL FLUORESCENT MICROSCOPY 1.4-1.9x, the paper noting the magnitude was 'less than "
        "identified by western blot analysis'. *** THE CONFOCAL FIGURE IS THE PER-CELL ONE (stain "
        "intensity per surface area over 25-50 individual cell counts per well), AND PER-CELL IS "
        "WHAT AN ALPHA EMITTER NEEDS. *** The entry's 'up to 6-fold' is the abstract's number and "
        "the 6.64 belongs to CPA, the prostatic-carcinoma POSITIVE CONTROL, not to this tumour. "
        "1.4-1.9 sits just above this row's impossibility floor of 1.2654 and straddles the easiest "
        "requirement, 1.3659. SCOPE, STATED: it is an EXPRESSION ratio against normal AORTIC "
        "endothelium, not a kill ratio and not against BRAIN capillary endothelium, which is "
        "unmeasured -- so it bounds the class and does not price it."),
    "the_authors_own_summary": (
        "'because PSMA is relatively weakly expressed even by cHSA cells'. Their words, in the "
        "Discussion, about the target this class depends on."),
}

THE_CANINE_NORMAL_TISSUE_PATTERN_DIFFERS_IN_THE_ORGAN_THAT_BINDS = {
    "the_finding": (
        "normal canine tissue microarray, 28 cores: PSMA is expressed in KIDNEY, LIVER, INTESTINAL "
        "GLANDULAR EPITHELIUM and prostate, which tracks the Human Protein Atlas. ONE DIFFERENCE, "
        "AND IT IS THE DECISIVE ONE: 'robust PSMA immunoreactivity in THIN WALLED CAPILLARY VESSELS "
        "making up the PULMONARY ALVEOLAR SPACES in canine lung specimens, a positive staining "
        "pattern ABSENT in the Human Protein Atlas project', corroborated by RT-PCR on fresh tissue "
        "and called out again in the Discussion as 'nearly completely absent in human beings'."),
    "why_this_is_worse_than_a_list_of_normal_organs": (
        "P62 established that the dose-limiting organ is the organ in the field, and that LUNG is "
        "what bound the thoracic trial. A systemically injected alpha emitter has no field, so the "
        "organ it irradiates is the organ that BINDS THE LIGAND -- and in the dog, unlike in people, "
        "that includes the entire pulmonary capillary bed. For a high-LET emitter the damage is "
        "nearly irreparable by either pathway, which is exactly what makes the class attractive "
        "against the tumour and exactly what removes the repair reserve of a normal endothelium."),
    "IT_IS_ON_TARGET__SO_IT_CANNOT_BE_ENGINEERED_AWAY_AT_THIS_TARGET": (
        "this is not an off-target effect of a particular construct. The ligand is doing the thing "
        "it is built to do, on a cell that genuinely carries the antigen. A better anti-PSMA "
        "construct cannot help; only a different target can. This line's standing rule is to say so "
        "when a toxicity is the agent's own mechanism, and this is such a case."),
    "RULE_15__THE_HARM_FIGURE_ON_THE_RECORD_IS_A_HUMAN_ONE_FOR_A_PATTERN_THAT_DIFFERS": (
        "the entry's harm is '7 of 106 haematologic in people'. A human rate cannot see a canine "
        "lung capillary bed that human lung does not have. So that figure is not a ceiling for the "
        "dog and is not transferable on this axis -- it bounds the HAEMATOLOGIC axis only. The "
        "canine lung charge has NO rate at all and is recorded as such, not swept flat."),
    "the_counterweight__CARRIED_AND_BOUNDED": (
        "the same paper reports that a cHSA xenograft given doxorubicin nanoparticles decorated with "
        "PSMA-targeting aptamers showed 'no histologic evidence of organ toxicity' despite normal-"
        "tissue expression. IT DOES NOT BOUND THIS: it is a chemotherapeutic payload rather than a "
        "high-LET emitter, the readout is histology rather than function, and it is a MOUSE -- "
        "whose lung, on this paper's own comparison, follows the human pattern and is PSMA-"
        "negative. So the one species in which this was tested is the one that cannot show the "
        "effect. Recorded so a later pass does not read it as reassurance."),
}

THE_ROW_IS_UNMOVED_AND_THAT_SENTENCE_IS_THE_WHOLE_REPORT = {
    "verdict": (
        "THE BRAIN ROW WAS OPEN ON DELIVERY WITH ONE CLOSER BEFORE THIS AND IS OPEN ON DELIVERY "
        "WITH ONE CLOSER NOW. The alpha radioligand stays on the FORWARD track, where it already "
        "was, and cannot move the in-hand verdict."),
    "what_changed_is_the_reading_not_the_state": (
        "its median of about 2.97 logs over four cycles exceeds the 1.93-2.37 logs the selectivity "
        "lever needs, which is why it was worth chasing. But the 5th percentile is 0.69 LOGS, below "
        "the lever at every stratum, and a median is not a closure -- rule 18(b). The share of the "
        "prior reaching 3 logs is 0.496 and 6 logs 0.250, and those are robustness, never dogs."),
    "and_the_prior_should_now_be_WIDER_not_narrower": (
        "the corrections above bear on the unfavourable end: a per-cell selectivity of 1.4-1.9 "
        "rather than 'up to 6', a cell-coverage fraction demonstrably above half in 4 of 34 samples, "
        "and within-sample heterogeneity at the scale of the particle range. NOT RE-PARAMETERISED "
        "HERE: moving the sweep on the strength of an expression ratio that is not a kill ratio "
        "would be tuning. What is recorded is the DIRECTION and the reason."),
    "what_would_actually_decide_it": (
        "not a new agent and not a better construct: the fraction of CELLS in an occult deposit "
        "carrying the antigen, at the resolution of the particle range, and a canine lung dose. The "
        "first has a proxy that has now been read; the second has no rate in any species that "
        "carries the canine pattern."),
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


# ---------------------------------------------------------------------------------------------
# THE SCALING, DERIVED (2027-01-01). A flat prior on phi is replaced by one built from mechanism.
# ---------------------------------------------------------------------------------------------
PHI_DERIVED = {
    "the_decomposition": "an immune kill per tumour cell per day = (effector cells arriving per "
                         "tumour cell per day) x (chance a contact kills). phi is the sum of the "
                         "exponents by which each factor follows the tumour's growth rate.",
    "the_killing_step": "exponent 0. A macrophage or a T cell kills on contact; neither needs "
                        "the target to be in cycle. (Abstract-level support only, so it CARRIES "
                        "nothing: normal macrophages lysed labelled targets while the targets' "
                        "proliferation ran independently of the lysis, Evans 1983 PMID 6580500.) "
                        "The derivation rests on the mechanism, not on that paper.",
    "effector_supply_a": "U(0, 0.5), CLASS ASSUMPTION. Recruitment follows necrosis, hypoxia and "
                         "chemokine signals, which rise with growth but less than in proportion. "
                         "a = 1 would need effector density exactly proportional to growth rate.",
    "recognition_of_resting_cells_b": "U(0, 0.5) for a T cell (resting cells can lower what a T "
                                      "cell reads), U(0, 0.25) for a macrophage (eat-me signals "
                                      "follow stress more weakly). CLASS ASSUMPTION.",
    "what_is_consumed": "phi = a + b with the T CELL's b for BOTH immune kills, although the "
                        "activator (a macrophage kill) is the larger of the two. That is the "
                        "unfavourable choice. Triangular on 0 to 1, mean 0.5, and phi = 1 is the "
                        "CORNER of the prior, not its centre.",
    "what_the_old_flat_prior_got_wrong": "it gave phi = 1 the same weight as every other value. "
                                         "phi = 1 needs BOTH factors to be fully growth-tied at "
                                         "once, so a flat prior overweights the worst corner "
                                         "AND the best one.",
    "no_measurement_separates_it": "the two canine trials of the activator are in tumours with "
                                   "similar growth (surgery-alone intervals 77 d and 48-86 d), "
                                   "so they do not identify phi. Searched, recorded.",
    "rows_phi_decides": ("slow stratum (doubling over 21 days) at every body site",
                         "band stratum at courses of 72 weeks or less",
                         "a T-cell-VISIBLE brain deposit in the slow and band strata"),
    "rows_phi_does_not_decide": ("fast stratum at any body site",
                                 "a T-cell-INVISIBLE brain deposit (routes 4 and 14): no T-cell "
                                 "kill to scale",
                                 "any brain deposit in the fast stratum"),
    "grade": "DERIVED from mechanism with two class-assumption ranges. Not measured.",
}


def phi_prior(n: int, seed: int = 23, cell: str = "t_cell") -> np.ndarray:
    r = np.random.default_rng(seed)
    return r.uniform(0.0, 0.5, n) + r.uniform(0.0, 0.5 if cell == "t_cell" else 0.25, n)


def joint_sweep_derived(table: np.ndarray | None = None, n: int = 200_000, seed: int = 23) -> dict:
    """joint_sweep() with the DERIVED phi prior in place of the flat one. Robustness, not dogs."""
    from scipy.interpolate import RegularGridInterpolator
    table = grid() if table is None else table
    r = np.random.default_rng(seed)
    f = r.uniform(0.17, 1.0, n)
    weeks = r.uniform(36.0, np.minimum(280.0, 150.0 / f))
    out = {}
    for cell in ("t_cell", "macrophage"):
        phi = phi_prior(n, seed + 1, cell)
        out[cell] = {}
        for k, name in enumerate(("slow", "band", "fast")):
            v = RegularGridInterpolator((WEEKS, PHIS), table[:, :, k])(np.c_[weeks, phi])
            out[cell][name] = round(float((v >= 0.995).mean()), 3)
    out["consumed"] = "t_cell (the unfavourable one)"
    out["dominant_unknown"] = "phi; see PHI_DERIVED['rows_phi_decides']"
    return out


# ---------------------------------------------------------------------------------------------
# THE ANTHRACYCLINE: ZERO TO EVERY CLOSURE, WITH THE REASON, HARM STILL CHARGED
# ---------------------------------------------------------------------------------------------
ANTHRACYCLINE_RECORD = {
    "cells_it_removes": 0,
    "rows_it_closes_alone": 0,
    "contributes_to_closure": 0,
    "rows_its_slowing_moves": ("band",),
    "in_the_terms_of_the_bar": "a slowing earns nothing and is not a partial closure. Every cell "
                               "that reaches zero is killed by the activator or the vaccine. The "
                               "block changes only the SIZE of what those two meet at day 112: "
                               "anthracycline_what_the_partners_meet() gives the logs and the "
                               "days of partner kill they are worth.",
    "reason": "derived from its own outcome in dogs it SLOWS the tumour and removes no cells: "
              "median -1.44 logs over the block (the tumour is larger at the end in 93% of "
              "draws). An agent that never shrinks a population cannot take one to zero.",
    "what_it_still_does_in_the_arithmetic": "its slowing is in the simulation, so the immune "
                                            "kills meet a smaller tumour than they otherwise "
                                            "would. NOT INERT: with the block doing nothing the "
                                            "band stratum clears in 0.65 of its dogs instead "
                                            "of 0.84 (anthracycline_counterfactual(), n=4000); "
                                            "fast and slow do not move. So 'zero to every "
                                            "closure' is true of DEPTH and false of the band "
                                            "row's verdict, and is recorded that way.",
    "harm": "STAYS CHARGED: heart, marrow and gut loads in hsa_horizon's ledger, and five cycles.",
    "brain": "does not reach the brain (hsa_deterministic_closure.REACH). Zero there for a "
             "second reason.",
}


def anthracycline_counterfactual(n: int = 4000, seed: int = 41) -> dict:
    """Cleared share by stratum with the block as recorded and with the block doing NOTHING."""
    pc, g, masks = _setup(n, seed)
    none = {k: v.copy() for k, v in pc.items()}
    none["block_ratio"] = np.ones_like(none["block_ratio"])
    return {"as_recorded": _run(pc, masks, seed), "block_does_nothing": _run(none, masks, seed)}


# ---------------------------------------------------------------------------------------------
# THE BRAIN ROW: every axis, scored (2027-01-01)
# ---------------------------------------------------------------------------------------------
BRAIN_AXES = {
    "what_reaches_the_brain_in_the_programme": {
        "vaccine": "T cells cross. Kills only what a T cell can read, so ZERO on routes 4 and 14 "
                   "(loss of the molecule a T cell reads).",
        "macrophage activator": "NEVER GIVEN A BRAIN ENTRY on this line (it is absent from the "
                                "reach table). The liposome does not cross; what could arrive is "
                                "the activated blood monocyte. Blood-derived macrophages do "
                                "enter brain deposits, but a deposit under a millimetre sits "
                                "behind an intact barrier. Reach r ~ Beta(1, 3), mean 0.25, "
                                "CLASS ASSUMPTION; the verdict is read at r = 0.",
        "anthracycline, targeted toxin, checkpoint antibody": "do not reach (reach table).",
        "tablets": "arrest only; no depth.",
    },
    "whole-brain preventive radiation": "SCORED below with field (whole brain), fractionation "
                                        "and one anaesthetic per fraction.",
    "intrathecal / intraventricular": "FAILS ON GEOMETRY, computed not assumed: a blood-borne "
                                      "deposit sits in brain tissue, and a drug in spinal fluid "
                                      "penetrates tissue on the order of a millimetre. It "
                                      "covers the lining, not the deposit. Not reachable.",
    "barrier opening": "pays only for an agent that does not already cross. The candidates are "
                       "the anthracycline (removes no cells anywhere, so nothing to deliver), "
                       "the targeted toxin (one cycle fits the circulation budget) and the "
                       "activator liposome (its effector is the monocyte, which the opening "
                       "does not carry). Also needs a target to aim at; the deposit is occult. "
                       "Reachable in principle, nothing deep to deliver.",
    "convection / depot / implant": "no target: the deposit is occult and can be anywhere.",
    "brain alkylators": "reach; each removes at most 0.49 of growth (ceiling from another line, "
                        "labelled). Slows regrowth between fractions, adds no depth.",
    "metabolic dependency": "in the catalogue as a CLASS (hsa_platform_imports): the node is "
                            "asparagine made from glutamine inside the cell, which blood "
                            "depletion does not reach. Searched again for an arginine or "
                            "methionine dependency in this tumour: one review says most "
                            "sarcomas lack the arginine-making enzyme (Frith 2013, PMID "
                            "23661264, DOI 10.1007/s11912-013-0319-3), ABSTRACT ONLY and not "
                            "this tumour in the dog, so nothing is credited and nothing ruled "
                            "out. It stays on the forward list: a depleting enzyme never has "
                            "to arrive, which is exactly what this row needs.",
    "different mechanism, forward": "alpha radioligand (ALPHA_RADIOLIGAND): small molecules "
                                    "cross poorly into a sub-millimetre deposit behind an "
                                    "intact barrier; carried at the activator's reach prior.",
    "languages_searched": ("English", "Japanese", "Chinese", "Korean"),
    "what_the_other_languages_added": "nothing for this row. Case reports of brain spread only; "
                                      "no preventive or whole-brain series in this tumour.",
}

WBRT_LATE_INJURY_ANCHOR = {"events": 12, "dogs": 83, "bed2": 38.0 * (1 + 7.6 / 2),
                           "source": "Brearley 1999, PMID 10499721: 38 Gy in five weekly "
                                     "fractions to a brain mass. Derived DOWN from this measured "
                                     "rate by a probit on log dose, slope swept 0.5 to 2.0 per "
                                     "halving (the line's standing method)."}


def wbrt_harm(n: int = 100_000, seed: int = 5) -> dict:
    """Mortality of a five-fraction whole-brain course: anaesthesia per fraction + late injury."""
    from scipy.stats import norm
    r = np.random.default_rng(seed)
    from .hsa_net_survival import (HEALTHY_DOG_ANAESTHETIC_RISK as LO,
                                             SICK_DOG_ANAESTHETIC_RISK as HI)
    per = np.exp(r.uniform(np.log(LO), np.log(HI), n))      # ends an order apart: log-uniform
    a = WBRT_LATE_INJURY_ANCHOR
    z0 = norm.ppf(r.beta(a["events"] + 0.5, a["dogs"] - a["events"] + 0.5, n))
    slope = r.uniform(0.5, 2.0, n)
    out = {}
    for name, (nfx, d) in BP.SCHEMES.items():
        bed = nfx * d * (1 + d / 2.0)
        late = norm.cdf(z0 - slope * np.log2(a["bed2"] / bed))
        anaes = 1 - (1 - per) ** nfx
        tot = 1 - (1 - anaes) * (1 - late)
        out[name] = {"anaesthetic_episodes": nfx,
                     "anaesthetic_death_median": round(float(np.median(anaes)), 4),
                     "late_brain_injury_median": round(float(np.median(late)), 4),
                     "total_median": round(float(np.median(tot)), 4),
                     "total_p95": round(float(np.quantile(tot, 0.95)), 4),
                     "inside_the_one_in_three_gate": bool(np.quantile(tot, 0.95) < H.BUDGET)}
    return out


OCCULT_CEILING_CELLS = 1e6       # a deposit above this is visible on a scan (line's own record)


RT_DAY = 14.0    # earliest day after the operation: the objective is zero soonest, and every day
#                   of delay lets an unopposed deposit grow by g


# P90. THE TERMS A SENSITISER CAN ACT ON, AND WHY RADIATION'S IS A RATIO AND NOT A FACTOR.
#
# Wes, 2027-01-02: "is the axis of anything that makes the disease more susceptible to any
# therapy considered? As in making the therapy more effective". For radiation, yes, and it
# always was. FOR EVERY OTHER AGENT, NO -- and the reason was structural rather than a
# judgement: k below is a SUM OF ONE RATE PER AGENT, so an agent whose whole value is
# multiplying ANOTHER agent's rate had no slot in the expression. It entered as k = 0 and
# vanished, which is the defect the standing instructions name ("selecting on a margin
# cannot choose an agent whose value is in time or depth ... which take a dose of zero and
# vanish"), one level down in the arithmetic instead of up in the objective.
#
# *** AND THE FIRST VERSION OF THIS REPAIR WAS WRONG IN THE FAVOURABLE DIRECTION, CAUGHT BY
# A RELAYED CONTROL BEFORE IT LANDED. *** It multiplied wbrt_logs by a bare sensitisation
# factor. That CREDITS THE TUMOUR SIDE WITHOUT CHARGING THE NORMAL-BRAIN SIDE, so an agent
# that sensitises brain and deposit equally would have read as a free gain. The relayed
# statement of it is exact: SENSITISING TUMOUR AND NORMAL TISSUE TOGETHER IS A LARGER DOSE,
# NOT A BETTER ONE. On this row that is not a modelling preference, it is forced: wbrt_logs
# is already the logs deliverable AT NORMAL-BRAIN TOLERANCE (BRAIN_TOLERANCE_BED), so if
# both compartments are sensitised by e_n the dose must fall by e_n to hold tolerance, and
# the tumour keeps only e_t / e_n. EQUAL SENSITISATION EARNS EXACTLY ZERO, which is this
# line's own R = R_mech x R_deliv result arriving inside the kill arithmetic.
#
# So radiation takes a PAIR and contributes only its ratio; the other terms take a factor,
# and their harm is charged where all harm is charged, in the ledger -- where an agent with
# no row raises rather than passing free (see P88(2)).
# Identity by default: not one stored figure moves. An unknown target RAISES, because
# silently sensitising nothing is precisely how such an agent went on being invisible.
_SENSITISABLE_TERMS = ("activator", "vaccine", "radiation", "slowing")


def _sensitiser_multipliers(sensitisers=None) -> dict:
    """Resolve per-term sensitisation, raising on a target the arithmetic has no term for.

    radiation takes either a scalar (read as applying to BOTH compartments, hence no gain)
    or a (tumour, normal_brain) pair, and contributes tumour / normal_brain.
    """
    out = {t: 1.0 for t in _SENSITISABLE_TERMS}
    if not sensitisers:
        return out
    unknown = sorted(set(sensitisers) - set(_SENSITISABLE_TERMS))
    if unknown:
        raise KeyError(
            "sensitiser target(s) with no term in the kill arithmetic: %s; the terms are %s"
            % (unknown, list(_SENSITISABLE_TERMS)))
    for k_, v_ in sensitisers.items():
        if k_ == "radiation":
            if isinstance(v_, (tuple, list)):
                if len(v_) != 2:
                    raise ValueError("radiation sensitisation is (tumour, normal_brain)")
                e_t, e_n = float(v_[0]), float(v_[1])
            else:
                # A SCALAR IS NOT A GIFT. One number means the agent was measured without a
                # normal-tissue arm, and an unmeasured normal-brain enhancement is read as
                # EQUAL, which earns nothing. Reading it as tumour-only would be the defect
                # above. The caller must supply a pair to claim any gain.
                e_t = e_n = float(v_)
            if e_t <= 0.0 or e_n <= 0.0:
                raise ValueError("a sensitisation enhancement cannot be zero or negative: "
                                 "%s = %r" % (k_, v_))
            out[k_] = e_t / e_n
        else:
            if float(v_) <= 0.0:
                raise ValueError("a sensitiser multiplies a rate and cannot be zero or "
                                 "negative: %s = %r. An agent that REMOVES another's effect "
                                 "is an antagonism and is not this term." % (k_, v_))
            out[k_] = float(v_)
    return out


def _deposit_limit(g, gref, phi, r, visible, m, v, wbrt_logs, weeks=72, rt_day=RT_DAY,
                   vac_scale=1.0, extra_k=0.0, extra_days=0.0, sensitisers=None):
    """Largest deposit AT THE OPERATION (cells) taken to zero by the end of the course.

    sensitisers: optional per-term multipliers on ANOTHER agent's rate, so that an agent
    whose value is making a partner more effective can be scored at all. Identity by
    default. radiation takes (tumour, normal_brain) and contributes only the ratio.
    See _SENSITISABLE_TERMS and P90.
    """
    sens = _sensitiser_multipliers(sensitisers)
    sc = (gref / g) ** (1 - phi)
    act_end, vac0, vac_end = weeks * 7.0, 30.0, 30.0 + vac_scale * H.RECOMMENDED.vaccine_years * 365
    ts = sorted({0.0, vac0, rt_day, act_end, vac_end, rt_day + extra_days})
    ln, best = 0.0, 0.0                 # ln of (N / N0); best = most negative reached
    for t0, t1 in zip(ts[:-1], ts[1:]):
        if t0 == rt_day:
            ln -= wbrt_logs * sens["radiation"] * np.log(10)
            best = min(best, ln)
        k = (r * m * g * sc * (t0 < act_end) * sens["activator"]
             + visible * v * g * sc * (vac0 <= t0 < vac_end) * sens["vaccine"])
        # a slowing, in units of growth
        k += extra_k * g * (rt_day <= t0 < rt_day + extra_days) * sens["slowing"]
        ln += (g - k) * (t1 - t0)
        best = min(best, ln)
    return float(min(np.exp(-best), 1e30))


def brain_row(n: int = 4000, seed: int = 41, n_prior: int = 20_000) -> dict:
    """The brain deposit, by growth stratum x what a T cell can see x deposit size.

    The verdict for each cell of that table is the largest occult deposit taken to zero, read at
    activator reach r = 0 and the agents' medians. The prior share beside it is ROBUSTNESS.
    """
    pc, g, masks = _setup(n, seed)
    gref = float(np.median(g))
    m = float(np.median(H.draw(n, seed)["m0"]))
    v = float(np.median(pc["vaccine"]))
    depth = BP.depth_by_scheme()
    schemes = {"no radiation": 0.0,
               "25 Gy in 5": depth["25 Gy in 5"]["logs_removed_central"],
               "30 Gy in 5": depth["30 Gy in 5"]["logs_removed_central"]}
    r = np.random.default_rng(seed + 3)
    phis, reach = phi_prior(n_prior, seed + 4), r.beta(1.0, 3.0, n_prior)
    out = {"inputs": {"activator_multiple_of_growth": round(m, 3), "vaccine": round(v, 3),
                      "reference_growth_per_day": round(gref, 4)}}
    for name, mask in zip(("slow", "band", "fast"), masks):
        gs = float(np.median(g[mask]))
        for visible in (1, 0):
            key = f"{name} / {'T-cell-visible' if visible else 'T-cell-invisible (routes 4, 14)'}"
            row = {"growth_per_day": round(gs, 4)}
            for sname, logs in schemes.items():
                lim = {phi: _deposit_limit(gs, gref, phi, 0.0, visible, m, v, logs)
                       for phi in (1.0, 0.5, 0.0)}
                whole = np.array([_deposit_limit(gs, gref, p_, r_, visible, m, v, logs)
                                  >= OCCULT_CEILING_CELLS for p_, r_ in zip(phis[:4000], reach[:4000])])
                row[sname] = {
                    "largest_deposit_to_zero_at_reach_0": {
                        f"phi {phi:g}": ("every occult deposit" if x >= OCCULT_CEILING_CELLS
                                         else f"{x:,.0f} cells") for phi, x in lim.items()},
                    "share_of_prior_where_every_occult_deposit_clears": round(float(whole.mean()), 3),
                }
            row["vaccine_course_half_at_double__30Gy_phi_0.25_reach_0"] = {
                f"x{w:g}": f"{min(_deposit_limit(gs, gref, 0.25, 0.0, visible, m, v, schemes['30 Gy in 5'], vac_scale=w), 1e6):,.0f}"
                for w in (0.5, 1.0, 2.0)}
            row["activator_course_36_72_144_wk"] = ("moves nothing at reach 0 (it is not there); "
                                                    "inside the robustness share only")
            out[key] = row
    return out


BRAIN_VERDICT = {
    "turns_on": ("whether a T cell can read the deposit (routes 4 and 14 cannot be read)",
                 "how an immune kill scales with growth (phi), for the readable deposits"),
    "reason_open": "REACHABLE BUT NOT DEEP ENOUGH for a deposit a T cell cannot read: the only "
                   "kill that certainly arrives is whole-brain radiation, worth 2 to 2.9 logs "
                   "in this radioresistant tumour against an occult range of 6 logs.",
    "route_of_the_bar": "where it closes, route 1 (cells at zero by the last dose).",
}


def radiation_fractionation_ceiling() -> dict:
    """The fractionation axis, exhausted: the most ANY whole-brain scheme can remove.

    logs = n(alpha d + beta d^2)/ln10 and brain late-effect dose = n d (1 + d/2) <= 120. Both are
    dominated by n d^2, so at the brain's ceiling logs -> 2 beta (120 - n d)/ln10, whose limit as
    the total dose is packed into fewer, larger fractions is 240 beta/ln10.
    """
    lq = BP.linear_quadratic()
    a, b = lq["alpha_per_Gy"], lq["beta_per_Gy2"]
    rows = {}
    for nfx in (10, 5, 3, 2, 1):
        d = -1 + np.sqrt(1 + 2 * BP.BRAIN_BED_CEILING / nfx)      # n d (1 + d/2) = ceiling
        rows[f"{nfx} fraction(s) of {d:.1f} Gy"] = round(float(nfx * (a * d + b * d * d) / np.log(10)), 2)
    return {"logs_at_the_brain_ceiling": rows,
            "limit_no_scheme_can_pass": round(float(240 * b / np.log(10)), 2),
            "needed_for_the_whole_occult_range": 6.0,
            "caveats": "fractions above 5 Gy are extrapolated beyond the measured curve; the "
                       "ceiling of 120 is a class assumption (hsa_brain_prophylaxis).",
            "verdict": "radiation alone cannot close the row at ANY fractionation: its limit is "
                       "under four logs against six. Not a scheduling problem."}


BRAIN_VERDICT.update({
    "in_hand": "OPEN in every growth stratum for a deposit above a few hundred cells at the "
               "operation (30 Gy in 5 on day 14: 485 / 357 / 174 cells in slow / band / fast). "
               "CLOSED below that size, by radiation, route 1.",
    "the_one_exception": "slow stratum, T-cell-readable deposit: every occult deposit clears if "
                         "phi <= 0.16 (with 30 Gy in 5). Inside the derived prior but in its "
                         "tail, so reported as robustness, not as a closure.",
    "what_would_close_it": "about three more logs at the brain, or any brain-reaching kill held "
                           "above growth. The activator would do it if 36% to 97% of its body "
                           "kill arrives there (lowest in the slow stratum at phi 0, highest in "
                           "the fast), which is above the centre of its reach prior.",
    "forward_track": ("a depleting enzyme for a building block the cell cannot make (never has "
                      "to arrive; dependency in this tumour not yet established)",
                      "a radiosensitiser given with the whole-brain course",
                      "a barrier-crossing radioligand"),
})


def anthracycline_what_the_partners_meet(n: int = 4000, seed: int = 41) -> dict:
    """The block's whole effect, stated as burden at day 112 and days of partner kill."""
    pc, g, masks = _setup(n, seed)
    m, v = float(np.median(H.draw(n, seed)["m0"])), float(np.median(pc["vaccine"]))
    out = {}
    for name, mask in zip(("slow", "band", "fast"), masks):
        gs = g[mask]
        grown_without = gs * H.BLOCK_DAYS / np.log(10)
        grown_with = gs * H.BLOCK_DAYS / pc["block_ratio"][mask] / np.log(10)
        d = float(np.median(grown_without - grown_with))
        rate = (m + v - 1.0) * float(np.median(gs)) / np.log(10)          # partners' net logs/day
        out[name] = {"logs_smaller_at_day_112": round(d, 2),
                     "days_of_partner_kill_that_is_worth": round(d / rate)}
    out["reading"] = ("the block removes no cells; it hands the activator and the vaccine a "
                      "tumour this many logs smaller, which moves the day they reach zero "
                      "earlier by the days shown. In the band stratum that is the difference "
                      "between reaching zero inside the 72-week course and not. A longer "
                      "activator course buys the same days without the block.")
    return out


# ---------------------------------------------------------------------------------------------
# THE OPERATIONS AS OPTIONS (Wes, 2027-01-01: "Debulking is not a hard condition, if it harms
# more than helps then ignore it")
# ---------------------------------------------------------------------------------------------
OPERATIVE_DEATH = {"ruptured": 0.1357, "unruptured": 1 / 136}
PERICARDECTOMY_DEATH = 0.151
RUPTURE_IF_LEFT_IN = (0.3, 0.9)     # CLASS ASSUMPTION: most of these tumours are FOUND by rupture


def operations_as_options(n: int = 4000, seed: int = 41) -> dict:
    pc, g, masks = _setup(n, seed)
    left_in = {k: v.copy() for k, v in pc.items()}
    left_in["log_left"] = left_in["log_death"] - 0.5          # the whole primary stays
    tum = {"spleen out": _run(pc, masks, seed), "spleen left in": _run(left_in, masks, seed)}
    r = np.random.default_rng(seed)
    rupt = r.uniform(*RUPTURE_IF_LEFT_IN, 100_000)
    later = rupt * OPERATIVE_DEATH["ruptured"]                # an emergency operation at best
    return {
        "what_the_spleen_operation_buys_in_the_tumour_arithmetic": tum,
        "reading": "NOTHING in depth: about 2 logs in one day, and no stratum's verdict moves "
                   "(the no-operation arm is flattered: it assumes drugs reach a bulky mass as "
                   "well as scattered cells). What it buys is the bleeding.",
        "ruptured": {"operative_death": OPERATIVE_DEATH["ruptured"],
                     "without_it": "the dog bleeds to death; no arm of any programme exists",
                     "verdict": "KEEP. Worth its mortality in every stratum."},
        "unruptured": {"operative_death": round(OPERATIVE_DEATH["unruptured"], 4),
                       "death_from_a_later_rupture_if_left_in_median": round(float(np.median(later)), 3),
                       "break_even_chance_of_rupture": round(OPERATIVE_DEATH["unruptured"]
                                                             / OPERATIVE_DEATH["ruptured"], 3),
                       "share_of_prior_where_operating_is_better": round(float((later > OPERATIVE_DEATH["unruptured"]).mean()), 3),
                       "verdict": "KEEP. 0.7% now against 4% to 12% later."},
        "heart_sac_operation": {
            "operative_death": PERICARDECTOMY_DEATH, "applies_to": "the 8.7% with a heart mass",
            "fast stratum": "DROP the resection. The programme takes the heart mass to zero as "
                            "it does every other deposit, so 15% buys no depth. Decompress on "
                            "day 0 (0 deaths in 21) and resect at day 90-120 only if a mass is "
                            "still there.",
            "band and slow strata": "KEEP, deferred to day 90-120. The mass is not cleared, and "
                                    "drainage alone gives a median of 16 to 18 days (Murphy "
                                    "2017, PMID 27669112, DOI 10.1111/vec.12529).",
            "already_on_record": "hsa_net_survival.THE_CLOSING_SEQUENCE defers it; what is new "
                                 "is that in the fast stratum it is dropped, not deferred.",
        },
    }


# ---------------------------------------------------------------------------------------------
# THE BRAIN SHORTFALL: starving the cell, a radiation sensitiser, continuation, and the
# deposit-size prior (2027-01-01, second pass)
# ---------------------------------------------------------------------------------------------
ARGININE = {
    "read_in_full": ("Bean 2016, PMID 27735949, DOI 10.1038/cddis.2016.232",
                     "Rogers 2023, PMID 37339179, DOI 10.1158/1078-0432.CCR-22-2642"),
    "dependency": "606 of 701 human sarcomas lack the arginine-making enzyme (Bean). THIS "
                  "tumour's count is in a supplement not read, and the paper used blood-vessel "
                  "lining as its enzyme-POSITIVE control, which is this tumour's cell of origin. "
                  "So 0.864 is a CEILING here; prior U(0.10, 0.864). A tumour property, so a "
                  "named stratum: lacks the enzyme / has it.",
    "what_depletion_does": "IN A DISH it kills. IN AN ANIMAL it does not: enzyme-null tumours "
                           "'grow robustly through' it because neighbouring normal cells feed "
                           "them protein, and tumour arginine falls 81-90% without translation "
                           "stopping (Rogers). Alone: nothing to a slowing, U(0, 0.5) of growth.",
    "with_an_autophagy_or_uptake_blocker": "chloroquine or imipramine: 'significantly slowed "
                                           "tumor growth' in both papers, regression in "
                                           "neither. U(0.3, 1.0) of growth, strictly below 1.",
    "the_premise_that_fails": "'the cell starves wherever it sits' holds in a dish, not in "
                              "tissue. Brain is full of enzyme-competent neighbours.",
    "state_measured": "the induced escape (enzyme switched back on within two months, Bean) is "
                      "a second route out; the prior above is the state BEFORE it.",
    "WHICH_ENZYME_IS_A_PROPERTY_OF_THE_AGENT_AND_THIS_ENTRY_DID_NOT_SPLIT_IT": {
        "relayed_from": "the histiocyte line, 2027-01-02, as reasoning. Checked against the "
                        "sources here rather than taken at face value.",
        "the_split": "two reactions, both with clinical molecules. ARGININE DEIMINASE "
                     "(ADI-PEG20, pegargiminase) yields CITRULLINE. ARGINASE (BCT-100, "
                     "pegzilarginase) yields ORNITHINE. Confirmed in Carpentier 2022, PMID "
                     "36091646, DOI 10.2147/LCTT.S335117, which names both arms of the class.",
        "why_it_decides_something": "citrulline is the entry point of the recycling pathway, so a "
                                    "tumour that switches the missing enzyme back on can rebuild "
                                    "the pathway FROM THE DEIMINASE'S OWN PRODUCT. Ornithine "
                                    "returns only through ornithine transcarbamylase, which brain "
                                    "largely lacks. So the two halves of the class differ in "
                                    "whether the agent manufactures the raw material for its own "
                                    "defeat.",
        "what_this_entry_had_and_what_it_lacked": "the ESCAPE was already on this record and "
                                                  "correctly sourced ('the enzyme switched back "
                                                  "on within two months, Bean'). WHAT WAS MISSING "
                                                  "IS THAT ITS SIZE DEPENDS ON WHICH HALF OF THE "
                                                  "CLASS IS GIVEN. The entry says 'a depleting "
                                                  "enzyme' generically, so the prior above was "
                                                  "built over a class where an agent-level split "
                                                  "exists. A class entry that is wrong in its "
                                                  "DEFINITION rather than in its number.",
        "direction": "FAVOURABLE to the arginase half and unfavourable to the deiminase half. It "
                     "does NOT move this row's verdict, which is ZERO DEPTH ALONE on the "
                     "in-vivo feeding result, and depth fails before the escape is reached.",
    },
    "THE_ONLY_BRAIN_TRIAL_OF_THE_CLASS_AND_WHAT_IT_ACTUALLY_SAYS": {
        "source": "Hall 2019, PMID 30796035, DOI 10.1158/1078-0432.CCR-18-3729, abstract read "
                  "here: phase I of pegargiminase with pemetrexed and cisplatin in 10 patients "
                  "with ASS1-deficient RECURRENT HIGH-GRADE GLIOMA.",
        "CORRECTION_TO_THE_RELAY": "it was relayed as 'ZERO objective responses'. That is "
                                   "literally true and misleading as a summary: the best overall "
                                   "response was STABLE DISEASE IN 8 OF 10, median "
                                   "progression-free survival 5.2 months, overall survival 6.3 "
                                   "months, and the authors conclude it 'compares favorably to "
                                   "historical controls'. Reported at the strength shown.",
        "what_it_bounds_HERE": "under this line's bar stable disease is worth nothing, so no "
                               "objective response in 10 patients is still a ceiling on the "
                               "depth -- but it bounds THE THREE-DRUG COMBINATION, not the "
                               "enzyme, and two of the three drugs are cytotoxics this row "
                               "already counts elsewhere. An absent response bounds a kill from "
                               "above even though a response share is refused as credit.",
        "and_it_measures_the_mechanism": "plasma arginine suppressed with A RECIPROCAL INCREASE IN "
                                         "CITRULLINE during the sampling period. So the "
                                         "product-feeds-the-escape route is not inferred, it is "
                                         "measured in the human brain-tumour setting, which is "
                                         "the compartment at issue for this row.",
        "grade": "REFUSAL-GRADE for the deiminase half in brain, ABSTRACT ONLY (no PMC record was "
                 "available when checked), so it carries no closure and is not the load-bearing "
                 "refusal here. The in-vivo feeding result from Rogers 2023, read in full, "
                 "remains the refusal this row rests on.",
    },
    "tier": "FORWARD. The enzyme is in human phase III; no dog data. Toxicity would be a class "
            "assumption; not needed, because the depth fails first.",
    "other_building_blocks": "asparagine: made inside the cell from glutamine in this tumour "
                             "(hsa_platform_imports). Methionine, glutamine: no dependency "
                             "evidence in this tumour found in English, Japanese, Chinese or "
                             "Korean.",
}


def arginine_for_the_brain(n: int = 4000, seed: int = 41) -> dict:
    pc, g, masks = _setup(n, seed)
    gref, m = float(np.median(g)), float(np.median(H.draw(n, seed)["m0"]))
    v = float(np.median(pc["vaccine"]))
    r = np.random.default_rng(seed + 11)
    k, phi = r.uniform(0.3, 1.0, n), phi_prior(n, seed + 4)
    out = {"T-cell-unreadable deposit": "ZERO depth in every draw and every stratum: a slowing "
                                        "below growth removes no cells, and nothing else is "
                                        "there to add to."}
    for name, mask in zip(("slow", "band", "fast"), masks):
        gs = float(np.median(g[mask]))
        row = {}
        for weeks in (12, 24, 48, 120):
            ok = np.array([_deposit_limit(gs, gref, p_, 0.0, 1, m, v, 2.86, extra_k=k_,
                                          extra_days=weeks * 7.0) >= OCCULT_CEILING_CELLS
                           for p_, k_ in zip(phi, k)])
            row[f"{weeks} weeks"] = round(float(ok.mean()), 3)
        out[f"{name} / T-cell-readable, with vaccine + 30 Gy in 5"] = row
    # P82, 2027-01-02. THE SAME BRACKET COMPUTED WITHOUT CREDITING THE TWO OUTCOME-CALIBRATED
    # AGENTS AT THE DEPOSIT, which is what the sensitiser track assumes. See
    # THE_TWO_TRACKS_DISAGREED_AND_THE_CONSERVATIVE_READING_SETTLES_IT below.
    conservative = {}
    for name, mask in zip(("slow", "band", "fast"), masks):
        gs = float(np.median(g[mask]))
        row = {}
        for weeks in (12, 24, 48, 120):
            ok = np.array([_deposit_limit(gs, gref, p_, 0.0, 1, 0.0, 0.0, 2.86, extra_k=k_,
                                          extra_days=weeks * 7.0) >= OCCULT_CEILING_CELLS
                           for p_, k_ in zip(phi, k)])
            row[f"{weeks} weeks"] = round(float(ok.mean()), 3)
        conservative[f"{name} / T-cell-readable, enzyme + 30 Gy in 5, NO systemic credit"] = row
    out["the_same_bracket_without_crediting_the_outcome_calibrated_agents"] = conservative
    out["reading"] = ("share of the agent prior where every occult deposit clears, IF the "
                      "tumour lacks the enzyme. Robustness, not dogs. The depleting enzyme is "
                      "a partner for the vaccine on a readable deposit and nothing else. "
                      "*** AND P82 SHARPENS WHY: on the conservative reading, where the activator "
                      "and the vaccine are NOT credited at the deposit, this track is 0.000 in "
                      "EVERY stratum at EVERY window. So the partnership is the whole of its "
                      "value, and the partner is credited at a site where crediting it "
                      "double-counts a whole-dog survival endpoint. ***")
    return out


# ---------------------------------------------------------------------------------------------
# P82. THE TWO TRACKS OF THE BRAIN ROW DISAGREED, AND THE CONSERVATIVE READING SETTLES IT.
# ---------------------------------------------------------------------------------------------
# P78 found the disagreement: hsa_proofs' selectivity track calls differential_needed on UNTREATED
# stratum rates, giving the deposit NO systemic kill and NO systemic growth suppression -- credit
# and suppression declined as a pair, which is consistent. arginine_for_the_brain, which the verdict
# ALSO reads, passes the activator's m0 (median 1.299) and the vaccine's v (median 0.500) straight
# into _deposit_limit. Both cannot be right.
#
# THE DIRECTION WAS NEVER SYMMETRIC, because three of the four systemic agents are calibrated on
# WHOLE-DOG SURVIVAL ENDPOINTS (the activator from a 32-dog hazard ratio in this disease, the
# vaccine from 1 - 136/235, the brake from a measured arrest fraction). hsa_horizon states the
# principle already: "an agent credited with a MEASURED CLINICAL OUTCOME pays no patient-model
# penalty, because it is already inside the number." Those dogs still died, so a separate
# brain-deposit log-kill for the same agent double-counts the outcome (rule 21(c)).
#
# COMPUTED BOTH WAYS FROM THE MODULE'S OWN FUNCTION RATHER THAN ARGUED:
#   slow   12/24/48/120 weeks: 0.085 / 0.122 / 0.272 / 0.778  ->  0.000 / 0.000 / 0.000 / 0.000
#   band   12/24/48/120 weeks: 0.000 / 0.000 / 0.261 / 0.692  ->  0.000 / 0.000 / 0.000 / 0.000
#   fast   12/24/48/120 weeks: 0.000 / 0.000 / 0.283 / 0.529  ->  0.000 / 0.000 / 0.000 / 0.000
#
# SO THE METABOLIC AXIS IS ZERO AT THIS DEPOSIT ON BOTH READINGS, AND THE TWO ZEROES HAVE DIFFERENT
# REASONS. On a T-cell-UNREADABLE deposit it was already zero because a slowing below growth removes
# no cells -- ARREST IS NOT KILL. On a READABLE deposit it is zero too, once the partner it leans on
# is not credited at a site where crediting it double-counts. Its own reading said "a partner for the
# vaccine and nothing else", and that was right; what is new is that the partnership itself rests on
# the double-count, so the axis contributes nothing here that survives the row's own premise.
THE_TWO_TRACKS_DISAGREED_AND_THE_CONSERVATIVE_READING_SETTLES_IT = {
    "the_disagreement": (
        "the selectivity track credits NO systemic agent at the deposit (it calls "
        "differential_needed on UNTREATED stratum rates, declining kill and suppression as a pair); "
        "arginine_for_the_brain credits the activator's m0 and the vaccine's v there. The verdict "
        "reads BOTH. Nothing on the branch reconciled them."),
    "why_the_conservative_track_is_the_consistent_one": (
        "three of the four systemic agents are calibrated on WHOLE-DOG SURVIVAL, which already "
        "contains whatever they did at every site including the brain, and those dogs still died. "
        "hsa_horizon states the principle; rule 21(c) is the general form. Crediting a separate "
        "brain log-kill to such an agent double-counts the outcome."),
    "computed_both_ways": {
        "as_stored__systemic_credited": {
            "slow": [0.085, 0.122, 0.272, 0.778],
            "band": [0.0, 0.0, 0.261, 0.692],
            "fast": [0.0, 0.0, 0.283, 0.529],
            "windows_weeks": [12, 24, 48, 120]},
        "conservative__no_systemic_credit": {
            "slow": [0.0, 0.0, 0.0, 0.0],
            "band": [0.0, 0.0, 0.0, 0.0],
            "fast": [0.0, 0.0, 0.0, 0.0],
            "windows_weeks": [12, 24, 48, 120]},
    },
    "the_finding": (
        "THE WHOLE APPARENT VALUE OF THE METABOLIC AXIS AT THIS DEPOSIT IS THE SYSTEMIC CREDIT. "
        "Removed, it is 0.000 in every stratum at every window, in every draw. So the axis is zero "
        "here on BOTH readings, for two DIFFERENT reasons: on an unreadable deposit because arrest "
        "is not kill, and on a readable one because its partner is credited where crediting "
        "double-counts."),
    "what_this_is_NOT": (
        "it is a BRACKET, not a re-parameterisation. The truth could sit between the two columns if "
        "some systemic effect genuinely reaches the brain that is NOT already inside the survival "
        "endpoint -- a possibility the endpoint cannot distinguish either way. What is established "
        "is the direction and the conservative end, and the conservative end is the one consistent "
        "with the rest of the row. The stored column is KEPT beside it, because deleting it removes "
        "the comparison that shows what the premise is worth."),
    "the_row_is_unmoved": (
        "OPEN ON DELIVERY WITH ONE CLOSER, before and now. This removes an apparent contributor from "
        "the forward track; it was never counted as a closer, and its own reading already said so."),
}


RADIOSENSITISER = {
    "why": "radiation is at the brain's tolerance, so more depth has to come from making the "
           "TUMOUR more sensitive than the brain. Depth goes with the square of the factor.",
    "candidates": {
        "the line's own forward closer (histone-demethylase inhibitor)":
            "blocks DNA-repair in this tumour in dogs (PMID 34023294); the same compound "
            "radiosensitised brain-stem glioma grafts and tumour lines but NOT normal "
            "fibroblasts (Katagi 2019, PMID 31227500, DOI 10.1158/1078-0432.CCR-18-3890; Rath "
            "2018, PMID 29483212, DOI 10.1158/1535-7163.MCT-17-1053).",
        "brain-penetrant repair-kinase inhibitor, in human trials with brain radiation":
            "unbound brain-to-blood ratio 0.33 in monkeys; regressions with whole-brain "
            "radiation in brain-metastasis models; works in p53-mutant tumours and NOT in "
            "p53-intact ones (Durant 2018, PMID 29938225, DOI 10.1126/sciadv.aat1719; Chen "
            "2024, PMID 38354228, DOI 10.1126/scitranslmed.adj5962).",
    },
    "read": "ABSTRACTS ONLY for all four, so this is the forward track with a class prior and "
            "counts toward no closure.",
    "tumour_factor": "U(1.0, 1.6), CLASS ASSUMPTION for a repair inhibitor.",
    "brain_factor": "U(1.0, 1.15), CLASS ASSUMPTION; the fraction size is cut to hold the "
                    "brain's dose, so any sensitising of the brain is paid for in depth.",
    "p53": "the stratum this line already carries (about 30%, per clone). The kinase inhibitor "
           "selects it; the demethylase inhibitor is not known to.",
}


def radiosensitiser_depth(n: int = 100_000, seed: int = 31) -> dict:
    lq = BP.linear_quadratic()
    a, b = lq["alpha_per_Gy"], lq["beta_per_Gy2"]
    r = np.random.default_rng(seed)
    st, sb = r.uniform(1.0, 1.6, n), r.uniform(1.0, 1.15, n)
    d = 6.0 / sb                                   # five fractions, brain dose held
    logs = 5 * (a * st * d + b * st ** 2 * d ** 2) / np.log(10)
    return {"logs_median": round(float(np.median(logs)), 2),
            "p5_p95": [round(float(q), 2) for q in np.quantile(logs, [0.05, 0.95])],
            "without_it": 2.86,
            "share_of_prior_reaching_6_logs": round(float((logs >= 6.0).mean()), 3),
            "share_of_prior_reaching_4_logs": round(float((logs >= 4.0).mean()), 3),
            "_logs": logs}


DEPOSIT_PRIOR = {
    "the_defect": "the 'occult range up to a million cells' is what a scan can SEE, not what a "
                  "deposit holds. It is a bound and was being read at the bound.",
    "derivation": "a deposit is seeded by the tumour, and seeding goes with the tumour's size. "
                  "The tumour grows exponentially, so most seeds left recently: the chance a "
                  "deposit is older than a falls as exp(-g a), and its size is exp(rho g a). "
                  "So P(deposit > x cells) = x**(-1/rho), whatever the growth rate.",
    "rho": "growth in brain relative to the primary, U(0.67, 1.5), CLASS ASSUMPTION.",
    "count": "1 to 10 deposits, log-uniform, CLASS ASSUMPTION; the LARGEST decides.",
    "no_lag": "assumes a seed starts growing at once. A lag makes deposits smaller, so this is "
              "the unfavourable reading.",
    "what_it_is": "variation BETWEEN DOGS. So the verdict stays a named stratum (largest "
                  "deposit above / below the size the treatment takes to zero). The prior only "
                  "says how much of the plausible range sits on each side; it closes nothing.",
}


def deposit_size_prior(thresholds=(174, 357, 485, 1e4, 1e6), n: int = 200_000, seed: int = 37) -> dict:
    r = np.random.default_rng(seed)
    rho = r.uniform(0.67, 1.5, n)
    k = np.exp(r.uniform(0, np.log(10), n))
    return {f"largest deposit <= {int(x):,} cells":
            round(float(((1 - x ** (-1 / rho)) ** k).mean()), 3) for x in thresholds}


def brain_shortfall(n: int = 4000, seed: int = 41) -> dict:
    """Every depth lever against the brain row, in hand and forward kept apart."""
    pc, g, masks = _setup(n, seed)
    gref, m = float(np.median(g)), float(np.median(H.draw(n, seed)["m0"]))
    v = float(np.median(pc["vaccine"]))
    rs = radiosensitiser_depth()
    out = {"in_hand": {}, "forward": {}}
    for name, mask in zip(("slow", "band", "fast"), masks):
        gs = float(np.median(g[mask]))
        lim = 10 ** 2.86 * np.exp(-gs * RT_DAY)
        fl = 10 ** rs["_logs"] * np.exp(-gs * RT_DAY)
        phis = phi_prior(2000, seed + 4)
        cont = {f"vaccine course x{w:g}": round(float(np.mean(
            [_deposit_limit(gs, gref, p_, 0.0, 1, m, v, 2.86, vac_scale=w) >= OCCULT_CEILING_CELLS
             for p_ in phis])), 3) for w in (1.0, 2.0, 4.0)}
        out["in_hand"][name] = {
            "closed_for_a_largest_deposit_up_to_cells": int(lim),
            "share_of_deposit_prior_below_that": deposit_size_prior((lim,))[f"largest deposit <= {int(lim):,} cells"],
            "readable_deposit__continuation_or_a_kill_that_persists": cont,
            "unreadable_deposit__continuation": "adds nothing: no kill to continue",
        }
        out["forward"][name] = {
            "radiation + sensitiser, closed up to cells (median)": int(np.median(fl)),
            "share_of_deposit_prior_below_that": deposit_size_prior((float(np.median(fl)),)).popitem()[1],
        }
    out["radiosensitiser"] = {k_: v_ for k_, v_ in rs.items() if not k_.startswith("_")}
    return out


BRAIN_VERDICT.update({
    "second_pass": "in hand: CLOSED for a largest deposit up to 484 / 357 / 173 cells (slow / "
                   "band / fast), which holds 96% to 98% of the derived deposit-size prior; OPEN "
                   "above it, reachable but not deep enough. Forward, radiation with a "
                   "sensitiser: median 4.2 logs, closed up to about 3,600 to 10,000 cells, 99.6% "
                   "to 99.8% of that prior. Starving the cell of arginine adds no depth to a "
                   "deposit a T cell cannot read.",
    "still_open": "a largest brain deposit above those sizes, in every growth stratum.",
})


# ---------------------------------------------------------------------------------------------
# THE RADIATION SENSITISER, FROM THE PAPERS READ (2027-01-01, third pass). Supersedes the class
# prior in radiosensitiser_depth(), which stays only as the superseded first estimate.
# ---------------------------------------------------------------------------------------------
SENSITISER_READ = {
    "what_was_read": {
        "Rath 2018, PMID 29483212, DOI 10.1158/1535-7163.MCT-17-1053": "results and discussion, whole",
        "Katagi 2019, PMID 31227500, DOI 10.1158/1078-0432.CCR-18-3890": "results whole, discussion in part",
        "Chen 2024, PMID 38354228, DOI 10.1126/scitranslmed.adj5962":
            "the four results sections on sensitisation, tissue binding, normal brain and genotype; "
            "not the mechanism sections",
        "Durant 2018, PMID 29938225, DOI 10.1126/sciadv.aat1719":
            "properties, brain penetration and in-vitro sensitisation; NOT the in-vivo efficacy "
            "section, so no in-vivo figure from it is used",
    },
    "repair_kinase_inhibitor": {
        "p53_lost": "colony assays: enhancement 1.9 +/- 0.1 and 2.3-2.4 (Chen), 3.0 (Durant). "
                    "Prior U(1.9, 3.0). MEASURED in human glioma lines; a class TRANSFER to this "
                    "tumour, labelled.",
        "p53_intact": "1.2 in a colony assay (Durant); no colony effect in two intact lines and no "
                      "survival gain in four intact grafts (Chen). Prior U(1.0, 1.2).",
        "normal_brain": "30 Gy in 5 to the brain stem with and without the drug, mice followed 15 "
                        "months: no necrosis, no difference (Chen). Brain factor 1.0. BUT the "
                        "mouth lining IS sensitised (14% weight loss), so the field must spare it; "
                        "charged below.",
        "the_compartment_at_issue": "the paper itself says isolated tumour cells in normal brain "
                                    "'could have subtherapeutic exposures': free drug 56 then 7 "
                                    "nM at the tumour rim at 4 and 12 hours in mice, against "
                                    "about 15 nM held for 12 hours. Mice pump the drug out "
                                    "(unbound brain ratio 0.04); monkeys do not (0.33) and it is "
                                    "not a human pump substrate. Reach f ~ U(0.3, 1.0) of the "
                                    "enhancement above 1, direction stated: the dog's 21.6-hour "
                                    "half-life (Durant, Table 1) favours holding the level.",
        "tier": "NEAR-FUTURE: in human trials with brain radiation; dog clearance, half-life, "
                "bioavailability and protein binding are measured in the paper.",
    },
    "demethylase_inhibitor": {
        "tumour": "enhancement 1.2-1.4 in three unrelated tumour lines given just before "
                  "irradiation (Rath); 1.19-1.34 in two lines and 0.93-1.06 in a third (Katagi). "
                  "Prior U(1.0, 1.4).",
        "normal": "two normal fibroblast lines NOT sensitised (Rath); no cell death in normal "
                  "brain beside the graft (Katagi). Brain factor 1.0.",
        "not_used": "a three-fold gain in growth DELAY in grafts (Rath): a delay licenses no depth.",
        "tier": "FORWARD: a laboratory compound; it is this line's own forward closer.",
    },
    "harm": "no dog or human safety figure read, so the sensitiser is charged as its CLASS AT THE "
            "MAXIMUM TOLERATED DOSE, Beta on 1 of 6, for the one five-fraction course, on top of "
            "the radiation's own 5.6%. A class assumption.",
}


def sensitiser_from_the_papers(n: int = 200_000, seed: int = 43) -> dict:
    lq = BP.linear_quadratic()
    a, b = lq["alpha_per_Gy"], lq["beta_per_Gy2"]
    r = np.random.default_rng(seed)
    f = r.uniform(0.3, 1.0, n)
    priors = {"repair-kinase inhibitor / p53 lost": r.uniform(1.9, 3.0, n),
              "repair-kinase inhibitor / p53 intact": r.uniform(1.0, 1.2, n),
              "demethylase inhibitor / either": r.uniform(1.0, 1.4, n)}
    harm = 1 - (1 - r.beta(1.5, 5.5, n)) * (1 - 0.0555)
    out = {}
    for name, s in priors.items():
        se = 1 + f * (s - 1)
        logs = 5 * (a * se * 6.0 + b * se ** 2 * 36.0) / np.log(10)
        out[name] = {"logs_median": round(float(np.median(logs)), 2),
                     "p5_p95": [round(float(q), 2) for q in np.quantile(logs, [0.05, 0.95])],
                     "share_of_prior_reaching_6_logs": round(float((logs >= 6.0).mean()), 3),
                     "largest_deposit_closed_median_cells_fast_stratum":
                         int(min(np.median(10 ** logs * np.exp(-0.102 * RT_DAY)), 1e6))}
    out["harm_of_the_sensitised_course"] = {
        "median": round(float(np.median(harm)), 3),
        "share_of_prior_inside_the_one_in_three_gate": round(float((harm < H.BUDGET).mean()), 3)}
    out["without_a_sensitiser"] = 2.86
    return out


SUBTRACTING_AGENTS = {
    "property": "an agent that works by REMOVING something from blood (a nutrient, a growth "
                "factor, a hormone) is only as deep as the tissue is unable to refill it. Normal "
                "neighbours that make or recycle the substance refill it locally, so the blood "
                "level can be near zero while the cell still gets enough. Shown for arginine "
                "(Rogers 2023); a property of the mechanism, not of that enzyme.",
    "rows_it_leaves_weakest": ("brain (enzyme-competent astrocytes and vessel lining all round "
                               "the deposit)",
                               "liver (the body's main arginine- and asparagine-making organ)",
                               "bone marrow and any deposit inside normal stroma"),
    "rows_least_affected": "a bulky mass with little normal tissue inside it, which is the one "
                           "place this programme does not need the help.",
    "applies_here_to": ("arginine depletion", "asparagine depletion (already recorded: made "
                        "inside the cell)", "any future depleting enzyme on the forward list"),
}

OPERATION_RECORD = {
    "spleen removal": {
        "route_it_closes": "NONE. It removes about two logs in a day and no stratum's tumour "
                           "verdict moves with or without it.",
        "why_it_is_kept": "BLEEDING, not depth: it ends the haemorrhage in a ruptured dog and "
                          "removes the rupture hazard in an unruptured one.",
        "do_not_re_credit": "no later pass may count it toward a closure or as the entry "
                            "condition of one.",
    },
    "heart mass, fast stratum": {
        "the_credit": "a KILL in the arithmetic, not a margin: the simulation carries cell "
                      "counts and takes the whole body burden to zero in every fast-stratum "
                      "dog, with or without the primary removed (operations_as_options).",
        "what_that_credit_assumes": "the simulation has ONE body compartment. The heart mass "
                                    "is charged as part of it, on two stated grounds: the right "
                                    "auricle has no barrier (every agent in the kill set reaches "
                                    "it by blood), and a mass ten logs in size clears in this "
                                    "stratum, which bounds a heart mass from above. NOT "
                                    "site-resolved; said so here.",
        "the_drain_on_day_0": "CHARGED: 0 deaths in 21 (hsa_net_survival.DECOMPRESSION_CLASS), "
                              "which enters through a Beta posterior at about 3% (median 1/23 is the "
                              "figure that module stores), not at zero.",
        "net": "about 3% in place of 15.1% where the mass clears; the resection returns at day "
               "90-120 only if a mass is still there.",
    },
}


BRAIN_VERDICT.update({
    "third_pass_forward": "radiation with the repair-kinase sensitiser, from the papers read: "
                          "p53-LOST clone, median 10 logs and at least 6 in 0.93 of the prior, "
                          "so every occult deposit; p53-INTACT clone, 3.2 logs, still open above "
                          "a few hundred cells. p53 loss is per clone, so a dog carrying both is "
                          "decided by the intact one. Forward track only; the in-hand count is "
                          "unchanged.",
    "still_open": "in hand: a largest brain deposit above a few hundred cells, every growth "
                  "stratum. Forward: the same, for a p53-intact clone only.",
})


# ---------------------------------------------------------------------------------------------
# p53: CAN IT BE CONDITIONED ON? NO. So it is a prior, both ends reported (2027-01-01, 4th pass)
# ---------------------------------------------------------------------------------------------
P53_CONDITIONING = {
    "observable": "NOT for the cell that matters. The removed spleen can be read, but this "
                  "tumour branches (three regions of one tumour differ, Wong 2022), and the "
                  "brain deposit is seeded by one clone nobody sampled. A stratum nothing can "
                  "name in the dog is not a stratum.",
    "so": "NO row is gated on reading p53. The sensitised course is given to every dog, and the "
          "verdict is reported at both ends with a prior between them.",
    "share_of_tumours_carrying_the_loss": "U(0.30, 0.66): 30% of 27 splenic tumours (Wong 2022, "
                                          "PMID 35867969, DOI 10.1371/journal.pone.0264986) and "
                                          "66% of 50 (Wang 2020, PMID 32210430, DOI "
                                          "10.1371/journal.pone.0229728; abstract only, used "
                                          "only as the upper end).",
    "share_of_those_where_every_clone_has_it": "U(0.3, 1.0), CLASS ASSUMPTION for a branched "
                                               "tumour.",
    "functional_loss_counts": "a p53-intact graft with its p53 brake amplified responded like a "
                              "lost one (Chen 2024), so gene status understates the group; not "
                              "added to the prior, direction stated.",
}


def p53_prior(n: int = 200_000, seed: int = 47) -> dict:
    r = np.random.default_rng(seed)
    p = r.uniform(0.30, 0.66, n) * r.uniform(0.3, 1.0, n)
    return {"prior_that_the_brain_deposit_is_p53_lost_median": round(float(np.median(p)), 2),
            "p5_p95": [round(float(q), 2) for q in np.quantile(p, [0.05, 0.95])],
            "verdict_if_lost": "forward: CLOSED, every occult deposit",
            "verdict_if_intact": "forward: OPEN above a few hundred to a few thousand cells",
            "what_this_is": "uncertainty about ONE unobservable property of the deposit. Reported "
                            "as the weight on each end, never as a closure."}


P53_INTACT_SEARCH = {
    "by_construction": "the repair-kinase block earns 1.0 to 1.2 here, so depth must come from "
                       "a mechanism that does not read p53.",
    "candidates": {
        "demethylase inhibitor": "1.0 to 1.4; its three responding lines include p53-intact "
                                 "and p53-lost ones, so not p53-dependent (class knowledge of "
                                 "those lines, not stated in the paper).",
        "both sensitisers together": "different steps (chromatin opening vs the repair "
                                     "kinase). Combined factor swept between the larger of the "
                                     "two and their product. CLASS ASSUMPTION.",
        "macrophage activator": "does not read p53 or what a T cell reads. Closes the row if "
                                "36% to 97% of its body kill arrives; reach prior Beta(1, 3).",
        "vaccine": "does not read p53; only for a deposit a T cell can read, and only deep "
                   "enough in the slow stratum at low phi.",
        "senolytic after radiation": "ZERO extra depth: a cell radiation has arrested is "
                                     "already counted dead in a colony assay, so killing it "
                                     "again adds nothing to the logs.",
        "arginine depletion": "a slowing; zero depth (ARGININE).",
        "more radiation": "capped at 3.75 logs by the brain (radiation_fractionation_ceiling).",
    },
    "verdict": "REACHABLE BUT NOT DEEP ENOUGH. Every p53-independent lever reaches the deposit; "
               "none, alone or stacked, reaches six logs across its prior.",
}


def p53_intact_depth(n: int = 200_000, seed: int = 53) -> dict:
    lq = BP.linear_quadratic()
    a, b = lq["alpha_per_Gy"], lq["beta_per_Gy2"]
    r = np.random.default_rng(seed)
    f = r.uniform(0.3, 1.0, n)
    k, d = r.uniform(1.0, 1.2, n), r.uniform(1.0, 1.4, n)
    mix = r.uniform(0.0, 1.0, n)
    both = np.maximum(k, d) + mix * (k * d - np.maximum(k, d))
    out = {}
    for name, s in (("demethylase inhibitor", d), ("both sensitisers", both)):
        se = 1 + f * (s - 1)
        logs = 5 * (a * se * 6.0 + b * se ** 2 * 36.0) / np.log(10)
        out[name] = {"logs_median": round(float(np.median(logs)), 2),
                     "p95": round(float(np.quantile(logs, 0.95)), 2),
                     "share_of_prior_reaching_6_logs": round(float((logs >= 6.0).mean()), 3),
                     "largest_deposit_closed_median_cells": {
                         nm: int(np.median(10 ** logs * np.exp(-g_ * RT_DAY)))
                         for nm, g_ in (("slow", 0.0287), ("band", 0.0505), ("fast", 0.102))}}
    return out


# ---------------------------------------------------------------------------------------------
# HARM OF THE SENSITISED COURSE, CHARGED TO THE ORGAN INJURED
# ---------------------------------------------------------------------------------------------
SENSITISED_HARM = {
    "brain": "late injury WAS charged for plain radiation (wbrt_harm, 3.5% at 30 Gy in 5) and "
             "was NOT raised for the sensitiser: the third pass set the brain factor to exactly "
             "1.0 on one mouse experiment. Corrected: brain factor U(1.0, 1.2), CLASS ASSUMPTION "
             "(the experiment found no difference at 15 months, so the mass is near 1, but a "
             "small group bounds it weakly). The factor multiplies the dose the brain feels.",
    "gut and mouth lining": "the organ the paper shows injured (14% weight loss with the mouth "
                            "in the field). CLASS AT THE MAXIMUM TOLERATED DOSE, Beta on 1 of 6 "
                            "by the 3+3 rule, one course. Labelled a class assumption; not swept "
                            "flat.",
    "anaesthesia": "five episodes, per fraction.",
}


def sensitised_harm(n: int = 200_000, seed: int = 59) -> dict:
    from scipy.stats import norm
    from .hsa_net_survival import (HEALTHY_DOG_ANAESTHETIC_RISK as LO,
                                   SICK_DOG_ANAESTHETIC_RISK as HI)
    r = np.random.default_rng(seed)
    an = WBRT_LATE_INJURY_ANCHOR
    z0 = norm.ppf(r.beta(an["events"] + 0.5, an["dogs"] - an["events"] + 0.5, n))
    slope = r.uniform(0.5, 2.0, n)
    sb = r.uniform(1.0, 1.2, n)
    d = 6.0 * sb
    brain = norm.cdf(z0 - slope * np.log2(an["bed2"] / (5 * d * (1 + d / 2.0))))
    plain = norm.cdf(z0 - slope * np.log2(an["bed2"] / 120.0))
    gut = r.beta(2.0, 6.0, n)                        # CLASS ASSUMPTION: class at MTD, 1 of 6
    anaes = 1 - (1 - np.exp(r.uniform(np.log(LO), np.log(HI), n))) ** 5

    def row(x):
        return {"median": round(float(np.median(x)), 3), "p95": round(float(np.quantile(x, .95)), 3),
                "share_of_prior_inside_the_gate": round(float((x < H.BUDGET).mean()), 3)}
    return {"brain (late injury), sensitised": row(brain),
            "brain (late injury), plain radiation": row(plain),
            "gut and mouth lining (class at MTD)": row(gut),
            "anaesthesia": row(anaes),
            "every_organ_inside_the_gate": round(float(((brain < H.BUDGET) & (gut < H.BUDGET)).mean()), 3)}


BRAIN_VERDICT.update({
    "fourth_pass": "p53 cannot be read in the cell that seeds the brain, so it is a prior, not "
                   "a stratum: weight on 'lost' median 0.30 (0.14 to 0.54). Forward verdict "
                   "CLOSED if lost, OPEN if intact; no row waits on reading it. p53-intact "
                   "search: reachable, not deep enough (both sensitisers stacked, median 3.8 "
                   "logs, six logs in 0.01 of the prior). Sensitised course: late brain injury "
                   "6.9% (was charged at the plain 3.5%), gut and mouth at class MTD 0.23, all "
                   "organs inside the gate in 0.73 of the prior.",
})


# ---------------------------------------------------------------------------------------------
# EVERY OPEN ROW AS A COMPUTED VERDICT OVER ITS JOINT PRIOR (2027-01-01)
# Wes: "Did you forget the computational aspect again". The open rows had been reported one
# unknown at a time, or as forward work. Here every bounded unknown a row rests on is drawn
# TOGETHER, the row is scored as "cells at zero inside a course every organ survives", the
# dominant unknown is named, and the row is also read with every prior at its bad end at once.
# Shares below are ROBUSTNESS over inputs (never a share of dogs) EXCEPT deposit size, which is
# between-dog variation and is therefore also reported as the size each draw closes up to.
# ---------------------------------------------------------------------------------------------
def _limit_v(g, gref, phi, r, visible, m, v, logs, weeks=72.0, rt_day=RT_DAY):
    """_deposit_limit for arrays (same piecewise arithmetic; a test holds the two equal)."""
    sc = (gref / g) ** (1 - phi)
    act_end, vac0 = weeks * 7.0, 30.0
    vac_end = 30.0 + H.RECOMMENDED.vaccine_years * 365
    ts = sorted({0.0, vac0, rt_day, act_end, vac_end})
    ln, best = np.zeros_like(g), np.zeros_like(g)
    for t0, t1 in zip(ts[:-1], ts[1:]):
        if t0 == rt_day:
            ln = ln - logs * np.log(10)
            best = np.minimum(best, ln)
        k = r * m * g * sc * (t0 < act_end) + visible * v * g * sc * (vac0 <= t0 < vac_end)
        ln = ln + (g - k) * (t1 - t0)
        best = np.minimum(best, ln)
    return np.minimum(np.exp(-best), 1e30)


OPEN_ROW_PRIORS = {
    "largest deposit at the operation": "DEPOSIT_PRIOR (rho U(0.67,1.5), 1-10 deposits), kept to "
                                        "the occult range; BETWEEN-DOG variation.",
    "radiation depth": "N(2.86, 0.17) logs at 30 Gy in 5 (hsa_brain_prophylaxis, 5-95% 2.57-3.14).",
    "phi": "PHI_DERIVED, T-cell exponent.",
    "activator reach into brain": "Beta(1, 3); never had an entry, mass near zero.",
    "activator and vaccine strength": "the line's own draws (H.draw), not medians.",
    "p53 lost in the deposit's clone": "Bernoulli on p53_prior (median weight 0.30).",
    "sensitiser enhancement": "lost U(1.9, 3.0); intact U(1.0, 1.2); second sensitiser U(1.0, 1.4) "
                              "stacked between the larger and the product; share of the effect "
                              "reached at brain concentration U(0.3, 1.0).",
    "late brain injury": "probit on the 12-of-83 anchor, slope U(0.5, 2.0); sensitised brain "
                         "factor U(1.0, 1.2).",
    "gut and mouth, marrow": "CLASS AT MTD, Beta on 1 of 6, one charge per sensitiser, each to "
                             "its own organ.",
    "anaesthesia": "five episodes, log-uniform between the healthy and sick dog rates.",
}


def open_rows_joint(n: int = 200_000, seed: int = 61) -> dict:
    from scipy.stats import norm
    from .hsa_net_survival import (HEALTHY_DOG_ANAESTHETIC_RISK as LO,
                                   SICK_DOG_ANAESTHETIC_RISK as HI)
    r = np.random.default_rng(seed)
    base = S._patient(H.draw(n, seed), seed + 7)
    g_all, lo, hi = base["g"], *S.BOUNDARIES[72]
    gref = float(np.median(g_all))
    m, v = base["m0"], base["vaccine"]
    # --- the unknowns, drawn together
    rho, cnt = r.uniform(0.67, 1.5, n), np.exp(r.uniform(0, np.log(10), n))
    n0 = (1 - r.uniform(0, 1, n) ** (1 / cnt)) ** (-rho)
    occult = n0 <= OCCULT_CEILING_CELLS
    rt = r.normal(2.86, 0.17, n)
    phi, reach = phi_prior(n, seed + 1), r.beta(1.0, 3.0, n)
    lost = r.uniform(0, 1, n) < r.uniform(0.30, 0.66, n) * r.uniform(0.3, 1.0, n)
    f = r.uniform(0.3, 1.0, n)
    s_k = np.where(lost, r.uniform(1.9, 3.0, n), r.uniform(1.0, 1.2, n))
    s_d = r.uniform(1.0, 1.4, n)
    both = np.maximum(s_k, s_d) + r.uniform(0, 1, n) * (s_k * s_d - np.maximum(s_k, s_d))
    lq = BP.linear_quadratic()
    a, b = lq["alpha_per_Gy"], lq["beta_per_Gy2"]

    def logs(s):
        se = 1 + f * (s - 1)
        return rt / 2.86 * 5 * (a * se * 6.0 + b * se ** 2 * 36.0) / np.log(10)
    an = WBRT_LATE_INJURY_ANCHOR
    z0 = norm.ppf(r.beta(an["events"] + 0.5, an["dogs"] - an["events"] + 0.5, n))
    slope, sb = r.uniform(0.5, 2.0, n), r.uniform(1.0, 1.2, n)
    late_plain = norm.cdf(z0 - slope * np.log2(an["bed2"] / 120.0))
    d = 6.0 * sb
    late_sens = norm.cdf(z0 - slope * np.log2(an["bed2"] / (5 * d * (1 + d / 2.0))))
    gut, marrow = r.beta(2.0, 6.0, n), r.beta(2.0, 6.0, n)
    anaes = 1 - (1 - np.exp(r.uniform(np.log(LO), np.log(HI), n))) ** 5
    B = H.BUDGET
    tracks = {
        "in hand: whole-brain radiation": (rt, (late_plain < B) & (anaes < B)),
        "forward: radiation + repair-kinase inhibitor": (
            logs(s_k), (late_sens < B) & (gut < B) & (anaes < B)),
        "forward: radiation + both sensitisers": (
            logs(both), (late_sens < B) & (gut < B) & (marrow < B) & (anaes < B)),
    }
    unknowns = {"largest deposit": np.log(n0), "radiation depth": rt, "phi": phi,
                "activator reach into brain": reach, "activator strength": m,
                "p53 lost": lost.astype(float), "sensitiser enhancement": s_k,
                "share of the effect at brain concentration": f,
                "gut and mouth charge": gut, "late brain injury": late_sens}
    out = {"priors": OPEN_ROW_PRIORS, "brain": {}}
    for sname, smask in (("slow", g_all < lo), ("band", (g_all >= lo) & (g_all < hi)),
                         ("fast", g_all >= hi)):
        for vis in (1, 0):
            row = {}
            sel = smask & occult
            for tname, (lg, ok) in tracks.items():
                lim = _limit_v(g_all, gref, phi, reach, vis, m, v, lg)
                depth, closed = lim >= n0, (lim >= n0) & ok
                c = closed[sel]
                dom = {}
                for uname, u in unknowns.items():
                    us = u[sel]
                    if np.ptp(us) == 0:
                        continue
                    hi_half = us > np.median(us) if uname != "p53 lost" else us > 0.5
                    if hi_half.all() or (~hi_half).all():
                        continue
                    dom[uname] = round(float(abs(c[hi_half].mean() - c[~hi_half].mean())), 3)
                top = sorted(dom, key=dom.get, reverse=True)[:2]
                whole = _limit_v(g_all, gref, phi, reach, vis, m, v, lg) >= OCCULT_CEILING_CELLS
                row[tname] = {
                    "share_of_joint_prior_at_zero_inside_a_survivable_course": round(float(c.mean()), 3),
                    "of_which_depth_alone": round(float(depth[sel].mean()), 3),
                    "survivable_alone": round(float(ok[sel].mean()), 3),
                    "share_where_EVERY_occult_deposit_closes_and_survivable":
                        round(float((whole & ok)[sel].mean()), 3),
                    "dominant_unknown": top[0], "second": top[1],
                    "swing_of_the_dominant_unknown": dom[top[0]],
                }
                if tname.startswith("forward"):
                    for nm, pm in (("if_p53_lost", lost), ("if_p53_intact", ~lost)):
                        row[tname][nm] = round(float(closed[sel & pm].mean()), 3)
            out["brain"][f"{sname} / {'readable by a T cell' if vis else 'unreadable (routes 4, 14)'}"] = row
    # --- every prior at its unfavourable end AT ONCE
    gm = {"slow": 0.0287, "band": 0.0505, "fast": 0.102}
    worst = {}
    for sname, gs in gm.items():
        ph = 1.0 if gs < gref else 0.0               # the end of phi that is bad for THIS stratum
        one = lambda x: np.array([x], float)         # noqa: E731
        se = 1 + 0.3 * (1.0 - 1)                     # intact clone, weakest enhancement: no gain
        lg = (2.86 - 1.645 * 0.17) * 5 * (a * se * 6 + b * se ** 2 * 36) / np.log(10) / 2.86
        lim = float(_limit_v(one(gs), gref, one(ph), one(0.0), 0, one(float(np.quantile(m, .05))),
                             one(float(np.quantile(v, .05))), one(lg))[0])
        worst[sname] = {"closes_a_largest_deposit_up_to_cells": int(lim),
                        "against_the_bound": int(OCCULT_CEILING_CELLS),
                        "verdict": "OPEN", "logs_short": round(float(np.log10(1e6 / lim)), 2)}
    out["brain_at_the_unfavourable_end_of_every_prior_at_once"] = {
        "the_end_taken": "largest deposit at the scan limit, unreadable by a T cell, p53 intact, "
                         "enhancement 1.0, radiation at its 5th centile, activator reach 0, harm "
                         "at its 95th centile (inside the gate for radiation alone)",
        **worst}
    # --- the corner no real combination closes, with its computation
    best_lg, best_ok = tracks["forward: radiation + both sensitisers"]
    corner = {}
    for sname, smask in (("slow", g_all < lo), ("band", (g_all >= lo) & (g_all < hi)),
                         ("fast", g_all >= hi)):
        sel = smask & occult & ~lost
        lim0 = _limit_v(g_all, gref, phi, np.zeros(n), 0, m, v, best_lg)[sel]
        lim_r = _limit_v(g_all, gref, phi, reach, 0, m, v, best_lg)[sel]
        corner[sname] = {
            "deposit_size_above_which_it_is_open_at_reach_0_median_cells": int(np.median(lim0)),
            "p5_p95_cells": [int(q) for q in np.quantile(lim0, [0.05, 0.95])],
            "share_of_joint_prior_inside_the_corner":
                round(float((lim_r < n0[sel]).mean() * (~lost)[smask & occult].mean()), 4),
            "activator_reach_that_would_empty_it_median": round(float(np.median(
                reach[sel][lim_r >= OCCULT_CEILING_CELLS])) if (lim_r >= OCCULT_CEILING_CELLS).any()
                else float("nan"), 2),
        }
    out["the_corner_no_real_combination_closes"] = {
        "what_it_is": "a brain deposit whose clone kept p53, that a T cell cannot read, larger "
                      "than the size below, in a dog where too little of the macrophage "
                      "activator's kill arrives in brain.",
        "why_nothing_closes_it": "radiation is capped at 3.75 logs by the brain; both sensitisers "
                                 "stacked give a p53-intact clone 3.8 logs at the median; nothing "
                                 "else in the catalogue both reaches it and removes cells.",
        "kind": "REACHABLE BUT NOT DEEP ENOUGH",
        **corner}
    return out


def body_rows_joint(table: np.ndarray | None = None, n: int = 200_000, seed: int = 23) -> dict:
    """The slow and middle growth strata at body sites: course length, scaling and the share of
    the harm that is the activator's own, drawn together. Survivable by construction: the course
    is capped where the activator's own harm meets the gate (150 weeks / attributable share)."""
    from scipy.interpolate import RegularGridInterpolator
    table = grid() if table is None else table
    r = np.random.default_rng(seed)
    f = r.uniform(0.17, 1.0, n)
    weeks = r.uniform(36.0, np.minimum(280.0, 150.0 / f))
    phi = phi_prior(n, seed + 1)
    out = {}
    for k, name in enumerate(("slow", "band", "fast")):
        c = RegularGridInterpolator((WEEKS, PHIS), table[:, :, k])(np.c_[weeks, phi]) >= 0.995
        sw = {u: round(float(abs(c[x > np.median(x)].mean() - c[x <= np.median(x)].mean())), 3)
              for u, x in (("phi", phi), ("course length", weeks))}
        out[name] = {
            "share_of_joint_prior_where_every_dog_of_the_stratum_reaches_zero": round(float(c.mean()), 3),
            "dominant_unknown": max(sw, key=sw.get), "swings": sw,
            "at_the_unfavourable_end_of_both_at_once__36_weeks_phi_1":
                round(float(table[0, -1, k]), 3),
            "at_the_recorded_point__72_weeks_phi_1": round(float(table[WEEKS.index(72), -1, k]), 3),
        }
    return out


# =============================================================================================
# PER-AGENT DIVISION COUPLING, WIRED (2027-01-01, P43). THE CORRECTION IS APPLIED, NOT NAMED.
# ---------------------------------------------------------------------------------------------
# scaling() charged ONE phi to both immune kills. hsa_mechanism_pairing.FACULTY_REQUIRED lists
# "a_cycling_cell" for the three cytotoxics and for NO immune agent, so one exponent across both
# contradicts this line's own faculty record. The correction happens to run IN FAVOUR of the
# programme, which is not a reason to hold it: holding a favourable correction because it flatters
# is the same defect as holding an unfavourable one because it does not. It is applied here and
# labelled as a correction to a BOUND, not reported as progress in the medicine.
#
# THE RANGE AND ITS SOURCE. phi_prior(cell=...) is uniform(0, 0.5) + uniform(0, 0.5) for a T cell
# and uniform(0, 0.5) + uniform(0, 0.25) for a macrophage: supports [0, 1.0] and [0, 0.75],
# medians 0.500 and 0.374. Derived from a supply exponent and a recognition exponent (PHI_DERIVED),
# graded DERIVED, not measured. The activator is the MACROPHAGE agent; the vaccine's T-cell arm and
# the checkpoint antibody are the T-CELL agents.
# =============================================================================================
PHI_SUPPORT = {"macrophage": (0.0, 0.75), "t_cell": (0.0, 1.0)}
PHI_MEDIAN = {"macrophage": 0.374, "t_cell": 0.500}


def scaling_per_agent(n: int = 8000, seed: int = 41, weeks=(72, 91, 111)) -> dict:
    """scaling() with a separate coupling for the macrophage kill and the T-cell kill.

    Reported at BOTH ENDS of the derived support and at its medians, with the old single-exponent
    phi = 1 reading kept as the labelled worst case.
    """
    pc, g, masks = _setup(n, seed)
    gref = float(np.median(g))
    readings = {
        "unfavourable end of the derived support (0.75, 1.0)": (0.75, 1.0),
        "derived medians (0.374, 0.500)": (PHI_MEDIAN["macrophage"], PHI_MEDIAN["t_cell"]),
        "favourable end of the derived support (0.0, 0.0)": (0.0, 0.0),
        "SUPERSEDED single exponent phi = 1 (1.0, 1.0)": (1.0, 1.0),
    }
    out = {}
    for w in weeks:
        s = dataclasses.replace(H.RECOMMENDED, activator_weeks=w)
        out[w] = {}
        for label, (pm, pt) in readings.items():
            sc = ((gref / g) ** (1 - pm), (gref / g) ** (1 - pt))
            out[w][label] = _run(pc, masks, seed, s, immune_scale=sc)
    return out


def the_corrected_reading(n: int = 8000, seed: int = 41) -> dict:
    """What course length the corrected reading needs, and what the single exponent cost."""
    t = scaling_per_agent(n=n, seed=seed, weeks=(72, 91, 111))
    worst = "unfavourable end of the derived support (0.75, 1.0)"
    old = "SUPERSEDED single exponent phi = 1 (1.0, 1.0)"
    return {
        "what_was_wrong": "one division-coupling exponent charged to both immune kills, against "
                          "hsa_mechanism_pairing.FACULTY_REQUIRED, which requires a cycling cell of "
                          "the three cytotoxics and of no immune agent.",
        "the_range_and_its_source": {"support": PHI_SUPPORT, "medians": PHI_MEDIAN,
                                     "source": "PHI_DERIVED: a supply exponent and a recognition "
                                               "exponent. Graded DERIVED, not measured.",
                                     "which_agent_is_which": "the activator is the macrophage "
                                                             "agent; the vaccine's T-cell arm and "
                                                             "the checkpoint antibody are the "
                                                             "T-cell agents."},
        "by_course_length": t,
        "the_worst_case_is_now_inside_the_support": (
            "the labelled worst case is the UNFAVOURABLE END of the derived support, (0.75, 1.0), "
            "not phi = 1 for both. phi = 1 for the macrophage kill is OUTSIDE its support, so the "
            "old reading was not a corner of the prior but a point the prior excludes."),
        "rows_the_coupling_decides": ("slow stratum at every body site",
                                      "band stratum at courses of 72 weeks or less"),
        "rows_it_does_not_decide": ("fast stratum at any body site",
                                    "a T-cell-INVISIBLE brain deposit (routes 4 and 14): there is "
                                    "no T-cell kill to couple",
                                    "any row carried by radiation or by an operation, neither of "
                                    "which is an immune kill"),
        "labelled_as_a_correction_to_a_bound": True,
    }


# =============================================================================================
# THE MISSING SHAPE, BUILT (2027-01-01, P48). A POPULATION-AVERAGE EFFECT APPLIED TO EVERY DOG
# CANNOT PRODUCE A PLATEAU, WHATEVER ITS VALUE
# ---------------------------------------------------------------------------------------------
# P47 found that the vaccine trial's three endpoints disagree, which means the benefit is
# tail-concentrated rather than proportional. The model could not hold that shape. THE GAP IS NOT A
# MISSING OUTCOME STATE -- route 3 already exists as birth-and-death extinction (too_small_to_regrow,
# simulate(birth_rate=)) and tumour_died_out already IS a cure fraction. THE GAP IS THE PRIOR'S SHAPE:
# p["vaccine"] ~ U(0.42, 0.58) is a narrow band about the POPULATION MEAN, so every dog receives
# almost the same modest effect, and a distribution with no mass above growth can produce no tail at
# any value. A PLATEAU IS A MIXTURE, NOT A MEAN.
#
# THE TRIAL SAYS THE EFFECT IS NOT UNIFORM, in its own results (Engbersen 2025, PMID 41009669):
# every dog seroconverted but "there was considerable inter-individual variability in antibody
# titers", the median barely moved while 44% passed one year, and the authors record NO correlation
# between titre and outcome in this or two earlier studies. So responder status is real and NOT
# OBSERVABLE from the assay -- which under the standing rule makes it a PRIOR, never a stratum.
#
# THE CONSTRUCTION, with no invented central figure. The mean is held at the centre of the recorded
# prior, 0.50, so nothing is tuned: only its SHAPE changes. A share s of dogs respond at r and the
# rest at (mean - s*r)/(1 - s), floored at zero. s ~ U(0.10, 0.60) and r is swept from the recorded
# top (0.58) up past growth (1.0), which is the only region where P45's inequality can be met.
# =============================================================================================
VACCINE_MEAN_HELD_AT = 0.50          # centre of the recorded U(0.42, 0.58); NOT tuned


def vaccine_mixture(n: int, responder_share: float, responder_effect: float,
                    mean: float = VACCINE_MEAN_HELD_AT, seed: int = 11) -> np.ndarray:
    """A responder/non-responder mixture with the SAME MEAN as the recorded uniform prior."""
    s, r = float(responder_share), float(responder_effect)
    rest = (mean - s * r) / (1.0 - s)
    out = np.where(np.random.default_rng(seed).random(n) < s, r, max(rest, 0.0))
    return out.astype(float)


def the_plateau_shape(n: int = 8000, seed: int = 41) -> dict:
    """Does a tail-shaped vaccine effect change any row's VERDICT, or only its robustness?"""
    pc, g, masks = _setup(n, seed)
    base = _run(pc, masks, seed)
    rows = {}
    for s in (0.10, 0.25, 0.44, 0.60):
        for r in (0.58, 0.80, 1.00, 1.30, 1.60):
            if (VACCINE_MEAN_HELD_AT - s * r) / (1.0 - s) < 0.0:
                continue            # the mixture would need a negative non-responder effect
            p = {k: v.copy() for k, v in pc.items()}
            p["vaccine"] = vaccine_mixture(len(g), s, r, seed=seed + 3)
            rows[f"responders {s:.0%} at {r:.2f} of growth"] = _run(pc=p, masks=masks, seed=seed)
    return {
        "the_recorded_uniform": base,
        "by_mixture": rows,
        "the_mean_is_held": VACCINE_MEAN_HELD_AT,
        "nothing_is_tuned": "only the SHAPE of the prior changes; its mean is the centre of the "
                            "recorded U(0.42, 0.58).",
    }


# ---------------------------------------------------------------------------
# P90(2). THE GATING CENSUS, AND THE APPARENT INCONSISTENCY IT FOUND IS NOT ONE.
# ---------------------------------------------------------------------------
THE_GATING_CENSUS = {

    "relayed": (
        "The histiocyte line: AN ADJUNCT HAS NO KILL OF ITS OWN, SO IT INHERITS THE GATING OF "
        "WHATEVER IT MULTIPLIES. Their radiation is flagged as requiring a dividing cell and every "
        "adjunct they had scored multiplies radiation, so against a resting cell any enhancement at "
        "any selectivity yields zero. Their census: of fifteen agents reaching brain tissue, eight "
        "can kill a non-dividing cell, and 92% of that killing is a single agent at 11.5 times "
        "everything else combined. They asked for the same census here BEFORE any multiplier is "
        "credited, which is the right order and is why P90 is not reported without it."
    ),
    "*** WHAT THE CENSUS RETURNS: THIS LINE CARRIES THE GATE AS A SWEPT PARAMETER, NOT A FLAG ***": (
        "phi IS the division-gating parameter and it has been in the arithmetic all along: "
        "k = r*m*g*sc with sc = (gref/g)**(1-phi), so phi = 1 makes the rate PROPORTIONAL TO GROWTH "
        "(fully division-coupled) and phi = 0 makes it r*m*gref, A FIXED PER-DAY RATE that removes a "
        "non-dividing cell. It is swept, not assumed, and this line's own entry already names the "
        "open case: 'a kill by RECOGNITION of a non-cycling cell at a fixed per-day rate (phi = 0), "
        "which no refusal on this row touches.' SO THE ANSWER IS NOT A COUNT OF AGENTS. It is a "
        "function, and the function is steep: the deposit cleared runs 1.48e13 cells at phi = 0 to "
        "4.33e3 at phi = 1, NINE AND A HALF ORDERS OF MAGNITUDE. That is the largest single "
        "sensitivity on this row and it is larger than the delivery term the row is open on."
    ),
    "*** AND THE CENSUS THEN FOUND WHAT LOOKED LIKE A CONTRADICTION IN MY OWN MODEL ***": (
        "Radiation contributes a CONSTANT factor of 10**2.86 = 724x at EVERY value of phi -- "
        "1.482e13/2.045e10 = 725, 5.060e7/6.985e4 = 724, 4329/5.976 = 724. So the kill arithmetic "
        "treats radiation as division-INDEPENDENT in its depth, while P63(3)'s selectivity premise "
        "is explicitly that A NEURON DOES NOT REPLICATE. One layer appeared to gate radiation and "
        "the other not to, with a factor of 724 sitting across the difference."
    ),
    "*** IT IS NOT A CONTRADICTION, AND THE RESOLUTION IS IN THE CURRENCY RATHER THAN IN EITHER LAYER ***": (
        "alpha and beta come from a CLONOGENIC assay (Maeda 2016, PMID 27257868), and clonogenic "
        "survival is DEFINED as the ability to form a colony, which is the ability to REGROW. This "
        "line's bar is the disease removed as a failure mode. A quiescent tumour cell carrying "
        "lethal damage cannot regrow the deposit, because it dies at the division it would have to "
        "attempt in order to regrow it; and a tumour cell that never divides again cannot regrow the "
        "deposit either. SO A CLONOGENIC LOG-KILL IS ALREADY IN THE CURRENCY OF REGROWTH AND IS "
        "CORRECTLY APPLIED WITHOUT AN INSTANTANEOUS CYCLING DISCOUNT. *** THE SAME FACT THEREFORE "
        "PRODUCES PROTECTION IN NORMAL BRAIN AND FULL CREDIT IN TUMOUR: the neuron never divides so "
        "it never cashes in its damage, and the tumour cell must divide or it is not a tumour. Both "
        "layers are right and they are right for the same reason. *** I WAS ONE STEP FROM REPORTING "
        "THIS AS A DEFECT, and what caught it was asking what the unit MEANS rather than comparing "
        "two layers that use it -- the cheaper check and the one to run first."
    ),
    "so_their_refusal_does_not_transfer_here_and_the_reason_is_stated": (
        "Their adjuncts yield zero against a resting cell because their radiation figure is gated on "
        "division. A radiation sensitiser on THIS line multiplies a clonogenic log-kill, so its gain "
        "is in the same regrowth currency and is NOT phi-gated either. RULE 15 IN THE DIRECTION "
        "NOBODY USUALLY CHECKS: a refusal does not transfer across lines any more freely than a "
        "figure does. Worth their checking whether their own radiation anchor is clonogenic, because "
        "if it is, their eight-of-fifteen census is measuring the wrong thing too."
    ),
    "what_is_genuinely_owed_and_is_not_claimed_here": (
        "NONE of this makes phi settled. It remains swept over its whole range, it remains the "
        "steepest term on the row, and the favourable end (phi = 0) is an ASSUMPTION about an immune "
        "mechanism rather than a measurement. What the census establishes is only that the RADIATION "
        "term is correctly ungated and that a sensitiser on it inherits no gate. The immune terms "
        "are still phi-gated and a sensitiser acting on THEM does inherit that gate in full."
    ),
}


def the_gating_census(n: int = 0) -> dict:
    """P90(2): what share of this row's kill sits behind the division gate.

    Computed by running _deposit_limit across phi and with radiation removed, so the
    figures move if the arithmetic does.
    """
    base = dict(g=0.0505, gref=0.0912, r=0.6, visible=1.0, m=1.0, v=0.5,
                wbrt_logs=2.86, weeks=72)
    no_rt = dict(base, wbrt_logs=0.0)
    by_phi, rt_factor = {}, {}
    for phi in (0.0, 0.25, 0.5, 0.75, 1.0):
        with_rt = _deposit_limit(phi=phi, **base)
        without = _deposit_limit(phi=phi, **no_rt)
        by_phi[f"phi={phi:.2f}"] = float(f"{with_rt:.4g}")
        rt_factor[f"phi={phi:.2f}"] = round(with_rt / without, 1)
    out = dict(THE_GATING_CENSUS)
    out["computed"] = {
        "deposit_cleared_by_phi": by_phi,
        "radiation_factor_by_phi": rt_factor,
        "radiation_factor_is_constant_across_phi": (
            max(rt_factor.values()) - min(rt_factor.values()) < 1.0),
        "orders_of_magnitude_phi_spans": round(
            np.log10(by_phi["phi=0.00"] / by_phi["phi=1.00"]), 2),
        "phi_is_swept_not_fixed": True,
        "radiation_anchor_is_clonogenic": True,
    }
    out["verdict"] = ("the radiation term is CORRECTLY ungated because its anchor is clonogenic, "
                     "which is already the currency of regrowth; the immune terms remain phi-gated")
    return out
