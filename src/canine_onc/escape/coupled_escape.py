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

from dataclasses import dataclass

from canine_onc.escape.apoptotic_priming import ApoptoticPriming
from canine_onc.escape.bypass_kinetics import BypassKinetics, min_bypass_suppression
from canine_onc.escape.efflux_kinetics import EffluxKinetics, intracellular_fraction
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.immune_dynamics import ImmuneControl
from canine_onc.escape.margin import GrowthBar
from canine_onc.escape.niche_protection import NicheProtection
from canine_onc.escape.persister import PersisterKinetics
from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure
from canine_onc.escape.sanctuary import SanctuaryReach

__all__ = [
    "ImmuneSubclone",
    "PersisterSubclone",
    "achievable_bypass_suppression",
    "cam_dr_buffer",
    "clonal_immune_closure",
    "clonal_persister_cap",
    "clonal_persister_closure",
    "coupled_closure",
    "coupled_efflux_bypass_closure",
    "coupled_eradication_cap",
    "coupled_immune_sanctuary_kill",
    "coupled_niche_apoptosis_closure",
    "immune_sanctuary_closure",
    "min_efflux_inhibition_for_bypass",
    "min_neutralisation_in_niche",
    "min_sanctuary_checkpoint_relief",
    "min_sanctuary_persister_kill",
    # triple persister-sanctuary-clonal model (L5 x L6 x L7; never odds)
    "sanctuary_clonal_persister_cap",
    "triple_persister_sanctuary_clonal_closure",
    "uncovered_antigen_subclones",
    "uncovered_persister_subclones",
    "uncovered_sanctuary_persister_subclones",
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


# ---------------------------------------------------------------------------
# Coupled persister x clonal-heterogeneity (L5 x L7)
# ---------------------------------------------------------------------------
# The clonal model (clonal_coverage) asks every subclone's *proliferating* net rate to
# decline past the bar, ignoring dormancy; the persister model asks the dormancy cap to
# beat the bar for *one* population, ignoring heterogeneity. Put them together: each
# subclone has its own persister compartment, so its best achievable eradication rate is
# its own cap (beta_i + kp_i, tau=0). The mixture is dominated by the subclone with the
# SMALLEST cap, so coverage requires EVERY subclone's dormancy cap to beat the bar. The
# worst-capped subclone -- the hidden escape -- need NOT be the worst-proliferating one:
# a subclone that a cytotoxic clears fast can still carry a deeply dormant pool (small
# beta, no persister agent) that neither single-route model flags.


@dataclass(frozen=True)
class PersisterSubclone:
    """One subclone carrying its own persister compartment, with provenance.

    ``fraction`` in [0, 1]; ``beta`` the subclone's dormancy wake rate and ``kp`` the
    persister-directed kill delivered to it (both per day, non-negative). ``cap`` is its
    eradication ceiling ``beta + kp`` (tau=0 worst case): no cytotoxic dose drives this
    subclone's decline faster. ``basis`` is the evidence for its rates; an illustrative/
    ASSUMED basis cannot license a closure.
    """

    name: str
    fraction: float
    beta: float
    kp: float
    basis: Claim

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("subclone name must be non-empty")
        if not (0.0 <= self.fraction <= 1.0):
            raise ValueError("subclone fraction must lie in [0, 1]")
        if self.beta < 0 or self.kp < 0:
            raise ValueError("beta and kp must be non-negative per-day rates")

    @property
    def cap(self) -> float:
        """Eradication ceiling for this subclone: ``beta + kp`` (per day)."""
        return self.beta + self.kp

    @property
    def basis_meets_bar(self) -> bool:
        return not self.basis.is_open


def clonal_persister_cap(subclones: tuple[PersisterSubclone, ...]) -> float:
    """Population eradication cap of a heterogeneous, partly-dormant tumour (per day).

    The minimum over subclones of ``beta_i + kp_i``: the least-eradicable dormant
    subclone sets the long-run decline, exactly as the clonal model's worst subclone
    sets the proliferating rate -- but here the worst is the smallest *dormancy cap*.
    """
    if not subclones:
        raise ValueError("need at least one subclone")
    return min(sc.cap for sc in subclones)


def uncovered_persister_subclones(
    subclones: tuple[PersisterSubclone, ...], bar: GrowthBar
) -> tuple[str, ...]:
    """Names of subclones whose dormancy cap does not clear the bar (``cap <= bar``)."""
    return tuple(sc.name for sc in subclones if sc.cap <= bar.rate_per_day)


def clonal_persister_closure(
    route: EscapeRoute,
    *,
    subclones: tuple[PersisterSubclone, ...],
    bar: GrowthBar,
    kp_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the coupled clonal-persister route (L5 x L7) as a conjunction over subclones.

    Never odds (invariant 7): the decision is boolean over named subclones. OPEN unless
    every subclone's basis is bar-meeting, a bar-meeting ``kp`` is in hand, AND every
    subclone's dormancy cap beats the bar; the uncovered subclones are reported by name.
    Strictly harder than either the clonal or the persister gate alone.
    """
    if not subclones:
        raise ValueError("need at least one subclone")
    pop_cap = clonal_persister_cap(subclones)
    uncovered = uncovered_persister_subclones(subclones, bar)

    open_reason: str | None = None
    if any(not sc.basis_meets_bar for sc in subclones):
        illustrative = tuple(sc.name for sc in subclones if not sc.basis_meets_bar)
        open_reason = (f"subclone rates are not measured in dogs ({', '.join(illustrative)}); the "
                       f"coupled cap min_i(beta_i+kp_i)={pop_cap:.3f}/day rests on an illustrative basis")
    elif kp_evidence is None or kp_evidence.is_open:
        open_reason = ("no bar-meeting persister-directed agent (kp) is in hand; a cytotoxic cannot "
                       "beat any subclone's dormancy ceiling")
    elif uncovered:
        open_reason = (f"dormant subclones not cleared past the bar {bar.rate_per_day:.3f}/day: "
                       f"{', '.join(uncovered)} (worst cap {pop_cap:.3f}/day)")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    margin = pop_cap - bar.rate_per_day
    derived = Claim(
        name=f"{route.tag}-coupled-clonal-persister-margin",
        statement=(
            f"Coupled L5xL7 model: every subclone's dormancy cap beta_i+kp_i clears the bar; "
            f"worst cap {pop_cap:.3f}/day vs bar {bar.rate_per_day:.3f}/day -> margin {margin:+.3f}/day "
            f"over {len(subclones)} named subclones."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:coupled-clonal-persister+{kp_evidence.provenance.source}",
            note="boolean conjunction over named subclones (never odds); the worst-capped subclone "
                 "need not be the worst-proliferating one, which single-route models miss",
        ),
        tags=kp_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"every subclone's dormancy cap clears the bar (margin {margin:+.3f}/day); "
                            "named sites remain",
                            derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"every subclone's dormancy cap clears the bar (margin {margin:+.3f}/day)",
                        derived)


# ---------------------------------------------------------------------------
# Coupled sanctuary x immune privilege (L6 x L9)
# ---------------------------------------------------------------------------
# The sanctuary model's one structural escape from penetration limits is a *trafficking*
# effector (phi=1 by construction) -- but the effector that traffics is an immune cell,
# so its kill in the compartment is governed by the immune model's saturating ceiling,
# which the local microenvironment can suppress. Compose them: the delivered immune kill
# in the sanctuary is phi * kmax*(1+relief). The sanctuary advantage (phi->1) and the
# immune suppression (small kmax) trade off -- phi=1 is worthless if the compartment is
# immune-privileged, and a high local kmax is worthless if a non-trafficking agent cannot
# reach it. Neither single-route model sees the trade: the sanctuary model treats the
# kill as a fixed input, the immune model assumes full access.


def coupled_immune_sanctuary_kill(
    ctrl: ImmuneControl, reach: SanctuaryReach, relief: float = 0.0
) -> float:
    """Immune kill actually delivered to the sanctuary: ``phi * kmax*(1+relief)`` (per day).

    A trafficking effector has ``phi=1`` and delivers the full (possibly suppressed) local
    ceiling; a penetration-limited immune agent is throttled by ``phi`` on top of any
    microenvironmental suppression already baked into ``kmax``.
    """
    if relief < 0:
        raise ValueError("relief cannot be negative")
    return reach.phi * ctrl.kmax * (1.0 + relief)


def min_sanctuary_checkpoint_relief(
    ctrl: ImmuneControl, reach: SanctuaryReach, bar: GrowthBar
) -> float:
    """Smallest checkpoint relief ``r`` that closes the coupled sanctuary-immune route.

    Decision boundary for L6 x L9: the delivered immune kill must beat regrowth by the
    bar, ``phi*kmax*(1+r) >= g + bar``, so ``r_min = max(0, (g+bar)/(phi*kmax) - 1)``.
    This is the immune boundary inflated by ``1/phi``: a penetration-limited sanctuary
    demands proportionally more checkpoint relief, and ``inf`` when ``phi*kmax = 0``
    (no immune kill can be delivered, whatever the relief). Shows the trade explicitly --
    the ``phi=1`` trafficking advantage only helps when the local ceiling ``kmax`` is not
    suppressed to near zero.
    """
    denom = reach.phi * ctrl.kmax
    if denom <= 0.0:
        return float("inf")
    return max(0.0, (ctrl.g + bar.rate_per_day) / denom - 1.0)


def immune_sanctuary_closure(
    route: EscapeRoute,
    ctrl: ImmuneControl,
    *,
    reach: SanctuaryReach,
    relief: float,
    bar: GrowthBar,
    relief_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the coupled sanctuary-immune route from the composed arithmetic.

    OPEN unless the immune-kinetics basis (``kmax``) and sanctuary reach basis (``phi``)
    both meet the bar, a bar-meeting checkpoint-relief is supplied, AND the delivered
    immune kill ``phi*kmax*(1+relief)`` beats regrowth by the bar. Strictly harder than
    either the sanctuary or the immune gate alone.
    """
    delivered = coupled_immune_sanctuary_kill(ctrl, reach, relief)
    required = ctrl.g + bar.rate_per_day
    reach_kind = "trafficking effector" if reach.trafficking else f"penetration phi={reach.phi:.2f}"

    open_reason: str | None = None
    if not ctrl.basis_meets_bar:
        open_reason = ("immune kinetics (the local kill ceiling kmax) are not measured in dogs; the "
                       f"delivered sanctuary immune kill {delivered:.3f}/day rests on an illustrative basis")
    elif not reach.basis_meets_bar:
        open_reason = (f"sanctuary reach ({reach_kind}) is not measured in dogs; a trafficking immune "
                       "effector must be shown to reach and function in the compartment")
    elif relief_evidence is None or relief_evidence.is_open:
        open_reason = "no bar-meeting checkpoint-relief evidence; the local immune ceiling is unlifted"
    elif delivered < required:
        open_reason = (f"delivered sanctuary immune kill {delivered:.3f}/day ({reach_kind}) is short of "
                       f"regrowth+bar {required:.3f}/day: phi={reach.phi:.2f} and kmax={ctrl.kmax:.3f} "
                       "trade off (sanctuary access vs local immune suppression)")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    margin = delivered - required
    derived = Claim(
        name=f"{route.tag}-coupled-sanctuary-immune-margin",
        statement=(
            f"Coupled L6xL9 model: {reach_kind} delivers immune kill phi*kmax*(1+r)={delivered:.3f}/day "
            f"vs regrowth+bar {required:.3f}/day -> margin {margin:+.3f}/day."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:coupled-sanctuary-immune+{relief_evidence.provenance.source}",
            note="composes the sanctuary access fraction with the saturating immune ceiling; the "
                 "phi=1 trafficking advantage and local immune suppression trade off, which neither "
                 "single-route model sees",
        ),
        tags=relief_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"coupled sanctuary-immune kill clears the bar (margin {margin:+.3f}/day); "
                            "named sites remain",
                            derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"coupled sanctuary-immune kill clears the bar (margin {margin:+.3f}/day)",
                        derived)


# ---------------------------------------------------------------------------
# Coupled efflux x bypass (L1 x L3)
# ---------------------------------------------------------------------------
# The bypass model closes L3 by suppressing the compensatory node to a fraction
# s >= s_min with a bypass inhibitor. But if that inhibitor is itself an ABCB1/P-gp
# substrate, the efflux pump (L1) throttles its intracellular level, so the *achievable*
# suppression is capped at the efflux model's intracellular fraction phi(q) at
# efflux-inhibition q. Compose them: closing the coupled route needs phi(q) >= s_min,
# i.e. the pump must be inhibited enough that the bypass inhibitor reaches the cell at a
# level sufficient to suppress the compensatory node. Neither single-route model sees
# this: the bypass model assumes the inhibitor is fully present, the efflux model only
# tracks the primary cytotoxic. High MDR (rho*P) forces near-complete efflux block before
# the bypass inhibitor can work at all -- the two resistance routes compound.


def achievable_bypass_suppression(efflux: EffluxKinetics, q: float) -> float:
    """Max bypass-node suppression an efflux-substrate inhibitor can reach at
    efflux-inhibition ``q``: the intracellular fraction ``phi(q) = C_in/C_out`` the pump
    permits (target engagement scales with intracellular drug). ``q=1`` (full block)
    gives 1.0; a strong pump at ``q=0`` gives a small fraction.
    """
    return intracellular_fraction(efflux, q)


def min_efflux_inhibition_for_bypass(efflux: EffluxKinetics, bypass: BypassKinetics) -> float:
    """Smallest efflux-inhibition ``q`` so an efflux-substrate bypass inhibitor reaches the
    suppression the bypass route needs (``phi(q) >= s_min``).

    Solving ``1/(1+rho*P*(1-q)) = s_min`` gives ``q_min = 1 - (1/s_min - 1)/(rho*P)``
    (clamped to 0). Returns 0 when no bypass suppression is needed (``s_min = 0``) or there
    is no pump. The boundary rises toward 1 as the pump ``rho*P`` grows: a strongly
    MDR+ tumour must be nearly fully efflux-blocked before the bypass inhibitor engages.
    """
    s_min = min_bypass_suppression(bypass)
    if s_min <= 0.0:
        return 0.0
    rho_p = efflux.efflux_ratio * efflux.pump_level
    if rho_p <= 0.0:
        return 0.0
    return max(0.0, 1.0 - (1.0 / s_min - 1.0) / rho_p)


def coupled_efflux_bypass_closure(
    route: EscapeRoute,
    *,
    efflux: EffluxKinetics,
    bypass: BypassKinetics,
    q: float,
    combination_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the coupled efflux-bypass route: a bypass inhibitor that is an efflux substrate.

    OPEN unless the efflux-kinetics basis (``phi``), the bypass-kinetics basis
    (``s_min``) and a bar-meeting combination evidence are all present, AND the achievable
    suppression ``phi(q)`` reaches the required ``s_min`` (so the compensatory node is
    arrested despite efflux). Strictly harder than either single-route gate.
    """
    s_min = min_bypass_suppression(bypass)
    achievable = achievable_bypass_suppression(efflux, q)

    open_reason: str | None = None
    if not efflux.basis_meets_bar:
        open_reason = ("efflux kinetics (pump level / ratio) are not measured in dogs; the achievable "
                       f"bypass suppression phi(q)={achievable:.2f} rests on an illustrative basis")
    elif not bypass.basis_meets_bar:
        open_reason = (f"bypass kinetics (compensatory gain) are not measured in dogs; the required "
                       f"suppression s_min={s_min:.2f} rests on an illustrative basis")
    elif combination_evidence is None or combination_evidence.is_open:
        open_reason = "no bar-meeting efflux-inhibitor + bypass-inhibitor combination is in hand"
    elif achievable < s_min:
        open_reason = (f"efflux throttles the bypass inhibitor: achievable suppression phi(q)="
                       f"{achievable:.2f} is below the required s_min={s_min:.2f}; the pump must be "
                       "inhibited further before the bypass node can be suppressed")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    margin = achievable - s_min
    derived = Claim(
        name=f"{route.tag}-coupled-efflux-bypass-margin",
        statement=(
            f"Coupled L1xL3 model: at efflux-inhibition q={q:.2f} the efflux-substrate bypass "
            f"inhibitor reaches suppression phi(q)={achievable:.2f} vs required s_min={s_min:.2f} "
            f"-> margin {margin:+.2f}; the compensatory node is arrested despite the pump."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:coupled-efflux-bypass+{combination_evidence.provenance.source}",
            note="composes the efflux intracellular fraction with the bypass suppression requirement; "
                 "high MDR forces near-complete efflux block before the bypass inhibitor engages, "
                 "which neither single-route model sees",
        ),
        tags=combination_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"bypass node arrested despite efflux (margin {margin:+.2f}); named sites remain",
                            derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"bypass node arrested despite efflux (margin {margin:+.2f})",
                        derived)


# ---------------------------------------------------------------------------
# Coupled niche x apoptosis: cell-adhesion-mediated drug resistance (L8 x L4)
# ---------------------------------------------------------------------------
# The apoptosis model closes L4 when the delivered BH3-mimetic neutralisation x breaches
# the anti-apoptotic buffer. But stromal contact (L8) is not merely a kill shield -- it
# *raises* the anti-apoptotic reserve (CAM-DR: adhesion up-regulates BCL-2/BCL-xL/MCL-1).
# Compose them: the adherent subpopulation's effective buffer is buffer*(1 + pi*(1-d)),
# so a BH3-mimetic calibrated in suspension underestimates what adherent cells need, and
# the population is covered only if even the adherent (worst) cells are breached. A niche
# disruptor (d->1) collapses the amplification back to the suspension buffer.


def cam_dr_buffer(niche: NicheProtection, priming: ApoptoticPriming, disruption: float) -> float:
    """Anti-apoptotic buffer of the adherent subpopulation under CAM-DR.

    ``buffer * (1 + pi*(1 - d))``: stromal protection ``pi`` raises the BH3-mimetic
    neutralisation needed to breach MOMP; a niche disruptor ``d`` in [0,1] relaxes it back
    toward the suspension buffer (``d=1`` -> buffer).
    """
    if not (0.0 <= disruption <= 1.0):
        raise ValueError("disruption d must lie in [0, 1]")
    return priming.buffer * (1.0 + niche.protection * (1.0 - disruption))


def min_neutralisation_in_niche(
    niche: NicheProtection, priming: ApoptoticPriming, x_available: float, disruption: float
) -> float:
    """Additional BH3-mimetic neutralisation needed to breach the adherent (CAM-DR) buffer,
    given what is delivered: ``max(0, cam_dr_buffer - x_available)``. Larger than the
    suspension requirement by exactly the niche amplification ``buffer*pi*(1-d)``.
    """
    if x_available < 0:
        raise ValueError("x_available must be non-negative")
    return max(0.0, cam_dr_buffer(niche, priming, disruption) - x_available)


def coupled_niche_apoptosis_closure(
    route: EscapeRoute,
    *,
    niche: NicheProtection,
    priming: ApoptoticPriming,
    neutralisation: float,
    x_max: float,
    disruption: float = 0.0,
    evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the coupled niche-apoptosis (CAM-DR) route from the composed arithmetic.

    OPEN unless both kinetic bases are bar-meeting, a bar-meeting agent evidence is in
    hand, AND the tolerable delivered neutralisation breaches the *adherent* buffer
    ``buffer*(1 + pi*(1-d))`` (not the suspension buffer). Strictly harder than the
    suspension apoptosis gate: the niche raises the bar it must clear.
    """
    required = cam_dr_buffer(niche, priming, disruption)
    delivered = min(neutralisation, x_max)

    open_reason: str | None = None
    if not niche.basis_meets_bar:
        open_reason = ("niche protection (pi) is not measured in dogs; the CAM-DR buffer "
                       f"{required:.3f} rests on an illustrative basis")
    elif not priming.basis_meets_bar:
        open_reason = (f"apoptotic priming (buffer) is not measured in dogs; the adherent buffer "
                       f"{required:.3f} rests on an illustrative basis")
    elif evidence is None or evidence.is_open:
        open_reason = "no bar-meeting BH3-mimetic (+/- niche disruptor) combination is in hand"
    elif delivered <= required:
        open_reason = (f"tolerable neutralisation {delivered:.3f} does not breach the adherent CAM-DR "
                       f"buffer {required:.3f} (suspension buffer {priming.buffer:.3f} amplified by "
                       f"pi={niche.protection:.2f} at disruption d={disruption:.2f})")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    margin = delivered - required
    derived = Claim(
        name=f"{route.tag}-coupled-niche-apoptosis-margin",
        statement=(
            f"Coupled L8xL4 (CAM-DR) model: tolerable neutralisation {delivered:.3f} breaches the "
            f"adherent buffer {required:.3f} = suspension {priming.buffer:.3f} x (1+pi*(1-d)) at "
            f"pi={niche.protection:.2f}, d={disruption:.2f} -> margin {margin:+.3f}."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:coupled-niche-apoptosis+{evidence.provenance.source}",
            note="adhesion raises the anti-apoptotic reserve (CAM-DR); a BH3-mimetic calibrated in "
                 "suspension underestimates the adherent requirement, which neither single-route model sees",
        ),
        tags=evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"adherent CAM-DR buffer breached (margin {margin:+.3f}); named sites remain",
                            derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"adherent CAM-DR buffer breached (margin {margin:+.3f})",
                        derived)


# ---------------------------------------------------------------------------
# Coupled immune x clonal heterogeneity: antigen-loss escape (L9 x L7)
# ---------------------------------------------------------------------------
# The immune model lifts the kill ceiling kmax with checkpoint relief; the clonal model
# asks every subclone to decline. Compose them per subclone: immune kill is antigen-
# dependent, so an antigen-negative subclone has kmax_i = 0 and is INVISIBLE to the
# effector -- no amount of checkpoint relief raises a zero ceiling. Coverage requires
# every subclone's relieved ceiling kmax_i*(1+relief) to beat regrowth+bar; the worst
# subclone is the antigen-loss variant, which the immune model (one antigen-positive
# population) and the clonal model (no immune mechanism) each miss.


@dataclass(frozen=True)
class ImmuneSubclone:
    """One subclone with its own antigen-dependent immune-kill ceiling, with provenance.

    ``fraction`` in [0, 1]; ``kmax`` the saturating immune kill on THIS subclone (per day) --
    ``0`` for an antigen-loss variant the effector cannot see. ``basis`` is the evidence for
    the rates; an illustrative/ASSUMED basis cannot license a closure.
    """

    name: str
    fraction: float
    kmax: float
    basis: Claim

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("subclone name must be non-empty")
        if not (0.0 <= self.fraction <= 1.0):
            raise ValueError("subclone fraction must lie in [0, 1]")
        if self.kmax < 0:
            raise ValueError("kmax must be non-negative")

    @property
    def basis_meets_bar(self) -> bool:
        return not self.basis.is_open


def uncovered_antigen_subclones(
    subclones: tuple[ImmuneSubclone, ...], g: float, relief: float, bar: GrowthBar
) -> tuple[str, ...]:
    """Names of subclones whose relieved immune kill ``kmax_i*(1+relief)`` fails to beat
    regrowth by the bar (``< g + bar``). Antigen-loss variants (``kmax=0``) are always here.
    """
    if relief < 0:
        raise ValueError("relief cannot be negative")
    need = g + bar.rate_per_day
    return tuple(sc.name for sc in subclones if sc.kmax * (1.0 + relief) < need)


def clonal_immune_closure(
    route: EscapeRoute,
    *,
    subclones: tuple[ImmuneSubclone, ...],
    g: float,
    relief: float,
    bar: GrowthBar,
    relief_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the coupled immune-clonal (antigen-loss) route as a conjunction over subclones.

    Never odds (invariant 7). OPEN unless every subclone basis is bar-meeting, a
    bar-meeting checkpoint-relief is in hand, AND every subclone's relieved immune kill
    beats regrowth+bar. An antigen-loss subclone (kmax=0) keeps it OPEN at any relief --
    the escape neither single-route model sees.
    """
    if not subclones:
        raise ValueError("need at least one subclone")
    if g <= 0:
        raise ValueError("g (regrowth rate) must be positive")
    uncovered = uncovered_antigen_subclones(subclones, g, relief, bar)
    antigen_loss = tuple(sc.name for sc in subclones if sc.kmax == 0.0)

    open_reason: str | None = None
    if any(not sc.basis_meets_bar for sc in subclones):
        illustrative = tuple(sc.name for sc in subclones if not sc.basis_meets_bar)
        open_reason = f"subclone immune kinetics not measured in dogs ({', '.join(illustrative)})"
    elif relief_evidence is None or relief_evidence.is_open:
        open_reason = "no bar-meeting checkpoint-relief evidence; the immune ceilings are unlifted"
    elif uncovered:
        tail = f" (antigen-loss: {', '.join(antigen_loss)})" if antigen_loss else ""
        open_reason = (f"subclones not controlled past regrowth+bar {g + bar.rate_per_day:.3f}/day: "
                       f"{', '.join(uncovered)}{tail}")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    worst = min(sc.kmax * (1.0 + relief) for sc in subclones)
    margin = worst - (g + bar.rate_per_day)
    derived = Claim(
        name=f"{route.tag}-coupled-immune-clonal-margin",
        statement=(
            f"Coupled L9xL7 model: every subclone's relieved immune kill clears regrowth+bar; "
            f"worst {worst:.3f}/day vs {g + bar.rate_per_day:.3f}/day -> margin {margin:+.3f}/day "
            f"over {len(subclones)} named subclones (all antigen-positive)."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:coupled-immune-clonal+{relief_evidence.provenance.source}",
            note="boolean conjunction over named subclones (never odds); an antigen-loss subclone "
                 "(kmax=0) is invisible to the effector and no checkpoint relief helps, which the "
                 "single-route immune and clonal models each miss",
        ),
        tags=relief_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"every subclone immune-controlled (margin {margin:+.3f}/day); named sites remain",
                            derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"every subclone immune-controlled (margin {margin:+.3f}/day)",
                        derived)


# ---------------------------------------------------------------------------
# Triple: persister x sanctuary x clonal heterogeneity (L5 x L6 x L7)
# ---------------------------------------------------------------------------
# The apex of the composition layer, and the only three-way coupling with a distinct,
# clinically real mechanism the pairs miss: subclonal minimal residual disease seeded in
# a pharmacological sanctuary (CNS, marrow niche). Each subclone carries its own dormant
# persister compartment (L5 beta_i), its own persister-directed kill (kp_i), and that kill
# is throttled to the sanctuary-delivered fraction phi (L6). Coverage is a conjunction over
# subclones (L7). So each subclone's achievable eradication cap is beta_i + phi*kp_i, and
# the population is dominated by the SMALLEST such cap:
#
#     population cap = min_i (beta_i + phi * kp_i)      closure needs it to beat the bar
#
# This is strictly harder than every constituent pair: vs L5xL6 (one population) the min
# over subclones can only lower the cap; vs L5xL7 (full delivery) phi<=1 throttles each
# kp_i; vs L6xL7 it adds the dormancy floor beta_i. The degenerate limits recover the
# pairs exactly: phi=1 -> L5xL7, a single subclone -> L5xL6.


def sanctuary_clonal_persister_cap(
    subclones: tuple[PersisterSubclone, ...], reach: SanctuaryReach
) -> float:
    """Population eradication cap of heterogeneous, partly-dormant MRD in a sanctuary
    (per day): ``min_i(beta_i + phi * kp_i)``. The least-eradicable dormant subclone, with
    its persister-directed kill throttled by the sanctuary-delivered fraction ``phi``, sets
    the long-run decline. Never exceeds the full-delivery clonal-persister cap (``phi<=1``).
    """
    if not subclones:
        raise ValueError("need at least one subclone")
    return min(sc.beta + reach.phi * sc.kp for sc in subclones)


def uncovered_sanctuary_persister_subclones(
    subclones: tuple[PersisterSubclone, ...], reach: SanctuaryReach, bar: GrowthBar
) -> tuple[str, ...]:
    """Names of subclones whose sanctuary-throttled dormancy cap ``beta_i + phi*kp_i`` does
    not clear the bar. A subclone covered at full delivery can reappear here once the
    sanctuary throttles its persister agent -- the escape the pairs do not jointly see.
    """
    return tuple(
        sc.name for sc in subclones if sc.beta + reach.phi * sc.kp <= bar.rate_per_day
    )


def triple_persister_sanctuary_clonal_closure(
    route: EscapeRoute,
    *,
    subclones: tuple[PersisterSubclone, ...],
    reach: SanctuaryReach,
    bar: GrowthBar,
    kp_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the triple L5xL6xL7 route (subclonal persister MRD in a sanctuary).

    Never odds (invariant 7): a boolean conjunction over named subclones. OPEN unless every
    subclone basis is bar-meeting, the sanctuary reach basis is bar-meeting, a bar-meeting
    persister-directed ``kp`` is in hand, AND every subclone's sanctuary-throttled dormancy
    cap ``beta_i + phi*kp_i`` beats the bar. Strictly harder than every constituent pair;
    the uncovered subclones (which full delivery would have hidden) are reported by name.
    """
    if not subclones:
        raise ValueError("need at least one subclone")
    pop_cap = sanctuary_clonal_persister_cap(subclones, reach)
    uncovered = uncovered_sanctuary_persister_subclones(subclones, reach, bar)
    reach_kind = "trafficking effector" if reach.trafficking else f"penetration phi={reach.phi:.2f}"

    open_reason: str | None = None
    if any(not sc.basis_meets_bar for sc in subclones):
        illustrative = tuple(sc.name for sc in subclones if not sc.basis_meets_bar)
        open_reason = (f"subclone rates are not measured in dogs ({', '.join(illustrative)}); the "
                       f"triple cap min_i(beta_i+phi*kp_i)={pop_cap:.3f}/day rests on an illustrative basis")
    elif not reach.basis_meets_bar:
        open_reason = (f"sanctuary reach ({reach_kind}) is not measured in dogs; each subclone's "
                       f"persister kill is throttled to phi*kp_i on an illustrative basis")
    elif kp_evidence is None or kp_evidence.is_open:
        open_reason = ("no bar-meeting persister-directed agent (kp) is in hand; a cytotoxic cannot "
                       "beat any subclone's dormancy ceiling in the sanctuary")
    elif uncovered:
        open_reason = (f"subclones not cleared past the bar {bar.rate_per_day:.3f}/day once the "
                       f"sanctuary throttles their persister agent: {', '.join(uncovered)} "
                       f"(worst cap {pop_cap:.3f}/day at {reach_kind})")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    margin = pop_cap - bar.rate_per_day
    derived = Claim(
        name=f"{route.tag}-triple-persister-sanctuary-clonal-margin",
        statement=(
            f"Triple L5xL6xL7 model: every subclone's sanctuary-throttled dormancy cap "
            f"beta_i+phi*kp_i clears the bar; worst {pop_cap:.3f}/day vs {bar.rate_per_day:.3f}/day "
            f"-> margin {margin:+.3f}/day over {len(subclones)} named subclones at {reach_kind}."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:triple-persister-sanctuary-clonal+{kp_evidence.provenance.source}",
            note="boolean conjunction over named subclones (never odds); composes dormancy, "
                 "sanctuary penetration and heterogeneity at once -- strictly harder than any pair, "
                 "and the uncovered subclone that full delivery would hide is the escape the pairs miss",
        ),
        tags=kp_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"every subclone's sanctuary-throttled cap clears the bar "
                            f"(margin {margin:+.3f}/day); named sites remain",
                            derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"every subclone's sanctuary-throttled cap clears the bar (margin {margin:+.3f}/day)",
                        derived)
