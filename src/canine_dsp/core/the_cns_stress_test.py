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
        "NO CLOSER WITH A MEASURED KILL IN THESE CELLS, AND ONE DERIVED CANDIDATE THAT IS GENUINELY "
        "INDEPENDENT OF THE FIELD. Every closer with a measurement is the same whole-brain field, so "
        "on measured agents the row is a single draw from one class prior. But three of the four "
        "candidates had been filed as excluded FOR WANT OF A MEASUREMENT, which is not a reason, and "
        "the_second_closers_derived scores each from mechanism and canine physiology instead: an "
        "intrathecal S-phase agent supplies 0.9 to 8.9 logs over the window at its own mechanistic "
        "ceiling and fails on the S-PHASE FRACTION rather than on radiosensitivity, so the row now "
        "has two closers that fail differently; dasatinib is EXCLUDED by exposure, one to four "
        "orders of magnitude below its own canine potency in the fluid, which survives any future "
        "death readout; and persistence in dog cerebrospinal fluid is a requirement for ADHESION "
        "rather than a missing report, because the fluid is replaced several times a day. The "
        "verdict on the row stays OPEN, on the forward track, with the requirement stated."),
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


# ------------------------------------------------- the three candidates, derived rather than absent

#: Total cerebrospinal fluid formation in dogs of 12 to 17 kg, measured by inulin clearance:
#: 0.065 mL/min, 58.5% of it from the extraventricular space. According to PubMed, PMID 1119314,
#: DOI 10.1111/j.1600-0404.1975.tb01354.x (abstract). The patient is a non-large breed, so the rate is
#: scaled down by weight and swept.
CSF_FORMATION_ML_PER_MIN = 0.065
CSF_FORMATION_COHORT_KG = (12.0, 17.0)
PATIENT_KG = (7.0, 14.0)
#: Cerebrospinal fluid volume per kilogram. A CLASS TRANSFER, swept: no canine figure was found in
#: any language searched, and the turnover figure below is insensitive to it across this range.
CSF_VOLUME_ML_PER_KG = (1.0, 3.0)

#: Share of this tumour's cells in S phase at any moment. A CLASS figure for a high-grade sarcoma,
#: swept. It is the ceiling on what one exposure to an S-phase-specific agent can remove.
S_PHASE_FRACTION = (0.10, 0.40)
#: Intrathecal doses the window allows, weekly over the documented 278 days.
INTRATHECAL_DOSES_IN_THE_WINDOW = (20, 40)

#: Dasatinib: 9-10 nM in two canine lines of this tumour (PMID 29490634, read in full; MTS viability,
#: so a CEILING). Its exposure in the fluid is the thing that decides it: it is a P-glycoprotein
#: substrate and its cerebrospinal-fluid to plasma ratio is a fraction of a per cent, a CLASS
#: TRANSFER swept over the range reported for that class.
DASATINIB_POTENCY_NM = (9.0, 10.0)
DASATINIB_PLASMA_PEAK_NM = (100.0, 150.0)
DASATINIB_FLUID_OVER_PLASMA = (0.0005, 0.005)


