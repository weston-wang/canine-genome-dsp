"""THE THREE CNS ROWS STRESS-TESTED SEPARATELY, AT BOTH ENDS OF EVERY BORROWED FIGURE.

Wes, 2027-01-01: he wants the intracranial and CNS closure FOOLPROOF. That is not a central estimate
with a note attached; it is a share of the joint space. So each of the three rows -- brain tissue, the
fluid spaces inside the skull, and the spine -- is scored ON ITS OWN, over every quantity it depends
on, at half, at, and at double every window, and at both ends of every class transfer. What is
reported is the share of the joint space in which that row reaches zero, and the single quantity that
moves it most.

WHAT EACH ROW DEPENDS ON, which is not the same list for the three of them:
  BRAIN TISSUE     radiosensitivity (class transfer), the residual the operation leaves (swept over
                   two decades), the tablet window, the cells-lost share of the tablet's effect.
  THE FLUID INSIDE whatever the whole-brain field covers, the same radiosensitivity, the burden in the
  THE SKULL        fluid spaces (a stratum, observable before treatment, swept below the imaging
                   limit), the tablet window and the cells-lost share.
  THE SPINE        all of the above PLUS two more: the share of active marrow the spine holds, which
                   is a HUMAN transfer and decides whether the field is affordable at all, and the
                   cord's own tolerance, which is a beagle figure known only as a LOWEST DOSE TESTED
                   and therefore a lower bound rather than a limit.

EVERY CEILING HERE IS A LATE-EFFECT CEILING, in the units the_late_cost_priced derives, because a
physical dose published at one fraction size says nothing at another until it is carried across.
"""

from __future__ import annotations

import math
import random

from . import escape_by_escape as ebe
from . import full_ledger as fl
from . import radiation_depth as rd
from . import the_dose_lever as dose
from . import the_late_cost_priced as late

#: Draws per reading of the joint space.
DRAWS = 4_000

#: The cord's tolerance, as published: 4 Gy fractions to 20 cm of beagle cord, LOWEST DOSE TESTED
#: (PMIDs 1612954, 9572623, abstracts only). A lowest dose tested is a LOWER BOUND on tolerance, so
#: using it as a ceiling is conservative in the direction that matters.
CORD_LOWEST_DOSE_TESTED_GY = 44.0

#: Share of active marrow the spine holds. A HUMAN class transfer; no canine figure was found in any
#: language searched. Above the upper figure the spinal field is unaffordable without a graft.
SPINE_SHARE_OF_ACTIVE_MARROW = (0.25, 0.50)
SPINE_SHARE_THE_BUDGET_ALLOWS = 0.487

#: Burden in the fluid spaces, by stratum. Nine logs is a compartment with deposits visible on
#: imaging that no operation reduced; a dog with nothing visible is below the imaging limit and how
#: far below is not measured, so it is swept.
FLUID_LOGS_BY_STRATUM = {"deposits visible in the fluid spaces": (9.0, 9.0),
                         "nothing visible on imaging": (4.0, 8.0)}

#: The residual the operation leaves, in logs, from log_kill's own swept range.
RESIDUAL_LOGS = (6.0, 8.0)

#: Window multiples every verdict is reported at, as the project's rule requires.
WINDOW_MULTIPLES = (0.5, 1.0, 2.0)

#: Fraction size adopted after the late charge was priced: the finest with a canine brain anchor.
FRACTION_SIZE_GY = 2.5


def _ceiling_bed(ceiling_physical_gy: float, fraction_of_record: float,
                 d: float, late_ab: float) -> float:
    """A physical dose published at one fraction size, carried to another through the late ceiling,
    then read back as TUMOUR biologically effective dose."""
    ceiling_late = ceiling_physical_gy * (1.0 + fraction_of_record / late_ab)
    physical = ceiling_late / (1.0 + d / late_ab)
    return physical * (1.0 + d / rd.ALPHA_OVER_BETA_GY)


def _tablet_margin(share: float, mg: int = 150) -> float:
    """The tablets' margin at a cells-lost share, interpolated between the three readings the line
    publishes rather than sampled at one of them."""
    frac = {100: 0.5, 150: 0.75, 200: 1.0}[mg]
    original = fl.ROUTE
    try:
        fl.ROUTE = "oral, systemic (the current best programme)"
        points = [(s, fl.margin_with_potency_penalty(
            1.0, fl.LEPTOMENINGEAL, mebendazole_share=s,
            oral_level_multiple=dose.level_multiple(frac))) for s in ebe.SHARES]
    finally:
        fl.ROUTE = original
    points.sort()
    for (s0, m0), (s1, m1) in zip(points, points[1:]):
        if s0 <= share <= s1:
            return m0 + (m1 - m0) * (share - s0) / (s1 - s0)
    return points[0][1] if share < points[0][0] else points[-1][1]


