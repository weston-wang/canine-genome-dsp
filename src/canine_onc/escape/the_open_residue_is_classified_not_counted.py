"""Report 477 -- why each of the OPEN routes is open, read from structured fields.

"165 routes are open" is a number, and a number invites the wrong question ("can you
close them?") instead of the right one ("what would each one need?"). This module turns
the residue into a classification that can be audited per route.

**It decides nothing and closes nothing.** Every status is read from
:func:`canine_onc.escape.registry.ledgers_for`, every forward grade from
:func:`canine_onc.escape.the_forward_paths_cover_every_disease.every_disease_forward_table`.
Both are the owners of those judgements; this module only cross-tabulates them.

**Why it reads fields and not prose.** An earlier pass at this question classified routes
by grepping ``closing_mechanism`` for phrases like "did not improve" and "failed". That is
the defect this repository exists to avoid -- a keyword scan dressed as analysis, whose
answer changes when someone rewords a sentence. The two axes here are structural:

* ``meets_bar(closure.evidence)`` -- does the route carry a claim that clears the evidence
  bar? A route can carry one and still be OPEN, because the claim measures *the escape
  working*, not a closure. Forty of the open routes are in that position.
* the route's forward-arm grade -- is there an agent pointed at it, and is it deployable
  today or merely buildable?

**The finding.** 121 of the open routes have an arm graded ``closable_now``: every
component is licensed for canine use today. They are open anyway, because the registry
judges each route against the programme a veterinary oncologist would actually give --
surgery, radiation and licensed drugs -- and these arms are not in that programme. The
openness is therefore a *therapy-adoption* gap for those 121, not a missing measurement
and not a missing molecule. Fifty-six carry a measurement that documents the escape
holding; for those, the closure attempt has already been made and read out short of the
bar, and more literature search will not move them.

**One defect this surfaced.** A single open route carries no forward arm at all:
lymphoma's second programme (doxorubicin + caninized anti-CD20), route L2, CD20 antigen
loss. Forward arms are indexed per DISEASE, so a disease with more than one programme has
arms for its first only. Report 476's sweep found no ungrounded ``RouteArm`` and was right;
this is the neighbouring hole, and it is reported rather than papered over.

Limits: the cross-tabulation inherits every limit of its two sources. It says nothing about
whether any arm would work, only whether one is named and how far it reaches.
"""

from __future__ import annotations

from collections import Counter

from canine_onc.escape.evidence import Claim, Grade, Provenance, meets_bar

__all__ = [
    "open_residue_census",
    "open_residue_rows",
    "open_routes_with_no_forward_arm",
    "routes_open_with_a_deployable_arm",
    "routes_open_with_a_measured_escape",
    "the_open_residue_claim",
    "what_the_open_residue_classification_does_not_establish",
]

#: The two evidence states a route can be in, as read from meets_bar.
EVIDENCE_STATES: tuple[str, ...] = ("measured_escape", "no_claim_attached")

#: The forward-arm grades, in descending order of reach.
ARM_GRADES: tuple[str, ...] = ("closable_now", "real_path", "speculative", "no_path", "no_arm_entry")


def _arm_grade_lookup() -> dict[str, dict[str, str]]:
    """disease -> route tag -> forward-arm grade, from the forward table."""
    from canine_onc.escape.the_forward_paths_cover_every_disease import (
        every_disease_forward_table,
    )

    out: dict[str, dict[str, str]] = {}
    for disease, buckets in every_disease_forward_table()["rows"].items():
        per_tag: dict[str, str] = {}
        for grade in ARM_GRADES:
            for tag in buckets.get(grade, ()):
                per_tag[tag] = grade
        out[disease] = per_tag
    return out


def open_residue_rows() -> tuple[dict[str, object], ...]:
    """One row per OPEN route: where it is, what it measures, what is pointed at it."""
    from canine_onc.escape.registry import available_cancers, ledgers_for

    arms = _arm_grade_lookup()
    rows: list[dict[str, object]] = []
    for disease in sorted(available_cancers()):
        for ledger in ledgers_for(disease):
            for closure in ledger.closures:
                if closure.status.name != "OPEN":
                    continue
                evidence = closure.evidence
                rows.append(
                    {
                        "disease": disease,
                        "program": ledger.program,
                        "tag": closure.route.tag,
                        "axis": closure.route.axis,
                        "route": closure.route.name,
                        "evidence_state": (
                            "measured_escape"
                            if evidence is not None and meets_bar(evidence)
                            else "no_claim_attached"
                        ),
                        "evidence_grade": (
                            evidence.provenance.grade.name if evidence is not None else None
                        ),
                        "forward_arm": arms.get(disease, {}).get(
                            closure.route.tag, "no_arm_entry"
                        ),
                    }
                )
    return tuple(rows)


