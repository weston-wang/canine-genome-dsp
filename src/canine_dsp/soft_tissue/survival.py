"""Competing risks, and whether a programme is worth what it costs.

The dog this line treats is about ten and a half years old and most dogs with this disease die of
something else, so survival is not the tumour's curve alone. Four risks run at once:

1. death from something else, from the published life table at this dog's age;
2. death after a local recurrence that is not controlled;
3. death after spread;
4. death caused by the treatment, per anaesthetic episode and per agent, each with its own
   denominator, from `toxicity.treatment_mortality`.

A programme is scored on NET SURVIVAL against standard care across the WHOLE curve, not at one
late point. A programme that kills more dogs early than the disease would is rejected whatever it
does to the tumour, and the curve is reported point by point so that an early deficit cannot hide
behind a late gain.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from . import evidence as ev
from . import toxicity as tx

# Where the curve is read. 3650 days is not among them on purpose, and the reason is the project's
# shared wording rather than a bar of this line's own: see HORIZON_WHY.
CURVE_DAYS = (30, 90, 180, 365, 730, 1095, 1825)
HORIZON_WHY = (
    "TEN YEARS IS A CONSERVATIVE TEST FOR CURE, NOT A PREDICTION OF TEN MORE YEARS OF LIFE. The "
    "reachable form of the goal is no recurrence for the rest of the dog's life, and ten years is "
    "the conservative test of it. A dog of this age has a published life expectancy of 3.28 years "
    "(95% CI 3.25-3.31), so a dog given ten more years would be twenty; the last point of this "
    "curve, 1825 days, is already past what the dog in the base case is expected to live. So this "
    "line reads THE SAME GOAL AT A REACHABLE HORIZON rather than holding itself to a different bar, "
    "which is what keeps it comparable with the other lines. What the horizon does NOT do is settle "
    "whether a closure survives it: see closure.HOW_LONG_THE_CLOSED_CASE_WAS_WATCHED and "
    "when_failure_shows(), which measure how much of the eventual failure has appeared by each "
    "point instead of asserting that the tail is small")


def when_failure_shows(outcome: "Outcome") -> dict[int, float]:
    """Share of the eventual LOCAL failure already shown at each curve point.

    Shown rather than asserted, because the obvious argument here is wrong: the measured 211-day
    median time to recurrence belongs to the UNTREATED arm, and reading it against a treated
    programme's horizon compares a quantity from one arm with a window from another.
    """
    return {day: float(np.median(
        1.0 - np.exp(-np.log(2.0) * day / np.maximum(outcome.median_local_days, 1.0))))
        for day in CURVE_DAYS}

# All-cause annual death probability from age 10 onward, from the life table.
LIFE_TABLE = {10: "life_table_death_probability_age_10", 11: "life_table_death_probability_age_11",
              12: "life_table_death_probability_age_12", 13: "life_table_death_probability_age_13",
              14: "life_table_death_probability_age_14", 15: "life_table_death_probability_age_15"}
OTHER_CAUSE_MULTIPLIER = (0.7, 1.0)
OTHER_CAUSE_WHY = (
    "the life table is ALL-cause, so it already contains the dogs that died of this tumour; the "
    "multiplier removes that overlap. Its top end, 1.0, charges the whole table to other causes, "
    "which is the conservative end for a competing risk")

# What a failure costs, derived from the two series that report both failures and causes of death.
DEATH_AFTER_LOCAL_RECURRENCE = (0.62, 1.00)
DEATH_AFTER_LOCAL_RECURRENCE_WHY = (
    "lower end: in first-opinion practice 18 of 104 dogs died of the tumour against 29 that "
    "recurred locally (Chase 2009), so at most 18 of 29 recurrences were fatal. Upper end: in the "
    "referral series 25 of 75 died of the tumour while 11 recurred and 13 spread (Kuntz 1997), "
    "which is only consistent with nearly every failure being fatal")
DEATH_AFTER_SPREAD = (0.90, 1.00)
DEATH_AFTER_SPREAD_WHY = (
    "no salvage of spread is measured in this disease; a review of advanced and metastatic disease "
    "of this family states the benefit of systemic chemotherapy is minimal (Borgatti 2020)")

# When a failure shows. Medians in days, from the measured times to recurrence and to spread.
TIME_TO_LOCAL_FAILURE = {"I": 1064.0, "II": 358.0, "III": 398.0}
TIME_TO_LOCAL_FAILURE_WHY = (
    "grade II from the 27 dogs whose tumour recurred (median 358 days); grade III from the "
    "ischiatic series with incomplete margins (398 days); grade I from the large low-grade series, "
    "whose median follow-up was 1064 days with 2 of 39 recurring, so its time to failure is at "
    "least that and is used as such")
# A TRANSFER, with its direction, not a group measurement. 158.5 days is the median time to node
# or lung spread in the ONE TISSUE TYPE that reports it, and that type is the most aggressive in the
# pool, so it is a FLOOR for the group and not its centre. The group's own disease-free intervals
# are far longer: 724 days in 39 grade III dogs (Selting 2005) and a median not reached, mean 1581
# days, in 41 irradiated high-grade dogs (Crownshaw 2020). Carried as a range from that floor to the
# group's own interval. Until 2026-12-31 the floor was used as the group value, which made the
# COMPARATOR die of spread inside the first year and inflated every margin over standard care.
TIME_TO_SPREAD_RANGE = (158.5, 724.0)
TIME_TO_SPREAD = 158.5          # kept: the floor, named where the floor is what is wanted
TIME_TO_SPREAD_WHY = (
    "median time to node or lung spread in the tissue type that reports it, which is the most "
    "aggressive type in the pool; a FLOOR for the group, swept to the group's own disease-free "
    "interval of 724 days")
RADIATION_DELAYS_FAILURE = 700.0 / 358.0
RADIATION_DELAYS_FAILURE_WHY = (
    "median time to local recurrence after an operation and radiation was 700 days (McKnight 2000) "
    "against 358 without it, so radiation moves the time as well as the probability")


# THE ONE MEASURED SURVIVAL CURVE FOR AN ARM THIS LINE ALSO SCORES, and the only calibration this
# layer has. 41 dogs, high grade, incompletely excised, definitive-intent radiation -- which is
# exactly STANDARD_NO_ROOM at grade III -- with 1-, 3- and 5-year survival of 85, 43 and 18 per cent
# (Crownshaw 2020, PMID 32176583). Every closure figure in this line is calibrated against a measured
# arm; until 2026-12-31 the SURVIVAL layer, which is where the mortality constraint lives, was not
# calibrated against anything, and checking it is what found the spread-timing fault above.
MEASURED_COMPARATOR_CURVE = {365: 0.85, 1095: 0.43, 1825: 0.18}
MEASURED_COMPARATOR_ARM = ("marginal_excision", "definitive_radiation")
MEASURED_COMPARATOR_WHY = (
    "the arm has to match or the check is not a check: these are dogs whose tumour was cut through "
    "and who then had a full course of radiation, at high grade, which is the state and the "
    "programme this line calls standard care where no width of margin is available")


@dataclass(frozen=True)
class Outcome:
    """What a programme produces, as draws over the joint space."""
    local_failure: np.ndarray      # probability the local compartment still holds live tumour
    distant_failure: np.ndarray    # probability of spread
    treatment_death: np.ndarray    # probability the treatment kills the dog
    median_local_days: np.ndarray
    median_distant_days: np.ndarray


def other_cause_survival(days: float, rng: np.random.Generator, n: int,
                         start_age: float = 10.6) -> np.ndarray:
    """Survival of everything that is not this tumour, from the life table, walked year by year."""
    mult = rng.uniform(*OTHER_CAUSE_MULTIPLIER, n)
    alive = np.ones(n)
    remaining = days
    age = start_age
    while remaining > 0:
        year = min(int(np.floor(age)), max(LIFE_TABLE))
        q = ev.figure(LIFE_TABLE[year]).central()
        step = min(remaining, 365.0 * (1.0 - (age - np.floor(age))))
        if step <= 0:
            step = min(remaining, 365.0)
        alive *= (1.0 - np.clip(q * mult, 0.0, 0.99)) ** (step / 365.0)
        remaining -= step
        age += step / 365.0
    return alive


def survival_curve(out: Outcome, rng: np.random.Generator) -> dict[int, np.ndarray]:
    """Probability the dog is alive at each point of the curve, all four risks running together."""
    n = len(out.local_failure)
    fatal_local = rng.uniform(*DEATH_AFTER_LOCAL_RECURRENCE, n)
    fatal_distant = rng.uniform(*DEATH_AFTER_SPREAD, n)
    curve: dict[int, np.ndarray] = {}
    for day in CURVE_DAYS:
        # a failure that has not yet shown cannot have killed the dog
        shown_local = 1.0 - np.exp(-np.log(2.0) * day / np.maximum(out.median_local_days, 1.0))
        shown_distant = 1.0 - np.exp(-np.log(2.0) * day / np.maximum(out.median_distant_days, 1.0))
        dead_local = out.local_failure * shown_local * fatal_local
        dead_distant = out.distant_failure * shown_distant * fatal_distant
        alive = (1.0 - out.treatment_death) * (1.0 - dead_local) * (1.0 - dead_distant)
        curve[day] = alive * other_cause_survival(day, rng, n)
    return curve


def net_survival(programme: Outcome, comparator: Outcome, rng: np.random.Generator,
                 seed: int = 11) -> dict[str, object]:
    """The whole curve of one programme against another, point by point.

    Both arms are drawn against the same stream of nuisance parameters, so the comparison is of the
    programmes and not of two different draws of the same unknowns.
    """
    a = survival_curve(programme, np.random.default_rng(seed))
    b = survival_curve(comparator, np.random.default_rng(seed))
    points = {}
    for day in CURVE_DAYS:
        diff = a[day] - b[day]
        points[day] = {
            "programme": float(np.median(a[day])),
            "comparator": float(np.median(b[day])),
            "difference": float(np.median(diff)),
            "share_of_the_space_where_the_programme_is_ahead": float(np.mean(diff > 0)),
        }
    behind = [d for d in CURVE_DAYS if points[d]["difference"] < 0]
    return {
        "points": points,
        "behind_at": behind,
        "ahead_everywhere": not behind,
        "worst_deficit": min((points[d]["difference"] for d in CURVE_DAYS), default=0.0),
    }


def outcome(local: np.ndarray, distant: np.ndarray, course: tx.Course, grade: str,
            rng: np.random.Generator, radiation: bool = False) -> Outcome:
    """Assemble an Outcome from a programme's failure probabilities and its own death ledger."""
    n = len(local)
    median_local = np.full(n, TIME_TO_LOCAL_FAILURE[grade])
    if radiation:
        median_local = median_local * RADIATION_DELAYS_FAILURE
    return Outcome(local_failure=local, distant_failure=distant,
                   treatment_death=tx.treatment_mortality(course, rng, n),
                   median_local_days=median_local,
                   median_distant_days=rng.uniform(*TIME_TO_SPREAD_RANGE, n))


