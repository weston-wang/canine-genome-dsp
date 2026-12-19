"""Higher-fidelity closure of the driver-target route (L2).

Report 011 framed L2 as a binary: is there an obtainable, canine-corroborated agent that
hits the driver? That is necessary but not sufficient, and it hides the second axis the
canine data actually turn on -- **oncogene addiction depth**. Even a perfect driver
inhibitor cannot control a tumour whose growth does not *depend* on that driver (a
tumour-suppressor-loss landscape, or one with redundant drivers). A yes/no on drug
availability misses that; this module makes the dependence quantitative.

Model. Let a dependence coefficient ``delta in [0,1]`` be the fraction of the growth
signal that flows through the targeted driver (``delta=1`` fully addicted, ``delta=0``
driver-independent). Under a driver-inhibition fraction ``i in [0,1]`` the growth rate is

    growth(i) = g0 * (1 - delta * i)

**Derived floor:** as inhibition saturates (``i -> 1``) growth converges to
``g0 * (1 - delta)``, independent of how completely the driver is blocked. If the tumour
is not addicted (``delta < 1``) growth is floored above zero -- no inhibitor closes L2.
This is the osteosarcoma case made explicit (TP53/RB1-loss: no addictive oncogene,
``delta`` low) versus CTVT (a transmissible clonal driver, curable). Closing L2 needs both
an addictive driver (``delta`` near 1, so the floor drops below the bar) **and** an
obtainable canine-corroborated inhibitor reaching ``i``.

Honesty guards (AGENTS.md invariants 1, 2, 7), all tested:

1. **No fabricated addiction closes a route.** The canine dependence ``delta`` is not
   calibrated for most drivers; a :class:`DriverAddiction` on an illustrative/ASSUMED basis
   gives insight but :func:`driver_closure` **refuses CLOSED/PARTIAL** and returns OPEN.
2. **No corroborated inhibitor, no closure.** Even with ``delta=1``, closure requires
   bar-meeting evidence of an obtainable canine inhibitor; human druggability is not it.
3. **A driver floor is not eradication.** Collapsing driver signal says nothing about the
   persister, sanctuary, apoptosis or heterogeneity routes.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.margin import GrowthBar
from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "DriverAddiction",
    "driver_closure",
    "growth_under_inhibition",
    "min_dependence_for_closure",
    "residual_growth_floor",
]


@dataclass(frozen=True)
class DriverAddiction:
    """Oncogene-addiction kinetics for a targeted driver.

    ``g0`` is the untreated growth rate (per day). ``dependence`` (``delta in [0,1]``) is the
    fraction of growth signal flowing through the targeted driver. ``basis`` is the evidence;
    an illustrative/ASSUMED basis cannot license a closure (see :func:`driver_closure`).
    """

    g0: float
    dependence: float
    basis: Claim

    def __post_init__(self) -> None:
        if self.g0 <= 0:
            raise ValueError("g0 (growth rate) must be a positive per-day rate")
        if not (0.0 <= self.dependence <= 1.0):
            raise ValueError("dependence (delta) must lie in [0, 1]")

    @property
    def basis_meets_bar(self) -> bool:
        return not self.basis.is_open


def growth_under_inhibition(dep: DriverAddiction, i: float) -> float:
    """Growth rate (per day) at driver-inhibition fraction ``i`` (in [0, 1])."""
    if not (0.0 <= i <= 1.0):
        raise ValueError("inhibition fraction i must lie in [0, 1]")
    return dep.g0 * (1.0 - dep.dependence * i)


def residual_growth_floor(dep: DriverAddiction) -> float:
    """Growth as inhibition saturates (``i -> 1``): ``g0*(1-delta)``, per day."""
    return dep.g0 * (1.0 - dep.dependence)


def min_dependence_for_closure(dep: DriverAddiction, bar: GrowthBar) -> float:
    """Smallest dependence ``delta`` so full inhibition floors growth below the bar:
    ``g0*(1-delta) <= bar`` -> ``delta_min = max(0, 1 - bar/g0)``."""
    return max(0.0, 1.0 - bar.rate_per_day / dep.g0)


def driver_closure(
    route: EscapeRoute,
    dep: DriverAddiction,
    *,
    inhibition: float,
    bar: GrowthBar,
    inhibitor_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the driver route (L2) from addiction depth and inhibitor availability.

    * dependence not calibrated (illustrative basis) -> OPEN, naming the floor and delta_min;
    * no bar-meeting obtainable canine inhibitor -> OPEN (availability is necessary);
    * residual growth at this inhibition not below the bar (not addicted enough) -> OPEN;
    * growth floored below the bar with caveats -> PARTIAL; with none -> CLOSED, DERIVED.
    """
    if not (0.0 <= inhibition <= 1.0):
        raise ValueError("inhibition fraction must lie in [0, 1]")
    growth = growth_under_inhibition(dep, inhibition)
    floor = residual_growth_floor(dep)
    delta_min = min_dependence_for_closure(dep, bar)

    open_reason = None
    if not dep.basis_meets_bar:
        open_reason = (
            "the canine oncogene-addiction depth (delta) is not calibrated; the model floors "
            f"growth at g0*(1-delta)={floor:.3f}/day under full inhibition, so closure needs a "
            f"measured addictive driver (delta>=delta_min={delta_min:.2f}) and an obtainable inhibitor")
    elif inhibition <= 0.0 or inhibitor_evidence is None or inhibitor_evidence.is_open:
        open_reason = (
            "no obtainable canine-corroborated driver inhibitor is established (human druggability "
            "is not a corroborated transfer); availability is necessary for closure")
    elif growth > bar.rate_per_day:
        open_reason = (
            f"at inhibition {inhibition:.2f} growth is {growth:.3f}/day (floor {floor:.3f}), not "
            f"below the bar {bar.rate_per_day:.3f}/day; the driver is not addictive enough "
            f"(needs delta>=delta_min={delta_min:.2f})")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    derived = Claim(
        name=f"{route.tag}-driver-addiction",
        statement=(
            f"Addiction model: dependence delta={dep.dependence:.2f} (>= delta_min={delta_min:.2f}) with "
            f"inhibition i={inhibition:.2f} floors growth at {growth:.3f}/day, below the bar "
            f"{bar.rate_per_day:.3f}/day."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:driver-addiction+{inhibitor_evidence.provenance.source}",
            note="driver-signal collapse under a corroborated inhibitor; not closure of the "
                 "whole conjunction (persister/sanctuary/heterogeneity remain)",
        ),
        tags=inhibitor_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"addictive driver floored below the bar (delta>=delta_min={delta_min:.2f}); "
                            "named sites remain", derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"addictive driver floored below the bar (delta>=delta_min={delta_min:.2f})",
                        derived)
