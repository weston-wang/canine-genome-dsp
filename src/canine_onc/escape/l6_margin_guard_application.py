"""L6, report 202: the guard the route was refused by but not judged against.

Report 197 found L6's resident-effector arm clears this route's requirement across the **whole**
measured effector-to-target bracket once the recruitment-competent genotype arm is read instead of
the ``Ccr2``-null one, at a worst-corner margin of 1.0110x. It then refused the closure, in its own
words, because "this programme does not close on 1.1%", and recommended applying the margin guard
to L6 -- deferring the act "because changing the guard set moves five other routes' published
arithmetic and that belongs in its own report".

This is that report. It performs the act and finds the stated reason for deferring it was false.

Two standards, and the route was held to neither
------------------------------------------------
The repository declares exactly two margin standards:

* **unanimity on the deciding sweep** -- ``RobustVerdict.ROBUSTLY_CLOSED`` requires every sample in
  the bracket to close, and :func:`_status_from_sweep` maps anything short of it below ``CLOSED``;
* **the margin guard** -- ``MARGIN_GUARD = 0.10``, which L4, L5, L7, L8 and L10 apply in executable
  code and which ``guard_consistency_audit`` reads from the predicate rather than the prose.

A margin of 1.1% is neither. It is not a bound anywhere in the package: no constant holds it, no
predicate tests it, and no audit pins it. So between reports 197 and 201 the route was refused by a
threshold that did not exist, while its deciding sweep was run against the **bare** bar -- the
weaker of the two declared standards. Report 200 then met L6's barrier conjunct on that bare bar
and recorded, inside the conjunct, that the guarded requirement of 0.660 is failed at 0.9295x.

Having it both ways is the defect. A route cannot be refused for thinness on one sub-requirement
while being credited on another at a margin the same thinness would reject.

What the guard does when applied
--------------------------------
``_decide_l6`` now computes ``LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)`` in its own code and
passes it to the deciding sweep, so the audit detects the route automatically. The consequences,
all of them downward:

======================================  =================  ==================
quantity                                before            after
======================================  =================  ==================
guarded routes                          5                 **6**
L6 deciding sweep                       ROBUSTLY_CLOSED   PARAMETER_SENSITIVE
L6 closed fraction                      1.0000            **0.8447**
barrier conjunct                        MET (1.0224x)     **UNMET (0.9295x)**  [report 221: MET again, 42.5x]
magnitude conjunct                      unmet (undeclared) unmet (**declared**)
L6 status                               PARTIAL           PARTIAL
programme verdict                       NOT DURABLE       NOT DURABLE
======================================  =================  ==================

L6 goes from one met conjunct and one unmet to **two unmet**. That is a route moving *away* from
closure, which is the direction a conservative act moves a route, and it is reported as such.

The deferral reason was false
-----------------------------
Adding L6 to the guard set changes L6's predicate and the audit's pinned expectation. It changes
**nothing** in L4, L5, L7, L8 or L10: those five already applied the guard, their predicates were
not touched, and :func:`the_deferral_reason_was_false` checks that every one of them still reports
the same status and the same sweep verdict. The act was deferred for five reports on a cost that
was not there.

The grade bar was over-specified too
------------------------------------
L6's magnitude conjunct demanded "a named arm carrying a **canine rate**". The arm that closed L4,
L5, L7, L8 and L10 is ``Grade.TRANSFERRED`` -- PMID 27856424's own statement is that the target is
canine and the macrophages are canine in vitro, while "the in-vivo effector compartment is murine".
So the conjunct demanded of L6 a grade five of the nine closed routes do not hold. This is the same
shape report 201 found in the shape conjunct: a route-level requirement written stricter than
invariant 7, which closes on *real data OR a rigorous model* and whose ``Grade`` ladder makes
MEASURED, TRANSFERRED and DERIVED all closing grades. The conjunct now states the bar as
``TRANSFERRED`` or better, and it is still unmet -- the arm falls short on magnitude, not on grade.

Which form of the guard L6 takes
--------------------------------
``what_the_guard_costs`` records that two forms are in use: L8 multiplies the bar (0.0990/day) and
L10 divides it (0.0818/day), appropriate to a kill that must exceed a bar versus a residual growth
that must fall under one. L6's barrier predicate tests a penetration against ``bar / systemic``, a
threshold to be exceeded, so it takes the **multiplying** form. The requirement moves from 0.600 to
0.660 and the corrected bracket's pessimistic end of 0.6134 falls 7.05% short.

What this does not do
---------------------
It does not close L6, and it does not open it. It makes both of L6's priced sub-requirements fail
against a bar the rest of the conjunction's rate-decided routes are already held to, which is
worse news about this route than the repository carried before, stated plainly.

Limitations
-----------
``MARGIN_GUARD`` is itself an assumed 10%; nothing here derives it, and a different value would move
both margins. Applying the guard to L6 does not settle whether L1, L2, L3 and L9 should also apply
it -- L1, L2 close by irrelevance and carry no sweep, L3 composes two suppressors, L9 closes on a
canine-measured depletion rate with large headroom, and none of the four was examined here. The
guarded sweep's closed fraction of 0.8447 is the fraction of a log-uniform bracket, not a
probability of anything biological.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "GUARD_SET_BEFORE_THIS_REPORT",
    "THE_UNDECLARED_THRESHOLD",
    "GuardedMargin",
    "decide_margin_guard_application",
    "margin_guard_application_claim",
    "the_deferral_reason_was_false",
    "the_grade_bar_was_over_specified_too",
    "the_two_priced_sub_requirements",
    "what_the_guard_application_does_not_establish",
    "which_form_of_the_guard_l6_takes",
]


#: The guard set as report 197 found it and as every report from 102 to 201 reported it.
GUARD_SET_BEFORE_THIS_REPORT: tuple[str, ...] = ("L4", "L5", "L7", "L8", "L10")

#: The margin report 197 refused the effector arm for. It is a number in prose and nothing else:
#: no constant holds it, no predicate tests it, no audit pins it.
THE_UNDECLARED_THRESHOLD: float = 1.0110


@dataclass(frozen=True)
class GuardedMargin:
    """One of L6's priced sub-requirements, at both bars."""

    __slots__ = ("guarded_fold", "name", "report", "unguarded_fold")

    name: str
    report: int
    unguarded_fold: float
    guarded_fold: float

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("a margin names the sub-requirement it prices")
        if self.unguarded_fold <= 0.0 or self.guarded_fold <= 0.0:
            raise ValueError("a margin fold is positive")
        if self.guarded_fold >= self.unguarded_fold:
            raise ValueError(
                f"{self.name}: the guarded margin must be the smaller one -- the guard raises the "
                f"requirement, so it can only shrink a margin"
            )

    @property
    def clears_unguarded(self) -> bool:
        """Whether the sub-requirement is met against the bare growth bar."""
        return self.unguarded_fold >= 1.0

    @property
    def clears_guarded(self) -> bool:
        """Whether it is met against ``bar * (1 + MARGIN_GUARD)``."""
        return self.guarded_fold >= 1.0

    @property
    def the_guard_flips_it(self) -> bool:
        """Whether the guard alone decides this sub-requirement."""
        return self.clears_unguarded and not self.clears_guarded


