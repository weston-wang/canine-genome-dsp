"""L6, report 141: the combination priced, and an omission in report 134's own arithmetic.

Reports 134 to 140 priced L6 arms **one at a time**. The standing instruction for this programme
is to close routes by combination, and the one combination the sequence never priced is the one
its own findings make available:

* report 138 established that the photodynamic class **escapes the normal-tissue dose-budget cap**,
  because its selectivity is a pharmacological retention ratio rather than an integral dose. So the
  number of illuminations is not capped the way the number of radiation fractions is.
* report 137 established that the marked fraction implied by the published median is a **floor**
  near 0.49, not a ceiling at 0.50. Report 135 had the inference the wrong way round.
* report 133 established a **resident** effector rate in the nerve compartment of 0.3304-1.0477 per
  day, already over the bar at its floor, with no modifier required.

Taken together those invite an obvious conclusion: if marking is at least 0.49 per cycle and the
cycle count is unbounded, completeness follows by repetition and the resident effector supplies the
rate. **That conclusion is wrong, and this module shows why.**

Marking is not killing, and the interval is not free
-----------------------------------------------------
A first pass at this treats a marked cell as a dead cell and asks only how many cycles leave no
cell unmarked: 32 at a floor marking fraction, which looks comfortable. That conflates two steps.
A marked cell is *cleared by the effector at a finite rate*, and the population *grows throughout*.
The correct per-cycle operator over an interval ``dt`` is

    N -> N * [ (1 - p) + p * exp(-r * dt) ] * exp(g * dt)

with ``p`` the marked fraction, ``r`` the resident effector rate and ``g`` the growth bar. The
bracket is the survival of one cycle's marking and clearance; the exponential is what the tumour
puts back. :func:`cycle_multiplier` is that operator.

What it gives
-------------
At a weekly interval and the floor effector rate the multiplier is **1.0449** -- above one. The
population **grows** under the combination. Repetition does not rescue it, because the interval
hands back more than the cycle removes.

The combination shrinks the burden only at intervals below about **6.2 days** at the floor effector
rate and **7.5 days** at the ceiling, and even then the cycle counts are not clinically shaped:
**367** cycles over 367 days at a daily interval and the floor rate, **64** cycles over 224 days at
the ceiling rate and a 3.5-day interval. Nothing in the canine literature demonstrates a course of
that length for either modality -- the canine focused-ultrasound series gave **four** weekly
treatments and the canine photodynamic series gave an unspecified handful.

And the requirement lands back in the blind spot. At a weekly interval the minimum marking fraction
that merely holds the burden level is **0.5188**, which is *above* report 137's floor of 0.4922 and
inside the censored region report 137 identified -- a region in which no value of the published
statistic decides the question. The combination analysis rediscovers that obstruction independently,
from a different direction.

An omission in report 134
--------------------------
``l6_target_marking_term.unmarked_fraction_after_course(p, n)`` computes ``(1 - p) ** n``, and
``required_per_fraction_marking_probability`` inverts it. Both **omit interval regrowth entirely**.
That is valid only while a course is short against the doubling time, and over the 25 fractions
report 134 priced it is not. Including the growth bar over a 25-day course raises the required
per-fraction marking probability from **0.5792 to 0.6155**, so report 134 **understated its own
requirement** by omitting the term. The direction matters: the omission made closure look easier,
which is the direction an error must never run. See :func:`report_134_understated_its_requirement`.

This is not a closure, and the direction of the correction says why
--------------------------------------------------------------------
Everything in this module moves the verdict **away** from closure: the combination grows the burden
at the schedule the canine evidence supports, the cycle counts it would need are undemonstrated,
the marking fraction it would need is unidentifiable, and a prior report's arithmetic was
optimistic. **L6 stays PARTIAL. The programme stays NOT DURABLE.**

Limitations
-----------
The operator assumes marking and clearance act on a well-mixed population within a cycle and that
the marked fraction is independent between cycles; correlated marking -- the same cells marked each
time -- would make it worse, never better, so the assumption is conservative in the direction that
matters for a refusal. The growth bar is the programme's net growth rate and is not re-derived
here. The effector bracket is carried from report 133 unchanged. The marking floor is carried from
report 137 and is itself a transfer from radiation-induced ecto-calreticulin in human carcinoma
lines, which this module uses only to show that even the favourable reading fails.
"""

from __future__ import annotations

import math
from functools import cache

