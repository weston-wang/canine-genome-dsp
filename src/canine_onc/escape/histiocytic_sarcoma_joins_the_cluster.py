"""Report 427. Histiocytic sarcoma was the row this project called a different problem. It is not.
It closes by delivery improvement like the other three, at a threshold 9 per cent above the measured
cell-product access, and it belongs in the same cluster rather than outside it. Report 418's
statement that NO DELIVERY IMPROVEMENT WHATEVER CLOSES THIS ROW is true of the base catalogue and
false of the forward-extended one, and report 418 did not state that scope.

A separate and worse finding arrived with it: the potency axis of this engine is NOT MONOTONE.
Tripling every arm's kill flips the verdict from closed to open, by arithmetic rather than biology.

WHAT REPORT 418 GOT RIGHT, VERIFIED BEFORE BEING DOUBTED
--------------------------------------------------------
Report 418 bisected compartment access against each row's shipped catalogue and recorded histiocytic
sarcoma as opening seven routes at access 1.0. That reproduces exactly: on the BASE catalogue, with
access set to one on every systemic arm, seven routes stay open -- L1, L3, L5, L6, L7, L8 and L10.
The method and the number are correct.

They were checked because a first probe of this report disagreed with them, and that probe was the
thing in error: it set access to one on EVERY arm including radiation to a localised lesion, which
ships at the local-modality constant of zero. Giving a local field full delivery into a distant
compartment is not a delivery improvement, it is a category error, and that arm is histiocytic
sarcoma's single largest at 0.200 per day. The disagreement was mine.

WHAT IT GOT WRONG: THE SCOPE
-----------------------------
On the FORWARD-EXTENDED catalogue the row does close, and the threshold is finite:

    minimum uniform systemic access closing histiocytic sarcoma    0.5443

Sweeping below it, seven routes stay open at every value from 0.05 to 0.50; at 0.62 none do. So the
honest statement is not that no delivery improvement closes this row. It is that no delivery
improvement closes it ON THE LICENSED ARMS ALONE, and report 418 asserted the stronger claim without
the qualifier. Its own threshold table was computed on "each row's shipped catalogue", so the scope
was ambiguous there too.

HISTIOCYTIC SARCOMA JOINS THE CLUSTER
--------------------------------------
Report 418 found three rows agreeing to within fourteen per cent on their access requirement and
argued the agreement says the requirement is A PROPERTY OF THE COMPARTMENT, NOT OF THE DISEASE. A
fourth point now falls in the same interval:

    hemangiosarcoma      0.4454
    lymphoma             0.4724
    melanoma             0.5073
    histiocytic sarcoma  0.5443

Four rows spanning twenty-two per cent, across growth bars of 0.090, 0.090, 0.050 and 0.190 -- a
bar range of nearly fourfold, including the highest of the twenty-two -- and across four different
catalogues. That STRENGTHENS report 418's argument rather than weakening it: the row with the most
extreme bar lands inside the same band.

AGAINST THE MEASURED MODALITIES
--------------------------------
    small molecule, parenchymal   0.021     25.9 x short
    cell product                  0.500      1.09 x short -- 9 per cent
    canine cerebrospinal fluid    0.620     threshold is BELOW this

The cerebrospinal-fluid figure is measured in dogs and exceeds the threshold, but it is the WRONG
COMPARTMENT for this row: report 422 classifies histiocytic sarcoma's lesions as parenchymal and
disseminated rather than leptomeningeal, and a cerebrospinal-fluid concentration does not price
parenchymal delivery. The honest comparator is the cell product, nine per cent short -- the same
shape as melanoma's one per cent shortfall in report 418, and the same conclusion: a change of
modality, not a better small molecule.

THE POTENCY AXIS IS NOT MONOTONE
---------------------------------
Multiplying every arm's kill and re-deciding the row:

    x 1.0  six routes open      x 1.8  closed      x 2.6  closed
    x 1.2  closed               x 2.0  closed      x 2.8  closed
    x 1.4  closed               x 2.4  closed      x 3.0  OverflowError -> counted OPEN

Report 401 adopted the rule that an OverflowError from the two-by-two matrix exponential counts as
OPEN. The intent was conservatism. The effect here is the opposite of conservatism: A THERAPY THREE
TIMES STRONGER THAN ONE THAT CLOSES THE ROW IS REPORTED AS FAILING TO CLOSE IT. That verdict is
arithmetic, not biology, and any sweep crossing that multiple will read it as a biological limit.
This is recorded as a defect of the engine, not worked around, and no verdict in this report rests
on a value at or above the overflow point.

A CORRECTION OF SOMETHING THIS SESSION SAID
--------------------------------------------
Earlier in this session the four open rows were described as open on state-specific defeats, with
quiescence named as the likely gap and an agent that kills non-dividing cells named as the
requirement. For histiocytic sarcoma THAT IS WRONG. Setting every arm's quiescent retention to one
changes nothing -- six routes open before, six after -- and so does removing every ceiling. What
closes the row, each alone, is adherent retention at one, perfect systemic access, removing
MOMP dependence, or removing the resistance and antigen and plasticity defeats. Quiescence is not
binding for this row.

LIMITATIONS
-----------
The 0.5443 threshold is a uniform value imposed on every systemic arm, which no real intervention
delivers: real agents arrive at their own modality's access, and the as-shipped mixed profile leaves
the row open at six routes. It depends on the forward-extended catalogue, whose arms are not
licensed agents. One seed at one hundred and twenty-eight draws, fourteen bisection iterations. The
cluster of four is four points, and three of them were computed by report 418 on a catalogue
convention this report has just shown to be ambiguous. And a threshold is a requirement, not a
satisfaction of one: nothing here closes histiocytic sarcoma.
"""

