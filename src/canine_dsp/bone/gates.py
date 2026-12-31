"""THE THREE QUANTITIES EVERY VERDICT ON THIS LINE IS MEASURED AGAINST.

Nothing here is a treatment. These are the gates a programme has to pass, built before any kill
rate is entered so that no gate can be tuned to admit a programme that was already chosen:

  1. HOW FAST THE DISEASE GROWS. Every margin is a kill rate minus this. It is derived from
     intervals measured in dogs with this disease, not carried from another line, and the
     derivation is swept over its own unknowns rather than stated as one number.
  2. WHAT IS PAID ON DAY ZERO. The operation comes first in every arm of standard care, so its
     risk falls before any benefit accrues. It is decomposed per episode, never as one cohort
     average, and the patient model is derived rather than used as a discount.
  3. WHAT STANDARD CARE ALREADY ACHIEVES. The comparator is a whole survival curve. A programme
     passes only if a dog is more likely to be alive under it than under standard care, at every
     point of the curve and not only at the end.

WHAT IS DELIBERATELY NOT HERE: a kill rate, a dose, or any figure that could be chosen to make a
programme pass. The gates are fixed first and the programme is scored against them.

This module imports only the standard library and its sibling Bone modules.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

MEASURED_IN_THIS_DISEASE = "measured in dogs with this disease"
MEASURED_IN_DOGS = "measured in dogs in general"
DERIVED = "derived from measured figures"
TRANSFERRED = "transferred from another population, with the direction stated"
CLASS_ASSUMPTION = "the drug class at its maximum tolerated dose, a class assumption"
STATED_PRIOR = "a stated prior with no measurement behind it, swept"
GRADES = (MEASURED_IN_THIS_DISEASE, MEASURED_IN_DOGS, DERIVED, TRANSFERRED, CLASS_ASSUMPTION,
          STATED_PRIOR)


class UnknownName(KeyError):
    """A grade or a quantity this module does not define."""


class GateDoesNotBind(AssertionError):
    """A gate was asked to reject something it should reject, and did not."""


@dataclass(frozen=True)
class Quantity:
    """One input, with its range, how it was obtained, and which way an error in it points."""

    name: str
    low: float
    high: float
    grade: str
    source: str
    direction: str              # which way an error pushes the verdict

    def draw(self, rng: random.Random) -> float:
        return rng.uniform(self.low, self.high)


# ---------------------------------------------------------------------------------------------
# 1. HOW FAST THE DISEASE GROWS.
#
# No serial-imaging doubling time exists for this tumour in dogs (searched; the only canine growth
# series is in mice carrying a canine line, below). So it is DERIVED from three measured things:
# how long a dog lives after the deposits become visible, what burden "visible" means, and what
# burden kills. Each is a range, and the derivation is swept over all three.
#
# The interval is the strongest of the three, because it is measured in this disease, in the
# population this line treats, inside single cohorts that report both ends.
TIME_FROM_VISIBLE_TO_DEATH = Quantity(
    "days from the deposits becoming visible to death",
    64.0, 102.0, MEASURED_IN_THIS_DISEASE,
    "Difference between relapse and death in cohorts reporting both: 180 and 282 days in the "
    "standard arm of the 324-dog randomised trial (LeBlanc 2021, PMID 33753454, "
    "doi 10.1158/1078-0432.CCR-21-0315) and 257 and 321 days in 48 dogs (Bergman 1996, "
    "PMID 8683484, doi 10.1111/j.1939-1676.1996.tb02031.x).",
    "a shorter interval means faster growth, so the low end is the demanding one")

# The size at which a deposit becomes visible is MEASURED in dogs, which is why this quantity is
# not a guess: 7 to 9 mm to be reliably seen on a radiograph, against about 1 mm on CT, with only
# 9% of the deposits CT found visible on radiographs at all. The cohorts that supply the interval
# above staged relapse BY RADIOGRAPH, so the radiographic threshold is the one that belongs in
# this derivation; using the CT figure here would be mixing two definitions of the same word.
BURDEN_WHEN_FIRST_VISIBLE = Quantity(
    "log10 of the number of cells in the smallest deposit a chest radiograph shows",
    8.26, 8.58, DERIVED,
    "A nodule of 7 to 9 mm, measured as the threshold for reliable detection on a radiograph in "
    "18 dogs with confirmed lung deposits, at one gram per cubic centimetre and a thousand "
    "million cells per gram: 1.8e8 to 3.8e8 cells (Nemanic 2006, PMID 16734082, "
    "doi 10.1892/0891-6640(2006)20[508:cotras]2.0.co;2). In 33 dogs, the four whose radiographs "
    "were negative while CT was positive were ALL large or giant-breed dogs with this tumour "
    "(Armbrust 2012, PMID 22515629, doi 10.2460/javma.240.9.1088), so in this line's own "
    "population a radiograph is read LATE rather than early.",
    "reading the radiograph late means the true burden at relapse is higher, which makes the "
    "derived growth SLOWER; so this quantity is biased against the programme, in the safe "
    "direction, and the low end is the demanding one")

# Not an input to the growth bar: what the disease weighs when treatment starts, which is set by
# how it is found rather than by how it grows. Wes's standing instruction is to assume early
# detection, and the figure that assumption buys is measured: CT resolves about 1 mm, two and a
# half orders of magnitude below a radiograph. It is carried here so that the closing work cannot
# quietly assume a smaller tumour than early detection actually delivers.
BURDEN_AT_START_UNDER_EARLY_DETECTION = Quantity(
    "log10 of the number of cells in the smallest deposit CT shows",
    5.7, 6.3, DERIVED,
    "About 1 mm on CT in the same 18-dog comparison (Nemanic 2006, PMID 16734082, "
    "doi 10.1892/0891-6640(2006)20[508:cotras]2.0.co;2); 5.2e5 to 2.0e6 cells. Microscopic "
    "deposits sit below this: 2 of 10 dogs with no visible spread had them (Kerboeuf 2021, "
    "PMID 33947432, doi 10.1186/s13028-021-00608-9), so CT is a floor on what is found, not a "
    "floor on what is there.",
    "a treatment has to clear what is BELOW this too, so using it as the burden to clear "
    "flatters any programme; the microscopic finding is why the closing work sweeps below it")

# This was the softest input in the first version of this module, because it was a bare figure
# with no source: "the standard lethal burden in a large mammal". CLAUDE.md names exactly that
# defect, an uncited literal gating every margin, so it is replaced by arithmetic over a measured
# body mass, with the physical ceiling stated.
BURDEN_THAT_KILLS = Quantity(
    "log10 of the number of cells at death",
    11.0, 12.0, DERIVED,
    "At a thousand million cells per gram, 1e11 to 1e12 cells is 100 g to 1 kg of tumour. In a "
    "dog of median weight 38 kg, measured in 90 dogs with this disease (Culp 2014, "
    "PMID 25356715, doi 10.2460/javma.245.10.1141), that is 0.3% to 2.6% of body mass. The upper "
    "end is about the mass of both lungs, so it is a PHYSICAL CEILING rather than a biological "
    "estimate: a dog cannot carry more lung deposit than it has lung. The lower end is where "
    "breathing fails rather than where tissue runs out, and no canine series in this disease "
    "weighs the deposits at death (searched).",
    "a higher lethal burden means more doublings in the same interval, so faster growth; the "
    "upper end is a ceiling on anatomy, so the derived growth cannot be faster than it allows")

# An independent check, not an input: a canine line in nude mice, where nodule counts and cell
# counts per nodule were recorded at four, six, eight, ten and twelve weeks. From 5-7 cells per
# locus at four weeks to about 23 cells per nodule at six weeks is about two doublings in two
# weeks, near 0.10 per day. The host has no immune control and the line was selected over five
# passages for lung spread, so this is an UPPER bound and is used only to see whether the
# derivation above lands in the same place.
MOUSE_CHECK = (0.099, "Barroga 1999, PMID 10342286, doi 10.1292/jvms.61.361")


def growth_per_day(interval_days: float, log_visible: float, log_lethal: float) -> float:
    """Growth rate per day implied by one draw of the three inputs.

    The burdens are powers of ten, so the number of doublings between them is their difference
    divided by log10(2); the exponential rate is ln(2) times the doublings per day.
    """
    if interval_days <= 0 or log_lethal <= log_visible:
        raise UnknownName("a draw with no growth in it")
    doublings = (log_lethal - log_visible) / math.log10(2.0)
    return math.log(2.0) * doublings / interval_days


def growth_bar(draws: int = 20000, seed: int = 7) -> dict:
    """The growth rate as a swept range, with the share of variance each input carries."""
    rng = random.Random(seed)
    inputs = (TIME_FROM_VISIBLE_TO_DEATH, BURDEN_WHEN_FIRST_VISIBLE, BURDEN_THAT_KILLS)
    rates, columns = [], {q.name: [] for q in inputs}
    for _ in range(draws):
        values = [q.draw(rng) for q in inputs]
        for q, v in zip(inputs, values):
            columns[q.name].append(v)
        rates.append(growth_per_day(*values))
    rates_sorted = sorted(rates)

    def at(p: float) -> float:
        return rates_sorted[min(len(rates_sorted) - 1, int(p * len(rates_sorted)))]

    return {
        "per_day": {"median": at(0.5), "p05": at(0.05), "p95": at(0.95),
                    "lowest": rates_sorted[0], "highest": rates_sorted[-1]},
        "doubling_days": {"median": math.log(2.0) / at(0.5),
                          "fastest": math.log(2.0) / rates_sorted[-1],
                          "slowest": math.log(2.0) / rates_sorted[0]},
        "variance_share": _variance_share(columns, rates),
        "independent_check": {"mouse_upper_bound_per_day": MOUSE_CHECK[0],
                              "source": MOUSE_CHECK[1],
                              "inside_the_swept_range": rates_sorted[0] <= MOUSE_CHECK[0] <= rates_sorted[-1]},
        "grades": {q.name: q.grade for q in inputs},
    }


def _variance_share(columns: dict[str, list[float]], rates: list[float]) -> dict:
    """Share of the variance of the rate that each input carries, by squared correlation."""
    out = {}
    mean_r = sum(rates) / len(rates)
    var_r = sum((r - mean_r) ** 2 for r in rates) / len(rates)
    for name, column in columns.items():
        mean_c = sum(column) / len(column)
        var_c = sum((c - mean_c) ** 2 for c in column) / len(column)
        cov = sum((c - mean_c) * (r - mean_r) for c, r in zip(column, rates)) / len(column)
        out[name] = 0.0 if var_c == 0 or var_r == 0 else (cov ** 2) / (var_c * var_r)
    total = sum(out.values()) or 1.0
    return {k: v / total for k, v in sorted(out.items(), key=lambda kv: -kv[1])}


# ---------------------------------------------------------------------------------------------
# 2. WHAT IS PAID ON DAY ZERO.
#
# Standard care begins with an operation, so its risk is paid before any benefit exists. A
# sibling line of this project found that this timing, not the size of the risk, is what sinks a
# programme on the early part of the survival curve. Two rules from that line are applied here:
# a cohort average is never carried as one number, and the patient model is DERIVED rather than
# used as a discount.
#
# THE PATIENT MODEL. The standing assumption is an otherwise healthy, neutered dog. For this
# disease that assumption is defensible in a way it is not for every tumour: the disease presents
# as lameness and pain in a dog that is otherwise systemically well, so nothing the tumour itself
# does moves the dog out of the healthy bracket. But a major amputation in a large dog sits at the
# TOP of that bracket, not its middle, so the bracket's own figure is used as a floor and the
# whole-cohort figure as the ceiling.
ANAESTHETIC_DEATH_PER_EPISODE = Quantity(
    "chance of an anaesthetic or sedation-related death, per episode",
    0.0005, 0.0017, MEASURED_IN_DOGS,
    "98,036 dogs, prospective: 0.05% in healthy dogs (ASA 1-2, 95% CI 0.04-0.07), 0.17% overall "
    "(95% CI 0.14-0.19), 1.33% in sick dogs (ASA 3-5). 47% of the deaths happened after the "
    "procedure rather than during it (Brodbelt 2008, PMID 18466167, "
    "doi 10.1111/j.1467-2995.2008.00397.x).",
    "the healthy-dog figure flatters a programme with several procedures, so it is the floor and "
    "the whole-cohort figure the ceiling; the sick-dog figure is NOT used, because this disease "
    "does not make a dog systemically ill")

# The surgical death itself, as opposed to the anaesthetic, has NO canine figure in this disease
# (searched). What exists is a set of series that report their complications in detail and record
# no peri-operative death. That is a statement about cohort size, and it is carried as one: the
# rule of three over the pooled denominator, which is as low as these denominators can put it.
SURGICAL_DEATH_BOUND = Quantity(
    "chance of a death caused by the operation itself, as an upper bound",
    0.0, 0.03, DERIVED,
    "No death reported among about 100 limbs in the series that report complications in detail: "
    "45 dogs with a metal implant (Mitchell 2016, PMID 26731595, doi 10.1111/vsu.12423), 27 "
    "limbs (Seguin 2017, PMID 28792618, doi 10.1111/vsu.12698), 20 dogs randomised between two "
    "techniques (Liptak 2006, PMID 16911152, doi 10.1111/j.1532-950X.2006.00185.x) and 8 dogs "
    "(Hodge 2011, PMID 21311080, doi 10.5326/JAAHA-MS-5504). Rule of three on 100 with no event "
    "gives 3%.",
    "this is a bound set by the SIZE of the published series, not a measurement of the "
    "operation; it cannot fall below about 3% whatever the surgery does, so a gate that rejects "
    "a programme on this number alone is rejecting it for the size of its evidence")

# Harms of the limb-sparing arm that are NOT deaths, and one of them is not even a cost.
LIMB_SPARING_COMPLICATIONS = (
    ("infection of the implant or graft", "12 of 27 limbs; 62.5% of 8 dogs",
     "Seguin 2017, PMID 28792618, doi 10.1111/vsu.12698; Hodge 2011, PMID 21311080, "
     "doi 10.5326/JAAHA-MS-5504"),
    ("mechanical failure of the construct", "15 of 27 limbs; implant loosening in 3 of 8",
     "Seguin 2017, PMID 28792618; Hodge 2011, PMID 21311080"),
    ("regrowth in the field", "2 of 27 limbs; 2 of 8 dogs; 24% of 45; up to 28% in earlier series",
     "Seguin 2017, PMID 28792618; Hodge 2011, PMID 21311080; Mitchell 2016, PMID 26731595; "
     "Withrow 2004, PMID 15231525, doi 10.1245/ASO.2004.10.008"),
    ("the bone breaking after focused radiation instead of surgery", "41% of 123 dogs",
     "Martin 2021, PMID 33403752, doi 10.1111/vco.12674"),
)

# The finding that has to be carried with them, because it points the other way and is measured
# in a randomised comparison: dogs whose implant became INFECTED lived LONGER.
INFECTION_IS_NOT_ONLY_A_COST = (
    "In 20 dogs randomised between two limb-sparing techniques, median survival was 685 days in "
    "the dogs that developed a post-operative infection against 289 days in those that did not "
    "(p = 0.034), and the same direction held for construct failure (685 against 322 days, "
    "p = 0.042).",
    "Liptak 2006, PMID 16911152, doi 10.1111/j.1532-950X.2006.00185.x",
    "So a complication of the limb-sparing arm is also an innate-immune activation, which is a "
    "treatment class in this line's own catalogue. It is NOT scored as a benefit here: 20 dogs, "
    "not randomised ON infection, and the effect could be confounded by how long a dog has to "
    "live to develop one. It is carried because any honest charge for this complication has to "
    "state that the evidence on its sign is mixed.")


def day_zero_charge(episodes: int, rng: random.Random | None = None,
                    draws: int = 20000) -> dict:
    """Chance of dying from the treatment before it can do anything, for a given programme.

    `episodes` is the number of anaesthetic episodes the programme needs: one for an amputation,
    more for a limb-sparing construct with its revisions, many for a course of radiation. The
    charge is per EPISODE and compounded, never a single cohort average.
    """
    if episodes < 0:
        raise UnknownName("a programme cannot have a negative number of procedures")
    rng = rng or random.Random(11)
    out = []
    for _ in range(draws):
        per = ANAESTHETIC_DEATH_PER_EPISODE.draw(rng)
        surgical = SURGICAL_DEATH_BOUND.draw(rng)
        out.append(1.0 - (1.0 - per) ** episodes * (1.0 - surgical))
    out.sort()
    return {"episodes": episodes,
            "median": out[len(out) // 2],
            "p05": out[int(0.05 * len(out))],
            "p95": out[int(0.95 * len(out))],
            "anaesthetic_only_median": 1.0 - (1.0 - 0.0011) ** episodes,
            "dominated_by": "the unmeasured surgical death, whose bound is set by cohort size"}


# The rate measured in dogs that are systemically ill, which this line's charge deliberately does
# NOT use, because the case under analysis is an early-detected dog that is well apart from a
# lame leg. It is kept here so the charge can be CONDITIONED and shown, rather than averaged: a
# sibling line found the same schedule giving 1.4% mortality in an early-stage dog and 28.5% in a
# late-stage one, where the one cohort figure of about 4% hid both conclusions.
ANAESTHETIC_DEATH_IF_THE_DOG_IS_ILL = Quantity(
    "chance of an anaesthetic-related death per episode in a dog that is systemically ill",
    0.0133, 0.0133, MEASURED_IN_DOGS,
    "1.33% in dogs graded ASA 3 to 5 in the same 98,036-dog prospective study (Brodbelt 2008, "
    "PMID 18466167, doi 10.1111/j.1467-2995.2008.00397.x). A single figure, not a range, because "
    "the study reports it as one.",
    "this is the figure for the dog this line is NOT treating, and it is twelve to twenty-six "
    "times the figure for the dog it is")


def day_zero_charge_conditioned(episodes: int, draws: int = 20000) -> dict:
    """The same programme priced for the dog it is meant for and for a dog that is already ill.

    Averaging those two is the error: one number hides both conclusions. The case under analysis
    is the first column; the second is here so that the difference is visible rather than buried,
    and so that anyone extending this work to a dog with visible spread knows what changes.
    """
    well = day_zero_charge(episodes, draws=draws)
    rng = random.Random(29)
    ill = []
    for _ in range(draws):
        per = ANAESTHETIC_DEATH_IF_THE_DOG_IS_ILL.draw(rng)
        surgical = SURGICAL_DEATH_BOUND.draw(rng)
        ill.append(1.0 - (1.0 - per) ** episodes * (1.0 - surgical))
    ill.sort()
    return {"episodes": episodes,
            "the_dog_this_line_treats": {"median": well["median"], "p05": well["p05"],
                                         "p95": well["p95"]},
            "a_dog_already_systemically_ill": {"median": ill[draws // 2],
                                               "p05": ill[int(0.05 * draws)],
                                               "p95": ill[int(0.95 * draws)]},
            "ratio_of_medians": (ill[draws // 2] / well["median"]) if well["median"] else None,
            "why_not_averaged": (
                "the two are different dogs, not two draws from one population. The case under "
                "analysis is an early-detected dog, well apart from a lame leg, so the healthy "
                "bracket is the condition and the ill bracket is shown beside it. A cohort "
                "average would be a statement about neither.")}


# ---------------------------------------------------------------------------------------------
# 3. WHAT STANDARD CARE ALREADY ACHIEVES.
#
# The comparator is a whole curve, not a median. A sibling line of this project was ahead of
# standard care at the only point it had ever scored itself (18 months) and BEHIND it for the
# first three months, because it paid two operations up front; nothing in its model could see
# that until the comparator became a curve.
#
# Two further rules are applied. The arm that pays a cost is charged for it: every arm of standard
# care here includes the amputation, so the amputation is netted out of both sides rather than
# charged to a new programme alone. And the comparator is standard care, not nothing: against
# doing nothing in a disease that is nearly always fatal, a survival constraint cannot bind.
ARMS = {
    "nothing beyond pain relief": (
        134.0, 162,
        "Amputation alone, median 19.2 weeks in 162 dogs, 72.5% dead of spread already under way "
        "(Spodnick 1992, PMID 1577656). This is the floor, and it is the same operation the other "
        "arms pay for, which is why it is netted out of both sides."),
    "amputation and carboplatin": (
        282.0, 324,
        "Standard arm of the 324-dog randomised trial: relapse at 180 days, death at 282 "
        "(LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315)."),
    "amputation and chemotherapy, pooled": (
        284.0, 470,
        "470 dogs across protocols: relapse 291 days, death 284; no protocol beat another "
        "(Selmic 2014, PMID 24512451, doi 10.1111/jvim.12313)."),
    "amputation and cisplatin, single centre": (
        321.0, 48,
        "48 dogs: relapse 257 days, death 321 (Bergman 1996, PMID 8683484, "
        "doi 10.1111/j.1939-1676.1996.tb02031.x)."),
}

# The cohorts disagree by more than a factor of two on time to relapse and by about 40 days on
# median survival, so the comparator is a RANGE of curves. The shape is swept too, because no
# canine series in this disease publishes a curve this line could read off: k = 1 is a constant
# hazard, k = 2 is a hazard that rises with time, which is what a cohort with one dominant and
# progressive failure mode looks like.
COMPARATOR_MEDIAN = Quantity(
    "median survival of standard care, days",
    282.0, 321.0, MEASURED_IN_THIS_DISEASE,
    "The three cohorts that report a median survival under standard care: 282 days in 324 dogs "
    "(LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315), 284 in 470 (Selmic 2014, "
    "PMID 24512451, doi 10.1111/jvim.12313) and 321 in 48 (Bergman 1996, PMID 8683484, "
    "doi 10.1111/j.1939-1676.1996.tb02031.x).",
    "a higher comparator median is harder to beat, so the high end is the demanding one and the "
    "gate is run at both")

COMPARATOR_SHAPE = Quantity(
    "shape of the comparator's survival curve, for the arm every programme here is compared to",
    0.667, 0.880, MEASURED_IN_THIS_DISEASE,
    "PER ARM, because one shape cannot carry both arms. Four shares from the standard-of-care "
    "arm of a 309-dog randomised trial, the largest cohort in this disease, read on its own "
    "median and on both readouts: 43.9% alive and 27.5% disease-free at one year, 24.8% and "
    "14.3% at two (LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315). They imply "
    "0.667 to 0.880, a FALLING hazard. Amputation alone, the other cohort of more than a hundred "
    "dogs, implies 1.021 to 1.136, a constant one (Spodnick 1992, PMID 1577656), and the two do "
    "not overlap. A falling hazard in the treated arm and a constant one in the untreated arm is "
    "the signature of a mixture: some dogs cured and the rest relapsing, so survivors are "
    "enriched for the cured ones. Every programme on this line is compared against amputation "
    "with carboplatin, so the comparator is the falling one, which is also the HARDER one, "
    "because a falling hazard keeps more dogs alive at exactly the long end a durability claim "
    "is read from. See calibration.shape_implied_by_each_arm and the_comparator_per_arm. "
    "SUPERSEDES 0.93 to 1.15, itself a genuine joint fit but to a set that did not yet contain "
    "the largest cohort; and before that a stated prior of 1.0 to 2.0, and a first correction to "
    "0.96-1.10 taken from the range of each cohort's POINT estimate, which is not a fit because "
    "it ignores the denominators. The small cohorts, thirteen to forty-eight dogs, span 0.435 to "
    "3.147 between them and identify nothing, which is what shares of that size do.",
    4)

COMPARATOR_SHAPE_UNTREATED = Quantity(
    "shape of the survival curve for the operation on its own",
    1.021, 1.136, MEASURED_IN_THIS_DISEASE,
    "162 dogs, 11.5% alive at one year and 2.0% at two on a 134-day median (Spodnick 1992, PMID "
    "1577656). Held separately rather than merged with the treated arm, because the difference "
    "between the two is itself the evidence, and a later reader should be able to see the "
    "comparison that produced the per-arm comparator rather than only its conclusion.",
    2)


def survival(day: float, median: float, shape: float) -> float:
    """Share still alive at `day` on a curve with this median and this shape."""
    if median <= 0 or shape <= 0 or day < 0:
        raise UnknownName("a curve needs a positive median and shape")
    return math.exp(-math.log(2.0) * (day / median) ** shape)


def comparator_curve(days: tuple[float, ...] = (30, 90, 180, 365, 730, 1095, 3650)) -> dict:
    """The comparator at each point, across the measured spread and both shapes."""
    out = {}
    for day in days:
        values = [survival(day, m, k)
                  for m in (COMPARATOR_MEDIAN.low, COMPARATOR_MEDIAN.high)
                  for k in (COMPARATOR_SHAPE.low, COMPARATOR_SHAPE.high)]
        out[int(day)] = {"lowest": min(values), "highest": max(values)}
    return out


def beats_standard_care(programme: dict[float, float],
                        median: float | None = None, shape: float | None = None) -> dict:
    """Does a programme leave more dogs alive than standard care, at EVERY point of the curve?

    `programme` maps a day to the share of dogs alive under the programme. The verdict is the
    conjunction over the days given: a programme that is ahead at 540 days and behind at 30 has
    NOT passed, and the days where it is behind are named.
    """
    if not programme:
        raise UnknownName("a programme with no survival curve cannot be scored")
    corners = ([(median, shape)] if median is not None and shape is not None else
               [(m, k) for m in (COMPARATOR_MEDIAN.low, COMPARATOR_MEDIAN.high)
                for k in (COMPARATOR_SHAPE.low, COMPARATOR_SHAPE.high)])
    behind, ahead, at = [], [], {}
    for day in sorted(programme):
        # The hardest comparator to beat AT THIS DAY, not one fixed end of the range. Which end
        # is demanding changes with the day once the shape is near a constant hazard: a higher
        # shape puts more of the comparator's dogs alive early and fewer late, so a single end
        # is demanding at one end of the curve and generous at the other. Taking the maximum per
        # day removes the choice, and it is the conservative reading everywhere.
        theirs = max(survival(day, m, k) for m, k in corners)
        at[int(day)] = theirs
        (ahead if programme[day] >= theirs else behind).append(
            (int(day), round(programme[day] - theirs, 4)))
    return {"passes": not behind,
            "behind_at": tuple(behind),
            "ahead_at": tuple(ahead),
            "comparator": ({"median_days": median, "shape": shape}
                           if median is not None and shape is not None
                           else {"swept_corners": tuple(corners)}),
            "comparator_at": at,
            "worst_point": min(behind, key=lambda x: x[1]) if behind else None}


def the_gates() -> dict:
    """Everything this module fixes, before any treatment is entered."""
    return {
        "growth": growth_bar(),
        "day_zero_for_one_amputation": day_zero_charge(1),
        "comparator": comparator_curve(),
        "burden_at_start_under_early_detection": {
            "log10_cells": (BURDEN_AT_START_UNDER_EARLY_DETECTION.low,
                            BURDEN_AT_START_UNDER_EARLY_DETECTION.high),
            "grade": BURDEN_AT_START_UNDER_EARLY_DETECTION.grade},
    }


def verify_the_gates_bite() -> dict:
    """Build things that SHOULD fail and confirm they do.

    A sibling line shipped a constraint that matched nothing and passed silently, and another
    shipped a guard that was never run. So each gate is handed a case it must reject.
    """
    checks = {}

    # A programme that is ahead only at the end must fail, because that is the real failure a
    # sibling line found in itself.
    late_only = {30: 0.80, 90: 0.75, 180: 0.70, 365: 0.60, 730: 0.50}
    verdict = beats_standard_care(late_only)
    if verdict["passes"]:
        raise GateDoesNotBind("a programme behind early was not rejected")
    checks["a programme ahead only at the end is rejected"] = verdict["behind_at"]

    # A programme that is ahead everywhere must pass, or the gate rejects everything.
    days = (30, 90, 180, 365, 730)
    hardest = beats_standard_care({d: 0.0 for d in days})["comparator_at"]
    everywhere = {d: min(0.999, hardest[d] + 0.05) for d in days}
    if not beats_standard_care(everywhere)["passes"]:
        raise GateDoesNotBind("a programme ahead at every point was rejected")
    checks["a programme ahead at every point passes"] = True

    # The day-zero charge must rise with the number of procedures, or it is not per episode.
    one, ten = day_zero_charge(1)["median"], day_zero_charge(10)["median"]
    if not ten > one:
        raise GateDoesNotBind("the day-zero charge does not count procedures")
    checks["ten procedures cost more than one"] = (round(one, 4), round(ten, 4))

    # The growth bar must move when its dominant input moves, or the sweep is decoration.
    base = growth_bar(draws=4000)["per_day"]["median"]
    slower = growth_per_day(TIME_FROM_VISIBLE_TO_DEATH.high, 8.42, 11.5)
    faster = growth_per_day(TIME_FROM_VISIBLE_TO_DEATH.low, 8.42, 11.5)
    if not faster > base > slower:
        raise GateDoesNotBind("the growth bar does not respond to the interval it is derived from")
    checks["the growth bar responds to its dominant input"] = (
        round(slower, 4), round(base, 4), round(faster, 4))
    return checks


# The sign of the coupling between the growth bar's own inputs, which decides whether an error in
# one compounds an error in the other. A sibling line found this matters and that the answer
# depends on how the bar was derived: from a burden-to-death traverse the two COMPOUND, from
# regrowth measured under a drug they OPPOSE, and from a ratio the fault cannot arise at all
# because volume and density cancel.
COMPARATOR_SHAPE_UNTREATED = Quantity(
    "shape of the survival curve for the operation on its own",
    1.021, 1.136, MEASURED_IN_THIS_DISEASE,
    "162 dogs, 11.5% alive at one year and 2.0% at two on a 134-day median (Spodnick 1992, PMID "
    "1577656). Held separately rather than merged with the treated arm, because the difference "
    "between the two is itself the evidence: it is kept so that a later reader can see the "
    "comparison that produced the per-arm comparator rather than only its conclusion.",
    1)

HOW_THIS_BAR_WAS_DERIVED = {
    "method": "a burden-to-death traverse: the number of cells in the smallest deposit an image "
              "shows, the number of cells at death, and the measured days between those two "
              "points",
    "so_the_coupling": "COMPOUNDS. An error that puts the starting burden too low also puts the "
                       "logs to traverse too high, and both push the derived growth rate in the "
                       "same direction, so the two errors multiply rather than cancel.",
    "which_input_dominates": "the days from visible disease to death, at 64% of the variance, and "
                             "it is the one input measured in dogs with this disease",
    "what_would_remove_the_coupling": "a bar derived from a RATIO of two volumes measured the same "
                                      "way, where the cell density cancels. No serial imaging of "
                                      "this disease in dogs was found that would give one.",
    "the_consequence_for_the_clearance_arithmetic": "the starting burden and the growth rate are "
        "NOT independent inputs there, so sweeping them independently understates the spread. "
        "The log-kill requirement is derived from the same two quantities, which is why "
        "bone.clearance derives the burden twice and reports the agreement rather than averaging "
        "the two derivations.",
}


# ---------------------------------------------------------------------------------------------
# A growth rate per stratum, because one rate hands every stratum the easiest target
# ---------------------------------------------------------------------------------------------

WHY_ONE_RATE_IS_WRONG = (
    "THE GROWTH RATE IS THE DENOMINATOR OF EVERY CLEARANCE REQUIREMENT ON THIS LINE, so one rate "
    "across strata hands the worst stratum the easiest target and the best stratum a bar it does "
    "not need. The prognostic groups in this disease are not a modelling convenience: they are "
    "stratification factors that the trials themselves randomised on, so each has its own "
    "measured disease-free interval in the same cohort, under the same protocol, read by the "
    "same radiologists. That makes the ratio between strata a measurement rather than a transfer."
)

# Each stratum's own disease-free interval, all from the same arm of the same trial unless said.
STRATA: dict[str, tuple[float, int, str]] = {
    "no proximal humerus, normal alkaline phosphatase": (
        210.0, 0, "the best of the four blocks the trial randomised on"),
    "proximal humerus, raised alkaline phosphatase": (
        131.0, 0, "the worst of the four blocks"),
}
STRATA_SOURCE = ("LeBlanc 2021, PMID 33753454, doi 10.1158/1078-0432.CCR-21-0315; the "
                 "disease-free intervals of the four randomisation blocks within one arm, "
                 "stratified prospectively on tumour location and alkaline phosphatase")

A_SECOND_AXIS = (40.0, "kg", 0.007,
                 "dogs under 40 kg lived significantly longer, p = 0.007 in 48 dogs (Bergman "
                 "1996, PMID 8683484, doi 10.1111/j.1939-1676.1996.tb02031.x). A third axis, "
                 "and not one this line can combine with the other two, because no cohort "
                 "reports the cross")


def growth_bar_per_stratum() -> dict:
    """The growth rate scaled to each stratum, from the ratio of their measured intervals.

    THE RATIO TRAVELS, NOT THE RATE. Each block's disease-free interval is a time to a detectable
    burden, so for a common detection threshold the implied growth rates are in inverse ratio to
    those intervals. That ratio is measured inside one arm of one trial, which is what makes it
    usable; the absolute rate still comes from this line's own derivation.
    """
    base = growth_bar()["per_day"]
    intervals = {k: v[0] for k, v in STRATA.items()}
    reference = sum(intervals.values()) / len(intervals)
    out = {}
    for name, days in intervals.items():
        factor = reference / days
        out[name] = {
            "disease_free_interval_days": days,
            "factor_on_the_growth_rate": factor,
            "median_rate": base["median"] * factor,
            "p05": base["p05"] * factor,
            "p95": base["p95"] * factor,
            "doubling_days": math.log(2.0) / (base["median"] * factor),
            "note": STRATA[name][2],
        }
    spread = max(v["median_rate"] for v in out.values()) / min(
        v["median_rate"] for v in out.values())
    return {
        "by_stratum": out,
        "one_rate_for_every_dog": base["median"],
        "spread_between_the_best_and_worst_stratum": spread,
        "source": STRATA_SOURCE,
        "a_third_axis_not_combined": A_SECOND_AXIS,
        "why": WHY_ONE_RATE_IS_WRONG,
        "the_ratio_is_an_upper_bound_on_the_growth_difference": (
            "THE INTERVALS ARE MEASURED UNDER TREATMENT, so the 1.60-fold ratio between the best "
            "and worst block is a composite of how fast each stratum grows and how well each "
            "responds, and attributing all of it to growth is the generous reading of a "
            "difference in growth. The trial's own subgroup analysis says the response differs "
            "too: within the arm that received the extra agent the blocks separated, and within "
            "the arm that did not they did not, which is itself a statement that the strata "
            "respond differently rather than only growing differently. So the per-stratum rates "
            "here are CEILINGS on the spread, and a cohort reporting each block's interval "
            "WITHOUT adjuvant treatment would be what separates the two halves. None exists: the "
            "162-dog amputation-alone cohort is not stratified on either axis."),
        "what_it_does_to_the_requirement": (
            "the clearance requirement is a BURDEN in logs and does not move with the growth "
            "rate, but what each agent DELIVERS does, because a one-off kill read off a measured "
            "delay is g*dt/ln(10). So the worst stratum is credited with MORE logs from the same "
            "drug, not fewer, and the stratum that needs the most help is the one the arithmetic "
            "flatters. That is the opposite of the intuition and it is why the per-stratum rate "
            "has to be carried rather than noted: the correct comparison is per stratum, with "
            "each stratum's delay measured in that stratum, and no cohort on this line reports "
            "a per-stratum delay for any agent except the one that supplied these intervals."),
    }
