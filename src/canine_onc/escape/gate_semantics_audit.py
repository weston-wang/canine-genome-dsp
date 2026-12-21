"""Report 241: the deciding predicate is stricter than the bar, and loosening it closes nothing.

Why this report exists
----------------------
Forty-odd reports have attacked L6's last conjunct and none has closed it. Report 231 asked the
adjacent question -- whether L6's requirements are the ones its siblings were held to -- and found
that eight routes rest on a magnitude argument while exactly one is additionally passed through the
conjunct gate. That was gate **parity**. Report 225 named a second audit, gate **semantics**, and did
not build it: whether the gate, as wired, asks for the same kind of thing invariant 7 asks for.

This report builds it, and the answer has two halves that point in opposite directions.

Half one: the gate is stricter than the bar
-------------------------------------------
Invariant 7's bar is *real data OR a rigorous model*, implemented in `evidence.meets_bar`, and
`Grade.closes` is true for MEASURED, TRANSFERRED **and DERIVED**. Every closure decision in this
package runs a `Claim` through that bar -- except one.

(**CORRECTED AT REPORT 243: the defect described below was repaired. `SubCompartment` now
carries a typed grade per clearance route and `binding_stratum_served` reads
`is_served_under_the_bar`, so the gate admits exactly the bar. The repair moved no verdict,
which is what this report's second half predicted. The description below is kept because it is
what made the repair necessary.**)

`binding_stratum_served` read `SubCompartment.is_served`, which is
`bool(cleared_intraventricularly) or bool(cleared_systemically)`. Those two fields are bare
``bool | None``. **`SubCompartment` has no grade field at all**; the only justification it carries is
a prose string, `clearance_evidence`, which nothing types and nothing grades.

So the predicate that decides the entire programme verdict is the one closure decision in the package
that does not run through `Grade`. A DERIVED claim -- a rigorous model, which invariant 7 says in
terms is sufficient to close a route -- **cannot reach this gate at any quality**, because there is no
field to put it in. In practice only a completed clearance observation can set the boolean True, and
a completed clearance observation is an outcome rather than a mechanism. That is a stricter demand
than invariant 7 makes, and it is the structural reason a computational programme has not moved this
conjunct: the conjunct does not accept computation as a kind of evidence.

This is the same defect class report 235 named for `ClosureConjunct` -- an ungraded refutation -- now
shown to sit on the decisive gate rather than on a peripheral one.

Half two: and loosening it would close nothing
-----------------------------------------------
The obvious next thought is that the gate is therefore the thing holding L6, and that a
bar-conformant gate would let a rigorous model close it. **It would not**, and this is the finding
that matters.

Under the bar-conformant reading, the conjunct is met by a named mechanism with bar-meeting evidence
for what its own `what_would_meet_it` asks: a demonstrated reach into the endoneurium. Reports 203 and
207 already reduced that to two quantities -- an engagement fraction of 1.33% to 17.60% per cycle for
a MOMP-independent cellular effector, and a sustained expansion of 3 to 109 days -- and left **both
unowned**. Report 237 then showed that the one assay in the literature that would own the first
saturates 3.48-fold to 10.43-fold below the requirement. Report 238 moved the deciding quantity to an
endoneurial fibre areal measurement that has not been made. Report 240 strengthened the systemic
refusal with a within-animal compartment separation.

So there is no claim at any grade -- MEASURED, TRANSFERRED or DERIVED -- that meets the bar for the
engagement fraction. Under the strict reading the conjunct is unmet because the boolean is False.
Under the loose reading it is unmet because no bar-meeting claim exists. **L6 is PARTIAL under either
reading, and the gate is not what holds it.**

Why this report rewires nothing
-------------------------------
Three reasons, in order of force. First, the audit's own answer is that rewiring would not change the
verdict, so rewiring would be churn. Second, report 225 verified that correcting the delivery boolean
alone flipped this conjunct to met, L6 to CLOSED and the whole programme to DURABLE; any loosening of
this gate is one edit away from that hazard, and the edit would be made by the same author who wants
the route closed. Third, invariant 7 structurally refuses sub-bar closure, and a gate that accepts a
DERIVED claim needs a graded field before it can tell a rigorous model from an assertion -- which is
report 235's named-and-unbuilt provenance field, not something to improvise here.

What it does change is what the package knows about itself: the suspicion that L6's status is an
architectural artefact is retired, and the roadmap item it leaves behind is a field, not a flip.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "GRADES_THE_BAR_ADMITS",
    "THE_GATE_ASKS_FOR_AN_OUTCOME_NOT_A_MECHANISM",
    "THE_GATE_IS_NOT_WHAT_HOLDS_L6",
    "THE_ONE_DECISION_THAT_DOES_NOT_RUN_THROUGH_GRADE",
    "UNOWNED_QUANTITIES_THE_LOOSE_READING_WOULD_STILL_NEED",
    "ReadingOutcome",
    "decide_gate_semantics",
    "gate_semantics_claim",
    "l6_is_partial_under_either_reading",
    "the_bar_the_package_states",
    "the_gate_admits_less_than_the_bar",
    "the_loose_reading_still_lacks_a_bar_meeting_claim",
    "the_two_readings",
    "what_the_semantics_audit_does_not_establish",
    "why_this_report_rewires_nothing",
]


#: The grades `evidence.Grade.closes` is true for -- invariant 7's bar, as implemented.
GRADES_THE_BAR_ADMITS: tuple[str, ...] = ("MEASURED", "TRANSFERRED", "DERIVED")

THE_ONE_DECISION_THAT_DOES_NOT_RUN_THROUGH_GRADE = (
    "Every closure decision in this package runs a Claim through evidence.meets_bar, which admits "
    "MEASURED, TRANSFERRED and DERIVED. binding_stratum_served does not. It reads "
    "SubCompartment.is_served, and SubCompartment has no grade field: cleared_intraventricularly "
    "and cleared_systemically are bare bool | None justified only by a prose string that nothing "
    "types and nothing grades. The predicate that decides the programme verdict is the one closure "
    "decision in the package that is ungraded."
)

THE_GATE_ASKS_FOR_AN_OUTCOME_NOT_A_MECHANISM = (
    "A clearance boolean is set True by a completed observation that a compartment cleared. That is "
    "an outcome. Invariant 7 asks for a named mechanism whose evidence meets real data OR a "
    "rigorous model, which is a mechanism. A rigorous model cannot reach this gate at any quality, "
    "because there is no field to put it in -- so the gate is strictly stricter than the bar, and "
    "that is the structural reason a computational programme has not moved this conjunct."
)

#: What the bar-conformant reading would still require, and neither is owned.
UNOWNED_QUANTITIES_THE_LOOSE_READING_WOULD_STILL_NEED: tuple[tuple[str, str, int], ...] = (
    (
        "endoneurial engagement fraction per cycle",
        "1.33% to 17.60% for a MOMP-independent cellular effector, left unowned",
        203,
    ),
    (
        "sustained expansion of that effector",
        "3 to 109 days, left unowned",
        207,
    ),
)

THE_GATE_IS_NOT_WHAT_HOLDS_L6 = (
    "Under the strict reading the conjunct is unmet because the clearance boolean is False. Under "
    "the bar-conformant reading it is unmet because no claim at any grade meets the bar for the "
    "endoneurial engagement fraction: reports 203 and 207 left it and the expansion it needs "
    "unowned, report 237 showed the one assay that would own it saturates 3.48 to 10.43-fold below "
    "the requirement, report 238 moved the deciding quantity to a fibre measurement nobody has made, "
    "and report 240 strengthened the systemic refusal with a within-animal separation. L6 is PARTIAL "
    "under either reading. The gate is not what holds it; the mechanism is."
)


def the_bar_the_package_states() -> dict[str, object]:
    """Invariant 7's bar, read off the code rather than the prose."""
    from canine_onc.escape.evidence import Grade

    closes = tuple(g.name for g in Grade if g.closes)
    return {
        "the_bar": "real data OR a rigorous model",
        "grades_that_close": closes,
        "grades_that_do_not": tuple(g.name for g in Grade if not g.closes),
        "a_rigorous_model_closes": "DERIVED" in closes,
        "implemented_in": "evidence.meets_bar, via Claim.is_open and Grade.closes",
        "the_bar_admits_computation": (
            "DERIVED is in the closing set, so invariant 7 says in terms that a rigorous model is "
            "sufficient to close a route. That is the whole premise of a computational programme"
        ),
    }


