"""L4 is NOT a data gap -- it is structurally non-identifiable from what has been published.

Report 053 narrowed lymphoma route L4 to a single surviving candidate, the BH3-mimetic, and
named its adjudicating datum: 18 per-dog venetoclax EC50 values measured in canine B-cell
lymphoma and published only as a mean of ~288 uM with an SD of ~700 (PMID 36433867). The
repository has carried the consequence as a sentence -- "the published summary statistics admit
a sensitive subset of 0-85.5% and cannot adjudicate it" -- without ever computing it.

This module computes it, in the sense ``identifiability`` defines: not "nobody ran the assay"
but "the available observable cannot recover the parameter, however much more of it is
collected". That is a structural result and it is strictly stronger than a data gap, because it
says which experiment is needed and proves the cheaper one will not do.

The construction
----------------
A sensitive subset of size ``k`` out of 18 is feasible iff some non-negative configuration of
18 values reproduces the published moments while placing ``k`` of them at or below a
sensitivity threshold ``t``. Sum-of-squared-deviations can always be INCREASED without bound
(push one value arbitrarily high, which is exactly what an SD 2.4x the mean of a non-negative
variable implies), so feasibility reduces to whether the MINIMUM achievable spread for that
split is still at or below the published one:

    min_SS(k, t) = k*(t - mean)^2 + (18 - k)*(ybar - mean)^2,  ybar = (18*mean - k*t)/(18 - k)

feasible iff ``min_SS(k, t) <= SD^2 * 17`` and ``ybar > t``.

The result
----------
Across the whole pharmacologically relevant threshold range -- from the canine T-cell EC50 of
~0.023 uM up to 10 uM -- the feasible sensitive fraction is **[0.000, 0.833]**, and it is FLAT
in ``t``. The flatness is the informative part: the ambiguity is not about where the
sensitivity line is drawn, it is intrinsic to knowing only two moments of an 18-point
non-negative sample. Zero is always feasible (17 values at 123 uM and one at 3093 uM reproduce
mean 288 and SD 700 exactly, with no sensitive dog at all), and L4 closes only near the top of
the interval. So the published summary is consistent both with a program that closes this route
and with one that cannot.

This also independently reproduces, and slightly tightens, the 0-85.5% figure the repository
has been carrying from another branch: the rigorous bound at achievable concentrations is
15/18 = 0.833, not 0.855.

A second, separate ambiguity is recorded rather than resolved: it is not stated whether the
published 700 is the sample SD or the standard error. Read as an SEM it implies an SD of
700*sqrt(18) ~ 2970 and widens the feasible interval to [0.000, 0.944]. Either reading leaves
the route undecided, so the conclusion does not turn on it -- but the figure cannot be reused
elsewhere without saying which convention was assumed.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

__all__ = [
    "EC50_MEAN_UM",
    "EC50_N_DOGS",
    "EC50_SD_UM",
    "TCELL_EC50_UM",
    "FeasibleSensitiveFraction",
    "feasible_sensitive_fraction",
    "l4_is_structurally_non_identifiable",
    "max_sensitive_count",
    "sd_convention_ambiguity",
]

#: Published summary statistics for canine B-cell lymphoma venetoclax EC50 (PMID 36433867).
EC50_MEAN_UM: float = 288.0
EC50_SD_UM: float = 700.0
EC50_N_DOGS: int = 18

#: The canine T-cell EC50 from the same report, used as the natural sensitivity reference.
TCELL_EC50_UM: float = 0.023


def max_sensitive_count(
    threshold_um: float,
    *,
    mean_um: float = EC50_MEAN_UM,
    sd_um: float = EC50_SD_UM,
    n: int = EC50_N_DOGS,
) -> int:
    """Largest number of the ``n`` dogs that can have EC50 <= ``threshold_um``.

    Maximised over every non-negative configuration reproducing the published moments.
    """
    if threshold_um < 0.0:
        raise ValueError("a concentration threshold may not be negative")
    if threshold_um >= mean_um:
        raise ValueError(
            "threshold must sit below the published mean; above it the question is not about "
            "a sensitive subset at all"
        )
    if n < 2:
        raise ValueError("a sample standard deviation needs at least two observations")
    target_ss = sd_um * sd_um * (n - 1)
    best = 0
    for k in range(n):
        ybar = (n * mean_um - k * threshold_um) / (n - k)
        if ybar <= threshold_um:
            continue
        min_ss = k * (threshold_um - mean_um) ** 2 + (n - k) * (ybar - mean_um) ** 2
        if min_ss <= target_ss:
            best = max(best, k)
    return best


@dataclass(frozen=True)
class FeasibleSensitiveFraction:
    """The interval of sensitive fractions the published moments permit."""

    threshold_um: float
    lo: float
    hi: float
    n: int

    def __post_init__(self) -> None:
        if not 0.0 <= self.lo <= self.hi <= 1.0:
            raise ValueError("a fraction interval must satisfy 0 <= lo <= hi <= 1")

    @property
    def is_identifiable(self) -> bool:
        """Identifiable only if the interval excludes one side of the closure question.

        The route closes at a high sensitive fraction and fails at a low one, so an interval
        spanning both leaves it undecided whatever further summary statistics are published.
        """
        return not (self.lo < 0.5 < self.hi)

    @property
    def width(self) -> float:
        return self.hi - self.lo


def feasible_sensitive_fraction(
    threshold_um: float = TCELL_EC50_UM,
    *,
    sd_um: float = EC50_SD_UM,
) -> FeasibleSensitiveFraction:
    """Lower bound is always zero: no sensitive dog is consistent with the published moments."""
    hi = max_sensitive_count(threshold_um, sd_um=sd_um) / EC50_N_DOGS
    return FeasibleSensitiveFraction(threshold_um=threshold_um, lo=0.0, hi=hi, n=EC50_N_DOGS)


def sd_convention_ambiguity() -> dict:
    """A second ambiguity, recorded rather than resolved: SD or standard error?"""
    as_sd = feasible_sensitive_fraction(TCELL_EC50_UM, sd_um=EC50_SD_UM)
    implied = EC50_SD_UM * math.sqrt(EC50_N_DOGS)
    as_sem = feasible_sensitive_fraction(TCELL_EC50_UM, sd_um=implied)
    return {
        "read_as_sample_sd": {"sd_um": EC50_SD_UM, "interval": (as_sd.lo, as_sd.hi)},
        "read_as_standard_error": {"implied_sd_um": implied, "interval": (as_sem.lo, as_sem.hi)},
        "does_the_conclusion_turn_on_it": False,
        "note": (
            "Both readings leave the route undecided, so the non-identifiability result does not "
            "depend on the convention. The figure must not be reused elsewhere without stating "
            "which was assumed, because the two differ by a factor of sqrt(18) ~ 4.24."
        ),
    }


def l4_is_structurally_non_identifiable() -> dict:
    """The verdict, with the computation behind it."""
    thresholds = (TCELL_EC50_UM, 0.1, 1.0, 10.0)
    by_threshold = {
        f"{t:g} uM": feasible_sensitive_fraction(t) for t in thresholds
    }
    his = {k: v.hi for k, v in by_threshold.items()}
    flat = len({round(h, 6) for h in his.values()}) == 1
    return {
        "question": (
            "Does the canine B-cell lymphoma venetoclax EC50 distribution contain a subset "
            "sensitive enough for a BH3-mimetic to close L4?"
        ),
        "available_observable": (
            f"a mean of {EC50_MEAN_UM:g} uM and an SD of {EC50_SD_UM:g} uM over "
            f"{EC50_N_DOGS} dogs (PMID 36433867) -- two moments, no distribution"
        ),
        "feasible_sensitive_fraction_by_threshold": {
            k: (v.lo, v.hi) for k, v in by_threshold.items()
        },
        "interval_is_flat_in_threshold": flat,
        "why_flatness_matters": (
            "The feasible interval is the same from the T-cell EC50 of 0.023 uM up to 10 uM, so "
            "the ambiguity is not about where the sensitivity line is drawn. It is intrinsic to "
            "knowing only two moments of an 18-point non-negative sample, and no further summary "
            "statistic of the same 18 values will narrow it."
        ),
        "zero_is_always_feasible": (
            "17 values at 123 uM and one at 3093 uM reproduce mean 288 and SD 700 exactly with no "
            "sensitive dog at all. An SD 2.4x the mean of a non-negative quantity forces a heavy "
            "right tail, and a heavy tail is equally consistent with a sensitive majority and "
            "with none."
        ),
        "verdict": "NON-IDENTIFIABLE",
        "what_this_is_not": (
            "It is not a closure and not a refutation. The published data is consistent with a "
            "program that closes L4 AND with one that cannot, which is precisely why the route "
            "stays OPEN rather than moving either way. Choosing the favourable end of the "
            "interval would be choosing, not deriving."
        ),
        "what_it_adds": (
            "It upgrades L4 from 'unmeasured' to 'provably undecidable from what is published', "
            "which is a structural result rather than a data gap. It also names the sufficient "
            "experiment exactly: not a trial, not a new assay, but the release of 18 per-dog EC50 "
            "values that were already measured. Any one of the 18 individual numbers narrows the "
            "interval; all 18 collapse it."
        ),
        "independent_check": (
            "This reproduces and slightly tightens the 0-85.5% figure the repository carried from "
            "another branch: the rigorous bound at achievable concentrations is 15/18 = 0.833."
        ),
    }
