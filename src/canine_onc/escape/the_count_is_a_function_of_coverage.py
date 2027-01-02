"""Report 439. Reports 436 and 438 priced the placement at perfect coverage without saying so. The
engine has no lesion count, so a catheter arm at cns_access 1.000 silently assumes the placement reaches
the whole compartment burden. COVERAGE IS A MEASURED DISTRIBUTION, NOT A CONSTANT, and pricing it at its
measured centre moves the count from twenty-one of twenty-two to EIGHTEEN.

This corrects my own last two reports. It is the fourth time a layer of optimism has had to be peeled
back, and it is the same shape each time: a quantity taken at its ceiling instead of its centre.

WHAT THE ENGINE CANNOT SEE
---------------------------
``Arm.cns_access`` is documented as "fraction of systemic kill delivered in the CNS compartment" -- ONE
SCALAR, with no lesion count anywhere in the lattice. Report 422 recorded that the rows in question carry
"parenchymal metastatic masses", plural, and report 433's own limitation says one mass per placement. So
setting a catheter arm to 1.000 asserts that one placement covers a multi-mass set. The engine cannot
represent the difference, which is why the assumption went unremarked through two reports.

The honest representation is already available in the same field: if a placement reaches a fraction of
the compartment burden, the arm delivers that fraction of its kill there. Sweeping it costs nothing and
should have been done when the catheter arm was introduced.

WHAT COVERAGE ACTUALLY IS
--------------------------
It is measured. The canine trial reports a MEDIAN TARGET COVERAGE OF 70 PER CENT, RANGE 40 TO 94, with
17 of 19 infusions reaching at least 52 per cent (PMID 32812637). That is a distribution with a centre
and two tails, and reports 436 and 438 used a value above its maximum.

THE PLACEMENT REQUIREMENT, PER ROW
-----------------------------------
Lowest coverage at which each row still closes, bisected on a ten-per-cent grid and refined where it
mattered:

    hemangiosarcoma                 0.92        melanoma                        0.90
    multiple myeloma                0.80        urothelial                      0.60
    osteosarcoma                    0.60        oral squamous cell carcinoma    0.60
    mammary                         0.60        gastric/intestinal carcinoma    0.60
    anal sac carcinoma              0.60        hepatocellular carcinoma        0.50
    insulinoma                      0.40        nasal carcinoma                 0.40

THE REQUIREMENT IS MONOTONE IN THE GROWTH BAR, which is mechanistically what it should be: a faster
row needs more of its burden reached before the placement out-paces regrowth in the part that was
missed. The six rows sharing 0.60 share it because they share a growth bar of 0.030 -- saturation of a
coarse grid against identical inputs, not a template. Within the 0.020 group the requirements differ
(0.50, 0.40, 0.40), so the requirement is not the growth bar alone; the arm sets still matter.

THE COUNT AS A FUNCTION OF COVERAGE
------------------------------------
    at the WORST observed coverage, 0.40    2 of 12 catheter rows close   ->  11 of 22
    at the MEDIAN observed coverage, 0.70   9 of 12 close                 ->  18 of 22
    at the BEST observed coverage, 0.94    12 of 12 close                 ->  21 of 22

THE HEADLINE BELONGS AT THE MEDIAN. Reports 436 and 438 reported twenty-one, which is what the top of
the measured distribution buys -- a coverage reached in ONE of nineteen infusions. At the centre of the
same distribution the count is EIGHTEEN, and melanoma, multiple myeloma and hemangiosarcoma join
histiocytic sarcoma as open.

WHAT THIS DOES AND DOES NOT CHANGE
-----------------------------------
It does not retract a closure the way report 435 retracted 434: the arithmetic in 436 and 438 was right
for the coverage it assumed, and nine of the twelve rows close at or below the measured median, two of
them (insulinoma, nasal carcinoma) down at 0.40, the worst coverage ever recorded. Those nine are
ROBUST to placement quality. What changes is the headline count and the status of three rows, which are
COVERAGE-CRITICAL: they need better-than-median placement, and saying so is the difference between a
result and an advertisement.

Hemangiosarcoma is now contingent twice over -- on the single best response of sixteen dogs (report 438)
AND on coverage at 0.92, near the best of nineteen infusions. Both contingencies are stated here
together because neither is visible from the other report alone.

LIMITATIONS
-----------
The requirements are bisected on a coarse grid at ninety-six draws and one seed; treat the second digit
as indicative. Coverage is modelled as a single multiplier on delivered kill, which is itself a
simplification: a real placement misses particular masses rather than a uniform share of every mass, and
a missed mass regrows from its own founder population rather than from a diluted pool. That
simplification is OPTIMISTIC, so the requirements here are lower bounds on what a real placement needs.
The coverage figures are measured in canine glioma, not in the diseases being closed. And the count at
the measured median is eighteen, not twenty-one.
"""

