"""Re-pricing the six PARTIAL lymphoma routes against the program, not against one agent.

Reports 085 and 089 established that six of the eight Monte-Carlo routes judge their
closure condition against a **single agent** while the program prices nine. Both reports
stopped at the finding and declined to move a recorded status, on the grounds that
re-pricing a decider belongs in a reported finding rather than a silent edit. The finding
is now reported five times over, so this module does the re-pricing and
``lymphoma_closure_program`` consumes it.

The re-pricing is **not** simply "use the bigger number". Report 090 showed that the
nine-arm rate usually quoted, 0.6653/day, is a *mean-field* rate: it evaluates the kill at
the population-average apoptotic competence, and survival is convex in the kill rate. Taken
conservatively -- at the deficient end of MOMP competence, which is the end a
conjunction-over-population verdict must survive -- the nine-arm combination delivers

    0.273496/day,  against verdinexor's 0.270000/day alone,

because **six of the nine arms are MOMP-dependent**. So for any route whose condition is
"deliver a larger kill rate", the combination buys 1.3%, not 146%. That single number
decides which of the six move and which do not, and it splits them along a mechanistically
coherent line rather than a convenient one:

**Moves to CLOSED -- L3 only** (NF-kB bypass). Its condition is on *fractional
suppression*, not on a rate, so the MOMP correction does not touch it, and two named
mechanistically independent suppressors compose as ``1 - (1-s1)(1-s2) = 0.99`` against the
worst swept requirement of 0.9500. The sweep's *range* is untouched: what changed is the
allowance, from one agent's 0.90 to the program's composed 0.99. That is the legitimate
form of this correction -- matching the allowance to the program, not the range to the
answer.

**L5 was re-priced and deliberately NOT promoted**, and this is the load-bearing negative
result of the exercise. On the arithmetic it looked like a clean closure: ADCC and CDC do
not require division, so the two antibody/effector arms deliver 0.2400/day to a quiescent
cell against a 0.0284/day requirement -- **8.46x**, with no swept parameter and no MOMP
dependence, meaning the route closes for any delivered effector function above **11.8%** of
the priced rate. Promoting it required one of two moves and both are refused:

1. Setting ``RouteDecision(..., sweep_is_closure_test=False)`` to disarm the sweep/status
   guard. ``RouteDecision.__post_init__`` raised on the attempt. Report 066 audited that
   flag and listed it under *"Accepted (known holes, documented not closed)"* -- it is
   declarative, written by the author. Using it here would be walking through a hole this
   repository's own audit named, which is the sub-bar closure invariant 7 structurally
   refuses.
2. Replacing the sweep with one over delivered effector function. There is no bracket for
   that quantity anywhere in the repository, and a sweep over [0, 1] fails at its lower
   endpoint by construction -- the trap report 067 found in L10 and report 085 found in
   four more routes. Choosing a range that produces closure is the defect, not the fix.

So L5's position improves substantially and its status does not move. The open site is no
longer "the route rests on one arm whose quiescent retention is transferred"; it is "no
bracket exists for delivered antibody effector function, and the route closes above 11.8% of
the priced rate".

**Stays PARTIAL** -- conditions that need a larger kill rate, which report 090 shows the
combination cannot supply to a MOMP-deficient population:

* **L5** (persister/dormancy): on the sweep that remains its closure test, per above.
* **L6** (CNS sanctuary): required penetration falls only 0.3333 -> 0.3291.
* **L7** (clonal heterogeneity): required retained sensitivity is ``bar/k`` = 0.3291 at the
  deficient end, *above* the ledger's assumed mean of 0.30 -- so L7 is **worse** than report
  089's mean-field 0.1353 suggested, and 089's 2.22x was a mean-field artefact. Recorded
  here as a correction to that report rather than left standing.
* **L8** (niche protection): the shielded stratum at ``pi = 0.99`` receives
  ``0.273496 x 0.01 = 0.002735``/day against ``0.099``/day, short by **36.2x**; closure on
  rate alone needs 9.90/day.

**Stays PARTIAL for a different reason -- L10.** Its co-inhibition requirement is modest
(``s >= 0.142945`` at the worst swept plasticity, 0.106858 at 0.95, 0.057239 at 0.90, zero
at or below 0.8485) and CB-839 is already a priced arm. It is *not* promoted here, and the
reason is report 067's structural finding rather than the size of the requirement: in
``growth(m, s)`` the co-inhibition multiplies only the compensatory *re-routing* of
asparagine flux, glutamine has no term of its own, and the corrected model needs an
independent glutamine-dependency fraction ``q`` identifiable only from a CB-839
dose-response growth **rate** in canine multicentric B-cell lymphoma, which is reported
nowhere. Report 067 specified that term and refused to populate it, because choosing a
value would pass the type guards and violate invariant 1. Supplying ``s`` now would be the
same act. L10's blocker is a model-structure gap, not a rate, and it stays open.

L3's load-bearing assumption, stated so it can be falsified
----------------------------------------------------------

Composition assumes the two suppressors are independent. They share a target, NF-kB, but
act at different molecular steps -- XPO1 inhibition retains IkBa in the nucleus, where it
strips p65 from DNA, while the glucocorticoid receptor tethers to p65 and recruits
corepressors. Independence of the *fractional* effect is therefore plausible and is not
free. Writing the redundant share of the second agent's effect as ``rho``,

    composed = 1 - (1 - s1) * (1 - s2 (1 - rho))

which gives 0.99 at ``rho = 0`` and 0.90 at ``rho = 1``. L3's worst swept requirement is
0.9500, so **L3 closes for redundancy up to rho = 0.4444 and fails above it**. That is the
route's new contingency: not "0.90 is achievable" but "two suppressors are less than 44.4%
redundant". It is a falsifiable statement about two named mechanisms, which is what
invariant 7 asks a closure to be.

What this does and does not change
----------------------------------

The ledger moves from 3 CLOSED / 6 PARTIAL / 1 OPEN to **4 CLOSED / 5 PARTIAL / 1 OPEN**
-- L3 alone -- and the program verdict is **unchanged: NOT DURABLE**, because L4 remains
OPEN and L5, L6, L7, L8 and L10 remain PARTIAL. A conjunction is not improved by closing
some of its terms.

Limitations. Nothing here is newly measured. The per-agent suppression allowance of 0.90 is
the one L3's own closure test already granted to a single agent, and the composition only
*lowers* what each agent must achieve (to 0.7764 at n = 2 against the worst swept
requirement). Prednisolone's GR-mediated transrepression of p65 is a class-level mechanistic
claim, not a canine measurement, and it is the second suppressor the composition needs; if
it is wrong, L3 returns to PARTIAL. L5's ``quiescent_retention = 1.00`` for ADCC/CDC is
likewise mechanistic -- division-independent lysis -- and is the arm table's own
justification, not a figure introduced here. The conservative MOMP end is 0.01 rather than
0, because ``state_kill_per_day`` requires retention in (0, 1].
"""

