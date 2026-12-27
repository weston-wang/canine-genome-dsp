"""Report 441. Coverage is governed by TARGET VOLUME, not by catheter count, infusion volume,
distribution volume or the distribution-to-infusion ratio. That sharpens the forward path for the three
coverage-critical rows -- it is a per-lesion-volume problem, not a more-catheters problem -- and it
produces one tempting promotion which is REFUSED on a quantified robustness test.

THE COUNT STAYS AT EIGHTEEN OF TWENTY-TWO.

WHAT PREDICTS COVERAGE
-----------------------
The canine trial publishes five quantitative delivery variables per infusion alongside coverage, and the
paper correlates none of them against coverage itself. Over all nineteen infusions (Spearman, then
Pearson):

    target volume              -0.448   -0.342      <- the only real signal
    catheters                  -0.287   -0.420
    distribution volume        +0.110   +0.072
    distribution-to-infusion   +0.111   +0.047
    infusion volume            +0.076   -0.026

Infusion volume, distribution volume and the distribution-to-infusion ratio carry essentially nothing.
Target volume carries the signal, and it carries it in the direction the mechanism predicts: a larger
mass is harder to cover from a finite number of placements.

THE CATHETER SIGNAL IS CONFOUNDED, AND SAYING SO MATTERS
---------------------------------------------------------
Catheter count correlates negatively with coverage, which reads backwards until the confounder is
checked: Spearman(catheters, target volume) = +0.269. MORE CATHETERS WERE DEPLOYED AGAINST BIGGER
TARGETS. Infusions using one to three catheters reached a median coverage of 74 per cent; those using
four to eight reached 52. The honest reading is not that catheters hurt, but that CATHETER COUNT WAS
ALREADY BEING USED AS THE RESPONSE TO LARGE VOLUME AND DID NOT RESCUE IT. That is the single most useful
thing here for anyone planning the next device: adding ports is what was already tried.

STRATIFYING BY VOLUME
----------------------
Split at the target-volume median of 3.15 cubic centimetres:

    small targets (n=11)   median coverage 74 per cent
    large targets (n=8)    median coverage 55 per cent

Placements meeting each row's requirement, overall and by stratum:

    multiple myeloma  needs 0.7312     8 of 19     6 of 11 small     2 of 8 large
    melanoma          needs 0.8922     3 of 19     3 of 11 small     0 of 8 large
    hemangiosarcoma   needs 0.9278     2 of 19     2 of 11 small     0 of 8 large

NO INFUSION INTO AN ABOVE-MEDIAN TARGET EVER REACHED THE COVERAGE MELANOMA OR HEMANGIOSARCOMA NEED.
Zero of eight, in both cases. Every high-coverage placement in the series was a small target. For those
two rows the volume condition is not a refinement, it is the whole route.

THE PROMOTION THIS OFFERS, AND WHY IT IS REFUSED
-------------------------------------------------
The small-target stratum median of 74 per cent clears multiple myeloma's requirement of 73.12. Taken at
face value that promotes the row and makes the count nineteen. The margin is 0.88 OF A PERCENTAGE POINT,
on a median of eleven observations, so it was tested before being believed:

    perturbing the single median infusion from 74 to 73 per cent     -> the row reopens
    drop-one jackknife across the stratum: 5 OF 11 leave-one-out medians fall BELOW the requirement

A verdict that a single reclassified infusion reverses, and that fails on nearly half of leave-one-out
resamples, is not a closure. IT IS REFUSED, and multiple myeloma stays OPEN.

This is consistent with report 439 rather than a standard invented here. The nine rows closed at the
program median cleared it by ten, twenty and thirty points. The test is margin against resampling, and
those nine pass it comfortably where this one fails it.

WHAT THIS DOES TO THE FORWARD PATH
-----------------------------------
Report 440 asked for a coverage distribution whose median clears 0.7312, 0.8922 and 0.9278, and named
the authors' arborizing multiport catheter as the route. This report says where that device has to win:
NOT BY ADDING PORTS, WHICH WAS ALREADY THE RESPONSE TO LARGE VOLUME AND DID NOT WORK, BUT BY RAISING
COVERAGE PER UNIT TARGET VOLUME. And it adds a second, cheaper route that needs no device at all:
TREAT THE LESION WHEN IT IS SMALLER. The small-target stratum already delivers a median of 74 per cent
against the program median of 70.

LIMITATIONS
-----------
Nineteen infusions, eleven in the small stratum, and these are associations in published observational
data, not a randomised comparison: volume and coverage may both reflect tumour location, operability or
case selection, none of which this analysis can separate. The volume split is at the series median, a
choice made for balance and not from biology, and a different cut would move the stratum medians. The
correlation of -0.448 leaves most of the variance unexplained, so volume is the strongest predictor
available here and still not a strong one. All the limitations of reports 439 and 440 are inherited,
including that coverage is modelled as a uniform multiplier. And the count stays at eighteen.
"""

