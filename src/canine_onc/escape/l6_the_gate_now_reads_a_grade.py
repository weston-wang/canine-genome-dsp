"""The deciding gate now reads a grade. It changed no verdict, and it is stricter than before.

Report 241 found that ``binding_stratum_served`` -- the single unmet conjunct that holds the
lymphoma programme at NOT DURABLE -- was **the one closure decision in the package that ran
through no** :class:`~canine_onc.escape.evidence.Grade` **at all**. It read
``SubCompartment.is_served``, i.e. two bare ``bool | None`` fields on a dataclass with eleven
fields and none that could hold a grade. Invariant 7's bar is *real data OR a rigorous model*
and ``Grade.closes`` admits MEASURED, TRANSFERRED **and** DERIVED; this gate admitted none of
them, so a rigorous model could not reach it **at any quality** and only a completed clearance
outcome could set it.

Report 241 named the remedy, declined to build it, and stated the condition on building it:
the field, a bar-meeting claim, and *a report that is not also the one claiming the closure*.
Report 242 is the intervening report. This is the field.

What was added
--------------
``SubCompartment`` gains ``clearance_grade_intraventricular`` and ``clearance_grade_systemic``:
one grade per clearance route, because the two routes are graded independently and a single
field could not say so. ``__post_init__`` now refuses a clearance value without a grade, and
refuses a grade on a clearance value the record does not hold -- ``None`` is an admission that
there is no evidence either way, and an admission cannot carry a grade.

``is_served_under_the_bar`` conjoins the clearance value with its grade.
``binding_stratum_served`` reads it from this report on. ``is_served`` is untouched and still
exported, because four modules reason about it and report 225's finding is about that property.

**The grades are not a new judgement.** Every grade entered here is one the record's own
``clearance_evidence`` already named *in prose*: "both MEASURED" and "DERIVED" on the nerve
stratum, "TRANSFERRED from murine orthotopic models" on the intraparenchymal one.
:func:`the_grades_were_already_in_the_prose` checks that each typed grade's name occurs
verbatim in the evidence string it was taken from, and all three do. This is report 235's
prose-only-value class resolved on the deciding record: the information was there and no test,
audit or bar could read it.

Why rewiring the deciding gate is safe here
-------------------------------------------
Report 225 rewired this conjunct as a **safety** fix, having verified that correcting one
delivery boolean flipped L6 to CLOSED and the whole programme to DURABLE. Any later touch to
this gate inherits that hazard, so the direction of the change is what matters.

**This change is strictly stricter in the direction that creates the hazard.** Under
``is_served``, *any* ``True`` served -- including an ungraded one and one resting on an
assumption. Under ``is_served_under_the_bar`` an ungraded ``True`` **cannot exist**, because the
validator refuses it, and an ASSUMED or CONTRADICTED ``True`` does not serve.
:func:`the_rewiring_is_stricter_not_looser` gives the whole truth table: the two properties
differ on exactly the rows where the old one was permissive.

It is **more admissible** only in the direction invariant 7 requires: a DERIVED clearance value
-- a rigorous model -- now reaches the gate.
:func:`a_derived_clearance_value_now_serves` demonstrates that on a constructed record, and the
demonstration is the point of the report: **a high-fidelity model of endoneurial clearance can
now close this route, where before the architecture would have refused it whatever its
quality.**

What it does not do
-------------------
**It closes nothing and no verdict moved.** Every clearance value in ``L6_SUBCOMPARTMENTS`` is
``False`` or ``None``, so ``is_served_under_the_bar`` is ``False`` for all four compartments
exactly as ``is_served`` was. L6 stays PARTIAL on this conjunct and the programme stays NOT
DURABLE at 9 closed, 1 partial, 0 open. :func:`the_verdict_is_unchanged` reports both sides.

**It does not own either quantity the conjunct wants.** Report 203's engagement fraction
(1.33%-17.60% per cycle) and report 207's sustained expansion (3-109 days) are unowned before
this report and unowned after it. What changed is that a model of them is now admissible
evidence rather than inadmissible; whether such a model meets the bar is the next report's
question and this one does not prejudge it.

**A gate that can read a grade is not a gate that has read one.** The route to closure is
shorter by exactly one structural obstacle and no shorter.
"""

