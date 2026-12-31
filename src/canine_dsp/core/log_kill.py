"""CLOSING A ROUTE IS NOT CLEARING THE TUMOUR, checked as arithmetic.

Relayed from the bladder line, where across 4,500 programmes 684 passed both gates and NOT ONE
cleared the tumour; the best removed 1.8 logs of about eight needed. The argument is structural and
applies to every closure any line has reported:

  A closed route means a treatment beats the tumour's growth WHILE IT IS BEING GIVEN. The toxicity
  budget forces every course to stop. So the question is whether anything is left when it stops,
  which is LOG-KILL ARITHMETIC over a finite window, not a comparison of two rates.

And the half that makes it credible rather than merely pessimistic: the smallest lump imaging can
find still holds millions of cells, so "complete remission" in the literature means TOO SMALL TO
FIND, not gone, and the recorded relapse times are measuring the remainder.

THIS LINE ALREADY HAD BOTH HALVES OF THE ARGUMENT AND HAD NEVER PUT THEM TOGETHER.
`response_duration` holds the burden (1e9 cells at a 1.1 cm3 presentation), the imaging detection
limit (1e8, one log down, so the gap between "undetectable" and "gone" is EIGHT logs), and
`days_to_clear`. `treatment_horizon` states the error class in its own docstring -- "a clearance
time from one horizon with a tolerable dose from another" -- and computes the requirement for ONE
agent's 84-day neuropathy window. Neither was ever run against the programme of record.

WHAT THE ARITHMETIC SAYS HERE, AND IT IS NOT THE BLADDER LINE'S ANSWER. Logs removed are
margin x days / ln(10). At the central estimate the programme's margins are 0.05 to 0.10/day, an
order of magnitude above that line's, so clearance is reachable in a window of 215 to 280 days --
which is inside the longest dosing duration documented in this disease in a dog's brain, 278 days
in the single Japanese case report (PMID 39761568). The closure is therefore a CLEARANCE at the
central estimate and a REMISSION at resistance: at fourfold the requirement runs past a year, and
for a dog that does not respond to the standard drug at twentyfold no window closes it at all,
because the margin there is a few thousandths per day.

THREE THINGS THIS DOES NOT CLAIM.
 * 278 days is ONE DOG in ONE CASE REPORT, and it is the dosing duration of lomustine alone, not of
   this programme. It is used as the most generous duration this disease has ever documented, so
   that the requirement is tested against the best real evidence rather than against an assumption.
 * The window is where the uncertainty now sits, and it is NOT a day count in the toxicity model:
   the budget is a whole-course serious-event share, and the rates it is built from come from
   trials of different lengths. Treating a 365-day window as tolerable is an assumption about
   cumulative toxicity that no row in `survivable.LOADS` establishes.
 * THE CHECK IS SCOPED TO RATE-BASED MARGINS, a bound accepted from the soft tissue line. It is
   right where the quantity is a KILL RATE against growth, because then a closed route means the
   treatment wins only while it is given. Where the quantity is already a MEASURED OUTCOME
   PROPORTION over years of follow-up, replacing it with a log kill would trade a measurement for
   assumptions about burden, doubling time and fractional kill that no series supplies. That is
   exactly the marrow rescue, so instead of scoring it here, what its follow-up covers is stated:
   disease-free interval 271 days, overall survival 463 days, and 5 of 15 still in remission at 524
   days (PMID 22882500) -- which is months and not the ten years this line is asked about, and the
   longer canine evidence is the matched-littermate series, where 8 of 9 dogs transplanted in
   remission lived past four years.
 * A margin is a mean over a cycle. Real log kill is delivered in pulses, so the arithmetic here is
   an upper bound on what a given window buys, not a schedule.
"""

from __future__ import annotations

import math

from . import response_duration as rd
from . import sites

LN10 = math.log(10.0)

#: Burden at a presentation found before any symptom, and the imaging floor. Both from
#: `response_duration`; restated nowhere.
BURDEN = rd.CELLS_PER_CM3
DETECTION_LIMIT = rd.IMAGING_DETECTION_LIMIT

