"""TWO CHECKS A TEN-YEAR FIGURE NEEDS BEFORE IT CAN BE QUOTED, both run on this line and both answered.

Relayed from the blood and spleen lines on 2026-12-31. They are different questions with one theme:
A TEN-YEAR FIGURE ASSEMBLED FROM WHILE-DOSING QUANTITIES IS NOT A TEN-YEAR FIGURE.

CHECK ONE: DOES THE TOXICITY BUDGET PRICE A LONG COURSE AT ALL? Blood's budget declares all 23 of its
harm figures once per course, over one 105-day protocol, with no exposure dimension, so asked for a
ten-year course it returned the same injured share while the kill scaled with the days -- dosing for a
decade read as nearly free.

ANSWER HERE: NO, AND THERE IS NOT EVEN A PARAMETER TO PASS. Not one function in `survivable` takes a
course length: `draw_tolerable`, `_organ_loads`, `phase_report`, `closes_and_survivable` and
`across_the_cell_type_range` all take an agent set and a seed and nothing about time. Every load is a
whole-course grade 3+ rate read off a trial of a fixed duration. So this line's budget CANNOT price a
course of years, and the honest consequence is a REFUSAL rather than an invented per-day rate:
decomposing a per-protocol count into a daily hazard would be unsourced, and the error bites both ways,
over-charging a short course exactly as it under-charges a long one.

WHY THAT DOES NOT CHANGE THIS LINE'S ANSWER, which is the part worth being careful about. The blood
line's defect mattered because its ten-year claim RESTED on a long course being affordable. This line's
does not: by `ten_year_horizon`, no row reaches ten years by holding at any margin the catalogue can
build, so a long course was already ruled out by the window rather than by the budget. The budget's
blindness here is therefore a REAL DEFECT WITH NO LIVE CONSEQUENCE, which is the right way to record
it -- and it is what stops anyone from later proposing a longer course as the way to the bar, because
the number that would have to justify it does not exist.

CHECK TWO: DOES A SLOWER TUMOUR HELP OR HURT? On spleen every killing effect is expressed as a MULTIPLE
of growth, so a slower tumour gets less killing, and Wes's two standing assumptions -- early detection
and a ten-year hold -- pull against each other there.

ANSWER HERE: A SLOWER TUMOUR IS STRICTLY BETTER, AND BETTER TWICE OVER. At perfused soft tissue, halving
the bar takes the margin from +0.0519 to +0.0615/day AND halves the ten-year requirement from 0.2769 to
0.1385/day, so the hold goes from 2.49 years to 4.87. No inversion, because this line's credited kills
are ABSOLUTE rates (two from concentration against potency, one from a measured response), not multiples
of growth, so the bar enters only as the quantity being subtracted.

BUT THE SPLEEN INVERSION DOES EXIST HERE IN MINIATURE, and it is worth naming rather than declaring the
line clean. The margin rises by less than the bar falls: 0.0615 against the 0.0633 a purely absolute
kill would give. The gap is the ARREST term, which multiplies growth rather than subtracting from it, so
a slower tumour makes the arrest contribution proportionally smaller. It is about 0.16 of the bar and
nowhere near enough to flip the sign. SO: the direction is opposite to spleen's, the mechanism for the
difference is identified, and the part of this line that behaves like spleen is the part that is an
arrest rather than a kill -- which is the same distinction this project has been drawing all night.
"""

from __future__ import annotations

import inspect

from . import sites, survivable, ten_year_horizon


def does_the_budget_take_a_course_length() -> dict:
    """Checked by reading the signatures, not by remembering them."""
    checked = {}
    for name in ("draw_tolerable", "_organ_loads", "phase_report", "closes_and_survivable",
                 "across_the_cell_type_range", "closure_ceiling"):
        fn = getattr(survivable, name, None)
        if fn is None:
            continue
        params = tuple(inspect.signature(fn).parameters)
        checked[name] = params
    time_like = {p for params in checked.values() for p in params
                 if any(w in p for w in ("day", "days", "course", "window", "duration", "weeks"))}
    return {
        "functions_checked": checked,
        "parameters_that_are_about_time": sorted(time_like),
        "the_budget_can_price_a_long_course": bool(time_like),
        "verdict": (
            "NO, AND THERE IS NO PARAMETER TO PASS. Every load is a whole-course grade 3+ rate from "
            "a trial of fixed duration. Refused rather than decomposed: a per-day hazard invented "
            "from a per-protocol count would be unsourced, and the error over-charges a short course "
            "exactly as it under-charges a long one."),
        "why_it_has_no_live_consequence_on_this_line": (
            "No row reaches ten years by holding at any margin this catalogue can build, so a long "
            "course was already ruled out by the DOSING WINDOW rather than by the budget. Recorded "
            "so that nobody later proposes a longer course as the route to the bar: the figure that "
            "would have to justify it does not exist."),
    }


