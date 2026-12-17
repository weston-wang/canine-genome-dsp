"""Higher-fidelity closure of the parallel-pathway / reactivation-bypass route (L3).

The single-compartment margin (:mod:`canine_onc.escape.margin`) tests a *single*
targeted node: kill (or arrest) vs the growth bar at achievable inhibition. That is
the right test when one node carries the proliferative signal, but it structurally
cannot represent the L3 escape that every branch and this platform leave OPEN: the
tumour reroutes around the inhibited node through a *compensatory* one, so inhibiting
the primary node harder never drives proliferation to zero. Collapsing both nodes into
one hides exactly the reservoir that governs escape.

This is not an abstraction looking for a disease. It is the mechanism **measured in
canine mucosal melanoma**: under the MEK inhibitor trametinib, sensitive cells lose
cyclin D1 and arrest, while resistant cells up-regulate cyclin **D2** via PI3K/AKT/mTOR
crosstalk and keep cycling; cyclin-D2 knockdown or mTORC1/2 inhibition restores
sensitivity (Wei et al. 2025, Cancers, PMID 40723239, in vitro, 5 cell lines).

This module upgrades L3 to a **two-node compensatory-flux model** -- a primary
(inhibitor-sensitive) effector node and a bypass node that is *induced* as the primary
is suppressed -- and derives the escape condition from the arithmetic, in the same
spirit as :mod:`persister` and :mod:`sanctuary`. Normalise the baseline total effector
flux (here, cyclin-D -> RB-phosphorylation -> S-phase entry) to 1, split into a primary
fraction ``p`` and a bypass baseline ``1 - p``. Under a primary-inhibition fraction
``m in [0,1]`` and a bypass-suppression fraction ``s in [0,1]``:

    primary(m)      = p * (1 - m)
    bypass(m, s)    = ((1 - p) + c * m * p) * (1 - s)
    total(m, s)     = primary(m) + bypass(m, s)

with ``c >= 0`` the **compensation gain** -- how much bypass flux is induced per unit of
primary flux removed (the quantity the Wei study identified for cyclin D2). Net
proliferation is gated on total effector activity above a cycle-entry threshold
``theta in [0,1)``:

    proliferation(m, s) = g0 * max(0, total(m, s) - theta) / (1 - theta)

**The result that single-node models miss (derived, holds for all c>0):** as the
primary inhibition saturates (``m -> 1``) with no bypass suppression (``s = 0``) the
total effector flux does **not** fall to zero -- it converges to a **floor**::

    floor = (1 - p) + c * p

independent of how hard the primary node is hit. If ``floor > theta`` the tumour keeps
cycling at ``g0 * (floor - theta) / (1 - theta)`` no matter the inhibitor dose: the
bypass caps achievable control exactly as the dormancy bottleneck ``beta`` caps the
persister route. Closing L3 requires co-suppressing the bypass; the minimum suppression
is derived in :func:`min_bypass_suppression`.

Honesty guards (AGENTS.md invariants 1, 2, 7), all tested:

1. **No fabricated canine gain closes a route.** The canine *in-vivo* compensation gain
   ``c`` and threshold ``theta`` are not measured (the evidence is in-vitro); a
   :class:`BypassKinetics` on an illustrative/ASSUMED basis gives insight but
   :func:`bypass_closure` **refuses CLOSED/PARTIAL** and returns OPEN, naming the floor
   and the required co-suppression.
2. **The floor is a hard consequence, not an assertion.** :func:`bypass_closure` cannot
   report control the monotherapy floor forbids; you cannot inhibit the primary node
   past the bypass reservoir in the arithmetic.
3. **Cytostasis is not eradication.** Even a suppressed bypass only halts proliferation;
   it says nothing about the kill, persister, sanctuary or antigen-loss routes, which
   remain separately OPEN.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "BypassKinetics",
    "bypass_closure",
    "effector_activity",
    "min_bypass_suppression",
    "monotherapy_floor",
    "proliferation_rate",
]


@dataclass(frozen=True)
class BypassKinetics:
    """Two-node compensatory-flux kinetics for a reroutable targeted axis.

    ``g0`` is the max proliferation rate (per day) at baseline effector activity.
    ``primary_frac`` (``p``) is the share of baseline effector flux carried by the
    inhibitor-sensitive node, in [0, 1]. ``comp_gain`` (``c >= 0``) is the bypass flux
    induced per unit primary flux removed. ``entry_threshold`` (``theta``, in [0, 1)) is
    the normalised effector activity below which proliferation ceases. ``basis`` is the
    evidence for these values; if it does not meet the bar (e.g. in-vitro only), the
    kinetics may be explored but cannot license a closure (see :func:`bypass_closure`).
    """

    g0: float
    primary_frac: float
    comp_gain: float
    entry_threshold: float
    basis: Claim

    def __post_init__(self) -> None:
        if self.g0 <= 0:
            raise ValueError("g0 (max proliferation rate) must be a positive per-day rate")
        if not (0.0 <= self.primary_frac <= 1.0):
            raise ValueError("primary_frac must lie in [0, 1]")
        if self.comp_gain < 0:
            raise ValueError("comp_gain (compensation gain) must be non-negative")
        if not (0.0 <= self.entry_threshold < 1.0):
            raise ValueError("entry_threshold (theta) must lie in [0, 1)")

    @property
    def basis_meets_bar(self) -> bool:
        """Whether the values rest on bar-meeting evidence (not illustrative/in-vitro)."""
        return not self.basis.is_open


def _check_fracs(m: float, s: float) -> None:
    if not (0.0 <= m <= 1.0):
        raise ValueError("primary-inhibition fraction m must lie in [0, 1]")
    if not (0.0 <= s <= 1.0):
        raise ValueError("bypass-suppression fraction s must lie in [0, 1]")


def effector_activity(kin: BypassKinetics, m: float, s: float) -> float:
    """Normalised total effector flux under primary inhibition ``m`` and bypass
    suppression ``s`` (baseline, at ``m=s=0``, is 1.0)."""
    _check_fracs(m, s)
    p = kin.primary_frac
    primary = p * (1.0 - m)
    bypass = ((1.0 - p) + kin.comp_gain * m * p) * (1.0 - s)
    return primary + bypass


def proliferation_rate(kin: BypassKinetics, m: float, s: float) -> float:
    """Net proliferation rate (per day) under the combination ``(m, s)``.

    Zero once total effector flux is driven to or below the cycle-entry threshold.
    """
    total = effector_activity(kin, m, s)
    return kin.g0 * max(0.0, total - kin.entry_threshold) / (1.0 - kin.entry_threshold)


def monotherapy_floor(kin: BypassKinetics) -> float:
    """Normalised total effector flux as primary inhibition saturates (``m->1, s=0``).

    This is ``(1 - p) + c * p`` -- the reservoir the primary inhibitor cannot touch. If
    it exceeds ``theta`` the tumour keeps cycling at any primary dose.
    """
    return (1.0 - kin.primary_frac) + kin.comp_gain * kin.primary_frac


def min_bypass_suppression(kin: BypassKinetics) -> float:
    """Smallest bypass-suppression fraction ``s`` that halts proliferation under full
    primary inhibition (``m = 1``), i.e. drives total flux to the threshold.

    At ``m = 1`` total flux is ``floor * (1 - s)``; setting that to ``theta`` gives
    ``s_min = 1 - theta/floor`` (floored at 0: if ``floor <= theta`` the primary agent
    alone already arrests and no bypass suppression is needed).
    """
    floor = monotherapy_floor(kin)
    if floor <= kin.entry_threshold:
        return 0.0
    return max(0.0, 1.0 - kin.entry_threshold / floor)


def bypass_closure(
    route: EscapeRoute,
    kin: BypassKinetics,
    *,
    m: float,
    s: float,
    suppression_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the bypass route (L3) from the two-node arithmetic.

    * kinetics basis not bar-meeting (canine ``c``/``theta`` unmeasured) -> OPEN, naming
      the monotherapy floor and the required co-suppression (the honest default: the
      Wei compensation mechanism is in-vitro only);
    * no bar-meeting bypass-suppression evidence -> OPEN (the bypass is unsuppressed, so
      proliferation sits at the floor rate);
    * residual proliferation under ``(m, s)`` not driven to zero -> OPEN;
    * proliferation halted with caveats -> PARTIAL; with none -> CLOSED, on a DERIVED claim.

    "Closed" here means the targeted axis is no longer escaped (proliferation arrested);
    it is cytostatic and does not by itself eradicate.
    """
    _check_fracs(m, s)
    floor = monotherapy_floor(kin)
    s_min = min_bypass_suppression(kin)
    residual = proliferation_rate(kin, m, s)

    open_reason = None
    if not kin.basis_meets_bar:
        open_reason = (
            "canine in-vivo compensation gain (c) and cycle-entry threshold are not "
            f"measured; the two-node model shows primary inhibition alone floors effector "
            f"flux at {floor:.3f} (baseline 1.0), so closure needs measured canine values "
            f"and co-suppression of the bypass by at least s_min={s_min:.2f}")
    elif s <= 0.0 or suppression_evidence is None or suppression_evidence.is_open:
        open_reason = (
            "no bar-meeting bypass-suppression agent is established in dogs; primary "
            f"inhibition alone leaves proliferation at the floor rate "
            f"{kin.g0 * max(0.0, floor - kin.entry_threshold) / (1.0 - kin.entry_threshold):.3f}/day")
    elif residual > 0.0:
        open_reason = (
            f"the combination (m={m:.2f}, s={s:.2f}) leaves residual proliferation "
            f"{residual:.3f}/day; it needs s>=s_min={s_min:.2f} to arrest")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    derived = Claim(
        name=f"{route.tag}-bypass-arrest",
        statement=(
            f"Two-node compensatory model: co-suppressing the bypass at s={s:.2f} "
            f"(>= s_min={s_min:.2f}) under primary inhibition m={m:.2f} drives effector "
            f"flux to the cycle-entry threshold, arresting proliferation (residual "
            f"{residual:.3f}/day); primary inhibition alone floors at {floor:.3f}."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:two-node-bypass+{suppression_evidence.provenance.source}",
            note="cytostatic (proliferation arrest), not eradication; floor is a hard "
                 "consequence of the compensation gain, not an assertion",
        ),
        tags=suppression_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"bypass co-suppression arrests proliferation (s>=s_min={s_min:.2f}); "
                            "named sites remain", derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"bypass co-suppression arrests proliferation (s>=s_min={s_min:.2f})",
                        derived)
