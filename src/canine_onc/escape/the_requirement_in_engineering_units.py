"""Report 440. The three coverage-critical rows have their requirement refined by bisection and then
expressed in the units the engineering is actually measured in: HOW OFTEN A REAL PLACEMENT MET IT. Two,
three and eight of nineteen canine infusions. That is not a closure. It is the requirement stated so
that an engineering programme can be aimed at it, and the precedent for moving it is MEASURED.

THE REFINED REQUIREMENT
------------------------
Report 439 bracketed the three on a ten-per-cent grid. Bisected to four digits:

    hemangiosarcoma   0.9278      melanoma   0.8922      multiple myeloma   0.7312

CROSSED AGAINST THE MEASURED PER-INFUSION DISTRIBUTION
------------------------------------------------------
The canine trial publishes target coverage for each of nineteen infusions, not merely a summary. Of
those nineteen, the number that met each requirement:

    hemangiosarcoma   2 of 19 (11%)   melanoma   3 of 19 (16%)   multiple myeloma   8 of 19 (42%)

For contrast, the nine rows report 439 found robust: the six at a growth bar of 0.030 need 0.60, met in
11 of 19; hepatocellular carcinoma needs 0.50, met in 16; insulinoma and nasal carcinoma need 0.40, met
in NINETEEN OF NINETEEN -- every infusion ever performed in that trial.

A DISCREPANCY, FLAGGED RATHER THAN SMOOTHED
--------------------------------------------
The per-infusion column reproduces the paper's stated median of 70 per cent and its stated range of 40
to 94 exactly, which is the check that the transcription is faithful. It does NOT reproduce one stated
count: the paper says 17 of 19 infusions reached at least 52 per cent, and the column gives 16. The
difference sits exactly at that boundary and cannot be resolved without the underlying figure. It
affects only the hepatocellular row, by one count. It is recorded here rather than rounded away.

THE FORWARD PATH, NAMED, AND WITH A MEASURED PRECEDENT
-------------------------------------------------------
Coverage is an ENGINEERING variable, and this is the evidence for saying so rather than an assertion:

    A PRIOR CANINE SERIES QUANTIFIED CED COVERAGE AT A MEDIAN OF 28 PER CENT. The trial here reached a
    median of 70. That is a forty-two-point shift in the same species, attributable to stated technique
    -- real-time intraoperative imaging, reflux-preventing catheters, and inverse shape-fitting
    treatment planning -- and it is the single strongest reason to treat the remaining gap as
    addressable rather than as a biological ceiling.

Three further specifics, all from the same paper, all buildable rather than speculative:

    1. THE NAMED NEXT DEVICE. "The use of multiport catheters that allow for infusion of large volume
       through a single portal represents one solution for more complete tumor targeting", and the
       authors state they are developing "our own arborizing, multiport CED catheter". A device under
       development by the group that measured the shortfall is a forward path, not a wish.
    2. THROUGHPUT IS NOT THE CONSTRAINT. The last six dogs were infused at up to 20 microlitres per
       minute per catheter with coverage comparable to the slower infusions and without reflux, so
       raising coverage does not require accepting longer procedures.
    3. WHERE THE COVERAGE HAS TO GO. The two longest progression-free survivals occurred in the dogs
       whose distribution volume extended BEYOND the imaging-defined lesion, and the authors conclude
       that catheters should be placed to target non-enhancing tumour specifically. The infiltrative
       margin, not the enhancing core, is what the missing coverage represents.

WHAT WOULD CLOSE THE THREE
---------------------------
A canine series whose coverage distribution has a MEDIAN clearing 0.7312, 0.8922 and 0.9278
respectively. The median has already moved from 0.28 to 0.70 once, by forty-two points, so the
remaining requirement for multiple myeloma is three points past where the technique already is, and for
melanoma and hemangiosarcoma nineteen and twenty-three points past it. Stated that way it is a device
and placement-planning problem with a measured track record, which is the most useful thing this engine
can say about it.

THIS IS NOT A CLOSURE
----------------------
Nothing here promotes a row. The three rows stay OPEN at the measured median, exactly as report 439
left them. What this report adds is that their requirement is now expressed in the same units an
engineering programme reports -- placements meeting a threshold, out of placements attempted -- and
that the units have a measured history of improving.

LIMITATIONS
-----------
The per-infusion counts come from a transcription of one published table that disagrees with that
paper's own text by one count, as recorded above. The requirements inherit every limitation of report
439, above all that coverage is modelled as a uniform multiplier when a real placement misses
particular masses -- which makes these requirements LOWER BOUNDS. Nineteen infusions in seventeen dogs
is a small distribution to read percentiles from, and the top of it is three infusions. Coverage is
measured in canine glioma, not in the rows being closed. A device under development is not a device
that exists, and the forty-two-point precedent came from three techniques used together, not from one.
"""

from __future__ import annotations

