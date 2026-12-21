"""Report 220's measurement is WIRED: L6's barrier conjunct is met against the guarded bar, the
route is still PARTIAL, and report 220's own wiring inventory was wrong -- corrected here.

Report 220 established that L6's `barrier` conjunct reported a 7.05% shortfall only because
`cns_kinetics.BRAIN_EQUILIBRATION_MINUTES` carries an **ASSUMED** 60-minute ceiling, that inverting
the requirement gives an allowance of 49.05 min, and that PMID 810575 measured the quantity at a
time constant of 1.154 min -- a breaking factor of **42.5x** that survives a declared tenfold
adverse transfer penalty. It inventoried the wiring act and declined to perform it. This module
performs it, and audits what performing it touched.

What was wired
---------------
Two edits in `_decide_l6`, and nothing else in the status machinery:

1. the `barrier` conjunct's ``met`` goes False -> True, with report 220's evidence, its three named
   transfers and report 208's scope restriction carried in the conjunct's own text; and its
   ``what_would_meet_it`` field is repurposed to record what would UNMEET it, since a met conjunct
   owes a reader its falsification rather than its remedy;
2. the deciding sweep moves from ``sweep_measured_penetration(bar=guarded)``, over the bracket the
   assumed ceiling gives, to ``sweep_penetration_on_the_measured_equilibration()``, over the bracket
   the measurement gives with its tenfold penalty. The superseded sweep is **retired at this route**
   rather than kept alongside, so exactly one sweep still decides it (report 105's convention), and
   ``sweep_measured_penetration`` itself is unchanged for its other consumers.

The result the gate produced
-----------------------------
L6's deciding sweep is now **ROBUSTLY_CLOSED at a closed fraction of 1.0**, and the route is
**PARTIAL**. That is the monotone-downward gate doing its work on a live met conjunct rather than on
a probe: ``_status_from_conjunction`` maps a ROBUSTLY_CLOSED sweep with any unmet conjunct to
PARTIAL, so the strongest barrier evidence the package has ever carried cannot promote the route
while `magnitude` and `binding_stratum_served` stand. See :func:`the_gate_held_on_a_live_conjunct`.
The lymphoma programme stays **NOT DURABLE**. Read ``program_closure_summary()``; do not assert it.

Report 220's inventory was wrong, and this is the correction
-------------------------------------------------------------
Report 220 stated that wiring would touch "**21** recorded conclusions that name `barrier` among
L6's unmet conjuncts, spread over the 33 modules that mention an unmet conjunct". Both figures came
from a line-oriented grep that counted any line containing both "unmet" and "barrier" -- which swept
in every line of ``l6_blood_nerve_barrier_traversal`` whose own **module name** contains the word,
and report 220's own lines. **Neither 21 nor 33 is a count of anything.**

The real census is computed here rather than asserted. Scanning the package for
``barrier[ _]conjunct`` gives **39 mentions in 11 modules**, which classify as:

* **10 IDENTIFIER** -- a function, constant or ``__all__`` entry whose name contains the phrase.
  Not a claim.
* **16 NO_STATUS_CLAIM** -- prose that mentions the conjunct without asserting its status.
* **13 STATUS_CLAIM** -- prose that asserts whether the conjunct is met, and therefore needs a
  verdict. These are hand-adjudicated in :func:`status_claim_adjudication`, whose coverage is
  **asserted, not hoped**, exactly as ``stale_claim_audit`` does it.

Of the 13, **nine were corrected in place** and four stand. The nine are listed with what each said
and why it is superseded. **The adjudication burden was smaller than report 220 claimed and its
shape was different**: most of the package's barrier-conjunct text is history that stays true,
because the reports wrote it as history.

What the correction does NOT excuse
------------------------------------
Report 220's substantive finding is unaffected -- the measurement, the 42.5-fold breaking factor and
the three named transfers are unchanged. What was wrong was an inventory of the package's own text,
produced by a grep whose output was not inspected. That is a defect of the same class this sequence
of reports keeps finding in the package, committed by the report that was finding them. It is
recorded here rather than quietly fixed; see :data:`THE_INVENTORY_WAS_A_GREP_NOT_A_CENSUS`.

Credit
-------
The measurement, its transfers and its breaking factor are report 220's and are read from
``l6_measured_brain_equilibration``, not redeclared. The status gate is report 199's; the guard
convention report 202's; the corrected estimator report 178's; the arm match report 180's; the scope
restriction report 208's. Limitations in :func:`what_the_wiring_does_not_establish` (twelve).
"""

