"""Higher-fidelity closure of the metabolic-dependency route (L10).

A tumour that depends on a limiting metabolic flux (e.g. glutaminolysis) can be starved by
inhibiting that node -- but metabolic plasticity provides a compensatory route (reductive
carboxylation, macropinocytosis, a second carbon source) that floors the growth reduction.
A single kill rate cannot represent that floor. The structure parallels the bypass model
(L3) but the parameters, grounding and intervention are metabolic, not kinase.

Model. Let ``p in [0,1]`` be the growth fraction carried by the primary (inhibitable)
metabolic node and ``phi in [0,1]`` the compensatory plasticity (fraction of the lost flux
recovered by alternative metabolism). Under primary-flux inhibition ``m in [0,1]`` and
compensatory-pathway co-inhibition ``s in [0,1]`` the growth rate is

    growth(m,s) = g0 * (1 - p*m) + g0 * p*m*phi*(1-s)

**Derived floor:** with no co-inhibition (``s=0``) and full primary inhibition (``m=1``)
growth converges to ``g0*(1 - p + p*phi) = g0*(1 - p*(1-phi))``; metabolic plasticity
(``phi>0``) keeps growth above the single-node minimum. Closing L10 needs co-inhibiting the
compensatory pathway; the minimum co-inhibition is :func:`min_compensatory_inhibition`.

Honesty guards (invariants 1, 2, 7), tested: canine ``p``/``phi`` are not calibrated (the
glutaminase/CB-839 evidence is in-vitro), so :func:`metabolic_closure` returns OPEN on an
illustrative basis; no bar-meeting co-inhibitor likewise OPEN; a closure is DERIVED and is
cytostatic, not closure of the whole conjunction.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.margin import GrowthBar
from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "MetabolicDependency",
    "growth_under_starvation",
    "metabolic_closure",
    "min_compensatory_inhibition",
    "plasticity_floor",
]


@dataclass(frozen=True)
class MetabolicDependency:
    """Primary-vs-compensatory metabolic-flux kinetics.

    ``g0`` growth rate (per day); ``primary_fraction`` (``p``) and ``plasticity`` (``phi``) in
    [0,1]. ``basis`` is the evidence; illustrative/ASSUMED cannot license a closure.
    """

    g0: float
    primary_fraction: float
    plasticity: float
    basis: Claim

    def __post_init__(self) -> None:
        if self.g0 <= 0:
            raise ValueError("g0 (growth rate) must be a positive per-day rate")
        if not (0.0 <= self.primary_fraction <= 1.0):
            raise ValueError("primary_fraction (p) must lie in [0, 1]")
        if not (0.0 <= self.plasticity <= 1.0):
            raise ValueError("plasticity (phi) must lie in [0, 1]")

    @property
    def basis_meets_bar(self) -> bool:
        return not self.basis.is_open


def _check(m: float, s: float) -> None:
    if not (0.0 <= m <= 1.0) or not (0.0 <= s <= 1.0):
        raise ValueError("m and s must lie in [0, 1]")


def growth_under_starvation(dep: MetabolicDependency, m: float, s: float) -> float:
    """Growth rate (per day) under primary inhibition ``m`` and compensatory co-inhibition ``s``."""
    _check(m, s)
    base = dep.g0 * (1.0 - dep.primary_fraction * m)
    compensated = dep.g0 * dep.primary_fraction * m * dep.plasticity * (1.0 - s)
    return base + compensated


def plasticity_floor(dep: MetabolicDependency) -> float:
    """Growth as primary inhibition saturates (``m->1, s=0``): ``g0*(1 - p*(1-phi))``."""
    return dep.g0 * (1.0 - dep.primary_fraction * (1.0 - dep.plasticity))


def min_compensatory_inhibition(dep: MetabolicDependency, bar: GrowthBar) -> float:
    """Smallest compensatory co-inhibition ``s`` (at full primary inhibition ``m=1``) so
    growth falls to/below the bar. Returns ``inf`` when even ``s=1`` cannot reach it."""
    # growth(1,s) = g0*(1-p) + g0*p*phi*(1-s); require <= bar
    irreducible = dep.g0 * (1.0 - dep.primary_fraction)  # growth left when primary fully off
    if irreducible > bar.rate_per_day:
        return float("inf")  # non-primary growth alone exceeds the bar
    comp = dep.g0 * dep.primary_fraction * dep.plasticity
    if comp <= 0.0:
        return 0.0
    # g0*p*phi*(1-s) <= bar - irreducible  ->  (1-s) <= (bar-irreducible)/comp
    return max(0.0, 1.0 - (bar.rate_per_day - irreducible) / comp)


def metabolic_closure(
    route: EscapeRoute,
    dep: MetabolicDependency,
    *,
    m: float,
    s: float,
    bar: GrowthBar,
    coinhibitor_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the metabolic route (L10) from the primary-vs-compensatory arithmetic."""
    _check(m, s)
    growth = growth_under_starvation(dep, m, s)
    floor = plasticity_floor(dep)
    s_min = min_compensatory_inhibition(dep, bar)

    open_reason = None
    if not dep.basis_meets_bar:
        open_reason = (
            "canine metabolic dependence / plasticity are not calibrated (glutaminase/CB-839 "
            f"evidence is in-vitro); the model floors growth at {floor:.3f}/day under primary "
            f"starvation, so closure needs measured values and compensatory co-inhibition s>=s_min={s_min:.2f}")
    elif s <= 0.0 or coinhibitor_evidence is None or coinhibitor_evidence.is_open:
        open_reason = (
            "no bar-meeting compensatory-pathway co-inhibitor is established in dogs; primary "
            f"starvation alone floors growth at {floor:.3f}/day")
    elif growth > bar.rate_per_day:
        open_reason = (
            f"at (m={m:.2f}, s={s:.2f}) growth is {growth:.3f}/day, not below the bar "
            f"{bar.rate_per_day:.3f}/day; needs s>=s_min={s_min:.2f}")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    derived = Claim(
        name=f"{route.tag}-metabolic-starvation",
        statement=(
            f"Metabolic-dependency model: co-inhibiting the compensatory pathway s={s:.2f} "
            f"(>= s_min={s_min:.2f}) under primary starvation m={m:.2f} floors growth at "
            f"{growth:.3f}/day, below the bar {bar.rate_per_day:.3f}/day."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:metabolic-dependency+{coinhibitor_evidence.provenance.source}",
            note="cytostatic metabolic starvation; distinct grounding from the kinase bypass; "
                 "not closure of the whole conjunction",
        ),
        tags=coinhibitor_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"metabolic co-inhibition floors growth below the bar (s>=s_min={s_min:.2f}); "
                            "named sites remain", derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"metabolic co-inhibition floors growth below the bar (s>=s_min={s_min:.2f})",
                        derived)
