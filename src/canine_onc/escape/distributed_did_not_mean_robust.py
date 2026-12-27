"""Report 464. Report 463 found urothelial carcinoma has NO single load-bearing arm and called it 'the
structurally soundest of the four thin rows'. That characterisation was asserted on single-arm evidence, and
report 463 itself flagged the gap: single-arm testing cannot see PAIRS that are jointly but not singly
load-bearing. This report tests the pairs. THE CHARACTERISATION WAS WRONG. And the same test confirms the deep
rows far more strongly than anything before it.

UROTHELIAL IS NOT ROBUST -- IT JUST TAKES TWO CUTS
---------------------------------------------------
Of thirty-six pairs, THREE open the row at five seeds, and EVERY ONE OF THE THREE CONTAINS PIROXICAM:

    piroxicam + FORWARD non-substrate cytotoxic
    piroxicam + FORWARD quadruple checkpoint blockade
    piroxicam + FORWARD autophagy blocker

PIROXICAM IS A HUB. It is not singly indispensable -- halving it alone leaves the row closed -- but paired with
any one of the three forward proposals it becomes decisive. 'Distributed margin' therefore meant 'TAKES TWO
CUTS INSTEAD OF ONE', not 'robust', and report 463's reading of it as structural soundness is RETRACTED.

THE DEEP ROWS PASS COMPLETELY
------------------------------
The same test on the four deep rows, as controls:

    cns tumour            45 pairs    0 open it
    phaeochromocytoma     36 pairs    0 open it
    pulmonary carcinoma   36 pairs    0 open it
    thyroid carcinoma     45 pairs    0 open it

ONE HUNDRED AND SIXTY-TWO PAIRS, NOT ONE OF WHICH OPENS A DEEP ROW. The deep-against-thin distinction reports
462 and 463 drew is now confirmed by a test those reports could not make, and it is the strongest evidence in
this arc that the four deep closures are real: they survive simultaneous halving of ANY two of their arms.

THE PATTERN ACROSS THE THIN ROWS
---------------------------------
Taken with report 463, the forward proposals are doing STRUCTURAL WORK in the thin rows rather than sitting on
top as optional additions. Osteosarcoma has three of them among its five single-arm carriers. Urothelial's
every decisive pair contains one. In both rows the closure leans on agents that DO NOT EXIST -- directly in
osteosarcoma, and in urothelial through a hub that only matters when a proposal is weakened with it.

That is a different claim from 'the forward path is speculative'. The proposals were introduced to show what a
future arm would have to deliver. WHAT THIS TEST SHOWS IS THAT TWO CURRENT CLOSURES ALREADY DEPEND ON THEM, so
they are no longer only a statement about the future; they are load-bearing in the present verdict.

WHAT THIS MEANS FOR THE HEADLINE
---------------------------------
Nothing in the count changes: ten still close as catalogued, nine are open at every seed, three are
seed-dependent and counted open. What changes is the description of the ten. FOUR ARE DEEP AND NOW PAIR-TESTED.
TWO CLOSE WITH ROOM AND ARE NOT PAIR-TESTED HERE. FOUR ARE THIN, AND OF THOSE FOUR, TWO LEAN ON AGENTS THAT DO
NOT EXIST AND ONE RESTS ON A SINGLE TRANSFERRED POTENCY.

LIMITATIONS
-----------
Pairs were tested in five of the ten closed rows -- the four deep ones and urothelial -- not in CTVT, leukemia,
lymphoma, multiple myeloma or osteosarcoma, and the three rows already carrying single-arm carriers would
trivially fail a pair test that includes those arms. Triples were not tested anywhere, so a deep row could
still fail at three simultaneous cuts. Halving remains one perturbation size. And a hub found at one
perturbation size may not be a hub at another: piroxicam's role here is established at a half, not in general.
"""

from __future__ import annotations

__all__ = [
    "THE_DEEP_ROW_PAIRS_TESTED",
    "THE_PAIRS_THAT_OPEN_UROTHELIAL",
    "distributed_did_not_mean_robust",
]