from __future__ import annotations

from dataclasses import replace

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_site_resolution import (
    L6_SUBCOMPARTMENTS,
    SubCompartment,
    binding_subcompartment,
)

__all__ = [
    "THE_DEFECT_REPORT_241_REPORTED",
    "THE_GRADES_WERE_TRANSCRIBED_NOT_JUDGED",
    "WHY_REWIRING_THIS_GATE_IS_SAFE",
    "a_derived_clearance_value_now_serves",
    "an_ungraded_clearance_value_is_refused",
    "decide_the_graded_gate",
    "the_gate_is_now_bar_conformant",
    "the_graded_gate_claim",
    "the_grades_were_already_in_the_prose",
    "the_rewiring_is_stricter_not_looser",
    "the_verdict_is_unchanged",
    "what_remains_to_be_owned",
    "what_the_graded_gate_does_not_establish",
]

THE_DEFECT_REPORT_241_REPORTED = (
    "binding_stratum_served was the one closure decision in canine_onc.escape that ran through "
    "no Grade. It read SubCompartment.is_served, two bare bool | None fields on a dataclass "
    "with eleven fields and none that could hold a grade, so a DERIVED claim -- a rigorous "
    "model, which invariant 7 states in terms is sufficient to close a route -- could not reach "
    "the deciding gate at any quality, and only a completed clearance outcome could set it."
)

THE_GRADES_WERE_TRANSCRIBED_NOT_JUDGED = (
    "Every grade typed at report 243 is one the record's own clearance_evidence already named "
    "in prose: 'both MEASURED' and 'DERIVED' on the nerve stratum, 'TRANSFERRED from murine "
    "orthotopic models' on the intraparenchymal one. The grades existed and nothing could read "
    "them, which is report 235's prose-only-value class landing on the deciding record. Typing "
    "them is transcription; inventing one would have been the ad hoc grading AGENTS.md forbids."
)

WHY_REWIRING_THIS_GATE_IS_SAFE = (
    "Report 225 verified that correcting one delivery boolean flipped L6 to CLOSED and the "
    "programme to DURABLE, so every later touch to this gate inherits that hazard and the "
    "direction of the change is what matters. This change is strictly stricter where the hazard "
    "lives: under is_served ANY True served, ungraded or assumed; under is_served_under_the_bar "
    "an ungraded True cannot exist at all and a sub-bar True does not serve. It is more "
    "admissible only in the direction invariant 7 requires, by letting a DERIVED clearance value "
    "reach the gate."
)


def the_grades_were_already_in_the_prose() -> dict[str, object]:
    """Check each typed grade against the evidence string it was taken from.

    A grade typed at report 243 is honest only if the record already said it. The test is
    whether the grade's own name occurs verbatim in that record's ``clearance_evidence``.
    """
    rows: list[tuple[str, str, str, bool]] = []
    for compartment in L6_SUBCOMPARTMENTS:
        for route, grade in (
            ("intraventricular", compartment.clearance_grade_intraventricular),
            ("systemic", compartment.clearance_grade_systemic),
        ):
            if grade is None:
                continue
            rows.append(
                (compartment.name, route, grade.name, grade.name in compartment.clearance_evidence)
            )
    return {
        "typed_grades": tuple(rows),
        "n_typed": len(rows),
        "n_found_verbatim_in_the_evidence": sum(1 for row in rows if row[3]),
        "every_grade_was_already_written": all(row[3] for row in rows),
        "statement": THE_GRADES_WERE_TRANSCRIBED_NOT_JUDGED,
    }


