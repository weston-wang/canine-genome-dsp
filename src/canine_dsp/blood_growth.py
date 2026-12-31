"""The growth bar: what a programme's kill has to beat, derived rather than typed.

WHY THIS MODULE IS SEPARATE AND WHY NOTHING IN IT IS TYPED

A growth bar multiplies into every margin on a line, so a bare literal there is the single
highest-leverage defect available, and this project has already shipped one: an uncited growth
figure gating every margin, found only when an audit graded each live input against the owner's
bar. So the bar here is COMPUTED from canine remission-and-relapse kinetics in this disease:

    a clone the treatment did not control regrew from the burden a remission left it at to the
    burden at which the disease becomes visible again, over the measured interval. Both ends are
    read by the SAME assay -- blasts on a blood and marrow smear -- so their ratio is exactly the
    number of doublings the relapse represents:

        growth per day = ln(1 / remission depth) / interval

Honest rather than circular because: the interval is MEASURED in dogs with this disease; the depth
is a STATED PRIOR, named as the dominant unknown and swept, since nobody has measured residual
disease in a dog with this disease; and the bar is reported ACROSS the depth prior rather than at a
point.

THE TWO INPUTS ARE NOT INDEPENDENT, AND THAT IS WHY THE BAR IS NOT A QUANTILE OF A JOINT DRAW.
Drawing the deepest remission together with the shortest interval gives 1.02 per day, which is a
state nothing shows a dog occupies: it requires the clone to double every sixteen hours, faster
than a mammalian cell can divide, and a dog whose response failed after nine days did not have a
remission four orders of magnitude deep in the first place. The two inputs are negatively coupled
in reality -- a short response means a shallow remission -- and no canine data measure the
coupling. So the spread of each input is reported separately: the bar is taken at the unflattering
end of the DEPTH prior at the measured median interval, and the interval's own spread is carried
beside it as a sensitivity. This is the lesson the lymph node line recorded as a flat safety bound
not being a state a dog can be in, applied before it could bite.

The bar is a FLOOR on the growth of a resistant clone: the dogs were on treatment throughout the
interval, so any residual activity against that clone lengthened the interval and lowered the rate.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from .blood_ledger import LEDGER
from .core.blood_regimen import Compartment, Stratum

#: Which measured interval belongs to which lineage. The lymphoid cohort contains no myeloid case,
#: so the myeloid strata read their own entry, which is bounded rather than measured.
INTERVAL = {
    Stratum.B_ALL: "regrowth_interval_days_lymphoid",
    Stratum.T_ALL: "regrowth_interval_days_lymphoid",
    Stratum.AUL: "regrowth_interval_days_lymphoid",
    Stratum.AML: "regrowth_interval_days_myeloid",
}
DEPTH = "remission_depth_fraction"


def bar(depth: float, interval_days: float) -> float:
    """Net per-day growth of a clone that regrew from `depth` to visibility in `interval_days`."""
    if not 0 < depth < 1:
        raise ValueError("remission depth is a fraction strictly inside 0 and 1")
    if interval_days <= 0:
        raise ValueError("an interval must be positive")
    return math.log(1.0 / depth) / interval_days


def _depth_ends() -> tuple:
    e = LEDGER.entry(DEPTH)
    return e.hi, LEDGER.value(DEPTH), e.lo          # shallowest, central, deepest


def _interval_ends(stratum: Stratum) -> tuple:
    e = LEDGER.entry(INTERVAL[stratum])
    return e.hi, LEDGER.value(INTERVAL[stratum]), e.lo   # longest, central, shortest


def across_depth(stratum: Stratum) -> dict:
    """The bar over the whole depth prior, at the measured median interval. This is the reported
    range: the owner's rule is to close the whole range of each unknown, worst case included."""
    interval = LEDGER.for_a_verdict(INTERVAL[stratum])
    shallow, central, deep = _depth_ends()
    return {"shallowest remission": bar(shallow, interval),
            "central": bar(central, interval),
            "deepest remission": bar(deep, interval)}


def how_the_interval_is_read(stratum: Stratum) -> dict:
    """Which reading of the interval the verdict uses, and what it would have been otherwise."""
    e = LEDGER.entry(INTERVAL[stratum])
    _sh, _c, deep = _depth_ends()
    return {"the range means": e.spread.value,
            "used for the verdict": LEDGER.for_a_verdict(INTERVAL[stratum]),
            "bar if read at its own central value": bar(deep, LEDGER.value(INTERVAL[stratum])),
            "bar as used": reported_bar(stratum)}


def across_interval(stratum: Stratum) -> dict:
    """The interval's own spread, at the central depth. Carried beside the bar, not multiplied
    into it, because the two inputs are coupled and nothing measures the coupling."""
    longest, median, shortest = _interval_ends(stratum)
    _sh, depth, _dp = _depth_ends()
    return {"longest observed response": bar(depth, longest),
            "median": bar(depth, median),
            "shortest observed response": bar(depth, shortest)}


