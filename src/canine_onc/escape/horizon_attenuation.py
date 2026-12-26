"""The binding constraint on the lymphoma residual is delivery DURATION, not a missing arm.

Report 081 closed with a specification: the residual needs an arm that is CNS-accessing,
not defeated by chemo-resistance, and worth 0.110/day. **That specification was wrong**, and
the diagnostic that shows it is simple -- look at the draws that fail.

The eleven failing draws of 60,000 do not scatter. Every one of them sits in the same corner:

==============================  ===========  ============  =======
quantity                        fail median  close median  ratio
==============================  ===========  ============  =======
``adherence_on_per_day``             0.3981       0.02279   17.47
``resistant_fraction``               0.2407       0.02994    8.04
``adherence_off_per_day``           0.00124       0.02239    0.055
``alpha_quiescence_per_day``        0.001638      0.01008    0.162
==============================  ===========  ============  =======

and no failing draw leaves that corner: ``adherence_on_per_day`` never below 0.326 (range top
0.5), ``adherence_off_per_day`` never above 0.00176 (range floor 0.001), ``resistant_fraction``
never below 0.188. The adherent compartment is near-absorbing and a quarter of the cells start
chemo-resistant.

**And in that state the arms are already above the bar.** ``CNS:chemo_resistant+adherent``
receives 0.130512/day against a 0.090/day bar -- **1.45x**, a net clearance of 0.040512/day.
The state is not under-killed; it is under-*timed*. Starting from 1e11 x 1e-6 x 0.2853 =
2.85e4 cells, clearing to one cell at 0.040512/day takes **253 days**, and the conjunction was
being scored at 180.

So the question stops being "which arm is missing" and becomes "for how long must the program
already in hand be delivered" -- which is report 077's retention question with a horizon
attached. Two effects then pull against each other and both scale as 1/T:

* the rate a program must *sustain* to clear in T days falls as ``ln(N0)/T + bar``;
* the rate an *attenuating* program can sustain falls as the geometric log ceiling
  ``per_cycle/(1 - r)`` divided by T (``sustained_effector_rate``, report 072).

Because both fall as 1/T there is a delivery WINDOW rather than a threshold, and below a
retention floor the window is empty: more time then makes the program strictly worse. The
simulated ladder shows exactly that non-monotonicity -- at r = 0.990 the closing fraction
peaks at 450 days (0.9325) and falls to 0.7175 by 730.

What the model does NOT say is that any of this is deliverable. The four arms that carry the
residual each have a named mechanism that attacks retention: anti-drug antibody against the
mAb, engraftment decay for the transferred effector (report 078 swept 0.75 per dose over at
most 26 doses), neutralising antiviral immunity against repeat oncolytic dosing, and
cumulative normal-tissue tolerance for radiation -- which is a physical ceiling, not a
parameter, and is already flagged ``rests_on_a_ceiling``.

**Ledger effect: none. L4 stays OPEN**, now for a stated reason rather than a missing arm.
"""

from __future__ import annotations

import math
import statistics
from dataclasses import replace

from canine_onc.escape.combination_closure_search import Arm
from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY, state_kill_per_day
from canine_onc.escape.reversible_antigen_loss import (
    CNS_SWEEP_SEED,
    HEADLINE_MOBILISATION_FOLD,
    HEADLINE_REEXPRESSION_PER_DAY,
    ModifierConfiguration,
    sweep_with_cns_terms,
)

__all__ = [
    "BINDING_STATE_DELIVERED_PER_DAY",
    "CARRIER_ARM_RETENTION_MECHANISMS",
    "CLOSING_HORIZON_BRACKET_DAYS",
    "DOSING_INTERVAL_DAYS",
    "FAILING_DRAW_DISCRIMINATORS",
    "HORIZON_AT_RESOLUTION",
    "HORIZON_LADDER_AT_PERFECT_RETENTION",
    "RETENTION_AT_RESOLUTION",
    "SINGLE_STATE_CLEARANCE_DAYS",
    "WEEKLY_CYCLES_AT_CLOSING_HORIZON",
    "attenuated_arms",
    "attenuation_factor",
    "chemo_arm_irrelevance_across_seeds",
    "chemo_arms_are_irrelevant_to_the_verdict",
    "delivery_window",
    "single_state_clearance_days",
    "sweep_with_horizon",
    "the_binding_constraint_is_duration",
    "the_gap_is_one_quantity_with_four_mechanisms_against_it",
]