def the_two_priced_sub_requirements() -> tuple[GuardedMargin, ...]:
    """Both of L6's priced sub-requirements, and the fact that the guard decides both.

    Report 200 named this shape -- two margins inside 2.3% unguarded, both failing guarded -- and
    recommended the guard without applying it. This report applies it.
    """
    return (
        GuardedMargin(
            name="barrier penetration, pessimistic end of the corrected bracket",
            report=200,
            unguarded_fold=1.0224,
            guarded_fold=0.9295,
        ),
        GuardedMargin(
            name="resident effector rate, worst E:T on the recruitment-competent genotype",
            report=197,
            unguarded_fold=1.0110,
            guarded_fold=0.9002,
        ),
    )


@lru_cache(maxsize=1)
def the_deferral_reason_was_false() -> dict[str, object]:
    """Report 197 deferred the act because it "moves five other routes' arithmetic". It does not."""
    import re

    from canine_onc.escape import lymphoma_closure_program as lcp
    from canine_onc.escape.guard_consistency import guard_consistency_audit

    audit = guard_consistency_audit()
    now = tuple(audit["routes_applying_the_guard"])  # type: ignore[arg-type]
    decided = {}
    for name in sorted(
        (n for n in dir(lcp) if re.fullmatch(r"_decide_l\d+", n)), key=lambda s: int(s[9:])
    ):
        decision = getattr(lcp, name)()
        decided[decision.route] = (decision.status, decision.sweep_verdict)
    unchanged = {r: decided[r] for r in GUARD_SET_BEFORE_THIS_REPORT}
    return {
        "report_197s_stated_reason": (
            "changing the guard set moves five other routes' published arithmetic and that "
            "belongs in its own report"
        ),
        "guard_set_before": GUARD_SET_BEFORE_THIS_REPORT,
        "guard_set_after": now,
        "the_only_route_added": tuple(sorted(set(now) - set(GUARD_SET_BEFORE_THIS_REPORT))),
        "the_five_still_closed_on_the_same_sweep": unchanged,
        "all_five_unchanged": all(
            status == "CLOSED" and verdict == "ROBUSTLY_CLOSED"
            for status, verdict in unchanged.values()
        ),
        "what_actually_changed": (
            "L6's deciding predicate, L6's barrier conjunct, and the audit's pinned expectation. "
            "The five guarded routes' predicates were not touched: they already applied the guard"
        ),
        "the_reason_held": False,
        "reports_the_act_was_deferred_for": 5,
    }


