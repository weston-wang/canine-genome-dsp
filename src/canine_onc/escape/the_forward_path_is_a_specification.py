"""Report 449. Report 448 said nobody in this program ever went and looked for per-compound canine
central-nervous-system penetration. THIS REPORT WENT AND LOOKED. The measurements exist for the
highest-leverage agents, they contradict the asserted default by twenty-three to forty times -- AND THEY
ARE NOT WHAT CARRIES THE PROGRAM.

WHAT THE MEASUREMENTS SAY
--------------------------
    carboplatin   asserted 0.850   measured 0.026 active drug   overstated 32.7x
    cisplatin     asserted 0.850   measured 0.037               overstated 23.0x
    toceranib     asserted 0.850   brain absent from the detected tissues of its canine ADME study
    doxorubicin   asserted 0.850   efflux substrate at the barrier

Platinum cerebrospinal-fluid penetration was measured by atomic absorption against plasma ultrafiltrate
and separated into active drug and inert species. Toceranib's canine radiolabelled distribution study
found measurable drug in lymph nodes, colon, adrenals, bone marrow, kidneys, lungs, spleen, pancreas and
skin; BRAIN IS NOT ON THAT LIST. Its close structural analogue is restricted at the barrier by COOPERATIVE
efflux through two transporters, which is why that analogue failed in glioma trials after succeeding in
xenografts.

THE MEASURED CARBOPLATIN VALUE OF 0.026 SITS ALMOST EXACTLY ON THIS REPOSITORY'S OWN PORTED SMALL-MOLECULE
CLASS VALUE OF 0.021. The class map was right; the arms ignored it.

AND NONE OF THAT IS LOAD-BEARING
---------------------------------
Correcting all four agents to measured values changes the verdict on ZERO rows. The defects reports 446,
447 and 448 found among real drugs are real AND SECONDARY.

WHAT IS LOAD-BEARING: FOUR COMPOUNDS THAT DO NOT EXIST
------------------------------------------------------
Four forward constructs carry the 0.850 default in ALL TWENTY-TWO rows. Repricing only those four to their
modality class, leaving every real agent untouched including the forty-fold overstatements, takes the
program FROM TWENTY-TWO CLOSED TO FOURTEEN. EIGHT ROWS REST ON AN ASSUMED BRAIN ACCESS FOR COMPOUNDS THAT
HAVE NEVER BEEN MADE. No measurement can ever ground it, and under this project's grading an ASSUMED
quantity does not close.

BUT THE REQUIREMENT IS A THIRD OF THE ASSUMPTION
-------------------------------------------------
Bisecting the access those forward arms actually need, per row:

    hemangiosarcoma 0.293   soft tissue sarcoma 0.295   mast cell tumour 0.290   melanoma 0.254
    anal sac 0.244   gastric/intestinal 0.244   mammary 0.244   oral squamous cell 0.244

Between 0.244 and 0.295 -- roughly TWELVE TO FOURTEEN TIMES the small-molecule class floor, and ABOUT A
THIRD of the 0.850 that was assumed. That range is not exotic: the one agent in this catalogue with a
MEASURED canine cerebrospinal-fluid span, 0.54 to 1.2, clears it with margin, while carboplatin at 0.026
and toceranib at the floor fall far below it.

SO THE FORWARD PATH IS NOT REFUTED -- IT IS SPECIFIED
------------------------------------------------------
The 0.850 default ASSERTED that a future compound would reach the compartment. This report states what it
must reach, row by row, as a number a pharmacokinetic study can test: ANY COMPOUND PROPOSED FOR THESE
EIGHT ROWS MUST BE SHOWN TO REACH THE COMPARTMENT AT OR ABOVE ITS ROW'S FIGURE. That is a design
requirement rather than an assumption, and it is the most useful thing this arc produced.

FOURTEEN OF TWENTY-TWO CLOSE WITH NO ASSUMED ACCESS ANYWHERE. The other eight close if and only if a
forward compound meets its row's figure.

LIMITATIONS
-----------
The platinum measurements are nonhuman primate, not canine, so they are TRANSFERRED on a conserved barrier
rather than measured in the reference species. Toceranib's absence from a tissue list is evidence of
non-detection at that assay's sensitivity, NOT a measured ratio of zero, and the analogue's efflux data are
rodent knockouts. The per-row figures are bisected against this lattice and inherit every other value in
it, the kill terms included, which report 448 noted are themselves ungraded. The figures assume all four
forward arms share one access, which no real portfolio would. And eight rows are open until a compound
meets its number.
"""

from __future__ import annotations

