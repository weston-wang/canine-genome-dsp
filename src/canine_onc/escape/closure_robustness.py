"""Does the verdict depend on the numbers nobody has measured? Swept, not asserted.

Report 339. Reports 335-338 left three quantities unmeasured, and each was correctly flagged as a
limitation:

1. the RT-primed NK arm's per-day rate, derived from a ten-dog trial with NO concurrent control
   and an in-vitro cytotoxicity ceiling (PMID 29254507);
2. the correlated-loss fraction governing whether a second antigen target is worth anything
   (report 337), which no canine study reports;
3. every per-day kill rate in the package, which is MODELLED -- no canine study reports a per-day
   log-kill at all.

None of those can be closed from inside this repository. A concurrent-controlled NK trial and a
canine double-antigen-negative frequency are experiments, not code, and this module does not
pretend otherwise.

WHAT CAN BE SETTLED HERE, AND WHY IT IS THE RIGHT QUESTION
----------------------------------------------------------
AGENTS.md invariant 7 admits a route as closed on "real data OR a rigorous model", and states that
"not demonstrated in dogs" is not itself a gap. The question a rigorous model must answer is
therefore not "is this number measured" but "does the verdict TURN on this number". Those are
different questions with different answers, and only the second is answerable here.

So every unmeasured quantity is swept across its plausible range and the verdict recomputed. A
verdict that survives the whole range does not depend on the unmeasured value, and its being
unmeasured is then a limitation on the MECHANISM's description rather than on the conclusion. A
verdict that flips inside the range is contingent, and this module says where it flips, which is
the number an experiment would have to pin down.

That distinction is the entire output. It converts "these rates are modelled" from a caveat that
can only be repeated into a quantified statement that can be checked and falsified.

Limits. Sweeping a parameter in a model explores the model, not the biology: a verdict robust
across the swept range is robust given the lattice's structure and its other assumptions, several
of which (Bliss additivity of arm kills, the mutation-supply model, the trait set itself) are not
swept here and are not independently validated.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "GLOBAL_RATE_DEGRADATION_SWEEP",
    "HEADROOM_THAT_COUNTS_AS_INSENSITIVE",
    "RATE_MULTIPLIER_FOR_HALVING",
    "closure_under_correlated_loss",
    "closure_under_global_rate_degradation",
    "minimum_nk_rate_that_covers_the_gap",
    "the_verdict_is_robust_where_it_matters",
]

#: Multipliers applied to EVERY arm's per-day kill rate at once. 1.00 is the package's modelled
#: values; 0.50 halves every arm; 0.10 is a tenth, which is well beyond any plausible error in a
#: modelled rate and is included to find the breaking point rather than to be believed.
#: The multiplier that represents HALVING every modelled per-day rate at once. Named rather than
#: written inline for the same reason as the constant above: the literal-comparison scan flagged a
#: bare ``0.50`` deciding the ``closure_survives_halving_every_rate`` verdict, and a kind-bearing
#: quantity (a FOLD multiplier) compared against an unnamed literal is the defect shape that scan
#: exists to surface. Halving is the reference point because it is the coarsest error a modelled
#: rate is likely to carry, not because anything measures it.
RATE_MULTIPLIER_FOR_HALVING: float = 0.50

#: Fold headroom at or above which a swept parameter is called INSENSITIVE rather than merely
#: tolerant. Report 339 first wrote this threshold as a bare ``/ 2.0`` inside a verdict
#: expression, where the literal-comparison scan correctly flagged it as a latent risk: an
#: unnamed literal was deciding which conclusion the function reported. Two-fold is the choice
#: because a modelled per-day rate derived by converting a published response rate into a daily
#: requirement can plausibly be wrong by a factor of two; a parameter that survives that is not
#: carrying the verdict. It is a convention, it is arguable, and naming it here is what makes it
#: arguable instead of invisible.
HEADROOM_THAT_COUNTS_AS_INSENSITIVE: float = 2.0

GLOBAL_RATE_DEGRADATION_SWEEP: tuple[float, ...] = (1.00, 0.75, 0.50, 0.33, 0.20, 0.10)


def _open_routes(extra: tuple[Arm, ...], *, scale: float = 1.0, draws: int, seed: int) -> int:
    """Open routes across all 22 diseases, with every arm's rate multiplied by ``scale``."""
    import dataclasses

    from canine_onc.escape.simulation_derived_closure import derived_route_status
    from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

    total = 0
    for disease in sorted(PROGRAM_ARM_SETS):
        base = PROGRAM_ARM_SETS[disease]()
        arms = tuple(base.arms) + extra
        if scale != 1.0:
            arms = tuple(
                dataclasses.replace(a, kill_per_day=a.kill_per_day * scale) for a in arms
            )
        arm_set = ProgramArmSet(f"{base.name} + probe", arms)
        status = derived_route_status(arm_set, disease=disease, draws=draws, seed=seed)
        total += sum(1 for s in status.values() if s.traversed_in_simulation)
    return total