def which_form_of_the_guard_l6_takes() -> dict[str, object]:
    """Two forms are in use in this package; L6 takes the one its predicate's direction requires."""
    from canine_onc.escape.cns_kinetics import required_penetration
    from canine_onc.escape.guard_consistency import what_the_guard_costs
    from canine_onc.escape.l6_measured_population import (
        LYMPHOMA_BAR_PER_DAY,
        MARGIN_GUARD,
        _nitrosourea_kill_per_day,
        corrected_phi_bracket,
    )

    costs = what_the_guard_costs()
    systemic = _nitrosourea_kill_per_day()
    guarded = LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)
    pessimistic = corrected_phi_bracket()[0]
    return {
        "two_forms_in_use": costs["two_forms_in_use"],
        "multiplying_bar_per_day": costs["guarded_bar_per_day"],
        "dividing_bar_per_day": costs["discounted_bar_per_day"],
        "l6_takes": "multiplying",
        "why": (
            "L6's barrier predicate tests phi against bar/systemic -- a threshold the penetration "
            "must EXCEED -- so the conservative direction raises the bar, as L8's "
            "_clears_with_margin does. The dividing form is for a residual growth that must fall "
            "under a bar, which is L10's quantity and not this one"
        ),
        "requirement_before": round(required_penetration(systemic, LYMPHOMA_BAR_PER_DAY), 6),
        "requirement_after": round(required_penetration(systemic, guarded), 6),
        "pessimistic_end_of_the_corrected_bracket": round(pessimistic, 6),
        "shortfall_relative": round(1.0 - pessimistic / required_penetration(systemic, guarded), 6),
    }


def the_grade_bar_was_over_specified_too() -> dict[str, object]:
    """The magnitude conjunct demanded a canine rate; five closed routes rest on a transfer."""
    from canine_onc.escape.cd47_phagocytic_arm import what_the_arm_moves

    claim = next(
        c
        for c in what_the_arm_moves()
        if c.name == "cd47_blockade_is_a_canine_measured_momp_independent_arm"
    )
    grade = claim.provenance.grade
    return {
        "the_conjunct_demanded": "a named arm carrying a canine rate",
        "routes_closed_by_the_cd47_arm": ("L4", "L5", "L7", "L8", "L10"),
        "that_arms_grade": grade.name,
        "that_arms_source": claim.provenance.source,
        "the_arms_own_words": "the in-vivo effector compartment is murine",
        "closing_grades": tuple(g.name for g in (Grade.MEASURED, Grade.TRANSFERRED, Grade.DERIVED)),
        "the_demand_was_stricter_than_the_programme": grade is not Grade.MEASURED,
        "restated_as": "a named arm whose rate is graded at or above TRANSFERRED",
        # Report 222: was a hardcoded True, which was this report's own true finding and became
        # false without anything reading it. It is now LIVE, with report 202's finding preserved
        # beside it as the as-of value, the same treatment this module's sweep key already has.
        "the_conjunct_is_still_unmet": _magnitude_is_unmet(),
        "the_conjunct_was_still_unmet_as_of_report_202": True,
        "why_it_is_still_unmet": (
            "AS OF REPORT 202: the resident-effector arm falls short on MAGNITUDE, not on grade: "
            "0.9002x of the "
            "guarded requirement at its worst E:T corner. Relaxing the grade bar does not supply "
            "a rate. REPORT 222 MET THE CONJUNCT WITHOUT SUPPLYING THAT RATE, by adjudicating "
            "which of its two estimators governs -- the arm is still short, and the deficit it "
            "was short of was computed by the estimator report 222 disqualified"
        ),
        "same_shape_as": (
            "report 201's finding on the shape conjunct -- a route-level requirement written "
            "stricter than invariant 7, which closes on real data OR a rigorous model"
        ),
    }


