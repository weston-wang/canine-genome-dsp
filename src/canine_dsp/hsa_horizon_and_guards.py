"""The horizon the verdict is read at, and whether every guard on this line has a caller.

Two relays, 2026-12-31 late. Both answers are partly ALREADY ON THE RECORD, which is itself the
result, and each has one genuinely new piece.

THE HORIZON. The soft tissue line reads its curve at five years rather than ten, because a dog of
its disease's typical age has 3.28 years of life expectancy, and asked every line to state the
horizon its verdict is read at beside the dog's expected remaining life.

    ALREADY SETTLED HERE, graded MEASURED, in hsa_escape_audit.ROUTE_11_THE_DOG_RUNS_OUT_OF_LIFE:
    mean age at diagnosis 9.6 years against breed medians of 10.3 (German Shepherd), ~11.75 (Golden
    Retriever) and 12.0 (Labrador), so ten years from diagnosis needs the dog to reach about 20,
    roughly double the breed median and beyond the oldest animal in the VetCompass German Shepherd
    cohort (17.0 years). The record already states the conclusion the relay is reaching for: the
    3,650-day horizon is a CONSERVATIVE PROXY FOR CURE, and the reachable form of the user's goal is
    "no recurrence for the rest of the dog's life", which at 9.6 years is 0.7 to 2.4 years, or 4 to
    7 with the early-detection lead the user assumes.

    WHAT IS NEW, and it converts the horizon from an assumption into a non-issue: THE CURVE IS FLAT
    AFTER YEAR FIVE. Free of tumour death at 1.5 / 2 / 3 / 5 / 10 years runs
    0.936 / 0.891 / 0.737 / 0.657 / 0.656 under this line's own attribution, and
    0.893 / 0.794 / 0.493 / 0.390 / 0.390 with the attribution swept. Reading at five years instead
    of ten changes the figure by ONE THOUSANDTH. So the lines using different horizons do not
    disagree about anything measurable here, and that is shown rather than argued.

    A CONFIRMING FIGURE FOUND TONIGHT, independent of the cohort already on the record: in 138 dogs
    undergoing splenectomy across 83 US referral hospitals the median age was 10.1 years and median
    weight 31.5 kg (Polly 2026, PMID 41919143, 10.3389/fvets.2026.1788740). And the usual age at
    death for a large breed is 8.0-10.8 years (Waters 2009, PMID 19732047,
    10.1111/j.1474-9726.2009.00513.x, the Rottweiler longevity cohort), where removal of the ovaries
    in the first four years ERASES the female survival advantage -- which bears directly on this
    line's standing assumption that the dog is neutered: the lower end of that range is the one that
    applies.

THE GUARDS. The soft tissue line found a guard that raised correctly, was called in two tests
proving it bites, and in no production path. Census below.
"""
from __future__ import annotations

import ast
import collections
import pathlib


SURVIVAL_BY_HORIZON = {
    "attributed to the dosing window (this line)":
        {1.5: 0.936, 2.0: 0.891, 3.0: 0.737, 5.0: 0.657, 10.0: 0.656},
    "attribution swept U(0,1)":
        {1.5: 0.893, 2.0: 0.794, 3.0: 0.493, 5.0: 0.390, 10.0: 0.390},
}

THE_HORIZON_IS_NOT_A_LIVE_ASSUMPTION = {
    "the_model_horizon": "3,650 days, 9.99 years (hsa_horizon.HORIZON).",
    "the_dog": "median 10.1 years at splenectomy (Polly 2026, PMID 41919143); mean 9.6 at diagnosis "
               "in the cohort already on this line's record; large-breed usual age at death 8.0-10.8 "
               "years (Waters 2009, PMID 19732047).",
    "so_ten_years_from_treatment_SUPERSEDED_2026_12_31": "age is not a factor in the search (Wes). "
                                                         "This sentence is struck as a reason the "
                                                         "bar is soft; what survives on its own "
                                                         "evidence is the next field, which depends "
                                                         "on no lifespan figure.",
    "so_ten_years_from_treatment": "SUPERSEDED. requires roughly a twenty-year-old dog, about double the breed "
                                   "median. It is unreachable for reasons that have nothing to do "
                                   "with this tumour, which is why the record already calls the "
                                   "horizon a conservative proxy for cure rather than a survival "
                                   "target.",
    "and_it_costs_nothing": "5 years and 10 years give the same answer to within 0.001, because "
                            "everything that fails has failed by year three. Shortening the horizon "
                            "to match another line would change no figure on this one.",
    "the_bar_is_the_user_s_and_is_not_changed_here": "the user set '10+ years of durability' in his "
                                                     "own words. Nothing here relaxes it. What is "
                                                     "reported is that the bar, read literally as "
                                                     "ten more years of life, exceeds the animal's "
                                                     "natural lifespan, and that read as cure it is "
                                                     "met in 0.656 of the space and settled by year "
                                                     "five.",
    "the_defect_this_relay_exposed": "remaining_natural_lifespan() has NO PRODUCTION CALLER. The "
                                     "arithmetic was done, written up and graded MEASURED, and no "
                                     "code path consumes it -- so competing all-cause mortality is "
                                     "not carried anywhere, which the record itself says it should "
                                     "be. Same family as the labelled bound nothing read.",
}


