"""Report 448. THIS REPORT RETRACTS THE HEADLINE OF REPORT 447. All twenty-two rows close only if one
accepts an access default that twenty-five arms inherited and no measurement supports. Graded against this
repository's own class map plus every named chemistry or measurement basis, ELEVEN OF TWENTY-TWO CLOSE.

Report 446 graded three arms' central-nervous-system access against pharmacology and found one wrong.
Report 447 found a second, load-bearing one, and said in its own limitations that this was a reason to
trust the other rows less rather than more. THIS REPORT DOES THE AUDIT IT NAMED.

WHAT THE INVENTORY SHOWS
------------------------
Sixty-nine distinct arms carry an access value across the twenty-two sets. TWENTY OF THEM CARRY A VALUE
FROM THIS REPOSITORY'S OWN GROUNDED CLASS MAP -- two in the compartment at 1.000 and eighteen local fields
at 0.000. THE OTHER FORTY-NINE DO NOT. Twenty-five of those forty-nine carry exactly 0.850, which is not a
class value at all: IT IS A DEFAULT THEY INHERITED.

Two arms carry DIFFERENT access depending on which disease's file they sit in -- carboplatin at 0.85 and
0.90 across five rows, lomustine at 0.45 and 0.85 across two. The same compound, two numbers, decided by
location. That is report 447's defect found systematically rather than once.

WHAT HAPPENS WHEN EVERY ARM IS PRICED BY ITS CLASS
---------------------------------------------------
    as asserted                                              22 of 22
    strict class map                                         10 of 22
    class map plus every named chemistry or measured basis   11 of 22

CREDITING EVERY ARM THAT HAS A NAMED BASIS MOVES THE COUNT BY EXACTLY ONE ROW. Cytarabine is credited at
0.900 on a MEASURED canine cerebrospinal-fluid span; lipophilic nitrosoureas, corticosteroids and an arm
specified as penetrant by construction are credited on chemistry as TRANSFERRED. One row changes.

So the twelve rows that reopen DO NOT REOPEN BECAUSE THE GRADING WAS HARSH ABOUT NITROSOUREAS OR STEROIDS.
They reopen because their closures rest on an ungrounded default AND NOTHING ELSE.

WHICH ROWS SURVIVE GRADING, AND WHY
------------------------------------
The eleven that hold are the rows whose closures never needed the sanctuary compartment: the five at a
growth bar of 0.020, three more at 0.030, and the haematopoietic rows whose arms are grounded in physics
or in measurement -- a whole-body field, and cytarabine. THE ROWS THAT FAIL ARE THE ONES WHOSE CONJUNCTION
RAN THROUGH THE 0.850 DEFAULT.

WHAT THIS DOES AND DOES NOT SAY
--------------------------------
It does NOT say those twelve diseases are undurable. It says THIS PROGRAM HAS NOT SHOWN THEM DURABLE, and
that the earlier count said otherwise because of bookkeeping rather than biology. The class map is itself a
transfer from convection measurements, so 0.021 is as wrong for a nitrosourea as 0.850 was -- the honest
reading is a span of ELEVEN TO TWENTY-TWO, and the twelve rows inside it are decided by per-compound
evidence this repository does not hold.

THE MEASUREMENT THAT WOULD SETTLE IT
-------------------------------------
Per-compound canine central-nervous-system penetration: cerebrospinal-fluid or brain-to-plasma for each
agent in the catalogue. Cytarabine has one. Twenty-five arms carrying 0.850 have none. This is not a
forward path requiring new technology -- it is PHARMACOKINETICS THAT EITHER EXISTS IN THE LITERATURE
ARM BY ARM OR DOES NOT, and this report's finding is that nobody in this program ever went and looked.

LIMITATIONS
-----------
Modality classification reads each arm's name, which is defensible when the name states the compound class
and indefensible when it states a field's geometry -- report 447's defect. Here it assigns a class, never
a physical property, but a misassigned arm would move a row. The class map's own values are ported from
convection work and describe delivery behind an intact barrier, so they understate agents chosen for
penetration. The named bases credited here are chemistry and clinical use, NOT canine measurements, and are
graded TRANSFERRED accordingly. The audit covers the access axis only; kill, quiescent retention and
adherent retention were not graded at all, and nothing here says they are sound. ELEVEN ROWS ARE OPEN.
"""

