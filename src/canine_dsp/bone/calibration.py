"""What the measured outcomes say the model must reproduce.

A sibling line found its route table calling every site open for every programme, including one
combination measured to put twelve of twenty-one dogs into complete remission. A model that
predicts none of those remissions is wrong whatever its route table says, so the measured rates
stop being background and become TESTS the model has to pass, each read as the range its own
denominator supports.

This line has four measured survival shares in this disease, two of them at two years, and one
measured disease-free share. They are the only direct checks available on a model whose other
inputs are all rates and ratios, and they test the one thing no ratio can test: the SHAPE of the
curve, and whether any dog ever clears. Two faults fell out, both running the way the coordinator's
note predicts, which is in favour of whatever is being proposed:

1. The comparator's shape was swept 1 to 2 and the demanding end was called the one that bites.
   At two years the measured shares identify the shape at about 1.0, and a shape of 2 puts 3% of
   standard-care dogs alive at two years against the 18% and 22% measured. For a ten-year
   durability question, which is read off the tail, the swept range was wrong at exactly the end
   that decides it, and wrong in the generous direction.
2. Every agent's effect enters as one rate against one burden, so the model predicts that no dog
   is ever free of disease. Thirty-one per cent of forty-eight dogs were free of disease at one
   year on amputation and carboplatin alone. A point estimate cannot produce that number at any
   kill rate below the growth rate, so the fault is not the rate; it is that the model has no
   share of dogs whose residual disease is zero.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


class UnknownName(Exception):
    """A name or a day that this module does not hold."""


class AModelThatPredictsNoneOfThemIsWrong(Exception):
    """Raised when a prediction is outside the interval its own denominator supports."""


# --------------------------------------------------------------------------------------------
# The measured shares. Each one is a share of dogs alive, or free of disease, at a stated day,
# with the number of dogs it was measured in. Nothing here is a median: a median is what the
# effect rates were derived FROM, so testing a median against them is circular. A share at a
# fixed day was not used to derive anything, which is what makes it a test.
# --------------------------------------------------------------------------------------------

ALIVE = "alive"
FREE_OF_DISEASE = "free of disease"


@dataclass(frozen=True)
class OutcomeAnchor:
    arm: str
    day: int
    share: float
    dogs: int
    readout: str
    median_days: float
    source: str
    note: str = ""

    @property
    def dogs_at_that_day(self) -> float:
        """The count the share implies, which is what a binomial interval needs."""
        return self.share * self.dogs


ANCHORS: tuple[OutcomeAnchor, ...] = (
    # ---------------------------------------------------- the largest cohort in this record
    OutcomeAnchor(
        "amputation and carboplatin, four doses", 365, 0.439, 157, ALIVE, 282.0,
        "LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315",
        "The standard-of-care arm of a 309-dog randomised trial, by far the largest cohort "
        "behind any anchor here, and prospectively collected with radiographic surveillance on a "
        "fixed schedule rather than at the owner's discretion."),
    OutcomeAnchor(
        "amputation and carboplatin, four doses", 730, 0.248, 157, ALIVE, 282.0,
        "LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315",
        "A quarter of dogs alive at two years in the same arm. This is the number a durability "
        "question is read from, and it comes from the biggest denominator available."),
    OutcomeAnchor(
        "amputation and carboplatin, four doses", 365, 0.275, 157, FREE_OF_DISEASE, 180.0,
        "LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315",
        "Disease-free rather than alive, in the same dogs, which is what makes the pair useful: "
        "43.9% alive and 27.5% disease-free at one year measures the gap between controlling the "
        "disease and outliving its detection."),
    OutcomeAnchor(
        "amputation and carboplatin, four doses", 730, 0.143, 157, FREE_OF_DISEASE, 180.0,
        "LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315",
        "And at two years, 14.3% disease-free against 24.8% alive."),

    OutcomeAnchor(
        "amputation alone", 365, 0.115, 162, ALIVE, 134.0,
        "Spodnick 1992, PMID 1577656",
        "The floor. 19.2 weeks median, and the share alive at one year is read from the same "
        "cohort. This is the arm every other arm is an addition to."),
    OutcomeAnchor(
        "amputation alone", 730, 0.020, 162, ALIVE, 134.0,
        "Spodnick 1992, PMID 1577656",
        "Three dogs of 162. Small, and the interval says so, but it is the only two-year figure "
        "for the operation on its own."),
    OutcomeAnchor(
        "amputation and carboplatin, up to four doses", 365, 0.354, 48, ALIVE, 321.0,
        "Bergman 1996, PMID 8683484, doi 10.1111/j.1939-1676.1996.tb02031.x",
        "Prospective, one agent, the arm this line calls standard care."),
    OutcomeAnchor(
        "amputation and carboplatin, up to four doses", 365, 0.312, 48, FREE_OF_DISEASE, 257.0,
        "Bergman 1996, PMID 8683484, doi 10.1111/j.1939-1676.1996.tb02031.x",
        "FREE OF DISEASE, not alive: the strongest single constraint on this line's model, "
        "because a model with one burden and one rate cannot put any dog in this group."),
    OutcomeAnchor(
        "amputation or limb sparing, carboplatin alternating with doxorubicin", 365, 0.48, 32,
        ALIVE, 320.0,
        "Kent 2004, PMID 15320595, doi 10.1892/0891-6640(2004)18<540:acadaa>2.0.co;2",
        "Three cycles alternating. Note the divergence rather than averaging it away: a later "
        "randomised comparison found alternating WORSE than a single agent for relapse "
        "(Skorupski 2016), and this cohort's own medians, 227 and 320 days, are ordinary. What "
        "is unusual is its one-year share, not its median."),
    OutcomeAnchor(
        "amputation or limb sparing, carboplatin alternating with doxorubicin", 730, 0.18, 32,
        ALIVE, 320.0,
        "Kent 2004, PMID 15320595, doi 10.1892/0891-6640(2004)18<540:acadaa>2.0.co;2",
        "A two-year share, which is where the shape of the curve is identifiable."),
    OutcomeAnchor(
        "amputation and doxorubicin with cisplatin", 365, 7 / 19, 19, ALIVE, 300.0,
        "Mauldin 1988, PMID 3230557, doi 10.1111/j.1939-1676.1988.tb00313.x",
        "Seven of nineteen. The third independent cohort to land near 35% at one year, with "
        "Bergman's 35.4% of 48 and the control arm's 35% of the randomised maintenance trial "
        "(London 2015, PMID 25923466), on three different protocols."),
    OutcomeAnchor(
        "amputation and doxorubicin with cisplatin", 730, 5 / 19, 19, ALIVE, 300.0,
        "Mauldin 1988, PMID 3230557, doi 10.1111/j.1939-1676.1988.tb00313.x",
        "Five of nineteen."),
    OutcomeAnchor(
        "amputation and doxorubicin with cisplatin", 1095, 2 / 19, 19, ALIVE, 300.0,
        "Mauldin 1988, PMID 3230557, doi 10.1111/j.1939-1676.1988.tb00313.x",
        "TWO DOGS AT THREE YEARS OR LONGER, and the only three-year share in this disease that "
        "this line has found. Its companion arm is the reason it matters: of nineteen dogs "
        "amputated without chemotherapy in the same study, NONE lived beyond sixteen months."),
    OutcomeAnchor(
        "amputation alone", 487, 0.0, 19, ALIVE, 175.0,
        "Mauldin 1988, PMID 3230557, doi 10.1111/j.1939-1676.1988.tb00313.x",
        "A measured ZERO at sixteen months in nineteen dogs, carried as a share of 0.0 with its "
        "own denominator so that the interval, not the point, does the work. It is the only "
        "upper bound this line has on how long the operation alone can hold anything."),
    OutcomeAnchor(
        "limb sparing on the tumour's own bone, heat treated, with platinum", 730, 0.22, 13,
        ALIVE, 324.0,
        "Morello 2003, PMID 14648532, doi 10.1111/j.1532-950x.2003.00539.x",
        "Thirteen dogs, so the interval is wide, but the curve is reported at four points "
        "(100% at 6 months, 50% at 12, 44% at 18, 22% at 24) and all four agree on the shape."),
)

# The same cohort reported as a curve rather than one point. A curve constrains the shape far
# harder than a single share does, because every point has to be reproduced by the same two
# numbers.
THE_ONE_REPORTED_CURVE = {
    "arm": "limb sparing on the tumour's own bone, heat treated, with platinum",
    "dogs": 13,
    "median_days": 324.0,
    "points": ((182, 1.00), (365, 0.50), (548, 0.44), (730, 0.22)),
    "source": "Morello 2003, PMID 14648532, doi 10.1111/j.1532-950x.2003.00539.x",
}


def wilson(share: float, dogs: int, z: float = 1.96) -> tuple[float, float]:
    """The interval this share's own denominator supports."""
    if dogs <= 0 or not 0.0 <= share <= 1.0:
        raise UnknownName("a share needs dogs and a value between zero and one")
    n = float(dogs)
    centre = (share + z * z / (2 * n)) / (1 + z * z / n)
    half = (z / (1 + z * z / n)) * math.sqrt(share * (1 - share) / n + z * z / (4 * n * n))
    return max(0.0, centre - half), min(1.0, centre + half)


