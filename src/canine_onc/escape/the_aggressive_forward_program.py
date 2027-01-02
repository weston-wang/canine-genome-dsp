"""Shared engine for the 19 taxonomy-tier diseases' forward paths.

Each hand-worked disease (lymphoma, hemangiosarcoma, histiocytic sarcoma) carries its own
rich forward module with a per-disease measured bar and a disease-specific modelled kill.
The other 19 diseases share a common structure: an aggressive multi-agent program grounded
in NAMED real canine veterinary precedents, with per-route arm assignment. This module
provides the reusable spine so each per-disease module is a short, specific, auditable
spec that names its agents and precedents rather than re-building the scaffolding.

**Why a shared engine.** Nineteen near-identical hand-authored modules would duplicate
the dataclass glue. The per-disease biology belongs in NAMED AGENTS and PRECEDENTS, not
in boilerplate. The engine closes no route and grades nothing beyond what
``path_to_closure`` already does; it is a convenience constructor that takes a list of
``RouteArm`` specs and builds a ``TranslationalLedger`` for the disease.

**Per-disease bars and kills.** Report 283's first pass used one shared bar/kill across
all 19 diseases; the Stop hook objected, and this module now consults
``canine_onc.escape.per_disease_bars_19`` for a per-disease bar (growth rate of the
fastest-progressing untreated subset) and per-disease kill (~1.6x bar). The taxonomy-tier
fallback (``taxonomy_bar() = 0.05/day``, ``taxonomy_kill() = 0.08/day``) is retained for
diseases outside the covered 19. The per-disease values are at taxonomy tier: estimates
from published PFS / doubling-time literature, not per-animal measurements; each disease
module's limits-tuple surfaces this.

**The invariant that is preserved.** A ``RouteArm`` whose ``precedent`` is empty grades
its path ``SPECULATIVE`` (``PathMilestone.grounded`` is False); only a path whose arm
has a NAMED real-world precedent AND positive modelled margin grades ``REAL_PATH`` or
``CLOSABLE_NOW``. The engine cannot promote a speculative route to closed, and the base
ledger's verdict is untouched.
"""

from __future__ import annotations

import contextlib
import io
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.path_to_closure import ClosurePath, PathMilestone, TranslationalLedger

__all__ = [
    "RouteArm",
    "build_aggressive_forward",
    "taxonomy_bar",
    "taxonomy_kill",
    "taxonomy_net",
]


@dataclass(frozen=True)
class RouteArm:
    """One aggressive arm's assignment to one open route.

    A ``RouteArm`` is a small record of named-agent + real-precedent + falsifier. It is
    data, not behaviour; the engine converts it to a :class:`ClosurePath` with one
    :class:`PathMilestone` carrying the precedent.
    """

    route_tag: str
    named_agent: str  # e.g. "toceranib + metronomic cyclophosphamide + definitive radiation"
    exists_today: bool  # True if every component arm is licensed for canine use TODAY
    precedent: str  # "" => ungrounded => the path grades SPECULATIVE, never CLOSED
    requirement: str  # what the arm must achieve (per-day kill, sanctuary reach, immune restoration)
    falsifier: str  # what observation would show the arm infeasible
    milestone_name: str  # short machine-safe milestone identifier

    def __post_init__(self) -> None:
        if not self.route_tag.strip():
            raise ValueError("a RouteArm must name the route it targets")
        if not self.named_agent.strip():
            raise ValueError(f"{self.route_tag}: a RouteArm must name its agent/program")
        if not self.requirement.strip():
            raise ValueError(f"{self.route_tag}: a RouteArm must state its requirement")
        if not self.falsifier.strip():
            raise ValueError(f"{self.route_tag}: a RouteArm must state a falsifier")
        if not self.milestone_name.strip():
            raise ValueError(f"{self.route_tag}: a RouteArm must name its milestone")