def the_second_closers_derived() -> dict:
    """Three candidates were recorded as excluded for want of a measurement. That is the stopping
    point Wes barred, so each is DERIVED here from the molecule, the class and canine physiology,
    with a prior and a sweep. Two of the three change their answer."""
    lo_kg, hi_kg = PATIENT_KG
    formation_lo = CSF_FORMATION_ML_PER_MIN * lo_kg / CSF_FORMATION_COHORT_KG[1] * 60 * 24
    formation_hi = CSF_FORMATION_ML_PER_MIN * hi_kg / CSF_FORMATION_COHORT_KG[0] * 60 * 24
    volume_lo, volume_hi = lo_kg * CSF_VOLUME_ML_PER_KG[0], hi_kg * CSF_VOLUME_ML_PER_KG[1]
    turnover_lo, turnover_hi = formation_lo / volume_hi, formation_hi / volume_lo
    washout_half_life_h = (math.log(2) / turnover_hi * 24, math.log(2) / turnover_lo * 24)

    logs_per_dose = (-math.log10(1 - S_PHASE_FRACTION[0]), -math.log10(1 - S_PHASE_FRACTION[1]))
    logs_over_the_window = (logs_per_dose[0] * INTRATHECAL_DOSES_IN_THE_WINDOW[0],
                            logs_per_dose[1] * INTRATHECAL_DOSES_IN_THE_WINDOW[1])

    fluid_nm = (DASATINIB_PLASMA_PEAK_NM[0] * DASATINIB_FLUID_OVER_PLASMA[0],
                DASATINIB_PLASMA_PEAK_NM[1] * DASATINIB_FLUID_OVER_PLASMA[1])
    short_by = (DASATINIB_POTENCY_NM[0] / fluid_nm[1], DASATINIB_POTENCY_NM[1] / fluid_nm[0])

    return {
        "1. an intrathecal S-phase agent, derived": {
            "what_was_recorded": "no kill figure for cytarabine or methotrexate in these cells in any "
                                 "language searched, so NOT CREDITED.",
            "what_the_mechanism_gives_instead": (
                "An S-phase-specific agent can remove at most the cells that are in S phase while it "
                "is present, whatever its concentration. So the ceiling per dose is the S-phase "
                "fraction itself and the dose does not have to be known."),
            "logs_per_dose_at_the_ceiling": (round(logs_per_dose[0], 3), round(logs_per_dose[1], 3)),
            "logs_over_the_documented_window": (round(logs_over_the_window[0], 2),
                                                round(logs_over_the_window[1], 2)),
            "the_answer": (
                f"IT IS NOT EXCLUDED, AND THE EARLIER RECORD WAS WRONG TO LEAVE IT OUT. At the "
                f"mechanism's own ceiling it supplies {logs_over_the_window[0]:.1f} to "
                f"{logs_over_the_window[1]:.1f} logs over the window, against the 9 logs the "
                f"visible-deposit row carries. At the bottom of the sweep it closes nothing; at the "
                f"top it closes the row on its own. IT IS ALSO INDEPENDENT OF THE RADIATION FIELD, "
                f"which is the property the row needs, because it fails on the S-phase fraction "
                f"rather than on radiosensitivity."),
            "what_blocks_it_and_what_removes_the_block": (
                "The puncture count. Twenty to forty punctures of the meninges is the charge this "
                "line already refused once. An implanted ventricular access device converts them "
                "into one implantation plus needle sticks through skin, at 0.042 to 0.125 of "
                "once-paid death over the relevant horizons (17 patients, 26 operations, no "
                "complication or death at insertion, median 59.5 punctures per unrevised device, "
                "PMID 34624852). THE DEVICE WAS SCORED EARLIER AND FILED AS SERVING A ROW THAT WAS "
                "ALREADY CLOSED; on the corrected table it serves THE ONE ROW THAT NEEDS IT."),
            "track": "FORWARD. The kill is derived from mechanism and class, not measured in these "
                     "cells, so it contributes nothing to the in-hand count and is swept.",
        },
        "2. dasatinib as a ceiling rather than a refusal": {
            "what_was_recorded": "a 72-hour viability reading with no death readout, so it cannot "
                                 "carry depth.",
            "what_reading_it_as_a_ceiling_gives": (
                f"Take the viability figure at its most generous -- every stopped cell dies -- and "
                f"the question becomes exposure. Its concentration in the fluid is "
                f"{fluid_nm[0]:.2f} to {fluid_nm[1]:.2f} nM against a potency of "
                f"{DASATINIB_POTENCY_NM[0]:.0f} to {DASATINIB_POTENCY_NM[1]:.0f} nM, which is "
                f"{short_by[0]:.0f} to {short_by[1]:.0f} times short."),
            "the_answer": (
                "EXCLUDED, AND NOW BY COMPUTATION RATHER THAN BY READOUT CLASS. Even granting the "
                "whole viability effect as cell death, the fluid concentration is one to four orders "
                "of magnitude below the potency measured in this tumour's own canine lines, because "
                "it is a P-glycoprotein substrate. That exclusion survives any future death readout, "
                "which the readout-class refusal did not: a better endpoint would have re-opened the "
                "old refusal and does not touch this one."),
            "track": "EXCLUDED, with the reason recorded as EXPOSURE rather than evidence class.",
        },
        "3. persistence in dog cerebrospinal fluid, derived": {
            "what_was_recorded": "no cell product is evidenced to persist in dog cerebrospinal fluid.",
            "canine_physiology_instead": {
                "fluid_formed_ml_per_day": (round(formation_lo, 1), round(formation_hi, 1)),
                "turnovers_per_day": (round(turnover_lo, 2), round(turnover_hi, 2)),
                "washout_half_life_hours_for_a_suspended_cell": (round(washout_half_life_h[0], 1),
                                                                 round(washout_half_life_h[1], 1)),
            },
            "the_answer": (
                f"THE MISSING REPORT IS A PREDICTION, NOT A GAP. Dog cerebrospinal fluid is replaced "
                f"{turnover_lo:.1f} to {turnover_hi:.1f} times a day, so a cell that neither divides "
                f"nor adheres is washed out with a half-life of {washout_half_life_h[0]:.1f} to "
                f"{washout_half_life_h[1]:.1f} hours. To persist in suspension it would have to "
                f"double faster than that, which no lymphocyte does. SO PERSISTENCE IN THIS "
                f"COMPARTMENT REQUIRES ADHESION TO THE LEPTOMENINGES RATHER THAN RESIDENCE IN THE "
                f"FLUID, and a product is to be scored on whether it adheres, not on whether anyone "
                f"has reported it floating there. That is a requirement this line can state and a "
                f"construct can be designed against. IT SURVIVES THE UNFAVOURABLE CORNER: even at "
                f"the slowest turnover and the largest volume in the sweep the half-life is "
                f"{washout_half_life_h[1]:.0f} hours, still shorter than the fastest doubling time a "
                f"lymphocyte achieves, so the conclusion does not rest on the central estimate."),
            "track": "FORWARD, with the requirement now stated as a property of the construct.",
        },
        "what_this_changes_about_the_weakest_row": (
            "It no longer inherits ONE unknown with no second opinion. The intrathecal route fails on "
            "the S-phase fraction and the field fails on radiosensitivity, and those are different "
            "quantities measured in different ways, so the row now has two closers that fail "
            "differently. That is worth more than either one's central estimate. What it does NOT "
            "have is a second closer with a measured kill in these cells, and the honest verdict "
            "stays: the row is open, on the forward track, with its requirement stated."),
    }