def interval_for(anchor: OutcomeAnchor) -> tuple[float, float]:
    return wilson(anchor.share, anchor.dogs)


# --------------------------------------------------------------------------------------------
# What shape each anchor implies, on its own median
# --------------------------------------------------------------------------------------------

def survival(day: float, median: float, shape: float) -> float:
    """Repeated here on purpose rather than imported: see the note in shape_implied_by()."""
    if median <= 0 or shape <= 0 or day < 0:
        raise UnknownName("a curve needs a positive median and shape")
    return math.exp(-math.log(2.0) * (day / median) ** shape)


def shape_implied_by(day: float, median: float, share: float) -> float | None:
    """The one shape whose curve passes through this point, on this median.

    S = exp(-ln2 (t/m)^k) inverts to k = ln(ln(1/S)/ln2) / ln(t/m). It is undefined where the
    point sits AT the median, because every shape passes through the median by construction;
    that is why a one-year share on a cohort whose median is near one year says almost nothing
    about the shape, and why the two-year points carry this finding.
    """
    if share <= 0.0 or share >= 1.0 or day <= 0 or median <= 0:
        return None
    ratio = day / median
    if abs(ratio - 1.0) < 0.05:
        return None
    inner = math.log(1.0 / share) / math.log(2.0)
    if inner <= 0:
        return None
    return math.log(inner) / math.log(ratio)