from __future__ import annotations

import pathlib
import re
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "IDENTIFIER_PATTERN",
    "MENTION_PATTERN",
    "STALE_TEST_ASSERTIONS",
    "STATUS_PATTERN",
    "THE_CENSUS_SCOPE_WAS_SOURCE_PROSE_NOT_THE_SUITE",
    "THE_CONJUNCT_IS_MET_AND_THE_ROUTE_IS_NOT",
    "THE_INVENTORY_WAS_A_GREP_NOT_A_CENSUS",
    "THE_SUPERSEDED_SWEEP_IS_RETIRED_AT_THIS_ROUTE_ONLY",
    "BarrierMention",
    "StatusClaimVerdict",
    "barrier_conjunct_mentions",
    "barrier_conjunct_test_mentions",
    "barrier_conjunct_wiring_claim",
    "decide_barrier_conjunct_wiring",
    "mention_census",
    "report_220s_inventory_was_wrong",
    "status_claim_adjudication",
    "status_claim_coverage",
    "the_census_did_not_cover_the_test_suite",
    "the_gate_held_on_a_live_conjunct",
    "the_wiring_performed",
    "what_the_wiring_does_not_establish",
]


#: What counts as a mention of the conjunct, for the census.
MENTION_PATTERN: str = r"barrier[ _]conjunct"
#: A mention that is part of an identifier rather than a sentence.
IDENTIFIER_PATTERN: str = r"barrier_conjunct"
#: A mention that asserts the conjunct's status, and therefore needs a verdict.
STATUS_PATTERN: str = r"\b(met|unmet|withdraw\w*|refused|fails?|short|closed|robustly)\b"


THE_CONJUNCT_IS_MET_AND_THE_ROUTE_IS_NOT: str = (
    "L6's deciding sweep is ROBUSTLY_CLOSED at a closed fraction of 1.0 and the route is PARTIAL. "
    "That is _status_from_conjunction's monotone-downward gate operating on a LIVE met conjunct "
    "rather than on one of audit_closure_guards' probes: the strongest barrier evidence the package "
    "has ever carried cannot promote the route while magnitude and binding_stratum_served stand. "
    "Invariant 7 is enforced by construction here, not by discipline."
)

THE_INVENTORY_WAS_A_GREP_NOT_A_CENSUS: str = (
    "Report 220 said wiring would touch 21 recorded conclusions across 33 modules. Both numbers came "
    "from a line-oriented grep counting any line containing both 'unmet' and 'barrier', which "
    "matched every line of l6_blood_nerve_barrier_traversal because its MODULE NAME contains the "
    "word, plus report 220's own lines. Neither figure counts anything. The computed census is 39 "
    "mentions in 11 modules: 10 identifiers, 16 mentions with no status claim, and 13 status claims "
    "of which nine were corrected in place. Publishing a grep's output as an inventory is the "
    "defect class this sequence of reports keeps finding, committed by the report finding them."
)

THE_SUPERSEDED_SWEEP_IS_RETIRED_AT_THIS_ROUTE_ONLY: str = (
    "sweep_measured_penetration(bar=guarded) no longer decides L6 and is otherwise unchanged: it "
    "still returns PARAMETER_SENSITIVE at 0.8447 for anyone who calls it, and "
    "corrected_phi_bracket() still computes 0.6134-0.9896 on the ASSUMED equilibration span for its "
    "other readers. Nothing in cns_kinetics moved, and measured_phi_bracket() still returns its own "
    "retired reading for the nine consumers report 201 has yet to adjudicate. One route's deciding "
    "sweep was replaced; no shared quantity was re-blessed."
)


