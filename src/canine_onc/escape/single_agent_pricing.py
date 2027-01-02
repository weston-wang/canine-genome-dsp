"""Four lymphoma routes are decided against ONE agent while the program prices nine.

Report 084 found this in L6: ``cns_kinetics.BACKBONE_KILL_SWEEP`` tops out at 0.270/day, which
is the best single agent (verdinexor), while the flux model sums the same designed program to
0.6653/day (0.7153/day as reports 084 and 085 computed it, before report 086 corrected
prednisolone to ``momp_dependent=True``). That looked like one module's bookkeeping error. It is not -- the same substitution
decides **four of the eight Monte-Carlo routes**, and in each the decision function evaluates a
single agent (or pins a second agent's contribution to zero) while the route's own ``mechanism``
text describes a combination.

Where it bites, and what the combination buys:

* **L3 (NF-kB bypass).** ``closes(gain)`` tests ``min_bypass_suppression(...) <= 0.90`` -- one
  allowance, for one suppressor. Suppression composes on RESIDUAL flux, so n independent
  suppressors give ``1 - (1-s)**n``. Two agents at that same granted 0.90 deliver **0.9900**,
  which clears the worst swept gain under both readings of ``primary_frac`` (0.9197 at the
  prevalence reading 0.581, **0.9500** at report 065's corrected clonal reading 1.0). Stated as
  a requirement rather than an allowance: the per-agent target falls from 0.9500 to **0.7764**.
  A second suppressor is already priced -- prednisolone, whose GR-mediated IkBa induction and
  p65 transrepression act at a node distinct from verdinexor's IkB nuclear retention.
* **L6 (sanctuary).** Priced in report 084; carried here only for the inventory.
* **L8 (niche / CAM-DR).** ``closes(adherent)`` prices ``hi = BACKBONE_KILL_SWEEP[1]``. Report
  069 already showed the compartment-resolved condition is ``pi <= 1 - bar*(1+G)/k``, which does
  **not involve the adherent fraction at all** -- so the governing parameter is protection DEPTH,
  not protected SHARE. Against the pinned ``pi = 0.99`` the single agent demands a **55.88%**
  reduction in protection depth to clear inside report 082's 408-day closing horizon; the nine
  priced arms (0.6653/day) demand **22.08%**, and 13.41% at ``momp_retention = 1.00``. No kill
  rate this program can reach clears ``pi = 0.99`` outright: that needs 9.90/day.
* **L10 (metabolic).** ``closes(plasticity)`` calls ``plasticity_floor``, which is *defined* at
  ``s = 0`` -- the compensatory co-inhibitor's effect pinned to zero -- while the route's own
  mechanism text says it closes "by covering two dependencies rather than one". Allowing the
  second agent to act, the whole swept plasticity range closes at
  ``s >= 1 - 0.848485/phi``, i.e. **0.142945** at the worst swept ``phi = 0.99``. CB-839 is
  already in the priced arm table.

**Ledger effect: none. All four stay PARTIAL, and for reasons the arithmetic does not touch.**

* L3's ``contingent_on`` is non-empty either way. A second suppressor does not remove the
  contingency; it adds a second one, because prednisolone's own fractional NF-kB suppression is
  as unmeasured in dogs as verdinexor's. What moves is the named experiment's target.
* L8's stated deficiency -- "the program contains no niche disruptor" -- is now wrong twice
  over (report 079's CXCR4 mobilisation, and integrin/VLA-4 blockade for the depth parameter).
  But ``pi = 0.99`` is itself a pinned worst case with no canine measurement, and the 408-day
  horizon carries report 082's retention requirement ``r >= 0.9724``.
* L10 is the one route where closing the arithmetic makes the conflict with measured canine data
  **worse**. PMID 32064697 measured L-asparaginase added to rabacfosadine -- exactly this
  program's backbone pairing -- as MPFS 63 d versus 108 d for rabacfosadine alone. A model that
  now closes the route more easily is a model disagreeing more loudly with the only canine
  clinical measurement the route has. That conflict is the result.

A correction this module records against its own first pass: CXCR4 mobilisation was the obvious
L8 combination and it is the wrong agent class. Mobilisation reduces the adherent FRACTION, and
report 069's compartment-resolved condition is independent of that fraction. Only agents acting
on protection DEPTH move L8's governing parameter.

Mathematical assumptions
------------------------
* Independent suppressors compose multiplicatively on residual flux (``1 - prod(1 - s_i)``).
  This is Bliss independence stated on a fraction rather than a rate, and it is optimistic for
  agents sharing a downstream node -- verdinexor and prednisolone converge on nuclear p65, so
  the true composition is weaker than the product.
* L8's clearance horizon uses the single-exponential time ``ln(N0)/(k_eff - bar)`` at
  ``N0 = 1e11`` presenting cells, the same closed form as ``horizon_attenuation``.
* The margin guard ``bar*(1+G)`` is applied where the route applies it, and not where it does
  not; L3 carries no guard, which is why its numbers are allowances and not rates.

Limitations
-----------
Every per-agent fractional suppression, protection depth and compensatory inhibition named here
is UNMEASURED in dogs. This module lowers thresholds for named experiments; it supplies no
measurement and promotes no route.
"""

