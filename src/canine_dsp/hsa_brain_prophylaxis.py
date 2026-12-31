"""Preventive whole-brain radiation for the brain stratum: assessed for the first time (2026-12-31).

WHY IT WAS MISSING. Every earlier brain-radiotherapy entry on this line is a FOCUSED beam, and each
was rightly left uncredited because routes 4, 8, 12b and 14 at the brain are OCCULT seeding with
nothing to aim at. A whole-brain field needs no target. It was in neither the catalogue nor the
exclusion list, which is how an option goes unassessed with nobody deciding.

EVIDENCE KIND: PERMITTED. A clonogenic survival curve against absorbed dose is the radiation
analogue of concentration against potency, and it is measured in a canine line of THIS tumour:
DEN line, clonogenic SF2 = 0.86 and SF5 = 0.40, among the five most radioresistant of 27 canine
lines (Maeda 2016, PMID 27257868, DOI 10.1371/journal.pone.0156689).
One line, so the fit is a central estimate with a stated spread, not a measurement of the disease.
"""
from __future__ import annotations

import numpy as np

SF2, SF5 = 0.86, 0.40                      # PMID 27257868, Table 1, DEN line


def linear_quadratic() -> dict:
    """Solve -ln SF = alpha*d + beta*d^2 through the two measured points."""
    a = np.array([[2.0, 4.0], [5.0, 25.0]])
    alpha, beta = np.linalg.solve(a, -np.log([SF2, SF5]))
    return {"alpha_per_Gy": float(alpha), "beta_per_Gy2": float(beta),
            "what_it_means": "almost all of the kill is in the quadratic term, so a few large "
                             "fractions kill far more than many small ones at the same total dose"}


#: Whole-brain schemes. Brain late-effect load is compared as biologically effective dose at
#: alpha/beta = 2 Gy; 30 Gy in 10 fractions (75) is the standard human whole-brain course and
#: 120 is carried as the ceiling, a CLASS ASSUMPTION labelled as one.
SCHEMES = {"25 Gy in 10 (the human preventive course)": (10, 2.5),
           "20 Gy in 5": (5, 4.0), "25 Gy in 5": (5, 5.0), "30 Gy in 5": (5, 6.0)}
BRAIN_BED_CEILING = 120.0


def depth_by_scheme(n: int = 100_000, seed: int = 9) -> dict:
    lq = linear_quadratic()
    rng = np.random.default_rng(seed)
    # spread for resting on ONE line: SF2 and SF5 each moved +/-10% of their log, jointly swept
    f2, f5 = rng.uniform(0.9, 1.1, n), rng.uniform(0.9, 1.1, n)
    out = {}
    for name, (nfx, d) in SCHEMES.items():
        central = nfx * (lq["alpha_per_Gy"] * d + lq["beta_per_Gy2"] * d * d) / np.log(10)
        l2, l5 = -np.log(SF2) * f2, -np.log(SF5) * f5
        beta = (l5 / 5 - l2 / 2) / 3.0
        alpha = l2 / 2 - 2 * beta
        logs = nfx * (alpha * d + beta * d * d) / np.log(10)
        bed = nfx * d * (1 + d / 2.0)
        out[name] = {
            "logs_removed_central": round(float(central), 2),
            "logs_removed_5_95": (round(float(np.quantile(logs, .05)), 2),
                                  round(float(np.quantile(logs, .95)), 2)),
            "largest_deposit_taken_to_zero_cells": int(10 ** central),
            "brain_late_effect_dose": round(bed, 1),
            "inside_the_brain_ceiling": bool(bed <= BRAIN_BED_CEILING),
            "anaesthetic_episodes": nfx,
            "extrapolated_beyond_the_measured_5_Gy": bool(d > 5.0),
        }
    return out


THE_VERDICT = {
    "the_stratum_splits_again_by_deposit_size": (
        "a brain deposit of up to a few hundred cells is taken to zero by a five-fraction "
        "whole-brain course inside the brain's tolerance; a larger occult deposit is NOT. An "
        "occult deposit can hold up to about a million cells before a scan sees it, so most of "
        "the occult range stays OPEN -- not deep enough."),
    "why_not_deeper": "this tumour line is radioresistant (SF2 0.86). The human preventive course "
                      "of small fractions removes about one log here and is close to useless.",
    "the_human_outcome_anchor_and_its_direction": (
        "preventive cranial irradiation cut brain metastasis to a relative risk of 0.46 in 987 "
        "patients, with larger doses doing more (Auperin 1999, PMID 10441603, DOI "
        "10.1056/NEJM199908123410703). That tumour is radiosensitive and this one is not, so "
        "0.46 is a CEILING on benefit here. An outcome anchor, never a depth."),
    "the_in_compartment_baseline": (
        "58 dogs with brain metastasis, 53% from this tumour: median survival 3 days, treatment "
        "attempted in a minority with no improved outcome (Okonji 2025, PMID 40454864, DOI "
        "10.1002/vms3.70441). So waiting for the deposit to declare itself is not an option."),
    "harm_to_charge": "five anaesthetic episodes, and late brain injury: delayed radiation "
                      "toxicity was the suspected cause of death in 12 of 83 dogs given 38 Gy in "
                      "five weekly fractions to a brain mass (Brearley 1999, PMID 10499721, DOI "
                      "10.1892/0891-6640(1999)013<0408:hrtobm>2.3.co;2) -- a higher dose than "
                      "any scheme here, so a ceiling.",
    "tier": "exists today as a modality in dogs; untried as prevention in this tumour",
    "status": "PARTNER for the brain stratum. It narrows the open stratum to deposits above a "
              "few hundred cells; it does not close it. Not added to the programme or the count.",
    "what_would_close_the_rest": "a second brain-reaching kill that adds to it. The two brain "
                                 "alkylators each remove under half of growth, which stops a "
                                 "deposit regrowing between fractions but adds no depth.",
}