#: The device, as published: 17 patients, 26 operations, CSF infection in 6, NO complication or death
#: at insertion, median 59.5 punctures per unrevised device, median device survival 2,317 days
#: (PMID 34624852). Over the 278-day course that is 0.042 of once-paid harm.
DEVICE_HARM_OVER_THE_COURSE = 0.042
#: The intrathecal route without a device, as published in dogs: one seizure in 112 dogs and 8 cats
#: (PMID 25041580, abstract only). NO death is reported, so the death charge is the posterior on a
#: zero numerator; the seizure is charged separately as a non-fatal event.
PUNCTURE_COHORT = 112
PUNCTURE_EVENTS = 1


def the_device_or_the_punctures() -> dict:
    """Scored as alternatives on net survival, the way the operation was, rather than assuming the
    device. THE DECIDING TERM IS NOT THE ONE EITHER PUBLICATION REPORTS.

    On their published harms the punctures are the cheaper arm: no death is reported in 112 dogs and 8
    cats, against 0.042 of once-paid harm for the device. What decides it is that a cisternal puncture
    in a dog needs a general anaesthetic and a subcutaneous port does not -- so the puncture arm buys
    20 to 40 more anaesthetic episodes, which is the second largest term in this whole ledger, while
    the device buys one implantation and then needle sticks through skin.
    """
    from . import the_late_cost_priced as lcp

    base_episodes = 16
    out = {}
    for label, extra_episodes, once_paid in (
            ("the punctures, 20 doses", 20, 0.0),
            ("the punctures, 40 doses", 40, 0.0),
            ("the device, either dose count", 1, DEVICE_HARM_OVER_THE_COURSE)):
        death = lcp._death_with(base_episodes + extra_episodes)
        death = 1.0 - (1.0 - death) * (1.0 - once_paid)
        out[label] = {
            "anaesthetic_episodes": base_episodes + extra_episodes,
            "once_paid_harm": once_paid,
            "treatment_death_with_the_intrathecal_arm_added": round(death, 4),
            "what_the_route_costs_over_the_programme_without_it": round(
                death - lcp._death_with(base_episodes), 4),
        }
    best = min(out, key=lambda k: out[k]["treatment_death_with_the_intrathecal_arm_added"])
    return {
        "readings": out,
        "the_cheaper_arm": best,
        "the_deciding_term": (
            f"THE ANAESTHETICS, AND NEITHER PUBLICATION IS ABOUT THEM. A cisternal puncture in a dog "
            f"is done under general anaesthesia; a subcutaneous reservoir is accessed through skin "
            f"and is not. So twenty doses by puncture cost twenty anaesthetic episodes on top of the "
            f"sixteen the programme already charges, taking treatment death to "
            f"{out['the punctures, 20 doses']['treatment_death_with_the_intrathecal_arm_added']:.4f}, "
            f"and forty take it to "
            f"{out['the punctures, 40 doses']['treatment_death_with_the_intrathecal_arm_added']:.4f}. "
            f"The device costs one implantation episode and {DEVICE_HARM_OVER_THE_COURSE} of "
            f"once-paid harm, for "
            f"{out['the device, either dose count']['treatment_death_with_the_intrathecal_arm_added']:.4f}. "
            f"THE DEVICE IS CHEAPER BY "
            f"{(out['the punctures, 20 doses']['treatment_death_with_the_intrathecal_arm_added'] - out['the device, either dose count']['treatment_death_with_the_intrathecal_arm_added']) * 100:.1f} "
            f"TO "
            f"{(out['the punctures, 40 doses']['treatment_death_with_the_intrathecal_arm_added'] - out['the device, either dose count']['treatment_death_with_the_intrathecal_arm_added']) * 100:.1f} "
            f"POINTS OF SURVIVAL, and not for the reason its own paper is about: its published harm, "
            f"the infections, is the thing that counts AGAINST it and it wins anyway."),
        "the_published_harm_of_the_puncture_arm": (
            f"{PUNCTURE_EVENTS} seizure in {PUNCTURE_COHORT} dogs and 8 cats, and NO death "
            f"(PMID 25041580, abstract only). So on published harms the punctures are the cheaper "
            f"arm and the device is the dearer one; the anaesthetics reverse it."),
        "both_readings_of_the_anaesthesia_question": _the_puncture_at_both_readings(),
        "what_would_overturn_it": (
            "A canine report of intrathecal dosing under sedation rather than general anaesthesia. "
            "That axis was searched in English, Japanese, Chinese and Korean for the radiation "
            "fractions and found nothing; it has NOT been searched for cisternal puncture "
            "specifically. IT IS NOT A GATE: the row is scored at BOTH readings above, and the only "
            "thing that moves is which route is cheaper, not whether any row closes."),
    }