#: The census's own scope defect, found by running the suite rather than by the census.
#:
#: ``barrier_conjunct_mentions`` globs ``*.py`` in the escape package. The test suite is a
#: SECOND population of recorded conclusions about this conjunct, and the 13-row adjudication
#: did not reach it: ten assertions across nine tests still pinned the pre-wiring state. Nine
#: Nine tests failed on the first full run and one further assertion surfaced only on the
#: second, inside a test that had already failed, because a failed assertion ends its test and
#: masks every assertion after it. A census whose scope is "the package" is not a census of
#: "what this repository asserts". The suite does NOT mention the conjunct more often than the
#: package does -- the computed figures are 29 mentions against 40, and 9 status claims against
#: 13 -- so scope, not volume, is the whole of the defect.
THE_CENSUS_SCOPE_WAS_SOURCE_PROSE_NOT_THE_SUITE: str = (
    "the 13-row adjudication covered source prose in the escape package and NOT the test "
    "suite. Twelve assertions across seven tests, plus one recorded constant that two further "
    "tests compared against, pinned the pre-wiring state. The gap is one of SCOPE, not of "
    "volume or of care: a grep over src/ cannot see a pin in tests/, and the pins are where "
    "the state is actually checked"
)

#: The nine failing tests, each with the quantity that moved under it and how many of its own
#: assertion lines were stale. Named, not counted, because a count is what report 220's
#: inventory offered and it was wrong. The two rows with nought stale assertions of their own
#: failed on a stale RECORDED CONSTANT -- ``sweep_resolution_audit.ROUTE_SWEEP_TRANSITIONS`` --
#: which they compare the live audit against; correcting the constant fixed both.
STALE_TEST_ASSERTIONS: tuple[tuple[str, str, int], ...] = (
    (
        "test_every_route_verdict_is_exact_in_its_swept_parameter",
        "live transitions == recorded table; _decide_l6 went 1 -> 0",
        0,
    ),
    (
        "test_report_103_l8s_closure_is_not_a_boundary_artefact",
        "same recorded table, compared again from L8's test",
        0,
    ),
    (
        "test_exactly_one_sweep_decides_each_route_after_the_promotions",
        "the only route with an interior transition; now there is none",
        3,
    ),
    (
        "test_report_200_the_gate_held_and_the_route_did_not_move",
        "barrier_sweep_now: PARAMETER_SENSITIVE -> ROBUSTLY_CLOSED",
        1,
    ),
    (
        "test_report_201_l6_carries_one_unmet_conjunct_and_does_not_move",
        "unmet conjunct count 3 -> 2, asserted twice in one test",
        2,
    ),
    (
        "test_report_202_the_guard_is_applied_and_the_route_moves_away_from_closure",
        "l6_sweep_after, unmet_after and conjuncts_met, all live keys",
        3,
    ),
    (
        "test_report_210_does_not_move_l6_and_states_its_limits",
        "conjuncts_unmet set, read live from decide_arm_access_resolution",
        1,
    ),
    (
        "test_report_211_does_not_move_l6_or_disturb_any_closure",
        "conjuncts_unmet set, read live from decide_bidirectional_seeding",
        1,
    ),
    (
        "test_report_212_widens_three_numbers_without_withdrawing_them",
        "conjuncts_unmet set, read live from decide_pinned_transport_coefficients",
        1,
    ),
)


@dataclass(frozen=True, slots=True)
class BarrierMention:
    """One mention of the barrier conjunct in the package's own source."""

    module: str
    line: int
    text: str
    kind: str

    def __post_init__(self) -> None:
        if self.kind not in ("IDENTIFIER", "NO_STATUS_CLAIM", "STATUS_CLAIM"):
            raise ValueError(f"unknown kind {self.kind!r}")


@dataclass(frozen=True, slots=True)
class StatusClaimVerdict:
    """A hand verdict on one status-claiming mention, matched by a distinctive substring."""

    module: str
    text_contains: str
    verdict: str
    why: str

    def __post_init__(self) -> None:
        if self.verdict not in ("CORRECTED IN PLACE", "STANDS AS HISTORY", "STANDS AS CURRENT"):
            raise ValueError(f"unknown verdict {self.verdict!r}")
        if not self.why.strip():
            raise ValueError("every verdict states its reason")


