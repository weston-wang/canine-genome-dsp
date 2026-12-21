"""The deferred correction is refused, and the selector that depended on it is repaired.

Report 225 fixed a closure hazard and deliberately deferred one act: correcting
``reached_systemically`` for the peripheral-nerve stratum, which report 224's measured canine
nerve perfusion appeared to contradict. It recorded that the correction was "now safe to make --
the verdict cannot move on it". This report went to make it and found two things.

The correction is refused, on report 224's own words
----------------------------------------------------
Report 224 measured perfusion of the canine spinal nerve **root** (4.4 mL/min/100 g, PMID
7899983) and found root vessels significantly more albumin-permeable than cord vessels, from
which its source concludes the roots lie outside the blood-brain barrier. Report 224 states, in
``the_measured_root_is_outside_the_barrier``, exactly what that does *not* reach:

    "nothing about distal endoneurium, which has its own blood-nerve barrier, and nothing about
    the fraction of a pass that transmigrates."

The root is the CSF-facing part of this compartment. Under report 120's rule the *sealed* part
sets the requirement, and ``THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART``
already records that crediting the CSF-facing part is "exactly the averaging report 129 was
retracted for". So report 224 does not make the stratum's recorded delivery value false. Report
225's claim that it does was a step beyond report 224's own statement, and this report withdraws
that step while leaving report 225's repair, which did not depend on it, entirely in place.

There is a second and stronger reason the correction cannot be made as a correction. The
package's own ``ReachState`` says so in its docstring: the governing cell of this stratum is
``EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED`` -- the species is measured present and no source in
any species supplies the rate -- and a boolean holds two states where the table needs five. The
honest value of ``reached_systemically`` for this stratum is therefore **neither True nor
False**. Flipping it would replace one misstatement with another. The boolean stays False and
this module records why, which is a different and better thing than letting it stand unexamined.

The selector was resting on the proxy
--------------------------------------
Going to make the correction exposed what it would have moved, which report 225 did not see.
``binding_subcompartment`` ranked sub-compartments by *not reached by either route*, with depth
as a tie-break. That is a proxy for accessibility, and the proxy collapses under exactly this
correction: patch the nerve stratum's ``reached_systemically`` in place and the binding
sub-compartment **silently becomes the intravascular/intraparenchymal one**, and with it the
deciding cell of the sixteen-cell access table, because ``_nerve_stratum_name`` reads
``binding_subcompartment().name``. Every requirement reports 203, 218 and 224 computed -- the
0.8315%-per-cycle governing figure, the 1.22 effector-days composite -- is about the nerve, and
would have been read against a different compartment with nothing flagging it.

This is report 133's defect returning through a different door. Report 133 fixed a ranking that
scored a barrier-limited compartment 0.0 on depth and let a 10 mm parenchymal compartment
outrank it; its fix expressed accessibility as a pair of delivery booleans, which answer a
different question, exactly as report 225 found the gate's ``met`` did.

Why report 225's probe did not see it
--------------------------------------
Report 225's probe method is recorded verbatim: "replace the binding sub-compartment with one
whose reached_systemically is True". Replacing the compartment the selector has already chosen
holds the selector fixed by construction. Patching the compartment *in the partition* and
letting the selector re-derive is the mutation a real correction would be, and it moves the
identity. Report 225's headline survives either way -- under the old ``met`` the swapped
compartment was itself ``reached_systemically=True``, so the gate flipped on both probe designs
-- but the second mechanism was live and unguarded until now.

The repair
-----------
``SubCompartment`` now declares ``access_limit`` (one of ``ACCESS_LIMITS``, worst first) with a
mandatory ``access_limit_basis``, and ``binding_subcompartment`` ranks on it. A limit is a
property of the compartment's anatomy, not of what an arm currently achieves, so no delivery
correction can reorder the partition. Report 224 makes the nerve *more* clearly barrier-limited,
not less: the compartment is measurably perfused and still not cleared, which is what it means
for the limit to be the barrier rather than the supply.

Report 225 also left its clearance evidence in a source comment, which no test or audit can
read; it is now a mandatory field. The intravascular/intraparenchymal stratum, which the swap
would have made binding, carried ``None`` for clearance while reports 122 and 123 held clearance
evidence for it. It now carries that evidence, so the gate's refusal rests on evidence for that
stratum too rather than on absence -- defence in depth against a future reordering.

**Nothing here closes a route.** L6's conjunct is unmet before and after, the two unowned
quantities of reports 223 and 224 are unowned before and after, and the verdict is NOT DURABLE
before and after. What changed is that the identity of the stratum the whole L6 argument is
about can no longer move as a side effect of correcting a fact about delivery.
"""