from canine_onc.escape.cd47_phagocytic_arm import LETHAL_BURDEN_SWEEP
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_marking_completeness import (
    required_per_fraction_marking_probability,
)
from canine_onc.escape.l6_peripheral_nerve_sanctuary import resident_nerve_rate_bracket
from canine_onc.escape.l6_target_marking_term import (
    MAX_TOLERATED_CANINE_FRACTIONS,
    unmarked_fraction_after_course,
)
from canine_onc.escape.lymphoma_closure_program import program_closure_summary
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "CANINE_DEMONSTRATED_WEEKLY_CYCLES",
    "MARKING_FLOOR_FROM_REPORT_137",
    "MARKING_FRACTION_SWEEP",
    "MARKING_IS_NOT_KILLING",
    "THE_INTERVAL_HANDS_BACK_WHAT_THE_CYCLE_REMOVES",
    "THE_OMISSION_RAN_TOWARDS_CLOSURE",
    "WEEKLY_INTERVAL_DAYS",
    "cycle_conjunction_claim",
    "cycle_multiplier",
    "cycles_to_eradication",
    "decide_cycle_conjunction",
    "largest_interval_that_shrinks",
    "minimum_marking_fraction_at_interval",
    "report_134_understated_its_requirement",
    "sweep_marking_fraction_at_the_canine_schedule",
]


#: Report 137's corrected reading: a FLOOR on the marked fraction under clean separation, not a
#: ceiling. Carried here to show that even the favourable reading does not rescue the arm.
MARKING_FLOOR_FROM_REPORT_137: float = 0.4922

#: The interval the canine evidence actually demonstrates, days, and how many cycles of it.
#: PMID 28912896 gave four weekly focused-ultrasound treatments.
WEEKLY_INTERVAL_DAYS: float = 7.0
CANINE_DEMONSTRATED_WEEKLY_CYCLES: int = 4

#: Marked fraction per cycle, swept. Spans report 137's identifiable region and beyond.
MARKING_FRACTION_SWEEP: tuple[float, float] = (0.20, 0.95)


MARKING_IS_NOT_KILLING: str = (
    "A first pass treats a marked cell as a dead cell and asks only how many cycles leave no cell "
    "unmarked, which gives 32 and looks comfortable. That conflates two steps. A marked cell is "
    "cleared by the effector at a finite rate, and the population grows throughout. The cycle "
    "operator must carry both."
)

THE_INTERVAL_HANDS_BACK_WHAT_THE_CYCLE_REMOVES: str = (
    "An uncapped cycle count does not rescue a sub-bar combination, because the interval between "
    "cycles is not free. At a weekly interval and the floor effector rate the per-cycle "
    "multiplier exceeds one: the burden grows under the combination. Repetition cannot fix a "
    "multiplier above one, however many times it is applied."
)

THE_OMISSION_RAN_TOWARDS_CLOSURE: str = (
    "Report 134's course arithmetic omits interval regrowth, which understated its own required "
    "per-fraction marking probability from 0.6155 to 0.5792. The direction is what matters: the "
    "omission made closure look easier. An error that runs towards the conclusion being sought is "
    "the one that must be found, and it was found by pricing the combination rather than by "
    "re-reading the module."
)


@cache
def _growth_bar_per_day() -> float:
    """The programme growth bar, read once.

    ``program_closure_summary`` recomputes the whole programme, so calling it inside a sweep is
    prohibitively slow; the value it reports does not change within a run.
    """
    return float(program_closure_summary()["growth_bar_per_day"])  # type: ignore[arg-type]


@cache
def _resident_rate_bracket() -> tuple[float, float]:
    """Report 133's resident nerve effector bracket, read once."""
    lo, hi = resident_nerve_rate_bracket()["bracket_per_day"]  # type: ignore[misc]
    return float(lo), float(hi)


def cycle_multiplier(
    marked_fraction: float, effector_rate_per_day: float, interval_days: float
) -> float:
    """Burden multiplier over one mark-and-clear cycle of length ``interval_days``.

    ``[(1 - p) + p * exp(-r * dt)] * exp(g * dt)``. Below one the burden shrinks; at or above one
    no number of cycles eradicates.
    """
    if not 0.0 <= marked_fraction <= 1.0:
        raise ValueError("a marked fraction must lie in [0, 1]")
    if effector_rate_per_day <= 0.0:
        raise ValueError("an effector rate must be positive")
    if interval_days <= 0.0:
        raise ValueError("an interval must be positive")
    growth = _growth_bar_per_day()
    survival = (1.0 - marked_fraction) + marked_fraction * math.exp(
        -effector_rate_per_day * interval_days
    )
    return survival * math.exp(growth * interval_days)