def the_gate_admits_less_than_the_bar() -> dict[str, object]:
    """What the deciding predicate will accept, against what the bar will accept.

    CORRECTED AT REPORT 243, which repaired the defect this function reported. Report 241's
    finding was true of the package as it stood: ``SubCompartment`` had eleven fields, none
    could hold a grade, and ``binding_stratum_served`` read ``is_served``, so a DERIVED claim
    could not reach the gate at any quality. Report 243 added a typed grade per clearance route
    and repointed the conjunct at ``is_served_under_the_bar``. The historical finding is kept
    under ``as_report_241_found_it`` because it is what made the repair necessary, and the live
    figures now describe the repaired gate. **The repair moved no verdict**, which was report
    241's own prediction: the second half of that report showed that loosening the gate closes
    nothing while the two quantities stay unowned, and they do.
    """
    import dataclasses

    from canine_onc.escape.l6_site_resolution import SubCompartment, binding_subcompartment

    fields = tuple(f.name for f in dataclasses.fields(SubCompartment))
    graded = tuple(f for f in fields if "grade" in f.lower() or "provenance" in f.lower())
    nerve = binding_subcompartment()
    admitted = GRADES_THE_BAR_ADMITS if graded else ()
    return {
        "the_predicate": "binding_stratum_served",
        "it_reads": "SubCompartment.is_served_under_the_bar",
        "which_reads": ("cleared_intraventricularly", "cleared_systemically"),
        "and_their_grades": tuple(graded),
        "both_are": "bool | None",
        "subcompartment_fields": len(fields),
        "fields_that_can_hold_a_grade": len(graded),
        "the_only_justification_it_carries": (
            "clearance_evidence, a prose string, PLUS a typed grade per route since report 243"
        ),
        "grades_the_gate_admits": admitted,
        "grades_the_bar_admits": GRADES_THE_BAR_ADMITS,
        "the_gate_is_strictly_stricter": admitted != GRADES_THE_BAR_ADMITS,
        "a_derived_claim_cannot_reach_it": "DERIVED" not in admitted,
        "corrected_at_report_243": True,
        "as_report_241_found_it": {
            "it_read": "SubCompartment.is_served",
            "subcompartment_fields": 11,
            "fields_that_can_hold_a_grade": 0,
            "grades_the_gate_admits": (),
            "the_gate_is_strictly_stricter": True,
            "a_derived_claim_cannot_reach_it": True,
            "statement": THE_ONE_DECISION_THAT_DOES_NOT_RUN_THROUGH_GRADE,
        },
        "what_the_repair_did_not_do": (
            "move a verdict. Report 241's second half showed that a bar-conformant gate still "
            "lacks a bar-meeting claim for either of the two unowned quantities, so L6 is PARTIAL "
            "under the repaired gate exactly as it was under the strict one -- which is the "
            "finding this module's own the_two_readings() predicted"
        ),
        "statement": THE_ONE_DECISION_THAT_DOES_NOT_RUN_THROUGH_GRADE,
        "current_values": {
            "cleared_intraventricularly": nerve.cleared_intraventricularly,
            "cleared_systemically": nerve.cleared_systemically,
            "is_served": nerve.is_served,
            "is_served_under_the_bar": nerve.is_served_under_the_bar,
        },
        "this_is_report_235s_defect_class": (
            "report 235 named 'ungraded refutation' for ClosureConjunct, which has no field that "
            "can hold a grade either. This report found the same class on the decisive gate "
            "rather than on a peripheral one; report 243 paid the SubCompartment half and "
            "ClosureConjunct's half is still unpaid"
        ),
    }