_ADJUDICATION: tuple[StatusClaimVerdict, ...] = (
    StatusClaimVerdict(
        module="l6_barrier_conjunct_closure.py",
        text_contains="met on a convention five sibling routes do not share",
        verdict="CORRECTED IN PLACE",
        why=(
            "report 200's consequence said the conjunct is met only on the unguarded convention and "
            "not on the siblings'. Report 221 meets it under the siblings' own guarded convention, "
            "so the convention dependence is gone. The sentence is kept and annotated rather than "
            "deleted, because it was true when written"
        ),
    ),
    StatusClaimVerdict(
        module="l6_barrier_conjunct_closure.py",
        text_contains="WAS MET ON TWO CORRECTIONS WIRED TOGETHER",
        verdict="CORRECTED IN PLACE",
        why=(
            "report 200's status string ended at report 202's withdrawal and would read to a "
            "reader as the live state. Annotated with report 221's re-meeting on different and "
            "stronger evidence than report 200's own"
        ),
    ),
    StatusClaimVerdict(
        module="l6_barrier_conjunct_closure.py",
        text_contains="met for the first time in ninety reports",
        verdict="STANDS AS HISTORY",
        why=(
            "a Claim statement recording what report 200 found. It was the first meeting of the "
            "conjunct and it was on two corrections; both remain true of report 200"
        ),
    ),
    StatusClaimVerdict(
        module="l6_effector_rate_factorisation.py",
        text_contains="met in report 200 at 1.0224x unguarded, is withdrawn at",
        verdict="CORRECTED IN PLACE",
        why=(
            "report 197's record of what applying the guard cost. The cost was real; the sentence "
            "describes the live sweep and the live sweep is ROBUSTLY_CLOSED again. Annotated, with "
            "report 202's own finding -- that L6 belongs in the guard set -- explicitly preserved"
        ),
    ),
    StatusClaimVerdict(
        module="l6_margin_guard_application.py",
        text_contains="Report 200 then met L6's barrier conjunct on that bare bar",
        verdict="STANDS AS HISTORY",
        why="an accurate account of what report 200 did and against which bar",
    ),
    StatusClaimVerdict(
        module="l6_margin_guard_application.py",
        text_contains="MET (1.0224x)",
        verdict="CORRECTED IN PLACE",
        why=(
            "report 202's before/after table. Its 'after' column is the live state as of report "
            "202 and a reader takes a table as current, so report 221's figure is appended to the "
            "row rather than the row being rewritten"
        ),
    ),
    StatusClaimVerdict(
        module="l6_margin_guard_application.py",
        text_contains="THE BARRIER CONJUNCT REPORT 200 MET IS",
        verdict="CORRECTED IN PLACE",
        why=(
            "report 202's headline status string. Annotated to say the conjunct now clears the very "
            "bar this report introduced, and that report 202's own act is undisturbed"
        ),
    ),
    StatusClaimVerdict(
        module="l6_measured_brain_equilibration.py",
        text_contains="was short by 7.05% against an ASSUMED equilibration bound",
        verdict="STANDS AS CURRENT",
        why=(
            "report 220's own title statement, describing the state it found and corrected. It is "
            "the premise of the wiring, not a claim about the state after it"
        ),
    ),
    StatusClaimVerdict(
        module="l6_measured_brain_equilibration.py",
        text_contains="met False -> True, with this module's evidence",
        verdict="CORRECTED IN PLACE",
        why=(
            "report 220's inventory listed this as an act that WOULD be performed. Marked "
            "PERFORMED, so the inventory does not read as outstanding work"
        ),
    ),
    StatusClaimVerdict(
        module="l6_measured_population.py",
        text_contains="the barrier conjunct is MET ",
        verdict="CORRECTED IN PLACE",
        why=(
            "a runtime f-string computed from corrected_phi_bracket(), which still uses the ASSUMED "
            "span. The string stays correct for its own bracket, but that bracket no longer decides "
            "L6, so a comment now says which bracket does. The code is untouched"
        ),
    ),
    StatusClaimVerdict(
        module="l6_refutation_not_requirement.py",
        text_contains="Report 202 then withdrew the barrier conjunct",
        verdict="STANDS AS HISTORY",
        why=(
            "a comment narrating how the live count reached 2. The adjoining structured field that "
            "asserts WHY it is 2 is corrected separately; the narrative of report 202's act is "
            "accurate"
        ),
    ),
    StatusClaimVerdict(
        module="l6_refutation_not_requirement.py",
        text_contains="Report 200's limits all stand",
        verdict="CORRECTED IN PLACE",
        why=(
            "one of report 200's four limits -- the convention dependence -- is removed by report "
            "221. Annotated to say which one went and that the other three, including report 208's "
            "structural peripheral-nerve restriction, stand unchanged"
        ),
    ),
    StatusClaimVerdict(
        module="lymphoma_closure_program.py",
        text_contains="was nonetheless refused for a margin the guard would reject",
        verdict="CORRECTED IN PLACE",
        why=(
            "the comment inside _decide_l6 explaining report 202's act. A pointer is appended "
            "saying the guard stays and the conjunct is now met AGAINST it rather than beside it, "
            "because this comment sits immediately above the wiring it would otherwise contradict"
        ),
    ),
)