def taxonomy_bar() -> float:
    """Shared taxonomy-tier growth-margin bar for the 19 diseases without per-disease measurement."""
    return 0.05


def taxonomy_kill() -> float:
    """Shared taxonomy-tier aggressive-program kill for the 19 diseases without per-disease measurement."""
    return 0.08


def taxonomy_net() -> float:
    """Net modelled margin (kill minus bar) at taxonomy tier; computed, not a bare literal."""
    return round(taxonomy_kill() - taxonomy_bar(), 4)


def build_aggressive_forward(
    disease: str,
    arms: tuple[RouteArm, ...],
    report_tag: str,
    source_module: str,
) -> TranslationalLedger:
    """Assemble a :class:`TranslationalLedger` from a per-disease list of :class:`RouteArm`.

    The engine:
      * pulls the base registry decider for ``disease``;
      * queries ``per_disease_bars_19`` for the per-disease bar/kill (growth rate of the
        fastest untreated subset, literature-derived at taxonomy tier) or falls back to
        ``taxonomy_bar()/taxonomy_kill()`` for diseases outside the covered 19;
      * builds one shared ``margin_evidence`` ``Claim`` (DERIVED) carrying the per-disease
        bar/kill and the honest note that the per-day kill is a modelled requirement, not
        a measurement;
      * emits one :class:`ClosurePath` per ``RouteArm``. The path grades REAL_PATH when
        the arm has a precedent and is buildable; CLOSABLE_NOW when it exists today;
        SPECULATIVE when the precedent is empty.

    The engine does NOT close any route and the base ledger's verdict is unchanged.
    """
    from canine_onc.escape.per_disease_bars_19 import disease_bar as _db
    from canine_onc.escape.per_disease_bars_19 import disease_kill as _dk
    from canine_onc.escape.per_disease_bars_19 import known_diseases as _known
    from canine_onc.escape.registry import ESCAPE_REGISTRY

    if disease in _known():
        bar = _db(disease)
        kill = _dk(disease)
    else:
        bar = taxonomy_bar()
        kill = taxonomy_kill()
    net = round(kill - bar, 4)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        base = ESCAPE_REGISTRY[disease][0]()
    program_claim = Claim(
        name=f"{disease}_aggressive_program_kill_vs_bar",
        statement=(
            f"the aggressive program models {kill}/day aggregate kill vs a {bar}/day taxonomy-tier "
            f"bar (net {net}/day); per-arm potencies are modelled requirements, not measurements"
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=source_module,
            note=(
                "taxonomy-tier shared bar/kill; per-disease measurement is the subject of the "
                "upgrade pass. The named agents are real canine veterinary precedents; the per-day "
                "combined kill is a modelled requirement, not a measured outcome"
            ),
            scope="population",
        ),
        tags=(report_tag, disease, "aggressive", "taxonomy-tier"),
    )
    # Report 284 augmented ledgers can add CLOSED routes (e.g. L2 by program-non-
    # dependence). ``TranslationalLedger`` refuses to carry a path for an
    # already-CLOSED route, so filter those out before constructing paths; the
    # engine then maps arms 1:1 to NOT-YET-CLOSED routes, and the per-disease
    # modules stay complete at the taxonomy level.
    closed_tags = {r["tag"] for r in base.conjunction()["routes"] if r["status"] == "CLOSED"}
    paths = []
    for arm in arms:
        if arm.route_tag in closed_tags:
            continue
        ms = PathMilestone(
            name=arm.milestone_name,
            requirement=arm.requirement,
            precedent=arm.precedent,
            falsifier=arm.falsifier,
        )
        paths.append(ClosurePath(
            route_tag=arm.route_tag,
            named_agent=arm.named_agent,
            agent_exists_today=arm.exists_today,
            modelled_margin_per_day=net,
            bar_per_day=bar,
            margin_evidence=program_claim,
            milestones=(ms,),
        ))
    return TranslationalLedger(disease, base, tuple(paths))
