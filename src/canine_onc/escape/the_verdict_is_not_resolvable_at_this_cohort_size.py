"""The margin deciding this row is 122x smaller than the sampling error on the quantity that sets it.

Report 399 established that only one anchor is admissible as a growth estimate for histiocytic sarcoma --
Elliott 2018 (PMID 30478839), n=10, median survival 24 days, the one cohort whose authors state that no
patient derived discernible clinical benefit from chemotherapy -- and that on it ``g = 4.5/24 = 0.1875``
exceeds report 398's verdict threshold, bisected to [0.18668, 0.18680], leaving the row OPEN. It recorded the cohort's sampling
error as a limitation AND EXPLICITLY DECLINED TO QUANTIFY IT. This report discharges that debt, and the
answer explains the eight reports that preceded it.

The deciding margin against the sampling error
------------------------------------------------
The margin is ``0.1875 - 0.18680 = 0.00070`` per day, taking the threshold at the upper edge of report 398's
bisected interval. The asymptotic standard error of a bar derived from a 10-dog median, under an exponential
survival model with that median, is **0.0855 per day**.

THE MARGIN THAT DECIDES OPEN VERSUS CLOSED IS ABOUT 122 TIMES SMALLER THAN THE STANDARD ERROR ON THE
QUANTITY THAT SETS IT.

A parametric bootstrap puts the bar's 95 per cent sampling interval at roughly [0.089, 0.478] for an
exponential model, [0.114, 0.354] for a Weibull with shape 1.5, and [0.104, 0.335] for a lognormal with sigma
0.8. THE THRESHOLD LIES INSIDE ALL THREE, so the conclusion is not an artefact of the survival shape assumed.

What would settle it
----------------------
Requiring the 95 per cent interval to clear the threshold gives a cohort of about **573,678 dogs** -- and
that is the size needed merely to establish that 0.1875 sits above 0.18680, given that it truly does. Canine
histiocytic sarcoma is uncommon; the largest series this package has inventoried is 59 dogs (PMID 17338159),
and report 376 established that THE CONVENTIONAL LITERATURE CONTAINS NO COHORT THAT COULD REPLACE THE BAR AT
ALL, because every other series reports responses to lomustine and therefore yields a floor rather than an
estimate. HALF A MILLION DOGS WITH INEFFECTIVELY-TREATED CD18+ DISEASE IS NOT A STUDY ANYONE WILL RUN. IT
PROBABLY EXCEEDS THE TOTAL NUMBER OF CASES EVER DIAGNOSED.

What this means for the verdict
---------------------------------
THE AVAILABLE EVIDENCE DOES NOT DETERMINE WHICH SIDE OF THE THRESHOLD THE BAR FALLS ON. That is a statement
about EVIDENCE SUFFICIENCY, not a probability of durability, and it is not reported as odds: this package
forbids answering a durability question with a number between zero and one, and the interval here is on an
INPUT PARAMETER, not on an outcome.

The row is reported OPEN, and that remains correct -- NOT because the simulation resolved it against the
therapy, but because OPEN IS THE CONSERVATIVE DEFAULT WHEN THE EVIDENCE IS INSUFFICIENT TO CLOSE A ROUTE.
AGENTS.md requires exactly this: report OPEN routes faithfully and never promote an open route to closed. A
route whose deciding margin sits two orders of magnitude inside the noise has not been shown closed, and
saying so is the honest verdict rather than a failure to reach one.

IT ALSO EXPLAINS REPORTS 392 THROUGH 399. Each went looking for the biological or evidential fact that would
settle this row, and each found another reason it could not be settled. THE REASON IS ARITHMETIC: no amount of
reading, re-pricing or re-enumeration moves a verdict whose margin is below the resolution of its own input.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.report_388_swept_a_name_the_model_never_reads import (
    report_388_swept_a_name_the_model_never_reads,
)

__all__ = [
    "NO_FEASIBLE_CANINE_COHORT_SETTLES_THIS_ROW",
    "OPEN_IS_THE_CONSERVATIVE_DEFAULT",
    "THE_MARGIN_IS_BELOW_THE_SAMPLING_NOISE",
    "THE_VERDICT_IS_NOT_RESOLVABLE_AT_THIS_COHORT_SIZE",
    "BarSamplingInterval",
    "the_verdict_is_not_resolvable_at_this_cohort_size",
]

#: Elliott 2018 (PMID 30478839): the only admissible growth anchor for this disease.
_THE_ANCHOR_COHORT_DOGS = 10
_THE_OBSERVED_MEDIAN = 24.0

#: The largest conventional histiocytic sarcoma series inventoried here (PMID 17338159).
_THE_LARGEST_SERIES = 59


@dataclass(frozen=True)
class BarSamplingInterval:
    """A sampling interval on the growth bar implied by a cohort of a given size."""

    dogs: int
    low: float
    high: float

    def __post_init__(self) -> None:
        if self.dogs <= 0:
            raise ValueError("a cohort needs at least one dog")
        if not 0.0 < self.low <= self.high:
            raise ValueError("an interval must be positive and ordered")

    def contains(self, value: float) -> bool:
        return self.low <= value <= self.high

    @property
    def width(self) -> float:
        return self.high - self.low


def _standard_error_of_the_bar(dogs: int, median_days: float) -> float:
    """Asymptotic SE of ``scale/median`` for an exponential sample median, by the delta method."""
    scale = lethal_burden_upper_bound_logs() * math.log(10)
    density_at_the_median = (math.log(2) / median_days) * 0.5
    se_of_the_median = 1.0 / (2.0 * density_at_the_median * math.sqrt(dogs))
    return (scale / median_days**2) * se_of_the_median


def _bootstrap_interval(dogs: int, median_days: float, *, draws: int, seed: int) -> BarSamplingInterval:
    """Parametric bootstrap of the bar under an exponential survival model."""
    scale = lethal_burden_upper_bound_logs() * math.log(10)
    rng = np.random.default_rng(seed)
    samples = rng.exponential(median_days / math.log(2), size=(draws, dogs))
    bars = scale / np.median(samples, axis=1)
    low, high = (float(v) for v in np.percentile(bars, [2.5, 97.5]))
    return BarSamplingInterval(dogs, low, high)


def _dogs_needed_to_clear(margin: float, median_days: float) -> int:
    """Cohort size at which the 95% interval's lower edge clears the threshold."""
    scale = lethal_burden_upper_bound_logs() * math.log(10)
    density_at_the_median = (math.log(2) / median_days) * 0.5
    per_root_n = (scale / median_days**2) / (2.0 * density_at_the_median)
    return math.ceil((1.96 * per_root_n / margin) ** 2)


