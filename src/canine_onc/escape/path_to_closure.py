"""A forward layer: strict closure today, a milestone-gated path to closure tomorrow.

This branch grades an escape route CLOSED only by a named mechanism whose evidence meets the bar
(``canine_onc.escape.routes.ClosureLedger`` refuses sub-bar closure), and a hypothetical agent that does
not exist cannot close anything. A sibling branch instead calls a route "closed" whenever a MODEL gives a
positive kill-margin from at least one agent -- including agents it labels "does not exist yet". That
over-optimism is exactly what this branch's invariant 7 forbids.

This module keeps the strict verdict untouched and adds, beside it, an honest answer to a different
question: for a route that is OPEN today, is there a REAL path to closing it tomorrow? A path is a named
(possibly not-yet-built) agent carrying two things:

1. a **bar-meeting modelled margin** -- a positive kill-minus-bar margin whose value is a graded Claim
   (``MEASURED``/``TRANSFERRED``/``DERIVED``; never ``ASSUMED``/``CONTRADICTED``), computed by the same
   margin machinery the strict ledger uses; and
2. a **milestone-gated development path** -- an ordered list of steps, each grounded in a NAMED real-world
   precedent (the agent class exists in another species/indication, the delivery device exists, ...) and
   each carrying a falsifier.

The gate that stops this from collapsing into the sibling branch's optimism: a path is graded
``REAL_PATH`` only when the margin meets the bar AND *every* milestone is grounded in a real precedent. A
bar-meeting margin whose path has any ungrounded ("invent a modality with no precedent") step is
``SPECULATIVE`` -- explicitly worse than open-with-a-path, never a closure. A route whose best buildable
agent does not even model to the bar is ``NO_PATH``.

Crucially, a ``REAL_PATH`` is still OPEN today. The forward report NEVER emits a CLOSED route or a durable
verdict; it reports, for the routes not already closed, how many have a real path, how many are speculative,
and how many have no path -- and states the program would become durable tomorrow only if EVERY
not-yet-closed route has a real path and every milestone is delivered. One speculative or no-path route
means even the optimistic tomorrow does not close the program. Ported in spirit from the durable-response
branches' kill-vs-bar margin idea, but gated by invariant 7. Inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

from canine_onc.escape.evidence import Claim

__all__ = [
    "ClosurePath",
    "PathMilestone",
    "PathStatus",
    "TranslationalLedger",
]


class PathStatus(Enum):
    """Grade of a forward path from a (default-)OPEN route to closure, strongest first."""

    CLOSABLE_NOW = (
        "an agent that EXISTS today has a bar-meeting margin and grounded milestones; the route is "
        "open only because the default program omits it -- a program-change closure, not a future one"
    )
    REAL_PATH = (
        "open today; a buildable (not-yet-existing) agent has a bar-meeting modelled margin and every "
        "development milestone is grounded in a named real-world precedent"
    )
    SPECULATIVE = (
        "a bar-meeting modelled margin exists but at least one milestone has no real-world precedent"
    )
    NO_PATH = "no agent models to the bar, or none is named"


@dataclass(frozen=True)
class PathMilestone:
    """One falsifiable development step toward building a closing agent."""

    name: str
    requirement: str  # what must be achieved or built
    precedent: str  # the NAMED real-world grounding; empty string means ungrounded
    falsifier: str  # an observation that would show this step is infeasible

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("a milestone needs a name")
        if not self.requirement.strip():
            raise ValueError(f"milestone {self.name!r} must state what it requires")
        if not self.falsifier.strip():
            raise ValueError(
                f"milestone {self.name!r} must state a falsifier (what would show it infeasible)"
            )

    @property
    def grounded(self) -> bool:
        """True iff this step cites a named real-world precedent (not an unprecedented invention)."""
        return bool(self.precedent.strip())


@dataclass(frozen=True)
class ClosurePath:
    """A named buildable agent's modelled margin and milestone-gated path for ONE open route."""

    route_tag: str
    named_agent: str
    agent_exists_today: bool
    modelled_margin_per_day: float  # kill minus the growth bar, from the standard margin machinery
    bar_per_day: float
    margin_evidence: Claim  # the GRADED claim behind the modelled margin
    milestones: tuple[PathMilestone, ...]

    def __post_init__(self) -> None:
        if not self.route_tag.strip():
            raise ValueError("a path must name the route it closes")
        if not self.named_agent.strip():
            raise ValueError(f"{self.route_tag}: a path must name its (buildable) agent")
        if self.bar_per_day <= 0:
            raise ValueError(f"{self.route_tag}: bar_per_day must be positive")
        if not self.milestones:
            raise ValueError(
                f"{self.route_tag}: a path must list at least one development milestone; a closing "
                "agent with no steps to build (or deploy) it is not a path"
            )

    @property
    def meets_bar_in_model(self) -> bool:
        """Positive modelled margin carried by a grade that can count toward closure."""
        return self.modelled_margin_per_day > 0 and self.margin_evidence.provenance.grade.closes

    @property
    def all_milestones_grounded(self) -> bool:
        return all(m.grounded for m in self.milestones)

    @property
    def ungrounded_milestones(self) -> tuple[str, ...]:
        return tuple(m.name for m in self.milestones if not m.grounded)

    def status(self) -> PathStatus:
        """Grade the path: closable-now, real, speculative, or none."""
        if not self.meets_bar_in_model:
            return PathStatus.NO_PATH
        if not self.all_milestones_grounded:
            return PathStatus.SPECULATIVE
        return PathStatus.CLOSABLE_NOW if self.agent_exists_today else PathStatus.REAL_PATH