from __future__ import annotations

import math

from canine_onc.escape.bypass_kinetics import BypassKinetics, min_bypass_suppression
from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY, state_kill_per_day
from canine_onc.escape.metabolic_dependency import MetabolicDependency

__all__ = [
    "L3_CLONAL_PRIMARY_FRACTION",
    "L3_GRANTED_SUPPRESSION",
    "L3_PREVALENCE_PRIMARY_FRACTION",
    "L8_PINNED_PROTECTION",
    "L8_UNREACHABLE_KILL_PER_DAY",
    "L10_COMPENSATORY_CONSTANT",
    "L10_MIN_COMPENSATORY_INHIBITION",
    "PRESENTING_CELLS",
    "SINGLE_AGENT_PRICED_ROUTES",
    "composed_suppression",
    "l3_per_agent_suppression",
    "l8_protection_ceiling",
    "l10_compensatory_requirement",
    "per_agent_suppression",
    "the_same_substitution_decides_four_routes",
    "what_the_combination_does_not_buy",
]

#: The routes whose decision function prices a single agent, with the quantity it substitutes.
SINGLE_AGENT_PRICED_ROUTES: dict[str, str] = {
    "L3": "one suppressor's allowance (0.90) stands in for the program's suppressor count",
    "L6": "BACKBONE_KILL_SWEEP tops at the best single agent (report 084)",
    "L8": "BACKBONE_KILL_SWEEP tops at the best single agent",
    "L10": "plasticity_floor is defined at s = 0, pinning the second agent's effect to zero",
}

#: The fractional suppression L3's decision function grants a single agent.
L3_GRANTED_SUPPRESSION: float = 0.90
#: ``primary_frac`` as L3 sets it -- a per-dog TRAF3 prevalence (PMID 39922874).
L3_PREVALENCE_PRIMARY_FRACTION: float = 0.581
#: ``primary_frac`` under report 065's correction: the flux share, which is clonal.
L3_CLONAL_PRIMARY_FRACTION: float = 1.0

#: The protection depth L8's sweep pins, as a worst case.
L8_PINNED_PROTECTION: float = 0.99
#: Systemic kill that would clear ``pi = 0.99`` outright -- far beyond anything priced.
L8_UNREACHABLE_KILL_PER_DAY: float = 9.90
#: Presenting burden used for clearance-time arithmetic, as in ``horizon_attenuation``.
PRESENTING_CELLS: float = 1e11

#: ``(1/(1+G) - (1 - p))/p`` at L10's assumed ``p = 0.60``; the sweep's exact threshold.
L10_COMPENSATORY_CONSTANT: float = 0.848485
#: Compensatory inhibition that closes L10's whole swept range (at ``phi = 0.99``).
L10_MIN_COMPENSATORY_INHIBITION: float = 0.142945


def composed_suppression(per_agent: float, agents: int) -> float:
    """Fractional suppression from ``agents`` independent suppressors, each at ``per_agent``.

    Suppression acts on residual flux, so the residuals multiply: ``1 - (1 - s)**n``.
    """
    if not 0.0 <= per_agent <= 1.0:
        raise ValueError("per-agent suppression must be a fraction in [0, 1]")
    if agents < 1:
        raise ValueError("there must be at least one suppressor")
    return 1.0 - (1.0 - per_agent) ** agents


