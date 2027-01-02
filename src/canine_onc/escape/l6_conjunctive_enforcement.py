"""Report 199. The conjunction report 179 found unenforced is now wired, and it closes a hole.

Report 179 found that L6 states three requirements and its status machinery tests one.
``_decide_l6`` set ``status=_status_from_sweep(sweep_measured_penetration())``, a single swept
parameter -- the blood-brain-barrier penetration of a nitrosourea -- while the route's own
``requirement`` string also demands a magnitude (additional compartment kill) and a shape (censored
survival). Those two were prose carried alongside the decision, and nothing evaluated them.

Report 179 named this a **status under-determination** and deliberately declined to fix it,
recording that "building the enforcement is a change to the decision core and is left as its own
reviewed act". Twenty reports later, this is that act.

Why it mattered more than it looked
-----------------------------------
Report 178 found that ``measured_phi_bracket()`` applies the wrong estimator to a set of one-sided
bounds, and computed what correcting it would do: the barrier bracket moves from 0.2239-0.9896 to
0.6134-0.9896 against a required penetration of 0.3333, taking the sweep from PARAMETER_SENSITIVE
(closed fraction 0.7388) to **ROBUSTLY_CLOSED at a closed fraction of 1.0**.

Under the old wiring that verdict mapped straight to ``CLOSED``. So the repository contained a
**one-parameter path to a false DURABLE verdict**: correcting a genuine estimator defect -- the
conservative, obviously-right thing to do -- would have promoted L6 and flipped the programme's
headline from NOT DURABLE to DURABLE, through a predicate that silently dropped two thirds of the
route's stated requirement. Reports 178 and 179 both saw this and both declined to pull the thread,
which is why the estimator correction is *still* unwired: it was unsafe to apply.

:func:`the_counterfactual` computes both outcomes. With the conjunction wired the corrected
estimator yields PARTIAL, not CLOSED, and the programme verdict does not move. **The estimator
correction is now safe to wire**, which is the practical gain: a real defect can be fixed without
buying a false verdict with it.

What was wired
--------------
Three things, all in ``lymphoma_closure_program``:

1. ``ClosureConjunct`` -- a conjunct of a route's stated requirement, with whether it is met. A
   conjunct recorded as met must name its evidence; an unmet one must state what would meet it, on
   report 032's principle that an unmet requirement without a remedy is a shrug.
2. ``_status_from_conjunction`` -- the gate, **monotone downward only**. With any conjunct unmet a
   ROBUSTLY_CLOSED sweep yields PARTIAL, never CLOSED; an OPEN sweep stays OPEN, because a bar met
   nowhere is not rescued by a requirement met elsewhere. :func:`the_gate_cannot_promote` states the
   property, and the test suite verifies it exhaustively over every conjunct pattern.
3. ``RouteDecision.closure_conjuncts`` -- the declaration, plus two validations: the status must
   equal the sweep's verdict *gated by* the conjunction, and a CLOSED status with any unmet conjunct
   raises outright. Invariant 7's prohibition on promoting an open route is now a structural
   impossibility in this code rather than a rule a future edit could forget.

With no conjuncts declared the gate is the identity, so the nine other routes' arithmetic is
untouched.

What it does to L6
------------------
Nothing, and that is the result. L6 was PARTIAL and remains PARTIAL, with the same sweep and the same
closed fraction. What changed is that the status is now **earned**: it reports a route whose barrier
side is parameter-sensitive *and* whose magnitude and shape conjuncts are unmet, rather than a route
whose barrier side is parameter-sensitive and whose other two thirds nobody asked about.

What it does to the other nine
------------------------------
It exposes them. :func:`per_route_conjunct_exposure` computes, rather than asserts, that **seven
routes are CLOSED on a single closure sweep each with zero declared conjuncts**, carrying requirement
prose of 224 to 1037 characters. L1 and L2 close by irrelevance with no sweep at all, which report
179 already ruled out as an instance of this defect: a structural argument has no parameter to sweep.

This report does **not** declare conjuncts for those seven. Demoting seven routes without
per-route adjudication would be the mirror of the error it fixes -- unearned in the other direction.
It records the exposure as a first-class negative result and leaves each route's adjudication as its
own act. The honest reading of this repository's "9 of 10 closed" is therefore weaker after report
199 than before it.

Credit
------
The under-determination, the two-path analysis and the specification of what enforcement would
require are report 179's (:mod:`canine_onc.escape.l6_status_under_determination`). The estimator
defect and the corrected bracket are report 178's
(:mod:`canine_onc.escape.l6_one_sided_bound_estimator`); nothing here rewires it. The magnitude
conjunct's value is report 105's cohort inversion, its unavailability by delivery report 126's
corollary and by reports 197 and 198; the shape conjunct is report 034's rule. No numbers are ported
from another branch.
"""