from __future__ import annotations

import dataclasses

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_site_resolution import (
    ACCESS_LIMITS,
    L6_SUBCOMPARTMENTS,
    SubCompartment,
    binding_subcompartment,
)

__all__ = [
    "ACCESSIBILITY_IS_A_PROPERTY_OF_ANATOMY_NOT_OF_AN_ARM",
    "REPORT_225_OVERSTATED_REPORT_224",
    "THE_BOOLEAN_HAS_NO_CORRECT_VALUE",
    "THE_SIXTH_NAMING_OF_THE_MISSING_ARM_DIMENSION",
    "decide_stratum_identity",
    "stratum_identity_claim",
    "the_binding_stratum_is_stable_under_the_correction",
    "the_clearance_evidence_is_no_longer_a_comment",
    "the_correction_report_225_deferred",
    "the_declared_axis",
    "what_report_225s_probe_could_not_see",
    "what_the_refused_correction_does_not_establish",
]


#: Why report 225's premise is withdrawn while its repair stands.
REPORT_225_OVERSTATED_REPORT_224: str = (
    "report 225's claim says report 224's perfusion measurement 'makes the recorded delivery "
    "value false as a delivery claim'. Report 224 itself says the measurement says 'nothing "
    "about distal endoneurium, which has its own blood-nerve barrier'. The root is the "
    "CSF-facing part; under report 120's rule the sealed part sets the requirement, and "
    "crediting the CSF-facing part is the averaging report 129 was retracted for. The premise "
    "is withdrawn. Report 225's repair did not depend on it -- the gate was reading delivery for "
    "clearance whether or not the delivery value was right -- so the repair stands unchanged"
)

#: The deeper reason the boolean cannot simply be flipped.
THE_BOOLEAN_HAS_NO_CORRECT_VALUE: str = (
    "ReachState's own docstring states that this stratum's governing cell is "
    "EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED and that 'a boolean holds two of these'. Neither "
    "True nor False expresses 'measured present, rate unowned in every species'. Flipping the "
    "boolean would replace one misstatement with another; the ReachState table is where this "
    "stratum's access is correctly typed, and the boolean is a legacy column the table already "
    "supersedes for the binding stratum"
)

#: What the declared axis buys, stated as the property it guarantees.
ACCESSIBILITY_IS_A_PROPERTY_OF_ANATOMY_NOT_OF_AN_ARM: str = (
    "a barrier-limited compartment stays barrier-limited however much is delivered to the blood "
    "or CSF that bounds it -- that is what distinguishes a barrier from a depth. Ranking on the "
    "declared limit therefore makes the binding stratum's identity invariant to every delivery "
    "correction, which ranking on delivery booleans could not be. Report 224 is the case in "
    "point: it establishes that the compartment is perfused and the compartment is still not "
    "cleared, which is evidence FOR a barrier limit and was being read as evidence against one"
)

#: Named and not built, for the sixth time.
THE_SIXTH_NAMING_OF_THE_MISSING_ARM_DIMENSION: str = (
    "ClosureConjunct still has no arm field, and SubCompartment's reaching and clearing booleans "
    "are still per-route rather than per-arm. Named at reports 218, 221, 222, 224, 225 and here. "
    "Report 225 showed its absence costing a correctness guarantee; this report shows the same "
    "absence one level down, in a partition whose ordering had to be repaired because two "
    "route-level booleans were carrying an arm-level question"
)


