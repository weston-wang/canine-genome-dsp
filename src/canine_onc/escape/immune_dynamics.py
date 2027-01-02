"""Higher-fidelity closure of the immune-evasion route (L9).

The margin test applies a fixed kill rate. Immune killing is not fixed: it saturates in
effector level and, crucially, is *capped* by the immunosuppressive microenvironment
(Treg, PD-1/PD-L1, COX-2/PGE2, myeloid suppression). Beyond a ceiling, adding effectors
does not add killing -- the tumour excludes or exhausts them. A single kill rate hides
that ceiling, which is exactly what governs whether immunotherapy can control the tumour.

This is the measured canine picture: an anti-PD-1 (gilvetmab) gives only a modest melanoma
response (ORR ~20%, TTP ~56 d), the anti-tyrosinase vaccine (Oncept) is contested, and the
one creative win -- neoadjuvant systemic VSV-IFNbeta-NIS -- produces a ~35% long-term tail
restricted to a pre-immune (T-cell-inflamed) subset. Each raises the ceiling partway; none
lifts it past the growth bar across the population.

This module upgrades L9 to a **saturating-kill ceiling model**. Immune kill saturates in
effector level ``E``:

    kill(E) = kmax * E / (E + E_half)

so as ``E -> infinity`` the kill converges to ``kmax`` -- the ceiling the microenvironment
permits. A checkpoint/relief agent raises the ceiling by a factor ``(1 + r)`` for relief
``r >= 0``. The net on-therapy rate is ``g - kmax*(1+r)`` at saturating effector.

**The result the fixed-rate model misses (derived):** if ``kmax*(1+r) <= g`` no effector
level controls the tumour -- the immunosuppressive ceiling, not the effector dose, is
binding. Closing L9 needs enough microenvironment relief:

    r_min = max(0, (g + bar)/kmax - 1)

(:func:`min_checkpoint_relief`), the quantified open condition and the named combination
(effector + checkpoint/microenvironment relief). Antigen-loss escape is handled separately
by the clonal-coverage conjunction (route L7); this module is the effector-ceiling axis.

Honesty guards (AGENTS.md invariants 1, 2, 7), all tested:

1. **No fabricated canine ceiling closes a route.** Canine ``kmax``/``E_half`` are not
   calibrated in vivo; an :class:`ImmuneControl` on an illustrative/ASSUMED basis gives
   insight but :func:`immune_closure` **refuses CLOSED/PARTIAL** and returns OPEN, naming
   the ceiling and ``r_min``.
2. **The ceiling is a hard limit.** :func:`immune_closure` cannot report control the ceiling
   forbids; you cannot out-dose an immunosuppressive microenvironment in the arithmetic.
3. **Effector control is not eradication of the conjunction.** It says nothing about
   antigen-loss (L7), persister, sanctuary or metabolic routes, which remain separate.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.margin import GrowthBar
from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "ImmuneControl",
    "immune_closure",
    "immune_kill_rate",
    "max_immune_kill",
    "min_checkpoint_relief",
]


@dataclass(frozen=True)
class ImmuneControl:
    """Saturating immune-kill kinetics under a microenvironmental ceiling.

    ``g`` is the tumour regrowth rate (the growth bar), per day. ``kmax`` is the maximum
    immune kill the microenvironment permits at saturating effector, per day. ``e_half`` is
    the effector level at half-maximal kill (>0). ``basis`` is the evidence; an
    illustrative/ASSUMED basis cannot license a closure (see :func:`immune_closure`).
    """

    g: float
    kmax: float
    e_half: float
    basis: Claim

    def __post_init__(self) -> None:
        if self.g <= 0:
            raise ValueError("g (regrowth rate) must be a positive per-day rate")
        if self.kmax < 0:
            raise ValueError("kmax (immune-kill ceiling) must be non-negative")
        if self.e_half <= 0:
            raise ValueError("e_half (half-max effector level) must be positive")

    @property
    def basis_meets_bar(self) -> bool:
        return not self.basis.is_open


def immune_kill_rate(ctrl: ImmuneControl, effector_level: float, relief: float = 0.0) -> float:
    """Saturating immune kill ``kmax*(1+relief) * E/(E+e_half)`` at effector level ``E``."""
    if effector_level < 0:
        raise ValueError("effector_level cannot be negative")
    if relief < 0:
        raise ValueError("relief cannot be negative")
    ceiling = ctrl.kmax * (1.0 + relief)
    return ceiling * effector_level / (effector_level + ctrl.e_half)


def max_immune_kill(ctrl: ImmuneControl, relief: float = 0.0) -> float:
    """The ``E -> infinity`` kill ceiling ``kmax*(1+relief)`` (per day)."""
    if relief < 0:
        raise ValueError("relief cannot be negative")
    return ctrl.kmax * (1.0 + relief)


def min_checkpoint_relief(ctrl: ImmuneControl, bar: GrowthBar) -> float:
    """Smallest microenvironment relief ``r`` so the kill ceiling beats growth by the bar:
    ``kmax*(1+r) >= g + bar`` -> ``r_min = max(0, (g+bar)/kmax - 1)``.

    Returns ``inf`` when ``kmax = 0`` (no achievable immune kill to amplify)."""
    if ctrl.kmax <= 0.0:
        return float("inf")
    return max(0.0, (ctrl.g + bar.rate_per_day) / ctrl.kmax - 1.0)


def immune_closure(
    route: EscapeRoute,
    ctrl: ImmuneControl,
    *,
    effector_level: float,
    relief: float,
    bar: GrowthBar,
    relief_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the immune route (L9) from the saturating-ceiling arithmetic.

    * kinetics basis not bar-meeting (canine ceiling uncalibrated) -> OPEN, naming the
      ceiling and the required relief;
    * no bar-meeting microenvironment-relief evidence -> OPEN (ceiling unlifted);
    * net rate at this effector/relief not below ``-bar`` -> OPEN;
    * net decline beats the bar with caveats -> PARTIAL; with none -> CLOSED, DERIVED.
    """
    if effector_level < 0 or relief < 0:
        raise ValueError("effector_level and relief must be non-negative")
    kill = immune_kill_rate(ctrl, effector_level, relief)
    net = ctrl.g - kill                       # >0 grows, <0 declines
    margin = -net - bar.rate_per_day          # >0 clears the bar
    r_min = min_checkpoint_relief(ctrl, bar)
    ceiling = max_immune_kill(ctrl, relief)

    open_reason = None
    if not ctrl.basis_meets_bar:
        open_reason = (
            "the canine immune-kill ceiling (kmax) is not calibrated in vivo; the saturating "
            f"model caps kill at kmax*(1+r)={ceiling:.3f}/day vs growth {ctrl.g:.3f}/day, so "
            f"closure needs a measured ceiling and microenvironment relief r>=r_min={r_min:.2f}")
    elif relief <= 0.0 or relief_evidence is None or relief_evidence.is_open:
        open_reason = (
            "no bar-meeting microenvironment-relief agent is established in dogs; the "
            f"immunosuppressive ceiling caps kill at kmax={ctrl.kmax:.3f}/day (effector dose "
            "cannot exceed it)")
    elif margin <= 0.0:
        open_reason = (
            f"at this effector/relief the net rate is {net:+.3f}/day (kill ceiling "
            f"{ceiling:.3f}), not beating the bar {bar.rate_per_day:.3f}/day; needs r>=r_min={r_min:.2f}")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    derived = Claim(
        name=f"{route.tag}-immune-control",
        statement=(
            f"Saturating-ceiling model: microenvironment relief r={relief:.2f} (>= r_min={r_min:.2f}) "
            f"lifts the kill ceiling to {ceiling:.3f}/day, giving net {net:+.3f}/day vs bar "
            f"{bar.rate_per_day:.3f}/day -> margin {margin:+.3f}/day."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:immune-ceiling+{relief_evidence.provenance.source}",
            note="effector kill clamped to the microenvironmental ceiling kmax*(1+r); "
                 "antigen-loss escape is the separate L7 conjunction",
        ),
        tags=relief_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"immune control clears the bar (margin {margin:+.3f}/day); "
                            "named sites remain", derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"immune control clears the bar (margin {margin:+.3f}/day)", derived)