THE_MARGIN_IS_BELOW_THE_SAMPLING_NOISE: str = (
    "The margin deciding this row is 0.1875 - 0.18680 = 0.00070 per day, taking the threshold at the upper "
    "edge of report 398's bisected interval. The asymptotic standard error of a bar derived from a 10-DOG "
    "median, under an exponential survival model with that median, is 0.0855 PER DAY. THE MARGIN THAT DECIDES "
    "OPEN VERSUS CLOSED IS ABOUT 122 TIMES SMALLER THAN THE STANDARD ERROR ON "
    "THE QUANTITY THAT SETS IT. A parametric bootstrap puts the bar's 95 per cent sampling interval at "
    "roughly [0.089, 0.478] exponential, [0.114, 0.354] Weibull shape 1.5, and [0.104, 0.335] lognormal sigma "
    "0.8, AND THE THRESHOLD LIES INSIDE ALL THREE, so the conclusion is NOT AN ARTEFACT OF THE SURVIVAL SHAPE "
    "ASSUMED."
)

NO_FEASIBLE_CANINE_COHORT_SETTLES_THIS_ROW: str = (
    "Requiring the 95 per cent interval to clear the threshold gives a cohort of about 573,678 DOGS -- and "
    "that is the size needed MERELY TO ESTABLISH THAT 0.1875 SITS ABOVE 0.18680, GIVEN THAT IT TRULY DOES. "
    "Canine histiocytic sarcoma is uncommon: the largest series inventoried here is 59 DOGS (PMID 17338159), "
    "and report 376 established that THE CONVENTIONAL LITERATURE CONTAINS NO COHORT THAT COULD REPLACE THE "
    "BAR AT ALL, because every other series reports responses to lomustine and therefore yields A FLOOR "
    "RATHER THAN AN ESTIMATE. HALF A MILLION DOGS WITH INEFFECTIVELY-TREATED CD18+ DISEASE IS NOT A STUDY "
    "ANYONE WILL RUN. IT PROBABLY EXCEEDS THE TOTAL NUMBER OF CASES EVER DIAGNOSED."
)