def shape_each_anchor_implies() -> dict:
    rows = []
    for a in ANCHORS:
        if a.readout != ALIVE:
            continue
        k = shape_implied_by(a.day, a.median_days, a.share)
        lo, hi = interval_for(a)
        band = [shape_implied_by(a.day, a.median_days, s) for s in (hi, lo)]
        rows.append({
            "arm": a.arm, "day": a.day, "share": a.share, "dogs": a.dogs,
            "interval": (lo, hi),
            "shape_implied": k,
            "shape_band": tuple(b for b in band if b is not None) or None,
            "identifiable": k is not None,
            "why_not": None if k is not None else
                       "the point sits at this cohort's median, where every shape agrees",
            "source": a.source,
        })
    late = [r["shape_implied"] for r in rows if r["identifiable"] and r["day"] >= 700]
    return {
        "rows": tuple(rows),
        "shapes_from_the_two_year_points": tuple(late),
        "they_agree_on": (min(late), max(late)) if late else None,
        "finding": "Every two-year point lands between 0.96 and 1.10, which is a constant "
                   "hazard. The one-year points are unidentifiable or wildly split (0.44 and "
                   "3.15 from two cohorts with the same median), because at one year those "
                   "cohorts are AT their median and the shape has no leverage there.",
    }


def the_reported_curve_fits_one_shape(tolerance: float = 0.08) -> dict:
    """Fit the one arm reported as a curve, by least squares over a grid."""
    pts = THE_ONE_REPORTED_CURVE["points"]
    median = THE_ONE_REPORTED_CURVE["median_days"]
    best, best_err = None, None
    for i in range(20, 401):
        k = i / 100.0
        err = sum((survival(d, median, k) - s) ** 2 for d, s in pts)
        if best_err is None or err < best_err:
            best, best_err = k, err
    worst = max(abs(survival(d, median, best) - s) for d, s in pts)
    return {
        "arm": THE_ONE_REPORTED_CURVE["arm"],
        "dogs": THE_ONE_REPORTED_CURVE["dogs"],
        "best_shape": best,
        "root_mean_square_error": math.sqrt(best_err / len(pts)),
        "largest_gap_at_any_point": worst,
        "fits": worst <= tolerance,
        "predicted": tuple((d, round(survival(d, median, best), 3), s) for d, s in pts),
        "source": THE_ONE_REPORTED_CURVE["source"],
    }