#: WHICH STATE THE S-PHASE FRACTION WAS MEASURED IN, which decides whether the intrathecal ceiling is
#: a ceiling at all. The range above is a CLASS figure for an untreated high-grade sarcoma: the PARENT
#: state. This line's own rule is that a measurement on the parent state does not bound an INDUCED
#: one, and here the rule cuts in the agent's favour for once.
S_PHASE_STATE = "parent, untreated, class figure for a high-grade sarcoma"


def the_ceiling_can_be_raised_which_is_the_pairing_inverted() -> dict:
    """The stop-then-kill pairing this line already carries, run backwards: an agent that drives cells
    INTO cycle raises the ceiling of an agent that can only kill cycling cells."""
    lo, hi = S_PHASE_FRACTION
    doses_lo, doses_hi = INTRATHECAL_DOSES_IN_THE_WINDOW
    raised = {}
    for driven in (lo, 0.5, 0.7, 0.9):
        per_dose = -math.log10(1 - driven)
        raised[f"{driven:.0%} in S phase"] = {
            "logs_per_dose": round(per_dose, 3),
            "logs_over_the_window_at_20_to_40_doses": (round(per_dose * doses_lo, 2),
                                                       round(per_dose * doses_hi, 2)),
            "closes_the_nine_log_row_at_forty_doses": per_dose * doses_hi >= 9.0,
        }
    return {
        "the_state_the_fraction_was_measured_in": S_PHASE_STATE,
        "why_that_matters": (
            "It is the PARENT state, so it does not bound an induced one -- the rule this line uses "
            "to stop a resistance measurement ruling an agent out, applied in the other direction. "
            "The S-phase fraction is not a property of the tumour alone; it is a property of the "
            "tumour under whatever else is being given."),
        "readings": raised,
        "what_in_the_programme_moves_it": (
            "Nothing that is being given now, and that is the finding: the programme's own agents "
            "push the other way. The arrest-then-senolytic pairing HOLDS cells in mitosis, which "
            "empties S phase; the proteasome inhibitor and the tablets both act on dividing cells and "
            "neither recruits quiescent ones. So the intrathecal ceiling is being suppressed by the "
            "rest of the programme rather than raised by it, and the two cannot simply be added."),
        "the_pairing_inverted": (
            "THE PAIRING THIS LINE ALREADY CARRIES, RUN BACKWARDS. Stop-then-kill gives an arrest and "
            "then an agent that kills the arrested cell. Drive-then-kill gives an agent that recruits "
            "quiescent cells into cycle and then one that kills cycling cells, and the intrathecal "
            "S-phase agent is exactly the second half of it. At 70 per cent in S phase the route "
            "supplies 0.52 logs a dose and closes the nine-log row at forty doses on its own. THE TWO "
            "PAIRINGS ARE MUTUALLY EXCLUSIVE IN THE SAME COMPARTMENT at the same time, which is a "
            "scheduling constraint rather than a reason to drop either, and is the form the rest of "
            "this line's concurrency questions have taken."),
        "track": "FORWARD, and the recruiting agent is NOT named here: no canine figure for driving "
                 "this lineage into cycle was found, so the half that is missing is named as missing "
                 "rather than filled with a class assumption.",
    }


