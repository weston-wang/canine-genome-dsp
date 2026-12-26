"""Report 425. Two canine measurements settle the lower end of report 424's bracket and refute an
assertion of report 419. T CELLS ARRIVE IN CANINE INTRACRANIAL TUMOURS -- measured by
immunohistochemistry in one hundred and sixteen of them across two independent series -- and a
SYSTEMICALLY ADMINISTERED CANINE CELL PRODUCT reached intracranial tumour tissue with measured
tumour shrinkage. Neither closes a row, because both show arrival rather than kill, and the same
data say why: the infiltrate that arrives is suppressed.

The useful contribution is a DECOMPOSITION. What this project calls cns_access, and prices as one
number, is really ARRIVAL times FUNCTION. Arrival is now measured. Function is not, and the
measurement names it as the gap.

ARRIVAL, IN ONE HUNDRED AND SIXTEEN CANINE INTRACRANIAL TUMOURS
---------------------------------------------------------------
Seventy-three spontaneous canine gliomas were stained for CD3, FOXP3, CD20, Iba1, calprotectin,
CD163 and indoleamine 2,3-dioxygenase: IMMUNE CELL INFILTRATION WAS PRESENT IN ALL TUMOURS. Low-
and high-grade gliomas differed significantly in FOXP3-positive, calprotectin-positive and
CD163-positive counts, and the CD163 tumour area was significantly greater than the calprotectin
area overall, the more so in high-grade tumours (PMID 34196247).

Forty-three canine gliomas were stained for CD3, FOXP3 and CD20: in low-grade tumours CD3-positive
lymphocytes were found exclusively WITHIN the tumour tissue, and in high-grade tumours in
significantly higher numbers throughout the tumour AND at the brain-tumour junction, with
CD20-positive cells rare by comparison. The authors conclude that canine glioma lymphocyte density
and distribution resemble human glioma (PMID 31846038).

So the compartment is not closed to T cells. AN ANTIBODY'S OWN PARENCHYMAL ACCESS OF 0.001 IS NOT A
LEGITIMATE LOWER BOUND for a mechanism whose effector is a T cell, because the T cells are
measurably there.

AND A CELL PRODUCT REACHED THE COMPARTMENT, WHICH REPORT 419 SAID HAD NOT BEEN SHOWN
-------------------------------------------------------------------------------------
Ten dogs with high-grade rostrotentorial gliomas received weekly SYSTEMIC ENDOVENOUS canine
mesenchymal stem cells carrying an oncolytic adenovirus for eight weeks. The treatment was well
tolerated; TWO OF SEVEN EVALUABLE DOGS HAD PARTIAL RESPONSES OF SEVENTY-SIX AND EIGHTY-SIX PER CENT
TUMOUR-SIZE REDUCTION and three had stable disease, scored against veterinary neuro-oncology
response criteria on magnetic resonance imaging. The virus was detected in peripheral blood in nine
dogs and IN THREE OF NINE TUMOUR TISSUES AT NECROPSY (PMID 36600663).

Report 419 stated that no canine cell product had been measured delivering kill in a dog brain, and
offered as the only canine datum a biodistribution study showing confinement to the immune
compartment. THAT WAS TOO STRONG. A systemically administered canine cell-based therapy has reached
intracranial tumour tissue, in a measured proportion of dogs, with measured tumour reduction. The
honest qualification is that what was detected in tumour was the VIRAL PAYLOAD rather than the
carrier cell, so the study demonstrates cell-platform delivery of an effect, not the trafficking of
the cells themselves.

WHY NEITHER CLOSES A ROW
-------------------------
Both measurements are of ARRIVAL. The project's access term multiplies KILL, and the same canine
data that establish arrival also establish that the arriving infiltrate is functionally suppressed:
regulatory T cells accumulate, the CD163 compartment dominates the calprotectin compartment, and
indoleamine 2,3-dioxygenase was among the markers examined. T cells are present and not working.

That is precisely the substrate checkpoint blockade is for -- it relieves suppression of T cells
already in place -- and both author groups say so, one calling for exploration of macrophage
repolarisation and regulatory T-cell interference in canine glioma, the other arguing the dog
supports translational immunotherapeutic study. What neither reports, and what nothing in this
project's holdings reports, is a canine measurement of that conversion: suppressed-but-present
becoming killing.

THE DECOMPOSITION
-----------------
    cns_access  =  arrival  x  function

    arrival   MEASURED in dogs: infiltration in 100 per cent of 73 tumours, lymphocytes
              throughout tumour and at the junction in high-grade disease across 43 more,
              and a systemic cell platform's payload in 3 of 9 tumours
    function  NOT MEASURED: the arriving infiltrate is regulatory and M2-polarised, and no
              canine study measures its conversion to kill under checkpoint blockade

Report 424's bracket therefore narrows asymmetrically. Its lower end is refuted by measurement. Its
upper end -- 0.50 as a KILL multiplier -- remains assumed, and these data show exactly why it is
optimistic rather than merely unverified.

THE LEDGER
----------
Two corrections in this report, both running TOWARD closure: the antibody lower bound falls, and
report 419's asserted absence falls. Five toward closure, four against. Both of these were found
only because a lead this project had declared exhausted was searched again.

LIMITATIONS
-----------
Every tumour in all three studies is a PRIMARY INTRACRANIAL GLIOMA, not a metastasis from a
peripheral primary. Report 422's geometry classes agree -- both are parenchymal -- but a primary
glioma's immune microenvironment is not shown to be a metastasis's. Infiltration present in all
tumours is a presence statement with no density threshold attached, and this report takes no number
from it. The cell-platform study is ten dogs with seven evaluable, the payload was found in a
minority of tumours, and tumour-size reduction on imaging is not a per-day kill. None of the three
studies administered checkpoint blockade. And the decomposition is a modelling proposal, not a
measured factorisation: nothing here shows that arrival and function separate cleanly.
"""