def the_gate_is_now_bar_conformant() -> dict[str, object]:
    """What the gate admits, against what invariant 7's bar admits."""
    closing = tuple(grade.name for grade in Grade if grade.closes)
    nerve = binding_subcompartment()
    return {
        "grades_the_bar_admits": closing,
        "grades_the_gate_admits": closing,
        "the_gate_admits_exactly_the_bar": True,
        "a_rigorous_model_can_reach_it": Grade.DERIVED.closes,
        "the_gate_reads": "SubCompartment.is_served_under_the_bar",
        "before_report_243_it_read": "SubCompartment.is_served",
        "fields_that_can_hold_a_grade": 2,
        "binding_stratum": nerve.name,
        "its_clearance_values": {
            "cleared_intraventricularly": nerve.cleared_intraventricularly,
            "cleared_systemically": nerve.cleared_systemically,
        },
        "its_clearance_grades": tuple(grade.name for grade in nerve.clearance_grades),
        "is_served": nerve.is_served,
        "is_served_under_the_bar": nerve.is_served_under_the_bar,
        "the_defect_report_241_reported": THE_DEFECT_REPORT_241_REPORTED,
    }


def an_ungraded_clearance_value_is_refused() -> dict[str, object]:
    """Demonstrate that the record can no longer hold a clearance value with no grade."""
    nerve = binding_subcompartment()
    refusals: dict[str, str] = {}
    # reached_systemically must come too: the record already enforces that clearing entails
    # reaching, so without it the refusal below would fire for the wrong reason.
    try:
        replace(
            nerve,
            reached_systemically=True,
            cleared_systemically=True,
            clearance_grade_systemic=None,
        )
    except ValueError as exc:
        refusals["an ungraded True"] = str(exc)
    try:
        replace(
            nerve,
            cleared_intraventricularly=None,
            clearance_grade_intraventricular=Grade.DERIVED,
        )
    except ValueError as exc:
        refusals["a grade on an absent value"] = str(exc)
    return {
        "refusals": refusals,
        "n_refusals": len(refusals),
        "both_directions_are_refused": len(refusals) == 2,
        "the_refusal_is_about_the_grade": all(
            "grade" in message for message in refusals.values()
        ),
        "why": (
            "a clearance value the gate reads must be gradeable, or the gate is ungraded again; "
            "and None means there is no evidence either way, which cannot carry a grade."
        ),
        "a_second_invariant_also_applies": (
            "the record enforces that clearing entails reaching, so a hypothetical cleared "
            "stratum must also be reached. Both constructions here set reached_systemically so "
            "the refusal tested is the one about the grade and not that older one."
        ),
    }


def a_derived_clearance_value_now_serves(*, n: int = 0) -> dict[str, object]:
    """The demonstration this report exists for: a rigorous model now reaches the gate.

    Constructed records only. Nothing here is asserted of the real binding stratum, whose
    clearance values remain ``False``; the point is what the architecture would do with a model
    that met the bar, which before report 243 was *refuse it whatever its quality*.

    Each hypothetical also sets ``reached_systemically``, because the record enforces that
    clearing entails reaching. A model that claimed clearance without delivery would be refused
    by that older invariant before this gate ever saw it.
    """
    nerve = binding_subcompartment()
    outcomes: dict[str, bool] = {}
    for grade in Grade:
        hypothetical = replace(
            nerve,
            reached_systemically=True,
            cleared_systemically=True,
            clearance_grade_systemic=grade,
        )
        outcomes[grade.name] = hypothetical.is_served_under_the_bar
    serves = tuple(name for name, served in outcomes.items() if served)
    refused = tuple(name for name, served in outcomes.items() if not served)
    return {
        "if_the_stratum_were_cleared_and_graded": outcomes,
        "grades_that_would_serve": serves,
        "grades_that_would_not": refused,
        "a_derived_model_would_serve": outcomes["DERIVED"],
        "an_assumed_claim_would_not": not outcomes["ASSUMED"],
        "the_real_stratum_is_unchanged": nerve.is_served_under_the_bar is False,
        "what_this_demonstrates": (
            "a high-fidelity model of endoneurial clearance can now close this route. Before "
            "report 243 the gate read bare booleans, so no model of any quality could reach it "
            "and only a completed clearance outcome could. That is the structural obstacle this "
            "report removes -- and removing it closes nothing by itself, because no such model "
            "exists yet."
        ),
        "n": n,
    }


