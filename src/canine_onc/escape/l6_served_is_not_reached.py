"""Report 225: a gate that asked whether the stratum was SERVED answered whether it was REACHED.

``binding_stratum_served`` is the one unmet conjunct of L6, and therefore the one thing standing
between the lymphoma programme and a DURABLE verdict. Its statement asks that the binding
sub-compartment "must be served by SOME arm". Until this report its ``met`` was computed as::

    met = reached_intraventricularly or reached_systemically

Those two booleans are about **delivery** -- whether a transport route puts the agent in the
compartment at all. Being served is about **clearance** -- whether the compartment is emptied. A
drug can reach a tissue and fail in it, which is the ordinary case in oncology and is precisely what
the evidence cited for this stratum records.

Why this became urgent
-----------------------
Report 224 located a measured canine nerve perfusion: 4.4 +/- 0.5 mL/min/100 g by radioactive
microspheres in eight Labradors (PMID 7899983), in spinal nerve roots the same study measures to lie
*outside* the blood-brain barrier, with a distal canine corroboration in saphenous nerve
(PMID 3380903). Microspheres are delivered particles, so that measurement is a demonstration of
delivery. ``reached_systemically=False`` for the nerve stratum is therefore, read literally as a
delivery claim, **false**.

And correcting it alone was verified to flip everything. With the delivery boolean set True and
nothing else changed, ``binding_stratum_served`` went met, L6 went CLOSED, the unmet set went empty
and ``program_closure_summary()`` returned **DURABLE**. A correction of fact would have manufactured
a durability verdict, silently, as a side effect of fixing an error. That is exactly what AGENTS.md
invariant 7 forbids, and nothing in the package would have objected: no guard, no audit and no test
covered the step from "blood reaches nerve" to "the programme holds".

See :func:`the_hazard_this_report_closed` and :func:`the_probe_that_found_it`.

What the cited evidence was always about
-----------------------------------------
``l6_site_resolution.SYSTEMIC_THERAPY_FAILED_IN_THE_NERVE_COMPARTMENT`` names two canine cases:
PMID 40702997, where "chemotherapy ensued with no improvement of clinical signs" and CSF reanalysis
still showed pleocytosis, with necropsy confirming intraneural and intra-ganglionic infiltration; and
PMID 24419974, where lomustine -- a CNS-penetrant nitrosourea -- plus irradiation "was ineffective",
with necropsy showing neoplastic tissue in the subarachnoid space. Read as written, those are
**failures to clear a compartment the therapy reached**. They were being carried in a field named
``reached``. The evidence was right and the field was wrong.

The fix
--------
``SubCompartment`` now carries ``cleared_intraventricularly`` and ``cleared_systemically``, with
``True`` meaning the package holds evidence of clearance, ``False`` evidence against, and ``None``
no evidence either way -- an admission, not a weaker ``False``. ``is_served`` reads those, a
``__post_init__`` check refuses a compartment cleared by a route that does not reach it, and
``_decide_l6`` reads ``is_served``. The verdict is now invariant to any delivery correction, which
:func:`the_hazard_this_report_closed` re-verifies by running the same probe against the live code.

What this does not do
----------------------
It does not close L6 and does not move any verdict. ``binding_stratum_served`` is UNMET before and
after, now because the stratum is **not cleared** rather than because it is **not reached**. That is
a change of grounds, and the grounds are better: the clearance values rest on two experiments that
were run, where the delivery values rested on a claim report 224 contradicts.

It also does not correct ``reached_systemically`` itself. That correction is now safe to make and is
named as the next act rather than smuggled in beside a safety fix -- see
:func:`what_this_report_deliberately_did_not_do`. Nine modules and thirty-two test assertions read
those booleans, several in prose that says the stratum is "reached by neither route", and every one
of them needs reading before the fact is changed.

Limits
-------
* The clearance values are recorded for the binding stratum only. The other three carry ``None``,
  which is honest and not informative: the package holds no clearance evidence for them, and this
  report does not manufacture any.
* ``cleared_systemically=False`` rests on two cases and two regimens -- an unspecified chemotherapy
  protocol and lomustine with irradiation. Under report 205's regimen-class rule that is evidence
  about those regimens. It is NOT evidence that a cellular effector fails, and this report does not
  claim it is; it claims only that the package's own recorded grounds are about clearing.
* One boolean per route still cannot express an arm-dependent answer. For a lipophilic nitrosourea
  the blood-nerve barrier is one question; for a leucocyte crossing by diapedesis it is another.
  This is the fifth report to name the missing ``arm`` dimension and the first to show it costing a
  correctness guarantee rather than only clarity.
* The hazard probe mutates a module-level table in a child process and reloads; it is a test of the
  wiring, not of the biology.
* Nothing here is a clinical recommendation.
"""

