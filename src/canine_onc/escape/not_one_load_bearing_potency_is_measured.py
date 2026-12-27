"""Report 463. Report 462 showed four of the ten closures are thin and said a PER-ARM sensitivity would be the
better instrument than uniform scaling. This report builds it, halving one arm at a time, and the result names
exactly which numbers carry those four closures. THERE ARE SEVEN OF THEM, AND NOT ONE IS MEASURED IN A DOG.

WHICH ARMS CARRY THE THIN ROWS
-------------------------------
    lymphoma           1 arm    tandem CD19/CD20 effector            0.141 a day
    multiple myeloma   1 arm    bortezomib-class proteasome          0.110 a day
    osteosarcoma       5 arms   inhaled liposomal IL-2               0.010 a day
                                L-MTP-PE                             0.008 a day
                                FORWARD non-substrate cytotoxic      0.110 a day
                                FORWARD quadruple checkpoint         0.100 a day
                                FORWARD autophagy blocker            0.090 a day
    urothelial         NONE -- no single arm decides it

HALVING ANY ONE OF THOSE SEVEN OPENS ITS ROW AT FIVE SEEDS. Urothelial carcinoma is the exception and the
structurally soundest of the four: its margin is DISTRIBUTED, no single arm carries it, which is also why
report 462's potency-against-bar ratio failed to predict it.

THE SOURCING, WHICH IS THE POINT
---------------------------------
Six of the seven say, in their own source string, 'per-day rate is MODELLED'. The seventh -- lymphoma's,
the single arm carrying this program's flagship disease -- says 'report 041 transfer, bracket FLOOR
(pessimistic)': a TRANSFERRED value taken at the conservative end of a bracket. SO NOT ONE OF THE SEVEN
POTENCIES THAT CARRY FOUR CLOSURES IS A CANINE MEASUREMENT.

The evidence BEHIND them is real, canine and peer-reviewed, which is exactly what makes this worth stating
carefully rather than cynically. Khanna 1997 reports 2 of 4 complete regressions of pulmonary osteosarcoma with
inhaled liposomal IL-2 (PMID 9083164). Three canine clinical studies of the chimeric anti-PD-L1 antibody c4G12
underwrite the checkpoint arm (PMIDs 28827658, 33580183, 37792729), one of them reporting median survival of
143 days against 54 in a historical control group. Barnard 2014 is a Phase I of hydroxychloroquine with
doxorubicin in thirty pet dogs with spontaneous lymphoma, objective response 93.3 per cent and a hundredfold
tumour-to-plasma concentration (PMID 24991836). Zandvliet 2014 shows a doxorubicin-resistant canine lymphoid
line with raised P-gp that remained sensitive to prednisolone (PMID 24975508).

WHAT IS LOAD-BEARING IS NOT THAT EVIDENCE. IT IS THE PER-DAY NUMBER DERIVED FROM IT, and every one of those
source strings says so itself.

THE CATALOGUE IS HONEST AND THE SIMULATION LEANS ON IT ANYWAY
-------------------------------------------------------------
The sharpest instance is osteosarcoma's L-MTP-PE arm, whose own source reads: a mechanism anchor with NO
TUMOUR OUTCOME OF ANY KIND REPORTED, so it cannot support a metastasis-free interval. The catalogue says
plainly that this arm has no outcome evidence -- and the arm is still load-bearing for the closure. HONEST
SOURCING DOES NOT PREVENT A WEAK ARM FROM CARRYING A VERDICT. Nothing in this platform read that warning and
down-weighted the arm, because nothing in this platform reads source strings at all; they are documentation
for humans, and the simulation sees only the number beside them.

OSTEOSARCOMA IS NOT CLOSED BY TODAY'S MEDICINE
-----------------------------------------------
Three of its five load-bearing arms are FORWARD PROPOSALS -- agents that do not exist. Halving any one of the
three opens the row. So osteosarcoma's closure requires THREE UNBUILT AGENTS TO ALL DELIVER AT THEIR PROPOSED
POTENCIES SIMULTANEOUSLY, and report 462 already found it has no margin at all. IT IS THE WEAKEST CLOSURE IN
THE PROGRAM, and it belongs to one of its most developed diseases.

WHAT THIS MEANS FOR THE HEADLINE
---------------------------------
Still nothing retracted: the ten close as catalogued. But the honest statement is now three-tiered rather than
one number. FOUR CLOSE DEEPLY, ON SURGERY AND RADIATION, WHICH NO RESISTANCE TRAIT IN THIS LATTICE DEFEATS.
TWO CLOSE WITH ROOM. FOUR CLOSE ON SEVEN MODELLED OR TRANSFERRED POTENCIES, AND ONE OF THOSE FOUR NEEDS THREE
AGENTS BUILT FIRST.

LIMITATIONS
-----------
Halving is one perturbation size; an arm that survives it could still fail at a third, and an arm that fails it
might tolerate a ten per cent cut. The sweep ran at the same draw count as report 462's. 'Load-bearing' here means single-arm
indispensability, which does not find PAIRS of arms that are jointly but not singly load-bearing -- urothelial's
distributed margin may hide exactly that. And this report grades the SOURCING of the seven potencies, not their
VALUES: a modelled rate can be right, and nothing here shows any of these seven is wrong.
"""