def _magnitude_is_unmet() -> bool:
    """Read the conjunct's state rather than assert it (report 222)."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6

    return not next(c for c in _decide_l6().closure_conjuncts if c.name == "magnitude").met


def _the_retired_sweep_at_the_guarded_bar() -> object:
    """Report 202's own deciding sweep, re-run rather than quoted.

    Report 221 retired this estimator AT THIS ROUTE by moving ``_decide_l6`` onto the measured
    equilibration time. The function is still callable, so report 202's act stays checkable:
    the penetration bracket this report had, judged against the bar it raised, is still
    PARAMETER_SENSITIVE. Retiring an estimator is not the same as deleting the evidence that a
    past act had the effect it claimed.
    """
    from canine_onc.escape.l6_measured_population import sweep_measured_penetration
    from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY, MARGIN_GUARD

    return sweep_measured_penetration(bar=LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD))


def decide_margin_guard_application() -> dict[str, object]:
    """The decision. The route moves away from closure, and that is the point."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    decision = _decide_l6()
    summary = program_closure_summary()
    margins = the_two_priced_sub_requirements()
    return {
        "act_performed": "L6 brought into the margin-guard set",
        "recommended_by": "report 197, deferred for five reports",
        "deferral_reason_held": the_deferral_reason_was_false()["the_reason_held"],
        "guard_set_now": tuple(
            the_deferral_reason_was_false()["guard_set_after"]  # type: ignore[arg-type]
        ),
        "l6_sweep_before": "ROBUSTLY_CLOSED",
        # LIVE. Report 221 moved the route's deciding sweep onto report 220's MEASURED
        # equilibration time, so this key reports today's verdict, not this report's act. The
        # act itself is preserved in ``l6_sweep_after_as_of_report_202``, which is RECOMPUTED
        # from the estimator this report had rather than quoted.
        "l6_sweep_after": decision.sweep_verdict,
        "l6_sweep_after_as_of_report_202": _the_retired_sweep_at_the_guarded_bar().verdict.name,
        "l6_closed_fraction_after": round(decision.sweep_result.closed_fraction, 4)
        if decision.sweep_result is not None
        else None,
        "conjuncts_met": tuple(c.name for c in decision.closure_conjuncts if c.met),
        "conjuncts_unmet": tuple(c.name for c in decision.closure_conjuncts if not c.met),
        "unmet_before": 1,
        "unmet_after": sum(1 for c in decision.closure_conjuncts if not c.met),
        "both_priced_sub_requirements_fail_guarded": all(
            not m.clears_guarded for m in margins
        ),
        "the_guard_flips_both": all(m.the_guard_flips_it for m in margins),
        "the_undeclared_threshold_is_retired": THE_UNDECLARED_THRESHOLD,
        "l6_status": decision.status,
        "route_moved": False,
        # This report's own act, which is a fact about report 202 and is not revised: at the
        # time, applying the guard took one met conjunct to unmet. Report 221 re-met it against
        # this same guarded bar; see ``direction_since_report_221``.
        "direction": "AWAY from closure: one met conjunct and one unmet became two unmet",
        "direction_since_report_221": (
            "BACK TOWARD closure on this conjunct only: the barrier conjunct now clears the "
            "guarded bar this report raised, on a measured equilibration time. The route does "
            "not move -- magnitude and binding_stratum_served are still unmet"
        ),
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "status": (
            "L6 IS NOW JUDGED AGAINST THE SAME BAR AS THE FIVE OTHER RATE-DECIDED ROUTES. BOTH OF "
            "ITS PRICED SUB-REQUIREMENTS FAIL IT, THE BARRIER CONJUNCT REPORT 200 MET IS "
            "WITHDRAWN, AND THE ROUTE STAYS PARTIAL WITH TWO UNMET CONJUNCTS. (REPORT 221 RE-MET "
            "THE BARRIER CONJUNCT AGAINST THIS SAME GUARDED BAR, ON A MEASURED EQUILIBRATION TIME "
            "AT A BREAKING FACTOR OF 42.5x. THIS REPORT'S ACT -- BRINGING L6 INTO THE GUARD SET -- "
            "IS UNDISTURBED; WHAT CHANGED IS THAT THE CONJUNCT NOW CLEARS THE GUARDED BAR. THE "
            "ROUTE STILL STAYS PARTIAL, ON MAGNITUDE AND binding_stratum_served.)"
        ),
        "what_would_close_the_route": (
            "0.0293/day of additional compartment kill from an arm graded at or above TRANSFERRED "
            "-- the guarded deficit, up from 0.0203/day -- and a barrier bracket whose pessimistic "
            "end reaches 0.660. Report 126's corollary still forbids a delivery arm from supplying "
            "the first"
        ),
    }