def guard_census() -> dict:
    """Every function on this line that raises, and whether anything outside the tests calls it."""
    root = pathlib.Path(__file__).parent
    raisers = {}
    for f in sorted(root.glob("hsa_*.py")):
        for node in ast.walk(ast.parse(f.read_text())):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                if any(isinstance(x, ast.Raise) for x in ast.walk(node)):
                    raisers[(f.name, node.name)] = sum(
                        1 for x in ast.walk(node) if isinstance(x, ast.Raise))
    calls: collections.Counter = collections.Counter()
    for f in sorted(root.glob("*.py")):
        for node in ast.walk(ast.parse(f.read_text())):
            if isinstance(node, ast.Call):
                fn = node.func
                name = fn.attr if isinstance(fn, ast.Attribute) else (
                    fn.id if isinstance(fn, ast.Name) else None)
                if name:
                    calls[name] += 1
    uncalled = sorted(f"{m}:{fn}" for (m, fn) in raisers if calls[fn] == 0)
    return {"functions_that_raise": len(raisers),
            "with_no_production_caller": len(uncalled),
            "uncalled": uncalled}


THE_DISTINCTION_THAT_MAKES_THE_CENSUS_USEFUL = {
    "finding": "47 functions on this line raise, and 16 have no caller outside the tests. Reporting "
               "16 defects would be wrong.",
    "why": "A RAISE ON BAD INPUT IS NOT A GUARD. Most of the sixteen are helper functions that "
           "reject a negative dose or an unknown breed, and an uncalled helper is dead code, not an "
           "unenforced check. A GUARD is a check written to catch a defect CLASS, and the question "
           "the relay is really asking is whether the thing it protects is scored.",
    "the_guards_proper_on_this_line_and_their_callers": {
        "hsa_deterministic_closure.validate_reach_is_explicit": "called in production",
        "hsa_deterministic_closure.reaches": "called 7x, and it is the matrix itself",
        "hsa_horizon.validate_event_kinds": "called in production",
        "hsa_net_survival.treatment_mortality (the compounding raise)": "called 5x",
        "hsa_backtest._instrumented (the moved-anchor raise)": "called in production",
    },
    "the_two_that_matter": "hsa_escape_audit.remaining_natural_lifespan, whose whole analysis is "
                           "graded MEASURED and consumed nowhere (see above), and "
                           "hsa_deterministic_closure.failing_conditions, which has no caller "
                           "because it is the STALE LAYER -- already disclosed in "
                           "hsa_routes.STALE_LAYER and deliberately not silently edited. An "
                           "uncalled function that the record NAMES as uncalled is not the same "
                           "defect as one nobody noticed.",
    "the_general_form": "the family now has five shapes on this project: a labelled bound nothing "
                        "consumed, an audit reading a different list than the solver, a guard that "
                        "could not fail, a guard with no caller, and -- this line's own -- a cap in "
                        "one module and the quantity it caps in another with no call between them. "
                        "All five are the same question: DOES THIS FIELD REACH A NUMBER.",
}


THE_SCOPE_LIMIT_ON_THE_LOG_KILL_CHECK = {
    "the_relay": "the log-kill check is right where the quantity is a KILL RATE against growth; "
                 "where it is already a MEASURED outcome proportion over years, replacing it trades "
                 "a measurement for assumptions about burden, doubling time and fractional kill "
                 "that no series supplies.",
    "where_it_applies_here": "every margin in hsa_optimize and every rate in hsa_horizon is a kill "
                             "rate against growth, so the check applies to all of them -- which is "
                             "why hsa_log_kill could be computed at all.",
    "where_it_must_NOT_be_applied_here": "the operations. The splenectomy and the pericardectomy are "
                                         "all-or-nothing compartment effects with measured outcome "
                                         "proportions (20 of 23 discharged, 175 days with adjuvant "
                                         "chemotherapy against 42), and converting either into a log "
                                         "kill would substitute assumptions for the measurement. "
                                         "hsa_log_kill.EFFECT_KINDS already separates them.",
}


def audit() -> dict:
    g = guard_census()
    return {
        "five_year_and_ten_year_agree_within": round(
            abs(SURVIVAL_BY_HORIZON["attributed to the dosing window (this line)"][5.0]
                - SURVIVAL_BY_HORIZON["attributed to the dosing window (this line)"][10.0]), 4),
        "horizon_already_settled_in": "hsa_escape_audit.ROUTE_11_THE_DOG_RUNS_OUT_OF_LIFE",
        "functions_that_raise": g["functions_that_raise"],
        "with_no_production_caller": g["with_no_production_caller"],
        "guards_proper_without_a_caller": [
            "hsa_escape_audit.remaining_natural_lifespan",
            "hsa_deterministic_closure.failing_conditions (disclosed as stale)",
        ],
    }