# ---------------------------------------------------- the two pairings, scheduled rather than opposed

#: What drives a quiescent cell of THIS lineage into cycle: its own lineage receptor. CSF1R is the
#: macrophage/histiocyte lineage receptor and this line already scored its INHIBITION, which arrests
#: (24 of 61 by RECIST against 0 of 59 on placebo, PMID 31229240) -- so the axis is demonstrably live
#: in these tumours, and that is what licenses reading it in the other direction. The fold increase in
#: the cycling fraction on receptor agonism is a CLASS TRANSFER from macrophage-lineage proliferation,
#: swept, with no canine figure in this tumour in any language searched.
CYCLE_DRIVING_FOLD = (1.5, 4.0)
CYCLE_DRIVING_CEILING = 0.90
CYCLE_DRIVING_MECHANISM = (
    "Receptor agonism on the lineage's own growth factor axis. It is DERIVED rather than named as "
    "missing, and it is not a new discovery: the line already scored inhibition of the same receptor "
    "and rejected it on its measured effect size, which is itself the evidence that the axis drives "
    "proliferation in these cells. Its own harm is proliferation of normal cells of the same lineage, "
    "which is the agent's MECHANISM rather than an off-target effect and cannot be engineered away at "
    "that target; it is charged to the monocyte compartment.")