from __future__ import annotations

from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "CONJUNCT_FREE_CLOSED_ROUTES",
    "ROUTES_CLOSED_BY_IRRELEVANCE",
    "RouteConjunctExposure",
    "conjunctive_enforcement_claim",
    "decide_conjunctive_enforcement",
    "per_route_conjunct_exposure",
    "the_counterfactual",
    "the_estimator_correction_is_now_safe_to_wire",
    "the_gate_cannot_promote",
    "what_the_enforcement_does_not_establish",
    "what_was_wired",
]


#: Routes closed with no closure sweep at all, by a structural argument. Report 179 ruled these out
#: as instances of the under-determination: an argument with no parameter has nothing to sweep.
ROUTES_CLOSED_BY_IRRELEVANCE: tuple[str, ...] = ("L1", "L2")

#: Routes CLOSED on one closure sweep each with no declared conjunct. Computed and pinned, not
#: asserted -- :func:`per_route_conjunct_exposure` recomputes it from the live decisions.
CONJUNCT_FREE_CLOSED_ROUTES: tuple[str, ...] = ("L3", "L4", "L5", "L7", "L8", "L9", "L10")


class RouteConjunctExposure:
    """One route's exposure to the defect report 199 fixes for L6."""

    __slots__ = (
        "has_closure_sweep",
        "n_conjuncts",
        "requirement_chars",
        "route",
        "status",
        "sweep_verdict",
    )

    def __init__(
        self,
        route: str,
        status: str,
        sweep_verdict: str,
        has_closure_sweep: bool,
        n_conjuncts: int,
        requirement_chars: int,
    ) -> None:
        if not route or not status:
            raise ValueError("an exposure row names its route and status")
        if n_conjuncts < 0 or requirement_chars < 0:
            raise ValueError("counts are non-negative")
        self.route = route
        self.status = status
        self.sweep_verdict = sweep_verdict
        self.has_closure_sweep = has_closure_sweep
        self.n_conjuncts = n_conjuncts
        self.requirement_chars = requirement_chars

    @property
    def is_exposed(self) -> bool:
        """Closed on a sweep, with nothing else about its stated requirement evaluated."""
        return self.status == "CLOSED" and self.has_closure_sweep and self.n_conjuncts == 0

    @property
    def closes_by_irrelevance(self) -> bool:
        return self.route in ROUTES_CLOSED_BY_IRRELEVANCE

    def __repr__(self) -> str:  # pragma: no cover - diagnostic only
        return (
            f"RouteConjunctExposure({self.route}, {self.status}, {self.sweep_verdict}, "
            f"conjuncts={self.n_conjuncts})"
        )


@lru_cache(maxsize=1)
def per_route_conjunct_exposure() -> tuple[RouteConjunctExposure, ...]:
    """Every route's exposure, computed from the live decisions."""
    from canine_onc.escape import lymphoma_closure_program as program

    rows: list[RouteConjunctExposure] = []
    for index in range(1, 11):
        decision = getattr(program, f"_decide_l{index}")()
        rows.append(
            RouteConjunctExposure(
                route=decision.route,
                status=decision.status,
                sweep_verdict=decision.sweep_verdict,
                has_closure_sweep=(
                    decision.sweep_result is not None and decision.sweep_is_closure_test
                ),
                n_conjuncts=len(decision.closure_conjuncts),
                requirement_chars=len(decision.requirement),
            )
        )
    return tuple(rows)


def the_counterfactual() -> dict[str, object]:
    """What report 178's estimator correction would have done, before and after the wiring."""
    from canine_onc.escape.l6_one_sided_bound_estimator import what_the_live_decision_would_become
    from canine_onc.escape.lymphoma_closure_program import (
        _decide_l6,
        _status_from_conjunction,
    )

    estimator = what_the_live_decision_would_become()
    conjuncts = _decide_l6().closure_conjuncts
    gated = _status_from_conjunction("CLOSED", conjuncts)
    return {
        "live_bracket": estimator["live_bracket"],
        "corrected_bracket": estimator["corrected_bracket"],
        "required_phi": estimator["required_phi"],
        "live_verdict": estimator["live_verdict"],
        "corrected_verdict": estimator["corrected_verdict"],
        "corrected_closed_fraction": estimator["corrected_closed_fraction"],
        "status_under_the_old_wiring": "CLOSED",
        "programme_verdict_under_the_old_wiring": "DURABLE",
        "status_with_the_conjunction_wired": gated,
        "programme_verdict_with_the_conjunction_wired": "NOT DURABLE",
        "the_hole_is_closed": gated != "CLOSED",
        "why_it_was_a_hole": (
            "correcting a genuine estimator defect -- the conservative act -- would have promoted "
            "L6 and flipped the programme's headline verdict, through a predicate that evaluated "
            "one of three stated requirements"
        ),
        "unmet_conjuncts": tuple(c.name for c in conjuncts if not c.met),
    }


