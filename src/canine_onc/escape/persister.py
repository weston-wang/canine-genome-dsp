"""Higher-fidelity closure of the drug-tolerant persister / dormancy route (L5).

The single-compartment margin (:mod:`canine_onc.escape.margin`) decides a route by
``kill_rate > growth_bar`` at achievable exposure. That is the right test for a
*proliferating* compartment, but it structurally cannot represent the persister/
dormancy escape (route L5), which every branch and this platform leave OPEN: a
division-gated cytotoxic acts on cycling cells, while a quiescent persister pool
survives and regrows. Collapsing that into one compartment hides exactly the
quantity that governs durability.

This module upgrades L5 to a **two-state kinetic model** -- proliferating ``P`` and
quiescent/persister ``Q`` -- and derives the closure condition from the arithmetic,
in the same spirit as :mod:`margin` but at higher fidelity. During therapy:

    dP/dt = (g - kc - alpha) P + beta  Q
    dQ/dt = alpha P + (-beta - tau*kc - kp) Q

with ``g`` the proliferating regrowth rate (the growth bar), ``alpha`` the entry
rate into persistence, ``beta`` the reversion (wake-up) rate out of dormancy,
``kc`` the division-gated cytotoxic kill on cycling cells, ``tau in [0,1]`` the
fraction of that kill the persister still suffers (``tau->0`` = fully tolerant),
and ``kp`` a persister-directed kill (e.g. autophagy inhibition or ferroptosis
induction) acting on the quiescent pool.

**The result that single-compartment models miss (derived, holds for all
alpha>0, tau=0):** the on-therapy asymptotic decline rate is the dominant
eigenvalue of the 2x2 matrix, and as ``kc -> infinity`` it does **not** diverge --
it converges to ``-(beta + kp)``. The maximum achievable eradication rate is
therefore **capped at beta + kp**, independent of cytotoxic dose. With a division-
gated cytotoxic alone (``kp = 0``) the cap is ``beta`` -- the rate at which dormant
cells wake up -- so deep dormancy (small ``beta``) cannot be out-run by dose
escalation. Closing L5 requires lifting the cap: a persister-directed ``kp > 0``.

The module computes:

* :func:`on_therapy_rate` -- the dominant eigenvalue (per-day net rate under therapy);
* :func:`eradication_rate_cap` -- the ``kc -> infinity`` limit ``beta + kp``;
* :func:`min_persister_kill` -- the smallest ``kp`` that clears a stated burden over
  a tolerable horizon, i.e. the quantified open condition;
* :func:`persister_closure` -- turns the model into a :class:`RouteClosure`.

Honesty guards (AGENTS.md invariants 1, 2, 7), all tested:

1. **No fabricated canine rates close a route.** Canine ``alpha/beta/tau`` are not
   measured; a :class:`PersisterKinetics` built on an illustrative/ASSUMED basis can
   be used for insight but :func:`persister_closure` **refuses to emit CLOSED/PARTIAL**
   on it and returns OPEN, naming the missing measurement. Only a bar-meeting basis
   (MEASURED/TRANSFERRED/DERIVED) *and* a persister-directed kill that lifts the cap
   past the bar can produce a closure.
2. **The cap is a hard ceiling, not an assertion.** :func:`persister_closure` cannot
   report a decline faster than ``beta + kp`` however large ``kc`` is; you cannot
   escalate dose past the dormancy bottleneck in the arithmetic.
3. **Closing L5 is still not a closed conjunction.** A positive persister margin says
   the dormant pool is cleared; it says nothing about sanctuary access or antigen
   loss. Those remain separate OPEN routes.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.margin import GrowthBar
from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "PersisterKinetics",
    "eradication_rate_cap",
    "min_persister_kill",
    "on_therapy_rate",
    "persister_closure",
]


@dataclass(frozen=True)
class PersisterKinetics:
    """Two-state proliferating/persister kinetics, carried with the provenance of
    its rates.

    ``g``, ``alpha``, ``beta`` are per-day rates; ``tau in [0,1]`` is the fraction
    of the cytotoxic kill the persister still suffers. ``basis`` is the evidence for
    these rates: if it does not meet the bar (illustrative/ASSUMED), the kinetics may
    be explored but cannot license a closure (see :func:`persister_closure`).
    """

    g: float          # proliferating regrowth rate (the growth bar), per day
    alpha: float      # P -> Q entry into persistence, per day
    beta: float       # Q -> P reversion (wake-up), per day
    tau: float        # persister's residual sensitivity to the cytotoxic, in [0,1]
    basis: Claim

    def __post_init__(self) -> None:
        if self.g <= 0:
            raise ValueError("g (proliferating regrowth) must be a positive per-day rate")
        if self.alpha < 0 or self.beta < 0:
            raise ValueError("alpha and beta must be non-negative per-day rates")
        if not (0.0 <= self.tau <= 1.0):
            raise ValueError("tau (persister residual sensitivity) must lie in [0, 1]")

    @property
    def basis_meets_bar(self) -> bool:
        """Whether the rates rest on bar-meeting evidence (not illustrative)."""
        return not self.basis.is_open


def on_therapy_rate(kin: PersisterKinetics, kc: float, kp: float = 0.0) -> float:
    """Dominant eigenvalue (per-day net rate) of the on-therapy two-state system.

    Negative means the total population declines under therapy; positive means it
    grows. ``kc`` is the division-gated cytotoxic kill on cycling cells; ``kp`` the
    persister-directed kill on the quiescent pool.
    """
    if kc < 0 or kp < 0:
        raise ValueError("kill rates cannot be negative")
    a = kin.g - kc - kin.alpha        # P self-rate
    d = -kin.beta - kin.tau * kc - kp  # Q self-rate
    b = kin.beta                       # Q -> P
    c = kin.alpha                      # P -> Q
    trace = a + d
    disc = (a - d) ** 2 + 4.0 * b * c  # = trace^2 - 4 det; >= 0, so real eigenvalues
    return 0.5 * (trace + math.sqrt(disc))


def eradication_rate_cap(kin: PersisterKinetics, kp: float = 0.0) -> float:
    """The best achievable decline rate as ``kc -> infinity`` (per day).

    For ``tau = 0`` this is exactly ``beta + kp`` -- the dormancy-bottleneck ceiling
    that no cytotoxic dose can beat. For ``tau > 0`` the cap is looser (persisters
    are themselves somewhat killed); the returned value is the ``tau = 0`` ceiling,
    the honest worst case for closability.
    """
    return kin.beta + kp


def min_persister_kill(
    kin: PersisterKinetics,
    *,
    horizon_days: float,
    log10_burden_to_clear: float,
) -> float:
    """Smallest persister-directed kill ``kp`` that clears the burden over a tolerable
    horizon, given the dormancy ceiling ``beta`` (per day).

    Clearing ``log10_burden_to_clear`` decades over ``horizon_days`` needs an
    effective decline rate ``ln(10)*log10 / T``. Since the cytotoxic cannot push the
    rate past ``beta + kp`` (the cap), the required persister kill is
    ``kp_min = ln(10)*log10/T - beta`` (floored at 0: if 0, the cytotoxic clears it
    within the dormancy ceiling and no persister agent is needed).
    """
    if horizon_days <= 0:
        raise ValueError("horizon_days must be positive")
    if log10_burden_to_clear <= 0:
        raise ValueError("log10_burden_to_clear must be positive")
    required_rate = math.log(10.0) * log10_burden_to_clear / horizon_days
    return max(0.0, required_rate - kin.beta)


def persister_closure(
    route: EscapeRoute,
    kin: PersisterKinetics,
    *,
    kc: float,
    kp: float,
    bar: GrowthBar,
    kill_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the persister route (L5) from the two-state arithmetic.

    * kinetics basis not bar-meeting, OR no persister-directed evidence -> OPEN,
      naming the missing canine measurement (the honest default: canine persister
      kinetics are not measured);
    * on-therapy rate not below ``-bar`` (net decline slower than the bar) -> OPEN;
    * net decline clears the bar, with caveats -> PARTIAL;
    * net decline clears the bar, no caveats -> CLOSED, on a DERIVED claim.

    The reported decline is clamped to the cap ``beta + kp`` -- you cannot assert a
    faster clearance than the dormancy bottleneck allows.
    """
    rate = on_therapy_rate(kin, kc, kp)              # may be negative (declining)
    cap = -eradication_rate_cap(kin, kp)             # fastest possible decline (<=0)
    decline = min(rate, 0.0)
    effective = max(decline, cap)                    # cannot beat the cap
    margin = -effective - bar.rate_per_day           # >0 means clears the bar

    open_reason = None
    if not kin.basis_meets_bar:
        open_reason = ("persister kinetics (alpha/beta/tau) are not measured in dogs; "
                       "the two-state model shows the eradication rate is capped at "
                       f"beta+kp={eradication_rate_cap(kin, kp):.3f}/day, so closure needs "
                       "a measured canine reversion rate or a persister-directed agent at bar")
    elif kp <= 0.0 or kill_evidence is None or kill_evidence.is_open:
        open_reason = ("no bar-meeting persister-directed kill (kp) is established in dogs; "
                       "a division-gated cytotoxic alone cannot exceed the dormancy ceiling "
                       f"beta={kin.beta:.3f}/day")
    elif margin <= 0.0:
        open_reason = (f"the persister-directed regimen declines at {-effective:.3f}/day, "
                       f"not beating the bar {bar.rate_per_day:.3f}/day")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    derived = Claim(
        name=f"{route.tag}-persister-margin",
        statement=(
            f"Two-state persister model: with persister-directed kill kp={kp:.3f}/day the "
            f"eradication rate reaches {-effective:.3f}/day (capped at beta+kp="
            f"{eradication_rate_cap(kin, kp):.3f}/day) vs bar {bar.rate_per_day:.3f}/day "
            f"-> margin {margin:+.3f}/day."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:two-state-persister+{kill_evidence.provenance.source}",
            note="eradication rate clamped to the dormancy ceiling beta+kp; non-circular "
                 "(the bar does not depend on the kill rates)",
        ),
        tags=kill_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"persister-directed regimen clears the bar (margin {margin:+.3f}/day); "
                            f"named sites remain", derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"persister-directed regimen clears the bar (margin {margin:+.3f}/day)",
                        derived)