#: Logs between a presentation and one cell, and between a presentation and "undetectable".
LOGS_TO_ONE_CELL = math.log10(BURDEN)
LOGS_TO_UNDETECTABLE = math.log10(BURDEN / DETECTION_LIMIT)
#: The gap the word "remission" hides.
LOGS_BETWEEN_UNDETECTABLE_AND_GONE = LOGS_TO_ONE_CELL - LOGS_TO_UNDETECTABLE

#: The longest dosing duration documented in this disease at this site in a dog: 278 days of
#: low-dose lomustine in the Japanese intracranial case, cumulative 400 mg/m2, no dose reduction
#: before day 278 (PMID 39761568). Used as the most generous REAL window, not as this programme's.
LONGEST_DOCUMENTED_DOSING_DAYS = 278.0
#: One agent's own window, from `treatment_horizon`: four cycles before epothilone neuropathy binds.
NEUROPATHY_WINDOW_DAYS = 84.0
WINDOWS = (NEUROPATHY_WINDOW_DAYS, 168.0, LONGEST_DOCUMENTED_DOSING_DAYS, 365.0)


def logs_removed(margin: float, days: float) -> float:
    """Net logs removed by a sustained margin over a finite window."""
    return margin * days / LN10


def days_to_clear(margin: float, logs: float = LOGS_TO_ONE_CELL) -> float:
    return float("inf") if margin <= 0 else logs * LN10 / margin


def against_the_programme(folds: tuple[float, ...] = (1.0, 4.0, 20.0)) -> dict:
    """Every site, in both response states, at each fold: what the window actually buys."""
    table = sites.with_the_standard_drug_at_a_reduced_dose()["by_site"]
    out = {}
    for site, by_fold in table.items():
        for fold in folds:
            # The marrow site keys 'excluded' instead of a fold, because the standard drug is
            # inadmissible there (marrow is its own dose-limiting organ). It closes by clearing and
            # replacing the compartment, which is not a log kill at all, so it is reported by
            # `marrow_rescue` and left out here rather than scored at a margin it does not have.
            if fold not in by_fold:
                continue
            for state, margin in by_fold[fold].items():
                out[(site, fold, state)] = {
                    "margin_per_day": margin,
                    "days_to_one_cell": days_to_clear(margin),
                    "days_to_undetectable": days_to_clear(margin, LOGS_TO_UNDETECTABLE),
                    "logs_in_each_window": {w: round(logs_removed(margin, w), 2) for w in WINDOWS},
                    "clears_inside_the_longest_documented_window":
                        0 < days_to_clear(margin) <= LONGEST_DOCUMENTED_DOSING_DAYS,
                }
    return out


def the_brain_compartments(folds: tuple[float, ...] = (1.0, 4.0, 20.0)) -> dict:
    """The two brain compartments, each under the route that serves it.

    Kept separate from `against_the_programme` because each is computed under a DIFFERENT route --
    the beam for the parenchyma, the intrathecal bolus for the fluid -- and reporting them under one
    route is the bundling fault this line corrected earlier the same day.

    These rows are the ROUTE ALONE and therefore understate: the low-dose standard drug is not in
    them, and at fourfold it is what takes the invading edge from -0.0004 to positive in a dog that
    responds. Read them beside `against_the_programme`, which does include it.
    """
    from . import per_compartment_routes as pcr

    rows = pcr.by_compartment()
    out = {}
    for route, body in rows.items():
        if not isinstance(body, dict):
            continue
        for fold in folds:
            key = f"{int(fold)}x"
            for compartment, margin in body["margins"][key].items():
                serves = ((route == pcr.PARENCHYMAL_ROUTE and "edge" in compartment)
                          or (route == pcr.FLUID_ROUTE and "fluid" in compartment))
                if not serves:
                    continue
                out[(compartment, fold)] = {
                    "route": route,
                    "margin_per_day": margin,
                    "days_to_one_cell": days_to_clear(margin),
                    "logs_in_each_window": {w: round(logs_removed(margin, w), 2) for w in WINDOWS},
                    "clears_inside_the_longest_documented_window":
                        0 < days_to_clear(margin) <= LONGEST_DOCUMENTED_DOSING_DAYS,
                }
    return out