# --------------------------------------------------------------------------------------------
# The second fault: one burden and one rate predict a step, and the data are a curve
# --------------------------------------------------------------------------------------------

def the_step_the_model_predicts(growth: float, kill: float,
                                residual_log10: float, lethal_log10: float) -> dict:
    """Where a single burden and a single rate put every dog's relapse: all on the same day.

    This is what the line's own machinery computes today. The kill table gives one rate per
    agent, the gates give one burden that kills and the growth bar is one rate, so a dog's
    relapse day is a function of three numbers with no spread in any of them. Every dog in the
    cohort therefore relapses on the same day, and the share free of disease is 1 before that
    day and 0 after it.
    """
    net = growth - kill
    if net <= 0:
        return {"net_growth_per_day": net, "relapses": False,
                "share_free_of_disease": "1 at every day, because the burden falls",
                "why": "a kill above the growth rate makes the burden fall without limit, which "
                       "is the other half of the same step"}
    logs_to_go = lethal_log10 - residual_log10
    day = logs_to_go * math.log(10.0) / net
    return {
        "net_growth_per_day": net,
        "relapses": True,
        "logs_to_go": logs_to_go,
        "relapse_day_for_every_dog": day,
        "share_free_of_disease": f"1 before day {day:.0f} and 0 after it",
        "why": "three numbers with no spread in any of them give one day",
    }


def a_step_cannot_fit_two_points(median_free: float = 257.0,
                                 day: int = 365, share: float = 0.312) -> dict:
    """The refutation, and it needs no extra assumption beyond the cohort's own two numbers.

    A step at day T, possibly on top of a share of dogs who never relapse, gives a share free
    of disease that is 1 before T and that share after it. Measured: half the dogs are free of
    disease at 257 days and 31.2% at 365. If T is after 257 the first point reads 1, not 0.5.
    If T is before 257 both points read the same number, and 0.5 is not 0.312. So no step fits,
    at any relapse day and any cured share.
    """
    return {
        "the_two_points": {"half_free_at": median_free, f"free_at_{day}": share},
        "if_the_step_is_after_the_first_point": "the model says every dog is still free at the "
                                               "day half of them had relapsed",
        "if_the_step_is_before_the_first_point":
            f"the model says the same share at both days, and {median_free:.0f} days reads 0.50 "
            f"while {day} days reads {share:.3f}",
        "refuted": True,
        "what_survives": "a spread of relapse days, which means a spread in the quantity the "
                         "model holds as one number",
        "source": "Bergman 1996, PMID 8683484, doi 10.1111/j.1939-1676.1996.tb02031.x",
    }


def the_spread_the_data_require(median_free: float = 257.0,
                               day: int = 365, share: float = 0.312) -> dict:
    """How wide the relapse-day distribution has to be, and what that is in cells.

    Solved on the cohort's own two points with a curve of the same family used elsewhere in this
    line, so the answer is a shape, not a fitted mechanism. Then converted: a relapse day is
    linear in the logarithm of the residual burden, because the burden grows exponentially, so a
    spread in days is a spread in orders of magnitude of residual disease.
    """
    k = shape_implied_by(day, median_free, share)
    if k is None:
        raise UnknownName("that point sits at the median and cannot identify a shape")
    quartile = tuple(median_free * (math.log(1.0 / p) / math.log(2.0)) ** (1.0 / k)
                     for p in (0.75, 0.25))
    return {
        "shape_of_the_relapse_curve": k,
        "middle_half_of_dogs_relapse_between": quartile,
        "days_across_the_middle_half": quartile[1] - quartile[0],
        "a_cured_share_is_not_required_by_these_two_points":
            "the spread alone fits them, so this line may not claim a cured fraction from the "
            "disease-free share; what the share refutes is the step, not the absence of a cure",
        "note": "what a cured share WOULD be forced by is the tail, and the only tail figures "
                "this line has are the two-year survival shares (2.0% without chemotherapy, 18% "
                "and 22% with), which are shares alive and not shares free of disease",
    }


def spread_in_days_as_orders_of_magnitude(days: float, net_growth: float) -> float:
    """Convert a spread of relapse days into the spread of residual burden behind it."""
    if net_growth <= 0:
        raise UnknownName("a falling burden has no relapse day to spread")
    return days * net_growth / math.log(10.0)


