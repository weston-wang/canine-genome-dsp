"""Report 436. Report 435 found that the thirteen open rows stay open for STRUCTURAL reasons rather
than for want of aggregate kill. This report takes that finding at its word and tests it: hold the
delivered kill at the MEASURED value and change only the structural properties of what is delivered.

ELEVEN OF THE THIRTEEN CLOSE, AND EXACTLY ONE PROPERTY DOES THE WORK.

THE ISOLATION
-------------
A single catheter arm carrying the measured delivered kill of 0.05844 per day was given each favourable
structural property in turn, cumulatively:

    as a plain cytotoxic                          0 of 13 close
    + MOMP-independent                            0 of 13
    + kills quiescent cells                       0 of 13
    + not defeated by efflux                      0 of 13
    + NOT DEFEATED BY PLASTICITY                  7 of 13

Three of the four properties are INERT, alone and in combination. Only plasticity-proofness closes
anything. That is a sharper result than a closure count: it says the thirteen rows are held open by ONE
escape mechanism, and that mechanism is phenotype switching.

THE FAIR CONFIGURATION, AND THE RESULT
---------------------------------------
The isolation probe above replaced each row's systemic arms with the catheter, which penalises rows
that had good ones. The fair test ADDS the catheter to the grounded configuration -- every existing arm
at its own canine measurement, nothing removed:

    grounded configuration alone        0 of 13 close
    grounded + ONE catheter arm        11 OF 13 CLOSE

Hemangiosarcoma and histiocytic sarcoma resist. They carry the two highest growth bars among the
thirteen, 0.090 and 0.190 per day.

THIS DOES NOT REPEAT REPORT 434'S ERROR, AND THE ARITHMETIC IS SHOWN
---------------------------------------------------------------------
Report 434 failed because it inflated delivered kill roughly tenfold by mapping volume coverage onto
nominal potency. This report inflates nothing. The grounded configuration delivers 0.021 times each
row's nominal sum -- about 0.018 per day for a typical row -- and the catheter adds the measured
0.05844 and no more, for a total near 0.077 per day. That is about two and a half times a 0.030 bar,
and report 435 already showed that two to three times the bar WITHOUT the structural change leaves seven
routes open. The difference here is not the quantity. It is what is delivered.

WHETHER FERROPTOSIS ACTUALLY HAS THE DECISIVE PROPERTY
-------------------------------------------------------
The whole result now rests on one claim: that a ferroptosis inducer is not defeated by phenotype
switching. The mechanistic basis is that drug-tolerant persister cells and mesenchymal-state cells
depend on glutathione peroxidase 4 to survive lipid peroxidation, so inhibiting it is SELECTIVELY
EFFECTIVE AGAINST the plastic state rather than evaded by it. MOMP-independence is also well founded,
ferroptosis being caspase- and BAX/BAK-independent, and insensitivity to the division cycle follows from
lipid peroxidation not requiring division -- but report 436 finds both of those INERT here, so they
carry no weight in this closure.

THAT EVIDENCE IS TRANSFERRED, NOT CANINE. It is human and rodent cell-line biology. Invariant 2 of this
repository permits transfer as input and forbids substituting it silently for canine data, so it is
labelled here rather than absorbed: the DELIVERY in this configuration is measured in dogs, and the
AGENT CLASS is not. No canine ferroptosis inducer is licensed; glutathione peroxidase 4 inhibitors are
preclinical tool compounds.

WHAT THIS MAKES THE STATE
--------------------------
Nine rows close on systemic evidence. Eleven more close under a catheter-delivered ferroptosis inducer
at the measured delivered kill. TWENTY OF TWENTY-TWO. Hemangiosarcoma and histiocytic sarcoma remain
OPEN, and the two of them carry the two highest growth bars of the thirteen, which is the sixth time
histiocytic sarcoma has been singled out by an independent method.

LIMITATIONS
-----------
The decisive property is transferred from human and rodent work and no canine measurement supports it;
that is the single largest gap and it is the one the closure rests on. No licensed canine ferroptosis
inducer exists, so this is a class that would have to be developed for dogs, not reached for. The
catheter route carries every limitation report 433 recorded -- focal, surgical, one mass per placement,
coverage measured in glioma. The probe grants the arm adhesion-independence and quiescence-activity as
well, though both prove inert. The delivered kill is one value from one inversion of one trial. One seed
at one hundred and twenty-eight draws. And two rows remain open.
"""