def does_a_slower_tumour_help(site: str = sites.PERFUSED_SOFT_TISSUE) -> dict:
    """The spleen inversion, tested here rather than assumed absent."""
    bar = sites.growth_bar(site)
    rows = {}
    for mult, label in ((1.0, "the measured bar"), (0.5, "half as fast"), (2.0, "twice as fast")):
        g = bar * mult
        m = sites.margin_at_site(site, 1.0, growth=g)
        rows[label] = {
            "bar_per_day": round(g, 5),
            "margin_per_day": round(m, 4),
            "ten_year_requirement_per_day": round(
                ten_year_horizon.margin_needed_to_reach(ten_year_horizon.TEN_YEARS_DAYS, g), 4),
            "years_alive_if_it_only_holds": round(
                ten_year_horizon.survival_after_a_hold(m, g) / 365.0, 2),
        }
    slower, measured = rows["half as fast"], rows["the measured bar"]
    purely_absolute = measured["margin_per_day"] + (measured["bar_per_day"] - slower["bar_per_day"])
    return {
        "rows": rows,
        "a_slower_tumour_is_better": (
            slower["margin_per_day"] > measured["margin_per_day"]
            and slower["years_alive_if_it_only_holds"] > measured["years_alive_if_it_only_holds"]),
        "better_twice_over": (
            "The margin rises AND the ten-year requirement falls, because the requirement is a fixed "
            "multiple of the bar. Opposite to spleen, where every kill is a multiple of growth."),
        "the_inversion_exists_in_miniature": {
            "margin_a_purely_absolute_kill_would_give": round(purely_absolute, 4),
            "margin_actually_computed": slower["margin_per_day"],
            "the_gap_is_the_arrest_term": (
                "Arrest MULTIPLIES growth rather than subtracting from it, so a slower tumour makes "
                "the arrest contribution proportionally smaller. About 0.16 of the bar here, nowhere "
                "near enough to flip the sign. The part of this line that behaves like spleen is "
                "exactly the part that is an arrest rather than a kill."),
        },
    }


#: Adopted from the blood line, 2026-12-31. Its budget now REFUSES a course length materially off the
#: one its rates were measured over, in BOTH directions, rather than answering with an unchanged load.
#: Taken here rather than inventing a per-day hazard, because decomposing a per-protocol count would be
#: unsourced and the error over-charges a short course exactly as it under-charges a long one.
MEASURED_COURSE_DAYS: float = 278.0
TOLERANCE: float = 0.10


class CourseLengthNotPriceable(ValueError):
    """Raised rather than returning a load the budget cannot justify."""


def price_a_course_of(days: float) -> dict:
    """The budget's answer for a course of `days`, or a refusal.

    THE FIRST LIVE CONSEQUENCE of the no-exposure-dimension defect: the strict gap closes with ten
    extra dosing days, 288 against the 278 documented, and this function is why that cannot be scored.
    Ten days is inside the tolerance, so it is PRICEABLE AT THE MEASURED LOAD -- which is itself the
    honest answer, because the load does not change with the days and nothing here claims it should.
    A materially longer course is refused outright.
    """
    ratio = days / MEASURED_COURSE_DAYS
    if abs(ratio - 1.0) > TOLERANCE:
        raise CourseLengthNotPriceable(
            f"{days:.0f} days is {ratio:.2f}x the course these rates were measured over "
            f"({MEASURED_COURSE_DAYS:.0f} days). Every load in `survivable` is a whole-course grade 3+ "
            "rate with no exposure dimension, so the budget can neither afford nor refuse it. "
            "Decomposing a per-protocol count into a daily hazard would be unsourced, and the error "
            "runs both ways: a per-course figure over-charges a short course exactly as it "
            "under-charges a long one.")
    return {
        "days": days,
        "priceable": True,
        "at": "the measured whole-course load, unchanged",
        "why_that_is_honest_here": (
            "Within a tenth of the measured course the load genuinely is the measured load; the defect "
            "bites on a course of YEARS, not on ten days. So the ten days that would close the strict "
            "gap are priceable -- and they are still not available, because 288 days of dosing is not "
            "documented in this disease at this site in a dog. The window is the limit, not the "
            "budget."),
    }