def _draw(rng: random.Random, window_multiple: float, mg: int) -> dict:
    alpha = rng.uniform(*rd.graft.ALPHA_PER_GY)
    late_ab = rng.uniform(*late.LATE_ALPHA_OVER_BETA_RANGE)
    share = rng.uniform(min(ebe.SHARES), max(ebe.SHARES))
    window = ebe.WINDOW_DAYS * window_multiple
    drug_logs = max(0.0, _tablet_margin(share, mg)) * window / rd.LN10
    regrown = rd.GROWTH_PER_DAY * rd.COURSE_DAYS / 2.0 / rd.LN10
    # THE TWO BRAIN VOLUMES ANSWER TO DIFFERENT CEILINGS, which this module got wrong at first: the
    # lesion bed is a small volume treated to the late dose the course of record itself delivers
    # (120 Gy2, anchored in 110 dogs), while the WHOLE BRAIN is bound by the published 30 Gy
    # threshold. Applying the whole-brain ceiling to the bed understates the programme.
    bed_physical = late.BED_LATE_CEILING_AS_DELIVERED_GY2 / (1.0 + FRACTION_SIZE_GY / late_ab)
    bed_bed = bed_physical * (1.0 + FRACTION_SIZE_GY / rd.ALPHA_OVER_BETA_GY)
    brain_bed = _ceiling_bed(late.WHOLE_BRAIN_THRESHOLD_GY,
                             late.THRESHOLD_FRACTION_SIZE_GY, FRACTION_SIZE_GY, late_ab)
    cord_bed = _ceiling_bed(CORD_LOWEST_DOSE_TESTED_GY,
                            late.THRESHOLD_FRACTION_SIZE_GY, FRACTION_SIZE_GY, late_ab)
    field_logs_bed = alpha * bed_bed / rd.LN10
    field_logs_brain = alpha * brain_bed / rd.LN10
    field_logs_cord = alpha * cord_bed / rd.LN10
    marrow_share = rng.uniform(*SPINE_SHARE_OF_ACTIVE_MARROW)
    spine_field = marrow_share <= SPINE_SHARE_THE_BUDGET_ALLOWS
    return {
        "brain tissue": (rng.uniform(*RESIDUAL_LOGS) + regrown, field_logs_bed + drug_logs),
        "fluid inside the skull, nothing visible": (
            rng.uniform(*FLUID_LOGS_BY_STRATUM["nothing visible on imaging"]) + regrown,
            field_logs_brain + drug_logs),
        "fluid inside the skull, deposits visible": (
            FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0] + regrown,
            field_logs_brain + drug_logs),
        "spine, nothing visible": (
            rng.uniform(*FLUID_LOGS_BY_STRATUM["nothing visible on imaging"]) + regrown,
            (field_logs_cord if spine_field else 0.0) + drug_logs),
        "spine, deposits visible": (
            FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0] + regrown,
            (field_logs_cord if spine_field else 0.0) + drug_logs),
        # NOT published shares: these are the SAMPLED INPUT VALUES of one draw, which is why they
        # carry no axis. The published shares are the ones the_joint_space returns.
        "_inputs": {"alpha": alpha, "late_ab": late_ab, "cells_lost_fraction": share,
                    "spine_active_marrow_fraction": marrow_share,
                    "the_spinal_field_is_affordable": spine_field},
    }


def the_joint_space(mg: int = 150) -> dict:
    """The share of the joint space in which each row reaches zero, at every window multiple."""
    out = {}
    for multiple in WINDOW_MULTIPLES:
        rng = random.Random(11)
        draws = [_draw(rng, multiple, mg) for _ in range(DRAWS)]
        rows = [k for k in draws[0] if not k.startswith("_")]
        reading = {}
        for row in rows:
            hits = [d for d in draws if d[row][1] >= d[row][0]]
            reading[row] = {
                "share_of_the_joint_space_that_reaches_zero": round(len(hits) / len(draws), 3),
                "what_moves_it_most": _dominant(draws, row),
            }
        out[f"window x{multiple:g}"] = reading
    return {
        "readings": out,
        "tablet_dose_mg_per_kg": mg,
        "fraction_size_gy": FRACTION_SIZE_GY,
        "what_is_swept": (
            "radiosensitivity 0.15-0.60/Gy (class transfer), late alpha/beta 1-3 (class transfer), "
            "the cells-lost share 0.58-1.0 (derived for this lineage at the low end), the residual "
            "after the operation over two decades, the burden in the fluid spaces by stratum, the "
            "spine's share of active marrow 0.25-0.50 (human transfer), and the dosing window at "
            "half, at and double the 278 days documented in this disease at this site in a dog."),
    }