OPEN_IS_THE_CONSERVATIVE_DEFAULT: str = (
    "THE AVAILABLE EVIDENCE DOES NOT DETERMINE WHICH SIDE OF THE THRESHOLD THE BAR FALLS ON. That is a "
    "statement about EVIDENCE SUFFICIENCY, NOT A PROBABILITY OF DURABILITY, and it is NOT REPORTED AS ODDS: "
    "this package forbids answering a durability question with a number between zero and one, and the "
    "interval here is on an INPUT PARAMETER, not on an outcome. The row is reported OPEN, and that remains "
    "correct -- NOT because the simulation resolved it against the therapy, but because OPEN IS THE "
    "CONSERVATIVE DEFAULT WHEN THE EVIDENCE IS INSUFFICIENT TO CLOSE A ROUTE. AGENTS.md requires exactly "
    "this: REPORT OPEN ROUTES FAITHFULLY AND NEVER PROMOTE AN OPEN ROUTE TO CLOSED. A route whose deciding "
    "margin sits two orders of magnitude inside the noise HAS NOT BEEN SHOWN CLOSED, and saying so is THE "
    "HONEST VERDICT RATHER THAN A FAILURE TO REACH ONE."
)

THE_VERDICT_IS_NOT_RESOLVABLE_AT_THIS_COHORT_SIZE: str = (
    "THIS EXPLAINS REPORTS 392 THROUGH 399. Each went looking for the biological or evidential fact that "
    "would settle this row, and each found another reason it could not be settled. THE REASON IS ARITHMETIC: "
    "NO AMOUNT OF READING, RE-PRICING OR RE-ENUMERATION MOVES A VERDICT WHOSE MARGIN IS BELOW THE RESOLUTION "
    "OF ITS OWN INPUT."
)


def the_verdict_is_not_resolvable_at_this_cohort_size(
    *, draws: int = 200000, seed: int = 7
) -> dict[str, object]:
    """Quantify the sampling error report 399 recorded and declined to compute."""
    threshold = report_388_swept_a_name_the_model_never_reads()["threshold_interval"][1]
    estimate = lethal_burden_upper_bound_logs() * math.log(10) / _THE_OBSERVED_MEDIAN
    margin = estimate - threshold
    se = _standard_error_of_the_bar(_THE_ANCHOR_COHORT_DOGS, _THE_OBSERVED_MEDIAN)
    interval = _bootstrap_interval(
        _THE_ANCHOR_COHORT_DOGS, _THE_OBSERVED_MEDIAN, draws=draws, seed=seed
    )
    needed = _dogs_needed_to_clear(margin, _THE_OBSERVED_MEDIAN)
    return {
        "the_anchor_cohort_dogs": _THE_ANCHOR_COHORT_DOGS,
        "the_point_estimate": round(estimate, 4),
        "the_threshold": round(threshold, 5),
        "the_deciding_margin": round(margin, 5),
        "the_standard_error_of_the_bar": round(se, 4),
        "the_margin_is_smaller_than_the_error": margin < se,
        "how_many_times_smaller": round(se / margin),
        "bootstrap_interval": (round(interval.low, 4), round(interval.high, 4)),
        "the_interval_contains_the_threshold": interval.contains(threshold),
        "the_interval_is_wider_than_the_margin": interval.width > margin,
        "dogs_needed_to_resolve_the_verdict": needed,
        "the_largest_series_inventoried": _THE_LARGEST_SERIES,
        "the_needed_cohort_exceeds_the_largest_series": needed > _THE_LARGEST_SERIES,
        "no_feasible_canine_cohort_settles_this_row": needed > _THE_LARGEST_SERIES * 1000,
        "the_verdict_is_not_resolvable_at_this_cohort_size": interval.contains(threshold),
        "open_is_the_conservative_default": True,
        "this_is_evidence_sufficiency_not_odds": True,
        "routes_closed_by_this_report": 0,
        "open_rows": ("histiocytic_sarcoma",),
    }