def the_correction_report_225_deferred() -> dict[str, object]:
    """What the deferred act was, and why this report refuses to perform it."""
    return {
        "the_act": (
            "set reached_systemically=True on the peripheral-nerve stratum, on report 224's "
            "measured canine nerve perfusion"
        ),
        "report_225_called_it": "now safe to make -- the verdict cannot move on it",
        "verdict_on_the_act": "REFUSED",
        "first_reason": REPORT_225_OVERSTATED_REPORT_224,
        "second_reason": THE_BOOLEAN_HAS_NO_CORRECT_VALUE,
        "what_report_224_actually_owns": (
            "perfusion of the spinal nerve ROOT and a permeability statement about root vessels, "
            "plus a dry-weight distal corroboration read for direction only"
        ),
        "what_it_does_not_own": (
            "anything about distal endoneurium, which is the part report 120's rule makes "
            "governing, and anything about the transmigrated fraction of a pass"
        ),
        "what_is_recorded_instead": (
            "the stratum's access_limit is declared 'barrier' with report 224's perfusion cited "
            "as support for that limit rather than against it, and the ReachState table continues "
            "to carry the correctly typed cell"
        ),
        "report_225s_repair_stands": True,
        "why_it_stands_without_the_premise": (
            "a conjunct asking SERVED and computing REACHED is a defect whatever the value of the "
            "boolean it read. The premise supplied urgency, not the finding"
        ),
    }


def the_declared_axis() -> dict[str, object]:
    """The accessibility ordering, read from the partition rather than asserted."""
    return {
        "access_limits_worst_first": ACCESS_LIMITS,
        "table": tuple(
            {
                "stratum": sc.name,
                "access_limit": sc.access_limit,
                "access_rank": sc.access_rank,
                "basis_stated": bool(sc.access_limit_basis.strip()),
                "characteristic_depth_mm": sc.characteristic_depth_mm,
            }
            for sc in L6_SUBCOMPARTMENTS
        ),
        "binding_stratum": binding_subcompartment().name,
        "ranking_reads": "access_limit, with characteristic depth breaking ties inside one limit",
        "ranking_no_longer_reads": (
            "reached_intraventricularly and reached_systemically, which answer a delivery "
            "question and cannot order an accessibility partition"
        ),
        "every_limited_stratum_states_its_basis": all(
            sc.access_limit_basis.strip() for sc in L6_SUBCOMPARTMENTS if sc.access_limit != "none"
        ),
        "why": ACCESSIBILITY_IS_A_PROPERTY_OF_ANATOMY_NOT_OF_AN_ARM,
    }


def _nerve_corrected_partition() -> tuple[SubCompartment, ...]:
    """The partition as a correction of ``reached_systemically`` would leave it.

    Built with :func:`dataclasses.replace` on a frozen record, so module state is untouched and
    no monkeypatching is involved. This is the mutation report 225's probe did not make.
    """
    return tuple(
        dataclasses.replace(sc, reached_systemically=True)
        if sc.access_limit == "barrier"
        else sc
        for sc in L6_SUBCOMPARTMENTS
    )


def the_binding_stratum_is_stable_under_the_correction() -> dict[str, object]:
    """The property the repair buys, demonstrated rather than asserted.

    Computed live against a patched partition. If the ordering ever reverts to the delivery
    booleans this returns ``stable: False`` and the paired test fails.
    """
    before = binding_subcompartment()
    after = binding_subcompartment(pool=_nerve_corrected_partition())
    return {
        "mutation": "reached_systemically=True on the barrier-limited stratum, nothing else",
        "binding_before": before.name,
        "binding_after": after.name,
        "stable": before.name == after.name,
        "what_it_would_have_become": "intravascular / intraparenchymal",
        "what_would_have_moved_with_it": (
            "the deciding cell of the sixteen-cell access table, because _nerve_stratum_name "
            "reads binding_subcompartment().name; and with it the stratum that report 203's "
            "0.8315%-per-cycle governing figure and report 224's 1.22 effector-days composite "
            "are computed about"
        ),
        "nothing_flagged_it": (
            "no audit in the package compares a derived stratum identity before and after a "
            "perturbation of its inputs. This function is the first"
        ),
        "report_133_parallel": (
            "report 133 fixed a ranking that scored a barrier-limited compartment 0.0 on depth; "
            "its replacement ranked on delivery booleans, which is the same substitution of a "
            "proxy for the quantity, one door along"
        ),
    }