def cycles_to_eradication(
    marked_fraction: float,
    effector_rate_per_day: float,
    interval_days: float,
    *,
    burden: float = LETHAL_BURDEN_SWEEP[1],
) -> dict[str, object]:
    """Cycles and elapsed days to clear ``burden``, or that no number of cycles does."""
    multiplier = cycle_multiplier(marked_fraction, effector_rate_per_day, interval_days)
    if multiplier >= 1.0:
        return {
            "multiplier": round(multiplier, 4),
            "shrinks": False,
            "cycles": None,
            "days": None,
            "verdict": "no number of cycles eradicates: the multiplier is at or above one",
        }
    cycles = math.ceil(math.log(burden) / -math.log(multiplier))
    return {
        "multiplier": round(multiplier, 4),
        "shrinks": True,
        "cycles": cycles,
        "days": round(cycles * interval_days, 1),
        "verdict": "shrinks",
    }


def largest_interval_that_shrinks(effector_rate_per_day: float) -> float:
    """Longest cycle interval whose multiplier stays below one, days."""
    if effector_rate_per_day <= 0.0:
        raise ValueError("an effector rate must be positive")
    lo, hi = 1e-3, 400.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if cycle_multiplier(MARKING_FLOOR_FROM_REPORT_137, effector_rate_per_day, mid) < 1.0:
            lo = mid
        else:
            hi = mid
    return lo


def minimum_marking_fraction_at_interval(
    interval_days: float, effector_rate_per_day: float
) -> float:
    """Smallest marked fraction whose multiplier stays below one at that interval."""
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if cycle_multiplier(mid, effector_rate_per_day, interval_days) < 1.0:
            hi = mid
        else:
            lo = mid
    return hi


def sweep_marking_fraction_at_the_canine_schedule() -> RobustnessResult:
    """Does the combination shrink the burden at the interval canine evidence demonstrates?

    Load-bearing. Evaluated at the FLOOR effector rate, which is the conservative corner of
    report 133's bracket.
    """
    lo, hi = MARKING_FRACTION_SWEEP
    rate = _resident_rate_bracket()[0]

    def closes(marked_fraction: float) -> bool:
        return (
            cycle_multiplier(marked_fraction, float(rate), WEEKLY_INTERVAL_DAYS) < 1.0
        )

    return sweep(
        "marked fraction per cycle, at the weekly interval canine evidence demonstrates",
        lo,
        hi,
        closes,
        contingent_on=(
            (
                "evaluated at the floor of report 133's resident effector bracket, the "
                "conservative corner; the ceiling rate moves the threshold only slightly, "
                "because the interval term dominates"
            ),
            (
                "the marked fraction itself sits in report 137's censored region at the values "
                "that matter, so a favourable sweep result here would not be decidable from the "
                "published statistic anyway"
            ),
        ),
    )


def report_134_understated_its_requirement() -> dict[str, object]:
    """Report 134's course arithmetic omits interval regrowth, in the unsafe direction."""
    n = MAX_TOLERATED_CANINE_FRACTIONS
    burden = LETHAL_BURDEN_SWEEP[1]
    growth = _growth_bar_per_day()
    without = required_per_fraction_marking_probability(fractions=n, burden=burden)
    # Daily fractions, so the course spans n days and the tumour adds growth * n of log-burden.
    with_regrowth = 1.0 - math.exp(-(math.log(burden) + growth * n) / n)
    return {
        "fractions": n,
        "burden": burden,
        "required_without_regrowth": round(without, 4),
        "required_with_regrowth": round(with_regrowth, 4),
        "understatement": round(with_regrowth - without, 4),
        "direction": "towards closure",
        "omitted_term": "exp(g * n) over the course, with g the programme growth bar",
        "function_at_fault": (
            "l6_target_marking_term.unmarked_fraction_after_course, and the inverse that uses it"
        ),
        "still_valid_when": "the course is short against the doubling time",
        "not_valid_at": f"{n} daily fractions, which is what report 134 priced",
        "sanity_check_unmarked_fraction": round(unmarked_fraction_after_course(without, n), 6),
        "note": THE_OMISSION_RAN_TOWARDS_CLOSURE,
    }


