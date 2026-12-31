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
