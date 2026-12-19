"""Higher-fidelity closure of the drug-efflux / MDR route (L1).

The margin test (:mod:`canine_onc.escape.margin`) applies a kill rate at an *extracellular*
exposure. For an ABCB1/P-glycoprotein substrate that is the wrong compartment: the cell is
killed by the *intracellular* concentration, and an over-expressed efflux pump holds that
below the extracellular level. If the pump keeps intracellular drug under the cytotoxic
threshold, raising the extracellular dose cannot help once tolerability is reached. A single
extracellular kill rate hides the pump.

This is measured, not hypothetical, in dogs: the specific MDR1 inhibitor tariquidar reverses
acquired doxorubicin-resistance in canine bladder/prostate cell-line sublines, with MDR1
over-expression the common driver (Packeiser et al. 2023, Int J Mol Sci,
doi:10.3390/ijms24098136, PMID 37175843, in vitro; 3/9 sublines retained non-MDR1 resistance).

This module upgrades L1 to a **pump-vs-influx steady-state model**. With passive influx
proportional to the extracellular concentration ``C_out`` and efflux proportional to the pump
level and the intracellular concentration, the steady-state intracellular fraction is

    C_in / C_out = 1 / (1 + rho * P * (1 - q))

where ``rho`` is the efflux-to-passive-clearance ratio, ``P`` the normalised pump level
(``P = 1`` baseline, higher = MDR over-expression), and ``q in [0,1]`` the fraction of pump
activity blocked by an efflux inhibitor (tariquidar). Kill needs the intracellular
concentration to reach a cytotoxic threshold ``theta_c``, and the extracellular exposure is
bounded by tolerability ``C_max``.

**The result the extracellular-rate model misses (derived):** the maximum achievable
intracellular concentration is ``C_max / (1 + rho*P*(1-q))``. With no inhibitor (``q=0``) and
a high MDR level, this is floored below ``theta_c`` -- the cell is never killed, at any
tolerable dose. Closing L1 then requires an efflux inhibitor; the minimum block is

    q_min = max(0, 1 - (C_max/theta_c - 1) / (rho*P))

(:func:`min_efflux_inhibition`), the quantified open condition and the named combination
(pump inhibitor + cytotoxic).

Honesty guards (AGENTS.md invariants 1, 2, 7), all tested:

1. **No fabricated canine pump level closes a route.** Canine ``rho``/``P``/``theta_c`` are
   not calibrated in vivo (the evidence is in-vitro); a :class:`EffluxKinetics` on an
   illustrative/ASSUMED basis gives insight but :func:`efflux_closure` **refuses
   CLOSED/PARTIAL** and returns OPEN, naming the floor and ``q_min``.
2. **Tolerability is a hard ceiling.** :func:`efflux_closure` cannot report a kill the pump
   floor forbids; you cannot dose past ``C_max`` in the arithmetic.
3. **Restoring exposure is not eradication.** A cleared efflux route says nothing about the
   persister, sanctuary, bypass or apoptosis routes, which remain separately OPEN.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "EffluxKinetics",
    "achievable_intracellular",
    "efflux_closure",
    "intracellular_fraction",
    "min_efflux_inhibition",
]


@dataclass(frozen=True)
class EffluxKinetics:
    """Pump-vs-influx steady-state kinetics for an ABCB1/P-gp substrate.

    ``efflux_ratio`` (``rho >= 0``) is efflux-to-passive-clearance at unit pump level;
    ``pump_level`` (``P >= 0``, baseline 1) scales with MDR over-expression;
    ``cytotoxic_threshold`` (``theta_c > 0``) is the intracellular concentration needed to
    kill, in units of the extracellular ``C_out``; ``tolerable_cmax`` (``C_max > 0``) is the
    largest achievable extracellular concentration, same units. ``basis`` is the evidence; if
    it does not meet the bar (in-vitro/illustrative), the kinetics may be explored but cannot
    license a closure (see :func:`efflux_closure`).
    """

    efflux_ratio: float
    pump_level: float
    cytotoxic_threshold: float
    tolerable_cmax: float
    basis: Claim

    def __post_init__(self) -> None:
        if self.efflux_ratio < 0:
            raise ValueError("efflux_ratio (rho) must be non-negative")
        if self.pump_level < 0:
            raise ValueError("pump_level (P) must be non-negative")
        if self.cytotoxic_threshold <= 0:
            raise ValueError("cytotoxic_threshold (theta_c) must be positive")
        if self.tolerable_cmax <= 0:
            raise ValueError("tolerable_cmax (C_max) must be positive")

    @property
    def basis_meets_bar(self) -> bool:
        """Whether the values rest on bar-meeting evidence (not illustrative/in-vitro)."""
        return not self.basis.is_open


def _check_q(q: float) -> None:
    if not (0.0 <= q <= 1.0):
        raise ValueError("efflux-inhibition fraction q must lie in [0, 1]")


def intracellular_fraction(kin: EffluxKinetics, q: float) -> float:
    """Steady-state ``C_in/C_out`` at efflux-inhibition fraction ``q`` (in [0, 1])."""
    _check_q(q)
    return 1.0 / (1.0 + kin.efflux_ratio * kin.pump_level * (1.0 - q))


def achievable_intracellular(kin: EffluxKinetics, q: float) -> float:
    """Maximum achievable intracellular concentration at tolerable dose: ``C_max * C_in/C_out``."""
    return kin.tolerable_cmax * intracellular_fraction(kin, q)


def min_efflux_inhibition(kin: EffluxKinetics) -> float:
    """Smallest efflux-inhibition fraction ``q`` that lifts intracellular drug to the
    cytotoxic threshold at tolerable dose.

    Derived from ``C_max/(1+rho*P*(1-q)) >= theta_c``. Returns 0 if the cytotoxic already
    reaches the threshold without an inhibitor; can exceed 1 (returned as >1) when even full
    pump block is insufficient -- i.e. the route cannot be closed on exposure alone.
    """
    headroom = kin.tolerable_cmax / kin.cytotoxic_threshold - 1.0  # (C_max/theta_c - 1)
    denom = kin.efflux_ratio * kin.pump_level
    if denom <= 0.0:
        return 0.0  # no pump; threshold reached whenever C_max >= theta_c
    if headroom <= 0.0:
        return float("inf")  # even full block cannot reach theta_c (C_max < theta_c)
    return max(0.0, 1.0 - headroom / denom)


def efflux_closure(
    route: EscapeRoute,
    kin: EffluxKinetics,
    *,
    q: float,
    inhibitor_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the efflux route (L1) from the pump-vs-influx arithmetic.

    * kinetics basis not bar-meeting (canine pump/threshold uncalibrated) -> OPEN, naming the
      intracellular floor and the required inhibition;
    * no bar-meeting efflux-inhibitor evidence -> OPEN (the pump is unblocked);
    * the chosen inhibition ``q`` does not lift intracellular drug to the threshold -> OPEN;
    * threshold reached with caveats -> PARTIAL; with none -> CLOSED, on a DERIVED claim.
    """
    _check_q(q)
    c_in = achievable_intracellular(kin, q)
    q_min = min_efflux_inhibition(kin)
    reaches = c_in >= kin.cytotoxic_threshold

    open_reason = None
    if not kin.basis_meets_bar:
        floor = achievable_intracellular(kin, 0.0)
        open_reason = (
            "canine in-vivo pump level / cytotoxic threshold are not calibrated (evidence is "
            f"in-vitro); the model floors achievable intracellular drug at {floor:.3g} vs "
            f"threshold {kin.cytotoxic_threshold:.3g}, so closure needs measured values and an "
            f"efflux inhibitor blocking at least q_min={q_min:.2f}")
    elif q <= 0.0 or inhibitor_evidence is None or inhibitor_evidence.is_open:
        floor = achievable_intracellular(kin, 0.0)
        open_reason = (
            "no bar-meeting efflux inhibitor is established in dogs; the cytotoxic alone floors "
            f"intracellular drug at {floor:.3g} vs threshold {kin.cytotoxic_threshold:.3g}")
    elif not reaches:
        open_reason = (
            f"efflux inhibition q={q:.2f} lifts intracellular drug only to {c_in:.3g} vs "
            f"threshold {kin.cytotoxic_threshold:.3g}; it needs q>=q_min={q_min:.2f}")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    derived = Claim(
        name=f"{route.tag}-efflux-restored",
        statement=(
            f"Pump-vs-influx model: efflux inhibition q={q:.2f} (>= q_min={q_min:.2f}) lifts "
            f"intracellular drug to {c_in:.3g} >= threshold {kin.cytotoxic_threshold:.3g} at "
            "tolerable dose, restoring cytotoxic exposure."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:pump-influx+{inhibitor_evidence.provenance.source}",
            note="exposure restored under a tolerability-bounded dose; the floor is a hard "
                 "consequence of the pump level, not an assertion",
        ),
        tags=inhibitor_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"efflux inhibition restores exposure (q>=q_min={q_min:.2f}); "
                            "named sites remain", derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"efflux inhibition restores exposure (q>=q_min={q_min:.2f})",
                        derived)