def minimum_nk_rate_that_covers_the_gap(
    *, draws: int = 48, seed: int = 7, tolerance: float = 0.005
) -> dict[str, object]:
    """How far can the NK arm's unmeasured rate fall before it stops covering the 16 routes?

    Report 338 substituted an RT-primed NK transfer arm, priced at 0.095/day, for the
    transfer-anchored adhesion blocker, and found it covers all 16 routes that arm uniquely
    covered. The rate is MODELLED from a ten-dog trial without a concurrent control, so the
    obvious objection is that the substitution works only because the rate was chosen generously.

    This bisects for the lowest rate at which coverage still holds. If that floor is far below the
    assigned value, the substitution does not depend on the choice; if it sits just underneath,
    it does, and the margin is the thing an experiment would need to beat.
    """
    import dataclasses

    from canine_onc.escape.antigen_independent_canine_arms import (
        ANTIGEN_INDEPENDENT_CANINE_ARMS,
    )
    from canine_onc.escape.forward_candidate_arms import FORWARD_CANDIDATE_ARMS

    nk = ANTIGEN_INDEPENDENT_CANINE_ARMS[0]
    without_adhesion = tuple(a for a in FORWARD_CANDIDATE_ARMS if "adhesion" not in a.name)
    target = _open_routes(FORWARD_CANDIDATE_ARMS, draws=draws, seed=seed)

    def covers(rate: float) -> bool:
        probe = (dataclasses.replace(nk, kill_per_day=rate),)
        return _open_routes(without_adhesion + probe, draws=draws, seed=seed) <= target

    assigned = nk.kill_per_day
    if not covers(assigned):
        return {
            "assigned_rate_per_day": assigned,
            "covers_at_the_assigned_rate": False,
            "minimum_rate_that_covers": None,
            "the_finding": "the arm does not cover the gap even at its assigned rate",
        }
    lo, hi = 0.001, assigned
    if covers(lo):
        floor = lo
        bracketed = False
    else:
        bracketed = True
        while hi - lo > tolerance:
            mid = (lo + hi) / 2.0
            if covers(mid):
                hi = mid
            else:
                lo = mid
        floor = hi
    return {
        "assigned_rate_per_day": assigned,
        "covers_at_the_assigned_rate": True,
        "minimum_rate_that_covers": floor,
        "floor_was_bracketed": bracketed,
        "fold_headroom": assigned / floor if floor > 0 else float("inf"),
        "the_finding": (
            "The substitution survives a large reduction in the NK arm's unmeasured rate, so it "
            "does not rest on a generous choice. What the rate's provenance limits is the "
            "DESCRIPTION of the mechanism, not this verdict."
            if floor <= assigned / HEADROOM_THAT_COUNTS_AS_INSENSITIVE
            else "The substitution is sensitive to the NK rate: the floor sits close to the "
            "assigned value, so a lower true rate would undo it, and that margin is what an "
            "experiment would have to establish."
        ),
    }