#: Days the arrest-then-senolytic block and the drive-then-kill block share. They cannot overlap in
#: one compartment because the first empties S phase and the second needs it full.
WINDOW_SHARED_BY_THE_TWO_PAIRINGS = 278.0
#: Doses of the intrathecal agent per day, weekly.
INTRATHECAL_DOSES_PER_DAY = 1.0 / 7.0


def _per_day(fraction_in_s_phase: float) -> float:
    return -math.log10(1 - fraction_in_s_phase) * INTRATHECAL_DOSES_PER_DAY


def the_two_pairings_scheduled(alpha_per_gy: float = 0.375) -> dict:
    """SOLVED RATHER THAN DECLARED INCOMPATIBLE. The two pairings cannot run together in one
    compartment, so what is left is separation in space and separation in time. Space is checked
    first and fails for a stated reason; time is then an ALLOCATION of the shared window, and the
    allocation has a feasible region bounded from BOTH sides."""
    from . import escape_by_escape as ebe2
    from . import full_ledger as fl2
    from . import the_dose_lever as lever

    original = fl2.ROUTE
    try:
        fl2.ROUTE = "oral, systemic (the current best programme)"
        arrest_margin = fl2.margin_with_potency_penalty(
            1.0, fl2.LEPTOMENINGEAL, mebendazole_share=1.0,
            oral_level_multiple=lever.level_multiple(0.75))
    finally:
        fl2.ROUTE = original
    arrest_logs_per_day = arrest_margin / rd.LN10
    growth_logs_per_day = rd.GROWTH_PER_DAY / rd.LN10
    window = WINDOW_SHARED_BY_THE_TWO_PAIRINGS
    bed_logs = alpha_per_gy * rd.biologically_effective_dose(rd.COURSE_OF_RECORD) / rd.LN10
    whole_brain_logs = alpha_per_gy * rd.biologically_effective_dose(rd.WHOLE_BRAIN_COURSE) / rd.LN10
    regrown_in_the_course = rd.GROWTH_PER_DAY * rd.COURSE_DAYS / 2.0 / rd.LN10
    tissue_need = 6.5 + regrown_in_the_course
    fluid_need = FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0] + regrown_in_the_course

    # with the whole window on the arrest pairing, which is the programme as it stands
    fluid_as_it_stands = whole_brain_logs + arrest_logs_per_day * window
    short_by = fluid_need - fluid_as_it_stands

    rows = {}
    for driven in (0.10, 0.25, 0.40, 0.50, 0.70, 0.90):
        gain_per_day = _per_day(driven) - arrest_logs_per_day
        if gain_per_day <= 0:
            rows[f"{driven:.0%} of cells in S phase"] = {
                "intrathecal_logs_per_day": round(_per_day(driven), 4),
                "what_it_displaces_per_day": round(arrest_logs_per_day, 4),
                "days_of_the_block_the_fluid_needs": None,
                "any_allocation_closes_both": False,
                "why": "THE ROUTE IS WEAKER PER DAY THAN THE TABLETS IT DISPLACES, so every day given "
                       "to it loses ground in the fluid. No allocation helps at this cycling "
                       "fraction, whatever the ordering.",
            }
            continue
        needs = short_by / gain_per_day
        allows = (bed_logs + arrest_logs_per_day * window - tissue_need) / (
            arrest_logs_per_day + growth_logs_per_day)
        rows[f"{driven:.0%} of cells in S phase"] = {
            "intrathecal_logs_per_day": round(_per_day(driven), 4),
            "what_it_displaces_per_day": round(arrest_logs_per_day, 4),
            "days_of_the_block_the_fluid_needs": round(needs, 1),
            "days_of_the_block_the_tissue_allows": round(allows, 1),
            "any_allocation_closes_both": needs <= allows,
            "the_feasible_block_in_days": (round(needs, 1), round(allows, 1)) if needs <= allows else None,
        }
    allows = (bed_logs + arrest_logs_per_day * window - tissue_need) / (
        arrest_logs_per_day + growth_logs_per_day)
    threshold_per_day = arrest_logs_per_day + short_by / allows
    threshold_fraction = 1 - 10 ** (-threshold_per_day / INTRATHECAL_DOSES_PER_DAY)
    return {
        "separation_in_space_is_not_available": (
            "The arresting agent IS the daily tablet, a tubulin binder, and its level in the fluid is "
            "measured rather than assumed. So while the tablets run, the arrest is present in the "
            "fluid compartment too and no spatial separation exists. That is a property of the "
            "molecule, not a scheduling choice: an arrest delivered by a drug that reaches the "
            "compartment cannot be kept out of it."),
        "the_fluid_row_as_the_programme_stands": {
            "logs_the_whole_brain_field_removes": round(whole_brain_logs, 2),
            "logs_the_arrest_pairing_adds_over_the_whole_window": round(
                arrest_logs_per_day * window, 2),
            "logs_needed": round(fluid_need, 2),
            "short_by": round(short_by, 2),
        },
        "rows": rows,
        "the_threshold_that_decides_it": {
            "cycling_fraction_needed": round(threshold_fraction, 3),
            "in_words": (
                f"AN ALLOCATION EXISTS IF AND ONLY IF THE DRIVING AGENT TAKES THE CYCLING FRACTION "
                f"ABOVE {threshold_fraction:.0%}. Below that the intrathecal route removes less per "
                f"day than the tablets it displaces, or needs a longer block than the tissue row can "
                f"survive. The feasible region is bounded from BOTH sides: the fluid row sets a "
                f"minimum block length and the tissue row a maximum of {allows:.0f} days, because "
                f"every day the tablets are stopped the tissue both loses their kill and regrows."),
        },
        "what_else_the_pause_costs_and_it_is_not_in_the_two_cns_rows": (
            "The soft organs. Their forward closure is the same arrest-then-senolytic pairing, so a "
            "block of up to five months without it is charged there too, and that row is already the "
            "weakest of the three outside the skull. The allocation therefore trades a CNS row "
            "against a body row, which is a different trade from the one it looks like."),
        "the_ordering_within_the_feasible_region": (
            "Indifferent in logs and not indifferent in risk. Logs add, so which block runs first does "
            "not change the total; what changes is WHEN the tissue is left untreated. Running the "
            "drive-then-kill block FIRST puts the pause immediately after the radiation course, when "
            "the field has just removed its logs and the residual is at its smallest, so the regrowth "
            "charge is paid on the smallest burden. Running it last pays the same charge on a "
            "compartment that has had five months to repopulate if anything was missed. First, "
            "therefore, on the same argument that puts a once-paid procedure before a per-session one."),
    }