def gate_bites_on(programme, comparator, course: tx.Course,
                  rng: np.random.Generator) -> dict[str, object]:
    """Hand it a programme that SHOULD be rejected and watch both halves of the gate reject it.

    Written as its own function because a cap in one module and the quantity it caps in another,
    with no call between them, is a defect this project has already found: the gate has to be shown
    to bite, not asserted to. Both halves are checked here, the whole-course budget and the net
    survival against standard care, because a programme can pass one and fail the other.
    """
    over_budget = not tx.passes(course, rng, 4000)["passes"]
    net = net_survival(programme, comparator, rng)
    behind = bool(net["behind_at"])
    return {
        "over_budget": over_budget,
        "behind_standard_care_at": tuple(net["behind_at"]),
        "the_gate_bites": over_budget or behind,
        "why": ("a programme is rejected when any organ's whole-course load passes the budget OR "
                "when it is behind standard care at any point of the curve. The second half is what "
                "stops a cap rejecting a treatment for the size of its trial, and it is the half "
                "that caught a sibling line being 8 points behind at 30 days"),
    }


WHAT_A_CURE_IS_WORTH_WHY = (
    "Price what a PERFECT CURE is worth in each state before arguing about any agent. Take the "
    "state's survival with the cancer gone outright against its survival under the programme as it "
    "stands, and the difference is the ENTIRE PRIZE available to any further treatment there, "
    "because every remaining death is from something else. Two uses. It says which of the twelve "
    "states are worth a drug argument at all, which is cheaper than adjudicating an agent's effect "
    "size and then discovering the state had nothing left to win. And it bounds a decision already "
    "on the record: an element that costs harm in every state to buy a closure in six of them is "
    "priced by what those six states had left, not by how much it moves a probability.")


AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH = (
    "WES, 2026-12-31: 'dont look at age as part of this, im saying that shouldnt be a factor in our "
    "search from the getgo'. Two uses of age look alike and only one is barred, so the line is drawn "
    "here rather than left to judgement.\n\n"
    "ALLOWED, because it is arithmetic on a measured cohort: using age to work out which of a "
    "cohort's deaths were from something other than this tumour. `other_cause_survival` walks an "
    "all-cause life table by age for exactly that, and without it the model would charge every "
    "death in the comparator series to the tumour. That is reading a measurement, not setting a "
    "goal.\n\n"
    "BARRED: using the resulting ceiling to decide WHAT IS WORTH DOING. Specifically, bounding what "
    "a cure is worth by how long the dog would otherwise live, ranking or deprioritising a state "
    "because its dogs are old, and any argument that ten years from a dog of this presentation age "
    "exceeds a natural lifespan. `what_a_cure_is_worth` computes a quantity of the barred kind: it "
    "is kept for reporting a CONSEQUENCE and may not be quoted as a reason to leave an agent out or "
    "to work on one state before another.\n\n"
    "UNAFFECTED: treatment mortality and the toxicity budget, which are computed in the real animal "
    "because the therapy cannot kill the patient.")

WHAT_THIS_STRUCK = (
    "One decision on this line rested on the barred form and is now withdrawn. The photodynamic "
    "element was left out, and the reason given as the STRONGER of the two was that the four states "
    "it closes at grades I and II are worth +0.0195 of two-year survival against a ceiling set by "
    "the dog's age. That argument is struck. THE DECISION SURVIVES ON THE TWO REASONS THAT DO NOT "
    "MENTION AGE: it passes the toxicity budget at 0.327 against 0.330, by under a third of a "
    "percentage point, and cuts the share of the swept space inside the budget from 43 per cent to "
    "33; and its severe-harm rate is the Jeffreys posterior of ZERO events in TEN dogs, the "
    "thinnest evidence behind any element in the catalogue, charged in all twelve states to buy a "
    "closure in six. Wes takes confidence where margin trades against confidence, which is the "
    "reason this decision was first taken on and is the reason it still stands.")


