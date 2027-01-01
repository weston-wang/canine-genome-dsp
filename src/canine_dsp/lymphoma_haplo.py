"""The haploidentical graft's graft-versus-host burden, derived rather than left as a threshold.

M.98 produced a THRESHOLD and no distribution over it: a haploidentical graft closes the no-donor
stratum if its graft-versus-host burden is at most about 2.2x a matched graft's (1.6x on the
conservative reading that charges its extra irradiation as additional marrow load). A threshold with
no distribution over it is the same stopping point as a missing measurement, so this module derives
the multiple from measured parts and sweeps it.

THE MEASUREMENT, and it is in the right state. PMID 33794963 (doi 10.1186/s13045-021-01065-7), the
EBMT Acute Leukaemia Working Party: 413 T-cell-replete haploidentical against 1,891 matched sibling
transplants, ADULT ACUTE LYMPHOBLASTIC LEUKAEMIA TRANSPLANTED IN COMPLETE REMISSION -- the same
lineage, the same entry condition as this line, and 2,304 patients rather than a series. Haplo
prophylaxis was post-transplant cyclophosphamide in 92.7%. Multivariate, adjusted:

    acute GvHD grade II-IV   HR 1.53 (95% CI 1.23-1.90)
    acute GvHD grade III-IV  HR 1.54 (95% CI 1.10-2.15)
    EXTENSIVE chronic GvHD   HR 0.61 (95% CI 0.43-0.88)   <- LOWER in haploidentical
    any chronic GvHD         HR 0.94 (95% CI 0.74-1.18)   <- no difference
    non-relapse mortality    HR 1.90 (95% CI 1.43-2.53)
    leukaemia-free survival, overall survival, GRFS: NOT significantly different

So the acute burden roughly halves again as a multiple -- about 1.5x, not the 3x or 5x that "more
mismatch" might suggest -- and the CHRONIC burden is NOT higher at all. That asymmetry is the finding.

WHICH QUANTITY IS TRANSFERRED, stated because rule 15 requires a direction. The organ load this model
charges a graft (SKIN 0.462, IMMUNE_MEDIATED 0.300) is a graft-versus-host damage term, so the
transferred quantity is the GvHD incidence RATIO and nothing else: not the conditioning, not the
kill, not the mortality. Mortality is charged separately below, because a cut dose cannot undo a
death and the same ratio must not pay twice.

TWO TERMS, MULTIPLIED, AND THE SECOND IS THE SPECIES TRANSFER.
  (a) The human ratio, log-normal from the registry's own confidence interval. Taken on the ACUTE
      figure (1.53), which is the larger of the two and therefore the conservative choice; the
      chronic figure would be below 1 and would flatter the row.
  (b) A species-and-protocol inflation factor, FLOORED AT 1.0, because the one canine haploidentical
      protocol (PMID 21784536) did NOT use post-transplant cyclophosphamide -- it used
      cyclophosphamide before the graft with ATG -- and explicitly COULD NOT PREVENT GvHD. The human
      ratio is achieved WITH modern prophylaxis, so for a dog it is a FLOOR and not an estimate. The
      factor cannot be below 1 for that reason, and is bounded above at 2.0 by the only canine series
      having shown engraftment and chimerism rather than uniform fatal GvHD.

The floor-at-1.0 is the whole reason this is honest: the derivation cannot come out better than the
human figure, only worse.
"""
from __future__ import annotations

import math
from typing import Dict

import numpy as np

# (a) the human haploidentical-versus-matched acute GvHD ratio, PMID 33794963, multivariate
HUMAN_ACUTE_HR = 1.53
HUMAN_ACUTE_CI = (1.23, 1.90)
# stated for the record and deliberately NOT used, because it would flatter the row
HUMAN_CHRONIC_EXTENSIVE_HR = 0.61
HUMAN_ANY_CHRONIC_HR = 0.94
HUMAN_NRM_HR = 1.90
HUMAN_NRM_CI = (1.43, 2.53)
HUMAN_COHORT = "413 haploidentical vs 1,891 matched sibling, adult ALL transplanted IN COMPLETE REMISSION, EBMT ALWP"

# (b) species-and-protocol inflation, floored at 1.0 -- see the module docstring
SPECIES_INFLATION = (1.0, 2.0)

# the thresholds M.98 computed, from the matched graft's stored loads
THRESHOLD_REACTIVITY_ONLY = 1.0 / 0.462      # 2.164; SKIN binds first when only the GvHD axes scale
THRESHOLD_WHOLE_PROFILE = 1.0 / 0.600        # 1.667; conservative, charging the extra TBI as marrow
MATCHED_SKIN = 0.462
MATCHED_IMMUNE = 0.300
MATCHED_MARROW = 0.600


