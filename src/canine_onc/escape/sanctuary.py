"""Higher-fidelity closure of the distant-reservoir / sanctuary route (L6).

Route L6 is the escape where disease sits in a compartment the program cannot
dose to a lethal level: pulmonary micrometastases in osteosarcoma, haematogenous
spread in hemangiosarcoma, the CNS behind the blood-brain barrier in lymphoma and
glioma. The single-compartment margin (:mod:`canine_onc.escape.margin`) decides a
route by ``kill > bar`` at *systemic* exposure; it cannot represent a second
compartment whose exposure is a fraction of that. Collapsing the two hides the
quantity that governs L6 -- the access shortfall.

This module ports the two branches' sanctuary arithmetic into a reusable, tested
primitive (previously it lived only as prose in the ledgers and as the HS branch's
``access_shortfall`` and the lymphoma branch's two-compartment CNS model):

* A **penetration-limited** effector (a small molecule) reaches the sanctuary at a
  fraction ``phi in (0,1]`` of its systemic kill: ``delivered = phi * systemic``.
* A **trafficking** effector (an immune cell that homes to the compartment) reaches
  it regardless of drug penetration -- ``phi = 1`` *by construction* -- which is the
  one thing dose escalation structurally cannot buy. This is the lymphoma branch's
  CNS closure mechanism.

The decision mirrors :mod:`margin`: closure needs the *delivered* kill in the
sanctuary to beat the growth bar. :func:`access_shortfall` reports ``bar /
delivered`` -- the fold-short (``>1`` means OPEN), exactly the HS branch's
9.35x / 2.89x brain-site numbers.

Honesty guards (AGENTS.md invariants 1, 2, 7), all tested:

1. **An unmeasured / illustrative penetration cannot close a route.** Both branches
   labelled their penetration sweeps *illustrative, not measured*; accordingly, if
   the ``phi`` evidence does not meet the bar, :func:`sanctuary_closure` returns OPEN
   and names the shortfall, never CLOSED. A trafficking ``phi = 1`` must itself rest
   on bar-meeting evidence that the effector reaches and is retained in the
   compartment, or it is treated the same way.
2. **You cannot assert past the shortfall.** CLOSED requires ``delivered > bar`` with
   bar-meeting kill *and* penetration evidence; otherwise it is OPEN/PARTIAL.
3. **Closing L6 is not a closed conjunction.** Reaching the sanctuary says nothing
   about the persister pool there (L5) or antigen loss; those stay separate routes.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.margin import GrowthBar
from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "SanctuaryReach",
    "access_shortfall",
    "delivered_kill",
    "min_penetration",
    "sanctuary_closure",
]


@dataclass(frozen=True)
class SanctuaryReach:
    """How well an effector reaches a sanctuary compartment, with provenance.

    ``phi in (0, 1]`` is the fraction of the systemic kill delivered in the
    sanctuary: a penetration coefficient for a small molecule, or ``1.0`` for a
    trafficking immune effector that homes to the compartment. ``basis`` is the
    evidence for ``phi``; if it does not meet the bar (illustrative/ASSUMED), the
    reach may be explored but cannot license a closure.
    """

    phi: float
    trafficking: bool  # True if reach is by cellular homing (phi independent of drug penetration)
    basis: Claim

    def __post_init__(self) -> None:
        if not (0.0 < self.phi <= 1.0):
            raise ValueError("phi (sanctuary reach) must lie in (0, 1]")

    @property
    def basis_meets_bar(self) -> bool:
        return not self.basis.is_open


def delivered_kill(systemic_kill_per_day: float, reach: SanctuaryReach) -> float:
    """Kill rate actually delivered in the sanctuary: ``phi * systemic``."""
    if systemic_kill_per_day < 0:
        raise ValueError("systemic kill rate cannot be negative")
    return reach.phi * systemic_kill_per_day


def access_shortfall(systemic_kill_per_day: float, reach: SanctuaryReach, bar: GrowthBar) -> float:
    """``bar / delivered`` -- the fold by which the sanctuary kill falls short.

    ``> 1`` means the compartment is OPEN (regrowth out-paces delivered kill);
    ``<= 1`` means the delivered kill clears the bar. ``inf`` if nothing is
    delivered.
    """
    delivered = delivered_kill(systemic_kill_per_day, reach)
    if delivered <= 0.0:
        return float("inf")
    return bar.rate_per_day / delivered


def min_penetration(systemic_kill_per_day: float, bar: GrowthBar) -> float:
    """Critical delivered-fraction ``phi`` the sanctuary needs to be closeable.

    The decision boundary for L6, in the same form the other nine route models
    expose their closing threshold: an effector with systemic kill
    ``systemic_kill_per_day`` closes the compartment only if its penetration
    ``phi`` reaches ``bar / systemic`` (so that ``phi * systemic >= bar``). Returns
    that critical ``phi``; ``> 1`` means no achievable penetration suffices at this
    systemic kill (the compartment is structurally OPEN to a penetration-limited
    agent and needs a trafficking effector with ``phi = 1`` by construction).
    ``inf`` if there is no systemic kill to deliver.
    """
    if systemic_kill_per_day < 0:
        raise ValueError("systemic kill rate cannot be negative")
    if systemic_kill_per_day == 0.0:
        return float("inf")
    return bar.rate_per_day / systemic_kill_per_day


def sanctuary_closure(
    route: EscapeRoute,
    *,
    systemic_kill_per_day: float,
    reach: SanctuaryReach,
    bar: GrowthBar,
    kill_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the sanctuary route (L6) from the two-compartment arithmetic.

    * reach basis not bar-meeting (illustrative penetration), OR no bar-meeting kill
      evidence -> OPEN, naming the fold-short;
    * delivered kill does not beat the bar (fold-short > 1) -> OPEN;
    * delivered kill beats the bar, with caveats -> PARTIAL;
    * delivered kill beats the bar, no caveats -> CLOSED, on a DERIVED claim.
    """
    fold_short = access_shortfall(systemic_kill_per_day, reach, bar)
    delivered = delivered_kill(systemic_kill_per_day, reach)
    reach_kind = "trafficking effector" if reach.trafficking else f"penetration phi={reach.phi:.2f}"

    open_reason: str | None = None
    if not reach.basis_meets_bar:
        open_reason = (f"sanctuary reach ({reach_kind}) is not measured in dogs; the two-compartment "
                       f"model puts the access shortfall at {fold_short:.2f}x, so closure needs a "
                       "measured reach or a trafficking effector shown to reach the compartment at bar")
    elif kill_evidence is None or kill_evidence.is_open:
        open_reason = "no bar-meeting effector delivers a sanctuary kill (kill evidence absent/sub-bar)"
    elif fold_short > 1.0:
        open_reason = (f"the delivered sanctuary kill {delivered:.3f}/day is {fold_short:.2f}x short of "
                       f"the bar {bar.rate_per_day:.3f}/day ({reach_kind})")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    margin = delivered - bar.rate_per_day
    derived = Claim(
        name=f"{route.tag}-sanctuary-margin",
        statement=(
            f"Two-compartment sanctuary model: {reach_kind} delivers {delivered:.3f}/day in the "
            f"compartment vs bar {bar.rate_per_day:.3f}/day -> margin {margin:+.3f}/day "
            f"(access shortfall {fold_short:.2f}x)."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:two-compartment-sanctuary+{kill_evidence.provenance.source}",
            note="non-circular: the bar does not depend on the delivered kill; a trafficking "
                 "reach closes by construction only when its reach-at-bar is measured",
        ),
        tags=kill_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"sanctuary kill clears the bar (margin {margin:+.3f}/day); named sites remain",
                            derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"sanctuary kill clears the bar (margin {margin:+.3f}/day)", derived)
