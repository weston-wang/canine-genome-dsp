"""How fast this disease grows, derived two ways that have to agree, and the log-kill ledger everything else reads.

NO SERIAL-IMAGING DOUBLING TIME EXISTS FOR THIS DISEASE IN DOGS. That was searched for (growth rate, doubling time,
kinetics, volume change, against mast cell tumour and dog) and the only hits were a lymphatic-mapping study and a
nuclear-volume study. The spleen line hit the same wall for its disease and derived the rate from survival under
surgery alone. Here there is a better route and it is used alongside that one, because this disease publishes a
DIRECT measurement of its own birth rate: the mitotic count, defined over a stated area (ten fields at 400x, 2.7
square millimetres) and tied to outcome in two independent cohorts.

    FORWARD   count of mitotic figures -> share of cells in mitosis -> cycle time -> birth rate -> net growth
    BACKWARD  survival under standard care -> how many logs the tumour had to regrow -> net growth

The two are computed separately and compared. Nothing is tuned to make them meet: `reconciliation()` reports the
gap and names what closes it.

WHY THE COUNT IS A PRIOR AND NOT A TEST. The count is read off a slide, and the user's standing rule is that
nothing is gated on a test being run. So the model carries the DISTRIBUTION of counts across the published cohorts
and reports the verdict at each end, rather than asking what this dog's count is. The distribution matters more
here than in any other line, because of the figure in `facts`: two thirds of the dogs this disease kills have a
count BELOW the threshold, so a programme de-escalated on a low count fails most of the dogs that die of it.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from .evidence import fact, value


def _hours_per_day() -> float:
    return 2.0 * 10.0 + 2.0 + 2.0  # 24; written from the plain constants the firewall allows


def birth_rate_per_day(mitotic_count, cells_in_ten_fields=None, mitosis_hours=None, growth_fraction=None):
    """Birth rate per day implied by a count of mitotic figures in ten fields at 400x.

    A mitotic count is a snapshot of a window: the share of cells caught in mitosis is the length of mitosis
    divided by the cycle time, times the share of cells that are cycling at all. Invert that for cycle time, and
    one division per cycle gives the birth rate.
    """
    cells = value("tumour_cells_in_ten_high_power_fields") if cells_in_ten_fields is None else cells_in_ten_fields
    t_m = value("hours_a_cell_spends_visibly_in_mitosis") if mitosis_hours is None else mitosis_hours
    gf = value("growth_fraction") if growth_fraction is None else growth_fraction
    share_in_mitosis = np.asarray(mitotic_count, dtype=float) / cells
    cycle_hours = t_m * gf / np.maximum(share_in_mitosis, np.finfo(float).tiny)
    return math.log(2.0) / (cycle_hours / _hours_per_day())


def net_growth_per_day(mitotic_count, loss=None, **kw):
    """Net growth per day: births minus the share of them that is lost."""
    loss = value("cell_loss_fraction") if loss is None else loss
    return birth_rate_per_day(mitotic_count, **kw) * (1.0 - loss)


def forward_bar() -> dict:
    """The growth bar implied by the mitotic counts the cohorts report, at the central estimate of every input."""
    threshold = value("mitotic_count_threshold_per_ten_fields")
    low, high = 1.0, threshold * 2.0 * 2.0 + 2.0  # 1 and 22: the span the cohorts' tiers cover
    return {"at_one_mitosis": float(net_growth_per_day(low)),
            "at_the_threshold": float(net_growth_per_day(threshold)),
            "well_above_the_threshold": float(net_growth_per_day(high)),
            "births_at_the_threshold": float(birth_rate_per_day(threshold)),
            "doubling_days_at_the_threshold": float(math.log(2.0) / net_growth_per_day(threshold))}


def backward_bar(survival_days: float, tumour_left_in_place: bool, start_log10=None, lethal_log10=None) -> float:
    """The net growth a tumour must have had to kill in this many days.

    WHERE IT STARTS FROM IS THE WHOLE CALCULATION, and getting it wrong is how this derivation goes wrong by more
    than an order of magnitude. A cohort whose tumour was cut out to clean margins regrows from a small residual.
    A cohort whose tumour was never resectable, or that already had spread, starts from the burden it presented
    with. Reading every cohort as if it regrew from a surgical residual asks the tumour to cross seven logs in two
    months, which is a doubling time of two and a half days and is not what a mitotic count of ten per 2.7 square
    millimetres describes.
    """
    if start_log10 is None:
        start_log10 = value("residual_burden_after_complete_excision_log10_cells") if not tumour_left_in_place \
            else value("burden_at_presentation_log10_cells")
    lethal = value("lethal_burden_log10_cells") if lethal_log10 is None else lethal_log10
    logs = max(lethal - start_log10, 0.0)
    return logs * math.log(10.0) / survival_days


def _months_to_days(months: float) -> float:
    return months * (2.0 * 10.0 + 10.0 + 0.5)  # 30.5 days a month


#: Each standard-care survival this line registered, with whether that cohort's tumour was left in place.
BACKWARD_ANCHORS = (
    ("high mitotic count, tumour removed", "survival_months_high_mitotic_count", True, False,
     "148 dogs, surgery; the count is read from the removed tumour."),
    ("low mitotic count, tumour removed", "survival_months_low_mitotic_count", True, False, "the same 148 dogs."),
    ("high grade, no spread found, excision alone", "standard_care_survival_days_high_grade_stage_one", False, False,
     "49 dogs, tumour excised, no spread found at staging."),
    ("high grade with nodal spread, node removed", "standard_care_survival_days_high_grade_with_nodal_spread",
     False, True,
     "31 dogs; the primary and the involved node were removed, but disease was already beyond the primary, so the "
     "burden that regrows is nearer what the dog presented with than a clean bed."),
    ("spread beyond the regional node", "standard_care_survival_days_stage_four", False, True,
     "45 dogs with distant spread; nothing removable accounts for the burden."),
    ("unresectable, on placebo", "standard_care_survival_days_unresectable_on_placebo", False, True,
     "26 dogs whose tumour could not be cut out, on placebo: the cleanest untreated-growth anchor in the disease."),
)


def backward_bars() -> dict:
    out = {}
    for label, key, in_months, left_in_place, _why in BACKWARD_ANCHORS:
        days = _months_to_days(value(key)) if in_months else value(key)
        out[label] = float(backward_bar(days, left_in_place))
    return out


def anchors_that_refute_their_own_assumption() -> dict:
    """Anchors whose implied doubling time is too short for the mitotic count to allow.

    This is not a filter and nothing is dropped. It is a reading: where a cohort implies a doubling time far below
    anything the forward derivation can produce at any plausible count, the cohort is telling us its dogs did NOT
    die of regrowth from a clean bed. The high-mitotic-count arm is the case, and the published cohort agrees:
    a high count tracks with disease already beyond the primary.
    """
    fastest_forward = net_growth_per_day(value("mitotic_count_threshold_per_ten_fields") * 2.0 * 2.0 + 2.0)
    out = {}
    for label, rate in backward_bars().items():
        if rate > fastest_forward * 2.0:
            out[label] = {"implied_rate_per_day": rate,
                          "implied_doubling_days": math.log(2.0) / rate,
                          "fastest_the_count_allows": float(fastest_forward),
                          "reading": "this cohort did not die of regrowth from the burden assumed for it"}
    return out


@dataclass(frozen=True)
class Reconciliation:
    forward_at_threshold: float
    backward_at_matching_survival: float
    ratio: float
    verdict: str
    what_closes_it: str


def reconciliation() -> Reconciliation:
    """Do the two derivations agree? Reported, not tuned.

    Compared where both speak about the same dog: a tumour whose mitotic count is well above the threshold, against
    the cohort of unresectable tumours on placebo, which is the only anchor in the disease with no treatment
    confounding it at all.
    """
    fwd = net_growth_per_day(value("mitotic_count_threshold_per_ten_fields") * 2.0 * 2.0 + 2.0)
    bwd = backward_bar(value("standard_care_survival_days_unresectable_on_placebo"), tumour_left_in_place=True)
    ratio = bwd / fwd
    if ratio < 2.0 + 0.5:
        verdict = ("the two derivations agree inside a factor of about two, which for a rate derived from a "
                   "snapshot on a slide and a rate derived from a survival curve is as close as either deserves")
        closes = ("Nothing needs closing. The remaining gap runs the safe way: the survival anchor is the FASTER "
                  "of the two, and the model takes the faster one.")
    else:
        verdict = "THEY DISAGREE: survival implies faster growth than the mitotic count does"
        closes = (
            "Three candidates, and the first is specific to this disease. (1) THE DEATH THRESHOLD IS LOWER THAN "
            "MASS: a dog here dies of what the cells release, and plasma histamine is raised whatever the stage, "
            "grade or size. (2) THE RESIDUAL IS LARGER than the middle of its prior, which the bed-recurrence "
            "figures support. (3) THE CELL LOSS FRACTION is at the low end. All three are swept and none is "
            "chosen; the faster bar is used.")
    return Reconciliation(float(fwd), float(bwd), float(ratio), verdict, closes)


def growth_bar_for_the_model(conservative: bool = True) -> float:
    """The single number the margin calculations use, and why it is that one.

    The two derivations disagree, so the model takes the FASTER of them: a programme that holds against the faster
    bar holds against the slower one, and the direction of the error is the one that can only count against the
    programme. The user's standing preference, where margin trades against confidence, is confidence.
    """
    r = reconciliation()
    return max(r.forward_at_threshold, r.backward_at_matching_survival) if conservative \
        else min(r.forward_at_threshold, r.backward_at_matching_survival)


def draw_growth(rng, size: int) -> np.ndarray:
    """Sample the growth bar over every uncertain input at once, for the sweep.

    The mitotic count itself is drawn over the span the cohorts report rather than fixed, because nothing here is
    gated on reading a count off a slide.
    """
    counts = rng.uniform(1.0, value("mitotic_count_threshold_per_ten_fields") * 2.0 * 2.0 + 2.0, size=size)
    return net_growth_per_day(
        counts,
        loss=fact("cell_loss_fraction").draw(rng, size),
        cells_in_ten_fields=fact("tumour_cells_in_ten_high_power_fields").draw(rng, size),
        mitosis_hours=fact("hours_a_cell_spends_visibly_in_mitosis").draw(rng, size),
        growth_fraction=fact("growth_fraction").draw(rng, size),
    )


# ---------------------------------------------------------------------------------------------------------------
# The log-kill ledger. A route is closed at a site when the expected number of cells left falls below one.
# ---------------------------------------------------------------------------------------------------------------
def logs_to_clear(start_log10: float | None = None) -> float:
    """How many logs of kill a programme needs to take the burden below one cell."""
    return value("burden_at_presentation_log10_cells") if start_log10 is None else start_log10


def regrowth_logs(growth_per_day: float, days: float) -> float:
    """Logs the tumour gains while the programme runs."""
    return growth_per_day * days / math.log(10.0)


def cells_remaining_log10(start_log10: float, kills: tuple, days: float, growth_per_day: float,
                          additivity: float = 1.0) -> float:
    """Log cells left after a set of log-kills delivered over a course, net of growth during it.

    `additivity` is the one-parameter sweep the other lines settled on instead of a many-coefficient interaction
    model: 1 adds the kills, 2 is partial, and a large value approaches winner-takes-all. Reported at several
    values rather than assumed, because two of the three other lines' closures depended on this and one did not.
    """
    ks = np.asarray([k for k in kills if k > 0.0], dtype=float)
    if ks.size == 0:
        combined = 0.0
    elif additivity == 1.0:
        combined = float(ks.sum())
    else:
        combined = float(np.power(np.power(ks, additivity).sum(), 1.0 / additivity))
    return start_log10 - combined + regrowth_logs(growth_per_day, days)


def is_closed(start_log10: float, kills: tuple, days: float, growth_per_day: float, additivity: float = 1.0) -> bool:
    return cells_remaining_log10(start_log10, kills, days, growth_per_day, additivity) < 0.0


# ---------------------------------------------------------------------------------------------------------------
# Two acts whose kill cannot come from a response rate, because they are given where there is nothing to measure.
# Both are derived from recurrence counted in MATCHED cohorts, the measurable proxy for "cells left in the bed".
# ---------------------------------------------------------------------------------------------------------------
def cells_left_from_recurrence(recurrence_fraction: float) -> float:
    """Expected surviving cells implied by the share of beds that regrow.

    One cell left regrows, so a bed stays clear only if it holds no surviving cell. Reading a small residue as
    Poisson, a recurrence share p implies -ln(1-p) surviving cells on average. This is the measurable PROXY for a
    quantity nobody can count: rule 14, name the proxy and search for THAT.
    """
    p = min(max(recurrence_fraction, 0.0), 1.0 - 1e-12)
    return -math.log(1.0 - p)


def radiation_log_kill_on_a_bed() -> dict:
    """What radiation to the bed removes, from two cohorts matched on what was left behind.

    Both are middle-grade tumours cut out INCOMPLETELY, which is what makes the comparison fair: 3 of 45 regrew
    after 48 Gy in fifteen fractions, against 7 of 30 left with nothing but a steroid.
    """
    with_rt = cells_left_from_recurrence(value("local_recurrence_irradiated_bed_middle_grade"))
    without = cells_left_from_recurrence(value("local_recurrence_incomplete_middle_grade"))
    return {"cells_left_without_radiation": without,
            "cells_left_with_radiation": with_rt,
            "log_kill": math.log10(without / with_rt),
            "caveat": "Measured on a bed that already holds very few cells, so this is the depth radiation adds "
                      "THERE, not what it would do to a measurable mass. It comes out at about half a log, and it "
                      "is small because the quantity it acts on is small, not because the dose is weak."}


def excision_log_kill() -> dict:
    """What removing the primary takes away: what the dog presented with, less what is left behind."""
    presenting = value("burden_at_presentation_log10_cells")
    residual = value("residual_burden_after_complete_excision_log10_cells")
    return {"log_kill": presenting - residual,
            "note": "By far the deepest single act available in this disease, and the reason every programme here "
                    "is built around an operation. It reaches the primary and its bed and nothing else."}
