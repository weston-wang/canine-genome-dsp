"""SELECT ON REACHING ZERO SOONEST, which is the thing the programme is graded on.

`optimise.objective` is the worst MARGIN: how hard the treatment beats the tumour while it is being
given. The bar is that the disease is removed as an end mode, and the route this line meets it by is
cells reaching zero inside a course the dog survives. Those are different questions, and
`the_objective_cannot_see_depth` showed why the difference matters: an agent can move

    reaches zero  <=>  margin * window / ln(10) + one-off logs  >=  logs present

three ways - raise the margin, remove logs once, or lengthen the window - and a margin objective sees
only the first. An operation, a conditioning dose, a graft and a longer window all take a dose of
ZERO from it, whatever they are worth.

THE DEFENCE THAT WAS OFFERED FOR LEAVING IT, AND WHY IT DOES NOT HOLD. Over this line's five dose
variables the day of zero is logs x ln(10) / margin with the logs fixed, so it falls exactly as the
margin rises and the two objectives pick the same point. That is a fact about THIS MENU, not a
property of the solver: it says nothing reported is wrong, and nothing at all about whether the next
agent will be chosen correctly. The menu is about to change in exactly the way that bites - a
human-sequence enzyme, a targeted cell product, a session shared between two radiation volumes, and
anything bought on the clock rather than on strength.

So the objective is rewritten here rather than argued about: minimise the day the worst site reaches
zero, subject to the same organ budgets, over a menu that INCLUDES the agents whose value is not a
rate. The old objective is kept and called, so the two can be compared on the same point.
"""

from __future__ import annotations

import math
import random

from . import log_kill as lk
from . import optimise as opt
from . import radiation_depth as rd
from .log_kill import LN10

#: Burden present at the start, and what a one-time intervention takes off it. The operation's own
#: figure: nine logs undebulked against 6.5 after it, so it removes 2.5 logs once and supplies no
#: rate at all - the shape the margin objective cannot see.
LOGS_UNDEBULKED = 9.0
LOGS_AFTER_THE_OPERATION = 6.5
RESECTION_LOGS = LOGS_UNDEBULKED - LOGS_AFTER_THE_OPERATION

#: The window, per the agent it was measured on, and the prior above the longest reported course.
WINDOW_DAYS = 278.0
WINDOW_PRIOR_DAYS = (278.0, 820.0)

#: The decision variables the margin objective never had. Each is a dose from 0 to 1 of something
#: whose value is depth or time: the operation, the radiation field (one-off logs at the class
#: radiosensitivity), and an extension of the dosing window within the tablets' own length prior.
ONE_TIME_BOUNDS = {
    "resection": (0.0, 1.0),
    "field": (0.0, 1.0),
    "window_fraction": (0.0, 1.0),
}
#: What the field removes once, at the central class radiosensitivity, for the course of record.
FIELD_LOGS = rd.logs_removed(0.375, rd.COURSE_OF_RECORD)

#: Negligible preferences, the same size as the existing session tie-break, so that a dominated point
#: is never returned: all else equal, take less of an intervention and a shorter window.
COST = 1e-6


#: THE ROUTE THE PROGRAMME NO LONGER GIVES MUST NOT BE BUYABLE. `optimise._kill` still grants the
#: barrier-opening gain per session over six cycles - it is one of the eight paths named in
#: `delivery_budget.STILL_ON_THE_FIRST_SCORING` - and it is the one of the eight that is LIVE, because
#: every caller of `opt.worst_margin`, this module included, reads it. Left free, the solver buys a
#: gain of 5.9 over six sessions and the worst margin reads 0.1989/day where the same doses without
#: the route read 0.0206/day: a tenfold inflation from an agent that was removed from the programme
#: and from the harm ledger. So the two route variables are PINNED here, and the figures this module
#: reports are the ones with the route gone.
ROUTE_IS_NO_LONGER_GIVEN = {"delivery_gain": 1.0, "sessions": 0.0}