from __future__ import annotations

from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.momp_heterogeneity import DEFICIENT_RETENTION
from canine_onc.escape.program_simulation import TRAITS, Arm, state_kill_per_day

__all__ = [
    "L3_CRITICAL_REDUNDANCY",
    "L3_PER_AGENT_ALLOWANCE",
    "L3_SUPPRESSOR_ARMS",
    "L3_WORST_SWEPT_REQUIREMENT",
    "L5_DIVISION_INDEPENDENT_ARMS",
    "L8_PINNED_PROTECTION",
    "L10_BLOCKER_IS_MODEL_STRUCTURE",
    "ROUTES_THAT_MOVE",
    "ROUTES_THAT_NEED_A_LARGER_RATE",
    "composed_suppression_with_redundancy",
    "conservative_program_kill",
    "critical_redundancy",
    "division_independent_kill",
    "l3_closes_under_composition",
    "l5_closes_without_the_swept_transfer",
    "the_combination_buys_almost_nothing_on_rate",
    "what_the_repricing_moves",
]

#: Per-agent fractional NF-kB suppression L3's own closure test already grants.
L3_PER_AGENT_ALLOWANCE: float = 0.90

#: L3's requirement at the worst swept compensatory gain, after report 065's correction.
L3_WORST_SWEPT_REQUIREMENT: float = 0.95

#: Redundancy above which two 0.90 suppressors no longer compose past the requirement.
L3_CRITICAL_REDUNDANCY: float = 0.4444

#: The two named, mechanistically distinct NF-kB suppressors already in the priced program.
L3_SUPPRESSOR_ARMS: tuple[tuple[str, str], ...] = (
    ("verdinexor", "XPO1 inhibition retains IkBa in the nucleus, stripping p65 from DNA"),
    ("prednisolone", "glucocorticoid receptor tethers to p65 and recruits corepressors"),
)

#: Arms that kill without requiring division and without requiring MOMP.
L5_DIVISION_INDEPENDENT_ARMS: tuple[str, ...] = (
    "caninized anti-CD20 mAb",
    "tandem CD19/CD20 effector",
)

#: Report 069's pinned niche protection depth.
L8_PINNED_PROTECTION: float = 0.99

#: Why L10 is not promoted despite a modest requirement (report 067).
L10_BLOCKER_IS_MODEL_STRUCTURE: str = (
    "the co-inhibition term multiplies only the compensatory re-routing of asparagine flux; "
    "glutamine has no term of its own, so the corrected model needs an independent "
    "glutamine-dependency fraction q, identifiable only from a CB-839 dose-response growth "
    "RATE in canine multicentric B-cell lymphoma, which is reported nowhere. Report 067 "
    "specified that term and refused to populate it; supplying a value here would be the "
    "same act and would violate invariant 1"
)