def open_residue_census() -> dict[str, object]:
    """The cross-tabulation, plus the three counts the report turns on."""
    rows = open_residue_rows()
    by_cell = Counter((r["evidence_state"], r["forward_arm"]) for r in rows)
    return {
        "open_routes": len(rows),
        "by_evidence_state": dict(Counter(r["evidence_state"] for r in rows)),
        "by_forward_arm": dict(Counter(r["forward_arm"] for r in rows)),
        "by_axis": dict(Counter(r["axis"] for r in rows)),
        "cross_tab": {f"{e}|{a}": n for (e, a), n in sorted(by_cell.items())},
        "with_a_deployable_arm": sum(
            1 for r in rows if r["forward_arm"] == "closable_now"
        ),
        "with_a_measured_escape": sum(
            1 for r in rows if r["evidence_state"] == "measured_escape"
        ),
        "with_no_forward_arm": sum(1 for r in rows if r["forward_arm"] == "no_arm_entry"),
    }


def routes_open_with_a_deployable_arm() -> tuple[dict[str, object], ...]:
    """OPEN routes whose arm is licensed for canine use today: an adoption gap."""
    return tuple(r for r in open_residue_rows() if r["forward_arm"] == "closable_now")


def routes_open_with_a_measured_escape() -> tuple[dict[str, object], ...]:
    """OPEN routes carrying a bar-meeting claim: the escape is measured, not assumed."""
    return tuple(r for r in open_residue_rows() if r["evidence_state"] == "measured_escape")


def open_routes_with_no_forward_arm() -> tuple[dict[str, object], ...]:
    """OPEN routes with no arm at all. Forward arms are per disease, not per programme."""
    return tuple(r for r in open_residue_rows() if r["forward_arm"] == "no_arm_entry")


def the_open_residue_claim() -> Claim:
    """DERIVED: what the open residue is made of. Moves nothing."""
    c = open_residue_census()
    return Claim(
        name="report-477-open-residue-classified",
        statement=(
            f"{c['open_routes']} escape routes are OPEN against the standard-of-care programme. "
            f"{c['with_a_deployable_arm']} of them have a forward arm whose every component is "
            f"licensed for canine use today, so their openness is a therapy-adoption gap rather "
            f"than a missing molecule: the registry judges each route against the programme a "
            f"veterinary oncologist would actually give, and those arms are not in it. "
            f"{c['with_a_measured_escape']} carry a claim that clears the evidence bar and "
            f"documents the escape holding, so for those the closure attempt has been made and "
            f"read out short of the bar; further literature search will not move them. "
            f"{c['with_no_forward_arm']} has no forward arm at all, because arms are indexed per "
            f"disease and a disease with several programmes carries arms for its first only."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_open_residue_is_classified_not_counted::"
                "open_residue_census"
            ),
            note=(
                "cross-tabulation of registry.ledgers_for (status, evidence) against "
                "every_disease_forward_table (arm grade); both owners are unchanged and no "
                "route status is read from prose"
            ),
            scope="population",
        ),
        tags=("report-477", "open-residue", "classification"),
    )


def what_the_open_residue_classification_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That the 121 routes with a deployable arm are closable by giving that arm. The arm "
            "being licensed says nothing about whether it controls the escape; that is what the "
            "evidence bar is for, and none of these has met it."
        ),
        (
            "That the 56 routes with a measured escape are permanently open. A new measurement "
            "meeting the bar would close any of them. What it says is narrower: the obvious "
            "closure has been tried and read out short, so the next move is a different "
            "mechanism, not a better literature search."
        ),
        (
            "That the classification is a judgement about biology. It is a cross-tabulation of "
            "two fields owned elsewhere, and it inherits every limit of both."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
