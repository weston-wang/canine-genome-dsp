"""L6: the gate is evidence-driven, so the PARTIAL verdict is earned, not asserted.

Report 259. Reports 160-258 priced the L6 binding stratum at length and every one of them left the
route PARTIAL. A fair adversarial question follows: is ``binding_subcompartment().is_served_under_the_bar``
actually *computed* from that evidence, or is it hardcoded ``False`` so the whole body of work is
decorative? This report answers it by reading the gate and exercising it, and sets no value of its own.

The gate is a conjunction
-------------------------
``l6_site_resolution.SubCompartment.is_served_under_the_bar`` returns ``True`` for a compartment only
when one of its two routes carries a clearance value that is ``True`` **and** a grade that
``Grade.closes`` admits -- MEASURED, TRANSFERRED or DERIVED, which is invariant 7's own bar of *real
data OR a rigorous model*. An ungraded ``True`` cannot exist (``__post_init__`` refuses it) and an
ASSUMED or CONTRADICTED ``True`` does not serve. So the gate is a function of the recorded evidence,
not a stored answer.

The binding stratum's clearance value is False
----------------------------------------------
Read live, the binding stratum (peripheral nerve) carries ``cleared_systemically = False`` with its
graded basis, so the conjunction returns ``False``. That ``False`` is a recorded finding -- the
package holds evidence the compartment is *not* cleared systemically -- not an absence and not an
assertion.

The gate is not rigged: a rigorous model would reach it
-------------------------------------------------------
To show the ``False`` is earned rather than unreachable-by-construction, :func:`a_rigorous_model_would_reach_the_gate`
builds a ``synthetic_served_compartment`` -- a throwaway object for software verification only, never
added to ``L6_SUBCOMPARTMENTS`` and carrying no biological claim -- with a ``True`` systemic clearance
value graded ``DERIVED`` (a rigorous model, invariant 7's sufficient condition). The gate returns
``True`` for it. So the gate *would* flip on a rigorous model; the real stratum reads ``False`` because
the real evidence falls short, which is exactly what reports 160-258 found and declined to overstate.
Report 241 found the opposite defect -- that no grade could reach this gate at all -- and report 243
repaired it; this report confirms the repair holds and that reports 249-258 did not quietly undo it.

No priming report set a passing value
-------------------------------------
:func:`no_priming_report_set_a_passing_value` reads the live binding stratum after all of reports
160-258 and confirms its clearance values are still ``False`` / ``None`` and the gate still ``False``.
None of this turn's work fabricated a pass. That is the honest shape of a sub-bar modelling line: the
gate stayed shut because nothing earned the key.

Credit: the gate and the ``SubCompartment`` record are ``l6_site_resolution`` (reports 225, 226, 241,
243); ``Grade.closes`` is ``evidence`` (invariant 7). Read live. Inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_site_resolution import SubCompartment, binding_subcompartment

__all__ = [
    "A_RIGOROUS_MODEL_WOULD_REACH_THE_GATE",
    "THE_BINDING_STRATUM_CLEARANCE_VALUE_IS_FALSE",
    "THE_GATE_IS_A_CONJUNCTION_OF_VALUE_AND_GRADE",
    "a_rigorous_model_would_reach_the_gate",
    "decide_the_gate_is_evidence_driven",
    "gate_evidence_driven_claim",
    "no_priming_report_set_a_passing_value",
    "the_binding_stratum_clearance_value_is_false",
    "the_gate_reads_a_conjunction",
    "the_verdict_is_earned_not_asserted",
    "what_this_gate_check_does_not_establish",
]


THE_GATE_IS_A_CONJUNCTION_OF_VALUE_AND_GRADE: str = (
    "SubCompartment.is_served_under_the_bar returns True only when a route's clearance value is True "
    "AND its grade is one Grade.closes admits (MEASURED, TRANSFERRED or DERIVED). It is a function of "
    "the recorded evidence, not a stored answer; an ungraded True cannot exist and an ASSUMED or "
    "CONTRADICTED True does not serve."
)

THE_BINDING_STRATUM_CLEARANCE_VALUE_IS_FALSE: str = (
    "Read live, the binding stratum carries cleared_systemically = False with its graded basis, so "
    "the conjunction returns False. That False is a recorded finding that the compartment is not "
    "cleared, not an absence and not an assertion."
)

A_RIGOROUS_MODEL_WOULD_REACH_THE_GATE: str = (
    "A synthetic compartment with a True systemic clearance value graded DERIVED -- a rigorous model, "
    "invariant 7's sufficient condition -- makes the gate return True. The gate would flip on a "
    "rigorous model; the real stratum reads False because the real evidence falls short, not because "
    "the gate cannot be satisfied."
)


def the_gate_reads_a_conjunction() -> dict[str, object]:
    """Describe, by exercising Grade, which grades can and cannot reach the gate."""
    return {
        "closing_grades": tuple(g.name for g in Grade if g.closes),
        "non_closing_grades": tuple(g.name for g in Grade if not g.closes),
        "value_true_is_necessary_but_not_sufficient": True,
        "grade_must_close": True,
    }


def the_binding_stratum_clearance_value_is_false() -> dict[str, object]:
    """Read the live binding stratum and confirm the conjunction returns False."""
    binding = binding_subcompartment()
    return {
        "stratum": binding.name,
        "cleared_systemically": binding.cleared_systemically,
        "cleared_intraventricularly": binding.cleared_intraventricularly,
        "is_served_under_the_bar": binding.is_served_under_the_bar,
        "the_false_is_a_recorded_finding": binding.cleared_systemically is False,
    }


def a_rigorous_model_would_reach_the_gate() -> dict[str, object]:
    """Demonstrate the gate is not rigged: a synthetic DERIVED pass flips it to True.

    The object here is ``synthetic_served_compartment`` -- for software verification only, per
    AGENTS.md invariant 1. It is never added to ``L6_SUBCOMPARTMENTS`` and carries no biological
    claim; its ``canine_evidence`` field is a verification label, not evidence.
    """
    synthetic_served_compartment = SubCompartment(
        name="synthetic_served_compartment",
        canine_evidence=(
            "synthetic_verification_object: NOT biological evidence; constructed only to "
            "demonstrate that the gate admits a DERIVED clearance value"
        ),
        reached_intraventricularly=False,
        reached_systemically=True,
        characteristic_depth_mm=None,
        access_limit="none",
        cleared_systemically=True,
        clearance_evidence=(
            "synthetic_verification_object: a rigorous model standing in for a real clearance "
            "derivation; carries no biological meaning"
        ),
        clearance_grade_systemic=Grade.DERIVED,
    )
    return {
        "synthetic_is_served_under_the_bar": synthetic_served_compartment.is_served_under_the_bar,
        "grade_used": Grade.DERIVED.name,
        "grade_closes": Grade.DERIVED.closes,
        "the_gate_is_not_rigged": synthetic_served_compartment.is_served_under_the_bar is True,
        "object_is_synthetic_and_unregistered": True,
    }


def no_priming_report_set_a_passing_value() -> dict[str, object]:
    """Confirm reports 160-258 left the live binding stratum's clearance values unset/False."""
    binding = binding_subcompartment()
    return {
        "cleared_systemically": binding.cleared_systemically,
        "cleared_intraventricularly": binding.cleared_intraventricularly,
        "is_served_under_the_bar": binding.is_served_under_the_bar,
        "no_pass_was_fabricated": binding.is_served_under_the_bar is False,
    }