def what_report_225s_probe_could_not_see() -> dict[str, object]:
    """Why the hazard report 225 closed had a second mechanism it did not report."""
    return {
        "report_225_probe_method": (
            "replace the binding sub-compartment with one whose reached_systemically is True, "
            "reload lymphoma_closure_program, and read _decide_l6 and program_closure_summary"
        ),
        "why_that_design_hid_it": (
            "replacing the compartment the selector has already chosen holds the selector fixed "
            "by construction. The identity cannot move because it was not re-derived"
        ),
        "the_mutation_a_real_correction_would_be": (
            "patch the compartment in the partition and let binding_subcompartment re-derive"
        ),
        "report_225s_headline_survives_either_way": True,
        "why": (
            "under the old met expression the swapped-in parenchymal compartment was itself "
            "reached_systemically=True, so the gate flipped to met on both probe designs. The "
            "DURABLE result report 225 reported is reproduced by the second mechanism as well"
        ),
        "what_was_still_live_afterwards": (
            "the identity swap. Report 225's is_served fix stopped the gate from flipping, but it "
            "stopped it by reading clearance values the swapped-in compartment did not have, "
            "which is safety by absence of evidence rather than by evidence"
        ),
        "that_is_now_closed_twice": (
            "the ordering no longer moves, AND the parenchymal stratum now carries the clearance "
            "evidence reports 122 and 123 supply, so a future reordering would meet a False "
            "rather than a None"
        ),
    }


def the_clearance_evidence_is_no_longer_a_comment() -> dict[str, object]:
    """Report 225 recorded its clearance grounds in source comments. Now a mandatory field."""
    with_values = tuple(
        sc
        for sc in L6_SUBCOMPARTMENTS
        if sc.cleared_intraventricularly is not None or sc.cleared_systemically is not None
    )
    return {
        "why_a_comment_is_not_enough": (
            "AGENTS.md requires evidence to be graded via Grade/Provenance/Claim and never ad "
            "hoc. Two booleans beside a source comment are ad hoc: no test, no audit and no "
            "consumer can read a comment, and conjunct_staleness_scan cannot scan one"
        ),
        "strata_carrying_a_clearance_value": tuple(sc.name for sc in with_values),
        "n_carrying_a_clearance_value": len(with_values),
        "every_one_cites_its_evidence": all(sc.clearance_evidence.strip() for sc in with_values),
        "enforced_by": "SubCompartment.__post_init__, which refuses a bare clearance boolean",
        "strata_still_recording_no_clearance_evidence": tuple(
            sc.name
            for sc in L6_SUBCOMPARTMENTS
            if sc.cleared_intraventricularly is None and sc.cleared_systemically is None
        ),
        "why_those_are_still_None": (
            "the package holds no clearance evidence for the two CSF-facing strata. None is an "
            "admission and not a weak False, exactly as report 225 recorded"
        ),
        "what_changed_for_the_parenchymal_stratum": (
            "reports 122 and 123 were already cited in "
            "the_binding_subcompartment_is_the_one_already_refused as the reason it stopped "
            "being binding. They are clearance evidence and are now recorded as such, "
            "TRANSFERRED from murine orthotopic models with the direction stated"
        ),
    }


def stratum_identity_claim() -> Claim:
    """The claim. DERIVED: a refused correction and an ordering repaired in place."""
    return Claim(
        name="l6_stratum_identity_is_declared",
        statement=(
            "The correction report 225 deferred is refused on report 224's own words -- its "
            "measurement states it says nothing about distal endoneurium, which report 120's rule "
            "makes the governing part -- and on ReachState's, which records that this stratum's "
            "governing cell is EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED, a state no boolean holds. "
            "Going to make it exposed that binding_subcompartment ranked accessibility from the "
            "two delivery booleans with depth as a tie-break, so the correction silently moved "
            "the binding stratum to the intravascular/intraparenchymal one and with it the "
            "deciding cell of the access table, retargeting every requirement reports 203, 218 "
            "and 224 computed about the nerve. Report 225's probe could not see this because it "
            "replaced the already-selected compartment rather than patching the partition. "
            "SubCompartment now declares access_limit with a mandatory basis, "
            "binding_subcompartment ranks on it, and the identity is verified invariant under the "
            "correction. Clearance evidence moved out of a source comment into a mandatory field, "
            "and the parenchymal stratum now carries reports 122 and 123 as the clearance evidence "
            "they always were. No route closes and no verdict moves"
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "report 224's own the_measured_root_is_outside_the_barrier, ReachState's "
                "docstring, and a partition-level probe of binding_subcompartment"
            ),
            note=(
                "no new measurement and no new literature. One prior claim is narrowed -- report "
                "225's premise that report 224 falsified the delivery boolean -- and one ordering "
                "is repaired. Report 225's repair itself is untouched and did not rest on the "
                "narrowed premise"
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the ordering over all four L6 sub-compartments, and the identity of the one that "
                "binds"
            ),
            stipulated_inputs=(
                (
                    "that a barrier limit and a depth limit are the right two kinds for this "
                    "partition -- read from the anatomy each stratum's evidence describes, not "
                    "from a source that enumerates limit kinds"
                ),
                (
                    "that the parenchymal stratum's murine clearance evidence transfers to dog "
                    "for the purpose of recording NOT-cleared; transferring a failure is the "
                    "conservative direction and is stated as TRANSFERRED either way"
                ),
            ),
        ),
        load_bearing=True,
        tags=("l6", "self-correction", "data-model", "withdrawn-premise"),
    )