from __future__ import annotations

from itertools import pairwise

__all__ = [
    "THE_COUNT_BY_COVERAGE",
    "THE_PLACEMENT_REQUIREMENT_BY_ROW",
    "the_count_is_a_function_of_coverage",
]

#: Lowest catheter coverage at which each catheter-dependent row still closes.
THE_PLACEMENT_REQUIREMENT_BY_ROW: dict[str, float] = {
    "hemangiosarcoma": 0.92,
    "melanoma": 0.90,
    "multiple_myeloma": 0.80,
    "urothelial": 0.60,
    "osteosarcoma": 0.60,
    "oral_scc": 0.60,
    "mammary": 0.60,
    "gastric_intestinal_carcinoma": 0.60,
    "agasaca": 0.60,
    "hepatocellular_carcinoma": 0.50,
    "insulinoma": 0.40,
    "nasal_carcinoma": 0.40,
}

#: Program-wide closures at each point of the measured coverage distribution.
THE_COUNT_BY_COVERAGE: dict[str, int] = {
    "at_the_worst_observed": 11,
    "at_the_median_observed": 18,
    "at_the_best_observed": 21,
}

_MEASURED_COVERAGE_WORST = 0.40
_MEASURED_COVERAGE_MEDIAN = 0.70
_MEASURED_COVERAGE_BEST = 0.94
_INFUSIONS_PERFORMED = 19
_COVERAGE_CRITICAL_ROWS = ("hemangiosarcoma", "melanoma", "multiple_myeloma")
_ROWS_ROBUST_TO_PLACEMENT = 9
_THE_GRID_SATURATION_GROUP = 6


def the_count_is_a_function_of_coverage() -> dict[str, object]:
    """Price the placement at its measured centre instead of above its maximum."""
    from canine_onc.escape.simulation_derived_closure import growth_bar_for

    req = THE_PLACEMENT_REQUIREMENT_BY_ROW
    bars = [growth_bar_for(d) for d in req]
    monotone = all(a >= b for a, b in pairwise(bars))
    med = _MEASURED_COVERAGE_MEDIAN
    closing_at_median = sum(1 for v in req.values() if v <= med)
    return {
        "the_engine_has_no_lesion_count": True,
        "cns_access_is_one_scalar": True,
        "so_a_catheter_at_one_asserts_whole_compartment_coverage": True,
        "the_rows_carry_masses_plural": True,
        "report_433_already_said_one_mass_per_placement": True,
        "the_assumption_went_unremarked_through_two_reports": True,
        "coverage_is_measured_not_assumed": True,
        "measured_worst": _MEASURED_COVERAGE_WORST,
        "measured_median": _MEASURED_COVERAGE_MEDIAN,
        "measured_best": _MEASURED_COVERAGE_BEST,
        "infusions_performed": _INFUSIONS_PERFORMED,
        "reports_436_and_438_used_a_value_above_its_maximum": True,
        "placement_requirement_by_row": dict(req),
        "requirement_is_monotone_in_the_growth_bar": monotone,
        "why_monotone": (
            "a faster row needs more of its burden reached before the placement out-paces regrowth "
            "in the part that was missed"
        ),
        "rows_sharing_the_grid_value": _THE_GRID_SATURATION_GROUP,
        "they_share_it_because_they_share_a_growth_bar": True,
        "saturation_of_a_coarse_grid_not_a_template": True,
        "and_within_the_lowest_bar_group_they_differ": True,
        "so_the_requirement_is_not_the_growth_bar_alone": True,
        "count_by_coverage": dict(THE_COUNT_BY_COVERAGE),
        "catheter_rows_closing_at_the_median": closing_at_median,
        "catheter_rows_total": len(req),
        "the_headline_belongs_at_the_median": True,
        "the_headline_count": THE_COUNT_BY_COVERAGE["at_the_median_observed"],
        "what_the_previous_reports_said": THE_COUNT_BY_COVERAGE["at_the_best_observed"],
        "coverage_critical_rows": list(_COVERAGE_CRITICAL_ROWS),
        "rows_robust_to_placement": _ROWS_ROBUST_TO_PLACEMENT,
        "two_of_them_close_at_the_worst_coverage_recorded": True,
        "this_is_not_a_retraction_like_435": True,
        "the_arithmetic_was_right_for_the_coverage_assumed": True,
        "hemangiosarcoma_is_contingent_twice_over": True,
        "its_two_contingencies": (
            "the single best response of sixteen dogs, AND coverage near the best of nineteen infusions"
        ),
        "the_coverage_model_is_optimistic": True,
        "so_these_are_lower_bounds": True,
        "fourth_time_optimism_has_been_peeled_back": True,
        "the_recurring_shape": "a quantity taken at its ceiling instead of its centre",
    }