def per_agent_suppression(target: float, agents: int) -> float:
    """Per-agent suppression needed for ``agents`` independent suppressors to reach ``target``."""
    if not 0.0 <= target < 1.0:
        raise ValueError("the target suppression must be a fraction in [0, 1)")
    if agents < 1:
        raise ValueError("there must be at least one suppressor")
    return 1.0 - (1.0 - target) ** (1.0 / agents)


def l3_per_agent_suppression(
    *,
    primary_fraction: float = L3_CLONAL_PRIMARY_FRACTION,
    comp_gain: float = 10.0,
    agents: int = 2,
    basis: object | None = None,
) -> dict:
    """What each of ``agents`` independent NF-kB suppressors must achieve at ``comp_gain``."""
    from canine_onc.escape.lymphoma_closure_program import _model_basis

    claim = basis if basis is not None else _model_basis("NF-kB bypass")
    kin = BypassKinetics(
        g0=LYMPHOMA_BAR_PER_DAY, primary_frac=primary_fraction, comp_gain=comp_gain,
        entry_threshold=0.5, basis=claim,
    )
    required = min_bypass_suppression(kin)
    delivered = composed_suppression(L3_GRANTED_SUPPRESSION, agents)
    return {
        "primary_fraction": primary_fraction,
        "comp_gain": comp_gain,
        "agents": agents,
        "single_agent_requirement": required,
        "per_agent_requirement": per_agent_suppression(required, agents),
        "delivered_at_the_granted_allowance": delivered,
        "clears": delivered >= required,
        "the_allowance_is_not_a_measurement": (
            "0.90 is what the route GRANTS one agent, not what any agent is measured to do in a "
            "dog. Two agents lower the per-agent target; neither target is measured."
        ),
    }