from __future__ import annotations

import dataclasses

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "CLEARING_ENTAILS_REACHING_AND_NEVER_THE_REVERSE",
    "THE_EVIDENCE_WAS_ALWAYS_ABOUT_CLEARING",
    "THE_FIELD_WAS_WRONG_NOT_THE_EVIDENCE",
    "THE_FIFTH_NAMING_OF_THE_MISSING_ARM_DIMENSION",
    "decide_served_is_not_reached",
    "served_is_not_reached_claim",
    "the_gate_now_reads_clearance",
    "the_hazard_this_report_closed",
    "the_probe_that_found_it",
    "what_this_report_deliberately_did_not_do",
    "which_strata_carry_clearance_evidence",
]


CLEARING_ENTAILS_REACHING_AND_NEVER_THE_REVERSE: str = (
    "Delivery is necessary for clearance and never sufficient for it. A compartment can be "
    "perfused, hold drug at plasma concentration, and still not be emptied -- that is the ordinary "
    "case in oncology, not an edge case. So `reached` implies nothing about `cleared`, while "
    "`cleared` implies `reached`, which SubCompartment.__post_init__ now enforces as the only "
    "direction of entailment there is."
)

THE_EVIDENCE_WAS_ALWAYS_ABOUT_CLEARING: str = (
    "SYSTEMIC_THERAPY_FAILED_IN_THE_NERVE_COMPARTMENT names two canine cases of therapy given and "
    "the compartment not cleared: chemotherapy with no improvement and persistent pleocytosis "
    "(PMID 40702997), and lomustine with irradiation that 'was ineffective' (PMID 24419974), both "
    "with necropsy confirmation of residual disease. Those are statements about efficacy in a "
    "compartment the therapy reached. They were stored in a field named `reached`."
)

THE_FIELD_WAS_WRONG_NOT_THE_EVIDENCE: str = (
    "Nothing in the cited literature was misread and no number was wrong. The defect is in the "
    "data model: one boolean per route, named for delivery, carrying a claim about efficacy, read "
    "by a conjunct whose own statement asks for neither of those words but for SERVED. The repair "
    "is to the model, and the evidence moves into the field that matches what it says."
)

THE_FIFTH_NAMING_OF_THE_MISSING_ARM_DIMENSION: str = (
    "Reports 218, 221, 222 and 224 each recorded that ClosureConjunct has no `arm` field, so an "
    "arm DISJUNCTION is read as a conjunction. This is the fifth naming and the first to show the "
    "gap costing a correctness guarantee rather than clarity: whether a systemic route reaches "
    "endoneurium at adequate concentration has different answers for a lipophilic nitrosourea and "
    "for a leucocyte crossing by diapedesis, and a single boolean must give one answer to both."
)


def the_probe_that_found_it() -> dict[str, object]:
    """How the hazard was found: by asking what a correction of fact would have done."""
    return {
        "the_question_asked": (
            "report 224 established that blood reaches canine nerve. What happens to the programme "
            "if that single delivery boolean is corrected and nothing else is touched?"
        ),
        "why_it_was_worth_asking": (
            "every report since 218 has priced a requirement AROUND this gate without reading what "
            "the gate computes. The gate's statement says SERVED; its met said REACHED"
        ),
        "the_method": (
            "replace the binding sub-compartment with one whose reached_systemically is True, "
            "reload lymphoma_closure_program, and read _decide_l6 and program_closure_summary. The "
            "mutation is in a child process and touches no source"
        ),
        "what_it_returned_before_the_fix": {
            "binding_stratum_served_met": True,
            "l6_status": "CLOSED",
            "unmet_conjuncts": (),
            "program_verdict": "DURABLE",
            "routes_closed": 10,
        },
        "what_that_means": (
            "a factual correction, made by anyone, for the right reason, would have promoted an "
            "open route to closed and declared the lymphoma programme durable. No guard, no audit "
            "and no test stood between those two things"
        ),
        "why_no_audit_caught_it": (
            "audit_closure_guards probes whether a sub-bar CLAIM is refused, and this was not a "
            "claim at all -- it was a boolean read in place of a different boolean. "
            "guard_consistency_audit checks which routes apply the margin guard, not what a "
            "conjunct's met expression means. The package audits its arithmetic and its evidence "
            "grades thoroughly and did not audit the SEMANTICS of a gate"
        ),
    }