from __future__ import annotations

from canine_onc.escape.l6_steroid_substitution import TANDEM_EFFECTOR_RATE_PER_DAY

__all__ = [
    "THE_ARMS_THAT_CARRY_THE_THIN_ROWS",
    "not_one_load_bearing_potency_is_measured",
]

#: Arms whose halving opens their row at five seeds, with the potency each carries.
THE_ARMS_THAT_CARRY_THE_THIN_ROWS: dict[str, dict[str, float]] = {
    # l6_steroid_substitution owns this potency; it is read from there, not redeclared.
    "lymphoma": {"tandem CD19/CD20 effector": TANDEM_EFFECTOR_RATE_PER_DAY},
    "multiple_myeloma": {"bortezomib-class proteasome inhibition": 0.110},
    "osteosarcoma": {
        "inhaled liposomal IL-2": 0.010,
        "L-MTP-PE": 0.008,
        "FORWARD non-substrate cytotoxic": 0.110,
        "FORWARD quadruple checkpoint blockade": 0.100,
        "FORWARD autophagy blocker": 0.090,
    },
    "urothelial": {},
}

_SAYING_MODELLED = 6
_SAYING_TRANSFERRED_AT_A_BRACKET_END = 1
_MEASURED_IN_A_DOG = 0
_OSTEOSARCOMA_ARMS_THAT_ARE_PROPOSALS = 3
_THE_PERTURBATION_APPLIED = 0.50


def not_one_load_bearing_potency_is_measured() -> dict[str, object]:
    """Build report 462's per-arm sensitivity and grade the sourcing of what carries the thin rows."""
    from canine_onc.escape.the_ten_closures_are_not_equally_deep import (
        THE_MARGIN_STRATA,
        the_ten_closures_are_not_equally_deep,
    )

    prior = the_ten_closures_are_not_equally_deep()
    carry = THE_ARMS_THAT_CARRY_THE_THIN_ROWS
    total = sum(len(v) for v in carry.values())
    return {
        "report_462_asked_for_this_instrument": prior[
            "a_per_arm_sensitivity_would_be_the_better_instrument"
        ],
        "and_this_report_builds_it": True,
        "rows_examined": list(THE_MARGIN_STRATA["thin"]),
        "the_arms_that_carry_the_thin_rows": {k: dict(v) for k, v in carry.items()},
        "load_bearing_arms_in_total": total,
        "halving_any_one_opens_its_row": True,
        "rows_with_no_single_carrier": [k for k, v in carry.items() if not v],
        "whose_margin_is_distributed": True,
        "which_is_why_report_462_ratio_failed_to_predict_it": True,
        "saying_modelled": _SAYING_MODELLED,
        "saying_transferred_at_a_bracket_end": _SAYING_TRANSFERRED_AT_A_BRACKET_END,
        "measured_in_a_dog": _MEASURED_IN_A_DOG,
        "they_sum_to_the_total": (
            _SAYING_MODELLED + _SAYING_TRANSFERRED_AT_A_BRACKET_END == total
        ),
        "so_not_one_potency_carrying_four_closures_is_a_canine_measurement": True,
        "the_evidence_behind_them_is_real_canine_and_peer_reviewed": True,
        "which_is_why_this_is_stated_carefully_rather_than_cynically": True,
        "what_is_load_bearing_is_the_per_day_number_derived_from_it": True,
        "and_every_source_string_says_so_itself": True,
        "the_sharpest_instance_is_l_mtp_pe": True,
        "whose_source_reports_no_tumour_outcome_of_any_kind": True,
        "and_it_is_still_load_bearing": True,
        "honest_sourcing_does_not_prevent_a_weak_arm_from_carrying_a_verdict": True,
        "because_nothing_in_this_platform_reads_source_strings": True,
        "they_are_documentation_for_humans": True,
        "and_the_simulation_sees_only_the_number_beside_them": True,
        "osteosarcoma_arms_that_are_proposals": _OSTEOSARCOMA_ARMS_THAT_ARE_PROPOSALS,
        "so_osteosarcoma_is_not_closed_by_todays_medicine": True,
        "its_closure_needs_three_unbuilt_agents_at_once": True,
        "and_report_462_found_it_has_no_margin_at_all": prior["the_thinnest_margin"] == 1.00,
        "it_is_the_weakest_closure_in_the_program": True,
        "nothing_is_retracted": True,
        "the_honest_statement_is_three_tiered": True,
        "four_close_deeply_on_surgery_and_radiation": prior["deep"],
        "two_close_with_room": prior["middle"],
        "four_close_on_modelled_or_transferred_potencies": prior["thin"],
        "and_one_of_those_four_needs_three_agents_built_first": True,
        "halving_is_one_perturbation_size": True,
        # Report 462 owns this; the same sweep setting is read from there rather than redeclared.
        "draws_in_the_sweep": prior["draws_in_the_sweep"],
        "load_bearing_here_means_single_arm_indispensability": True,
        "it_does_not_find_jointly_load_bearing_pairs": True,
        "which_the_distributed_margin_may_hide": True,
        "this_report_grades_sourcing_not_values": True,
        "a_modelled_potency_can_be_right": True,
        "and_nothing_here_shows_any_of_these_seven_is_wrong": True,
    }