def decide_stratum_identity() -> dict[str, object]:
    """The decision. A correction refused, an ordering repaired, no route moved."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    decision = _decide_l6()
    summary = program_closure_summary()
    stability = the_binding_stratum_is_stable_under_the_correction()
    return {
        "act_performed": (
            "went to make report 225's deferred correction, refused it on report 224's own "
            "words, and repaired the selector the attempt exposed"
        ),
        "correction_verdict": "REFUSED",
        "premise_withdrawn": "report 225's reading of report 224 as falsifying the boolean",
        "defect_found": (
            "binding_subcompartment ranked accessibility from two delivery booleans, so a "
            "delivery correction could move the identity of the binding stratum"
        ),
        "defect_closed": bool(stability["stable"]),
        "binding_stratum": stability["binding_before"],
        "binding_stratum_under_the_correction": stability["binding_after"],
        "conjuncts_unmet": tuple(c.name for c in decision.closure_conjuncts if not c.met),
        "l6_status": decision.status,
        "route_moved": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "conjunction_holds": summary["conjunction_holds"],
        "what_remains_of_l6": (
            "the same two unowned quantities: the from-blood cellular cell's extraction-days "
            "composite priced in report 224, and report 223's convective endoneurial velocity"
        ),
        "status": (
            "THE DEFERRED CORRECTION IS REFUSED, NOT POSTPONED: REPORT 224 DISCLAIMS THE DISTAL "
            "ENDONEURIUM AND NO BOOLEAN HOLDS THE STATE THE ReachState TABLE ASSIGNS THIS "
            "STRATUM. GOING TO MAKE IT EXPOSED THAT THE BINDING STRATUM'S IDENTITY WAS ITSELF "
            "DERIVED FROM THE BOOLEAN, AND WOULD HAVE MOVED. THE ORDERING IS NOW DECLARED AND "
            "VERIFIED INVARIANT. L6 STAYS PARTIAL, THE PROGRAMME STAYS NOT DURABLE."
        ),
    }


def what_the_refused_correction_does_not_establish() -> tuple[str, ...]:
    """The limits. Nothing here is progress toward closing L6."""
    return (
        (
            "It does not close L6 or any part of it. No requirement was met, no quantity was "
            "owned, and no arm was priced. The conjunct is unmet before and after"
        ),
        (
            "It does not establish that reached_systemically=False is TRUE for the nerve "
            "stratum. It establishes that report 224 does not falsify it and that no boolean "
            "value is correct for the state the ReachState table assigns it. The column is a "
            "legacy one for this stratum and is kept only because three other strata use it"
        ),
        (
            "It does not weaken report 224. Report 224's measurement and its ownership "
            "correction stand exactly as published; what is withdrawn is report 225's extension "
            "of it to a compartment report 224 explicitly disclaims"
        ),
        (
            "It does not establish that the barrier/depth/none vocabulary is complete. Three "
            "limit kinds were enough to order four compartments; a fifth compartment could need "
            "a fourth kind, and ACCESS_LIMITS would then be extended rather than stretched"
        ),
        (
            "It does not verify any other derived identity in the package against perturbation "
            "of its inputs. the_binding_stratum_is_stable_under_the_correction is the first such "
            "check and covers one identity. Every other derived selector -- which arm is "
            "governing, which corner is binding, which cell decides -- is unverified in this "
            "respect"
        ),
        (
            "It does not perform the gate-semantics audit report 225 named. One conjunct's met "
            "expression has been read against its statement; the other conjuncts of L6 and every "
            "conjunct of the nine closed routes have not"
        ),
        (
            "It does not give ClosureConjunct or SubCompartment an arm dimension. That is named "
            "here for the sixth time and remains unbuilt"
        ),
    )