def what_a_cure_is_worth(prog, n: int = 6000, seed: int = 5) -> dict[str, object]:
    """Survival under standard care, under the programme, and with the cancer gone, per state.

    The cure keeps the programme's OWN death ledger, because curing the cancer does not make the
    operation free; so the ceiling it reports is the other-cause curve less treatment death, which
    is a property of the dog's age and not of the tumour.
    """
    from . import closure as cl
    rows = {}
    zero = np.zeros(n)
    for state in cl.ALL_STATES:
        els = prog.for_state(state)
        course = tx.Course(els, {})
        rad = any("radiation" in e for e in els)
        theta = np.random.default_rng(1301).uniform(*cl.THETA_RANGE, n)
        loc = cl.local_failure(prog, state, np.random.default_rng(1301), n, theta)
        dis = cl.distant_failure(prog, state, np.random.default_rng(1301), n, theta)
        care = cl.standard_care_for(state)
        care_els = care.for_state(state)
        sloc = cl.local_failure(care, state, np.random.default_rng(1301), n, theta)
        sdis = cl.distant_failure(care, state, np.random.default_rng(1301), n, theta)
        curves = {}
        for label, lo, di, co, rd in (
                ("standard_care", sloc, sdis, tx.Course(care_els, {}),
                 any("radiation" in e for e in care_els)),
                ("programme", loc, dis, course, rad),
                ("cancer_gone", zero, zero, course, rad)):
            o = outcome(lo, di, co, state.grade, np.random.default_rng(seed), rd)
            curves[label] = survival_curve(o, np.random.default_rng(11))
        row = {}
        for day in CURVE_DAYS:
            c, p, b = (float(np.median(curves[k][day]))
                       for k in ("standard_care", "programme", "cancer_gone"))
            row[day] = {"standard_care": c, "programme": p, "cancer_gone": b,
                        "prize_left_to_any_further_treatment": b - p,
                        "whole_pot_over_standard_care": b - c}
        rows[state.label()] = row
    order = sorted(rows, key=lambda s: -rows[s][730]["prize_left_to_any_further_treatment"])
    return {
        "by_state": rows,
        "most_to_win_at_two_years": order[0],
        "least_to_win_at_two_years": order[-1],
        "ceiling_with_the_cancer_gone": {d: rows[order[0]][d]["cancer_gone"] for d in CURVE_DAYS},
        "why": WHAT_A_CURE_IS_WORTH_WHY,
    }