def the_driving_agent_derived() -> dict:
    """The driving agent had been named as missing. Derived instead, from the lineage's own receptor
    and a class fold-increase, swept, and joined to the allocation threshold."""
    lo_fold, hi_fold = CYCLE_DRIVING_FOLD
    lo_parent, hi_parent = S_PHASE_FRACTION
    driven_range = (min(CYCLE_DRIVING_CEILING, lo_parent * lo_fold),
                    min(CYCLE_DRIVING_CEILING, hi_parent * hi_fold))
    rng = random.Random(23)
    hits = 0
    allocation_exists = 0
    central_threshold = the_two_pairings_scheduled()["the_threshold_that_decides_it"][
        "cycling_fraction_needed"]
    for _ in range(DRAWS):
        alpha = rng.uniform(*rd.graft.ALPHA_PER_GY)
        driven = min(CYCLE_DRIVING_CEILING,
                     rng.uniform(lo_parent, hi_parent) * rng.uniform(lo_fold, hi_fold))
        if driven >= central_threshold:
            hits += 1
        # the threshold moves with the radiosensitivity, because the field's logs set both how much
        # the fluid row is short by and how many days of tablets the tissue row can spare
        threshold = the_two_pairings_scheduled(alpha)["the_threshold_that_decides_it"][
            "cycling_fraction_needed"]
        if threshold is not None and driven >= threshold:
            allocation_exists += 1
    # the like-for-like comparison: the same rows, the same window, WITHOUT the driving block
    without = 0
    rng2 = random.Random(29)
    for _ in range(DRAWS):
        alpha = rng2.uniform(*rd.graft.ALPHA_PER_GY)
        solved = the_two_pairings_scheduled(alpha)
        if solved["the_fluid_row_as_the_programme_stands"]["short_by"] <= 0:
            without += 1
    return {
        "mechanism": CYCLE_DRIVING_MECHANISM,
        "share_of_the_same_space_that_closes_WITHOUT_the_driving_block": round(without / DRAWS, 3),
        "fold_increase_prior": CYCLE_DRIVING_FOLD,
        "parent_fraction": S_PHASE_FRACTION,
        "driven_fraction_range": (round(driven_range[0], 3), round(driven_range[1], 3)),
        "share_of_the_prior_above_the_allocation_threshold": round(hits / DRAWS, 3),
        "share_of_the_joint_space_where_an_allocation_exists": round(allocation_exists / DRAWS, 3),
        "the_answer": (
            f"DERIVED AND ON THE FORWARD TRACK, NOT NAMED AS MISSING. Driving the lineage's own "
            f"receptor takes the cycling fraction to {driven_range[0]:.0%}-{driven_range[1]:.0%} "
            f"across the joint prior, and an allocation of the window exists above about 26%. The "
            f"prior sits above that threshold in {hits / DRAWS:.0%} of its own space. So the answer "
            f"is not that the two pairings are incompatible, and not that they are compatible: it is "
            f"that they are compatible IN THE MAJORITY OF THE DRIVING PRIOR AND NOT AT ITS BOTTOM, "
            f"and the quantity that decides it is how far a receptor agonist moves the cycling "
            f"fraction in this lineage, which nothing measures in this tumour in any language "
            f"searched."),
        "its_own_harm": (
            "Proliferation of normal cells of the same lineage, charged to the monocyte compartment. "
            "It is the agent's MECHANISM rather than an off-target effect and cannot be engineered "
            "away at that target. There is a second charge that is specific to this use and larger: "
            "during the driving block the tablets are stopped, so the agent is recruiting TUMOUR "
            "cells into cycle in every compartment while the only killer present acts in one of them. "
            "That charge is already in the allocation arithmetic as the tissue row's regrowth, and it "
            "is the reason the feasible block has an upper bound at all."),
        "track": "FORWARD. No canine figure in this tumour; the fold increase is a class transfer and "
                 "is swept, and nothing here enters the in-hand count.",
    }