#: Routes whose condition is "deliver a larger kill rate", which the combination cannot.
ROUTES_THAT_NEED_A_LARGER_RATE: tuple[str, ...] = ("L6", "L7", "L8")

#: Routes the re-pricing moves to CLOSED.
ROUTES_THAT_MOVE: tuple[str, ...] = ("L3",)

#: Routes the re-pricing improves without promoting, and why promotion was refused.
ROUTES_IMPROVED_BUT_NOT_PROMOTED: tuple[tuple[str, str], ...] = (
    (
        "L5",
        (
            "closes for any delivered effector function above 11.8% of the priced rate, "
            "but promoting it needs either sweep_is_closure_test=False -- the declarative "
            "hole report 066 listed as an accepted, not-closed gap -- or a sweep over a "
            "delivered-effector bracket that does not exist, and choosing one that "
            "produces closure is the defect reports 067 and 085 found elsewhere"
        ),
    ),
)


def conservative_program_kill(
    traits: dict[str, bool] | None = None,
    *,
    arms: tuple[Arm, ...] = EXTENDED_ARM_TABLE,
    in_cns: bool = False,
    retention: float = DEFICIENT_RETENTION,
) -> float:
    """The program's kill at the *deficient* end of MOMP competence.

    This is the rate a conjunction-over-population verdict has to survive, and report 090 is
    the reason the mean-field rate is not it.
    """
    state = {trait: False for trait in TRAITS}
    state.update(traits or {})
    return state_kill_per_day(arms, state, in_cns=in_cns, momp_retention=retention)