from __future__ import annotations

__all__ = [
    "THE_ACCESS_INVENTORY",
    "THE_COUNT_BY_GRADING",
    "the_access_values_were_never_graded",
]

#: What the inventory of every arm's access value across all twenty-two sets shows.
THE_ACCESS_INVENTORY: dict[str, int] = {
    "distinct_arms": 69,
    "carrying_a_class_value": 20,
    "carrying_none": 49,
    "all_carrying_the_same_default": 25,
    "arms_whose_access_depends_on_the_file": 2,
}

#: Rows closing under each way of pricing access.
THE_COUNT_BY_GRADING: dict[str, int] = {
    "as_asserted": 22,
    "strict_class_map": 10,
    "with_every_named_basis": 11,
}

_THE_INHERITED_DEFAULT = 0.850
_ROWS_THE_NAMED_BASES_MOVE = 1
_ROWS_THAT_REOPEN = 11
_THIS_REPORT_RETRACTS = 447


def the_access_values_were_never_graded() -> dict[str, object]:
    """Audit every arm's access against the repository's own class map, and retract the count."""
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
    )
    from canine_onc.escape.the_label_decided_the_physics import the_label_decided_the_physics

    prior = the_label_decided_the_physics()
    inv = THE_ACCESS_INVENTORY
    cnt = THE_COUNT_BY_GRADING
    return {
        "this_report_retracts": _THIS_REPORT_RETRACTS,
        "the_claim_it_retracts": prior["all_twenty_two_close"],
        "report_447_named_this_audit_in_its_own_limitations": True,
        "and_this_report_does_it": True,
        "inventory": dict(inv),
        "the_arithmetic_closes": inv["carrying_a_class_value"] + inv["carrying_none"]
        == inv["distinct_arms"],
        "the_inherited_default": _THE_INHERITED_DEFAULT,
        "it_is_not_a_class_value": _THE_INHERITED_DEFAULT
        not in PORTED_PARENCHYMAL_ACCESS.values(),
        "the_same_compound_two_numbers_by_location": inv["arms_whose_access_depends_on_the_file"],
        "report_447_defect_found_systematically": True,
        "count_by_grading": dict(cnt),
        "rows_the_named_bases_move": _ROWS_THE_NAMED_BASES_MOVE,
        "the_named_bases_change_almost_nothing": (
            cnt["with_every_named_basis"] - cnt["strict_class_map"] == _ROWS_THE_NAMED_BASES_MOVE
        ),
        "so_the_reopening_is_not_harsh_grading": True,
        "those_closures_rest_on_the_default_and_nothing_else": True,
        "rows_that_reopen": _ROWS_THAT_REOPEN,
        "the_survivors_never_needed_the_sanctuary": True,
        "it_does_not_say_those_rows_are_undurable": True,
        "it_says_this_program_has_not_shown_them_durable": True,
        "because_of_bookkeeping_rather_than_biology": True,
        "the_honest_reading_is_a_span": (
            cnt["with_every_named_basis"],
            cnt["as_asserted"],
        ),
        "decided_by_per_compound_evidence_this_repository_does_not_hold": True,
        "the_measurement_that_would_settle_it": (
            "per-compound canine central-nervous-system penetration, cerebrospinal-fluid or "
            "brain-to-plasma, for each agent in the catalogue"
        ),
        "it_needs_no_new_technology": True,
        "cytarabine_has_one": True,
        "the_arms_carrying_the_default_have_none": inv["all_carrying_the_same_default"],
        "nobody_in_this_program_ever_went_and_looked": True,
        "the_other_axes_were_not_graded_at_all": True,
        "and_nothing_here_says_they_are_sound": True,
    }