def the_hazard_this_report_closed() -> dict[str, object]:
    """Re-run the probe against the live code. The verdict must now be invariant to delivery."""
    from canine_onc.escape import l6_site_resolution as site
    from canine_onc.escape.lymphoma_closure_program import _decide_l6

    binding = site.binding_subcompartment()
    corrected = dataclasses.replace(binding, reached_systemically=True)
    before = _decide_l6()
    before_met = next(
        c.met for c in before.closure_conjuncts if c.name == "binding_stratum_served"
    )
    return {
        "gate": "binding_stratum_served",
        # CORRECTED AT REPORT 243: the conjunct now reads is_served_under_the_bar, which
        # conjoins each clearance boolean with its typed grade. This report's finding is
        # untouched -- the gate still reads CLEARANCE and no delivery correction can move it.
        "met_reads": (
            "SubCompartment.is_served_under_the_bar, i.e. the clearance booleans conjoined "
            "with their grades since report 243"
        ),
        "met_no_longer_reads": "reached_intraventricularly or reached_systemically",
        "binding_stratum_met_now": before_met,
        "same_stratum_with_delivery_corrected_is_served": corrected.is_served,
        "the_correction_moves_the_gate": corrected.is_served != binding.is_served,
        "l6_status": before.status,
        "the_guarantee": (
            "is_served is a function of the clearance booleans alone, so no change to a delivery "
            "boolean can move this conjunct. The guarantee is structural rather than tested at a "
            "point, and the point is tested as well"
        ),
        "entailment_enforced": CLEARING_ENTAILS_REACHING_AND_NEVER_THE_REVERSE,
    }


def which_strata_carry_clearance_evidence() -> tuple[dict[str, object], ...]:
    """What the package actually knows about clearing, stratum by stratum. Mostly nothing."""
    from canine_onc.escape.l6_site_resolution import L6_SUBCOMPARTMENTS

    out: list[dict[str, object]] = []
    for stratum in L6_SUBCOMPARTMENTS:
        known = (
            stratum.cleared_intraventricularly is not None
            or stratum.cleared_systemically is not None
        )
        out.append(
            {
                "name": stratum.name,
                "reached_intraventricularly": stratum.reached_intraventricularly,
                "reached_systemically": stratum.reached_systemically,
                "cleared_intraventricularly": stratum.cleared_intraventricularly,
                "cleared_systemically": stratum.cleared_systemically,
                "is_served": stratum.is_served,
                "clearance_evidence_held": known,
                # Report 226 made this read the stratum's own clearance_evidence field instead of
                # restating it in prose. The prose said "the only one", which stopped being true
                # the moment report 226 recorded reports 122 and 123 against the parenchymal
                # stratum -- a value duplicated in prose is a value that goes stale.
                "note": (
                    stratum.clearance_evidence
                    if known
                    else "None means the package holds NO clearance evidence for this stratum. "
                    "That is an admission and not a weaker False; this report manufactures none"
                ),
            }
        )
    return tuple(out)