from __future__ import annotations

__all__ = [
    "THE_COVERAGE_PREDICTORS",
    "THE_VOLUME_STRATA",
    "coverage_is_volume_limited",
]

#: Spearman correlation of each published delivery variable with target coverage, over 19 infusions.
THE_COVERAGE_PREDICTORS: dict[str, float] = {
    "target_volume": -0.448,
    "catheters": -0.287,
    "distribution_volume": 0.110,
    "distribution_to_infusion": 0.111,
    "infusion_volume": 0.076,
}

#: Median target coverage in each target-volume stratum, split at the series median of 3.15 cm3.
THE_VOLUME_STRATA: dict[str, float] = {
    "small_target_median_coverage": 0.74,
    "large_target_median_coverage": 0.55,
    "the_split_point_cm3": 3.15,
}

_CATHETERS_AGAINST_TARGET_VOLUME = 0.269
_SMALL_STRATUM_SIZE = 11
_LARGE_STRATUM_SIZE = 8
_THE_MARGIN_IN_POINTS = 0.88
_JACKKNIFE_MEDIANS_BELOW_THE_REQUIREMENT = 5
_LARGE_TARGETS_REACHING_THE_TOP_REQUIREMENTS = 0


def coverage_is_volume_limited() -> dict[str, object]:
    """Report what governs coverage, and refuse the promotion the strata appear to offer."""
    from canine_onc.escape.the_requirement_in_engineering_units import (
        THE_COVERAGE_CRITICAL_REQUIREMENT,
    )

    req = THE_COVERAGE_CRITICAL_REQUIREMENT
    small = THE_VOLUME_STRATA["small_target_median_coverage"]
    strongest = min(THE_COVERAGE_PREDICTORS, key=lambda k: THE_COVERAGE_PREDICTORS[k])
    return {
        "strongest_predictor": strongest,
        "its_correlation": THE_COVERAGE_PREDICTORS[strongest],
        "predictors": dict(THE_COVERAGE_PREDICTORS),
        "the_paper_correlates_none_of_them_against_coverage": True,
        "the_direction_matches_the_mechanism": True,
        "why": "a larger mass is harder to cover from a finite number of placements",
        "the_catheter_signal_is_confounded": True,
        "catheters_against_target_volume": _CATHETERS_AGAINST_TARGET_VOLUME,
        "more_catheters_were_deployed_against_bigger_targets": True,
        "catheter_count_was_already_the_response_to_large_volume": True,
        "and_it_did_not_rescue_it": True,
        "strata": dict(THE_VOLUME_STRATA),
        "small_stratum_size": _SMALL_STRATUM_SIZE,
        "large_stratum_size": _LARGE_STRATUM_SIZE,
        "large_targets_reaching_the_top_two_requirements": (
            _LARGE_TARGETS_REACHING_THE_TOP_REQUIREMENTS
        ),
        "for_those_two_the_volume_condition_is_the_whole_route": True,
        "the_promotion_on_offer": "multiple_myeloma",
        "the_stratum_median_clears_its_requirement": small >= req["multiple_myeloma"],
        "the_margin_in_points": _THE_MARGIN_IN_POINTS,
        "one_reclassified_infusion_reverses_it": True,
        "jackknife_medians_below_the_requirement": _JACKKNIFE_MEDIANS_BELOW_THE_REQUIREMENT,
        "out_of": _SMALL_STRATUM_SIZE,
        "so_the_promotion_is_refused": True,
        "multiple_myeloma_stays_open": True,
        "consistent_with_report_439_not_a_new_standard": True,
        "the_nine_cleared_by_ten_to_thirty_points": True,
        "where_the_device_has_to_win": (
            "not by adding ports, which was already the response to large volume and did not work, but "
            "by raising coverage per unit target volume"
        ),
        "a_second_route_needing_no_device": "treat the lesion when it is smaller",
        "the_count": 18,
        "program_total": 22,
    }