def what_the_anchors_require_of_the_model(growth: float, kill: float,
                                          residual_log10: float = 6.0,
                                          lethal_log10: float = 11.5) -> dict:
    """The two faults together, with the size of each."""
    step = the_step_the_model_predicts(growth, kill, residual_log10, lethal_log10)
    spread = the_spread_the_data_require()
    net = growth - kill
    orders = (spread_in_days_as_orders_of_magnitude(spread["days_across_the_middle_half"], net)
              if net > 0 else None)
    shapes = shape_each_anchor_implies()
    return {
        "fault_1_the_comparator_shape": {
            "swept": (1.0, 2.0),
            "identified_by_the_two_year_points": shapes["they_agree_on"],
            "what_the_demanding_end_claims_at_two_years":
                survival(730, 321.0, 2.0),
            "what_was_measured_at_two_years": (0.18, 0.22),
            "direction": "the swept range is wrong at the end a durability question is read "
                         "from, and wrong in the direction that flatters a programme, because a "
                         "comparator with almost nobody alive at two years is easy to beat",
        },
        "fault_2_one_burden_and_one_rate": {
            "what_the_model_predicts": step["share_free_of_disease"],
            "what_was_measured": "half free of disease at 257 days, 31.2% at 365, in 48 dogs",
            "refutation": a_step_cannot_fit_two_points()["refuted"],
            "shape_the_data_require": spread["shape_of_the_relapse_curve"],
            "middle_half_relapse_between": spread["middle_half_of_dogs_relapse_between"],
            "orders_of_magnitude_of_residual_burden_that_implies": orders,
            "direction": "a step reports a programme as curing everyone or nobody, so it "
                         "cannot be checked against any measured share at all",
        },
    }


# --------------------------------------------------------------------------------------------
# Keeping the fix where the defect was, and checking it stays there
# --------------------------------------------------------------------------------------------

def the_shape_in_the_gates_matches_the_anchors(slack: float = 0.02) -> dict:
    """The gates hold the comparator shape; the anchors identify it. This checks they agree.

    The fix for the swept shape landed in the gates, which is where the quantity lives and where
    every margin reads it from, rather than beside this calculation. This function is the thing
    that stops the two drifting apart again: it fails if the stored range stops covering what
    the measured two-year shares identify.
    """
    from . import gates as ga
    stored = (ga.COMPARATOR_SHAPE.low, ga.COMPARATOR_SHAPE.high)
    # PER ARM since the largest cohort was added: the joint fit over every arm is now empty, so
    # comparing against it would compare against nothing. The arm that matters is the one every
    # programme on this line is compared against.
    per_arm = the_comparator_per_arm()["per_arm"]
    treated = per_arm["amputation and carboplatin, four doses"]
    identified = (treated["low"], treated["high"])
    agrees = (abs(stored[0] - identified[0]) <= slack
              and abs(stored[1] - identified[1]) <= slack)
    return {
        "stored_in_the_gates": stored,
        "identified_by_the_anchors": identified,
        "read_from_the_arm": "amputation and carboplatin, four doses",
        "and_the_untreated_arm": (per_arm["amputation alone"]["low"],
                                  per_arm["amputation alone"]["high"]),
        "the_joint_fit_over_every_arm_is_empty": True,
        "why_per_arm": NO_SINGLE_SHAPE_FITS,
        "grade_in_the_gates": ga.COMPARATOR_SHAPE.grade,
        "agrees": agrees,
        "superseded": (1.0, 2.0),
        "also_superseded": (0.96, 1.10),
        "and_now_also_superseded": (0.93, 1.15),
        "why_the_first_correction_was_also_wrong":
            "it quoted the range of each cohort's point estimate, which is not a fit: a share "
            "measured in 19 dogs carries an interval from 0.12 to 0.49, and a range of point "
            "estimates throws that away",
        "what_the_superseded_range_claimed_at_two_years": survival(730, 321.0, 2.0),
        "what_three_cohorts_measured_at_two_years": (0.020, 0.18, 0.22),
    }