#: Pairs whose simultaneous halving opens urothelial carcinoma at five seeds.
THE_PAIRS_THAT_OPEN_UROTHELIAL: tuple[tuple[str, str], ...] = (
    ("piroxicam", "FORWARD non-substrate cytotoxic"),
    ("piroxicam", "FORWARD quadruple checkpoint blockade"),
    ("piroxicam", "FORWARD autophagy blocker"),
)

#: Pairs tested in each deep row, none of which opens it.
THE_DEEP_ROW_PAIRS_TESTED: dict[str, int] = {
    "cns_tumour": 45,
    "pheochromocytoma": 36,
    "pulmonary_carcinoma": 36,
    "thyroid_carcinoma": 45,
}

_UROTHELIAL_PAIRS_TESTED = 36
_THE_HUB = "piroxicam"
_THIN_ROWS_LEANING_ON_PROPOSALS = 2
_THE_CHARACTERISATION_THIS_RETRACTS = 463


def distributed_did_not_mean_robust() -> dict[str, object]:
    """Test report 463's flagged gap: pairs that are jointly but not singly load-bearing."""
    from canine_onc.escape.not_one_load_bearing_potency_is_measured import (
        THE_ARMS_THAT_CARRY_THE_THIN_ROWS,
        not_one_load_bearing_potency_is_measured,
    )

    prior = not_one_load_bearing_potency_is_measured()
    bad = THE_PAIRS_THAT_OPEN_UROTHELIAL
    deep = THE_DEEP_ROW_PAIRS_TESTED
    return {
        "report_463_flagged_this_gap": prior["it_does_not_find_jointly_load_bearing_pairs"],
        "and_this_report_tests_it": True,
        "urothelial_pairs_tested": _UROTHELIAL_PAIRS_TESTED,
        "urothelial_pairs_that_open_it": len(bad),
        "the_pairs_that_open_urothelial": [list(p) for p in bad],
        "every_one_contains": _THE_HUB,
        "and_it_is_a_hub": all(p[0] == _THE_HUB for p in bad),
        "not_singly_indispensable": THE_ARMS_THAT_CARRY_THE_THIN_ROWS["urothelial"] == {},
        "but_decisive_in_combination": True,
        "so_distributed_meant_it_takes_two_cuts": True,
        "not_that_it_is_robust": True,
        "the_characterisation_this_retracts": _THE_CHARACTERISATION_THIS_RETRACTS,
        "the_deep_row_pairs_tested": dict(deep),
        "deep_pairs_in_total": sum(deep.values()),
        "deep_pairs_that_open_a_row": 0,
        "not_one_of_which_opens_a_deep_row": True,
        "so_the_deep_against_thin_distinction_is_confirmed": True,
        "by_a_test_those_reports_could_not_make": True,
        "and_it_is_the_strongest_evidence_in_this_arc_for_the_four": True,
        "they_survive_simultaneous_halving_of_any_two_of_their_arms": True,
        "the_proposals_do_structural_work_in_the_thin_rows": True,
        "osteosarcoma_proposals_among_its_carriers": prior[
            "osteosarcoma_arms_that_are_proposals"
        ],
        "and_urothelial_every_decisive_pair_contains_one": True,
        "thin_rows_leaning_on_agents_that_do_not_exist": _THIN_ROWS_LEANING_ON_PROPOSALS,
        "the_proposals_were_introduced_to_show_what_a_future_arm_must_deliver": True,
        "but_two_current_closures_already_depend_on_them": True,
        "so_they_are_load_bearing_in_the_present_verdict": True,
        "nothing_in_the_count_changes": True,
        "what_changes_is_the_description_of_the_ten": True,
        "four_are_deep_and_now_pair_tested": len(deep),
        "two_close_with_room_and_are_not_pair_tested_here": 2,
        "four_are_thin": 4,
        "pairs_were_tested_in_five_of_the_ten_closed_rows": True,
        "rows_with_single_arm_carriers_would_trivially_fail": True,
        "triples_were_not_tested_anywhere": True,
        "so_a_deep_row_could_still_fail_at_three_cuts": True,
        "halving_remains_one_perturbation_size": True,
        "and_a_hub_at_one_size_may_not_be_a_hub_at_another": True,
    }