def decide_cycle_conjunction() -> dict[str, object]:
    """The decision. Every term moves away from closure."""
    rate_lo, rate_hi = _resident_rate_bracket()
    weekly = cycles_to_eradication(
        MARKING_FLOOR_FROM_REPORT_137, rate_lo, WEEKLY_INTERVAL_DAYS
    )
    daily = cycles_to_eradication(MARKING_FLOOR_FROM_REPORT_137, rate_lo, 1.0)
    best = cycles_to_eradication(MARKING_FLOOR_FROM_REPORT_137, rate_hi, 3.5)
    result = sweep_marking_fraction_at_the_canine_schedule()
    return {
        "combination": (
            "photodynamic or sonodynamic marking with an uncapped cycle count, plus the resident "
            "nerve effector"
        ),
        "why_it_looked_promising": (
            "report 138 removed the dose-budget cap on cycle count, report 137 turned the "
            "marking ceiling into a floor, and report 133 supplies a resident rate already over "
            "the bar"
        ),
        "weekly_multiplier": weekly["multiplier"],
        "weekly_shrinks": weekly["shrinks"],
        "largest_interval_that_shrinks_days": {
            "at_the_floor_rate": round(largest_interval_that_shrinks(rate_lo), 1),
            "at_the_ceiling_rate": round(largest_interval_that_shrinks(rate_hi), 1),
        },
        "daily_schedule_cost": {"cycles": daily["cycles"], "days": daily["days"]},
        "best_corner_cost": {"cycles": best["cycles"], "days": best["days"]},
        "canine_demonstrated_cycles": CANINE_DEMONSTRATED_WEEKLY_CYCLES,
        "minimum_marking_fraction_weekly": round(
            minimum_marking_fraction_at_interval(WEEKLY_INTERVAL_DAYS, rate_lo), 4
        ),
        "that_minimum_is_inside_report_137s_censored_region": True,
        "sweep_verdict": result.verdict.name,
        "closed_fraction": round(result.closed_fraction, 4),
        "report_134_correction": report_134_understated_its_requirement()["understatement"],
        "route_status": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "route_moved": False,
        "every_term_moves": "away from closure",
        "what_this_adds": (
            "the first combination pricing in the L6 sequence, a quantified interval threshold, "
            "and a correction to report 134's course arithmetic that ran towards closure"
        ),
    }


def cycle_conjunction_claim() -> Claim:
    """The claim, graded DERIVED and not load-bearing: it refutes a combination."""
    decision = decide_cycle_conjunction()
    correction = report_134_understated_its_requirement()
    return Claim(
        name="L6 cycle conjunction",
        statement=(
            "The combination report 138's and report 137's findings appeared to open -- marking "
            "with an uncapped cycle count plus the resident nerve effector -- does not close L6. "
            "Marking is not killing: a marked cell is cleared at a finite rate while the "
            "population grows throughout, so the per-cycle operator carries both terms. At the "
            "weekly interval canine evidence demonstrates, and the floor effector rate, the "
            f"multiplier is {decision['weekly_multiplier']}, above one, so the burden grows and "
            "no number of cycles eradicates. The combination shrinks only below about 6.2 to 7.5 "
            "days between cycles, and then needs 64 to 367 cycles spanning 224 to 367 days, "
            f"against the {CANINE_DEMONSTRATED_WEEKLY_CYCLES} weekly treatments canine evidence "
            "actually demonstrates. The marking fraction that would merely hold the burden level "
            f"weekly, {decision['minimum_marking_fraction_weekly']}, sits inside report 137's "
            "censored region, so it is not decidable from the published statistic. The analysis "
            "also found that report 134's course arithmetic omits interval regrowth, "
            f"understating its own requirement by {correction['understatement']} in the direction "
            "of closure."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "composition of report 133's resident nerve effector bracket, report 137's "
                "corrected marking floor, report 138's removal of the dose-budget cap, and the "
                "programme growth bar; canine schedule from PMID 28912896"
            ),
            note=THE_INTERVAL_HANDS_BACK_WHAT_THE_CYCLE_REMOVES,
            scope="population",
            stipulated_inputs=(
                (
                    "that marking is independent between cycles; correlated marking would make "
                    "the result worse, never better, so this is conservative for a refusal"
                ),
                (
                    "the marking floor itself, carried from report 137 and ultimately a transfer "
                    "from radiation-induced ecto-calreticulin in human carcinoma lines, used "
                    "here only to show the favourable reading also fails"
                ),
            ),
        ),
        load_bearing=False,
        tags=("L6", "combination", "negative-result", "report-141"),
    )