def _escape_root() -> pathlib.Path:
    """The package directory this module lives in."""
    return pathlib.Path(__file__).resolve().parent


def barrier_conjunct_mentions() -> tuple[BarrierMention, ...]:
    """Every mention of the barrier conjunct in the package's own source, classified by rule.

    ``__init__.py`` is skipped because it re-exports names and carries no claims, and this module
    is skipped because it is the auditor rather than the audited -- counting its own prose would
    make the census grow every time the census is described, which is the defect report 220's
    inventory committed in reverse.
    """
    mention = re.compile(MENTION_PATTERN, re.IGNORECASE)
    identifier = re.compile(IDENTIFIER_PATTERN, re.IGNORECASE)
    status = re.compile(STATUS_PATTERN, re.IGNORECASE)
    out: list[BarrierMention] = []
    for path in sorted(_escape_root().glob("*.py")):
        if path.name in ("__init__.py", "l6_barrier_conjunct_wiring.py"):
            continue
        for i, line in enumerate(path.read_text().splitlines(), 1):
            if not mention.search(line):
                continue
            if identifier.search(line):
                kind = "IDENTIFIER"
            elif status.search(line):
                kind = "STATUS_CLAIM"
            else:
                kind = "NO_STATUS_CLAIM"
            out.append(
                BarrierMention(module=path.name, line=i, text=line.strip(), kind=kind)
            )
    return tuple(out)


def mention_census() -> dict[str, object]:
    """The computed census, which is what report 220's inventory should have been."""
    mentions = barrier_conjunct_mentions()
    counts: dict[str, int] = {}
    for m in mentions:
        counts[m.kind] = counts.get(m.kind, 0) + 1
    return {
        "n_mentions": len(mentions),
        "n_modules": len({m.module for m in mentions}),
        "counts": counts,
        "modules": tuple(sorted({m.module for m in mentions})),
        "pattern": MENTION_PATTERN,
        "what_a_kind_means": {
            "IDENTIFIER": "a function, constant or __all__ entry whose name contains the phrase",
            "NO_STATUS_CLAIM": "prose that mentions the conjunct without asserting its status",
            "STATUS_CLAIM": "prose that asserts whether the conjunct is met, so it needs a verdict",
        },
    }


def status_claim_adjudication() -> tuple[StatusClaimVerdict, ...]:
    """Every status-claiming mention, with a hand verdict. Coverage is asserted, not hoped."""
    return _ADJUDICATION


def status_claim_coverage() -> dict[str, object]:
    """Does the adjudication table cover every status claim exactly once?"""
    claims = [m for m in barrier_conjunct_mentions() if m.kind == "STATUS_CLAIM"]
    matched: list[tuple[str, int]] = []
    for c in claims:
        hits = [
            e
            for e in _ADJUDICATION
            if e.module == c.module and e.text_contains in c.text
        ]
        matched.append((f"{c.module}:{c.line}", len(hits)))
    return {
        "status_claims": len(claims),
        "adjudication_entries": len(_ADJUDICATION),
        "every_claim_matched_exactly_once": all(n == 1 for _, n in matched),
        "unmatched": tuple(k for k, n in matched if n == 0),
        "ambiguous": tuple(k for k, n in matched if n > 1),
        "corrected_in_place": sum(1 for e in _ADJUDICATION if e.verdict == "CORRECTED IN PLACE"),
        "stands_as_history": sum(1 for e in _ADJUDICATION if e.verdict == "STANDS AS HISTORY"),
        "stands_as_current": sum(1 for e in _ADJUDICATION if e.verdict == "STANDS AS CURRENT"),
    }


