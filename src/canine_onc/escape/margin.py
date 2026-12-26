"""Derived kill-rate margins: close a route by COMPUTATION, not by assertion.

The distinctive rigour of the durable-response branches is not the list of escape
routes; it is that each closure is *decided by a number* — a kill rate derived
from measured/transferred potency and exposure, compared against a named growth
bar. "Closed" means ``kill_rate > growth_bar`` at achievable exposure; "open"
means it does not, and the module can say so rather than failing open.

This module ports that mechanic into ``canine_onc`` (previously the margins were
*cited* from ``claude/duplicate-codex-prefix-branch-lt1qh6`` rather than
recomputed here). It is deliberately small and CPU-only:

* :class:`GrowthBar` — the pass/fail threshold, carried with its provenance. It
  is the single most load-bearing number, so it is a graded :class:`Claim`, not a
  bare literal.
* :class:`KillModel` — an Emax/Hill kill rate ``kmax * C^h / (C^h + IC50^h)``,
  the standard median-effect form used by the synergy layer.
* :func:`derive_margin` / :class:`MarginResult` — the decision ``kill - bar``.
* :func:`margin_closure` — turns a margin into a :class:`RouteClosure`, graded
  ``DERIVED``, that **cannot** be CLOSED unless the margin is actually positive.

Two honesty guards, both tested:

1. No input may be tuned to force a closure. The derivation is non-circular: the
   growth bar does not depend on any agent's kill rate, and a kill rate does not
   read the bar. :func:`margin_closure` refuses to emit CLOSED on a non-positive
   margin — you cannot assert past the arithmetic.
2. A positive margin on one axis is **not** a closed conjunction. Clearing the
   growth bar means the agent out-kills regrowth at that exposure; it says
   nothing about sanctuary access, the persister duty-cycle, or antigen loss.
   Those are separate routes in the ledger and stay open on their own terms.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "LYMPHOMA_GROWTH_BAR",
    "GrowthBar",
    "KillModel",
    "MarginResult",
    "derive_margin",
    "margin_closure",
]


@dataclass(frozen=True)
class GrowthBar:
    """The regrowth rate a program must out-kill, carried with its provenance."""

    rate_per_day: float
    basis: Claim

    def __post_init__(self) -> None:
        if self.rate_per_day <= 0:
            raise ValueError("a growth bar must be a positive per-day rate")
        if self.basis.is_open:
            raise ValueError(
                "the growth bar is load-bearing; its basis must meet the bar "
                f"(grade is {self.basis.provenance.grade.name})"
            )


@dataclass(frozen=True)
class KillModel:
    """Emax/Hill kill rate: ``kmax * C^h / (C^h + IC50^h)`` (per day)."""

    kmax_per_day: float
    ic50: float  # concentration at half-maximal kill, same units as `concentration`
    hill: float = 1.0

    def __post_init__(self) -> None:
        if self.kmax_per_day <= 0 or self.ic50 <= 0 or self.hill <= 0:
            raise ValueError("kmax, ic50 and hill must all be positive")

    def kill_rate(self, concentration: float) -> float:
        if concentration < 0:
            raise ValueError("concentration cannot be negative")
        if concentration == 0:
            return 0.0
        ch = concentration ** self.hill
        return self.kmax_per_day * ch / (ch + self.ic50 ** self.hill)


@dataclass(frozen=True)
class MarginResult:
    """The decision: does the agent out-kill regrowth at this exposure?"""

    agent: str
    kill_rate_per_day: float
    bar: GrowthBar

    def __post_init__(self) -> None:
        if self.kill_rate_per_day < 0:
            raise ValueError("kill rate cannot be negative")

    @property
    def margin_per_day(self) -> float:
        return self.kill_rate_per_day - self.bar.rate_per_day

    @property
    def clears_bar(self) -> bool:
        return self.margin_per_day > 0.0


# The canine B-cell multicentric lymphoma growth bar, ported with provenance from
# the lymphoma durable-response branch: ~0.090/day, set by P-glycoprotein efflux
# (chemo moves it ~2%). It is DERIVED there from measured regrowth; here it is a
# transferred/derived input, graded accordingly and NOT recomputed (that
# derivation lives on the branch and is cited, not re-asserted).
LYMPHOMA_GROWTH_BAR = GrowthBar(
    rate_per_day=0.090,
    basis=Claim(
        "lymphoma-growth-bar",
        "Canine B-cell multicentric lymphoma regrowth ~0.090/day (P-gp-set bar; "
        "chemotherapy moves it ~2%).",
        Provenance(
            Grade.TRANSFERRED,
            source="branch:duplicate-codex-prefix-branch-lt1qh6/docs/LYMPHOMA_DURABLE_RESPONSE.md",
            transfer_direction="derived on the lymphoma branch from measured canine regrowth; "
            "carried here as the threshold, bounding required kill from BELOW (a floor to beat), "
            "never tuned to any agent's potency",
        ),
    ),
)


def derive_margin(agent: str, kill_rate_per_day: float, bar: GrowthBar = LYMPHOMA_GROWTH_BAR) -> MarginResult:
    """Decide an agent's kill-vs-bar margin at a given (already-derived) kill rate."""
    return MarginResult(agent=agent, kill_rate_per_day=kill_rate_per_day, bar=bar)


def margin_closure(
    route: EscapeRoute,
    margin: MarginResult,
    *,
    kill_evidence: Claim,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Turn a computed margin into a RouteClosure, decided by the arithmetic.

    * margin <= 0            -> OPEN (the agent does not out-kill regrowth here)
    * margin  > 0, caveats   -> PARTIAL (clears the bar, but named sites remain)
    * margin  > 0, no caveat  -> CLOSED, on a DERIVED claim stating the margin

    ``kill_evidence`` is the provenance of the kill rate (measured/transferred
    IC50 x exposure, or a derived rate). A route cannot be CLOSED if that
    evidence fails the bar; :class:`RouteClosure` enforces this independently.
    """
    derived = Claim(
        name=f"{route.tag}-margin",
        statement=(
            f"{margin.agent}: derived kill {margin.kill_rate_per_day:.3f}/day vs bar "
            f"{margin.bar.rate_per_day:.3f}/day -> margin {margin.margin_per_day:+.3f}/day."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:kill-vs-bar+{kill_evidence.provenance.source}",
            note="non-circular: the bar does not depend on this kill rate, nor vice versa",
        ),
        tags=kill_evidence.tags,
    )
    if not margin.clears_bar:
        # cannot assert past the arithmetic: a non-positive margin is OPEN.
        return RouteClosure(route, ClosureStatus.OPEN,
                            f"none ({margin.agent} does not out-kill regrowth here, "
                            f"margin {margin.margin_per_day:+.3f}/day)", None)
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"{margin.agent} clears the growth bar (margin "
                            f"{margin.margin_per_day:+.3f}/day); named sites remain",
                            derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"{margin.agent} out-kills regrowth (margin "
                        f"{margin.margin_per_day:+.3f}/day)", derived)