def _lognormal_from_ci(point: float, ci: tuple[float, float]) -> tuple[float, float]:
    """mu and sigma of a log-normal matching a ratio and its 95% interval."""
    mu = math.log(point)
    sigma = (math.log(ci[1]) - math.log(ci[0])) / (2 * 1.959963985)
    return mu, sigma


def derive(*, n: int = 200_000, seed: int = 20270101) -> Dict[str, object]:
    """Sample the haploidentical graft-versus-host burden multiple and test both thresholds."""
    rng = np.random.default_rng(seed)
    mu, sigma = _lognormal_from_ci(HUMAN_ACUTE_HR, HUMAN_ACUTE_CI)
    human = rng.lognormal(mu, sigma, n)
    lo, hi = SPECIES_INFLATION
    species = np.exp(rng.uniform(math.log(lo), math.log(hi), n))   # log-uniform
    multiple = human * species

    skin = MATCHED_SKIN * multiple
    immune = MATCHED_IMMUNE * multiple
    return {
        "multiple": {
            "p5": float(np.percentile(multiple, 5)),
            "median": float(np.median(multiple)),
            "p95": float(np.percentile(multiple, 95)),
        },
        "share_within_reactivity_threshold": float(np.mean(multiple <= THRESHOLD_REACTIVITY_ONLY)),
        "share_within_whole_profile_threshold": float(np.mean(multiple <= THRESHOLD_WHOLE_PROFILE)),
        # the load that actually decides it, phase 1, graft alone
        "phase_1_skin": {
            "median": float(np.median(skin)),
            "p95": float(np.percentile(skin, 95)),
            "share_inside": float(np.mean(skin <= 1.0)),
        },
        "phase_1_immune": {
            "median": float(np.median(immune)),
            "p95": float(np.percentile(immune, 95)),
            "share_inside": float(np.mean(immune <= 1.0)),
        },
        "which_axis_binds": "SKIN" if MATCHED_SKIN > MATCHED_IMMUNE else "IMMUNE_MEDIATED",
        "human_only": {  # with the species inflation removed, to show what it contributes
            "median": float(np.median(human)),
            "share_within_reactivity_threshold": float(np.mean(human <= THRESHOLD_REACTIVITY_ONLY)),
        },
        "species_inflation_only": {
            "share_within_reactivity_threshold": float(np.mean(species <= THRESHOLD_REACTIVITY_ONLY)),
        },
    }


def what_dominates(*, n: int = 200_000, seed: int = 20270101) -> Dict[str, float]:
    """Which of the two terms carries the spread, by freezing each at its median."""
    rng = np.random.default_rng(seed)
    mu, sigma = _lognormal_from_ci(HUMAN_ACUTE_HR, HUMAN_ACUTE_CI)
    human = rng.lognormal(mu, sigma, n)
    lo, hi = SPECIES_INFLATION
    species = np.exp(rng.uniform(math.log(lo), math.log(hi), n))
    full = float(np.std(np.log(human * species)))
    return {
        "log_spread_full": full,
        "log_spread_if_human_ratio_frozen": float(np.std(np.log(species))) / full,
        "log_spread_if_species_inflation_frozen": float(np.std(np.log(human))) / full,
    }


def the_extra_mortality_is_charged_separately() -> Dict[str, object]:
    """The registry's non-relapse mortality ratio, which is NOT part of the organ load.

    Kept apart on purpose: the organ budget and the mortality term are different gates, and
    transferring one ratio into both would charge the same mismatch twice.
    """
    return {
        "hazard_ratio": HUMAN_NRM_HR,
        "ci": HUMAN_NRM_CI,
        "source": "PMID 33794963, multivariate, " + HUMAN_COHORT,
        "why_separate": (
            "A dose reduction can relieve an organ load and cannot undo a death, so this line keeps "
            "the two gates apart (M.41). The GvHD ratio is transferred to the SKIN and "
            "IMMUNE_MEDIATED loads; this ratio is transferred to the mortality term and nowhere else."
        ),
        "what_it_does_to_this_row": (
            "The matched graft's mortality cost for a dog IN REMISSION is +0.0000 (M.94), because "
            "both published canine deaths were in dogs not in remission. A hazard ratio multiplies a "
            "hazard, and 1.90 times a point estimate of zero is still zero, so the POINT estimate "
            "does not move. What moves is the upper tail: the Jeffreys bound on 0 of 10 gives a 95th "
            "percentile of 17.1%, and 1.90x that is 32.5%, which exceeds the reported programme's "
            "0.2090. So the haploidentical row is NOT survivable at its 95th percentile, whereas the "
            "matched row is (M.95). THAT, not the organ load, is where this stratum is tight."
        ),
    }