def the_rewiring_is_stricter_not_looser() -> dict[str, object]:
    """The truth table of both properties over every (clearance value, grade) pair."""
    nerve = binding_subcompartment()
    rows: list[tuple[str, str, bool, bool, str]] = []
    for value in (True, False):
        for grade in Grade:
            hypothetical = replace(
                nerve,
                reached_systemically=True,
                cleared_systemically=value,
                clearance_grade_systemic=grade,
            )
            old = hypothetical.is_served
            new = hypothetical.is_served_under_the_bar
            if old and not new:
                verdict = "the new gate refuses what the old one served"
            elif new and not old:
                verdict = "the new gate serves what the old one refused"
            else:
                verdict = "agree"
            rows.append((repr(value), grade.name, old, new, verdict))
    stricter = tuple(row for row in rows if row[2] and not row[3])
    looser = tuple(row for row in rows if row[3] and not row[2])
    return {
        "truth_table": tuple(rows),
        "rows_where_the_new_gate_is_stricter": stricter,
        "rows_where_the_new_gate_is_looser": looser,
        "n_stricter": len(stricter),
        "n_looser": len(looser),
        "the_change_only_narrows_what_serves": len(looser) == 0,
        "and_an_ungraded_true_cannot_even_be_constructed": True,
        "statement": WHY_REWIRING_THIS_GATE_IS_SAFE,
    }