def the_loose_reading_still_lacks_a_bar_meeting_claim() -> dict[str, object]:
    """What a bar-conformant gate would require, and whether the package can supply it."""
    return {
        "what_the_conjunct_asks_for": "an arm with a demonstrated reach into the endoneurium",
        "reduced_to": UNOWNED_QUANTITIES_THE_LOOSE_READING_WOULD_STILL_NEED,
        "n_quantities": len(UNOWNED_QUANTITIES_THE_LOOSE_READING_WOULD_STILL_NEED),
        "n_owned": 0,
        "the_measurement_route_saturates": (
            "report 237: the canine blood-nerve-barrier flow assay that would own the engagement "
            "fraction saturates its field at an extraction of 3.26% activated or 1.09% basal, "
            "against a requirement of 11.34% -- short by 3.48 to 10.43-fold"
        ),
        "the_deciding_quantity_is_unmeasured": (
            "report 238: the requirement and the assay ceiling cross at 28.76% of the packing "
            "ceiling, which equals the endoneurial fibre areal fraction displaced. That is "
            "measurable on archival tissue and has not been measured"
        ),
        "the_systemic_refusal_strengthened": (
            "report 240: a named CNS-penetrant regimen cut one dog's CSF 38.0-fold while its nerve "
            "compartment progressed to euthanasia, which is evidence the stratum IS a sanctuary"
        ),
        "so_a_bar_conformant_gate_would_also_refuse": True,
    }