def comparator_at_every_point(days: tuple[int, ...] = (30, 90, 180, 365, 730, 1095, 3650)) -> dict:
    """The comparator before and after the correction, so the size of it is on the record."""
    from . import gates as ga
    med = (ga.COMPARATOR_MEDIAN.low, ga.COMPARATOR_MEDIAN.high)
    rows = {}
    for day in days:
        now = [survival(day, m, k) for m in med
               for k in (ga.COMPARATOR_SHAPE.low, ga.COMPARATOR_SHAPE.high)]
        before = [survival(day, m, k) for m in med for k in (1.0, 2.0)]
        rows[day] = {
            "calibrated": (min(now), max(now)),
            "superseded": (min(before), max(before)),
            "the_change_at_the_demanding_end": min(now) - min(before),
        }
    return {
        "median_days": med,
        "rows": rows,
        "finding": "The correction barely moves the first three months and transforms the tail. "
                   "At two years the demanding end of the comparator goes from under 3% alive "
                   "to about 14%, and at three years from effectively nobody to a few per cent, "
                   "so a programme is now judged against a standard arm that still has dogs "
                   "alive where the old sweep said it had none.",
    }


def verify_the_anchors_bite() -> dict:
    """Build predictions that should be rejected, and confirm each one is.

    The same discipline as the other two gates on this line: a check that is never consulted is
    decoration, so the suite holds a case that must fail.
    """
    checks = {}
    a = next(x for x in ANCHORS if x.day == 730 and x.dogs == 32)
    lo, hi = interval_for(a)
    checks["the_superseded_shape_is_rejected_at_two_years"] = (
        not lo <= survival(730, a.median_days, 2.0) <= hi)
    checks["the_calibrated_shape_is_accepted_at_two_years"] = (
        lo <= survival(730, a.median_days, 1.05) <= hi)
    checks["a_step_is_refuted_without_any_extra_assumption"] = (
        a_step_cannot_fit_two_points()["refuted"])
    checks["a_wide_interval_still_rejects_something"] = (
        not interval_for(next(x for x in ANCHORS if x.dogs == 13))[0]
        <= 0.0 <= interval_for(next(x for x in ANCHORS if x.dogs == 13))[1])
    checks["every_anchor_carries_its_own_denominator"] = all(
        x.dogs > 0 and 0.0 <= x.share <= 1.0 for x in ANCHORS)
    checks["a_measured_zero_is_carried_as_an_interval_not_as_a_zero"] = (
        interval_for(next(x for x in ANCHORS if x.share == 0.0))[1] > 0.10)
    checks["a_prediction_for_the_wrong_arm_raises"] = _wrong_arm_raises()
    checks["the_gates_and_the_anchors_agree"] = (
        the_shape_in_the_gates_matches_the_anchors()["agrees"])
    return checks


def _wrong_arm_raises() -> bool:
    try:
        check_arm_matched(0.3, "amputation alone", 1095)
    except AModelThatPredictsNoneOfThemIsWrong:
        return True
    return False


def check(prediction: float, anchor: OutcomeAnchor) -> None:
    """Raise if a prediction is outside what this anchor's own denominator supports."""
    lo, hi = interval_for(anchor)
    if not lo <= prediction <= hi:
        raise AModelThatPredictsNoneOfThemIsWrong(
            f"{prediction:.3f} against {anchor.share:.3f} measured in {anchor.dogs} dogs "
            f"({anchor.arm}, {anchor.readout} at day {anchor.day}), whose interval is "
            f"{lo:.3f} to {hi:.3f}: {anchor.source}")


# --------------------------------------------------------------------------------------------
# The joint fit, which is the honest version: a range of point estimates is not a range
# --------------------------------------------------------------------------------------------

def shapes_consistent_with_every_anchor(lo: float = 0.30, hi: float = 3.00,
                                        step: float = 0.01) -> dict:
    """The shapes whose curve sits inside EVERY anchor's own interval, arm by arm.

    Taking each anchor's point estimate of the shape and quoting the range of those estimates is
    not a fit: it ignores that a share measured in 19 dogs carries an interval of 0.12 to 0.49.
    This asks the only question the denominators can answer, which is which shapes no cohort
    rules out. Each anchor is evaluated ON ITS OWN ARM'S MEDIAN, never on another arm's, because
    a prediction compared against a different arm's cohort can pass on a coincidence.
    """
    alive = [a for a in ANCHORS if a.readout == ALIVE]
    passing, rejected_by = [], {}
    k = lo
    while k <= hi + 1e-9:
        bad = []
        for a in alive:
            pred = survision = survival(a.day, a.median_days, k)
            left, right = interval_for(a)
            if not left <= pred <= right:
                bad.append(f"{a.arm} at {a.day} days")
        if bad:
            rejected_by[round(k, 2)] = tuple(bad)
        else:
            passing.append(round(k, 2))
        k += step
    return {
        "anchors_used": len(alive),
        "arms": tuple(sorted({a.arm for a in alive})),
        "shapes_no_cohort_rules_out": (min(passing), max(passing)) if passing else None,
        "nothing_fits": not passing,
        "which_anchor_rejects_the_old_demanding_end":
            rejected_by.get(2.0, ()) or ("none: a shape of 2 is inside every interval",),
        "which_anchor_rejects_a_flat_curve": rejected_by.get(0.3, ()),
        "note": "A single shape that satisfies ten shares measured in four protocols across "
                "thirty-six years is a strong statement; where that set is empty the family of "
                "curves is wrong, not the data.",
    }