WHAT_THE_MEASURED_CURVE_CAN_AND_CANNOT_BOUND = {
    "closure.THETA_RANGE": (
        "CANNOT, and the reason is structural rather than a shortage of data. Additivity needs TWO "
        "OR MORE ratios to act on, and the measured comparator arm has one: the operation sets the "
        "BASE, read from the cut-through arm, and radiation is the only ratio composed onto it. "
        "Pinned anywhere from 0 to 1 the comparator curve is identical to three decimals. A "
        "two-element arm where one element sets the base has no additivity to sweep."),
    "closure.ANTHRACYCLINE_PRIOR": (
        "CANNOT be bounded by this curve, because the comparator arm does not contain the drug. It "
        "is already bounded as tightly as its own data allow, by a power calculation rather than a "
        "sweep: against the observed 10 of 41 in arms of 16 and 25 dogs, a true halving of "
        "metastasis would reach significance in 12 per cent of such trials and a 40 per cent "
        "increase in 8 per cent, so the two canine nulls exclude almost nothing inside 0.5 to 1.5. "
        "The data have already spoken here and what they say is that the range stands."),
    "survival.DEATH_AFTER_SPREAD": (
        "CAN, DIRECTIONALLY, and this is the one that pays. It is in the comparator arm, so the "
        "measurement speaks to it. Swept against the curve the fit improves MONOTONICALLY as it "
        "falls: worst ratio 0.603 at 1.00, 0.641 at the declared 0.90, and 0.870 at 0.30. So THE "
        "DECLARED RANGE 0.90 TO 1.00 IS THE WORST-FITTING END OF THE WHOLE PLAUSIBLE INTERVAL, "
        "which the record could not say before and which matters because this bound runs against "
        "the comparator. But the fit NEVER CLOSES, even at 0.30, and that is the reason not to move "
        "it: a residual that survives the whole sweep says something else in the layer is also too "
        "harsh, so lowering this one to fit would be tuning one parameter to absorb another's "
        "error. The measurement bounds it and does not identify it, which is exactly the shape of a "
        "transfer: it bounds rather than replaces."),
    "closure.KILLER_CELL_BASELINE_FREE_SHARE": (
        "CANNOT, and this one is circular rather than merely absent. The baseline IS the divisor of "
        "that element's own outcome calibration, so asking the model to reproduce the paper's arm "
        "is asking it to reproduce the number it was given. No measurement can bound it; what would "
        "is a counted control arm, which that paper does not have."),
}


def against_the_measured_curve(n: int = 1500, seed: int = 21) -> dict[str, object]:
    """The survival layer read against the one curve measured in these dogs, in the answer path.

    WHY THIS IS A PRODUCTION FUNCTION AND NOT ONLY A TEST. `MEASURED_COMPARATOR_CURVE` was consumed
    by a test assertion and by NO path that produces an answer, which is the same defect as a
    correction that is reported beside a calculation instead of inside it: the calibration target
    existed and nothing that states a verdict ever consulted it. It is now returned by
    `report.headline()`, so the gap travels with the answer.

    The gap is reported and NOT closed. The layer is too harsh at every point and no input was
    tuned to fix that; the one input demonstrably read from the wrong arm was corrected and the
    residual stands. Reproducing a measurement is also a CONSTRAINT on an input correction and not
    only a check on it, so each range with no measured end was tested against this curve; what that
    yielded is in WHAT_THE_MEASURED_CURVE_CAN_AND_CANNOT_BOUND, and the answer for all three is
    that it bounds none of them, for three different and stated reasons.
    """
    from . import closure as cl
    from . import report as rp
    state = cl.State("III", cl.INTACT, cl.NO_ROOM)
    care = cl.standard_care_for(state)
    if tuple(sorted(care.elements)) != tuple(sorted(MEASURED_COMPARATOR_ARM)):
        raise ValueError(
            f"the comparator arm is {sorted(care.elements)} and the measured cohort is "
            f"{sorted(MEASURED_COMPARATOR_ARM)}; this check is only a check while they match")
    curve = survival_curve(rp.outcome_of(care, state, n=n), np.random.default_rng(seed))
    points = {}
    for day, measured in MEASURED_COMPARATOR_CURVE.items():
        modelled = float(np.mean(curve[day]))
        points[day] = {"measured": measured, "modelled": modelled,
                       "ratio": modelled / measured}
    worst = min(p["ratio"] for p in points.values())
    return {
        "arm": sorted(care.elements),
        "cohort": "41 dogs, high grade, incomplete excision then definitive radiation",
        "points": points,
        "the_layer_is_too_harsh_everywhere": all(p["ratio"] < 1.0 for p in points.values()),
        "worst_ratio": worst,
        "was_anything_tuned_to_close_it": False,
        "what_this_curve_bounds": WHAT_THE_MEASURED_CURVE_CAN_AND_CANNOT_BOUND,
        "why": MEASURED_COMPARATOR_WHY,
    }