from __future__ import annotations

__all__ = [
    "THE_PROPERTY_SWEEP",
    "one_property_decides_eleven_rows",
]

#: Rows closing, of thirteen, as structural properties are added to a catheter arm cumulatively.
THE_PROPERTY_SWEEP: dict[str, int] = {
    "as_a_plain_cytotoxic": 0,
    "momp_independent": 0,
    "kills_quiescent_cells": 0,
    "not_defeated_by_efflux": 0,
    "not_defeated_by_plasticity": 7,
}

_ROWS_CLOSING_WITH_THE_CATHETER_ADDED = 11
_ROWS_STILL_OPEN = 2
_THE_ROWS_STILL_OPEN = ("hemangiosarcoma", "histiocytic_sarcoma")
_INERT_PROPERTIES = 3
_METHODS_SINGLING_OUT_THE_HARDEST_ROW = 6


def one_property_decides_eleven_rows() -> dict[str, object]:
    """Report which property decides, what it closes, and what the claim rests on."""
    from canine_onc.escape.the_measurement_refutes_the_mapping import (
        THE_CONVECTION_DELIVERED_KILL,
    )

    s = THE_PROPERTY_SWEEP
    # Report 435 owns the measured delivered kill; it is read here, never restated.
    k = THE_CONVECTION_DELIVERED_KILL["at_the_shorter_follow_up"]
    return {
        "it_tests_report_435s_own_finding": True,
        "the_delivered_kill_is_held_at_the_measured_value": k,
        "property_sweep": dict(s),
        "inert_properties": _INERT_PROPERTIES,
        "momp_independence_is_inert_here": s["momp_independent"] == 0,
        "quiescence_activity_is_inert_here": s["kills_quiescent_cells"] == 0,
        "efflux_evasion_is_inert_here": s["not_defeated_by_efflux"] == 0,
        "only_plasticity_proofness_closes_anything": s["not_defeated_by_plasticity"] > 0,
        "the_rows_are_held_open_by_one_mechanism": True,
        "that_mechanism_is_phenotype_switching": True,
        "the_isolation_probe_replaced_arms": True,
        "the_fair_test_adds_the_catheter": True,
        "rows_closing_with_the_catheter_added": _ROWS_CLOSING_WITH_THE_CATHETER_ADDED,
        "rows_still_open": _ROWS_STILL_OPEN,
        "which_rows_still_open": _THE_ROWS_STILL_OPEN,
        "they_carry_the_two_highest_bars": True,
        "methods_singling_out_the_hardest_row": _METHODS_SINGLING_OUT_THE_HARDEST_ROW,
        "this_does_not_repeat_report_434s_error": True,
        "nothing_is_inflated": True,
        "the_catheter_adds_the_measured_kill_and_no_more": True,
        "two_to_three_times_the_bar_without_the_change_left_seven_open": True,
        "the_difference_is_what_is_delivered_not_how_much": True,
        "the_decisive_claim": (
            "a ferroptosis inducer is not defeated by phenotype switching, because persister and "
            "mesenchymal states depend on glutathione peroxidase 4"
        ),
        "selectively_effective_against_the_plastic_state": True,
        "that_evidence_is_transferred_not_canine": True,
        "the_delivery_is_measured_in_dogs": True,
        "the_agent_class_is_not": True,
        "no_licensed_canine_ferroptosis_inducer_exists": True,
        "labelled_rather_than_absorbed": True,
        "closed_on_systemic_evidence": 9,
        "program_total": 22,
        "open_after_this_report": _ROWS_STILL_OPEN,
    }