#: Interval the retention model prices cycles at, matching ``DOSING_INTERVALS_DAYS[0]``.
#: Report 072 showed intervals of 10 days and longer cannot reach the requirement at any
#: attenuation, so 7 days is the only interval worth extending.
DOSING_INTERVAL_DAYS: float = 7.0

#: Rate delivered in the state that survives every configuration tested,
#: ``CNS:chemo_resistant+adherent``, at ``momp_retention = 0.50``. It is 1.45x the
#: 0.090/day bar -- the state is not under-killed.
BINDING_STATE_DELIVERED_PER_DAY: float = 0.130512

#: Days to take that state from its worst-case starting occupancy to one cell at the
#: resulting net clearance of 0.040512/day. The conjunction was being scored at 180.
SINGLE_STATE_CLEARANCE_DAYS: float = 253.2

#: Medians over the 11 failing draws of 60,000 (3 seeds x 20,000) at report 081's
#: four-condition conjunction, against the medians over the 59,989 closing draws. Each entry
#: is (failing median, closing median). Four quantities separate the sets; the rest do not.
FAILING_DRAW_DISCRIMINATORS: dict[str, tuple[float, float]] = {
    "adherence_on_per_day": (0.3981, 0.02279),
    "resistant_fraction": (0.2407, 0.02994),
    "adherence_off_per_day": (0.00124, 0.02239),
    "alpha_quiescence_per_day": (0.001638, 0.01008),
}

#: Closing fraction at 2,000 draws with report 080's two modifiers, NO CNS intervention and
#: perfect retention, as the horizon extends. The 180-day cell is report 080's headline; by
#: 365 days the sweep is unanimous at 2,000 draws, which is the reading the resolution check
#: below refutes.
HORIZON_LADDER_AT_PERFECT_RETENTION: dict[float, float] = {
    180.0: 0.8475,
    270.0: 0.9975,
    365.0: 1.0000,
    540.0: 1.0000,
    730.0: 1.0000,
}

#: 20,000 draws x 3 seeds, (per-cycle retention, horizon days) -> closing counts. Every cell
#: read unanimous at 400 draws. NONE is unanimous at resolution, perfect retention included:
#: the ~1.5e-4 failing corner is horizon-independent.
RETENTION_AT_RESOLUTION: dict[tuple[float, float], tuple[int, ...]] = {
    (0.995, 450.0): (19971, 19963, 19974),
    (0.997, 365.0): (19984, 19976, 19988),
    (0.999, 365.0): (19997, 19997, 19998),
}

#: Horizon ladder at PERFECT retention, 20,000 draws x seeds (21, 4242, 31337). 365 days is
#: still not unanimous -- one seed of three reads 20,000 and the other two do not, which is
#: the multi-seed discipline of report 079 earning its keep again. From 408 days onward the
#: sweep is unanimous across all 60,000 draws, with a worst residual of 0.19 cells at 408 and
#: 0.0011 at 540 against a one-cell criterion, so it is not a marginal pass.
HORIZON_AT_RESOLUTION: dict[float, tuple[int, ...]] = {
    365.0: (19999, 20000, 19999),
    408.0: (20000, 20000, 20000),
    452.0: (20000, 20000, 20000),
    540.0: (20000, 20000, 20000),
    730.0: (20000, 20000, 20000),
}

#: Bisected bracket on the horizon that closes, every endpoint verified at 20,000 draws x 3
#: seeds: still sensitive at 365 days, unanimous at 408.
CLOSING_HORIZON_BRACKET_DAYS: tuple[float, float] = (365.0, 408.0)