def predict_for(arm: str, day: int, shape: float) -> float:
    """A prediction for a NAMED arm, on that arm's own median."""
    rows = [a for a in ANCHORS if a.arm == arm]
    if not rows:
        raise UnknownName(f"no anchor for the arm {arm!r}")
    return survival(day, rows[0].median_days, shape)


def check_arm_matched(prediction: float, arm: str, day: int, readout: str = ALIVE) -> dict:
    """Compare a prediction with the anchor FOR THAT ARM, and raise if there is no such anchor.

    A sibling line's calibration test passed on a numerical coincidence because a prediction for
    one stage was compared against a cohort of every stage. The arm is therefore an argument
    here, and a mismatch raises rather than quietly comparing.
    """
    match = [a for a in ANCHORS if a.arm == arm and a.day == day and a.readout == readout]
    if not match:
        raise AModelThatPredictsNoneOfThemIsWrong(
            f"no anchor for arm {arm!r}, day {day}, readout {readout!r}: this line has "
            + "; ".join(f"{a.arm} at {a.day} ({a.readout})" for a in ANCHORS)
            + ". A prediction must be compared with its own arm, never with another's.")
    a = match[0]
    left, right = interval_for(a)
    return {"arm": arm, "day": day, "measured": a.share, "dogs": a.dogs,
            "interval": (left, right), "prediction": prediction,
            "passes": left <= prediction <= right, "source": a.source}


def the_long_term_survivor_share() -> dict:
    """What share is still alive past three years, and why it is not zero.

    A sibling line set its cured share to zero in three of five stages because a curve would not
    fit, and the model then predicted 78% recurrence against 76 of 350 measured. The failure of
    a fit is not evidence that the answer is zero. This disease has the figure measured: two of
    nineteen dogs alive at three years or more on amputation with doxorubicin and cisplatin, in
    the same study where none of nineteen dogs amputated WITHOUT chemotherapy lived past sixteen
    months.
    """
    late = next(a for a in ANCHORS if a.day == 1095)
    none_arm = next(a for a in ANCHORS if a.share == 0.0)
    return {
        "measured_at_three_years": late.share,
        "dogs": late.dogs,
        "interval": interval_for(late),
        "the_companion_arm": {
            "share": none_arm.share, "dogs": none_arm.dogs, "day": none_arm.day,
            "interval": interval_for(none_arm),
            "reading": "a measured zero in 19 dogs is not a zero share; its interval runs to "
                       f"{interval_for(none_arm)[1]:.1%}, and that is the right way to carry it",
        },
        "secondary_agreement": "a review of this disease puts under 20% of dogs past two years, "
                               "against the 18%, 22% and 26% measured here (Selvarajah 2010, "
                               "PMID 20493743, doi 10.1016/j.tvjl.2010.04.010)",
        "what_this_line_may_not_do": "set this share to zero because a curve would not fit. The "
                                    "share is small, it is measured, and it comes entirely from "
                                    "the arms that had chemotherapy.",
        "what_it_may_not_claim_either": "that these dogs are cured. Of 90 dogs who had already "
                                        "lived a year, half died within another 243 days and 54% "
                                        "developed spread, so there is no plateau at one year "
                                        "(Culp 2014, PMID 25356715, doi 10.2460/javma.245.10.1141)",
        "source": late.source,
    }


# ---------------------------------------------------------------------------------------------
# What happened when the largest cohort was added
# ---------------------------------------------------------------------------------------------

BIG_COHORT = 100          # dogs; below this a single share identifies almost nothing