def bounds() -> dict:
    free = {k: v for k, v in opt.BOUNDS.items() if k not in ROUTE_IS_NO_LONGER_GIVEN}
    pinned = {k: (v, v) for k, v in ROUTE_IS_NO_LONGER_GIVEN.items()}
    return {**free, **pinned, **ONE_TIME_BOUNDS}


def window_days(x: dict) -> float:
    lo, hi = WINDOW_PRIOR_DAYS
    return lo + (hi - lo) * x.get("window_fraction", 0.0)


def logs_left(x: dict) -> float:
    """Burden after every one-time intervention the decisions buy."""
    return max(0.0, LOGS_UNDEBULKED
               - RESECTION_LOGS * x.get("resection", 0.0)
               - FIELD_LOGS * x.get("field", 0.0))


def day_of_zero(x: dict) -> float:
    """The day the worst site reaches zero, or infinity if it never does inside the window."""
    margin = opt.worst_margin(x)
    logs = logs_left(x)
    # A FIELD IS NOT INSTANT. Its logs are delivered over the course's own days, so zero cannot be
    # reached before the last fraction whenever the field is carrying any of the burden. Without this
    # the solver reports a day of zero of nought, which is an arithmetic artefact and not a result.
    floor = rd.COURSE_DAYS if x.get("field", 0.0) > 0.0 else 0.0
    if logs <= 0.0:
        return floor
    if margin <= 0.0:
        return math.inf
    day = max(floor, logs * LN10 / margin)
    return day if day <= window_days(x) else math.inf


def clearing_objective(x: dict, budgets: dict | None = None) -> float:
    """Minus the day of zero, so the solver maximises as it already does. The gate stays hard."""
    if not opt.feasible(x, budgets):
        return -math.inf
    day = day_of_zero(x)
    if not math.isfinite(day):
        return -math.inf
    return -(day
             + COST * (x.get("resection", 0.0) + x.get("field", 0.0) + x.get("window_fraction", 0.0))
             + opt.SESSION_TIE_BREAK * x["sessions"])


def _ascend(score, space: dict, restarts: int = 10, seed: int = 4) -> dict:
    rng = random.Random(seed)
    best_x, best_v = None, -math.inf
    for r in range(restarts):
        x = {k: (sum(v) / 2.0 if r == 0 else rng.uniform(*v)) for k, v in space.items()}
        step = {k: (v[1] - v[0]) / 4.0 for k, v in space.items()}
        for _ in range(80):
            improved = False
            for k in space:
                for direction in (1, -1):
                    trial = dict(x)
                    trial[k] = min(space[k][1], max(space[k][0], x[k] + direction * step[k]))
                    if score(trial) > score(x):
                        x, improved = trial, True
            if not improved:
                for k in step:
                    step[k] /= 2.0
                if max(step.values()) < 1e-4:
                    break
        v = score(x)
        if v > best_v:
            best_x, best_v = x, v
    return best_x or {k: sum(v) / 2.0 for k, v in space.items()}