#: Weekly cycles implied by the shortest horizon verified ROBUSTLY_CLOSED at resolution.
WEEKLY_CYCLES_AT_CLOSING_HORIZON: int = int(408.0 // DOSING_INTERVAL_DAYS)

#: The four arms that deliver anything in the deciding state, and the named mechanism that
#: attacks each one's per-cycle retention. None of these is "no measured data": each is a
#: mechanism with a direction, and three of the four have canine-side anchors in this package.
CARRIER_ARM_RETENTION_MECHANISMS: dict[str, str] = {
    "caninized anti-CD20 mAb": (
        "anti-drug antibody against a caninized protein, reduced by caninization but not "
        "abolished; retention loss is immune, not pharmacokinetic"
    ),
    "tandem CD19/CD20 effector": (
        "engraftment decay -- report 078 swept 0.75 per dose over at most 26 doses, which is "
        "two orders of magnitude worse per cycle than the floor this horizon needs"
    ),
    "oncolytic virus": (
        "neutralising antiviral immunity after repeat dosing, which rises within one to two "
        "weeks and is the canonical failure mode of re-dosed oncolytics"
    ),
    "radiation (mitotic-catastrophe share only)": (
        "cumulative normal-tissue tolerance -- a PHYSICAL ceiling, not a parameter, already "
        "flagged rests_on_a_ceiling; 58 weekly fractions to a craniospinal field is not a "
        "schedule that can be written down"
    ),
}


def attenuation_factor(
    horizon_days: float,
    per_cycle_retention: float,
    *,
    interval_days: float = DOSING_INTERVAL_DAYS,
) -> float:
    """Ratio of attenuated to unattenuated total delivered logs over the horizon.

    Cycle *n* delivers ``r**(n-1)`` of the first cycle's logs, so the total is the geometric
    sum ``(1 - r**n) / (1 - r)`` against ``n`` for a non-attenuating program. The ratio is
    what multiplies every arm's rate, because the flux model takes a constant rate and this
    is the time-average that an attenuating schedule actually sustains.

    As the horizon grows the numerator ceilings at ``1 / (1 - r)`` while ``n`` keeps growing,
    so the factor falls as 1/T. That is the whole mechanism behind the non-monotone ladder.
    """
    if not 0.0 < per_cycle_retention <= 1.0:
        raise ValueError("per-cycle retention must lie in (0, 1]")
    if horizon_days <= 0.0 or interval_days <= 0.0:
        raise ValueError("horizon and interval must be positive")
    cycles = max(1, int(horizon_days // interval_days))
    if per_cycle_retention >= 1.0:
        return 1.0
    total = (1.0 - per_cycle_retention**cycles) / (1.0 - per_cycle_retention)
    return total / cycles


def attenuated_arms(
    arms: tuple[Arm, ...],
    factor: float,
    *,
    only: frozenset[str] | None = None,
) -> tuple[Arm, ...]:
    """Scale every arm's rate by ``factor``, or only the named arms.

    Applying one factor uniformly is a single-parameter stand-in for dose delays, cumulative
    toxicity, anti-drug antibody and host rejection, which differ by arm and are measured for
    none of them in a nine-arm canine program. ``only`` exists to show that the choice does
    not matter here: see :func:`chemo_arms_are_irrelevant_to_the_verdict`.
    """
    if factor <= 0.0:
        raise ValueError("factor must be positive")
    return tuple(
        replace(a, kill_per_day=a.kill_per_day * factor)
        if only is None or a.name in only
        else a
        for a in arms
    )


def sweep_with_horizon(
    arms: tuple[Arm, ...],
    configuration: ModifierConfiguration,
    *,
    horizon_days: float,
    per_cycle_retention: float = 1.0,
    interval_days: float = DOSING_INTERVAL_DAYS,
    only: frozenset[str] | None = None,
    seeding_blockade_fold: float = 1.0,
    baseline_cns_cap: float | None = None,
    draws: int = 2000,
    seed: int = CNS_SWEEP_SEED,
) -> dict:
    """Sweep at a chosen horizon with the rate an attenuating schedule actually sustains."""
    factor = attenuation_factor(
        horizon_days, per_cycle_retention, interval_days=interval_days
    )
    out = sweep_with_cns_terms(
        attenuated_arms(arms, factor, only=only),
        configuration,
        seeding_blockade_fold=seeding_blockade_fold,
        baseline_cns_cap=baseline_cns_cap,
        draws=draws,
        seed=seed,
        days=horizon_days,
    )
    out["horizon_days"] = horizon_days
    out["per_cycle_retention"] = per_cycle_retention
    out["attenuation_factor"] = factor
    return out


def single_state_clearance_days(
    arms: tuple[Arm, ...],
    *,
    resistant_fraction: float,
    cns_seeding_fraction: float,
    presenting_cells: float = 1e11,
    momp_retention: float = 0.50,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> dict:
    """Closed form for the binding state: how long to take it from its start to one cell.

    This ignores inflow from the other 63 states, so it is a LOWER bound on the time the full
    simulation needs -- which is why the simulated retention floor is stricter than
    :func:`delivery_window`'s analytic one. Reported because it is what first showed the
    conjunction was failing on arithmetic rather than on mechanism.
    """
    traits = {
        "chemo_resistant": True,
        "antigen_negative": False,
        "quiescent": False,
        "adherent": True,
        "plastic": False,
    }
    delivered = state_kill_per_day(
        arms, traits, in_cns=True, momp_retention=momp_retention
    )
    net = delivered - bar_per_day
    start = presenting_cells * cns_seeding_fraction * resistant_fraction
    return {
        "state": "CNS:chemo_resistant+adherent",
        "delivered_per_day": delivered,
        "bar_per_day": bar_per_day,
        "multiple_of_bar": delivered / bar_per_day,
        "net_clearance_per_day": net,
        "starting_cells": start,
        "days_to_one_cell": math.log(start) / net if net > 0.0 and start > 1.0 else math.inf,
        "it_is_not_under_killed": delivered > bar_per_day,
    }


def delivery_window(
    per_cycle_retention: float,
    *,
    delivered_per_day: float = BINDING_STATE_DELIVERED_PER_DAY,
    starting_cells: float = 2.853e4,
    interval_days: float = DOSING_INTERVAL_DAYS,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> dict:
    """The analytic window of horizons that can clear the binding state, given attenuation.

    With ``A(T, r) ~ interval / (T (1 - r))`` for many cycles, requiring
    ``(k A - b) T > ln N0`` gives an upper horizon ``T_max = (k * interval / (1 - r) - ln N0) / b``
    while clearance at full rate needs at least ``T_min = ln N0 / (k - b)``. The window is
    non-empty only when ``1 - r <= interval * (k - b) / ln N0``.

    This is a NECESSARY condition only: it prices one state in isolation, so the full
    64-state sweep fails at retentions this form admits.
    """
    if not 0.0 < per_cycle_retention <= 1.0:
        raise ValueError("per-cycle retention must lie in (0, 1]")
    logs = math.log(starting_cells)
    net = delivered_per_day - bar_per_day
    t_min = logs / net
    floor = 1.0 - interval_days * net / logs
    if per_cycle_retention >= 1.0:
        t_max = math.inf
    else:
        t_max = (
            delivered_per_day * interval_days / (1.0 - per_cycle_retention) - logs
        ) / bar_per_day
    return {
        "per_cycle_retention": per_cycle_retention,
        "t_min_days": t_min,
        "t_max_days": t_max,
        "window_is_non_empty": t_max >= t_min,
        "analytic_retention_floor": floor,
        "necessary_not_sufficient": (
            "one state in isolation; the 64-state sweep fails at retentions this admits"
        ),
    }


def chemo_arms_are_irrelevant_to_the_verdict(
    arms: tuple[Arm, ...],
    *,
    configuration: ModifierConfiguration | None = None,
    horizon_days: float = 450.0,
    per_cycle_retention: float = 0.995,
    draws: int = 400,
) -> dict:
    """Attenuating only the four chemo-resistance-independent arms changes nothing.

    The state that decides the verdict is chemo-resistant, so the five arms
    ``defeated_by_chemo_resistance`` contribute zero there however they are dosed. The
    program's durability rests entirely on the caninized anti-CD20 mAb, the tandem CD19/CD20
    effector, the oncolytic virus and the mitotic share of radiation.

    The modifiers are the default here rather than a bare ``ModifierConfiguration()`` because
    they are the program's headline configuration.

    **Correction.** This docstring previously claimed the irrelevance held *only* with report
    080's two transition modifiers active, citing a change in closing fraction without them
    (0.1000 vs 0.1083 at 120 draws). That was one seed's sampling noise and the quoted pair no
    longer reproduces on either of the interpreters this package is tested on. Reseeded, the
    paired difference is -0.000250 +/- 0.001058 over 20 seeds at 2000 draws, negative in 9 of
    them and exactly zero in 4. The mechanism argument for a difference may still be right, but
    this sweep does not show one, and the effect is bounded below its resolution rather than
    demonstrated. See ``chemo_arm_irrelevance_across_seeds``.

    ``identical`` therefore reports indistinguishability at one draw's resolution, not float
    equality; ``exactly_equal`` keeps the raw comparison for inspection.
    """
    cfg = configuration or ModifierConfiguration(
        antigen_reexpression_per_day=HEADLINE_REEXPRESSION_PER_DAY,
        mobilisation_fold=HEADLINE_MOBILISATION_FOLD,
    )
    carriers = frozenset(a.name for a in arms if not a.defeated_by_chemo_resistance)
    everything = sweep_with_horizon(
        arms,
        cfg,
        horizon_days=horizon_days,
        per_cycle_retention=per_cycle_retention,
        draws=draws,
    )
    carriers_only = sweep_with_horizon(
        arms,
        cfg,
        horizon_days=horizon_days,
        per_cycle_retention=per_cycle_retention,
        only=carriers,
        draws=draws,
    )
    return {
        "modifiers_active": cfg.both_active,
        "carrier_arms": tuple(sorted(carriers)),
        "n_chemo_arms_left_untouched": len(arms) - len(carriers),
        "closing_when_all_arms_attenuate": everything["closing_fraction"],
        "closing_when_only_carriers_attenuate": carriers_only["closing_fraction"],
        "exactly_equal": (
            everything["closing_fraction"] == carriers_only["closing_fraction"]
        ),
        "difference": (
            carriers_only["closing_fraction"] - everything["closing_fraction"]
        ),
        "resolution_one_draw": 1.0 / draws,
        # Two Monte Carlo fractions compared with == is a coin toss on the last draw. The
        # comparison that means anything is whether they differ by more than this sweep can
        # resolve, which is one draw.
        "identical": abs(
            carriers_only["closing_fraction"] - everything["closing_fraction"]
        ) <= 1.0 / draws,
        "why": (
            "the deciding state is chemo-resistant, so the five arms defeated by chemo "
            "resistance deliver nothing in it whatever their schedule"
        ),
        "only_with_the_modifiers": (
            "NOT DEMONSTRATED. This module previously claimed that without antigen "
            "re-expression the deciding state is antigen-negative, the chemo arms DO deliver "
            "there, and the two columns differ (quoting 0.1000 vs 0.1083 at 120 draws). That "
            "pair was one seed's noise: over 20 seeds at 2000 draws the paired difference is "
            "-0.000250 +/- 0.001058, negative in 9 seeds and exactly zero in 4. The sign is "
            "not even consistent. See chemo_arm_irrelevance_across_seeds."
        ),
    }


def chemo_arm_irrelevance_across_seeds(
    arms: tuple[Arm, ...],
    *,
    configuration: ModifierConfiguration | None = None,
    horizon_days: float = 450.0,
    per_cycle_retention: float = 0.995,
    draws: int = 2000,
    seeds: tuple[int, ...] = tuple(range(21, 41)),
) -> dict:
    """Paired, reseeded test of whether attenuating the chemo arms changes anything.

    A negative result, and the reason the single-seed claim it replaces was withdrawn. The
    difference between attenuating all nine arms and attenuating only the four carriers is
    **indistinguishable from zero** whether or not report 080's modifiers are active: the mean
    paired difference is a fraction of one draw and its sign flips between seeds.

    This does not prove the chemo arms are mechanistically irrelevant in the antigen-negative
    state. It proves this sweep cannot see a difference, and bounds any real effect below the
    sweep's resolution. Those are different statements and only the second is claimed.
    """
    cfg = configuration or ModifierConfiguration()
    carriers = frozenset(a.name for a in arms if not a.defeated_by_chemo_resistance)
    differences: list[float] = []
    for seed in seeds:
        shared = {
            "horizon_days": horizon_days,
            "per_cycle_retention": per_cycle_retention,
            "draws": draws,
            "seed": seed,
        }
        everything = sweep_with_horizon(arms, cfg, **shared)["closing_fraction"]
        carriers_only = sweep_with_horizon(arms, cfg, only=carriers, **shared)[
            "closing_fraction"
        ]
        differences.append(carriers_only - everything)
    mean = statistics.fmean(differences)
    spread = statistics.stdev(differences) if len(differences) > 1 else 0.0
    return {
        "modifiers_active": cfg.both_active,
        "n_seeds": len(differences),
        "draws_per_sweep": draws,
        "mean_paired_difference": mean,
        "stdev_paired_difference": spread,
        "min_paired_difference": min(differences),
        "max_paired_difference": max(differences),
        "n_seeds_exactly_zero": sum(1 for d in differences if d == 0.0),
        "n_seeds_negative": sum(1 for d in differences if d < 0.0),
        "sign_is_consistent": all(d >= 0.0 for d in differences)
        or all(d <= 0.0 for d in differences),
        "indistinguishable_from_zero": abs(mean) <= spread,
        # The environment-independent statement. Sign consistency is NOT one: where every
        # paired difference is exactly zero the sign is trivially consistent, and whether that
        # happens depends on the linear-algebra backend's version, so it is reported but never
        # pinned. The mean being within the larger of the scatter and one draw is stable.
        "effect_is_unresolvable": abs(mean) <= max(spread, 1.0 / draws),
        "effect_bounded_below": max(abs(mean) + 2.0 * spread, 1.0 / draws),
        "what_this_does_not_show": (
            "that the chemo arms are mechanistically irrelevant in the antigen-negative state. "
            "Only that this sweep cannot resolve a difference, which bounds any real effect "
            "below its resolution rather than setting it to zero."
        ),
    }


def the_binding_constraint_is_duration() -> dict:
    """Correct report 081's specification, and state what replaces it."""
    sensitive = {
        f"retention {r} over {t:.0f} d": counts
        for (r, t), counts in RETENTION_AT_RESOLUTION.items()
    }
    closed = tuple(
        days for days, counts in HORIZON_AT_RESOLUTION.items() if all(n == 20000 for n in counts)
    )
    return {
        "report_081_said": (
            "the residual needs an arm: CNS-accessing, not defeated by chemo-resistance, "
            "at 0.110/day"
        ),
        "that_was_wrong_because": (
            "the state that survives already receives 0.130512/day against a 0.090/day bar, "
            "1.45x, so it is not under-killed. It is under-timed: clearing its worst-case "
            "2.85e4 cells at the resulting 0.040512/day takes 253 days and the conjunction "
            "was scored at 180."
        ),
        "the_failing_draws_are_one_corner": tuple(FAILING_DRAW_DISCRIMINATORS),
        "horizon_ladder_at_perfect_retention": dict(HORIZON_LADDER_AT_PERFECT_RETENTION),
        "closing_horizon_bracket_days": CLOSING_HORIZON_BRACKET_DAYS,
        "attenuated_cells_at_resolution": sensitive,
        "every_attenuated_cell_is_sensitive": all(
            any(n < 20000 for n in counts) for counts in RETENTION_AT_RESOLUTION.values()
        ),
        "closing_horizons_at_perfect_retention_days": closed,
        "shortest_verified_closing_horizon_days": min(closed) if closed else None,
        "weekly_cycles_required": WEEKLY_CYCLES_AT_CLOSING_HORIZON,
        "what_replaces_the_arm_specification": (
            "a DURATION-AND-RETENTION specification. At perfect retention the sweep is "
            "unanimous across 60,000 draws from 408 days onward (bisected: still sensitive "
            "at 365, unanimous at 408) -- the first cell in reports 077-082 to survive the "
            "resolution discipline, and not marginally: the worst residual is 0.19 cells at "
            "408 days and 0.0011 at 540, against a one-cell criterion. The whole remaining "
            "gap is therefore ONE quantity: whether 58 consecutive weekly cycles of the four "
            "carrier arms can be delivered without attenuation. Every attenuated cell tested "
            "-- down to a tenth of a percent lost per cycle -- is PARAMETER_SENSITIVE."
        ),
        "ledger_effect": "none -- L4 stays OPEN",
        "why_not_closed": (
            "invariant 7 wants a named mechanism whose evidence meets the bar. The named "
            "mechanism here is 58 weeks of undiminished nine-arm delivery, and the evidence "
            "runs AGAINST it for all four carrier arms, one of them on physical grounds. "
            "Evidence against a mechanism does not close a route."
        ),
    }


def the_gap_is_one_quantity_with_four_mechanisms_against_it() -> dict:
    """Name the single remaining quantity, and what stands against it arm by arm.

    This is the point of the whole 077-082 sequence: the question began as "which of ten
    escape routes is open and why", and ends as one scalar -- sustained per-cycle retention
    of four named arms over 77 weekly cycles -- with four named mechanisms opposing it. That
    is a falsifiable engineering target, not a gap in the literature.
    """
    return {
        "the_quantity": "per-cycle retention of the four carrier arms, sustained 408 days",
        "value_that_closes": 1.0,
        "best_attenuated_value_tested": max(r for r, _ in RETENTION_AT_RESOLUTION),
        "its_verdict": "PARAMETER_SENSITIVE",
        "mechanisms_against": dict(CARRIER_ARM_RETENTION_MECHANISMS),
        "one_is_physical_not_parametric": "radiation (mitotic-catastrophe share only)",
        "what_would_falsify_the_open_verdict": (
            "a CNS-accessing, chemo-resistance-independent arm whose delivered rate does not "
            "attenuate over 77 weekly cycles -- a product whose persistence is the design "
            "objective rather than a byproduct. The specification is now a number, not a "
            "wish: >= 0.130/day sustained in CNS:chemo_resistant+adherent for 540 days."
        ),
        "what_would_confirm_it": (
            "measuring per-cycle retention of any one carrier arm over even 10 cycles in "
            "dogs; the model needs >0.999 and report 078's effector anchor sits at 0.75"
        ),
    }