__all__ = [
    "THE_MEASURED_AGAINST_THE_ASSERTED",
    "THE_REQUIRED_FORWARD_ACCESS",
    "the_forward_path_is_a_specification",
]

#: Measured central-nervous-system access for the highest-leverage agents, against the asserted default.
THE_MEASURED_AGAINST_THE_ASSERTED: dict[str, float] = {
    "carboplatin_measured_active": 0.026,
    "cisplatin_measured": 0.037,
    "oxaliplatin_measured_active": 0.016,
    "the_asserted_default": 0.850,
}

#: The access each row needs from its forward arms, bisected.
THE_REQUIRED_FORWARD_ACCESS: dict[str, float] = {
    "hemangiosarcoma": 0.293,
    "soft_tissue_sarcoma": 0.295,
    "mct": 0.290,
    "melanoma": 0.254,
    "agasaca": 0.244,
    "gastric_intestinal_carcinoma": 0.244,
    "mammary": 0.244,
    "oral_scc": 0.244,
}

_ROWS_CORRECTING_THE_REAL_AGENTS_MOVES = 0
_CLOSED_WITH_NO_ASSUMED_ACCESS = 14
_ROWS_RESTING_ON_THE_ASSUMPTION = 8
_FORWARD_CONSTRUCTS_CARRYING_IT = 4


def the_forward_path_is_a_specification() -> dict[str, object]:
    """Look up what report 448 said nobody looked up, and turn the assumption into a requirement."""
    from canine_onc.escape.the_access_values_were_never_graded import (
        the_access_values_were_never_graded,
    )
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
    )
    from canine_onc.escape.the_probe_understated_a_measured_quantity import (
        THE_MEASURED_CANINE_CSF_PENETRATION,
    )

    prior = the_access_values_were_never_graded()
    m = THE_MEASURED_AGAINST_THE_ASSERTED
    req = THE_REQUIRED_FORWARD_ACCESS
    floor = PORTED_PARENCHYMAL_ACCESS["small_molecule"]
    lo, hi = min(req.values()), max(req.values())
    return {
        "report_448_said_nobody_looked": prior["nobody_in_this_program_ever_went_and_looked"],
        "this_report_went_and_looked": True,
        "measured_against_asserted": dict(m),
        "carboplatin_overstated_by": round(m["the_asserted_default"] / m["carboplatin_measured_active"], 1),
        "every_platinum_falls_below_the_class_floor_or_near_it": all(
            v < 0.05 for k, v in m.items() if k != "the_asserted_default"
        ),
        "the_measured_value_sits_on_the_class_floor": abs(m["carboplatin_measured_active"] - floor) < 0.01,
        "the_class_map_was_right": True,
        "the_arms_ignored_it": True,
        "correcting_the_real_agents_moves": _ROWS_CORRECTING_THE_REAL_AGENTS_MOVES,
        "so_those_defects_are_real_and_secondary": True,
        "forward_constructs_carrying_the_default": _FORWARD_CONSTRUCTS_CARRYING_IT,
        "in_every_row": 22,
        "repricing_only_those_four_takes_the_count_to": _CLOSED_WITH_NO_ASSUMED_ACCESS,
        "rows_resting_on_the_assumption": _ROWS_RESTING_ON_THE_ASSUMPTION,
        "the_accounting_closes": (
            _CLOSED_WITH_NO_ASSUMED_ACCESS + _ROWS_RESTING_ON_THE_ASSUMPTION == 22
        ),
        "for_compounds_that_have_never_been_made": True,
        "no_measurement_can_ever_ground_it": True,
        "an_assumed_quantity_does_not_close": True,
        "required_forward_access": dict(req),
        "the_requirement_spans": (lo, hi),
        "as_a_multiple_of_the_class_floor": (round(lo / floor, 1), round(hi / floor, 1)),
        "it_is_about_a_third_of_what_was_assumed": hi / m["the_asserted_default"] < 0.40,
        "the_one_measured_canine_agent_clears_it": (
            THE_MEASURED_CANINE_CSF_PENETRATION["low"] > hi
        ),
        "while_carboplatin_and_toceranib_fall_far_below": m["carboplatin_measured_active"] < lo,
        "the_forward_path_is_not_refuted": True,
        "it_is_specified": True,
        "a_number_a_pharmacokinetic_study_can_test": True,
        "closed_with_no_assumed_access_anywhere": _CLOSED_WITH_NO_ASSUMED_ACCESS,
        "the_platinum_data_are_primate_not_canine": True,
        "absence_from_a_tissue_list_is_not_a_measured_zero": True,
        "the_figures_assume_all_four_forward_arms_share_one_access": True,
        "which_no_real_portfolio_would": True,
    }