def report_220s_inventory_was_wrong() -> dict[str, object]:
    """The correction to report 220's wiring inventory, with the real figures."""
    census = mention_census()
    coverage = status_claim_coverage()
    return {
        "report_220_claimed_conclusions": 21,
        "report_220_claimed_modules": 33,
        "how_those_numbers_were_produced": (
            "a line-oriented grep counting any line containing both 'unmet' and 'barrier', whose "
            "output was not inspected. It matched every such line of "
            "l6_blood_nerve_barrier_traversal because that module's NAME contains the word, and "
            "report 220's own lines"
        ),
        "actual_mentions": census["n_mentions"],
        "actual_modules": census["n_modules"],
        "actual_status_claims": coverage["status_claims"],
        "actual_corrections_applied": coverage["corrected_in_place"],
        "the_burden_was_smaller_and_differently_shaped": (
            "most of the package's barrier-conjunct text is history that stays true, because the "
            "reports wrote it as history. Thirteen mentions assert a status and nine needed "
            "correction; the rest are identifiers, incidental mentions, or accurate accounts of "
            "what reports 200 and 202 did"
        ),
        "what_is_unaffected": (
            "report 220's substantive finding. The measurement, the 42.5-fold breaking factor, the "
            "three named transfers and the ROBUSTLY_CLOSED sweep are unchanged. What was wrong was "
            "an inventory of the package's own text"
        ),
        "statement": THE_INVENTORY_WAS_A_GREP_NOT_A_CENSUS,
    }


def the_wiring_performed() -> dict[str, object]:
    """The two edits, and the live figures they produced."""
    from canine_onc.escape.l6_measured_population import sweep_measured_penetration
    from canine_onc.escape.lymphoma_closure_program import _decide_l6

    decision = _decide_l6()
    conjuncts = {c.name: c.met for c in decision.closure_conjuncts}
    retired = sweep_measured_penetration(bar=0.099)
    return {
        "edit_1": (
            "the barrier conjunct's met goes False -> True, carrying report 220's evidence, its "
            "three named transfers and report 208's scope restriction; what_would_meet_it is "
            "repurposed to record what would UNMEET it, because a met conjunct owes a reader its "
            "falsification rather than its remedy"
        ),
        "edit_2": (
            "the deciding sweep moves to sweep_penetration_on_the_measured_equilibration(), and "
            "the superseded sweep is retired AT THIS ROUTE, so exactly one sweep still decides it"
        ),
        "conjuncts": conjuncts,
        "n_met": sum(1 for v in conjuncts.values() if v),
        "n_unmet": sum(1 for v in conjuncts.values() if not v),
        "unmet": tuple(n for n, v in conjuncts.items() if not v),
        "live_sweep_verdict": decision.sweep_result.verdict.name,
        "live_sweep_closed_fraction": decision.sweep_result.closed_fraction,
        "retired_sweep_still_callable_at": retired.closed_fraction,
        "route_status": decision.status,
        "retirement_is_local": THE_SUPERSEDED_SWEEP_IS_RETIRED_AT_THIS_ROUTE_ONLY,
    }