@dataclass(frozen=True)
class TranslationalLedger:
    """Strict closure today + a forward path grade for each not-yet-closed route.

    The base ledger's verdict is untouched; this only annotates the OPEN/PARTIAL routes. It never
    reports a CLOSED route or a durable verdict of its own.
    """

    disease: str
    base: object  # a ClosureLedger; typed loosely to avoid a hard import cycle
    paths: tuple[ClosurePath, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        import contextlib
        import io

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            conj = self.base.conjunction()
        closed_tags = {r["tag"] for r in conj["routes"] if r["status"] == "CLOSED"}
        seen = set()
        for path in self.paths:
            if path.route_tag in closed_tags:
                raise ValueError(
                    f"{path.route_tag}: already CLOSED in the strict ledger; a forward path is only "
                    "for routes that are not closed today"
                )
            if path.route_tag in seen:
                raise ValueError(f"{path.route_tag}: more than one forward path given for one route")
            seen.add(path.route_tag)

    def forward_report(self) -> dict:
        """Report today's strict verdict plus, for the not-yet-closed routes, their path grades."""
        import contextlib
        import io

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            conj = self.base.conjunction()
        routes = conj["routes"]
        not_closed = [r["tag"] for r in routes if r["status"] != "CLOSED"]
        by_tag = {p.route_tag: p for p in self.paths}

        closable_now, real, speculative, no_path, unassessed = [], [], [], [], []
        for tag in not_closed:
            path = by_tag.get(tag)
            if path is None:
                unassessed.append(tag)
                continue
            st = path.status()
            if st is PathStatus.CLOSABLE_NOW:
                closable_now.append(tag)
            elif st is PathStatus.REAL_PATH:
                real.append(tag)
            elif st is PathStatus.SPECULATIVE:
                speculative.append(tag)
            else:
                no_path.append(tag)

        blocking = sorted(speculative + no_path + unassessed)
        # Two honest forward tiers, both strictly short of a CLOSED verdict:
        #  - closable NOW by program change: every not-closed route has an existing bar-meeting agent;
        #  - closable tomorrow: every not-closed route is CLOSABLE_NOW or has a REAL (buildable) path.
        # One speculative, no-path, or unassessed route defeats BOTH -- the sibling branch's error was
        # to let a speculative agent count toward closure anyway.
        durable_now_by_program_change = bool(not_closed) and not (real or blocking)
        durable_if_every_real_path_delivered = bool(not_closed) and not blocking
        return {
            "disease": self.disease,
            "today_verdict": conj["verdict"],  # unchanged; this layer never closes a route
            "today_closed_routes": conj["n_closed"],
            "not_closed_today": not_closed,
            "closable_now": closable_now,
            "real_path": real,
            "speculative": speculative,
            "no_path": no_path,
            "unassessed": unassessed,
            "durable_today": conj["verdict"] == "CLOSED",
            "durable_now_by_program_change": durable_now_by_program_change,
            "durable_if_every_real_path_delivered": durable_if_every_real_path_delivered,
            "blocking_for_tomorrow": blocking,
        }