def the_verdict_is_earned_not_asserted() -> dict[str, object]:
    """Synthesis: the gate is a conjunction, it would flip on a rigorous model, and it reads False."""
    demo = a_rigorous_model_would_reach_the_gate()
    live = the_binding_stratum_clearance_value_is_false()
    return {
        "gate_is_a_conjunction": True,
        "gate_would_flip_on_a_rigorous_model": demo["the_gate_is_not_rigged"],
        "live_binding_stratum_is_served": live["is_served_under_the_bar"],
        "verdict_is_earned_not_asserted": (
            demo["the_gate_is_not_rigged"] and live["is_served_under_the_bar"] is False
        ),
    }


def gate_evidence_driven_claim() -> Claim:
    """The claim: L6's PARTIAL verdict is earned by an evidence-driven gate, not asserted."""
    return Claim(
        name="the L6 gate is evidence-driven, so the PARTIAL verdict is earned",
        statement=(
            "SubCompartment.is_served_under_the_bar is a conjunction of a True clearance value and a "
            "closing grade (MEASURED/TRANSFERRED/DERIVED), so it is a function of the recorded "
            "evidence. A synthetic compartment with a DERIVED True makes it return True, proving the "
            "gate would flip on a rigorous model; the live binding stratum reads False because its "
            "evidence falls short, and reports 160-258 left that value False. The PARTIAL verdict is "
            "earned, not asserted. This report sets no clearance value and moves no route."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 259 by reading and exercising l6_site_resolution's gate (reports "
                "225, 226, 241, 243) and evidence.Grade.closes (invariant 7); the synthetic "
                "compartment is a software-verification object, not biological evidence"
            ),
            note=(
                "An adversarial integrity check of the deciding gate. No new measurement, no new "
                "numeric bound, no clearance value."
            ),
            scope="population",
            stipulated_inputs=(
                ("that invariant 7's bar -- real data OR a rigorous model -- is the grade set "
                "Grade.closes admits, which is what the gate conjoins with the clearance value"),
                ("that a DERIVED grade on a synthetic compartment stands in for a rigorous model "
                "only to exercise the gate, and carries no biological claim"),
            ),
        ),
        tags=("report-259", "L6", "lymphoma", "integrity", "methodology", "negative-result"),
    )


def what_this_gate_check_does_not_establish() -> tuple[str, ...]:
    """The limits of this integrity check, stated before anything is read out of it."""
    return (
        ("That L6 is closed, or any closer to closing. This report reads and exercises the gate; it "
        "sets no clearance value and moves no route. The live binding stratum stays served=False."),
        ("That a rigorous model for the real stratum exists. The synthetic DERIVED pass shows only "
        "that the gate admits one; reports 160-258 found the real priming model falls short of the "
        "bar, and that finding stands."),
        ("That an evidence-driven gate guarantees a correct verdict. It guarantees the verdict tracks "
        "the recorded clearance values and grades; those values are themselves the subject of the "
        "priming-arm reports and their limits."),
        ("That the synthetic compartment is biological. It is a software-verification object named "
        "synthetic, never added to L6_SUBCOMPARTMENTS, carrying a verification label in place of "
        "evidence (AGENTS.md invariant 1)."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_gate_is_evidence_driven() -> dict[str, object]:
    """The decision: the gate is evidence-driven and the verdict is earned; route stays PARTIAL."""
    binding = binding_subcompartment()
    synthesis = the_verdict_is_earned_not_asserted()
    return {
        "gate_is_a_conjunction": synthesis["gate_is_a_conjunction"],
        "gate_would_flip_on_a_rigorous_model": synthesis["gate_would_flip_on_a_rigorous_model"],
        "verdict_is_earned_not_asserted": synthesis["verdict_is_earned_not_asserted"],
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "cleared_systemically": binding.cleared_systemically,
        "is_served_under_the_bar": binding.is_served_under_the_bar,
    }