def the_gate_held_on_a_live_conjunct() -> dict[str, object]:
    """The structural observation: the monotone gate was exercised for real, not by a probe."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    decision = _decide_l6()
    summary = program_closure_summary()
    return {
        "sweep_verdict": decision.sweep_result.verdict.name,
        "sweep_derived_status_would_be": "CLOSED",
        "status_after_the_gate": decision.status,
        "unmet_conjuncts": tuple(c.name for c in decision.closure_conjuncts if not c.met),
        "route_in_partial": summary["partial"],
        "programme_verdict": summary["verdict"],
        "conjunction_holds": summary["conjunction_holds"],
        "why_this_matters": (
            "audit_closure_guards probes this path by constructing a decision; until report 221 the "
            "package had never had a ROBUSTLY_CLOSED L6 sweep in live code. It does now, and the "
            "route is still PARTIAL, so the guarantee is observed and not merely probed"
        ),
        "statement": THE_CONJUNCT_IS_MET_AND_THE_ROUTE_IS_NOT,
    }


def _suite_path() -> pathlib.Path:
    """The escape suite, which is the second population the census did not reach."""
    return _escape_root().parents[2] / "tests" / "test_onc_escape.py"


def barrier_conjunct_test_mentions() -> tuple[BarrierMention, ...]:
    """The same scan, run over the test suite, because the package scan was not the whole claim.

    Classified by the same three rules, so the two populations are comparable. ``module`` holds
    the file name for symmetry with :func:`barrier_conjunct_mentions`.
    """
    path = _suite_path()
    if not path.exists():  # pragma: no cover - the suite is present in every checkout
        return ()
    mention = re.compile(MENTION_PATTERN, re.IGNORECASE)
    identifier = re.compile(IDENTIFIER_PATTERN, re.IGNORECASE)
    status = re.compile(STATUS_PATTERN, re.IGNORECASE)
    out: list[BarrierMention] = []
    for i, line in enumerate(path.read_text().splitlines(), 1):
        if not mention.search(line):
            continue
        if identifier.search(line):
            kind = "IDENTIFIER"
        elif status.search(line):
            kind = "STATUS_CLAIM"
        else:
            kind = "NO_STATUS_CLAIM"
        out.append(BarrierMention(module=path.name, line=i, text=line.strip(), kind=kind))
    return tuple(out)


def the_census_did_not_cover_the_test_suite() -> dict[str, object]:
    """This report's own defect, computed: the census's scope was the package, not the repo.

    The ten stale assertions were not found by any detector in this repository. They were found
    by running the suite, which is the only thing that reads them. That is worth stating
    plainly: the adjudication table is a hand census of PROSE, and prose is the population least
    able to hold a stale number, because nothing executes it. The pins are the population most
    able to, and they were out of scope.
    """
    pkg = barrier_conjunct_mentions()
    suite = barrier_conjunct_test_mentions()
    pkg_status = tuple(m for m in pkg if m.kind == "STATUS_CLAIM")
    suite_status = tuple(m for m in suite if m.kind == "STATUS_CLAIM")
    return {
        "the_defect": THE_CENSUS_SCOPE_WAS_SOURCE_PROSE_NOT_THE_SUITE,
        "scope_of_the_adjudication": "src/canine_onc/escape/*.py, excluding __init__ and itself",
        "population_it_missed": str(_suite_path().relative_to(_escape_root().parents[2])),
        "n_package_mentions": len(pkg),
        "n_suite_mentions": len(suite),
        "n_package_status_claims": len(pkg_status),
        "n_suite_status_claims": len(suite_status),
        "the_suite_mentions_it_more_than_the_package": len(suite) > len(pkg),
        "stale_tests": STALE_TEST_ASSERTIONS,
        "n_stale_tests": len(STALE_TEST_ASSERTIONS),
        "n_stale_assertion_sites": sum(k for _n, _d, k in STALE_TEST_ASSERTIONS),
        "n_stale_recorded_constants": 1,
        "the_stale_constant": "sweep_resolution_audit.ROUTE_SWEEP_TRANSITIONS['_decide_l6']",
        "n_tests_that_failed_on_the_constant_alone": sum(
            1 for _n, _d, k in STALE_TEST_ASSERTIONS if k == 0
        ),
        "n_tests_failing_on_the_first_full_run": 9,
        "n_assertions_surfacing_only_on_the_second_run": 1,
        "why_the_last_one_hid": (
            "a failed assertion ends its test, so every assertion after it in the same test is "
            "unevaluated. Report 201's test held two pins on the same count and only the first "
            "could fail"
        ),
        "found_by": "running the suite, not by any detector in this repository",
        "what_would_have_found_them": (
            "a detector that scans tests/ for a literal compared against a live escape value and "
            "reports the pair, which is the interprocedural kind inference report 199 named and "
            "nothing has built. Widening this census to tests/ would catch the mentions but not "
            "the pins: most of these tests never write the words 'barrier conjunct' on the "
            "stale line at all -- they assert a set, a count or a verdict string"
        ),
        "n_stale_tests_the_words_would_not_have_caught": sum(
            1 for n, _d, _k in STALE_TEST_ASSERTIONS if "202" not in n and "200" not in n
        ),
        "corrected": True,
        "route_moved": False,
    }


def barrier_conjunct_wiring_claim() -> Claim:
    """The claim: the conjunct is met against the guarded bar, and the route did not move."""
    return Claim(
        name="L6 barrier conjunct met against the guarded bar, route unmoved",
        statement=(
            "L6's barrier conjunct is met on report 220's measured equilibration time, against the "
            "margin-guarded bar the five sibling routes use, with the deciding sweep "
            "ROBUSTLY_CLOSED at 1.0 under a declared tenfold adverse transfer penalty. The route "
            "is PARTIAL and the programme NOT DURABLE, because magnitude and "
            "binding_stratum_served are unmet and the status gate is monotone downward. Report "
            "220's wiring inventory of 21 conclusions across 33 modules was a grep's output and is "
            "corrected to a computed census of 39 mentions in 11 modules, 13 of them status claims, "
            "of which nine were corrected in place."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "l6_measured_brain_equilibration (report 220) for the measurement and its "
                "transfers; lymphoma_closure_program's own status gate (report 199) for the "
                "result; this module's computed census for the inventory correction"
            ),
            note=(
                "A wiring act and an audit of it. No new measurement. The conjunct's meeting is "
                "report 220's TRANSFERRED claim; what is DERIVED here is that meeting it leaves the "
                "route PARTIAL, and the census that corrects report 220's inventory."
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the intravascular/intraparenchymal stratum, per report 208's restriction. The "
                "binding peripheral-nerve stratum's own barrier is report 216's adverse canine "
                "measurement and is untouched"
            ),
            stipulated_inputs=(
                (
                    "report 220's efflux-to-influx symmetry stipulation, inherited unchanged and "
                    "still the single load-bearing step in the chain that is not a measurement"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "barrier", "wiring", "self-correction"),
    )


def decide_barrier_conjunct_wiring() -> dict[str, object]:
    """The module's summary: what was wired, what the gate did, and what the census corrected."""
    return {
        "wiring": the_wiring_performed(),
        "gate": the_gate_held_on_a_live_conjunct(),
        "census": mention_census(),
        "coverage": status_claim_coverage(),
        "inventory_correction": report_220s_inventory_was_wrong(),
        "claim": barrier_conjunct_wiring_claim(),
    }