def reported_bar(stratum: Stratum) -> float:
    """The number every margin on this line is computed against.

    The depth prior is uncertainty about a number nobody has measured, so it is read at its
    unflattering end. The interval is read by `LEDGER.for_a_verdict`, which distinguishes the two
    things a range can be: for the lymphoid strata it is the MEASURED MEDIAN, because the nine-to-
    218-day spread is variation between dogs and the fast tail is carried as a sensitivity; for
    the myeloid stratum it is the SHORT END, because there the range is not a spread between dogs
    at all but uncertainty about where the central value lies, the upper anchor coming from a
    cohort that mixes in the pre-malignant syndrome.

    The consequence is worth stating plainly: read correctly, the myeloid bar is the same as the
    lymphoid one. Read at its own cohort's median it would be 0.042 per day, two and a half times
    slower, and every myeloid margin would have been that much easier. That is what an inherited or
    mis-read range does to a verdict."""
    _sh, _c, deep = _depth_ends()
    return bar(deep, LEDGER.for_a_verdict(INTERVAL[stratum]))


@dataclass(frozen=True)
class Check:
    name: str
    value: float
    unit: str
    what_it_shows: str


@dataclass(frozen=True)
class Corner(Check):
    excluded: bool


def fast_corner_is_not_shown_to_be_occupiable(stratum: Stratum) -> Check:
    """What the deepest remission and the shortest response would have to mean together."""
    _long, _med, shortest = _interval_ends(stratum)
    _sh, _c, deep = _depth_ends()
    rate = bar(deep, shortest)
    hours = math.log(2.0) / rate * LEDGER.value("hours_per_day")
    return Corner(
        "doubling time the joint fast corner requires", hours, "hours",
        "Taking the deepest remission the prior allows together with the shortest response in the "
        "cohort requires the clone to double this often. A mammalian cell cannot divide that "
        "fast, and a dog whose response failed in nine days did not have a remission four orders "
        "of magnitude deep. The corner is a product of drawing two coupled inputs independently, "
        "not a state a dog occupies, so it is reported and not used. Where the shortest interval "
        "in an entry is already the value the verdict uses -- which is the myeloid case, since "
        "that range is uncertainty about the centre rather than a spread between dogs -- there is "
        "no corner to exclude and this check returns the bar itself.",
        excluded=rate > reported_bar(stratum))


def cross_checks(stratum: Stratum) -> tuple:
    """Independent readings the derived bar has to live with. None of them is its source."""
    central = across_depth(stratum)["central"]
    reported = reported_bar(stratum)
    _sh, depth, _dp = _depth_ends()
    return (
        Check("doublings while an untreated dog is dying",
              central * LEDGER.value("untreated_survival_days_for_crosscheck") / math.log(2.0),
              "doublings",
              "At the central rate the clone doubles about this many times in the median survival "
              "of an untreated dog. A figure of order one is the consistent answer, because dogs "
              "with this disease die of a failed marrow and of infection rather than of bulk; a "
              "figure of twenty would mean the bar was too fast for its own cohort."),
        Check("rate implied by the one nervous-system relapse",
              bar(depth, LEDGER.value("sanctuary_relapse_interval_days")), "per day",
              "The same arithmetic on the single Japanese case gives a much slower rate. That is "
              "what a relapse starting from a few seeded cells looks like: more doublings were "
              "needed, so the interval is longer at the same growth rate. It is a sensitivity on a "
              "site-specific bar and never the systemic one."),
        Check("days to rebuild the disease from one surviving cell",
              math.log(LEDGER.value("burden_overt_cells")) / reported, "days",
              "How long the reported rate needs to regrow the overt burden from a single cell. It "
              "has to be short enough to be consistent with dogs relapsing inside the measured "
              "interval, and it is the quantity that makes a ten-year claim a claim about "
              "ERADICATION rather than about control: at this rate one surviving cell ends the "
              "remission well inside the horizon."),
        Check("surviving cells a ten-year remission allows",
              math.exp(-reported * LEDGER.value("horizon_years") * LEDGER.value("days_per_year"))
              * LEDGER.value("burden_overt_cells"), "cells",
              "Run backwards: for the disease to be no larger at ten years than it was at "
              "diagnosis, this is the number of cells that may be left. Below one, which is what "
              "this disease's bar gives, the ten-year question is not a question about holding "
              "the disease down -- it is a question about leaving no cell behind."),
    )


#: Sites take the systemic bar. No canine measurement of growth in any other compartment exists,
#: and a site-specific bar invented by multiplying the systemic one would be a number with no
#: basis, which is the only thing this line calls a genuine gap.
SITE_BAR = {c: "the systemic bar; no canine measurement of growth in this compartment exists"
            for c in Compartment}


def summary(stratum: Stratum) -> dict:
    return {"reported": reported_bar(stratum),
            "across the depth prior": across_depth(stratum),
            "interval sensitivity": across_interval(stratum),
            "interval entry": INTERVAL[stratum],
            "how the interval is read": how_the_interval_is_read(stratum),
            "dominant unknown": "remission depth, swept over four orders of magnitude"}