def verdict(folds: tuple[float, ...] = (1.0, 4.0, 20.0)) -> dict:
    rows = against_the_programme(folds)
    clears = [k for k, v in rows.items() if v["clears_inside_the_longest_documented_window"]]
    never = [k for k, v in rows.items() if v["margin_per_day"] <= 0]
    remission_only = [k for k in rows if k not in clears and k not in never]
    return {
        "logs_to_one_cell": LOGS_TO_ONE_CELL,
        "logs_hidden_by_the_word_remission": LOGS_BETWEEN_UNDETECTABLE_AND_GONE,
        "window_tested_days": LONGEST_DOCUMENTED_DOSING_DAYS,
        "rows": len(rows),
        "clearances": sorted(clears),
        "remission_only": sorted(remission_only),
        "no_margin_at_all": sorted(never),
        "every_row_clears": not remission_only and not never,
        "what_it_means": (
            "A row in `remission_only` has a POSITIVE margin -- the route is closed on this line's "
            "convention and the treatment does beat growth -- and still leaves cells behind when "
            "the window ends. Calling that a clearance would be the bladder line's error. It is a "
            "remission, and this line has separately computed that one surviving cell reaches "
            "lethal burden in under three years, which is what the remission costs."),
    }


# ---------------------------------------------------------------------------------------------
# THE ONE AXIS THAT MOVES THE STARTING BURDEN, and it does not rescue the resistant rows.
#
# Burden is the NUMERATOR of the log requirement, so the only lever other than a longer window or a
# bigger margin is finding the tumour smaller. That is not hypothetical in this breed: a screening
# programme every six months in Bernese Mountain Dogs over four years of age, using diagnostic
# imaging and serum ferritin, found five dogs with EARLY disseminated disease and no dog became
# symptomatic without having been detected within six months (PMID 22235831). So the axis is real
# and documented in the right breed.
#
# IT BUYS NOTHING WITHOUT A BETTER TREATMENT, and the same paper says so: median survival for the
# EARLY-detected dogs was 226 days. The arithmetic here gives the mechanism rather than restating
# the observation. A screening-detected lump is at best around the imaging floor, 0.04 cm3, which
# still holds a few million cells. The burden that WOULD make a fourfold-resistant row clear inside
# the 278-day window is computed by `burden_that_would_clear` and comes out one to two orders of
# magnitude BELOW that floor. So screening cannot reach the burden the resistant rows need: it moves
# the numerator by about two logs and they are short by more. The lever on those rows is the margin,
# not the staging, which is the same conclusion the 226 days reports from the other direction.
#: The smallest lump these imaging studies can resolve, as volume. From the bladder line's
#: calibration, which this line adopts rather than re-deriving.
IMAGING_FLOOR_CM3 = 0.04
PRESENTATION_CM3 = 1.1


def burden_that_would_clear(margin: float, days: float = LONGEST_DOCUMENTED_DOSING_DAYS) -> float:
    """The starting cell count a given margin could drive to one cell inside the window."""
    return 10.0 ** logs_removed(margin, days)


def can_screening_rescue_a_row(margin: float, days: float = LONGEST_DOCUMENTED_DOSING_DAYS) -> dict:
    """Whether finding the tumour at the imaging floor would make this row a clearance."""
    cells_per_cm3 = BURDEN / PRESENTATION_CM3
    at_the_floor = cells_per_cm3 * IMAGING_FLOOR_CM3
    needed = burden_that_would_clear(margin, days)
    return {
        "cells_at_the_imaging_floor": at_the_floor,
        "burden_this_margin_could_clear": needed,
        "logs_still_short": round(math.log10(at_the_floor / needed), 2) if needed > 0 else None,
        "screening_would_make_it_clear": needed >= at_the_floor,
    }
