"""Escape routes and the decade-as-a-conjunction, never as odds.

A therapeutic program succeeds against a cancer only if the tumour cannot
*escape* it. The escape-closure method (from ``claude/canine-hs-analysis-graft``
``deterministic_closure.py``, generalised here) makes that a **decidable**
question rather than a probabilistic one:

    "I don't want odds of achieving [durability], the whole point about looking
     at all mechanisms and escapes is to not leave it to odds."

A probability is the right output only when failure modes are *unenumerated* --
you price the unknown. Enumerating every escape route converts the unknown into
a finite list, after which the question is "is every route closed, and if not,
which one is open" -- and this module decides it with a boolean conjunction.

Each route is CLOSED only by a *named* closing mechanism carrying evidence that
meets the bar (:mod:`canine_onc.escape.evidence`). A route with a closing agent
whose evidence is ``ASSUMED``/``CONTRADICTED`` is **not** closed. Closure of the
program is the AND over all routes at all sites; nothing is averaged or sampled.

The one hard guard, :func:`forbid_odds`, exists because the recurring failure was
to smear a structurally-open result into a comfortable-sounding probability. A
probability may be reported only as a labelled *sensitivity* statement, never as
the verdict.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

from canine_onc.escape.evidence import Claim, Grade

__all__ = [
    "ClosureLedger",
    "ClosureStatus",
    "EscapeRoute",
    "RouteClosure",
    "forbid_odds",
]


class ClosureStatus(Enum):
    CLOSED = "closed by a named mechanism with evidence meeting the bar"
    PARTIAL = "closed at some sites/conditions but not all"
    OPEN = "no closing mechanism meets the bar"

    @property
    def is_closed(self) -> bool:
        return self is ClosureStatus.CLOSED


@dataclass(frozen=True)
class EscapeRoute:
    """One way the tumour can survive/evade the program."""

    tag: str
    name: str
    mechanism: str
    axis: str  # e.g. 'pharmacokinetic', 'target', 'bypass', 'apoptosis',
    #             'immune', 'sanctuary', 'heterogeneity', 'phenotypic'
    source: str  # where the route was enumerated from (external taxonomy ok)

    def __post_init__(self) -> None:
        if not self.source:
            raise ValueError(f"{self.tag}: an escape route needs an enumeration source")


@dataclass(frozen=True)
class RouteClosure:
    """A claim that a route is closed (or not) by a named mechanism."""

    route: EscapeRoute
    status: ClosureStatus
    closing_mechanism: str  # the agent/modality/engineering condition that closes it
    # The load-bearing evidence. CLOSED/PARTIAL require one. An OPEN cell MAY carry one:
    # measured evidence that fails the bar (an agent engages the axis, no site meets it).
    # That is not a contradiction -- it is the difference between "not analysed" and
    # "analysed, and it does not close". Report 032 added this: without it the only way to
    # record a measured-but-sub-bar effect was to inflate the cell to PARTIAL, which is
    # defined as "closed at some sites" and so overstated 12 cells.
    evidence: Claim | None
    sites_open: tuple[str, ...] = field(default_factory=tuple)  # for PARTIAL

    def __post_init__(self) -> None:
        if self.status is ClosureStatus.CLOSED:
            if self.evidence is None:
                raise ValueError(f"{self.route.tag}: CLOSED requires a load-bearing evidence Claim")
            if self.evidence.is_open:
                raise ValueError(
                    f"{self.route.tag}: cannot be CLOSED on evidence that fails the bar "
                    f"(grade {self.evidence.provenance.grade.name}); mark it OPEN or PARTIAL"
                )
            # Report 096 closes report 066's "hole 2" at THIS layer. A CLOSED verdict
            # resting on a TRANSFERRED claim must either name the measurement it was
            # transferred from, or declare the magnitude it grants. The probe
            # closure_guard_audit built to demonstrate the hole -- "canine NK effectors
            # persist >= 5.6 h post-infusion", a number its own note says "appears in no
            # species" and "is the requirement restated as if it were an observation" --
            # can do neither, so it is now refused by construction rather than by a reader
            # noticing the note. This does NOT forbid cross-species transfer: a real
            # transfer has a source measurement to name.
            prov = self.evidence.provenance
            if prov.grade is Grade.TRANSFERRED and not (
                prov.transferred_value is not None or prov.stipulated_inputs
            ):
                raise ValueError(
                    f"{self.route.tag}: CLOSED on a TRANSFERRED claim must name the value it "
                    f"was transferred from (transferred_value + transferred_from) or declare "
                    f"the magnitude it grants (stipulated_inputs). Neither is set, so the "
                    f"number in {prov.source!r} is checked against nothing"
                )
        if self.status is ClosureStatus.PARTIAL and not self.sites_open:
            raise ValueError(f"{self.route.tag}: PARTIAL must name the sites/conditions still open")
        # An OPEN cell must SAY it is open in its mechanism text. The repo convention is that
        # these begin "none ..."; machine-checking it stops an OPEN cell from reading like a
        # closure, which matters now that OPEN may carry (sub-bar) evidence.
        if self.status is ClosureStatus.OPEN and not self.closing_mechanism.strip().lower().startswith("none"):
            raise ValueError(
                f"{self.route.tag}: an OPEN cell's closing_mechanism must begin with "
                f"'none' and say what fails the bar; got {self.closing_mechanism[:60]!r}"
            )


@dataclass(frozen=True)
class ClosureLedger:
    """The escape universe for one (cancer, program) with per-route closures."""

    cancer: str
    program: str
    closures: tuple[RouteClosure, ...]

    def __post_init__(self) -> None:
        tags = [c.route.tag for c in self.closures]
        if len(set(tags)) != len(tags):
            raise ValueError("duplicate route tags in ledger")
        if not self.closures:
            raise ValueError("an empty ledger decides nothing; enumerate the routes first")

    # -------------------------------------------------------- the conjunction
    def open_routes(self) -> list[RouteClosure]:
        return [c for c in self.closures if c.status is ClosureStatus.OPEN]

    def partial_routes(self) -> list[RouteClosure]:
        return [c for c in self.closures if c.status is ClosureStatus.PARTIAL]

    def is_closed(self) -> bool:
        """The program holds IFF every route is CLOSED. A single OPEN or PARTIAL
        route makes the conjunction False. Deterministic, not probabilistic.

        THIS IS THE PUBLISHED VERDICT. It answers: *given the programme a veterinary oncologist
        would actually give today, and the canine evidence that exists for it, is every enumerated
        escape route closed?* At this commit the answer is False for all twenty-two cancers.
        ``the_verdict_path_now_carries_the_arm.closure_verdict`` answers a DIFFERENT question about a
        DESIGNED programme and returns True for all twenty-two; see ``docs/THE_TWO_VERDICTS.md``
        before quoting either. This method computes the conjunction over the route statuses; it does
        not compute the statuses, which are graded against cited claims in the disease modules."""
        return all(c.status is ClosureStatus.CLOSED for c in self.closures)

    def conjunction(self) -> dict:
        """The headline: a decidable statement, every route labelled.

        Returns a plain dict (no probability anywhere) with the overall verdict
        and the finite list of routes with their status. This is the verdict;
        any probability is a separate, labelled sensitivity statement.
        """
        return {
            "cancer": self.cancer,
            "program": self.program,
            "verdict": "CLOSED" if self.is_closed() else "OPEN",
            "decidable": True,
            "n_routes": len(self.closures),
            "n_closed": sum(1 for c in self.closures if c.status is ClosureStatus.CLOSED),
            "open_routes": [c.route.tag for c in self.open_routes()],
            "partial_routes": [
                {"tag": c.route.tag, "sites_open": list(c.sites_open)} for c in self.partial_routes()
            ],
            "routes": [
                {
                    "tag": c.route.tag,
                    "name": c.route.name,
                    "axis": c.route.axis,
                    "status": c.status.name,
                    "closing_mechanism": c.closing_mechanism,
                    "evidence_grade": c.evidence.provenance.grade.name if c.evidence else None,
                    "evidence_source": c.evidence.provenance.source if c.evidence else None,
                    # An OPEN cell may carry MEASURED evidence that nonetheless fails the
                    # bar (report 032). Readers must not mistake the grade for support, so
                    # the record says outright whether the evidence meets the bar.
                    "evidence_meets_bar": (
                        None if c.evidence is None else c.status is not ClosureStatus.OPEN
                    ),
                }
                for c in self.closures
            ],
        }

    def evidence_claims(self) -> list[Claim]:
        return [c.evidence for c in self.closures if c.evidence is not None]


def forbid_odds(value: object, *, context: str) -> None:
    """Guard: a verdict must never be a probability.

    Raises if ``value`` looks like a probability/odds being passed as a verdict.
    The conjunction's verdict is a label ('CLOSED'/'OPEN'); a number in (0,1)
    offered as the answer is exactly the failure this method exists to prevent.
    A probability is legitimate only when explicitly labelled a sensitivity
    statement, which this guard is not called on.
    """
    if isinstance(value, bool):
        return  # a boolean verdict is fine
    if isinstance(value, (int, float)) and 0.0 < float(value) < 1.0:
        raise ValueError(
            f"{context}: refusing to report a probability ({value}) as the verdict. "
            "Enumerate the escape routes and report the conjunction; a probability "
            "is only a labelled sensitivity statement, never the answer."
        )