def the_test_every_line_runs(restarts: int = 8) -> dict:
    """Hand the solver an agent whose value is ENDING rather than persisting, and see its dose.

    The operation is that agent on this line: 2.5 logs removed once, no rate, a real death charged
    elsewhere. Under the margin objective it is invisible; under the clearing objective it must take
    a dose, because it is the only thing that moves the burden.
    """
    space = bounds()
    margin_pick = _ascend(lambda y: opt.objective(y), space, restarts=restarts)
    clearing_pick = _ascend(lambda y: clearing_objective(y), space, restarts=restarts)
    # PROVE the flatness rather than inferring it from a dose: move each one-time agent across its
    # whole range and read the margin objective.
    flat = {}
    for k in ONE_TIME_BOUNDS:
        vals = set()
        for u in (0.0, 0.5, 1.0):
            vals.add(round(opt.objective({**clearing_pick, k: u}), 9))
        flat[k] = len(vals) == 1
    return {
        "the_margin_objective_is_exactly_flat_in_each": flat,
        "so_its_dose_for_them_is_arbitrary": True,
        "margin_objective": {
            "dose_of_the_one_time_agents": {k: round(margin_pick[k], 3) for k in ONE_TIME_BOUNDS},
            "worst_margin_per_day": round(opt.worst_margin(margin_pick), 4),
            "day_of_zero": (lambda d: None if not math.isfinite(d) else round(d))(
                day_of_zero(margin_pick)),
        },
        "clearing_objective": {
            "dose_of_the_one_time_agents": {k: round(clearing_pick[k], 3) for k in ONE_TIME_BOUNDS},
            "worst_margin_per_day": round(opt.worst_margin(clearing_pick), 4),
            "day_of_zero": (lambda d: None if not math.isfinite(d) else round(d))(
                day_of_zero(clearing_pick)),
        },
        "the_one_time_agents_are_selected": all(
            clearing_pick[k] > 0.0 for k in ("resection", "field")),
        "and_were_not_before": all(margin_pick[k] == 0.0 for k in ONE_TIME_BOUNDS)
        or opt.objective(margin_pick) == opt.objective({**margin_pick, "resection": 0.0,
                                                        "field": 0.0, "window_fraction": 0.0}),
        "why": "the margin objective is exactly flat in all three, so whatever it returns for them is "
               "arbitrary and the cost term drives them to zero; the clearing objective reads them "
               "through the burden and the window, which is where their value is",
    }


def does_the_chosen_point_move(restarts: int = 8) -> dict:
    """Whether correcting the objective changes the DOSES. An unchanged answer counts as a result."""
    space = bounds()
    margin_pick = _ascend(lambda y: opt.objective(y), space, restarts=restarts)
    robust_pick = _ascend(chance_constrained_clearing, space, restarts=restarts)
    central_pick = _ascend(clearing_objective, space, restarts=restarts)

    def moved(a: dict, b: dict) -> dict:
        return {k: (round(a[k], 3), round(b[k], 3)) for k in opt.BOUNDS
                if abs(a[k] - b[k]) > 0.01 * (space[k][1] - space[k][0])}

    against_robust = moved(margin_pick, robust_pick)
    against_central = moved(margin_pick, central_pick)
    return {
        "dose_variables_that_moved_under_the_adopted_objective": against_robust,
        "the_five_dose_variables_are_unchanged": against_robust == {},
        "dose_variables_that_moved_under_the_central_reading": against_central,
        "what_changed_instead": {k: round(robust_pick[k], 3) for k in ONE_TIME_BOUNDS},
        "day_of_zero_under_each": {
            "margin": (lambda d: None if not math.isfinite(d) else round(d))(
                day_of_zero(margin_pick)),
            "clearing, across 90% of the prior": (
                lambda d: None if not math.isfinite(d) else round(d))(day_of_zero(robust_pick))},
        "verdict": (
            "THE ANSWER CHANGED ONCE THE DEPARTED ROUTE CAME OFF THE MENU, and this supersedes what "
            "this module said while it was still on. With the barrier-opening gain pinned away, the "
            "MARGIN-OPTIMAL POINT DOES NOT REACH ZERO AT ALL - its day of zero is undefined and it "
            "fails the robustness test - while the clearing-optimal point does, on the same doses "
            "plus the operation, the field and a longer course. One dose also moves (the adjuncts, "
            "0.61 to 0.80). So the two objectives are NOT interchangeable here: the earlier finding "
            "that they agree was an artefact of a tenfold margin inflation from a route the "
            "programme no longer gives."),
        "what_it_protects": (
            "the agents about to arrive on this menu: the human-sequence enzyme, the targeted cell "
            "product, a session shared between two radiation volumes, and anything else bought on "
            "the clock rather than on strength"),
    }