def which_arm_does_each_input_move(n: int = 1200, seed: int = 21) -> dict[str, object]:
    """Classify every declared range by WHICH ARM of the net-survival gate it moves.

    Run this BEFORE trusting a cell-wise grade of the gate. A range shared by both arms cannot move
    a difference however large its effect, and a range in one arm only moves the difference by its
    whole effect; "it flips no verdict cell" means opposite things in the two cases and a grade that
    does not separate them is unreadable.

    EVERY PROBE NEEDS A CONTROL THAT MUST COME BACK THE OTHER WAY, because the ways of being wrong
    in the writing outnumber the ways of being right. Two are built in and asserted: the
    other-cause multiplier is applied to both curves in `survival_curve`, so it MUST classify as
    both arms; and the anthracycline prior acts on a drug that only the programme contains, so it
    MUST classify as the programme alone. A run where either control comes back as "neither" is a
    broken probe, not a finding, and it raises.
    """
    from . import closure as cl
    from . import report as rp
    state = cl.State("III", cl.INTACT, cl.NO_ROOM)
    care = cl.standard_care_for(state)

    def arms(tag: str) -> tuple[float, float]:
        a = survival_curve(rp.outcome_of(rp.RECOMMENDED, state, n=n), np.random.default_rng(seed))
        b = survival_curve(rp.outcome_of(care, state, n=n), np.random.default_rng(seed))
        return float(np.mean(a[730])), float(np.mean(b[730]))

    ranges = {
        "closure.THETA_RANGE": (cl, "THETA_RANGE"),
        "closure.ANTHRACYCLINE_PRIOR": (cl, "ANTHRACYCLINE_PRIOR"),
        "closure.KILLER_CELL_BASELINE_FREE_SHARE": (cl, "KILLER_CELL_BASELINE_FREE_SHARE"),
        "survival.TIME_TO_SPREAD_RANGE": (__import__(__name__, fromlist=["x"]),
                                          "TIME_TO_SPREAD_RANGE"),
        "survival.DEATH_AFTER_SPREAD": (__import__(__name__, fromlist=["x"]),
                                        "DEATH_AFTER_SPREAD"),
        "survival.DEATH_AFTER_LOCAL_RECURRENCE": (__import__(__name__, fromlist=["x"]),
                                                  "DEATH_AFTER_LOCAL_RECURRENCE"),
        "survival.OTHER_CAUSE_MULTIPLIER": (__import__(__name__, fromlist=["x"]),
                                            "OTHER_CAUSE_MULTIPLIER"),
    }
    base_p, base_c = arms("base")
    eps = 0.002
    out = {}
    for label, (mod, attr) in ranges.items():
        lo, hi = getattr(mod, attr)
        moved_p = moved_c = False
        for value in (lo, hi):
            setattr(mod, attr, (value, value))
            try:
                p, c = arms(label)
            finally:
                setattr(mod, attr, (lo, hi))
            moved_p = moved_p or abs(p - base_p) > eps
            moved_c = moved_c or abs(c - base_c) > eps
        out[label] = ("both arms" if moved_p and moved_c else
                      "the programme only" if moved_p else
                      "standard care only" if moved_c else "neither arm")
    controls = {
        "survival.OTHER_CAUSE_MULTIPLIER": "both arms",
        "closure.ANTHRACYCLINE_PRIOR": "the programme only",
    }
    broken = {k: (out[k], want) for k, want in controls.items() if out[k] != want}
    if broken:
        raise ValueError(
            f"this probe's controls did not come back the other way, so the run is a broken probe "
            f"and not a finding: {broken}. The other-cause multiplier is applied to both curves in "
            f"survival_curve, and the anthracycline is in the programme and not in standard care.")
    return {
        "by_range": out,
        "controls_that_came_back_right": controls,
        "how_to_read_it": (
            "A range moving BOTH arms cannot flip a verdict that is a difference, however large its "
            "effect on the level: that is why this line's cell-wise grade shows the survival ranges "
            "flipping nothing, and it is a property of the construction rather than of the ranges. "
            "A range moving ONE arm moves the difference by its whole effect, so flipping nothing "
            "there is a real statement about its size."),
    }