def what_the_guard_application_does_not_establish() -> tuple[str, ...]:
    """Limits. A conservative act is still an act, and its scope is stated."""
    return (
        "it does not close L6, and the programme verdict is unchanged at NOT DURABLE",
        (
            "it does not open L6 either: a conjunct that is unmet is not a refuted route, and the "
            "refutation test report 201 wired remains untriggered"
        ),
        (
            "it does not derive MARGIN_GUARD. The 10% is assumed, and a different value moves both "
            "of L6's margins; nothing here justifies the number, only its uniform application"
        ),
        (
            "it does not settle whether L1, L2, L3 and L9 should apply the guard. Two of them close "
            "by irrelevance and carry no sweep, one composes two suppressors, and one closes on a "
            "canine-measured rate with large headroom -- none was examined here"
        ),
        (
            "it does not supply the magnitude rate. Relaxing the grade bar from canine-measured to "
            "TRANSFERRED-or-better removes an over-specification; it does not add kill"
        ),
        (
            "it does not re-run the published arithmetic of reports 157-176, which still read the "
            "retired shared phi bracket; report 200's scoping is unchanged"
        ),
        (
            "the guarded closed fraction of 0.8447 is the fraction of a log-uniform bracket that "
            "clears, not a probability that the route is closed"
        ),
        (
            "it does not establish that the barrier bracket's pessimistic end is the true "
            "penetration. phi is treated as a ceiling throughout, so the real requirement is "
            "harder than this test, never easier"
        ),
    )


def margin_guard_application_claim() -> Claim:
    """The graded claim. A consistency correction, derived from the package's own audit."""
    decision = decide_margin_guard_application()
    return Claim(
        name="l6_is_now_judged_against_the_guarded_bar_and_both_its_margins_fail",
        statement=(
            "Report 197 refused L6's effector arm for a 1.0110x margin that is not a bound "
            "anywhere in this package, and recommended applying MARGIN_GUARD to L6 while "
            "deferring the act on the ground that it moves five other routes' arithmetic. It does "
            "not: L4, L5, L7, L8 and L10 already apply the guard and their predicates are "
            "untouched. With the guard applied, L6's deciding sweep falls from ROBUSTLY_CLOSED to "
            f"PARAMETER_SENSITIVE at {decision['l6_closed_fraction_after']}, report 200's barrier "
            "conjunct is withdrawn at 0.9295x of the guarded requirement, and both of L6's priced "
            "sub-requirements fail the bar the programme's other rate-decided routes meet. The "
            "route stays PARTIAL, with two unmet conjuncts where it had one."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.guard_consistency (which parses the predicates), "
                "canine_onc.escape.l6_effector_rate_factorisation.the_guard_should_apply_to_l6 "
                "(report 197's own recommendation), and reports 197 and 200's published margins"
            ),
            note=(
                "Derived from the package's own guard audit and the two published margins. No "
                "biological quantity is asserted or transferred here: the act is a consistency "
                "correction that makes one route's bar match five others', and every consequence "
                "it has is downward."
            ),
            scope="population",
            stipulated_inputs=(
                "MARGIN_GUARD = 0.10, which is assumed rather than derived",
                "the corrected phi bracket of report 200, scoped to L6's deciding sweep",
                "report 197's recruitment-competent genotype arm",
            ),
        ),
        tags=("L6", "guard", "consistency", "report-202"),
    )