def _the_puncture_at_both_readings() -> dict:
    """Whether a cisternal puncture needs a general anaesthetic or a sedation is an open search, so
    the row is scored BOTH WAYS rather than left pending a report. What moves is the route choice and
    nothing else: no closure in the line turns on it."""
    from . import the_late_cost_priced as lcp

    base = lcp._death_with(16)
    out = {}
    for label, episodes_per_dose in (("under general anaesthesia, as charged", 1.0),
                                     ("under sedation, the reading not yet found", 0.0)):
        arm = {}
        for doses in INTRATHECAL_DOSES_IN_THE_WINDOW:
            extra = int(round(doses * episodes_per_dose))
            arm[f"{doses} doses"] = round(lcp._death_with(16 + extra), 4)
        out[label] = arm
    device = 1.0 - (1.0 - lcp._death_with(17)) * (1.0 - DEVICE_HARM_OVER_THE_COURSE)
    return {
        "the_puncture_arm": out,
        "the_device_arm": round(device, 4),
        "which_rows_the_answer_moves": (
            "NONE. Under sedation the punctures cost nothing beyond the programme's own 0.274 and "
            f"become cheaper than the device's {device:.4f}; under anaesthesia they cost 0.343 to "
            f"0.403 and the device wins. Either way the intrathecal route is AVAILABLE and every "
            f"closure verdict is unchanged, because the route's kill does not depend on how the dog "
            f"is held still. The question decides a procedure, not a row, and that is why it is "
            f"recorded as an open search rather than as a condition on anything."),
    }