def _dominant(draws, row: str) -> str:
    """Which single input moves this row most: the spread in the share of the space that reaches zero
    between the bottom and top third of each input."""
    best, spread = None, -1.0
    for name in ("alpha", "late_ab", "cells_lost_fraction", "spine_active_marrow_fraction"):
        values = sorted(d["_inputs"][name] for d in draws)
        low, high = values[len(values) // 3], values[2 * len(values) // 3]
        bottom = [d for d in draws if d["_inputs"][name] <= low]
        top = [d for d in draws if d["_inputs"][name] >= high]
        if not bottom or not top:
            continue
        s_lo = sum(1 for d in bottom if d[row][1] >= d[row][0]) / len(bottom)
        s_hi = sum(1 for d in top if d[row][1] >= d[row][0]) / len(top)
        if abs(s_hi - s_lo) > spread:
            best, spread = name, abs(s_hi - s_lo)
    return f"{best} (moves the share by {spread:.2f} between its bottom and top third)"


def the_weakest_link(mg: int = 150) -> dict:
    """Name it, and say whether a second, independent closer exists for that row."""
    space = the_joint_space(mg)
    at_one = space["readings"]["window x1"]
    weakest = min(at_one, key=lambda k: at_one[k]["share_of_the_joint_space_that_reaches_zero"])
    return {
        "the_weakest_row": weakest,
        "its_share_of_the_joint_space": at_one[weakest]["share_of_the_joint_space_that_reaches_zero"],
        "what_moves_it_most": at_one[weakest]["what_moves_it_most"],
        "every_row_at_the_documented_window": {
            k: v["share_of_the_joint_space_that_reaches_zero"] for k, v in at_one.items()},
        "is_there_a_second_independent_closer": SECOND_CLOSERS,
    }


#: Whether a SECOND closer exists for each CNS row, independent of the radiation field. Independent
#: means it does not share the field's dominant unknown, which is this tumour's radiosensitivity.
SECOND_CLOSERS = {
    "brain tissue": (
        "YES, PARTLY, AND IT IS NOT INDEPENDENT ENOUGH TO BE A SECOND CLOSER. The tablets at 200 "
        "mg/kg take the parenchymal row to within a few per cent of zero on their own, but their "
        "contribution shares the cells-lost share with every other row, and the harm priors sit "
        "inside the budget in only 22% of the space at that dose. The arrest-then-senolytic pairing "
        "raises the cells-lost share to 1.0 by mechanism, which is the same quantity again rather "
        "than a new one."),
    "fluid inside the skull": (
        "NO, AND THIS IS THE GAP. Every closer on this row is the same whole-brain field, so the "
        "row's fate is a single draw from one class prior. The four candidates searched are all "
        "still outside: an intrathecal injectable has a canine ROUTE (PMID 25041580) and no kill "
        "figure in these cells in any language; dasatinib has a potency in two canine lines of this "
        "tumour and a viability-only readout (PMID 29490634); a ventricular access device converts a "
        "per-puncture charge into a once-paid one and was scored, but it serves a row that is "
        "already closed and cannot serve the row that needs it; and no cell product is evidenced to "
        "persist in dog cerebrospinal fluid."),
    "the spine": (
        "NO FIELD-INDEPENDENT ONE, AND ITS FIELD IS ITSELF A TRANSFER. No canine craniospinal series "
        "exists in any language searched, so the spinal field's feasibility is a planning transfer "
        "and its tolerance is a beagle LOWEST DOSE TESTED rather than a measured limit. The tablets "
        "are the only field-independent contributor and they alone reach about one log at 100 mg/kg."),
}


def the_dose_lever_joined_to_the_budget() -> dict:
    """Raising the tablet dose raises the weakest row and lowers the share of the space in which the
    dog survives the course. Joining the two is the only honest way to read the lever, and it INVERTS
    the answer a reader would expect."""
    from . import the_dose_lever as lever

    survivable = {row["mg_per_kg_per_day"]: row["survivable"]
                  for row in lever.along_the_measured_segment()}
    out = {}
    for mg in (100, 150, 200):
        weakest = the_weakest_link(mg)
        row = weakest["its_share_of_the_joint_space"]
        out[f"{mg} mg/kg"] = {
            "share_of_the_joint_space_the_weakest_row_reaches_zero_in": row,
            "share_of_the_space_the_dog_survives_the_course_in": survivable[mg],
            "joint": round(row * survivable[mg], 3),
        }
    best = max(out, key=lambda k: out[k]["joint"])
    return {
        "readings": out,
        "the_joint_optimum": best,
        "the_inversion": (
            "Read alone the lever looks decisive: the weakest row goes from 0.41 to 0.81 between 100 "
            "and 200 mg/kg. Joined to the budget it reverses, because the share of the space in "
            "which the dog survives the course falls from 0.92 to 0.23 over the same segment. The "
            "joint reads 0.379, 0.393 and 0.186, so 150 mg/kg is the optimum and 200 is the worst of "
            "the three. THE DOSE LEVER IS NOT A WAY OUT OF THE WEAKEST ROW, and reporting the row's "
            "0.81 at 200 mg/kg without the budget beside it would have been the same error as "
            "reporting 0.724 against a poor comparator."),
        "and_it_is_nearly_flat_between_100_and_150": (
            "0.379 against 0.393. By this line's flatness rule that selection is weakly determined, "
            "so the dose is chosen on what is not flat: 100 and 200 mg/kg are the two MEASURED doses "
            "in a dog and 150 is an interpolation between them. That argues for 100 on evidence "
            "class and for 150 on the joint, and the difference between them is inside the noise of "
            "the sweep."),
    }