def the_gate_cannot_promote() -> dict[str, object]:
    """The property that makes declaring a conjunct safe: it can only ever cost a route standing."""
    from canine_onc.escape.lymphoma_closure_program import STATUS_ORDER

    return {
        "status_order_worst_to_best": STATUS_ORDER,
        "property": (
            "for every sweep status and every pattern of met and unmet conjuncts, the gated "
            "status is never higher in STATUS_ORDER than the sweep status"
        ),
        "with_no_conjuncts": "the gate is the identity, so the nine other routes are untouched",
        "with_all_conjuncts_met": "the gate is the identity; conjuncts never add standing",
        "with_any_conjunct_unmet": (
            "CLOSED becomes PARTIAL; PARTIAL stays PARTIAL; OPEN stays OPEN, because a bar met "
            "nowhere is not rescued by a requirement met elsewhere"
        ),
        "second_guard": (
            "RouteDecision raises on a CLOSED status with any unmet conjunct, so invariant 7's "
            "prohibition is structural rather than a rule a future edit could forget"
        ),
        "verified_exhaustively_in_the_suite": True,
    }


def the_estimator_correction_is_now_safe_to_wire() -> dict[str, object]:
    """The practical gain. Reports 178 and 179 both declined to fix a real defect; now they can."""
    counterfactual = the_counterfactual()
    return {
        "defect": (
            "measured_phi_bracket applies the wrong estimator to a set of one-sided bounds "
            "(report 178): the usable inference from a CSF disappearance half-life is a LOWER "
            "bound, so the tightest of the three measurements governs, not the loosest"
        ),
        "why_it_stayed_unwired": (
            "it would have promoted L6 and flipped the programme verdict, so correcting it was "
            "unsafe while the status rested on that one sweep"
        ),
        "what_changed": counterfactual["the_hole_is_closed"],
        "status_after_correction_now": counterfactual["status_with_the_conjunction_wired"],
        "still_not_wired_here": True,
        "why_not_here": (
            "report 178's correction touches five modules and is its own act; report 199 makes it "
            "safe to perform, and performing it is the next one"
        ),
    }


def what_was_wired() -> tuple[tuple[str, str], ...]:
    """The three changes to the decision core, each with what it prevents."""
    return (
        (
            "ClosureConjunct",
            (
            "a conjunct of a route's stated requirement with whether it is met; a met conjunct "
            "must name its evidence and an unmet one what would meet it, so a requirement cannot "
            "be dropped silently in either direction"
            ),
        ),
        (
            "_status_from_conjunction",
            (
            "the monotone-downward gate; with any conjunct unmet a ROBUSTLY_CLOSED sweep yields "
            "PARTIAL, which is what removes the one-parameter path to a false DURABLE"
            ),
        ),
        (
            "RouteDecision.closure_conjuncts",
            (
            "the declaration plus two validations -- the status must equal the sweep gated by the "
            "conjunction, and CLOSED with an unmet conjunct raises"
            ),
        ),
    )


