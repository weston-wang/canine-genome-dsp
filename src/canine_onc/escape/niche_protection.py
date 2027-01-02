"""Higher-fidelity closure of the microenvironment/niche route (L8).

Cell-adhesion-mediated drug resistance (CAM-DR) is a distinct mechanism from dormancy
(L5): integrin/beta1 engagement with stroma or marrow niche actively *blunts* the kill of
cells that are still cycling. It is not simply a quiescent pool; it is a protection factor
that scales the kill of an adherent fraction. A single kill rate hides both the protected
fraction and the protection depth.

Model. Let ``f in [0,1]`` be the niche-adherent fraction and ``pi in [0,1]`` the protection
(fraction of kill the niche removes). A niche-disruptor (e.g. integrin/CXCR4 blockade)
detaches cells or blocks protection, parameterised by ``d in [0,1]`` which lowers the
effective protected-and-shielded product. The effective kill delivered at systemic kill
``k`` is

    kill_eff = k * (1 - f * pi * (1 - d))

**Derived floor:** with no disruptor (``d=0``) the niche caps effective kill at
``k*(1 - f*pi)`` no matter how large ``k`` is; if that is below the growth rate ``g`` the
niche-protected fraction sustains the tumour. Closing L8 needs a disruptor lifting
``kill_eff`` past ``g`` by the bar; the minimum disruption is

    d_min = 1 - (1 - (g+bar)/k) / (f*pi)

(:func:`min_niche_disruption`), the quantified open condition and the named combination.

Honesty guards (invariants 1, 2, 7), tested: canine ``f``/``pi`` are not calibrated, so
:func:`niche_closure` returns OPEN on an illustrative basis; no bar-meeting niche-disruptor
likewise OPEN; a closure is DERIVED and does not close the persister/sanctuary/driver routes.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.margin import GrowthBar
from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "NicheProtection",
    "effective_kill",
    "min_niche_disruption",
    "niche_closure",
    "protected_kill_ceiling",
]


@dataclass(frozen=True)
class NicheProtection:
    """CAM-DR niche-protection kinetics.

    ``g`` growth rate (per day); ``adherent_fraction`` (``f``) and ``protection`` (``pi``) in
    [0,1]. ``basis`` is the evidence; illustrative/ASSUMED cannot license a closure.
    """

    g: float
    adherent_fraction: float
    protection: float
    basis: Claim

    def __post_init__(self) -> None:
        if self.g <= 0:
            raise ValueError("g (growth rate) must be a positive per-day rate")
        if not (0.0 <= self.adherent_fraction <= 1.0):
            raise ValueError("adherent_fraction (f) must lie in [0, 1]")
        if not (0.0 <= self.protection <= 1.0):
            raise ValueError("protection (pi) must lie in [0, 1]")

    @property
    def basis_meets_bar(self) -> bool:
        return not self.basis.is_open


def effective_kill(niche: NicheProtection, systemic_kill: float, disruption: float) -> float:
    """Effective kill ``k*(1 - f*pi*(1-d))`` at systemic kill ``k`` and disruptor ``d``."""
    if systemic_kill < 0:
        raise ValueError("systemic_kill cannot be negative")
    if not (0.0 <= disruption <= 1.0):
        raise ValueError("disruption d must lie in [0, 1]")
    shielded = niche.adherent_fraction * niche.protection * (1.0 - disruption)
    return systemic_kill * (1.0 - shielded)


def protected_kill_ceiling(niche: NicheProtection, systemic_kill: float) -> float:
    """Effective kill with no disruptor (``d=0``): ``k*(1 - f*pi)`` -- the niche-capped kill."""
    return effective_kill(niche, systemic_kill, 0.0)


def min_niche_disruption(niche: NicheProtection, systemic_kill: float, bar: GrowthBar) -> float:
    """Smallest disruptor fraction ``d`` so effective kill beats growth by the bar.

    From ``k*(1 - f*pi*(1-d)) >= g + bar``. Returns 0 if the undisrupted kill already clears,
    and ``inf`` if even full disruption (``d=1``, kill ``k``) cannot reach ``g+bar``.
    """
    need = niche.g + bar.rate_per_day
    if systemic_kill >= need and protected_kill_ceiling(niche, systemic_kill) >= need:
        return 0.0
    if systemic_kill < need:
        return float("inf")  # even unshielded kill k < g+bar
    fp = niche.adherent_fraction * niche.protection
    if fp <= 0.0:
        return 0.0
    # k*(1 - fp*(1-d)) >= need  ->  (1-d) <= (1 - need/k)/fp  ->  d >= 1 - (1-need/k)/fp
    return max(0.0, 1.0 - (1.0 - need / systemic_kill) / fp)


def niche_closure(
    route: EscapeRoute,
    niche: NicheProtection,
    *,
    systemic_kill: float,
    disruption: float,
    bar: GrowthBar,
    disruptor_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the niche/CAM-DR route (L8) from the protection arithmetic."""
    if systemic_kill < 0 or not (0.0 <= disruption <= 1.0):
        raise ValueError("systemic_kill>=0 and disruption in [0,1] required")
    k_eff = effective_kill(niche, systemic_kill, disruption)
    margin = k_eff - (niche.g + bar.rate_per_day)
    d_min = min_niche_disruption(niche, systemic_kill, bar)
    ceiling = protected_kill_ceiling(niche, systemic_kill)

    open_reason = None
    if not niche.basis_meets_bar:
        open_reason = (
            "canine niche-adherent fraction / protection depth are not calibrated; the model "
            f"caps undisrupted effective kill at {ceiling:.3f}/day vs growth {niche.g:.3f}/day, so "
            f"closure needs measured values and a niche-disruptor at d>=d_min={d_min:.2f}")
    elif disruption <= 0.0 or disruptor_evidence is None or disruptor_evidence.is_open:
        open_reason = (
            "no bar-meeting niche-disruptor (integrin/CXCR4 blockade) is established in dogs; the "
            f"niche caps effective kill at {ceiling:.3f}/day (systemic dose cannot exceed it)")
    elif margin <= 0.0:
        open_reason = (
            f"at disruption d={disruption:.2f} effective kill is {k_eff:.3f}/day, not beating "
            f"growth+bar {niche.g + bar.rate_per_day:.3f}/day; needs d>=d_min={d_min:.2f}")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    derived = Claim(
        name=f"{route.tag}-niche-disruption",
        statement=(
            f"CAM-DR model: niche-disruptor d={disruption:.2f} (>= d_min={d_min:.2f}) lifts effective "
            f"kill to {k_eff:.3f}/day, beating growth+bar {niche.g + bar.rate_per_day:.3f}/day."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:niche-protection+{disruptor_evidence.provenance.source}",
            note="adhesion-protection removed under a disruptor; distinct from dormancy (L5) and "
                 "not closure of the whole conjunction",
        ),
        tags=disruptor_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"niche disruption clears the bar (d>=d_min={d_min:.2f}); named sites remain",
                            derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"niche disruption clears the bar (d>=d_min={d_min:.2f})", derived)
