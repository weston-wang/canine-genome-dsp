"""Higher-fidelity closure of coupled escape routes: persister-in-sanctuary (L5 x L6).

The ten single-route models each decide one escape mechanism in isolation. That is a
real simplification: in a dog, mechanisms co-occur, and two routes acting together are
strictly harder to close than either alone. This module upgrades fidelity by
*composing* two existing primitives -- the persister/dormancy model
(:mod:`canine_onc.escape.persister`) and the sanctuary/access model
(:mod:`canine_onc.escape.sanctuary`) -- into the joint condition for the escape that
every branch leaves open: a **drug-tolerant persister pool sitting inside a
pharmacological sanctuary** (dormant micrometastatic cells behind a penetration
barrier -- the lung, the CNS, a marrow niche).

The composition, derived (no new biology):

* The persister model proves the on-therapy eradication rate is capped at
  ``beta + kp`` as the division-gated cytotoxic ``kc -> infinity`` (``tau = 0``):
  the dormancy wake rate ``beta`` plus any persister-directed kill ``kp`` (autophagy
  inhibition, ferroptosis). Dose escalation of the cytotoxic cannot beat it.
* The sanctuary model proves an effector reaches the compartment at only a fraction
  ``phi in (0, 1]`` of its systemic level -- unless it is a *trafficking* effector
  (a homing immune cell), for which ``phi = 1`` by construction.

Put the persister pool **in** the sanctuary and the persister-directed agent is
itself penetration-limited there: its effective in-compartment kill is ``phi * kp``,
not ``kp``. So the joint eradication cap is

    coupled_cap  =  beta  +  phi * kp          (per day, tau = 0 worst case)

**The result both single-route models miss.** Each is individually too optimistic:
the persister model (implicitly ``phi = 1``) overstates how much of ``kp`` is
delivered to a sanctuary pool; the sanctuary model (which decides a *proliferating*
compartment by ``phi * systemic > bar``) ignores the dormancy floor -- a perfectly
delivered cytotoxic still cannot beat ``beta``. The coupled cap is bounded below the
reach of either: closing the route needs ``beta + phi * kp > bar``, and the only way
to recover the full ``kp`` in the sanctuary is a *trafficking* persister-directed
effector (``phi -> 1``), which is exactly what dose escalation cannot buy.

Honesty guards (AGENTS.md invariants 1, 2, 7), all tested:

1. **No fabricated rate closes the coupled route.** ``beta`` (persister basis) and
   ``phi`` (sanctuary reach basis) must each rest on bar-meeting evidence, and a
   bar-meeting ``kp`` must be supplied; otherwise :func:`coupled_closure` returns
   OPEN and names which input is missing. It never emits CLOSED on an illustrative
   basis.
2. **Two caps, not one.** The coupled cap can never exceed either the dormancy
   ceiling or the delivered persister kill; you cannot escalate past *either*
   bottleneck in the arithmetic.
3. **Closing L5 x L6 is not a closed conjunction.** A positive coupled margin says
   the dormant sanctuary pool is cleared; it says nothing about antigen loss, clonal
   escape or the other routes, which stay separately OPEN. This module registers no
   route and changes no verdict; it is an analysis primitive.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.margin import GrowthBar
from canine_onc.escape.persister import PersisterKinetics
from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure
from canine_onc.escape.sanctuary import SanctuaryReach

__all__ = [
    "coupled_closure",
    "coupled_eradication_cap",
    "min_sanctuary_persister_kill",
]


def coupled_eradication_cap(
    kin: PersisterKinetics, reach: SanctuaryReach, kp: float
) -> float:
    """Joint on-therapy eradication cap of a persister pool inside a sanctuary.

    ``beta + phi * kp`` (per day, ``tau = 0`` worst case): the dormancy wake rate plus
    the persister-directed kill as *actually delivered* in the compartment. A
    trafficking persister-agent has ``phi = 1`` and recovers the full ``kp``; a
    penetration-limited one is throttled to ``phi * kp``. Larger than ``beta`` only if
    some persister-directed kill reaches the pool.
    """
    if kp < 0:
        raise ValueError("kp (persister-directed kill) cannot be negative")
    return kin.beta + reach.phi * kp


def min_sanctuary_persister_kill(
    kin: PersisterKinetics, reach: SanctuaryReach, bar: GrowthBar
) -> float:
    """Smallest systemic persister-directed kill ``kp`` that closes the coupled route.

    The decision boundary for L5 x L6, in the same form the single-route models expose
    theirs. Closure needs ``beta + phi * kp > bar``, so the required systemic ``kp`` is
    ``(bar - beta) / phi``. Returns ``0.0`` if the dormancy wake rate ``beta`` already
    clears the bar (no persister agent needed); ``inf`` if nothing is delivered
    (``phi = 0`` is impossible by SanctuaryReach, but a trafficking failure is modelled
    by the caller). The value scales as ``1/phi``: a penetration-limited sanctuary
    demands a proportionally larger systemic ``kp``, which is the coupling penalty the
    single-route persister model does not see.
    """
    deficit = bar.rate_per_day - kin.beta
    if deficit <= 0.0:
        return 0.0
    return deficit / reach.phi


def coupled_closure(
    route: EscapeRoute,
    *,
    kin: PersisterKinetics,
    reach: SanctuaryReach,
    kp: float,
    bar: GrowthBar,
    kp_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the coupled persister-in-sanctuary route from the composed arithmetic.

    OPEN unless the persister basis (``beta``) and sanctuary reach basis (``phi``) both
    meet the bar, a bar-meeting ``kp`` is supplied, AND the coupled cap
    ``beta + phi * kp`` beats the growth bar. Mirrors the single-route closure gates;
    it is strictly harder to satisfy than either alone.
    """
    cap = coupled_eradication_cap(kin, reach, kp)
    reach_kind = "trafficking effector" if reach.trafficking else f"penetration phi={reach.phi:.2f}"
    delivered_kp = reach.phi * kp

    open_reason: str | None = None
    if not kin.basis_meets_bar:
        open_reason = ("persister kinetics (beta, the dormancy wake rate) are not measured in dogs; "
                       f"the coupled cap beta+phi*kp caps eradication at {cap:.3f}/day on an "
                       "illustrative basis, so closure needs a measured beta")
    elif not reach.basis_meets_bar:
        open_reason = (f"sanctuary reach ({reach_kind}) is not measured in dogs; the persister-directed "
                       f"kill is throttled to phi*kp={delivered_kp:.3f}/day on an illustrative basis")
    elif kp_evidence is None or kp_evidence.is_open:
        open_reason = ("no bar-meeting persister-directed agent (kp) is in hand; cytotoxic dose cannot "
                       f"beat the dormancy ceiling beta={kin.beta:.3f}/day")
    elif cap <= bar.rate_per_day:
        open_reason = (f"the coupled cap beta+phi*kp={cap:.3f}/day does not beat the bar "
                       f"{bar.rate_per_day:.3f}/day (delivered persister kill phi*kp={delivered_kp:.3f}/day "
                       f"on top of dormancy beta={kin.beta:.3f}/day)")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    margin = cap - bar.rate_per_day
    derived = Claim(
        name=f"{route.tag}-coupled-persister-sanctuary-margin",
        statement=(
            f"Coupled L5xL6 model: dormancy beta={kin.beta:.3f}/day + delivered persister kill "
            f"phi*kp={delivered_kp:.3f}/day ({reach_kind}) -> eradication cap {cap:.3f}/day vs bar "
            f"{bar.rate_per_day:.3f}/day -> margin {margin:+.3f}/day."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:coupled-persister-sanctuary+{kp_evidence.provenance.source}",
            note="composes the persister dormancy ceiling with the sanctuary access shortfall; "
                 "strictly harder to close than either single route, and the bar does not depend "
                 "on the delivered kill (non-circular)",
        ),
        tags=kp_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"coupled persister-sanctuary kill clears the bar (margin {margin:+.3f}/day); "
                            "named sites remain",
                            derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"coupled persister-sanctuary kill clears the bar (margin {margin:+.3f}/day)",
                        derived)