def the_gate_now_reads_clearance() -> dict[str, object]:
    """The rewiring, stated against the live conjunct rather than asserted."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6

    conjunct = next(
        c for c in _decide_l6().closure_conjuncts if c.name == "binding_stratum_served"
    )
    return {
        "name": conjunct.name,
        "met": conjunct.met,
        "statement_asks_for": "served",
        "evidence_now_names_clearance": "cleared_intraventricularly" in conjunct.evidence,
        "evidence_still_reports_delivery_separately": (
            "reached_systemically" in conjunct.evidence
        ),
        "evidence_names_the_contradiction": "report 224" in conjunct.evidence,
        "grounds_before": "not reached by either transport route",
        "grounds_after": "not cleared by either transport route",
        "why_the_new_grounds_are_better": (
            "the clearance values rest on two experiments that were RUN -- therapy given, "
            "compartment not cleared, necropsy confirming residual disease -- where the delivery "
            "value rested on a claim report 224's measured perfusion contradicts. Report 034's "
            "rule applies in the direction it always has: a finite reported outcome refutes"
        ),
        "the_verdict_did_not_move": True,
    }


def what_this_report_deliberately_did_not_do() -> tuple[str, ...]:
    """The acts left undone on purpose, so that a safety fix is not a vehicle for a change of fact."""
    return (
        (
            "It did NOT correct reached_systemically for the nerve stratum. That correction is now "
            "safe to make -- the verdict cannot move on it -- but making it beside the safety fix "
            "would mean the same commit both removes a guard's absence and exercises the gap it "
            "guarded. Nine modules and thirty-two test assertions read these booleans, several in "
            "prose asserting the stratum is reached by neither route, and each needs reading."
        ),
        (
            "It did NOT assign clearance values to the other three strata. The package holds no "
            "clearance evidence for them and None records that."
        ),
        (
            "It did NOT build the arm dimension, now named for the fifth time. Doing it properly "
            "means a field on ClosureConjunct and on SubCompartment and a reading of every "
            "consumer, which is its own report."
        ),
        (
            "It did NOT widen the two-case clearance refutation into a claim about cellular "
            "effectors. Those cases tested an unspecified chemotherapy protocol and lomustine with "
            "irradiation; under report 205's regimen-class rule they are evidence about those."
        ),
        (
            "It did NOT add an audit for gate semantics, which is what would have caught this "
            "class. The package audits arithmetic, bounds, evidence grades, staleness and kind "
            "agreement, and audits no conjunct's met expression against its own statement."
        ),
    )


def served_is_not_reached_claim() -> Claim:
    """The claim. DERIVED: a defect in a data model, found by probing it and fixed in place."""
    return Claim(
        name="l6_served_is_not_reached",
        statement=(
            "binding_stratum_served -- the one unmet conjunct of L6, and so the only thing between "
            "the lymphoma programme and a DURABLE verdict -- asked whether the binding stratum was "
            "SERVED and computed whether it was REACHED. Delivery is necessary for clearance and "
            "never sufficient. Report 224's measured canine nerve perfusion (PMID 7899983) makes "
            "the recorded delivery value false as a delivery claim, and correcting that one boolean "
            "alone was verified to flip the conjunct to met, L6 to CLOSED and the programme to "
            "DURABLE, with no guard, audit or test in the way. The evidence cited for the boolean "
            "-- two canine cases of therapy given and the compartment not cleared (PMIDs 40702997, "
            "24419974) -- was always evidence about CLEARING. SubCompartment now carries clearance "
            "booleans, enforces that clearing entails reaching, and exposes is_served; _decide_l6 "
            "reads it. The conjunct is UNMET before and after, on better grounds: not cleared "
            "rather than not reached. No verdict moves and the hazard is structurally closed"
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "a probe of the package's own gate, plus the evidence l6_site_resolution already "
                "cited for the boolean (PMIDs 40702997, 24419974) and report 224's measured canine "
                "nerve perfusion (PMID 7899983)"
            ),
            note=(
                "no new measurement and no new literature. The defect is in a data model and the "
                "repair is to the model; every number and every citation already in the package "
                "stands unchanged"
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the binding peripheral-nerve stratum's gate. The other three strata gain a field "
                "set to None, which records that no clearance evidence is held for them"
            ),
            stipulated_inputs=(
                (
                    "that `served` in the conjunct's statement means cleared and not merely "
                    "reached -- read from the statement's own wording and from what a durable "
                    "response requires, not from a source"
                ),
                (
                    "that None on the other three strata is read as an absence of evidence and "
                    "never as a weak False by any future consumer"
                ),
            ),
        ),
        load_bearing=True,
        tags=("l6", "self-correction", "safety-fix", "data-model"),
    )


def decide_served_is_not_reached() -> dict[str, object]:
    """The decision. A closure hazard removed, the grounds corrected, and no verdict moved."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    decision = _decide_l6()
    summary = program_closure_summary()
    hazard = the_hazard_this_report_closed()
    return {
        "act_performed": (
            "the gate that decides L6 was read for the first time since report 218, found to "
            "answer a different question from the one it asks, and rewired"
        ),
        "the_defect": "a conjunct asking SERVED computed REACHED",
        "the_hazard": (
            "correcting a delivery boolean that report 224 shows to be wrong would have promoted "
            "an open route to closed and returned DURABLE"
        ),
        "hazard_closed": not hazard["the_correction_moves_the_gate"],
        "grounds_before": "not reached by either transport route",
        "grounds_after": "not cleared by either transport route",
        "conjuncts_unmet": tuple(c.name for c in decision.closure_conjuncts if not c.met),
        "n_unmet": sum(1 for c in decision.closure_conjuncts if not c.met),
        "l6_status": decision.status,
        "route_moved": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "conjunction_holds": summary["conjunction_holds"],
        "what_remains": (
            "the same two named things -- the from-blood cell's extraction-days composite, priced "
            "in report 224, and report 223's unowned convective velocity -- plus the correction of "
            "reached_systemically itself, now safe and deliberately left to its own report"
        ),
        "status": (
            "THE ONE GATE HOLDING THE PROGRAMME OPEN WAS ANSWERING THE WRONG QUESTION, AND A "
            "CORRECTION OF FACT WOULD HAVE TURNED IT INTO A DURABILITY VERDICT. IT NOW READS "
            "CLEARANCE, THE ENTAILMENT IS ENFORCED, AND THE VERDICT IS INVARIANT TO ANY DELIVERY "
            "CORRECTION. binding_stratum_served STAYS UNMET ON BETTER GROUNDS, L6 STAYS PARTIAL, "
            "THE PROGRAMME STAYS NOT DURABLE."
        ),
        "probe_result_before_the_fix": probe_verdict(),
    }


def probe_verdict() -> str:
    """What the probe returned before the fix, recorded as the sentence it is."""
    return str(the_probe_that_found_it()["what_it_returned_before_the_fix"]["program_verdict"])