@dataclass(frozen=True, slots=True)
class ReadingOutcome:
    """One reading of the deciding predicate, and what it yields."""

    reading: str
    what_it_demands: str
    why_unmet: str
    l6_status: str

    def __post_init__(self) -> None:
        if self.l6_status not in {"PARTIAL", "CLOSED", "OPEN"}:
            raise ValueError(f"not a route status: {self.l6_status}")
        if not self.why_unmet.strip():
            raise ValueError("state why it is unmet under this reading")


def the_two_readings() -> tuple[ReadingOutcome, ...]:
    """The strict reading and the bar-conformant one, side by side."""
    return (
        ReadingOutcome(
            reading="strict (as wired, report 225)",
            what_it_demands="a completed observation that the stratum cleared",
            why_unmet=(
                "cleared_intraventricularly is False (report 223 refuted migration and diffusion "
                "from CSF into distal endoneurium) and cleared_systemically is False (two canine "
                "cases, one of them now discriminating after report 240)"
            ),
            l6_status="PARTIAL",
        ),
        ReadingOutcome(
            reading="bar-conformant (invariant 7's own standard)",
            what_it_demands=(
                "a named mechanism with MEASURED, TRANSFERRED or DERIVED evidence for a "
                "demonstrated endoneurial reach"
            ),
            why_unmet=(
                "no claim at any grade meets the bar for the engagement fraction. Reports 203 and "
                "207 left it and its required expansion unowned, report 237's assay saturates 3.48 "
                "to 10.43-fold short, and report 238's deciding fibre measurement has not been made"
            ),
            l6_status="PARTIAL",
        ),
    )


def l6_is_partial_under_either_reading() -> dict[str, object]:
    """The load-bearing result: the architecture hypothesis is retired."""
    readings = the_two_readings()
    statuses = {r.l6_status for r in readings}
    return {
        "n_readings": len(readings),
        "statuses": tuple(r.l6_status for r in readings),
        "the_status_is_invariant_to_the_reading": len(statuses) == 1,
        "the_status": readings[0].l6_status,
        "statement": THE_GATE_IS_NOT_WHAT_HOLDS_L6,
        "what_this_retires": (
            "the suspicion -- reasonable after forty reports and raised by report 231's parity "
            "finding -- that L6's PARTIAL is an artefact of how its gate is wired. It is not. "
            "Loosening the gate to exactly what invariant 7 permits leaves the conjunct unmet"
        ),
        "what_it_leaves": (
            "a field, not a flip. SubCompartment and ClosureConjunct both need somewhere to put a "
            "grade before any gate in this package can tell a rigorous model from an assertion. "
            "That is report 235's named-and-unbuilt provenance field, and it is a precondition for "
            "a bar-conformant gate rather than a route to one"
        ),
    }


def why_this_report_rewires_nothing() -> dict[str, object]:
    """Three reasons, in order of force."""
    return {
        "first_it_would_change_nothing": (
            "the audit's own answer is that the conjunct is unmet under both readings, so rewiring "
            "the gate would be churn with no verdict consequence"
        ),
        "second_the_hazard_is_one_edit_away": (
            "report 225 verified that correcting the delivery boolean alone flipped this conjunct "
            "to met, L6 to CLOSED and the whole programme to DURABLE. Any loosening of this gate "
            "sits one edit from that outcome, and the edit would be made by the same author who "
            "wants the route closed"
        ),
        "third_the_bar_needs_a_field_first": (
            "a gate that accepts a DERIVED claim must be able to tell a rigorous model from an "
            "assertion, which needs a graded field. That is report 235's named-and-unbuilt "
            "provenance field and is not something to improvise inside an audit"
        ),
        "what_would_make_rewiring_legitimate": (
            "the provenance field existing, a bar-meeting claim for the engagement fraction "
            "existing, and the rewiring being done in a report that is not also the one claiming "
            "the closure -- the separation report 239 observed for its own detector"
        ),
    }