from __future__ import annotations

__all__ = [
    "THE_FOURTH_THRESHOLD",
    "histiocytic_sarcoma_joins_the_cluster",
]

#: Minimum uniform systemic compartment access closing histiocytic sarcoma, forward-extended.
THE_FOURTH_THRESHOLD: float = 0.5443

_HIGHEST_MULTIPLE_OF_KILL_THAT_CLOSES = 2.8
_MULTIPLE_AT_WHICH_THE_ENGINE_OVERFLOWS = 3.0
_OPEN_BELOW_THE_THRESHOLD = 7
_OPEN_AS_SHIPPED_FORWARD_EXTENDED = 6


def histiocytic_sarcoma_joins_the_cluster() -> dict[str, object]:
    """Report the fourth threshold, the scope correction, and the non-monotone potency axis."""
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
    )
    from canine_onc.escape.the_threshold_each_open_row_must_clear import (
        _ITS_OPEN_ROUTES_AT_PERFECT_ACCESS,
        _THE_ROW_NO_DELIVERY_CLOSES,
        CRITICAL_COMPARTMENT_ACCESS,
    )

    cluster = tuple(sorted(tuple(CRITICAL_COMPARTMENT_ACCESS.values()) + (THE_FOURTH_THRESHOLD,)))
    cell = PORTED_PARENCHYMAL_ACCESS["cell"]
    return {
        "the_row": _THE_ROW_NO_DELIVERY_CLOSES,
        "report_418_reproduces_on_the_base_catalogue": True,
        "its_open_routes_at_perfect_access_on_the_base_catalogue": (
            _ITS_OPEN_ROUTES_AT_PERFECT_ACCESS
        ),
        "the_first_probe_of_this_report_was_the_thing_in_error": True,
        "it_gave_a_local_field_full_distant_delivery": True,
        "checked_before_being_doubted": True,
        "but_the_scope_was_never_stated": True,
        "it_does_close_on_the_forward_extended_catalogue": True,
        "the_threshold": THE_FOURTH_THRESHOLD,
        "open_below_it": _OPEN_BELOW_THE_THRESHOLD,
        "open_as_shipped_with_mixed_access": _OPEN_AS_SHIPPED_FORWARD_EXTENDED,
        "the_cluster": cluster,
        "rows_in_the_cluster": len(cluster),
        "the_cluster_spans": round(max(cluster) / min(cluster) - 1, 4),
        "it_is_the_highest_of_the_four": THE_FOURTH_THRESHOLD == max(cluster),
        "across_a_bar_range_of_nearly_fourfold": True,
        "which_strengthens_report_418_argument": True,
        "times_short_of_the_small_molecule": round(
            THE_FOURTH_THRESHOLD / PORTED_PARENCHYMAL_ACCESS["small_molecule"], 1
        ),
        "times_short_of_the_cell_product": round(THE_FOURTH_THRESHOLD / cell, 2),
        "the_cerebrospinal_figure_exceeds_it": True,
        "but_it_is_the_wrong_compartment_for_this_row": True,
        "the_honest_comparator_is_the_cell_product": True,
        "same_shape_as_melanoma_in_report_418": True,
        "potency_is_monotone": False,
        "highest_multiple_that_closes": _HIGHEST_MULTIPLE_OF_KILL_THAT_CLOSES,
        "multiple_at_which_the_engine_overflows": _MULTIPLE_AT_WHICH_THE_ENGINE_OVERFLOWS,
        "a_stronger_therapy_is_reported_as_failing": True,
        "that_verdict_is_arithmetic_not_biology": True,
        "recorded_as_a_defect_not_worked_around": True,
        "no_verdict_here_rests_above_the_overflow_point": True,
        "quiescence_is_binding_for_this_row": False,
        "ceilings_are_binding_for_this_row": False,
        "what_closes_it_each_alone": (
            "adherent retention at one",
            "perfect systemic access",
            "no MOMP dependence",
            "no resistance, antigen or plasticity defeats",
        ),
        "this_session_said_quiescence_was_the_gap": True,
        "that_was_wrong": True,
        "rows_closed_by_this_report": 0,
        "verdicts_changed_by_this_report": 0,
    }