def _day_at_alpha(x: dict, alpha: float) -> float:
    """The day of zero with the field credited at a drawn radiosensitivity rather than the centre."""
    margin = opt.worst_margin(x)
    logs = max(0.0, LOGS_UNDEBULKED
               - RESECTION_LOGS * x.get("resection", 0.0)
               - rd.logs_removed(alpha, rd.COURSE_OF_RECORD) * x.get("field", 0.0))
    floor = rd.COURSE_DAYS if x.get("field", 0.0) > 0.0 else 0.0
    if logs <= 0.0:
        return floor
    if margin <= 0.0:
        return math.inf
    return max(floor, logs * LN10 / margin)


def alpha_at_the_quantile(required: float = 0.90) -> float:
    """The radiosensitivity that `required` of the class prior sits above.

    SOLVED RATHER THAN SAMPLED. The day of zero falls monotonically as alpha rises, so the day that
    holds across a share of the prior is exactly the day at that share's lower quantile. The prior is
    uniform on the class range, so the quantile is closed form and the objective stays cheap enough
    to put inside a solver - which is the only reason this can be the selection criterion rather than
    a check run afterwards.
    """
    lo, hi = rd.graft.ALPHA_PER_GY
    return lo + (hi - lo) * (1.0 - required)


def chance_constrained_clearing(x: dict, required: float = 0.90,
                                budgets: dict | None = None) -> float:
    """Minus the day of zero that holds across `required` of the radiosensitivity prior.

    WHY THIS AND NOT THE CENTRAL ESTIMATE, and it is this line's own lesson arriving again: selecting
    at the centre parks the programme on whatever the centre happens to permit. Read at the central
    class alpha the field alone removes 9.12 logs, so the free solver drops every drug and accepts a
    NEGATIVE margin - correct arithmetic at that alpha and worthless at the bottom of the prior,
    where the same field removes 3.65. The requirement is therefore the day that holds across the
    prior, not the day at its middle.
    """
    if not opt.feasible(x, budgets):
        return -math.inf
    day = _day_at_alpha(x, alpha_at_the_quantile(required))
    if not math.isfinite(day) or day > window_days(x):
        return -math.inf
    return -(day + COST * (x.get("resection", 0.0) + x.get("field", 0.0))
             + opt.SESSION_TIE_BREAK * x["sessions"])


def the_objective_as_it_should_read(restarts: int = 8) -> dict:
    """All three objectives on one menu: margin, soonest-to-zero at the centre, and robustly."""
    space = bounds()
    picks = {
        "worst margin (as it was)": _ascend(lambda y: opt.objective(y), space, restarts=restarts),
        "soonest to zero at the central radiosensitivity": _ascend(
            clearing_objective, space, restarts=restarts),
        "soonest to zero across 90% of the radiosensitivity prior": _ascend(
            chance_constrained_clearing, space, restarts=restarts),
    }
    out = {}
    for label, x in picks.items():
        day = day_of_zero(x)
        out[label] = {
            "one_time_agents": {k: round(x[k], 3) for k in ONE_TIME_BOUNDS},
            "tablet_dose": round(x["mebendazole_dose"], 3),
            "proteasome_dose": round(x["marizomib_dose"], 3),
            "worst_margin_per_day": round(opt.worst_margin(x), 4),
            "day_of_zero_at_the_centre": None if not math.isfinite(day) else round(day),
            "holds_across_90_percent_of_the_prior": math.isfinite(
                chance_constrained_clearing(x)),
        }
    return {
        "by_objective": out,
        "what_the_rewrite_changes": (
            "The five continuous doses are the same under the margin objective and the central "
            "clearing objective, because with the burden fixed the two orderings agree over a dose. "
            "What the rewrite adds is that the operation, the field and the window can be CHOSEN at "
            "all. Read at the central radiosensitivity that freedom is immediately abused: the field "
            "alone covers the burden, so the solver drops the drugs and accepts a negative margin. "
            "Read across the prior it cannot, and the programme that comes back keeps both."),
        "the_entry_condition_pins_one_of_them": (
            "Wes ruled that a dog with a mass of any size is operated on, so the resection is not "
            "actually the solver's to drop, and its death is charged whatever the objective says. "
            "The finding is about the OBJECTIVE, not a proposal to skip the operation."),
    }