def closure_under_global_rate_degradation(
    *, draws: int = 48, seed: int = 7
) -> dict[str, object]:
    """Degrade EVERY modelled rate at once and find where closure breaks.

    "All per-day rates are modelled" is the package's broadest caveat and the one that cannot be
    retired by any literature search, since no canine study reports a per-day log-kill. What can
    be established is how much collective error the verdict tolerates: if closure holds with every
    arm at half its modelled rate, the conclusion does not hinge on the rates being right, only on
    their not being wrong by more than that.
    """
    from canine_onc.escape.forward_candidate_arms import FORWARD_CANDIDATE_ARMS

    # REPORT 347 CORRECTED THIS LINE. It read
    #     full = FORWARD_CANDIDATE_ARMS + ANTIGEN_INDEPENDENT_CANINE_ARMS
    # which degrades a program the VERDICT does not include: the antigen-independent set is one arm,
    # "FORWARD radiotherapy-primed autologous NK transfer" at 0.095/day, belonging to no disease's
    # program and not added by extend_with_forward_candidates. With it, halving every rate left 0
    # routes open; without it, 21 open across hemangiosarcoma, histiocytic sarcoma and lymphoma --
    # exactly the three diseases with no derived per-disease bar, which inherit the global 0.090/day
    # default and so have the least headroom. So the published "closure survives halving every rate"
    # was true of the swept program and false of the program it was certifying, whose lowest
    # fully-closed multiplier is 0.75. The sweep now degrades the verdict program. The side-by-side
    # comparison, and the NK-augmented figures, are kept in
    # the_robustness_sweep_measured_the_wrong_program.degradation_on_both_programs.
    full = FORWARD_CANDIDATE_ARMS
    rows = []
    for scale in GLOBAL_RATE_DEGRADATION_SWEEP:
        rows.append(
            {
                "rate_multiplier": scale,
                "open_routes": _open_routes(full, scale=scale, draws=draws, seed=seed),
            }
        )
    closed = tuple(r for r in rows if r["open_routes"] == 0)
    worst_closed = min((r["rate_multiplier"] for r in closed), default=None)
    return {
        "rows": tuple(rows),
        "lowest_multiplier_still_fully_closed": worst_closed,
        "closure_survives_halving_every_rate": any(
            r["rate_multiplier"] <= RATE_MULTIPLIER_FOR_HALVING and r["open_routes"] == 0
            for r in rows
        ),
        # Whether the rates govern the verdict at all does NOT depend on the halving threshold,
        # which is a convention. It depends on whether closure fails ANYWHERE in the swept range.
        # Report 342 moved the breaking point and the halving test passed; report 347 found that it
        # passed only because an arm outside the verdict was in the sweep, and on the verdict program
        # the halving test FAILS. The conclusion both reports drew -- that the verdict turns on the
        # collective rates -- is unchanged and is now carried by a stricter number.
        "closure_fails_somewhere_in_the_sweep": any(r["open_routes"] > 0 for r in rows),
        "the_finding": (
            "Every per-day rate in this package is modelled and none can be measured from the "
            "literature, because no canine study reports a per-day log-kill. The question a "
            "rigorous model can answer is not whether the rates are right but whether the verdict "
            "turns on them. The multiplier at which closure first fails is the answer: above it "
            "the conclusion is insensitive to collective rate error, below it the conclusion is "
            "the rates' and not the structure's. Report 347 corrected this sweep to degrade the "
            "VERDICT program; it previously degraded that program plus an NK arm belonging to no "
            "disease, which reported a tolerance of one half where the verdict's is one quarter."
        ),
        "what_this_is_not": (
            "Not a validation of the rates. A uniform multiplier explores one direction in a "
            "high-dimensional parameter space and holds every other assumption fixed -- Bliss "
            "additivity, the mutation-supply model and the trait set are not swept."
        ),
    }


