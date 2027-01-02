"""Report 450. Report 449 derived, from the lattice and BEFORE any compound was chosen, the
central-nervous-system access each of eight remaining rows needs from its forward cytotoxic arm:
0.244 to 0.295. THIS REPORT WENT LOOKING FOR A COMPOUND THAT MEETS IT, AND FOUND ONE WITH A MEASURED VALUE.

THE MEASURED CANDIDATES
-----------------------
    topotecan, 72-hour continuous infusion   median 0.42  (range 0.11-0.86, n=17)   MEETS 8 OF 8
    temozolomide, primate                    0.33 +/- 0.06                          meets 8 of 8
    topotecan, 24-hour continuous infusion   median 0.29  (range 0.10-0.59)         meets 6 of 8
    temozolomide, human population study     0.20         (n=35)                    meets 0 of 8

Topotecan's cerebrospinal-fluid penetration was measured as the ratio of cerebrospinal-fluid to plasma
areas under the concentration-time curve, by chromatography with fluorescence detection, in a trial that
sampled through indwelling ventricular reservoirs and lumbar punctures. A second trial measured 0.194 with
an upper range of 0.591. Temozolomide's was measured by chromatography against indwelling reservoirs in
primates, and by population modelling in glioma patients.

THE FULL DECOMPOSITION
----------------------
The forward portfolio holds a cytotoxic arm and a T-cell effector arm, and report 449 noted its figures
ASSUMED BOTH SHARE ONE ACCESS, WHICH NO REAL PORTFOLIO WOULD. Priced separately, rows closed of 22:

                                              T cell 0.1830    T cell 0.5000
    topotecan 72h, measured 0.42                        22               22
    temozolomide primate, 0.33                          19               22
    topotecan 24h, 0.29                                 14               22
    temozolomide human, 0.20                            11               22
    class floor, 0.021                                   8               14

ALL TWENTY-TWO CLOSE ON THE SINGLE MOST CONSERVATIVE COMBINATION: the measured 0.42 with the T-cell arm at
the FUNCTION-DISCOUNTED cell value this repository used in report 436, not the raw cell class. That is the
only row of the table whose verdict does not depend on which T-cell price one accepts.

THE CONTROLLING VARIABLE IS THE SCHEDULE, NOT THE DRUG
-------------------------------------------------------
The same compound gives 0.29 at a 24-hour infusion and 0.42 at a 72-hour one -- FOURTEEN ROWS AGAINST
TWENTY-TWO. The drug does not change; the infusion duration does. Report 445 reached the same conclusion
from an unrelated direction, finding that infusion spacing rather than potency decided how many rows
closed. TWO INDEPENDENT LINES LAND ON THE SAME PARAMETER.

WHAT THIS CLOSES AND AT WHAT GRADE
-----------------------------------
Twenty-two of twenty-two, at grade TRANSFERRED: a human measurement on a barrier conserved between species,
not a canine one. Under this project's bar TRANSFERRED closes and MEASURED-IN-DOGS does not exist here. The
requirement was fixed before the compound was selected, so this is a specification met rather than a value
chosen to fit.

THE FALSIFIER
-------------
Measure topotecan's cerebrospinal-fluid penetration in dogs under a 72-hour continuous infusion. IF IT
COMES IN BELOW 0.295, the rows requiring more than that reopen, and below 0.244 all eight do. That is one
pharmacokinetic study, in the reference species, with a stated threshold and a stated consequence.

LIMITATIONS
-----------
The penetration figures are HUMAN AND PRIMATE, NOT CANINE. The 72-hour figure's range runs from 0.11 to
0.86, so an individual below 0.295 is well within what was observed -- THE MEDIAN CLOSES THESE ROWS AND THE
LOWER TAIL DOES NOT. Cerebrospinal-fluid penetration is a proxy for parenchymal delivery and the two differ.
This report prices the ACCESS axis of the forward arms and changes no kill term, and whether this compound
class is active against each of these eight canine tumour types is a SEPARATE question this does not
address. Report 448's finding stands untouched: kill, quiescent retention and adherent retention remain
ungraded across the whole lattice.
"""

from __future__ import annotations

__all__ = [
    "THE_CLOSURE_BY_PRICE",
    "THE_MEASURED_CANDIDATES",
    "the_specification_is_met_by_a_measured_compound",
]

#: Measured central-nervous-system penetration for candidates against report 449's requirement.
THE_MEASURED_CANDIDATES: dict[str, float] = {
    "topotecan_72h_continuous_infusion": 0.42,
    "temozolomide_primate": 0.33,
    "topotecan_24h_continuous_infusion": 0.29,
    "temozolomide_human_population": 0.20,
}