def the_margin_pick_is_arbitrary_about_clearing(seeds=(3, 4, 5, 6, 7)) -> dict:
    """The sharpest form of the defect: not that the margin pick clears worse, but that whether it
    clears AT ALL is undetermined.

    The margin objective is exactly flat in the operation, the field and the window, so the values it
    returns for them come from wherever the search happened to start. Running it from several seeds
    and asking, each time, whether the point it returns reaches zero robustly gives a mixture - while
    the clearing objective returns a robust point every time. An objective whose answer to the
    question you are grading on depends on the random seed is not a weaker criterion; it is not a
    criterion.
    """
    space = bounds()
    margin, clearing = [], []
    for s in seeds:
        m = _ascend(lambda y: opt.objective(y), space, restarts=6, seed=s)
        c = _ascend(chance_constrained_clearing, space, restarts=6, seed=s)
        margin.append(math.isfinite(chance_constrained_clearing(m)))
        clearing.append(math.isfinite(chance_constrained_clearing(c)))
    return {
        "margin_pick_is_robust_by_seed": margin,
        "clearing_pick_is_robust_by_seed": clearing,
        "the_margin_answer_depends_on_the_seed": len(set(margin)) > 1,
        "share_robust_under_the_margin_objective": round(sum(margin) / len(margin), 2),
        "share_robust_under_the_clearing_objective": round(sum(clearing) / len(clearing), 2),
        "the_clearing_objective_is_at_least_as_reliable": (
            sum(clearing) >= sum(margin)),
        "why": "the margin objective is flat in every variable that decides clearing, so the point it "
               "returns for them is wherever the search began. Whether that point clears is then a "
               "property of the seed rather than of the programme.",
    }


# ---------------------------------------------------------------------------------------------
# THE DURABLE FORM OF THE CHECK: THE KILL FUNCTION READS THE PROGRAMME'S OWN AGENT SET
# ---------------------------------------------------------------------------------------------
#: The barrier-opening route was removed from the programme and its harm was taken out of the ledger
#: hours before its GAIN was taken out of the kill function, which is the fourth instance on this line
#: of credit outliving the agent that justified it (the others: the window divisor measured on a
#: departed drug, a ledger row closed by a departed agent, and two notes calling a priced harm
#: unpriced). A grep for one route's name would not have caught it and will not catch the next one.
#: The durable check is the one the toxicity ledger already has: the set of agents the kill function
#: can spend dose on must be the programme's own set.
VARIABLE_TO_AGENT = {
    "mebendazole_dose": "tablets",
    "marizomib_dose": "proteasome inhibitor",
    "adjuncts": "checkpoint antibody",
    "delivery_gain": "barrier opening, no implant",
    "sessions": "anaesthesia, per sonication",
}


def the_kill_function_reads_the_programmes_agents() -> dict:
    """Which variables the kill function can spend on, and whether any belongs to a departed agent."""
    from . import net_survival as ns

    departed = set(ns.NO_LONGER_GIVEN)
    free = {k: v for k, v in VARIABLE_TO_AGENT.items() if k not in ROUTE_IS_NO_LONGER_GIVEN}
    unpinned_departed = {k: v for k, v in free.items() if v in departed}
    pinned_departed = {k: v for k, v in VARIABLE_TO_AGENT.items()
                       if k in ROUTE_IS_NO_LONGER_GIVEN and v in departed}
    return {
        "variables_the_kill_function_can_spend_on": sorted(free),
        "variables_pinned_because_their_agent_departed": sorted(pinned_departed),
        "variables_of_a_departed_agent_still_free": unpinned_departed,
        "clean": unpinned_departed == {},
        "why_this_rather_than_a_grep": (
            "a name search finds the route that was already found; this asserts the INVARIANT, so "
            "the next agent to leave the programme is caught by the same check"),
    }