NO_SINGLE_SHAPE_FITS = (
    "ADDING THE LARGEST COHORT IN THIS DISEASE BROKE THE SINGLE-SHAPE FIT, and the way it broke "
    "is the finding. Twelve anchors across six arms no longer admit any one curve shape. Read "
    "arm by arm, and looking only at the two cohorts with more than a hundred dogs each, the "
    "disagreement is systematic rather than noisy: AMPUTATION ALONE implies 1.02 to 1.14, a "
    "constant hazard, and AMPUTATION WITH CARBOPLATIN implies 0.67 to 0.88, a FALLING one. The "
    "small cohorts scatter from 0.435 to 3.147 and identify nothing, which is what a share of "
    "thirteen to forty-eight dogs can be expected to do. A falling hazard means a dog that has "
    "survived longer is at lower risk per day than one that has just finished treatment, and "
    "the ordinary reason for that is a MIXTURE: some dogs are cured and the rest relapse on "
    "their own schedule, so the survivors are progressively enriched for the cured ones. The "
    "untreated arm shows no such thing, which is the right control: if the falling hazard were "
    "an artefact of how dogs are followed it would appear in both arms."
)

WHY_THIS_MATTERS_MORE_THAN_THE_FIT = (
    "This line already held that the data require about 4.7 logs of spread in the starting "
    "burden, derived from the SHAPE of one relapse curve, and it already held that a cured "
    "fraction may not be read off that spread, because the spread alone fits both of the points "
    "it was derived from. The hazard falling in the treated arm and not in the untreated one is "
    "a SECOND and INDEPENDENT line of evidence for the same thing, from a different cohort, a "
    "different readout and a bigger denominator, and it is the first evidence here that the "
    "cured fraction is created by the treatment rather than present beforehand. It does not say "
    "how large that fraction is. It does say that a single curve with one shape cannot carry "
    "both arms, so the comparator is now per-arm, and the earlier single range of 0.93 to 1.15 "
    "is superseded: it was a fit to a set that did not yet contain the biggest cohort."
)


def shape_implied_by_each_arm() -> dict:
    """Each arm's own shape, with the big cohorts separated from the small ones."""
    import math
    rows: dict[str, list] = {}
    for a in ANCHORS:
        if not a.median_days or a.share >= 1.0 or a.share <= 0.0 or a.day == a.median_days:
            continue
        try:
            k = math.log(math.log(a.share) / math.log(0.5)) / math.log(a.day / a.median_days)
        except (ValueError, ZeroDivisionError):
            continue
        rows.setdefault(a.arm, []).append(
            {"day": a.day, "dogs": a.dogs, "share": a.share, "readout": a.readout, "shape": k})
    big = {k: v for k, v in rows.items() if max(r["dogs"] for r in v) >= BIG_COHORT}
    small = {k: v for k, v in rows.items() if k not in big}
    spans = {k: (min(r["shape"] for r in v), max(r["shape"] for r in v)) for k, v in big.items()}
    return {
        "by_arm": rows,
        "arms_with_a_hundred_dogs_or_more": tuple(sorted(big)),
        "their_shape_spans": spans,
        "the_small_cohorts_span": (
            min(r["shape"] for v in small.values() for r in v),
            max(r["shape"] for v in small.values() for r in v)) if small else None,
        "the_big_cohorts_disagree": (
            max(spans.values(), key=lambda s: s[0])[0] > min(spans.values(), key=lambda s: s[1])[1]
            if len(spans) > 1 else False),
        "and_in_which_direction": NO_SINGLE_SHAPE_FITS,
        "what_it_is_evidence_of": WHY_THIS_MATTERS_MORE_THAN_THE_FIT,
    }


def the_comparator_per_arm() -> dict:
    """The comparator the gate should use, now that one shape cannot carry both arms."""
    out = shape_implied_by_each_arm()
    spans = out["their_shape_spans"]
    return {
        "per_arm": {k: {"low": round(v[0], 3), "high": round(v[1], 3)} for k, v in spans.items()},
        "which_arm_a_gate_should_use": "the arm the programme is being compared against, which "
                                      "for every programme on this line is amputation with "
                                      "carboplatin, so the comparator is the FALLING one",
        "and_that_is_the_harder_comparator": "a falling hazard keeps more dogs alive at the long "
                                            "end, which is exactly where a durability claim is "
                                            "read, so using it makes the bar higher rather than "
                                            "lower; the same correction as the earlier one, "
                                            "found the same way and running the same direction",
        "superseded": "the single range 0.93 to 1.15 in bone.gates.COMPARATOR_SHAPE, which was "
                      "fitted before the largest cohort was in the set",
    }