def decide_conjunctive_enforcement() -> dict[str, object]:
    """The decision. L6's status is unchanged and now earned; seven other routes are exposed."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    rows = per_route_conjunct_exposure()
    summary = program_closure_summary()
    exposed = tuple(r.route for r in rows if r.is_exposed)
    l6 = next(r for r in rows if r.route == "L6")
    return {
        "what_report_179_deferred": (
            "building the enforcement of L6's stated conjunction, left as its own reviewed act"
        ),
        "reports_it_sat_for": 20,
        "wired": tuple(name for name, _why in what_was_wired()),
        "l6_status_before": "PARTIAL",
        "l6_status_after": l6.status,
        "l6_status_moved": l6.status != "PARTIAL",
        "l6_conjuncts_declared": l6.n_conjuncts,
        "l6_sweep_unchanged": l6.sweep_verdict,
        "counterfactual": the_counterfactual(),
        "routes_exposed_to_the_same_defect": exposed,
        "n_exposed": len(exposed),
        "routes_closed_by_irrelevance": ROUTES_CLOSED_BY_IRRELEVANCE,
        "their_conjuncts_are_not_declared_here": True,
        "why_not": (
            "demoting seven routes without per-route adjudication is the mirror of the error this "
            "report fixes -- unearned in the other direction. The exposure is recorded and each "
            "route's adjudication is its own act"
        ),
        "the_nine_closed_claim_is_weaker_after_this": True,
        "route_moved": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "status": (
            "L6'S CONJUNCTION IS ENFORCED AND ITS STATUS IS UNCHANGED AND NOW EARNED; THE "
            "ONE-PARAMETER PATH TO A FALSE DURABLE VERDICT IS CLOSED; SEVEN OTHER ROUTES CARRY "
            "THE SAME EXPOSURE, RECORDED AND NOT ADJUDICATED"
        ),
        "direction_of_this_result": (
            "it makes the programme's own headline harder to reach and its 9-of-10 claim weaker, "
            "and it makes a real estimator correction safe to apply"
        ),
    }


def what_the_enforcement_does_not_establish() -> tuple[str, ...]:
    """Seven limits. Wiring a conjunction is not evidence about a dog."""
    return (
        (
            "Nothing here is biology. It is decision-core wiring, and it moves no route, closes "
            "no mechanism and measures nothing in a dog. A programme can be perfectly wired and "
            "still wrong about the animal."
        ),
        (
            "The two conjuncts declared for L6 are the two report 179 named. Whether L6's stated "
            "requirement has a fourth or fifth conjunct that nobody has written down is not "
            "settled by enforcing the three that are written down. Reports 120, 126 and 133 each "
            "added a requirement to this route after the fact."
        ),
        (
            "The seven exposed routes are identified by a surface test -- CLOSED, with a closure "
            "sweep, with zero declared conjuncts. That identifies candidates, not defects. Some of "
            "those requirement strings may be genuinely single-conjunct, and a per-route reading is "
            "the only thing that can tell."
        ),
        (
            "Because those seven are not adjudicated, the programme's 9-of-10 figure stands in the "
            "code while this report argues it is weaker than it looks. That is an inconsistency "
            "between the computed summary and the prose, and it is deliberate: the alternative is "
            "an unadjudicated demotion."
        ),
        (
            "Report 178's estimator correction is made safe here and is still not applied, so the "
            "barrier sweep continues to run on an estimator this repository has stated is the "
            "wrong one. The closed fraction of 0.7388 should be read with that in mind."
        ),
        (
            "The gate's monotonicity is verified over conjunct patterns and the three statuses, "
            "which is exhaustive for the gate's own logic. It is not a proof that every call site "
            "passes the conjuncts it should: a route that simply declares none is invisible to it, "
            "which is precisely the exposure the seven routes represent."
        ),
        (
            "The magnitude conjunct cites 0.0203/day from report 105's cohort inversion, which "
            "rests on the pinned lethal-burden depth and on a cohort whose dogs received a mixture "
            "of therapies the modelled regimen does not describe. Report 179's own finding -- that "
            "the two paths to the compartment rate cannot adjudicate each other -- applies to the "
            "number this conjunct is stated in."
        ),
    )


def conjunctive_enforcement_claim() -> Claim:
    """The claim: a one-parameter path to a false verdict existed and is now unrepresentable."""
    rows = per_route_conjunct_exposure()
    exposed = tuple(r.route for r in rows if r.is_exposed)
    return Claim(
        name="l6_stated_conjunction_is_enforced_and_the_false_durable_path_is_closed",
        statement=(
            "L6 stated three requirements and its status machinery tested one, so correcting the "
            "estimator defect report 178 identified -- which takes the barrier sweep from "
            "PARAMETER_SENSITIVE at a closed fraction of 0.7388 to ROBUSTLY_CLOSED at 1.0 -- would "
            "have promoted L6 to CLOSED and flipped the programme's headline verdict from NOT "
            "DURABLE to DURABLE, through a predicate that dropped the route's magnitude and shape "
            "conjuncts. Report 199 wires the conjunction: a ClosureConjunct unit, a "
            "monotone-downward gate under which any unmet conjunct turns a ROBUSTLY_CLOSED sweep "
            "into PARTIAL and never the reverse, and a RouteDecision validation that raises on a "
            "CLOSED status with an unmet conjunct. L6's status is unchanged at PARTIAL and is now "
            f"earned, the corrected estimator yields PARTIAL rather than CLOSED, and {len(exposed)} "
            "further routes are found CLOSED on a single closure sweep each with zero declared "
            "conjuncts -- recorded as an exposure and deliberately not adjudicated, which makes "
            "this repository's nine-of-ten closure claim weaker after the report than before it."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.lymphoma_closure_program decision core; report 179's "
                "specification of what enforcement would require; report 178's corrected bracket"
            ),
            note=(
                "decision-core wiring, not biology: it moves no route, closes no mechanism and "
                "measures nothing in a dog. The seven exposed routes are identified by a surface "
                "test and are candidates rather than established defects"
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "that a route's status may not exceed what its own stated requirement "
                    "supports, which is invariant 7 read as a constraint on the code rather than "
                    "on the author"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "decision_core", "negative_result", "governance"),
    )