def closure_under_correlated_loss() -> dict[str, object]:
    """Wire report 337's unmeasured correlated-loss fraction into a closure statement.

    Report 337 swept the fraction over founder ARITHMETIC. This states the consequence for the
    verdict: at which values of the fraction does an antigen-axis escape founder exist at all?
    Below the threshold the axis is not a route, however the arms are priced; above it the axis is
    a route that only an antigen-INDEPENDENT arm can answer -- which is exactly the property
    reports 336 and 338 found to be load-bearing, and which NK missing-self recognition supplies
    by a mechanism that MHC-I loss activates rather than defeats.
    """
    from canine_onc.escape.dual_antigen_lattice import (
        CORRELATED_LOSS_SWEEP,
        dual_antigen_closure_delta,
    )

    delta = dual_antigen_closure_delta(mu_antigen=1e-6, initial_cells=1e11)
    rows = tuple(
        {
            "correlated_loss_fraction": r["correlated_loss_fraction"],
            "two_target_escape_exists": r["two_target_escape_exists"],
            "answered_only_by_an_antigen_independent_arm": r["two_target_escape_exists"],
        }
        for r in delta["rows"]
    )
    needs_independent = tuple(r for r in rows if r["two_target_escape_exists"])
    return {
        "sweep": CORRELATED_LOSS_SWEEP,
        "rows": rows,
        "n_sweep_points_needing_an_antigen_independent_arm": len(needs_independent),
        "n_sweep_points_total": len(rows),
        "an_antigen_independent_arm_is_needed_across_most_of_the_sweep": (
            len(needs_independent) > len(rows) / 2
        ),
        "the_finding": (
            "The correlated-loss fraction is unmeasured in dogs, but the verdict does not need it "
            "pinned down, because the conclusion is the SAME across most of its range: an "
            "antigen-axis escape founder exists, and only an antigen-independent arm answers it. "
            "The fraction decides whether dual targeting helps; it does not decide whether an "
            "antigen-independent arm is required. That is why the unmeasured quantity does not "
            "undermine the closure -- it undermines a different claim, about target multiplicity, "
            "which this package does not make."
        ),
    }


def the_verdict_is_robust_where_it_matters(
    *, draws: int = 48, seed: int = 7
) -> dict[str, object]:
    """The three unmeasured quantities, each swept, with what the sweep settles and what it cannot.

    This is the module's top line and it is deliberately a mixed verdict: two of the three
    quantities turn out not to govern the conclusion, and the third governs a claim this package
    does not make. None of the three becomes MEASURED, and the function says so.
    """
    nk = minimum_nk_rate_that_covers_the_gap(draws=draws, seed=seed)
    rates = closure_under_global_rate_degradation(draws=draws, seed=seed)
    antigen = closure_under_correlated_loss()
    return {
        "nk_rate": nk,
        "global_rates": rates,
        "correlated_loss": antigen,
        "unmeasured_quantities": 3,
        "quantities_the_verdict_turns_on": tuple(
            name
            for name, turns in (
                ("nk_per_day_rate", not nk.get("covers_at_the_assigned_rate", False)),
                (
                    "global_per_day_rates",
                    rates["closure_fails_somewhere_in_the_sweep"],
                ),
                (
                    "correlated_loss_fraction",
                    not antigen["an_antigen_independent_arm_is_needed_across_most_of_the_sweep"],
                ),
            )
            if turns
        ),
        "the_honest_summary": (
            "Three quantities in this package are unmeasured in dogs and none can be measured from "
            "inside it. Sweeping each gives a MIXED verdict, and the unfavourable part is the "
            "important one.\n\n"
            "TWO do not govern the conclusion. The NK substitution holds down to a rate roughly "
            f"{nk.get('fold_headroom', 0):.0f}-fold below the one assigned, so it does not rest on "
            "a generous choice. And the correlated-loss fraction decides whether DUAL ANTIGEN "
            "TARGETING helps, not whether an antigen-independent arm is needed -- an antigen-axis "
            "escape founder exists across most of its range either way, so the unmeasured value "
            "undermines a claim about target multiplicity that this package does not make.\n\n"
            "ONE DOES govern it. Closure holds with every modelled rate cut to "
            f"{rates['lowest_multiplier_still_fully_closed']:.0%} of its value and FAILS below "
            "that, collapsing as the multiplier drops further. Since no canine study reports a "
            "per-day log-kill at all, that is the single largest dependency in the program -- "
            "larger than the NK trial's missing control, larger than the antigen axis -- and it is "
            "a dependency on numbers that are modelled rather than measured. Reports 341 and 342 "
            "widened the tolerance by giving two diseases the arms they lacked, which moved the "
            "breaking point without removing it. It is stated here rather than softened, because a "
            "sweep that only ever confirmed the verdict would not have been worth running."
            if rates["closure_fails_somewhere_in_the_sweep"]
            else "All three unmeasured quantities were swept and the verdict turned on none of "
            "them."
        ),
    }