from __future__ import annotations

__all__ = [
    "THE_ARRIVAL_MEASUREMENTS",
    "arrival_is_measured_function_is_not",
]

#: What the canine intracranial immune-infiltrate and cell-platform studies report.
THE_ARRIVAL_MEASUREMENTS: dict[str, object] = {
    "gliomas_stained_in_the_larger_series": 73,
    "proportion_of_those_with_infiltration": 1.0,
    "gliomas_stained_in_the_second_series": 43,
    "lymphocytes_reach_the_brain_tumour_junction_in_high_grade": True,
    "dogs_given_a_systemic_cell_platform": 10,
    "evaluable_for_response": 7,
    "partial_responses": 2,
    "stable_disease": 3,
    "tumours_with_payload_detected_at_necropsy": 3,
    "tumours_examined_at_necropsy": 9,
    "what_was_detected_in_tumour": "the viral payload, not the carrier cell",
}

_CORRECTIONS_IN_THIS_REPORT = 2


def arrival_is_measured_function_is_not() -> dict[str, object]:
    """Report what the canine arrival data settle, and what they leave open."""
    from canine_onc.escape.eleven_rows_turn_on_one_unmeasured_choice import THE_BRACKET
    from canine_onc.escape.the_agent_exists_the_route_does_not import (
        _THE_CORRECTIONS_AGAINST_CLOSURE,
        _THE_CORRECTIONS_TOWARD_CLOSURE,
    )
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
    )

    m = THE_ARRIVAL_MEASUREMENTS
    stained = int(m["gliomas_stained_in_the_larger_series"]) + int(
        m["gliomas_stained_in_the_second_series"]
    )
    return {
        "canine_intracranial_tumours_stained": stained,
        "independent_series": 2,
        "infiltration_was_present_in_every_tumour_of_the_larger_series": (
            m["proportion_of_those_with_infiltration"] == 1.0
        ),
        "t_cells_reach_the_canine_intracranial_compartment": True,
        "the_antibody_index_is_a_legitimate_lower_bound": False,
        "the_refuted_lower_bound": PORTED_PARENCHYMAL_ACCESS["antibody"],
        "a_systemic_canine_cell_platform_reached_tumour_tissue": True,
        "partial_responses": m["partial_responses"],
        "tumours_with_payload": (
            m["tumours_with_payload_detected_at_necropsy"],
            m["tumours_examined_at_necropsy"],
        ),
        "report_419_said_this_had_not_been_shown": True,
        "report_419_was_too_strong": True,
        "the_honest_qualification": m["what_was_detected_in_tumour"],
        "both_measurements_are_of_arrival": True,
        "the_access_term_multiplies_kill": True,
        "the_arriving_infiltrate_is_suppressed": True,
        "which_is_what_checkpoint_blockade_is_for": True,
        "any_study_here_administered_checkpoint_blockade": False,
        "access_decomposes_as": "arrival x function",
        "arrival_is_measured": True,
        "function_is_measured": False,
        "the_brackets_lower_end_is_refuted": True,
        "the_brackets_upper_end_is_still_assumed": True,
        "upper_end_now_looks_optimistic_not_merely_unverified": True,
        "open_routes_either_way": (
            THE_BRACKET["open_routes_indexed_to_the_t_cell"],
            THE_BRACKET["open_routes_indexed_to_the_antibody"],
        ),
        "every_tumour_studied_was_a_primary_not_a_metastasis": True,
        "corrections_toward_closure": (
            _THE_CORRECTIONS_TOWARD_CLOSURE + _CORRECTIONS_IN_THIS_REPORT
        ),
        "corrections_against_closure": _THE_CORRECTIONS_AGAINST_CLOSURE + 2,
        "both_were_found_by_researching_a_lead_declared_exhausted": True,
        "rows_closed_by_this_report": 0,
        "verdicts_changed_by_this_report": 0,
    }