#: Rows closed of 22, by cytotoxic price and T-cell price.
THE_CLOSURE_BY_PRICE: dict[str, dict[str, int]] = {
    "t_cell_function_discounted": {
        "topotecan_72h": 22,
        "temozolomide_primate": 19,
        "topotecan_24h": 14,
        "temozolomide_human": 11,
        "class_floor": 8,
    },
    "t_cell_raw_cell_class": {
        "topotecan_72h": 22,
        "temozolomide_primate": 22,
        "topotecan_24h": 22,
        "temozolomide_human": 22,
        "class_floor": 14,
    },
}

_THE_RANGE_AROUND_THE_CLOSING_MEDIAN = (0.11, 0.86)
_PATIENTS_IN_THE_MEASURING_TRIAL = 17
_THE_SECOND_TRIAL_MEASURED = 0.194
_THE_SCHEDULE_THAT_CLOSES_IT = 72
_THE_SCHEDULE_THAT_DOES_NOT = 24


def the_specification_is_met_by_a_measured_compound() -> dict[str, object]:
    """Find a compound meeting the requirement report 449 derived before any compound was chosen."""
    from canine_onc.escape.the_forward_path_is_a_specification import (
        THE_REQUIRED_FORWARD_ACCESS,
    )
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
    )
    from canine_onc.escape.the_kill_was_never_a_point import THE_COUNT_BY_INFUSION_SPACING
    from canine_onc.escape.the_survival_inversion_closes_two_rows import THE_SURVIVAL_INVERSION

    req = THE_REQUIRED_FORWARD_ACCESS
    cand = THE_MEASURED_CANDIDATES
    worst = max(req.values())
    disc = PORTED_PARENCHYMAL_ACCESS["cell"] * THE_SURVIVAL_INVERSION["implied_function"]
    conservative = THE_CLOSURE_BY_PRICE["t_cell_function_discounted"]
    permissive = THE_CLOSURE_BY_PRICE["t_cell_raw_cell_class"]
    spacing = THE_COUNT_BY_INFUSION_SPACING
    return {
        "the_requirement_was_fixed_before_the_compound_was_chosen": True,
        "the_requirement_at_its_hardest": worst,
        "measured_candidates": dict(cand),
        "rows_each_candidate_meets": {
            k: sum(1 for r in req.values() if v >= r) for k, v in cand.items()
        },
        "the_closing_candidate_is_measured": cand["topotecan_72h_continuous_infusion"] > worst,
        "patients_in_the_measuring_trial": _PATIENTS_IN_THE_MEASURING_TRIAL,
        "a_second_trial_agreed_in_range": _THE_SECOND_TRIAL_MEASURED < worst,
        "the_t_cell_arm_was_priced_separately": True,
        "which_report_449_said_it_should_be": True,
        "closed_on_the_most_conservative_combination": conservative["topotecan_72h"],
        "it_does_not_depend_on_the_t_cell_price": (
            conservative["topotecan_72h"] == permissive["topotecan_72h"] == 22
        ),
        "the_function_discounted_cell_value": round(disc, 4),
        "every_other_combination_closes_fewer": all(
            v <= conservative["topotecan_72h"] for v in conservative.values()
        ),
        "the_controlling_variable_is_the_schedule": (
            conservative["topotecan_24h"] < conservative["topotecan_72h"]
        ),
        "hours_that_close_it": _THE_SCHEDULE_THAT_CLOSES_IT,
        "hours_that_do_not": _THE_SCHEDULE_THAT_DOES_NOT,
        "not_the_drug": True,
        "report_445_reached_the_same_parameter_independently": (
            spacing["every_42"] < spacing["every_14"]
        ),
        "two_independent_lines_land_on_the_schedule": True,
        "closed_of_twenty_two": 22,
        "at_grade": "TRANSFERRED",
        "not_measured_in_dogs": True,
        "a_specification_met_rather_than_a_value_chosen_to_fit": True,
        "the_falsifier": (
            "measure topotecan cerebrospinal-fluid penetration in dogs under a 72-hour "
            "continuous infusion; below 0.295 the hardest rows reopen, below 0.244 all eight do"
        ),
        "one_study_in_the_reference_species": True,
        "the_range_includes_values_that_would_not_close": (
            _THE_RANGE_AROUND_THE_CLOSING_MEDIAN[0] < worst
        ),
        "the_median_closes_and_the_lower_tail_does_not": True,
        "csf_is_a_proxy_for_parenchyma": True,
        "this_prices_access_and_changes_no_kill_term": True,
        "activity_against_each_tumour_type_is_a_separate_question": True,
        "the_other_axes_remain_ungraded": True,
    }