def gate_semantics_claim():
    """Grade the audit. It is platform work about this repository's own rules."""
    from canine_onc.escape.evidence import Claim, Grade, Provenance

    gate = the_gate_admits_less_than_the_bar()
    return Claim(
        name="gate_semantics",
        statement=(
            "binding_stratum_served, the predicate that decides the lymphoma programme's verdict, "
            f"is wired to {len(gate['which_reads'])} ungraded booleans on a dataclass with "
            f"{gate['fields_that_can_hold_a_grade']} fields able to hold a grade, so it admits none "
            f"of the {len(GRADES_THE_BAR_ADMITS)} grades invariant 7's bar admits and a rigorous "
            "model cannot reach it at any quality. Loosening it to exactly what the bar permits "
            "leaves the conjunct unmet, because no claim at any grade meets the bar for the "
            "endoneurial engagement fraction. L6 is PARTIAL under either reading."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "report 241; the live dataclass fields of l6_site_resolution.SubCompartment, "
                "evidence.Grade.closes, and the unowned quantities of reports 203 and 207"
            ),
            note=(
                "Derived from this repository's own code and rules, not from biology. Checkable by "
                "re-reading the dataclass and the Grade table."
            ),
            scope="population",
            scope_basis="every closure decision in canine_onc.escape, of which this gate is one",
            stipulated_inputs=(
                (
                    "'the gate admits no grade' is read from the absence of a grade-typed field, "
                    "not from a declaration; a grade smuggled into the prose clearance_evidence "
                    "string would be invisible to this audit and would still not be typed"
                ),
                (
                    "the loose reading is this report's construction of what a bar-conformant gate "
                    "would demand. It is argued from the conjunct's own what_would_meet_it text and "
                    "is not a gate anyone has implemented"
                ),
                (
                    "both readings are evaluated against the package as it stands; a future "
                    "bar-meeting claim for the engagement fraction would change the loose reading's "
                    "answer and is exactly what reports 203 and 207 asked for"
                ),
            ),
        ),
        load_bearing=False,
        tags=("platform", "audit", "gate", "report-241"),
    )


def decide_gate_semantics() -> dict[str, object]:
    """It explains a refusal. It does not lift one."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    invariance = l6_is_partial_under_either_reading()
    return {
        "closes_l6": False,
        "route_moved": False,
        "l6_status": "PARTIAL",
        "conjuncts_unmet": ("binding_stratum_served",),
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "program_closed": len(summary["closed"]),
        "program_open": len(summary["open"]),
        "conjunction_holds": summary["conjunction_holds"],
        "the_gate_is_stricter_than_the_bar": True,
        "the_status_is_invariant_to_the_reading": invariance[
            "the_status_is_invariant_to_the_reading"
        ],
        "nothing_was_rewired": True,
        "why_it_cannot_close": (
            "an audit of what a gate admits is evidence about the gate, not about a dog. And the "
            "audit's answer is that the gate is not what holds L6: loosening it to invariant 7's "
            "own standard leaves the conjunct unmet for want of a bar-meeting claim about the "
            "endoneurium"
        ),
        "what_it_tells_the_programme": (
            "that forty reports of failing to close L6 were not failing against an artefact. The "
            "deficit is the endoneurial engagement fraction and the kill rate achievable there, "
            "which reports 203, 207, 237, 238 and 240 have now bounded, moved and strengthened "
            "without owning"
        ),
    }


def what_the_semantics_audit_does_not_establish() -> tuple[str, ...]:
    """Six limits."""
    return (
        (
            "It does not show the gate is wrong. A gate stricter than the bar is conservative, and "
            "report 225 made it so deliberately after verifying that the looser wiring "
            "manufactured a DURABLE verdict. Stricter-than-necessary is a design choice this audit "
            "describes rather than condemns."
        ),
        (
            "The bar-conformant reading is this report's construction. No one has implemented a "
            "gate that accepts a graded claim for clearance, so the second column of the "
            "comparison is an argument and not a running alternative."
        ),
        (
            "It reads 'admits no grade' off the absence of a grade-typed field. A grade asserted "
            "inside the prose clearance_evidence string would be invisible here -- and would still "
            "not be typed, which is the point."
        ),
        (
            "It does not build the provenance field it names. That remains report 235's "
            "named-and-unbuilt act, and it is a precondition for a bar-conformant gate rather than "
            "a route to one."
        ),
        (
            "It says nothing about the other twenty-one diseases. Report 231 found seven ungated "
            "lymphoma routes and this report does not examine whether their closures would survive "
            "a gate at all, which is the direction that would cost the programme rather than "
            "help it."
        ),
        (
            "It closes nothing. binding_stratum_served is UNMET before and after, L6 is PARTIAL, "
            "and the programme verdict is NOT DURABLE with 9 closed and 0 open."
        ),
    )