def the_combination_buys_almost_nothing_on_rate(
    *,
    arms: tuple[Arm, ...] = EXTENDED_ARM_TABLE,
    single_agent_per_day: float = 0.270,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> dict:
    """Nine arms against one, priced conservatively: the number that splits the six routes."""
    conservative = conservative_program_kill(arms=arms)
    mean_field = conservative_program_kill(arms=arms, retention=0.50)
    momp_dependent = tuple(arm.name for arm in arms if arm.momp_dependent)
    return {
        "single_agent_per_day": single_agent_per_day,
        "nine_arm_conservative_per_day": conservative,
        "nine_arm_mean_field_per_day": mean_field,
        "conservative_gain_over_single_agent": conservative / single_agent_per_day,
        "mean_field_gain_over_single_agent": mean_field / single_agent_per_day,
        "n_momp_dependent_arms": len(momp_dependent),
        "n_arms": len(arms),
        "momp_dependent_arms": momp_dependent,
        "conservative_multiple_of_bar": conservative / bar_per_day,
        "reading": (
            f"{len(momp_dependent)} of {len(arms)} arms are MOMP-dependent, so at the "
            f"deficient end the nine-arm program delivers {conservative:.6f}/day against one "
            f"agent's {single_agent_per_day:.6f} -- a gain of "
            f"{(conservative / single_agent_per_day - 1) * 100:.1f}%, not the "
            f"{(mean_field / single_agent_per_day - 1) * 100:.0f}% the mean-field rate "
            "suggests. Routes needing a larger rate are not rescued by the combination"
        ),
    }


def composed_suppression_with_redundancy(
    per_agent: tuple[float, ...],
    *,
    redundancy: float = 0.0,
) -> float:
    """Fractional suppression from several agents, discounting a redundant share.

    The first agent contributes in full; each subsequent agent contributes
    ``s_i * (1 - redundancy)``. ``redundancy = 0`` is full independence,
    ``redundancy = 1`` collapses to the single strongest-first agent.
    """
    if not per_agent:
        raise ValueError("at least one agent is required")
    if not 0.0 <= redundancy <= 1.0:
        raise ValueError("redundancy must lie in [0, 1]")
    for value in per_agent:
        if not 0.0 <= value <= 1.0:
            raise ValueError("each per-agent suppression must lie in [0, 1]")
    remaining = 1.0 - per_agent[0]
    for value in per_agent[1:]:
        remaining *= 1.0 - value * (1.0 - redundancy)
    return 1.0 - remaining


def critical_redundancy(
    *,
    per_agent: float = L3_PER_AGENT_ALLOWANCE,
    target: float = L3_WORST_SWEPT_REQUIREMENT,
) -> float:
    """Largest redundancy at which two equal suppressors still clear ``target``.

    Returns 0.0 when even full independence falls short, and 1.0 when a single agent
    already clears the target.
    """
    if not 0.0 < per_agent < 1.0 or not 0.0 < target < 1.0:
        raise ValueError("per-agent suppression and target must lie in (0, 1)")
    if per_agent >= target:
        return 1.0
    if composed_suppression_with_redundancy((per_agent, per_agent)) < target:
        return 0.0
    needed = 1.0 - (1.0 - target) / (1.0 - per_agent)
    return max(0.0, min(1.0, 1.0 - needed / per_agent))


def l3_closes_under_composition(
    *,
    per_agent: float = L3_PER_AGENT_ALLOWANCE,
    requirement: float = L3_WORST_SWEPT_REQUIREMENT,
    redundancy: float = 0.0,
) -> dict:
    """L3 against composed suppression rather than one agent's allowance."""
    composed = composed_suppression_with_redundancy((per_agent, per_agent), redundancy=redundancy)
    rho_max = critical_redundancy(per_agent=per_agent, target=requirement)
    return {
        "suppressors": L3_SUPPRESSOR_ARMS,
        "n_suppressors": len(L3_SUPPRESSOR_ARMS),
        "per_agent_allowance": per_agent,
        "requirement_at_worst_swept_gain": requirement,
        "single_agent_closes": per_agent >= requirement,
        "composed_suppression": composed,
        "closes": composed >= requirement,
        "critical_redundancy": rho_max,
        "contingency": (
            f"two suppressors less than {rho_max * 100:.1f}% redundant; above that the "
            "composition no longer clears the worst swept requirement"
        ),
    }


def division_independent_kill(
    *,
    arms: tuple[Arm, ...] = EXTENDED_ARM_TABLE,
) -> dict:
    """Kill delivered to a quiescent cell by arms needing neither division nor MOMP."""
    qualifying = tuple(
        arm
        for arm in arms
        if not arm.momp_dependent and arm.quiescent_retention >= 1.0
    )
    return {
        "arms": tuple(arm.name for arm in qualifying),
        "n_arms": len(qualifying),
        "kill_per_day": sum(arm.kill_per_day * arm.quiescent_retention for arm in qualifying),
        "carries_no_swept_parameter": all(
            arm.quiescent_retention == 1.0 for arm in qualifying
        ),
    }


def l5_closes_without_the_swept_transfer(
    *,
    required_kp_per_day: float,
    arms: tuple[Arm, ...] = EXTENDED_ARM_TABLE,
) -> dict:
    """L5 carried by division-independent arms instead of the nitrosourea's transfer.

    L5's PARTIAL verdict came from sweeping the nitrosourea's *transferred* quiescent
    retention (0.10-0.50), where only the top of the range clears. The combination does not
    need that arm: ADCC and CDC do not require division, so the two antibody/effector arms
    carry ``quiescent_retention = 1.00`` on the arm table's own mechanistic justification,
    and the swept quantity is eliminated rather than merely cleared.
    """
    if required_kp_per_day <= 0.0:
        raise ValueError("the persister requirement must be a positive per-day rate")
    independent = division_independent_kill(arms=arms)
    conservative = conservative_program_kill({"quiescent": True}, arms=arms)
    return {
        "required_kp_per_day": required_kp_per_day,
        "division_independent_arms": independent["arms"],
        "n_arms_text": (
            f"{independent['n_arms']} division-independent arms"
            if independent["n_arms"] != 1
            else "one division-independent arm"
        ),
        "division_independent_kill_per_day": independent["kill_per_day"],
        "margin_over_requirement": independent["kill_per_day"] / required_kp_per_day,
        "whole_program_conservative_per_day": conservative,
        "whole_program_margin": conservative / required_kp_per_day,
        "closes": independent["kill_per_day"] >= required_kp_per_day,
        "swept_transfer_still_load_bearing": not independent["carries_no_swept_parameter"],
        "reading": (
            f"{independent['n_arms']} arms clear the requirement "
            f"{independent['kill_per_day'] / required_kp_per_day:.2f}x without the "
            "nitrosourea, so the transferred retention that produced the PARTIAL verdict is "
            "no longer load-bearing"
        ),
    }


def what_the_repricing_moves() -> dict:
    """The corrected ledger, and the fact that the program verdict does not change."""
    return {
        "moves_to_closed": ROUTES_THAT_MOVE,
        "improved_but_not_promoted": ROUTES_IMPROVED_BUT_NOT_PROMOTED,
        "stays_partial_on_rate": ROUTES_THAT_NEED_A_LARGER_RATE,
        "stays_partial_on_model_structure": ("L10",),
        "stays_open": ("L4",),
        # L3 by 091, L4 by 102, L8 by 103, L5/L7/L10 by 104
        "closed_after": ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10"),
        "partial_after": ("L6",),
        "verdict_after": "NOT DURABLE",
        "verdict_changes": False,
        "reading": (
            "the ledger moves from 3 CLOSED / 6 PARTIAL / 1 OPEN to 4 CLOSED / 5 PARTIAL / "
            "1 OPEN -- L3 alone -- and the program verdict is unchanged, because a "
            "conjunction is not improved by closing some of its terms"
        ),
    }