def what_the_wiring_does_not_establish() -> tuple[str, ...]:
    """Twelve limits."""
    return (
        (
            "It does not close L6. magnitude and binding_stratum_served are unmet, the gate is "
            "monotone downward, and the route is PARTIAL with a ROBUSTLY_CLOSED sweep."
        ),
        (
            "It does not address the binding stratum. Report 208 scoped this conjunct to the "
            "intravascular/intraparenchymal stratum; report 216 measured the peripheral nerve's "
            "barrier separately and adversely."
        ),
        (
            "It inherits every limit of report 220, including that no canine measurement is "
            "supplied, that the figure is read from an indexed abstract, and that the tenfold "
            "inflation is a declared penalty rather than a confidence interval."
        ),
        (
            "The efflux-to-influx symmetry stipulation is inherited unchanged and is still the only "
            "load-bearing step in the chain that is not a measurement."
        ),
        (
            "Nothing in cns_kinetics moved. BRAIN_EQUILIBRATION_MINUTES keeps its assumed span and "
            "corrected_phi_bracket() keeps computing on it, so this route's sweep and that "
            "function now rest on different equilibration inputs -- deliberately, and declared."
        ),
        (
            "That divergence is itself a defect shape the package names elsewhere: two live "
            "readings of one quantity. It is accepted here because consolidating it means moving "
            "the shared constant, which is report 201's unpaid debt and not this report's act."
        ),
        (
            "It does not pay report 201's debt. measured_phi_bracket()'s nine unadjudicated "
            "consumers are untouched."
        ),
        (
            "The census pattern is lexical. A claim about the conjunct's status phrased without the "
            "words 'barrier conjunct' is not found by it, and no claim is made that none exists."
        ),
        (
            "The STATUS_PATTERN heuristic classifies by the presence of a status word on the same "
            "line. A status claim split across two lines such that neither carries both the phrase "
            "and a status word would be classed NO_STATUS_CLAIM."
        ),
        (
            "The nine corrections are annotations, not rewrites. Every superseded sentence is kept "
            "and marked, so a reader sees what was believed and when, which also means the package "
            "now carries more superseded text than before."
        ),
        (
            "report_220s_inventory_was_wrong() corrects an inventory, not a finding. Report 220's "
            "measurement, breaking factor and transfers are unchanged."
        ),
        (
            "The gate observation is about this package's own machinery and says nothing about "
            "whether the conjunction L6 states is the right conjunction. Report 218 recorded that "
            "ClosureConjunct still cannot express an arm disjunction, and it still cannot."
        ),
        (
            "it does not establish that this report's own census was complete. Its scope was "
            "source prose in the escape package; twelve stale assertions across seven tests, "
            "and one recorded constant two further tests compare against, were found by RUNNING "
            "THE SUITE and by nothing else. See the_census_did_not_cover_the_test_suite"
        ),
        (
            "it does not restore the resolution the audit lost. With L6's interior transition "
            "gone a second time, sweep_resolution_audit records nought transitions on every "
            "route, so it can now detect a boundary artefact NOWHERE -- a loss recorded in the "
            "constant's own note and pinned by its test, not a result"
        ),
    )