def l8_protection_ceiling(
    kill_per_day: float,
    *,
    horizon_days: float | None = None,
    margin_guard: float | None = None,
    presenting_cells: float = PRESENTING_CELLS,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> dict:
    """Greatest niche protection depth ``pi`` that ``kill_per_day`` clears.

    With no ``horizon_days`` this is the margin-guarded rate condition from report 069,
    ``pi <= 1 - bar*(1+G)/k``, which does not involve the adherent fraction. With a horizon it
    is the stricter condition that the shielded stratum actually reach one cell in that time:
    ``k*(1 - pi) >= bar + ln(N0)/T``.
    """
    if kill_per_day <= 0:
        raise ValueError("the kill rate must be positive")
    if horizon_days is not None and horizon_days <= 0:
        raise ValueError("the horizon must be a positive number of days")
    if horizon_days is None:
        from canine_onc.escape.lymphoma_closure_program import MARGIN_GUARD

        guard = MARGIN_GUARD if margin_guard is None else margin_guard
        required = bar_per_day * (1.0 + guard)
        condition = "margin-guarded rate (report 069)"
    else:
        required = bar_per_day + math.log(presenting_cells) / horizon_days
        condition = f"clearance to one cell within {horizon_days:.0f} days"
    ceiling = 1.0 - required / kill_per_day
    reachable = ceiling > 0.0
    return {
        "kill_per_day": kill_per_day,
        "condition": condition,
        "required_shielded_kill_per_day": required,
        "protection_ceiling": ceiling,
        "reachable": reachable,
        "blockade_against_pinned_protection": (
            None if not reachable else 1.0 - ceiling / L8_PINNED_PROTECTION
        ),
        "the_adherent_fraction_does_not_enter": (
            "report 069 resolved the strata: the shielded one clears iff k*(1 - pi) meets the "
            "requirement, a condition with no f in it. Agents that reduce the protected SHARE "
            "(CXCR4 mobilisation) do not move this; agents that reduce protection DEPTH do."
        ),
    }


def l10_compensatory_requirement(
    *,
    plasticity: float = 0.99,
    primary_fraction: float = 0.60,
    margin_guard: float | None = None,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
    basis: object | None = None,
) -> dict:
    """Compensatory inhibition ``s`` that closes L10 at ``plasticity``, with the guard applied."""
    from canine_onc.escape.lymphoma_closure_program import MARGIN_GUARD, _model_basis

    guard = MARGIN_GUARD if margin_guard is None else margin_guard
    claim = basis if basis is not None else _model_basis("metabolic dependency")
    if not 0.0 < plasticity <= 1.0:
        raise ValueError("plasticity must be a fraction in (0, 1]")
    dep = MetabolicDependency(
        g0=bar_per_day, primary_fraction=primary_fraction, plasticity=plasticity, basis=claim,
    )
    guarded = bar_per_day / (1.0 + guard)
    irreducible = bar_per_day * (1.0 - primary_fraction)
    comp = bar_per_day * primary_fraction * plasticity
    needed = max(0.0, 1.0 - (guarded - irreducible) / comp) if comp > 0 else 0.0
    achieved = irreducible + comp * (1.0 - needed)
    return {
        "plasticity": plasticity,
        "primary_fraction": primary_fraction,
        "floor_at_s_zero": dep.g0 * (1.0 - primary_fraction * (1.0 - plasticity)),
        "closes_at_s_zero": (
            dep.g0 * (1.0 - primary_fraction * (1.0 - plasticity)) < guarded
        ),
        "min_compensatory_inhibition": needed,
        "growth_at_that_inhibition_per_day": achieved,
        "guarded_target_per_day": guarded,
        "the_second_agent_is_already_priced": (
            "CB-839 sits in the priced arm table as 'L-asparaginase + CB-839' at 0.1200/day; "
            "the decision function evaluates plasticity_floor, which is defined at s = 0."
        ),
    }


def the_same_substitution_decides_four_routes(arms: tuple = ()) -> dict:
    """Inventory the four routes and what the designed program actually delivers."""
    from canine_onc.escape.cns_kinetics import BACKBONE_KILL_SWEEP

    naive = {
        "chemo_resistant": False, "antigen_negative": False, "quiescent": False,
        "adherent": False, "plastic": False,
    }
    single = BACKBONE_KILL_SWEEP[1]
    combination = (
        state_kill_per_day(arms, naive, in_cns=False, momp_retention=0.50) if arms else None
    )
    return {
        "routes": dict(SINGLE_AGENT_PRICED_ROUTES),
        "routes_affected": len(SINGLE_AGENT_PRICED_ROUTES),
        "monte_carlo_routes": 8,
        "single_agent_kill_per_day": single,
        "combination_kill_per_day": combination,
        "fold": None if combination is None else combination / single,
        "l3_per_agent_target_falls_to": l3_per_agent_suppression(agents=2)[
            "per_agent_requirement"
        ],
        "l10_compensatory_inhibition_that_closes_the_range": L10_MIN_COMPENSATORY_INHIBITION,
    }


def what_the_combination_does_not_buy() -> dict:
    """The reason each route stays PARTIAL once the arithmetic is corrected."""
    return {
        "L3": (
            "contingent_on is non-empty either way. A second suppressor swaps one unmeasured "
            "fractional suppression for two; the target falls from 0.9500 to 0.7764 and remains "
            "unmeasured in dogs."
        ),
        "L6": (
            "report 084: the barrier arithmetic is settled and the open site moved to the "
            "population evidence (n=2 censored case reports) and carrier deliverability."
        ),
        "L8": (
            "pi = 0.99 is a pinned worst case with no canine measurement, and the 408-day "
            "horizon that makes 20.47% sufficient carries report 082's retention requirement "
            "r >= 0.9724 across 58 weekly cycles."
        ),
        "L10": (
            "PMID 32064697 measured L-asparaginase added to rabacfosadine -- this program's own "
            "backbone pairing -- at MPFS 63 d versus 108 d for rabacfosadine alone. Closing the "
            "arithmetic widens the disagreement with the only canine clinical measurement this "
            "route has. The conflict is the result, not a detail to smooth over."
        ),
        "ledger_effect": (
            "none AT THE TIME: 3 CLOSED / 6 PARTIAL / 1 OPEN was unchanged by report "
            "085, which reported the defect without re-pricing any decider. Report 091 "
            "later acted on it and closed L3 by composing two NF-kB suppressors instead "
            "of allowing one, leaving 4 CLOSED / 5 PARTIAL / 1 OPEN"
        ),
    }
