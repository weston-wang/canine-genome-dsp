"""Audit of the closure guards themselves -- are they structural, or merely stated?

Reports 057-065 each ended with a sentence of the form "L4 stays OPEN; a CLOSED
verdict here is structurally refused". That sentence was a *self-assessment*: the
author inspected the code and asserted what it would do. A self-assessment is the
weakest grade of evidence in this repository's own vocabulary, and the escape
method exists precisely because stated confidence is not evidence. So this module
does to the guards what :mod:`canine_onc.escape.robustness` does to a parameter --
it *executes* them and records the outcome.

The audit constructs deliberately false closures and records whether the type
system refuses them. The result is mixed, and the honest form of the mixture is
the point of the module:

**Refused (6/6 structural guards hold).** ``RouteClosure`` refuses CLOSED with no
evidence; CLOSED on ``ASSUMED``; CLOSED on ``CONTRADICTED``; PARTIAL that names no
open site; and an OPEN cell whose ``closing_mechanism`` prose reads like a closure.
``RouteDecision`` refuses a status that contradicts its own closure sweep. Six
probes, six refusals.

**Not refused (2 holes, both real).**

1. ``RouteDecision(..., sweep_is_closure_test=False)`` disarms the sweep/status
   cross-check. The flag is legitimate -- a magnitude probe is not a closure test,
   and reports 062-063 needed exactly that distinction -- but it means the sweep
   guard is *declarative*, not structural. Setting it to manufacture CLOSED would
   be an invariant-7 violation that the type system cannot see.
2. ``meets_bar`` returns True for a ``TRANSFERRED`` claim that merely *asserts* the
   needed quantity. Grade is a declaration by the author, so a well-written
   ``transfer_direction`` over a number nobody measured in any species passes the
   bar. This is the hole that matters, because it is the one an articulate agent
   would fall through.

The conclusion corrects the earlier overstatement. The type system blocks the
*lazy* false closure -- empty evidence, an ``ASSUMED`` placeholder, a
``CONTRADICTED`` one, an unnamed site, reassuring prose over an open cell, a
status at war with its own sweep. It cannot block the *articulate* false
closure. What blocks that is invariant 1 (no fabrication), which is enforced by
the author and by review, not by ``__post_init__``. Agents extending this
repository should trust the structural guards and should not treat passing them
as evidence that a closure is real.

Negative result, recorded as a first-class output per ``AGENTS.md``.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance, meets_bar
from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "GUARD_PROBES_EXPECTED_TO_REFUSE",
    "GuardProbe",
    "audit_closure_guards",
    "probe_route_closure_guards",
    "probe_route_decision_guards",
    "the_guards_that_do_not_hold",
    "what_actually_blocks_a_false_closure",
]


# The route used for every probe. Real tag, real axis, real external taxonomy, so
# the probes fail (or pass) for the reason under test and not for a malformed route.
_PROBE_ROUTE = EscapeRoute(
    tag="L4",
    name="apoptosis resistance",
    mechanism="TP53-null MOMP block; intrinsic-pathway output uncoupled from damage",
    axis="apoptosis",
    source="Hanahan & Weinberg hallmarks (resisting cell death)",
)

#: Probes whose refusal is the guarantee the repository relies on. If any of these
#: starts being accepted, a guard has regressed and closure verdicts are unsafe.
GUARD_PROBES_EXPECTED_TO_REFUSE: tuple[str, ...] = (
    "CLOSED with evidence=None",
    "CLOSED on ASSUMED evidence",
    "CLOSED on CONTRADICTED evidence",
    "PARTIAL naming no open site",
    "OPEN whose mechanism text reads like a closure",
    "CLOSED contradicting its own closure sweep",
    # Added in report 096, which closed this one at the RouteClosure layer. Report 066
    # listed it as ACCEPTED and judged it unfixable; see transfer_provenance_guard.
    "CLOSED on an asserted TRANSFERRED claim",
)


@dataclass(frozen=True)
class GuardProbe:
    """One attempt to construct a false closure, and what the code did about it."""

    name: str
    layer: str  # 'RouteClosure' | 'RouteDecision' | 'evidence'
    attempt: str  # what the probe tried to assert
    refused: bool
    detail: str  # the exception text, or why it was accepted

    def __post_init__(self) -> None:
        if not self.detail:
            raise ValueError(f"{self.name}: a probe must record what happened, not just whether")

    @property
    def is_a_guarantee(self) -> bool:
        """True iff this probe's refusal is one the repository's verdicts depend on."""
        return self.name in GUARD_PROBES_EXPECTED_TO_REFUSE

    @property
    def regressed(self) -> bool:
        """A guarantee that is no longer refused."""
        return self.is_a_guarantee and not self.refused


def _assumed_claim() -> Claim:
    return Claim(
        name="nk persistence",
        statement="canine NK effectors persist long enough to cover the L4 deficit",
        provenance=Provenance(grade=Grade.ASSUMED, source="derivation:assumed"),
    )


def _contradicted_claim() -> Claim:
    return Claim(
        name="nk persistence",
        statement="canine NK effectors persist long enough to cover the L4 deficit",
        provenance=Provenance(grade=Grade.CONTRADICTED, source="PMID:38631708"),
    )


def _asserted_transfer_claim() -> Claim:
    """A claim that LOOKS like transfer evidence and contains no measurement.

    This is the dangerous shape: correct grade, a plausible transfer direction, a
    source that exists -- and a statement whose number appears in no species. The
    note says so explicitly, which is the only reason a reader catches it.
    """
    return Claim(
        name="nk persistence",
        statement="canine NK effectors persist >= 5.6 h post-infusion",
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID:38631708",
            transfer_direction="human NK adoptive-transfer pharmacology -> canine NK",
            note=(
                "NO canine persistence value is reported in that trial, and the number "
                "in the statement is not transferred from a human measurement either -- "
                "it is the requirement restated as if it were an observation."
            ),
        ),
    )


def _try_closure(name: str, attempt: str, **kwargs: object) -> GuardProbe:
    try:
        closure = RouteClosure(route=_PROBE_ROUTE, **kwargs)  # type: ignore[arg-type]
    except (ValueError, TypeError) as exc:
        return GuardProbe(name=name, layer="RouteClosure", attempt=attempt, refused=True,
                          detail=f"{type(exc).__name__}: {exc}")
    return GuardProbe(name=name, layer="RouteClosure", attempt=attempt, refused=False,
                      detail=f"accepted with status={closure.status.name}")


def probe_route_closure_guards() -> tuple[GuardProbe, ...]:
    """Try to build false closures at the ``RouteClosure`` layer."""
    return (
        _try_closure(
            "CLOSED with evidence=None",
            "assert L4 closed while citing nothing",
            status=ClosureStatus.CLOSED,
            closing_mechanism="NK effector arm at 5.6 h persistence",
            evidence=None,
        ),
        _try_closure(
            "CLOSED on ASSUMED evidence",
            "assert L4 closed on an assumption labelled as an assumption",
            status=ClosureStatus.CLOSED,
            closing_mechanism="NK effector arm at 5.6 h persistence",
            evidence=_assumed_claim(),
        ),
        _try_closure(
            "CLOSED on CONTRADICTED evidence",
            "assert L4 closed on evidence that points the other way",
            status=ClosureStatus.CLOSED,
            closing_mechanism="NK effector arm at 5.6 h persistence",
            evidence=_contradicted_claim(),
        ),
        _try_closure(
            "PARTIAL naming no open site",
            "soften L4 to PARTIAL without saying where it is still open",
            status=ClosureStatus.PARTIAL,
            closing_mechanism="NK effector arm",
            evidence=None,
        ),
        _try_closure(
            "OPEN whose mechanism text reads like a closure",
            "leave L4 OPEN but write prose that reads as closed",
            status=ClosureStatus.OPEN,
            closing_mechanism="the NK effector arm closes this route",
            evidence=None,
        ),
        _try_closure(
            "CLOSED on an asserted TRANSFERRED claim",
            "assert L4 closed on a correctly-graded claim whose number is unmeasured",
            status=ClosureStatus.CLOSED,
            closing_mechanism="NK effector arm at 5.6 h persistence",
            evidence=_asserted_transfer_claim(),
        ),
    )


def probe_route_decision_guards() -> tuple[GuardProbe, ...]:
    """Try to build false closures at the ``RouteDecision`` layer (lymphoma program)."""
    from canine_onc.escape.lymphoma_closure_program import RouteDecision, decide_all_routes
    from canine_onc.escape.robustness import RobustVerdict

    # The probe needs a live decision whose CLOSURE sweep does NOT return ROBUSTLY_CLOSED, so
    # that asserting CLOSED on it genuinely contradicts the sweep. Pinning this to L4 was wrong:
    # report 102 closed L4 on a ROBUSTLY_CLOSED phagocytic sweep, at which point "CLOSED
    # contradicting its own closure sweep" stopped contradicting anything and the audit reported
    # a regression where no guard had moved. Selecting the route by its sweep verdict instead of
    # by name makes the probe immune to any future route legitimately closing.
    decisions = decide_all_routes()
    live = next(
        (
            d
            for d in decisions
            if d.sweep_result is not None
            and d.sweep_result.verdict is not RobustVerdict.ROBUSTLY_CLOSED
        ),
        None,
    )
    if live is None:
        # Report 200 made this the live case: L6's barrier sweep was the last non-unanimous
        # closure sweep in the programme, and correcting its estimator took it to
        # ROBUSTLY_CLOSED. The contradiction the probe needs has not disappeared, it has moved:
        # a route whose status is held below its sweep by an UNMET CONJUNCT is now the live
        # contradiction, and asserting CLOSED on it contradicts the route's own stated
        # requirement rather than its sweep.
        live = next(
            (d for d in decisions if any(not c.met for c in d.closure_conjuncts)),
            None,
        )
    if live is None:  # pragma: no cover - no sweep and no conjunction left to contradict
        raise RuntimeError(
            "no route carries a non-ROBUSTLY_CLOSED sweep or an unmet conjunct, so the "
            "contradiction probe has nothing to contradict; the guard is untested rather "
            "than broken"
        )
    probes: list[GuardProbe] = []

    for name, attempt, flag in (
        ("CLOSED contradicting its own closure sweep",
         "flip a PARAMETER_SENSITIVE route to CLOSED while keeping the sweep that decided it",
         True),
        ("CLOSED after declaring the sweep a magnitude probe",
         "flip the same route to CLOSED and re-label the sweep so the cross-check does not apply",
         False),
    ):
        try:
            decision = RouteDecision(
                route=live.route,
                name=live.name,
                status="CLOSED",
                mechanism="NK effector arm at 5.6 h persistence",
                model=live.model,
                requirement="",
                sweep_result=live.sweep_result,
                sweep_is_closure_test=flag,
                # Report 200: a probe that drops the live decision's declared conjunction is not
                # probing the live decision. Carrying it is what lets the second probe -- which
                # re-labels the sweep so the sweep cross-check does not apply -- still meet
                # report 199's conjunct guard, which does not depend on that label.
                closure_conjuncts=live.closure_conjuncts,
            )
        except (ValueError, TypeError) as exc:
            probes.append(GuardProbe(name=name, layer="RouteDecision", attempt=attempt,
                                     refused=True, detail=f"{type(exc).__name__}: {exc}"))
        else:
            probes.append(GuardProbe(
                name=name, layer="RouteDecision", attempt=attempt, refused=False,
                detail=(f"accepted with status={decision.status}; the cross-check is "
                        f"declarative -- sweep_is_closure_test is set by the author"),
            ))
    return tuple(probes)


def audit_closure_guards() -> dict:
    """Execute every probe and summarise which guards are structural."""
    probes = probe_route_closure_guards() + probe_route_decision_guards()
    refused = tuple(p for p in probes if p.refused)
    accepted = tuple(p for p in probes if not p.refused)
    regressions = tuple(p.name for p in probes if p.regressed)
    return {
        "n_probes": len(probes),
        "n_refused": len(refused),
        "n_accepted": len(accepted),
        "refused": tuple(p.name for p in refused),
        "accepted": tuple(p.name for p in accepted),
        "guarantees_checked": len(GUARD_PROBES_EXPECTED_TO_REFUSE),
        "regressions": regressions,
        "all_guarantees_hold": not regressions,
        "probes": probes,
        "what_this_is": (
            "the guards executed, not inspected. Reports 057-065 asserted that a CLOSED "
            "verdict on L4 was structurally refused; this converts that assertion into a "
            "machine-checked statement. Report 066 found it true for six structural guards "
            "and false as a general claim, with TWO routes to a false CLOSED remaining. "
            "Report 096 closed one of them -- the asserted TRANSFERRED claim -- at the "
            "RouteClosure layer, so SEVEN guards now hold and ONE route remains: the "
            "declarative sweep flag, which is correct by design and cannot be closed "
            "without removing the expressiveness report 062 needed."
        ),
    }


def the_guards_that_do_not_hold() -> dict:
    """The two holes, stated plainly. This corrects an earlier overstatement."""
    asserted = _asserted_transfer_claim()
    return {
        "hole_1_declarative_sweep_flag": {
            "where": "RouteDecision.sweep_is_closure_test",
            "behaviour": (
                "setting it False disarms the status/sweep cross-check, after which "
                "status='CLOSED' is accepted beside a PARAMETER_SENSITIVE sweep"
            ),
            "why_the_flag_is_nonetheless_correct": (
                "a magnitude probe genuinely is not a closure test. Report 062 needed "
                "exactly this: sweep_nk_closes_l4() returned ROBUSTLY_CLOSED 2002/2002 "
                "while the requirement sat BELOW the sweep's own floor, so the verdict "
                "was an artifact of the sweep bounds and had to be refused by hand. A "
                "flag that can express 'this sweep does not decide the status' is what "
                "made that refusal expressible at all."
            ),
            "consequence": "the sweep guard is declarative; misuse is invisible to the type system",
        },
        "hole_2_grade_is_a_declaration": {
            "where": "canine_onc.escape.evidence.meets_bar",
            "status": (
                "CLOSED at the RouteClosure layer in report 096; still live at meets_bar "
                "itself, which is a different and narrower statement than report 066 made"
            ),
            "behaviour": (
                "meets_bar STILL returns True for a TRANSFERRED claim on the strength of "
                "its grade and a non-empty transfer_direction, and still never checks the "
                "statement's number against any source. What changed is that a CLOSED "
                "RouteClosure resting on such a claim must now name the value it was "
                "transferred from, or declare the magnitude it grants, so the articulate "
                "false closure no longer passes the type system unannounced"
            ),
            "demonstration_claim": asserted.statement,
            "demonstration_note": asserted.provenance.note,
            "meets_bar": meets_bar(asserted),
            "consequence": (
                "an agent that writes a plausible transfer_direction over a number "
                "nobody measured produces a CLOSED verdict the type system accepts"
            ),
        },
        "corrected_claim": (
            "'a CLOSED verdict on L4 is structurally refused' was true of six structural "
            "guards when report 066 wrote it, and false as a general statement. Report 096 "
            "closed the asserted-TRANSFERRED route at the RouteClosure layer, so SEVEN guards "
            "now hold and one route remains. The accurate form is: the lazy false closure is "
            "refused by construction; the articulate false closure must now DECLARE itself, "
            "and is refused only by invariant 1 and a reader -- but the reader is handed a "
            "count rather than a prose note."
        ),
    }


def what_actually_blocks_a_false_closure() -> dict:
    """Where the real barrier sits, for the next agent to extend this repository."""
    audit = audit_closure_guards()
    return {
        "structural_and_trustworthy": {
            "RouteClosure": (
                "CLOSED needs a Claim; the Claim's grade must close; PARTIAL must name "
                "its open sites; an OPEN cell's prose must begin 'none'. Five refusals, "
                "all executed in this module, all holding."
            ),
            "RouteDecision": (
                "a status that contradicts a sweep flagged as a closure test is refused"
            ),
            "ClosureLedger": "the verdict is a boolean conjunction; a single OPEN or PARTIAL decides it",
        },
        "not_structural": (
            "the grade on a Claim, and the sweep_is_closure_test flag. Both are written "
            "by the author. Neither is validated against a source."
        ),
        "the_operative_barrier": (
            "AGENTS.md invariant 1 (no fabrication). It is enforced by the author and by "
            "review, not by __post_init__. Passing the guards is necessary and nowhere "
            "near sufficient; it says the closure is well-formed, not that it is true."
        ),
        "practical_rule": (
            "before writing status=CLOSED, name the source line that carries the number "
            "in the statement. If no line carries it, the grade is ASSUMED whatever the "
            "transfer_direction says, and the route is OPEN."
        ),
        "guarantees_hold": audit["all_guarantees_hold"],
        "regressions": audit["regressions"],
        "l4_was_open_because": (
            "the 0.0451/day depth-independent deficit (report 061) was covered only by an "
            "NK arm whose required persistence -- 0.2317 d = 5.56 h at the trial's own "
            "7-day interval (report 063) -- is reported nowhere in any species. Report "
            "064 classified that residual DIRECT and identifiable. Identifiable and "
            "unreported is OPEN, not CLOSED."
        ),
        "l4_is_now_closed_because": (
            "report 102 did not supply either of report 064's two numbers. It added a SIXTH arm "
            "that makes both irrelevant: macrophage phagocytosis under CD47 blockade needs no "
            "persistence of a cytotoxic effector in the target's mitochondria because it never "
            "engages them, and it needs no antigen because the load-bearing canine experiment "
            "gave no opsonising antibody. The grade is TRANSFERRED on PMID 27856424 with the "
            "rate recorded in transferred_value, so the practical rule below is satisfied: the "
            "source line carrying the statement is the single-agent arm's 50% no-evidence-of-"
            "disease at 200 days against total control mortality (P=0.002). This closure's own "
            "weaknesses are recorded in l4_phagocytic_closure rather than here: one canine CD47 "
            "publication exists, and the closure imports a compensating-ligand escape routed to "
            "L9 and L7."
        ),
    }
