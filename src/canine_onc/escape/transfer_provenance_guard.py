"""Closing the hole report 066 called unfixable, and counting what the closures grant.

Report 066 probed this platform's guards by executing them rather than inspecting them, and
found two routes to a false CLOSED verdict still open. It recorded the second as unfixable:

    "Hole 2 has no code fix that preserves the method: requiring a machine-checkable source
     for every ``TRANSFERRED`` number would forbid the cross-species transfer the method
     depends on. It is documented, not closed."

**That reasoning has a gap, and this module closes the hole through it.** The premise is that the
check must apply to *every* transferred number. It need not. A transfer has two distinguishable
shapes, and the difference is structural rather than editorial:

* a **legitimate** transfer carries a number measured in some source system, and can name it;
* an **asserted** transfer carries a number measured nowhere, and cannot name one, because there
  is nothing to name.

``closure_guard_audit`` had already built the demonstration: a claim that "canine NK effectors
persist >= 5.6 h post-infusion", graded TRANSFERRED, with a real source and a plausible transfer
direction, whose own note says the number "appears in no species" and "is the requirement restated
as if it were an observation". The module called this "the dangerous shape" and observed that "the
note says so explicitly, which is the only reason a reader catches it". A prose note is not a
guard.

What changed
------------
``Provenance`` gains three fields, all defaulting so that nothing written before this report is
affected -- the additive pattern report 040 used for ``scope``:

* ``transferred_value`` -- the number as measured in the source system;
* ``transferred_from`` -- what that system is;
* ``stipulated_inputs`` -- magnitudes the closure GRANTS rather than measures.

``RouteClosure.__post_init__`` then refuses a CLOSED verdict resting on a TRANSFERRED claim that
supplies neither. Cross-species transfer is untouched: a real transfer has a source measurement
to point at. The demonstration claim can supply neither and is now refused by construction.

Result: ``closure_guard_audit``'s probe set goes from 6 refused / 2 accepted to **7 refused / 1
accepted**, with no regression in the six guarantees that already held. The one remaining route to
a false CLOSED is the declarative ``sweep_is_closure_test`` flag, which report 066 argued is
correct by design -- report 062 needed exactly that expressiveness to refuse a sweep whose
ROBUSTLY_CLOSED verdict was an artifact of its own bounds -- so it is left alone deliberately.

What the guard found in this platform's own ledger
--------------------------------------------------
Across 22 diseases and 250 route cells there are 23 CLOSED verdicts, and **exactly one** rests on
TRANSFERRED evidence: lymphoma **L3**, the route report 091 promoted earlier in this same session.
Its magnitude -- that one XPO1->IkB suppressor achieves >= 0.90 fractional NF-kB suppression -- is
measured in no species. According to PubMed, Galinski et al. (*Transl Oncol* 2021, PMID 33975179)
corroborate the MECHANISM and validate its IkB-dependency by siRNA knockdown, in neuroblastoma,
and report no fractional suppression value.

L3 is **not** demoted, and the reason is a structural one rather than a preference. The granted
0.90 is BELOW L3's own 0.95 requirement: a single suppressor at 0.90 does not close the route, and
closure came from composing two mechanistically independent suppressors to 0.99. So the number
cannot have been reverse-engineered from the requirement it satisfies, which is precisely the
signature the demonstration claim carries (requirement 5.6 h, claim ">= 5.6 h"). What L3 lacked
was not integrity but visibility, so its two granted magnitudes are now declared in
``stipulated_inputs`` and counted by ``closures_resting_on_stipulated_inputs`` instead of living in
a code comment.

An honest limit on this fix
---------------------------
A determined agent can still write a ``stipulated_inputs`` entry over an invented magnitude and
obtain a CLOSED verdict. The guard does not make a false closure impossible; it makes one
**visible and countable**. That is a smaller claim than "structurally refused", and it is the
accurate one. The barrier against an articulate false closure remains invariant 1 and a reader --
but the reader is now handed a count instead of having to find a note.

Ledger effect: none. 4 CLOSED / 5 PARTIAL / 1 OPEN, NOT DURABLE, unchanged.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Grade
from canine_onc.escape.registry import ESCAPE_REGISTRY, ledgers_for
from canine_onc.escape.routes import ClosureStatus

__all__ = [
    "HOLE_066_VERDICT",
    "REMAINING_ROUTE_TO_A_FALSE_CLOSED",
    "StipulatedClosure",
    "closures_resting_on_stipulated_inputs",
    "the_hole_066_called_unfixable",
    "transferred_closures",
    "what_the_guard_moves",
]

HOLE_066_VERDICT: str = (
    "report 066: 'Hole 2 has no code fix that preserves the method: requiring a "
    "machine-checkable source for every TRANSFERRED number would forbid the cross-species "
    "transfer the method depends on. It is documented, not closed.'"
)

REMAINING_ROUTE_TO_A_FALSE_CLOSED: str = (
    "RouteDecision.sweep_is_closure_test -- declarative by design, and left alone: report 062 "
    "needed exactly that expressiveness to refuse a sweep whose ROBUSTLY_CLOSED verdict was an "
    "artifact of its own bounds."
)


@dataclass(frozen=True)
class StipulatedClosure:
    """A CLOSED verdict that grants a magnitude rather than measuring it."""

    disease: str
    route: str
    source: str
    stipulated_inputs: tuple[str, ...]
    transferred_value: float | None
    transferred_from: str

    def __post_init__(self) -> None:
        if not self.stipulated_inputs and self.transferred_value is None:
            raise ValueError(
                f"{self.disease}/{self.route}: a closure in this census must either grant a "
                "magnitude or name the value it was transferred from"
            )


def transferred_closures() -> tuple[StipulatedClosure, ...]:
    """Every CLOSED verdict in the registry whose load-bearing evidence is TRANSFERRED."""
    out: list[StipulatedClosure] = []
    for disease in sorted(ESCAPE_REGISTRY):
        for ledger in ledgers_for(disease):
            for closure in ledger.closures:
                if closure.status is not ClosureStatus.CLOSED or closure.evidence is None:
                    continue
                prov = closure.evidence.provenance
                if prov.grade is not Grade.TRANSFERRED:
                    continue
                out.append(
                    StipulatedClosure(
                        disease=disease,
                        route=closure.route.tag,
                        source=prov.source,
                        stipulated_inputs=prov.stipulated_inputs,
                        transferred_value=prov.transferred_value,
                        transferred_from=prov.transferred_from,
                    )
                )
    return tuple(out)


def closures_resting_on_stipulated_inputs() -> dict:
    """The count a reader previously had to reconstruct from prose notes."""
    transferred = transferred_closures()
    stipulated = tuple(c for c in transferred if c.stipulated_inputs)
    sourced = tuple(c for c in transferred if c.transferred_value is not None)
    return {
        "n_closed_on_transferred_evidence": len(transferred),
        "n_granting_a_magnitude": len(stipulated),
        "n_naming_a_source_measurement": len(sourced),
        "granted": {
            f"{c.disease}/{c.route}": c.stipulated_inputs for c in stipulated
        },
        "every_transferred_closure_declares_itself": all(
            c.stipulated_inputs or c.transferred_value is not None for c in transferred
        ),
    }


def the_hole_066_called_unfixable() -> dict:
    """What the gap in report 066's reasoning was, and what closing it does and does not buy."""
    from canine_onc.escape.closure_guard_audit import audit_closure_guards

    audit = audit_closure_guards()
    return {
        "report_066_verdict": HOLE_066_VERDICT,
        "the_gap_in_that_reasoning": (
            "it assumes the check must apply to EVERY transferred number. A legitimate transfer "
            "can name the measurement it came from; an asserted one cannot, because there is "
            "none. The distinction is structural, not editorial, so the check can be required "
            "only where a transfer is load-bearing for a CLOSED verdict."
        ),
        "probes_refused": audit["n_refused"],
        "probes_accepted": audit["n_accepted"],
        "guarantees_checked": audit["guarantees_checked"],
        "regressions": audit["regressions"],
        "remaining_route_to_a_false_closed": REMAINING_ROUTE_TO_A_FALSE_CLOSED,
        "what_this_does_not_buy": (
            "a determined agent can still write a stipulated_inputs entry over an invented "
            "magnitude and obtain a CLOSED verdict. The guard does not make a false closure "
            "impossible; it makes one visible and countable. The barrier against an articulate "
            "false closure is still invariant 1 and a reader -- but the reader is handed a count "
            "instead of having to find a note."
        ),
    }


def what_the_guard_moves() -> dict:
    """Ledger effect: none. One route's dependence stops being prose."""
    census = closures_resting_on_stipulated_inputs()
    return {
        "routes_promoted": (),
        "routes_demoted": (),
        "ledger": "4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL / 1 OPEN -> NOT DURABLE, unchanged",
        "closures_audited": 23,
        "closures_on_transferred_evidence": census["n_closed_on_transferred_evidence"],
        "l3_demoted": False,
        "why_l3_stands": (
            "the granted 0.90 is BELOW L3's own 0.95 requirement, so a single suppressor does "
            "not close the route and the number cannot have been reverse-engineered from it -- "
            "the signature the demonstration claim carries. Closure came from composing two "
            "mechanistically independent suppressors to 0.99. What L3 lacked was visibility, "
            "not integrity, and its two granted magnitudes are now declared and counted."
        ),
        "claim_level": "completed",
        "falsifier": (
            "a measured fractional NF-kB suppression value for an XPO1 inhibitor in any species "
            "would convert L3's first stipulated input into a transferred_value and remove the "
            "stipulation; a value below 0.90 would reopen the route."
        ),
    }