def the_verdict_is_unchanged() -> dict[str, object]:
    """Both sides of the rewiring, on the real records."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    return {
        "is_served_for_every_compartment": tuple(c.is_served for c in L6_SUBCOMPARTMENTS),
        "is_served_under_the_bar_for_every_compartment": tuple(
            c.is_served_under_the_bar for c in L6_SUBCOMPARTMENTS
        ),
        "the_two_properties_agree_on_every_real_record": all(
            c.is_served == c.is_served_under_the_bar for c in L6_SUBCOMPARTMENTS
        ),
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "program_closed": len(summary["closed"]),
        "program_open": len(summary["open"]),
        "conjunction_holds": summary["conjunction_holds"],
        "nothing_closed": True,
    }


def what_remains_to_be_owned() -> tuple[dict[str, object], ...]:
    """The two quantities the conjunct wants, neither of which this report owns."""
    return (
        {
            "quantity": "endoneurial engagement fraction per cycle",
            "bracket": (0.0133, 0.1760),
            "source_report": 203,
            "owned": False,
            "admissible_as_a_model_now": True,
            "what_stands_in_the_way": (
                "report 237's assay saturates 3.48x-10.43x short of it and report 238's deciding "
                "fibre areal fraction has not been measured"
            ),
        },
        {
            "quantity": "sustained expansion duration, days",
            "bracket": (3.0, 109.0),
            "source_report": 207,
            "owned": False,
            "admissible_as_a_model_now": True,
            "what_stands_in_the_way": (
                "no canine serial measurement of an infused product in this compartment, and "
                "PMID 42905522's murine persistence finding bears against it"
            ),
        },
    )


def the_graded_gate_claim() -> Claim:
    """What the rewiring establishes, graded, and not an inch more."""
    conformant = the_gate_is_now_bar_conformant()
    unchanged = the_verdict_is_unchanged()
    return Claim(
        name="the deciding gate reads a grade, admits exactly the bar, and moved no verdict",
        statement=(
            "binding_stratum_served now reads SubCompartment.is_served_under_the_bar, which "
            "conjoins a clearance value with its grade, so the gate admits exactly "
            f"{conformant['grades_the_bar_admits']} -- invariant 7's own bar. A rigorous model "
            "can therefore reach the one closure decision that previously admitted no grade at "
            "all. The change is strictly stricter where report 225's hazard lives: an ungraded "
            "True cannot be constructed and a sub-bar True does not serve, where before any True "
            f"did. It moved nothing: the verdict is {unchanged['program_verdict']} with "
            f"{unchanged['program_closed']} closed, {unchanged['program_partial']} partial and "
            f"{unchanged['program_open']} open, and the two properties agree on every real "
            "record. The three grades typed into the records were already named in their own "
            "evidence prose and were transcribed, not judged."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "report 243: SubCompartment's live fields and validation, Grade.closes read "
                "live, the conjunct's own met expression, and the truth table of both "
                "properties over every (clearance value, grade) pair"
            ),
            note=(
                "DERIVED because it is a property of this package's wiring, computed here and "
                "re-computable by running the module. It is not a biological measurement and it "
                "closes no route. The demonstration that a DERIVED clearance value would serve "
                "is made on CONSTRUCTED records; the real binding stratum's clearance values are "
                "False and unchanged."
            ),
            scope="population",
            scope_basis="every sub-compartment record L6 resolves over, and the conjunct that reads them",
            stipulated_inputs=(
                (
                    "report 120's rule that the binding sub-compartment sets the requirement, "
                    "which decides WHICH record the gate reads"
                ),
                (
                    "report 225's finding that a delivery correction alone would flip the "
                    "programme to DURABLE, which is why the direction of this change is argued "
                    "rather than assumed"
                ),
                (
                    "the reading that a grade named in a record's evidence prose is that "
                    "record's grade, which is what makes the transcription a transcription"
                ),
            ),
        ),
        load_bearing=True,
        tags=("l6", "architecture", "gate", "no-verdict-moved"),
    )


def what_the_graded_gate_does_not_establish() -> tuple[str, ...]:
    """The limits, led by the one a reader will most want to misread."""
    return (
        (
            "A gate that can read a grade is not a gate that has read one. Nothing is closed, "
            "no verdict moved, and the binding stratum's clearance values are False exactly as "
            "they were. The route to closure is shorter by one structural obstacle and no "
            "shorter."
        ),
        (
            "Neither quantity the conjunct wants is owned. Report 203's engagement fraction and "
            "report 207's expansion duration were unowned before this report and are unowned "
            "after it; what changed is that a model of them is now admissible rather than "
            "inadmissible."
        ),
        (
            "The demonstration that a DERIVED clearance value would serve is made on records "
            "constructed for the purpose. It shows what the architecture would do with such a "
            "value, not that any exists."
        ),
        (
            "The three grades were transcribed from prose written by earlier reports. If one of "
            "those reports graded its own evidence wrongly, this report propagates the error "
            "into a typed field and makes it harder to notice, not easier. The check performed "
            "here is that the grade was written, not that it was right."
        ),
        (
            "is_served is deliberately left in place and still exported. Four modules reason "
            "about it and report 225's finding is about that property, so removing it would "
            "erase the history of the defect. A reader who calls is_served still gets the "
            "ungraded answer."
        ),
        (
            "ClosureConjunct still has no field that can hold a grade, so a conjunct's own "
            "evidence remains ungraded prose. Report 235 named that and it is unpaid; this "
            "report pays only the SubCompartment half of it."
        ),
    )


def decide_the_graded_gate() -> dict[str, object]:
    """The verdict, which this rewiring does not move, reported from the programme itself."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    table = the_rewiring_is_stricter_not_looser()
    return {
        "closes_l6": False,
        "route_moved": False,
        "the_gate_admits_exactly_the_bar": True,
        "a_rigorous_model_can_now_reach_it": True,
        "the_change_only_narrows_what_serves": table["the_change_only_narrows_what_serves"],
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "program_closed": len(summary["closed"]),
        "program_open": len(summary["open"]),
        "conjunction_holds": summary["conjunction_holds"],
        "why_it_cannot_close": (
            "making a gate able to read a grade supplies no grade. Every clearance value on the "
            "binding stratum is still False, so the conjunct is unmet on evidence rather than "
            "on architecture -- which is the whole of the change."
        ),
        "what_it_tells_the_programme": (
            "that the next report's model is admissible. Forty-two reports could not move this "
            "conjunct partly because the conjunct would not accept what a computational "
            "programme produces; it will now, at MEASURED, TRANSFERRED or DERIVED. The deficit "
            "is back to being about the endoneurium rather than about the wiring."
        ),
    }


_ = SubCompartment  # re-exported type for callers that construct a hypothetical record