__all__ = [
    "THE_COVERAGE_CRITICAL_REQUIREMENT",
    "THE_PLACEMENTS_THAT_MET_IT",
    "the_requirement_in_engineering_units",
]

#: The three coverage-critical requirements, bisected to four digits from report 439's grid.
THE_COVERAGE_CRITICAL_REQUIREMENT: dict[str, float] = {
    "hemangiosarcoma": 0.9278,
    "melanoma": 0.8922,
    "multiple_myeloma": 0.7312,
}

#: Canine infusions, of nineteen performed, whose target coverage met each row's requirement.
THE_PLACEMENTS_THAT_MET_IT: dict[str, int] = {
    "hemangiosarcoma": 2,
    "melanoma": 3,
    "multiple_myeloma": 8,
    "the_six_rows_at_bar_0_030": 11,
    "hepatocellular_carcinoma": 16,
    "insulinoma_and_nasal_carcinoma": 19,
}

#: Target coverage reported for each of the nineteen canine CED infusions, as percentages.
_MEASURED_COVERAGE_PER_INFUSION = (
    94, 76, 84, 72, 55, 52, 46, 40, 43, 66, 70, 86, 74, 93, 85, 92, 58, 52, 55,
)
_THE_PRIOR_CANINE_MEDIAN = 0.28
_THE_STATED_COUNT_AT_FIFTY_TWO = 17
_THE_TRANSCRIBED_COUNT_AT_FIFTY_TWO = 16


def the_requirement_in_engineering_units() -> dict[str, object]:
    """State the three open requirements as placements-meeting-threshold out of placements attempted."""
    from canine_onc.escape.the_count_is_a_function_of_coverage import (
        the_count_is_a_function_of_coverage,
    )

    # Report 439 owns the measured distribution's summary; take it from there, never restate it.
    prior = the_count_is_a_function_of_coverage()
    cov = _MEASURED_COVERAGE_PER_INFUSION
    n = len(cov)
    met = {d: sum(1 for c in cov if c >= v * 100) for d, v in THE_COVERAGE_CRITICAL_REQUIREMENT.items()}
    median_matches = sorted(cov)[n // 2] / 100 == prior["measured_median"]
    range_matches = (min(cov) / 100, max(cov) / 100) == (
        prior["measured_worst"],
        prior["measured_best"],
    )
    shift = prior["measured_median"] - _THE_PRIOR_CANINE_MEDIAN
    return {
        "refined_requirement": dict(THE_COVERAGE_CRITICAL_REQUIREMENT),
        "refined_by_bisection_from_report_439_grid": True,
        "infusions_published_individually": n,
        "placements_that_met_it": met,
        "placements_that_met_it_published": dict(THE_PLACEMENTS_THAT_MET_IT),
        "the_two_robust_rows_met_in_every_infusion": (
            THE_PLACEMENTS_THAT_MET_IT["insulinoma_and_nasal_carcinoma"] == n
        ),
        "transcription_reproduces_the_stated_median": median_matches,
        "transcription_reproduces_the_stated_range": range_matches,
        "but_not_one_stated_count": True,
        "stated_count_at_fifty_two": _THE_STATED_COUNT_AT_FIFTY_TWO,
        "transcribed_count_at_fifty_two": _THE_TRANSCRIBED_COUNT_AT_FIFTY_TWO,
        "it_affects_one_row_by_one_count": True,
        "recorded_rather_than_rounded_away": True,
        "coverage_is_an_engineering_variable": True,
        "prior_canine_median": _THE_PRIOR_CANINE_MEDIAN,
        "current_canine_median": prior["measured_median"],
        "the_measured_shift": round(shift, 4),
        "attributable_to_stated_technique": (
            "real-time intraoperative imaging, reflux-preventing catheters, inverse shape-fitting "
            "treatment planning"
        ),
        "the_named_next_device": "arborizing, multiport CED catheter, stated as under development",
        "a_device_under_development_is_not_a_device_that_exists": True,
        "throughput_is_not_the_constraint": True,
        "where_the_coverage_has_to_go": (
            "the infiltrative non-enhancing margin, not the enhancing core; the two longest "
            "progression-free survivals came from placements reaching beyond the imaging-defined lesion"
        ),
        "what_would_close_the_three": (
            "a canine series whose coverage distribution has a MEDIAN clearing 0.7312, 0.8922 and "
            "0.9278"
        ),
        "points_past_the_current_median": {
            d: round((v - prior["measured_median"]) * 100, 2)
            for d, v in THE_COVERAGE_CRITICAL_REQUIREMENT.items()
        },
        "this_is_not_a_closure": True,
        "the_three_rows_stay_open": True,
        "what_it_adds": (
            "their requirement is now in the units an engineering programme reports, and those units "
            "have a measured history of improving"
        ),
        "the_top_of_the_distribution_is_three_infusions": True,
    }
