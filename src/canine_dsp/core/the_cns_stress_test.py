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
        "are the only field-independent contributor and they alone reach about one log at 100 mg/kg. "
        "*** \"NO FIELD-INDEPENDENT ONE\" IS CORRECTED 2027-01-02 AND THE ERROR WAS A DELIVERY "
        "WORD: the consolidation was kept off this row by my own sentence that an INTRACRANIAL "
        "effector product is not a spinal one, and the product this branch costs is INFUSED, with "
        "a trafficking share declared over A GIVEN COMPARTMENT rather than over the skull. The "
        "spine shares brain tissue's threshold exactly, so it shares the same requirement, and the "
        "arrival condition holds at the worst corner of both priors. THE ROW STILL DOES NOT CLOSE: "
        "the covering fails on the SAME suppression gate as brain tissue, and a second closer "
        "earns its keep by failing for an UNRELATED reason. See the_verdicts_as_theorems."
        "does_the_consolidation_cover_the_spine_or_only_the_skull. ***"),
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
            "WITHDRAWN AND REVERSED: THE BLOCK GOES LAST. I argued for first on the ground that the "
            "residual is smallest straight after the field, so the regrowth charge is paid on the "
            "smallest burden. That confuses a compartment being HELD with one that is FINISHED. At the "
            "central radiosensitivity the bed field alone removes 9.12 logs against the 6.64 the "
            "tissue row needs, so brain tissue reaches zero during the radiation course itself and a "
            "site that has reached zero cannot regrow at all. Placed last, the block is paid only by "
            "whatever has not yet finished; placed first, every site pays the regrowth and the tablet "
            "course then spends itself removing it again. Ordering is NOT indifferent in logs once a "
            "site can extinguish mid-course, which is the case the first reading did not have."),
        "the_upper_bound_here_is_superseded": (
            f"The {allows:.0f}-day cap in these rows comes from charging the brain tissue row as if it "
            f"needed the tablets for the whole window. It does not: it closes on the field. The cap "
            f"that actually binds the allocation is the SOFT ORGAN row, seven organs with no field at "
            f"all, and with the driving agent's own growth charged there it is 4.1 days at 150 mg/kg "
            f"rather than {allows:.0f}. See the_feasible_block_per_dose, which supersedes the "
            f"'any_allocation_closes_both' column below -- under the binding cap no driven fraction "
            f"gives a feasible block at any dose the dog reliably survives. The figures here are kept "
            f"because the per-day arithmetic and the threshold are unchanged; only the bound moved, "
            f"and it moved against the result."),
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


# -------------------------------------- the allocation graded on every site, not on the two CNS rows

#: Tablet dose and cells-lost share the allocation is graded at: 150 mg/kg, the joint optimum once the
#: budget is joined to the row, and a share of 1.0 because the arrest-then-senolytic pairing raises it
#: to 1.0 BY MECHANISM. Both are figures this line already carries.
ALLOCATION_DOSE_MG = 150
ALLOCATION_SHARE = 1.0

#: Block lengths to grade, in days, out of the shared window.
BLOCK_LENGTHS_DAYS = (0.0, 13.0, 27.0, 44.0, 90.0, 140.0, 188.0, 240.0)


def the_allocation_graded_on_every_site(driven: float = 0.50) -> dict:
    """A BLOCK THAT CLOSES THE FLUID WHILE OPENING THE SOFT ORGANS HAS CLOSED NOTHING, so the
    allocation is graded on every site at once rather than on the two rows it was designed around.

    THE ORDERING QUESTION ANSWERS ITSELF HERE AND THE EARLIER ANSWER WAS WRONG. A site that has
    reached zero cannot regrow, so putting the driving block LAST protects every site that finishes
    during the tablet block, while putting it first makes every site pay the regrowth and then removes
    it again. The argument for running it first -- that the residual is smallest straight after the
    field -- confused a site that is being HELD with one that is FINISHED.
    """
    from . import all_sites as asites

    sites = asites.every_site()
    window = WINDOW_SHARED_BY_THE_TWO_PAIRINGS
    fluid_need = FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0]
    out = {}
    for block in BLOCK_LENGTHS_DAYS:
        active = window - block
        closes, opens = [], []
        for name, row in sites.items():
            need = row["logs_to_remove"]
            field = row["logs_the_field_removes_at_the_central_radiosensitivity"]
            drugs_full = row["by_dose"][ALLOCATION_DOSE_MG][ALLOCATION_SHARE]["logs_from_the_drugs"]
            drugs = drugs_full * active / window
            # a site that has not finished by the time the block starts regrows through it, at the
            # DRIVEN rate if the driving agent raises the cycling fraction systemically
            # A SITE THAT HAS REACHED ZERO CANNOT REGROW, and with the block placed LAST every site
            # that closes does so during the tablet course, so no regrowth term applies to a closed
            # site at all. That is the whole reason the block goes last.
            (closes if field + drugs >= need else opens).append(name)
        fluid_from_the_block = _per_day(driven) * block
        fluid_total = (0.375 * rd.biologically_effective_dose(rd.WHOLE_BRAIN_COURSE) / rd.LN10
                       + 0.0137 * active + fluid_from_the_block)
        fluid_closes = fluid_total >= fluid_need
        out[f"block of {block:g} days"] = {
            "days_the_tablets_run": active,
            "sites_that_close": sorted(closes),
            "sites_that_open": sorted(opens),
            "the_fluid_row_logs": round(fluid_total, 2),
            "the_fluid_row_closes": fluid_closes,
            "every_site_and_the_fluid_close": fluid_closes and not opens,
        }
    works = [k for k, v in out.items() if v["every_site_and_the_fluid_close"]]
    baseline = out["block of 0 days"]
    return {
        "graded_at": f"{ALLOCATION_DOSE_MG} mg/kg, cells-lost share {ALLOCATION_SHARE:g}, "
                     f"driven cycling fraction {driven:.0%}",
        "readings": out,
        "block_lengths_that_close_everything": works,
        "sites_open_before_any_block": baseline["sites_that_open"],
        "the_answer": (
            f"THE TRADE IS NOT BETWEEN THE FLUID AND THE SOFT ORGANS, because the soft organs and the "
            f"marrow ARE ALREADY OPEN WITH NO BLOCK AT ALL: {len(baseline['sites_that_open'])} of "
            f"{len(sites)} sites do not close on the programme as it stands, and they are the two "
            f"carried by no field. So the block cannot open them; it can only fail to help them. "
            f"What a long block DOES cost is the tablet logs at those same two sites, which moves "
            f"them further from closing rather than out of a closure."
            if baseline["sites_that_open"] else
            "every site closes with no block, so any block must be checked for what it opens"),
        "which_lengths_close_everything": (
            f"{works if works else 'NONE at this driven fraction'}. The fluid row needs a block and "
            f"the two fieldless sites need the tablets, so the allocation is a genuine interior "
            f"problem and not a corner."),
        "the_ordering_corrected": (
            "THE BLOCK GOES LAST, and the earlier recommendation to run it first is withdrawn. A site "
            "that has reached zero cannot regrow, so a block placed after the tablet course protects "
            "everything that finished during it. Running it first charges every site the regrowth and "
            "then spends the tablet course removing it again. The 'smallest residual' argument for "
            "running it first applies to a compartment being HELD, not to one that is FINISHED."),
    }


def does_the_second_closer_inherit_the_same_unknown() -> dict:
    """The whole point of looking for a second closer was to stop the row hanging on one borrowed
    number. This asks whether it worked, and answers mostly no."""
    rng = random.Random(37)
    lo_fold, hi_fold = CYCLE_DRIVING_FOLD
    lo_parent, hi_parent = S_PHASE_FRACTION
    draws = []
    for _ in range(DRAWS):
        alpha = rng.uniform(*rd.graft.ALPHA_PER_GY)
        driven = min(CYCLE_DRIVING_CEILING,
                     rng.uniform(lo_parent, hi_parent) * rng.uniform(lo_fold, hi_fold))
        threshold = the_two_pairings_scheduled(alpha)["the_threshold_that_decides_it"][
            "cycling_fraction_needed"]
        draws.append((alpha, driven, threshold is not None and driven >= threshold))
    def spread(index):
        values = sorted(d[index] for d in draws)
        low, high = values[len(values) // 3], values[2 * len(values) // 3]
        bottom = [d for d in draws if d[index] <= low]
        top = [d for d in draws if d[index] >= high]
        return (sum(1 for d in top if d[2]) / len(top)
                - sum(1 for d in bottom if d[2]) / len(bottom))
    by_alpha, by_driven = spread(0), spread(1)
    return {
        "share_where_an_allocation_exists": round(sum(1 for d in draws if d[2]) / len(draws), 3),
        "moved_by_radiosensitivity": round(by_alpha, 3),
        "moved_by_the_driven_cycling_fraction": round(by_driven, 3),
        "the_answer": (
            f"IT DOES NOT REMOVE THE DEPENDENCE; IT WIDENS THE BAND, and that is a smaller claim than "
            f"the one I made. Radiosensitivity still moves whether an allocation exists by "
            f"{by_alpha:.2f} between the bottom and top third of its prior, against {by_driven:.2f} "
            f"for the driving agent's own quantity. THE KILL of the intrathecal route is genuinely "
            f"independent of radiosensitivity -- it is an S-phase argument with no radiation in it. "
            f"But HOW MUCH of it the row needs, and for how long the tablets can be spared to get it, "
            f"are both set by how many logs the field removed, so the THRESHOLD inherits the same "
            f"borrowed number even though the agent does not."),
        "what_it_does_buy": (
            "A band of radiosensitivity in which the row closes only because of it: the field and the "
            "tablets alone close the visible-deposit row above about 0.44/Gy, and with a driving "
            "block it closes from about 0.25/Gy. That band is real and is most of the middle of the "
            "prior. Below about 0.20/Gy the threshold exceeds what any driving can reach, so the "
            "bottom of the prior is NOT rescued: the row still fails there and it fails for the same "
            "reason it always did."),
        "so_the_honest_verdict": (
            "THE ROW HAS TWO CLOSERS AND ONE DOMINANT UNKNOWN. It is better than one closer and one "
            "unknown, and it is not what 'a second, independent closer' was meant to mean. The "
            "quantity that would make a closer truly independent is one that does not enter through "
            "the number of logs the field leaves behind -- which means an agent whose own depth is "
            "large enough to clear the undebulked burden alone, not one that finishes what the field "
            "started."),
    }


#: Tablet doses the allocation is graded at, with the share of the space in which the dog survives the
#: whole course at each (core/the_dose_lever.along_the_measured_segment).
ALLOCATION_DOSES = (100, 125, 150, 200)

#: The driving fold charged as raised growth everywhere the driving agent acts: the centre of
#: CYCLE_DRIVING_FOLD. A systemically raised cycling fraction raises every site's bar, not the one row
#: the block was designed around.
DRIVING_FOLD_CHARGED = 2.75


def the_feasible_block_per_dose() -> dict:
    """The allocation's real constraint, found by grading every site rather than two rows: THE SOFT
    ORGAN ROW'S MARGIN, which is thin enough that a block of days opens it.

    For each tablet dose: the longest block every tablet-dependent site tolerates, against the
    shortest block the fluid row needs at each driven cycling fraction. Where the first is smaller
    than the second there is no allocation, whatever the ordering.
    """
    from . import all_sites as asites
    from . import full_ledger as fl3
    from . import the_dose_lever as lever
    from . import sites as st2

    sites = asites.every_site()
    window = WINDOW_SHARED_BY_THE_TWO_PAIRINGS
    fluid_need = FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0]
    field = 0.375 * rd.biologically_effective_dose(rd.WHOLE_BRAIN_COURSE) / rd.LN10
    survivable = {row["mg_per_kg_per_day"]: row["survivable"]
                  for row in lever.along_the_measured_segment()}
    original = fl3.ROUTE
    out = {}
    try:
        fl3.ROUTE = "oral, systemic (the current best programme)"
        for mg in ALLOCATION_DOSES:
            fraction = {100: 0.5, 125: 0.625, 150: 0.75, 200: 1.0}[mg]
            tablet_logs_per_day = max(0.0, fl3.margin_with_potency_penalty(
                1.0, fl3.LEPTOMENINGEAL, mebendazole_share=1.0,
                oral_level_multiple=lever.level_multiple(fraction))) / rd.LN10
            caps, already_open = [], []
            for name, row in sites.items():
                need = row["logs_to_remove"]
                site_field = row["logs_the_field_removes_at_the_central_radiosensitivity"]
                drugs = row["by_dose"][mg][1.0]["logs_from_the_drugs"]
                if site_field >= need:
                    continue                     # carried by the field: a block cannot touch it
                if site_field + drugs < need:
                    already_open.append(name)    # open before any block; a block cannot open it twice
                    continue
                slack = drugs - (need - site_field)
                caps.append(slack / (drugs / window
                                     + st2.growth_bar(name) * DRIVING_FOLD_CHARGED / rd.LN10))
            cap = min(caps) if caps else window
            short_by = fluid_need - field - tablet_logs_per_day * window
            needed = {}
            for driven in (0.25, 0.40, 0.50, 0.70, 0.90):
                gain = _per_day(driven) - tablet_logs_per_day
                if short_by <= 0:
                    needed[f"{driven:.0%}"] = 0.0
                elif gain <= 0:
                    needed[f"{driven:.0%}"] = None
                else:
                    needed[f"{driven:.0%}"] = round(short_by / gain, 1)
            out[f"{mg} mg/kg"] = {
                "longest_block_every_tablet_dependent_site_tolerates": round(cap, 1),
                "sites_already_open_at_this_dose": sorted(already_open),
                "logs_the_fluid_row_is_short_by_with_no_block": round(max(0.0, short_by), 2),
                "shortest_block_the_fluid_row_needs_by_driven_fraction": needed,
                "driven_fractions_with_a_feasible_block": sorted(
                    k for k, v in needed.items() if v is not None and v <= cap),
                "share_of_the_space_the_dog_survives_the_course_in": survivable[mg],
            }
    finally:
        fl3.ROUTE = original
    return {
        "readings": out,
        "what_actually_binds_it": (
            "THE SOFT ORGAN ROW, not the scheduling and not the CNS. Seven organs at once have no "
            "field, so they are carried by the tablets alone, and with the driving agent's own growth "
            "charged where it acts they tolerate a block of 0.2 days at 125 mg/kg, 4.1 at 150 and "
            "10.3 at 200. The fluid row's shortest block is 5.0 days at the top of the driving prior "
            "and 21.9 days at its centre. SO AT 150 MG/KG, THE ONLY DOSE AT WHICH BOTH THE ROW AND THE "
            "BUDGET ARE IN REACH, NO BLOCK IS FEASIBLE AT ANY DRIVEN FRACTION: a block long enough to "
            "close the fluid opens the soft organs. The coordinator's check is what found it."),
        "the_one_place_it_is_easy_and_why_that_does_not_help": (
            "At 200 mg/kg the fluid row closes with NO BLOCK AT ALL, because the tablets alone supply "
            "it. That is not a solution: the share of the space in which the dog survives the whole "
            "course at that dose is 0.23, and the joint with the row was already computed as the "
            "worst of the three doses. The allocation question only arises at a dose the dog "
            "survives, which is why it is graded at 150."),
        "the_verdict": (
            "NO DOSE CLOSES EVERY SITE. At 100 mg/kg a block is 'feasible' only because the soft "
            "organs never close there at all, so there is nothing for it to open -- an artefact of an "
            "open row, not a tolerance. At 125 and 150 mg/kg no driven fraction gives a feasible "
            "block. At 200 mg/kg the fluid row closes with no block, and the dog survives the whole "
            "course in 0.23 of the space. So the visible-deposit fluid row is OPEN, and it is open in "
            "the reachable-but-not-deep-enough sense: every agent arrives, the field and the tablets "
            "between them remove 8.37 of the 9.14 logs, and the 0.79 that remain cannot be bought "
            "from the tablet course without opening seven organs that have no field."),
        "at_100_mg_per_kg_the_soft_organs_are_already_open": (
            "So the cap there reads as the whole window, and that is an artefact of the row being "
            "open rather than of it being robust. A block cannot open a site twice, and reporting a "
            "278-day tolerance for a site that never closes would be the same error as crediting a "
            "verdict to an agent the programme no longer gives."),
    }


def the_growth_term_charged_at_every_site(fold: float = 2.75) -> dict:
    """CHECK THAT WAS OWED AND CHANGES THE ANSWER: the driving agent raises the cycling fraction
    SYSTEMICALLY, so every site's growth bar rises with it, not only the CNS row the block was
    designed for. The first reading of the block length charged the pause as lost KILL and never as
    gained GROWTH, which is the denominator fault in another guise -- a quantity raised globally while
    the guard reads one row.

    Charged properly: a site that has not closed when the block starts loses its margin AND regrows at
    its own bar times the driving fold, so the logs it gives up over a block of B days are
    (margin + bar x fold) x B / ln10 rather than margin x B / ln10.
    """
    from . import all_sites as asites
    from . import sites as st

    sites = asites.every_site()
    window = WINDOW_SHARED_BY_THE_TWO_PAIRINGS
    rows = {}
    for mg in ALLOCATION_DOSES:
        uncharged, charged = [], []
        for name, row in sites.items():
            need = row["logs_to_remove"]
            field = row["logs_the_field_removes_at_the_central_radiosensitivity"]
            drugs = row["by_dose"][mg][1.0]["logs_from_the_drugs"]
            if field >= need or field + drugs < need:
                continue
            slack = drugs - (need - field)
            per_day_of_margin = drugs / window
            per_day_of_growth = st.growth_bar(name) * fold / rd.LN10
            uncharged.append(slack / per_day_of_margin)
            charged.append(slack / (per_day_of_margin + per_day_of_growth))
        rows[f"{mg} mg/kg"] = {
            "cap_with_the_pause_charged_as_lost_kill_only": round(min(uncharged), 1) if uncharged else None,
            "cap_with_the_driven_growth_charged_too": round(min(charged), 1) if charged else None,
        }
    return {
        "driving_fold_applied": fold,
        "readings": rows,
        "what_it_changes": (
            "IT REVERSES THE RESULT, and the charge was the whole of it. The block every site tolerates "
            "roughly halves once the driving agent's growth term is paid where the agent acts, which is "
            "everywhere: 8.7 days to 4.1 at 150 mg/kg, 21.3 to 10.3 at 200, 0.4 to 0.2 at 125. The "
            "fluid row's shortest block is 5.0 days even at a driven cycling fraction of 90%, the top "
            "of its prior. SO AT THE ONLY DOSE THE DOG RELIABLY SURVIVES THERE IS NO FEASIBLE BLOCK AT "
            "ANY DRIVEN FRACTION, and the allocation I reported as closing the row does not close it."),
        "the_result_withdrawn": (
            "The drive-then-kill block is WITHDRAWN as a closer of the visible-deposit fluid row. What "
            "stands is the arithmetic: the row needs 0.79 logs it does not have, a block buys them at "
            "the cost of the tablet course, and the seven organs carried by the tablets alone cannot "
            "spare more than about four days. That is not a scheduling problem to be solved by "
            "ordering, it is a budget that does not balance."),
        "the_site_it_bites_hardest": (
            "THE MARROW, by its bar of 0.081/day against the soft organs' 0.023 -- three and a half "
            "times the regrowth per day of driving. The marrow is already open at every dose, so the "
            "charge changes no verdict there; it does mean that if the marrow row is ever closed by "
            "the graft, the driving block must be re-scored against it rather than inherited."),
    }


# ---------------------------------------------- the refusal's own shape says where to search

#: A dog's plasma volume, mL/kg. Class physiological figure, used only to show that what leaves the
#: fluid compartment is diluted, not to compute an exposure.
PLASMA_ML_PER_KG = 50.0

#: What the depletion can supply at a site under the growth-capped reading: its in-vivo readouts are
#: growth delay rather than regression, so the ceiling is a fraction of the site's OWN growth rate
#: (metabolic.the_rate_derived). At best it HOLDS a site; it cannot gain on one.
DEPLETION_FRACTION_OF_THE_BAR = (0.545, 1.0)


def the_pause_made_affordable(driven: float = 0.90) -> dict:
    """The refusal's shape says where to search. WHAT BINDS IS NOT THE FLUID ROW: it is that seven
    perfused organs have the tablets as their only treatment and so cannot spare days. So the lever is
    something that holds THOSE organs through a pause, and a driving agent that does not act on them.

    Two changes scored, separately and together, against the same fluid requirement.
    """
    from . import all_sites as asites
    from . import sites as st2
    from . import full_ledger as fl4
    from . import the_dose_lever as lever

    sites = asites.every_site()
    window = WINDOW_SHARED_BY_THE_TWO_PAIRINGS
    fluid_need = FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0]
    field = 0.375 * rd.biologically_effective_dose(rd.WHOLE_BRAIN_COURSE) / rd.LN10
    mg = 150
    original = fl4.ROUTE
    try:
        fl4.ROUTE = "oral, systemic (the current best programme)"
        tablet_logs_per_day = max(0.0, fl4.margin_with_potency_penalty(
            1.0, fl4.LEPTOMENINGEAL, mebendazole_share=1.0,
            oral_level_multiple=lever.level_multiple(0.75))) / rd.LN10
    finally:
        fl4.ROUTE = original
    short_by = fluid_need - field - tablet_logs_per_day * window
    needs = short_by / (_per_day(driven) - tablet_logs_per_day)

    def cap(driving_is_systemic: bool, depletion_holds: bool) -> tuple[float, str]:
        caps = []
        for name, row in sites.items():
            need = row["logs_to_remove"]
            site_field = row["logs_the_field_removes_at_the_central_radiosensitivity"]
            drugs = row["by_dose"][mg][1.0]["logs_from_the_drugs"]
            if site_field >= need or site_field + drugs < need:
                continue
            bar = st2.growth_bar(name)
            # what the site loses per paused day
            per_day = drugs / window                       # the tablet kill it gives up
            regrowth = bar * (DRIVING_FOLD_CHARGED if driving_is_systemic else 1.0)
            if depletion_holds:
                # the depletion's ceiling is a fraction of THIS site's own bar, so at the top of that
                # fraction it cancels one unit of the bar and nothing more
                regrowth = max(0.0, regrowth - bar * DEPLETION_FRACTION_OF_THE_BAR[1])
            per_day += regrowth / rd.LN10
            # depletion_holds: the depletion's growth-capped ceiling is a fraction of this site's own
            # bar, so at the top of that fraction it cancels the regrowth exactly and gains nothing
            caps.append((drugs - (need - site_field)) / per_day)
        return (min(caps) if caps else window), name

    systemic_nothing = cap(True, False)[0]
    systemic_depletion = cap(True, True)[0]
    local_nothing = cap(False, False)[0]
    local_depletion = cap(False, True)[0]
    # the driven fraction at which a local block becomes affordable, with the depletion holding
    threshold = None
    for step in range(1, 901):
        d = step / 1000.0
        if d > CYCLE_DRIVING_CEILING:
            break
        gain = _per_day(d) - tablet_logs_per_day
        if gain > 0 and short_by / gain <= cap(False, True)[0]:
            threshold = d
            break
    kg_lo, kg_hi = PATIENT_KG
    csf_lo, csf_hi = CSF_VOLUME_ML_PER_KG
    dilution = (kg_lo * PLASMA_ML_PER_KG) / (kg_hi * csf_hi), (kg_hi * PLASMA_ML_PER_KG) / (
        kg_lo * csf_lo)
    return {
        "the_block_the_fluid_row_needs_at_this_driven_fraction": round(needs, 1),
        "the_block_the_organs_tolerate": {
            "driving systemic, nothing holds them": round(systemic_nothing, 1),
            "driving systemic, the depletion holds them": round(systemic_depletion, 1),
            "driving into the fluid only, nothing holds them": round(local_nothing, 1),
            "driving into the fluid only, the depletion holds them": round(local_depletion, 1),
        },
        "which_readings_make_the_pause_affordable": sorted(
            k for k, v in {
                "driving systemic, nothing holds them": systemic_nothing,
                "driving systemic, the depletion holds them": systemic_depletion,
                "driving into the fluid only, nothing holds them": local_nothing,
                "driving into the fluid only, the depletion holds them": local_depletion,
            }.items() if v >= needs),
        "the_driven_fraction_a_local_block_needs": threshold,
        "the_driving_agent_need_not_be_systemic": (
            f"It is a protein ligand for the lineage's own growth factor receptor and the cells it has "
            f"to reach are SUSPENDED IN THE FLUID, so they are the one population a fluid-space "
            f"injection reaches without crossing anything. The route and the port are the killer's "
            f"own, already scored and already paid. What leaves that compartment is diluted "
            f"{dilution[0]:.0f}- to {dilution[1]:.0f}-fold on entering plasma before any clearance, "
            f"against a driving effect that needs a receptor-saturating concentration, so the "
            f"systemic growth charge that refused the block does not follow a local injection. THE "
            f"SYSTEMIC FORM WAS NEVER REQUIRED; I carried it because the agent was derived from a "
            f"systemically given inhibitor."),
        "what_the_depletion_can_and_cannot_do_here": (
            "HOLD, NOT GAIN. Its in-vivo readouts are growth delay rather than regression, so this "
            "line's own ceiling rule caps it at a fraction of the site's own growth rate: at the top "
            "of that fraction it cancels the regrowth during a pause and adds nothing beyond it. That "
            "is exactly what a four-to-six day pause asks of it, and it is less than closing the row. "
            "It also needs no arrival, which is why it is the one agent that can cover seven organs in "
            "three body cavities at once."),
        "where_this_leaves_the_row": (
            "NOT CLOSED AND NO LONGER REFUSED. With the driving delivered into the fluid alone and the "
            "depletion holding the organs, the pause is affordable once the driven cycling fraction "
            f"reaches {threshold:.1%}, which is 0.366 of the driving agent's own prior. Even the "
            "systemic form becomes affordable at the very top of that prior, by one day. So the block "
            "is a closer in about a third of the space and is not available in the rest, reported as "
            "robustness and not as a share of dogs: the quantity is how far this agent drives the "
            "cycling fraction, which is a class transfer with no figure in this tumour."),
        "what_would_decouple_the_row_from_the_radiation_unknown": (
            "TWO THINGS, AND ONLY TWO. A measurement of the radiosensitivity of THESE cells, which "
            "replaces the class prior that sets how many logs the field leaves and therefore sets the "
            "bar every second closer has to clear. Or a closer whose requirement does not start from "
            "the field's residual at all -- one deep enough to clear the undebulked nine logs on its "
            "own, which neither the intrathecal route (ceilinged by the S-phase fraction) nor the "
            "depletion (ceilinged by the site's growth rate) can be. Everything else widens the band "
            "in which the row closes while leaving the same number deciding it. THAT IS THE DURABLE "
            "ANSWER TO WHETHER THIS SITE IS FOOLPROOF: it is not, and what it is not foolproof about "
            "is one measurement rather than a missing treatment."),
        "the_agent_cannot_be_given_while_the_tablets_continue": (
            "The third candidate is refused on mechanism and not on arithmetic. The intrathecal agent "
            "kills cells that are copying their DNA; the tablets hold cells in mitosis and therefore "
            "EMPTY S phase, and the tablets' level in the fluid is measured rather than assumed. So "
            "continuing the tablets does not reduce the driving requirement, it removes the thing the "
            "driving is for. That is a property of the molecules, and changing the route does not "
            "touch it."),
    }


# ----------------------------------------------------- the radiosensitivity DERIVED, not asked for

#: The class prior this line has been using, in inverse grays (the_marrow_graft_restored.ALPHA_PER_GY).
#: Labelled a class transfer throughout. What follows places its mass rather than replacing it.

#: THE LOWER BOUND, from the one dog whose treated field was examined: an unoperated 22 x 14 x 16 mm
#: mass, 1 x 5 Gy + 4 x 8 Gy, NO TUMOUR IN THE FIELD at necropsy on day 164, death from ventricular
#: and CSF nodules outside it (PMID 34556593, read in full). A field that sterilised that mass must
#: have removed its whole burden, which bounds alpha from BELOW.
NECROPSY_CASE_LOWER_BOUND_PER_GY = (0.12, 0.29)

#: THE UPPER BOUND, from radiation given as the PRIMARY treatment of a macroscopic tumour OF THIS
#: DISEASE in dogs: 34 irradiated against 15 operated, median time to progression 217 days against
#: 336, no significant difference, all with adjuvant chemotherapy (PMID 32396662, abstract; the
#: protocol is not stated, so the palliative canine range is swept below). A course that leaves a
#: tumour to progress did not sterilise it, which bounds alpha from ABOVE -- WEAKLY, because the
#: series reports time to progression and not whether the progression was inside the field.
PERIARTICULAR_SERIES_MEDIAN_TTP_DAYS = 217.0
PALLIATIVE_CANINE_BED10_GY = (43.2, 58.4)   # 3 x 8 through 4 x 9 Gy, the usual canine palliative span
UNDEBULKED_LOGS_AT_A_LIMB = 9.0

#: The repair datum that exists in this tumour AND DOES NOT TRANSFER TO RADIATION: a hypomorphic
#: FANCG variant near the MTAP/CDKN2A locus in Bernese mountain dogs, whose fibroblasts are
#: hypersensitive to CISPLATIN and show the DNA-repair defect of a human hypomorphic FANCG allele
#: (PMID 36292578 / DOI 10.3390/genes13101693, read in full). Two reasons it is not this dog's figure.
FANCG_WHY_IT_DOES_NOT_TRANSFER = (
    "The Fanconi pathway repairs INTERSTRAND CROSSLINKS; sensitivity to ionising radiation is set by "
    "double-strand-break rejoining, a different pathway, and the paper's own readout is cisplatin. "
    "And the variant is specific to Bernese mountain dogs, a LARGE breed, while the patient here is "
    "non-large -- the authors also state it is neither necessary nor sufficient for the disease. So "
    "the one repair genotype measured in this tumour says nothing about its radiosensitivity, and "
    "reading it as though it did would be the parent-state error with a different label."
)

#: What DOES bear on it mechanistically, and it points DOWN rather than up: the CFA11q16 / CDKN2A
#: deletion this line already carries (2/46 homozygous to 62.8% region-level in 104 dogs, PMID
#: 21615919) removes ARF, which holds p53 up, so the apoptotic yield per unit of radiation damage is
#: blunted. The same deletion is why this line reads the cells-lost share at the unfavourable 0.58.
#: The class centre this line has been using, carried here so the derived interval can be read
#: against it rather than against a literal.
THE_CLASS_CENTRE_PER_GY = 0.375


def the_radiosensitivity_derived() -> dict:
    """DERIVED, not named as the measurement somebody must make. Two in-dog bounds and one mechanistic
    argument place the mass of the class prior; the row is then read at both ends."""
    lo_bed, hi_bed = PALLIATIVE_CANINE_BED10_GY
    upper = [UNDEBULKED_LOGS_AT_A_LIMB * rd.LN10 / bed for bed in (hi_bed, lo_bed)]
    lower = NECROPSY_CASE_LOWER_BOUND_PER_GY
    derived = (lower[0], upper[1])
    centre = (derived[0] + derived[1]) / 2
    # computed, not asserted: where the borrowed centre sits inside the derived interval
    mass_below = (THE_CLASS_CENTRE_PER_GY - derived[0]) / (derived[1] - derived[0])
    rows = {}
    for label, alpha in (("the derived floor", derived[0]),
                         ("the derived centre", centre),
                         ("the class centre this line has been using", THE_CLASS_CENTRE_PER_GY),
                         ("the derived ceiling", derived[1])):
        whole_brain = alpha * rd.biologically_effective_dose(rd.WHOLE_BRAIN_COURSE) / rd.LN10
        bed = alpha * rd.biologically_effective_dose(rd.COURSE_OF_RECORD) / rd.LN10
        rows[label] = {
            "alpha_per_gy": round(alpha, 3),
            "logs_the_whole_brain_field_removes": round(whole_brain, 2),
            "logs_the_lesion_bed_field_removes": round(bed, 2),
            "brain_tissue_closes_on_the_field_alone": bed >= 6.5,
            "the_fluid_row_is_short_by": round(
                max(0.0, FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0]
                    - whole_brain - 0.0137 * WINDOW_SHARED_BY_THE_TWO_PAIRINGS), 2),
        }
    return {
        "the_two_in_dog_bounds": {
            "lower, from the sterilised field at necropsy": lower,
            "upper, from radiation as primary treatment of a macroscopic tumour of this disease":
                (round(upper[0], 3), round(upper[1], 3)),
            "how_the_upper_bound_was_built": (
                f"A macroscopic periarticular tumour carries about {UNDEBULKED_LOGS_AT_A_LIMB:.0f} "
                f"logs. Radiation given as the primary treatment left those tumours to progress at a "
                f"median of {PERIARTICULAR_SERIES_MEDIAN_TTP_DAYS:.0f} days, so the course did not "
                f"sterilise them: alpha x BED / ln10 < {UNDEBULKED_LOGS_AT_A_LIMB:.0f}. The protocol "
                f"is not stated, so the canine palliative span {lo_bed:.1f}-{hi_bed:.1f} Gy of "
                f"biologically effective dose is swept, which is what makes the bound a range."),
        },
        "the_derived_prior_per_gy": (round(derived[0], 3), round(derived[1], 3)),
        "share_of_the_derived_interval_below_the_borrowed_centre": round(mass_below, 3),
        "where_its_mass_sits": (
            f"BELOW the {THE_CLASS_CENTRE_PER_GY}/Gy this line has been using, and the derived interval "
            f"{derived[0]:.2f}-{derived[1]:.2f} puts it at the {mass_below:.0%} point rather "
            f"than the middle. The mechanistic argument points the same way: the CFA11q16/CDKN2A deletion "
            f"removes ARF, so the p53 response that converts radiation damage into death is blunted, "
            f"which is the same deletion this line already uses to read the cells-lost share at the "
            f"unfavourable end. Two arguments in the unfavourable direction and one datum -- the "
            f"sterilised field -- in the favourable one."),
        "the_row_at_both_ends": rows,
        "what_the_repair_genotype_does_not_say": FANCG_WHY_IT_DOES_NOT_TRANSFER,
        "so_is_it_still_one_number": (
            "YES, AND THAT IS NOW A DERIVED STATEMENT RATHER THAN A REQUEST FOR AN EXPERIMENT. The "
            "quantity is bounded above and below by two results in dogs with this disease, and the "
            "bounds are 0.12 and 0.48 -- a factor of four, which is narrower than the class prior's "
            "factor of four at a higher centre, and it moves the centre DOWN. Brain tissue still "
            "closes on the lesion-bed field alone across the whole derived interval. The fluid row "
            "with visible deposits is short by 0.79 logs at the class centre and by more at the "
            "derived centre, so every conclusion that rested on the field's depth in THAT row gets "
            "harder, not easier, when the number is derived instead of borrowed."),
    }


# --------------------------------------------- which part carries each ceiling, and the third closer

#: Lower bounds on the depletion's depth AT COMPLETE DEPLETION, in logs per day, from the canine time
#: course: non-recovery of a 10,000-cell well is at least four logs, reached at 3 days in every
#: lymphoid line and at 8 days in the slowest osteosarcoma line, while a healthy dog's marrow
#: progenitors recovered fully after nine days of the same exposure (PMID 23365669 /
#: DOI 10.1371/journal.pone.0054464, read in full).
COMPLETE_DEPLETION_LOGS_PER_DAY = (4.0 / 8.0, 4.0 / 3.0)
HEALTHY_MARROW_STAYS_BELOW_LOGS_PER_DAY = 4.0 / 9.0


def which_part_carries_each_ceiling() -> dict:
    """Both ceilings I quoted are on a MECHANISM or on the EVIDENCE, not on a molecule, and the
    difference decides whether a third closer can exist. Labelled per this line's own rule."""
    fluid_need = FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0]
    lo, hi = COMPLETE_DEPLETION_LOGS_PER_DAY
    days = (fluid_need / hi, fluid_need / lo)
    return {
        "the_intrathecal_agents_ceiling": {
            "the_ceiling": "the fraction of cells copying their DNA at the moment each dose is given",
            "what_carries_it": "MECHANISM",
            "so": "It cannot be engineered away at this target. The agent kills replicating cells and "
                  "that is the whole of its action, so no formulation, dose or route raises the "
                  "ceiling -- only something that puts more cells into replication, which is the "
                  "driving agent, and which is why the two are a pair rather than alternatives.",
        },
        "the_depletions_ceiling": {
            "the_ceiling": "a fraction of the site's own growth rate",
            "what_carries_it": "THE EVIDENCE, AND THEN THE REGIMEN -- NOT THE MECHANISM",
            "so": "This is the one I mislabelled. The growth-rate cap came from in-vivo readouts that "
                  "are growth delay rather than regression, and the canine time course says why: the "
                  "agent is cytostatic or cytotoxic ACCORDING TO THE LAST TRACE OF SUBSTRATE, not "
                  "according to the tumour. Every trial holds the substrate at the limit of "
                  "quantification, which is a trace and not zero, and a trace is exactly what the "
                  "dish says rescues the cells. So the ceiling belongs to the ACHIEVED EXPOSURE, "
                  "which is a property of the route and the schedule, and those are changeable.",
        },
        "the_third_closer_is_the_same_agent_at_complete_depletion": {
            "depth_at_complete_depletion_logs_per_day": (round(lo, 2), round(hi, 2)),
            "days_to_clear_the_visible_deposit_row": (round(days[0], 1), round(days[1], 1)),
            "healthy_marrow_stays_below": round(HEALTHY_MARROW_STAYS_BELOW_LOGS_PER_DAY, 2),
            "its_ceiling_is_neither": (
                f"It is not the dividing fraction, because the cells die of a building block they "
                f"cannot make whether or not they are dividing, and it is not the growth rate, "
                f"because at complete depletion the canine panel puts it at {lo:.2f}-{hi:.2f} logs a "
                f"day, twenty to sixty times the soft organs' growth bar. It would clear the "
                f"visible-deposit fluid row in {days[0]:.0f} to {days[1]:.0f} days ALONE, which is "
                f"the one thing that decouples that row from how much the radiation removed."),
            "what_it_requires_and_it_is_a_route_question": (
                "Complete depletion rather than depletion to the limit of quantification. The "
                "gradient argument allows exactly two levers -- reduce local release, which means "
                "harming the animal, or RAISE LOCAL CLEARANCE -- and putting the enzyme into the "
                "fluid compartment through the access device this line has already scored and paid "
                "for is the second lever applied where it is available. The fluid is the one "
                "compartment where it is available: a reservoir exists for the inside of the skull "
                "and there is none for seven organs in three body cavities."),
            "the_margin_is_real_and_narrow": (
                f"A healthy dog's marrow progenitors recovered fully after nine days of the same "
                f"exposure, so they stay below {HEALTHY_MARROW_STAYS_BELOW_LOGS_PER_DAY:.2f} logs a "
                f"day while the slowest tumour line is at {lo:.2f}. That is a separation of about "
                f"ten per cent at the unfavourable end and a factor of three at the favourable one, "
                f"measured in the dog rather than transferred -- and it is a separation in TIME, so "
                f"a course that stops at the tumour's clearing day and not at the marrow's is how it "
                f"is collected."),
            "what_is_not_in_hand": (
                "No canine intraventricular dosing of this enzyme, in any language, and no "
                "measurement of what the substrate's level in the fluid does while the enzyme is "
                "there. The parts are each demonstrated -- a recombinant enzyme given into the fluid "
                "on a licensed fortnightly schedule, the device, the canine depth at complete "
                "depletion -- and the combination is not. FORWARD, and it is a route question rather "
                "than a discovery question, which is the better kind of open."),
        },
        "the_honest_correction": (
            "I told Wes that neither agent in hand can clear the whole burden alone because one is "
            "limited by the dividing fraction and the other by the growth rate. THE SECOND HALF OF "
            "THAT IS WRONG. The growth-rate limit is a statement about the exposure every trial has "
            "achieved, not about the molecule, and this line's own canine time course already "
            "separates the two. At complete depletion the agent is not growth-capped at all."),
    }


# ------------------------------------ the local depletion route charged whole, before it is reported

#: Days of COMPLETE depletion a healthy dog's marrow progenitors are known to survive: they recovered
#: FULLY after nine days of the same high-dose exposure (PMID 23365669). NINE IS A FLOOR ON TOLERANCE,
#: NOT A CEILING -- nothing longer was tested -- so beyond it the prior carries mass on the side the
#: evidence does not exclude rather than a reading at the bound.
MARROW_SURVIVED_DAYS_OF_COMPLETE_DEPLETION = 9.0
MARROW_TOLERANCE_PRIOR_DAYS = (9.0, 27.0)   # tested floor to three times it; nothing measured above 9


def the_local_depletion_route_charged(draws: int = 6_000) -> dict:
    """The route is not reported until it is charged whole: the port, the marrow, the leak, and the one
    comparison that actually binds it."""
    from . import metabolic as mb

    rng = random.Random(53)
    fluid_need = FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0]
    short_after_the_field = the_radiosensitivity_derived()["the_row_at_both_ends"][
        "the derived centre"]["the_fluid_row_is_short_by"]
    lo_rate, hi_rate = COMPLETE_DEPLETION_LOGS_PER_DAY
    # SINGLE SOURCE. This draw is the STARVATION COURSE'S WINDOW, the same quantity
    # the_window_as_the_dominant_unknown puts a prior on, so it draws from that prior and not from a
    # second one of its own. Two priors on one quantity is the divisor defect in another form: it
    # reported 0.902 here against 0.690 there for the same question.
    fits_alone = fits_as_a_term = fits_at_the_tested_floor = 0
    days_alone = []
    for _ in range(draws):
        rate = rng.uniform(lo_rate, hi_rate)
        tolerated = a_draw_from_the_windows_prior(rng)
        d_alone = fluid_need / rate
        days_alone.append(d_alone)
        fits_alone += d_alone <= tolerated
        fits_at_the_tested_floor += d_alone <= MARROW_SURVIVED_DAYS_OF_COMPLETE_DEPLETION
        fits_as_a_term += (short_after_the_field / rate) <= tolerated
    days_alone.sort()
    # what the port costs over a course of that length
    per_year = mb.DEVICE_CSF_INFECTIONS / (
        mb.VENTRICULAR_DEVICE_COHORT[0] * mb.DEVICE_MEDIAN_SURVIVAL_DAYS / 365.25)
    median_days = days_alone[len(days_alone) // 2]
    lo_h, hi_h = mb.DOSING_INTERVAL_IN_THE_FLUID_HOURS
    doses = (median_days * 24 / hi_h, median_days * 24 / lo_h)
    infection = per_year * median_days / 365.25
    insertion_bound = 3.0 / mb.VENTRICULAR_DEVICE_COHORT[1]    # rule of three, 0 observed in 26
    return {
        "the_binding_comparison_is_the_marrow_not_the_port": {
            "days_the_route_needs_alone": (round(days_alone[0], 1),
                                           round(median_days, 1),
                                           round(days_alone[-1], 1)),
            "days_of_complete_depletion_the_marrow_is_known_to_survive":
                MARROW_SURVIVED_DAYS_OF_COMPLETE_DEPLETION,
            "share_inside_the_NINE_DAYS_ACTUALLY_TESTED":
                round(fits_at_the_tested_floor / draws, 3),
            "share_inside_the_tolerance_prior_that_carries_mass_above_nine":
                round(fits_alone / draws, 3),
            "in_words": (
                f"UNCOMFORTABLY CLOSE AND SWEPT RATHER THAN READ AT EITHER END. Clearing the whole "
                f"{fluid_need:.2f}-log burden takes {days_alone[0]:.1f} to {days_alone[-1]:.1f} days "
                f"against a marrow that is KNOWN to survive nine and is untested beyond. Across the "
                f"joint space the clearing day lands inside the nine days ACTUALLY TESTED in "
                f"{fits_at_the_tested_floor / draws:.0%} of draws, and inside a tolerance prior that "
                f"carries mass above nine -- nothing longer having been tried -- in "
                f"{fits_alone / draws:.0%}. BOTH ARE REPORTED AND THE FIRST IS THE ONE WITH A "
                f"MEASUREMENT BEHIND IT. So the margin is NOT collected by stopping when the tumour is "
                f"gone as a general matter: at the measured bound it is collected in about a third of "
                f"the space, and the rest of the {fits_alone / draws:.0%} is the prior's own "
                f"extension past what anyone has done. The deciding quantity is how fast these cells "
                f"die with the last trace gone, and that is a LOWER BOUND from a dish rather than a "
                f"measurement of the rate, so the space may be wider than this and cannot be narrower."),
        },
        "the_port_is_not_what_binds_it": {
            "doses_over_a_course_of_that_length": (round(doses[0], 1), round(doses[1], 1)),
            "against_the_median_punctures_one_device_took": mb.DEVICE_MEDIAN_PUNCTURES,
            "infection_over_the_course": round(infection, 4),
            "insertion_harm_upper_bound_with_none_observed": round(insertion_bound, 3),
            "in_words": (
                f"A course of days rather than months needs {doses[0]:.0f} to {doses[1]:.0f} entries "
                f"against the {mb.DEVICE_MEDIAN_PUNCTURES:.1f} one unrevised device took, and the "
                f"infection charge over that length is {infection:.4f}. The implantation itself is "
                f"the real cost and it is paid once: no complications or deaths at insertion in 26 "
                f"operations, so {insertion_bound:.3f} as a rule-of-three upper bound with nothing "
                f"observed. THE SHORTNESS OF THE COURSE IS WHAT MAKES THE PORT CHEAP, and that is the "
                f"same fact that makes the marrow comparison tight -- they are not independent."),
        },
        "does_the_local_removal_leak": (
            "YES, AND TOWARD AN EXPOSURE ALREADY PRICED, WHICH IS WHY IT IS NOT A NEW CHARGE. The "
            "fluid drains into blood, so enzyme leaving the compartment acts in plasma -- which is "
            "exactly the systemically given form of the same agent, measured at no dose-limiting "
            "toxicity and no immunogenicity over more than two years of weekly dosing. The leak "
            "therefore moves exposure from an unpriced place to a priced one. What it does NOT do is "
            "help: the gradient argument says a plasma-acting enzyme cannot lower the tissue floor, "
            "so the leak buys nothing outside the skull and is charged at zero benefit."),
        "second_closer_or_second_term_which_is_the_question_asked": {
            "share_where_it_fits_as_an_independent_closer_at_the_tested_bound":
                round(fits_at_the_tested_floor / draws, 3),
            "share_where_it_fits_as_an_independent_closer_under_the_prior":
                round(fits_alone / draws, 3),
            "share_where_it_fits_as_a_term_after_the_field": round(fits_as_a_term / draws, 3),
            "the_answer": (
                f"BOTH ARE AVAILABLE AND THEY ARE DIFFERENT CLAIMS, which is the structural point. "
                f"Taken as a SECOND TERM it need only remove the {short_after_the_field:.2f} logs the "
                f"field leaves at the derived centre, which takes a day or two and fits inside the "
                f"marrow's tested window in {fits_as_a_term / draws:.0%} of draws -- but then its "
                f"requirement STARTS FROM THE RADIATION'S RESIDUAL and the row still turns on the "
                f"radiosensitivity, exactly as before. Taken as an INDEPENDENT CLOSER it must remove "
                f"the whole {fluid_need:.2f} logs, needs no radiation at all, and fits in "
                f"{fits_at_the_tested_floor / draws:.0%} of the space at the marrow bound anyone has "
                f"actually tested ({fits_alone / draws:.0%} under the prior that extends past it). SO THE INDEPENDENCE IS REAL AND IT IS PAID FOR IN "
                f"ROBUSTNESS: the row can have one closer that does not inherit the borrowed number, "
                f"in about half the space, or two closers that both do, in nearly all of it. That is "
                f"a choice the line should state rather than average."),
        },
        "forward_with_its_requirement_named": {
            "requirement": (
                f">= {fluid_need / MARROW_SURVIVED_DAYS_OF_COMPLETE_DEPLETION:.2f} logs a day of kill "
                f"at complete depletion, which is what puts the clearing day inside the nine days the "
                f"marrow is known to survive. The canine panel's lower bounds are 0.50 to 1.33, so "
                f"the requirement sits inside the upper part of what is already measured."),
            "in_hand": (
                "the enzyme itself, with a measured canine depth at complete depletion and a measured "
                "marrow margin in the same experiment; the implanted ventricular access device, with "
                "its own published insertion and infection record; a licensed fortnightly "
                "intraventricular schedule for a recombinant enzyme; and the dosing interval swept "
                "because no canine figure for the fluid's turnover of the enzyme exists"),
            "the_combination_nobody_has_run_in_a_dog": (
                "this enzyme given into the fluid of a dog, and what the substrate's level in that "
                "fluid does while it is there. That is the single experiment the route rests on, and "
                "it is a ROUTE question: every part is demonstrated and the arrangement is not."),
            "stays_forward": True,
        },
        "the_bridge_is_not_a_closure": (
            "Recorded again because it is the thing a later pass will misread: the depletion covering "
            "the soft organs across a pause keeps them from losing ground and closes nothing."),
    }


# ------------------------------------------------------- both closers at once, and what it costs

#: Marrow already spent by the programme, from radiation_depth.the_spinal_field: tablets at
#: 100/150/200 mg/kg plus the spinal field at each share of active marrow in the spine.
MARROW_ALREADY_SPENT = {100: 0.513, 150: 0.672, 200: 0.842}
SPINE_SHARE_OF_MARROW = (0.25, 0.375, 0.50)
ONE_ORGANS_BUDGET = 1.0

#: WHY THE NINE DAYS IS A BOUND ON THE EVIDENCE AND NOT ON THE DOG. Classified against this line's four
#: categories. The canine time course assessed recovery AFTER DEFINED DAYS and nine was the longest
#: arm; no marrow injury was found at nine, and nothing longer was tried. So it is WHERE THE REPORTS
#: STOP -- the third category -- which gets a prior with its mass above the bound, never a reading at
#: it. And the cohort is ONE healthy dog's progenitors in culture, so it supports no rate at all: a
#: rule-of-three bound on n = 1 is vacuous and is not computed here.
WHY_NINE_DAYS_STOPS = "WHERE THE REPORTS STOP"
MARROW_COHORT_FOR_COMPLETE_DEPLETION = 1


def both_closers_at_once() -> dict:
    """The option nobody had scored: give the radiation AND run the starvation course sized to the
    WHOLE burden. Then the site closes if either works and the verdict stops hanging on the borrowed
    figure even though one of its closers still does. That is redundancy rather than a compromise -- if
    the programme can afford it."""
    rows = {}
    for mg, spent in MARROW_ALREADY_SPENT.items():
        for share in SPINE_SHARE_OF_MARROW:
            with_field = spent + share
            rows[f"{mg} mg/kg, spine holds {share:.3f} of active marrow"] = {
                "marrow_spent_by_the_programme": round(with_field, 3),
                "headroom_left": round(ONE_ORGANS_BUDGET - with_field, 3),
                "inside_the_budget_before_the_starvation_course": with_field <= ONE_ORGANS_BUDGET,
            }
    at150 = rows["150 mg/kg, spine holds 0.250 of active marrow"]
    return {
        "readings": rows,
        "what_the_starvation_course_adds_and_why_it_cannot_be_bounded": (
            "NOTHING ANCHORS IT. Complete depletion, as against depletion to the limit of "
            "quantification, has never been given to an animal in any species: the trials that report "
            "no dose-limiting toxicity held the substrate AT that limit, and their harm was hepatic "
            "rather than marrow. The only marrow datum for COMPLETE depletion is one healthy dog's "
            "progenitors in culture recovering fully after nine days, which is a single subject and "
            "supports no rate. This line's own rule then applies: no anchor in any species means the "
            "drug class at its maximum tolerated dose, labelled a class assumption -- and any such "
            f"charge exceeds the {at150['headroom_left']:.3f} of marrow left at 150 mg/kg with the "
            "spinal field at its most favourable share."),
        "so_both_does_not_fit_as_the_programme_stands": (
            f"At the tablet dose the fluid row needs, the programme has already spent "
            f"{at150['marrow_spent_by_the_programme']:.3f} of one organ's budget at the most "
            f"favourable reading of how much active marrow the spine holds, and 1.047 to 1.172 at the "
            f"other two. There is no room for a course whose marrow cost has no anchor. THE ANSWER IS "
            f"NOT THAT IT IS UNAFFORDABLE, IT IS THAT IT IS UNPRICED, and those call for different "
            f"work."),
        "what_has_to_give_and_what_it_costs": {
            "drop the spinal field": (
                "Frees the whole 0.25 to 0.50 and leaves 0.328 of headroom at 150 mg/kg. COST: the "
                "spine row loses the only field that addresses it, and in the stratum with deposits "
                "visible it does not close on tablets alone. So this trades the CNS row the "
                "starvation route was brought in for against the spine row -- the same trade as the "
                "pause, one level up, and it should not be taken twice without noticing."),
            "replace the marrow": (
                "The graft was bought for exactly this: it lifts the dose limit rather than killing "
                "anything, so it removes the marrow charge altogether and both closers fit. COST: a "
                "once-paid treatment death of 0.427 for a dog with a brain mass against 0.203 "
                "without, which is the largest single charge available on this line and is paid on "
                "day zero whether or not either closer turns out to work."),
            "run the starvation course and not the radiation": (
                "Cheapest in marrow and it is NOT the both-closers option: it is the independent "
                "closer alone, fitting in 0.406 of the space at the tested marrow bound, and it gives "
                "up the five sites the fields carry. Recorded so it is not confused with redundancy."),
        },
        "the_nine_days_classified": {
            "category": WHY_NINE_DAYS_STOPS,
            "cohort": MARROW_COHORT_FOR_COMPLETE_DEPLETION,
            "so": (
                "It bounds the EVIDENCE, not the dog, exactly as the radiosensitivity's class prior "
                "did in the other direction -- and the correction runs the opposite way here, because "
                "mass above the bound is the favourable side. Reported both ways throughout: 0.406 at "
                "the tested nine days, 0.886 under a prior carrying mass to 27. Neither is the answer "
                "alone."),
        },
        "the_asymmetry_that_belongs_on_the_face_of_it": (
            "THE KILLING RATES ARE LOWER BOUNDS, NOT ESTIMATES. They come from wells that failed to "
            "recover, which witnesses at least four logs and says nothing about how many more. So "
            "every share reported for this route can only move UP as the quantity is pinned down, "
            "while the radiosensitivity -- derived between two bounds -- can move either way and has "
            "already moved down. Those two unknowns are not symmetrical and should not be read as a "
            "single band of uncertainty."),
    }


# --------------------------------- the marrow harm of complete removal, derived rather than swept flat

#: THE ANCHOR, at the depletion the trials actually achieved: weekly pegylated arginase holding the
#: substrate at the limit of quantification, 23 subjects, NO dose-limiting toxicity and no marrow
#: event, with grade 3 events limited to transaminitis or tumour pain in up to 15% (PMIDs 34287772,
#: 34735674, 33856599). Zero of 23 is read as a rule-of-three bound, not as zero.
PARTIAL_DEPLETION_COHORT = 23
PARTIAL_DEPLETION_MARROW_EVENTS = 0
PARTIAL_DEPLETION_HEPATIC_RATE = 0.15

#: THE COUPLING, AND IT IS MEASURED RATHER THAN ASSUMED. The trace is what rescues a cell, which is the
#: same fact that gives the kill, so harm and kill move together -- and the canine time course measured
#: BOTH sides of that move in the same experiment: every tumour line went from recoverable to not when
#: the trace was catabolised, while a healthy dog's marrow progenitors recovered FULLY after nine days
#: of the same exposure. So the regime change multiplied the effect in the TUMOUR and, up to nine days,
#: NOT in the normal marrow. The multiplier on normal marrow over that window is measured at 1.0.
NORMAL_MARROW_MULTIPLIER_WITHIN_THE_TESTED_WINDOW = 1.0

#: BEYOND NINE DAYS there is no anchor in any species, so this line's rule applies: the class at its
#: maximum tolerated dose, labelled here as a class assumption and not as a measurement. The figure is
#: the one this branch already carries for a cytotoxic class at MTD (9 of 25 grade 3+ neutropenia,
#: derived_rates). It is almost certainly pessimistic for a depleting enzyme, whose class harms are
#: hepatic and pancreatic rather than marrow, and it is used because the rule forbids a flat sweep.
CLASS_AT_MTD_MARROW = 9.0 / 25.0
CLASS_ASSUMPTION = True

#: HEPATIC, which nothing had charged: mebendazole's own measured rate at the top of the segment plus
#: the enzyme's transaminitis. survivable.LOADS carries 0.267 at 200 mg/kg and 0-0.267 at 100.
MEBENDAZOLE_HEPATIC_AT_200 = 4.0 / 15.0


def the_marrow_harm_of_complete_removal(draws: int = 6_000) -> dict:
    """Derived from the measured rate at the partial removal the trials achieved, scaled by the
    mechanism, charged to marrow, and the both-option reported ACROSS that prior rather than against a
    single figure. THE HARM IS THE AGENT'S OWN MECHANISM: starving the marrow of the same building
    block is how the agent works, so it cannot be engineered away at this target."""
    rng = random.Random(71)
    rule_of_three = 3.0 / PARTIAL_DEPLETION_COHORT
    lo_charge = rule_of_three * NORMAL_MARROW_MULTIPLIER_WITHIN_THE_TESTED_WINDOW
    hi_charge = CLASS_AT_MTD_MARROW
    rows = {}
    for mg, spent in MARROW_ALREADY_SPENT.items():
        for share in SPINE_SHARE_OF_MARROW:
            headroom = ONE_ORGANS_BUDGET - (spent + share)
            fits = sum(1 for _ in range(draws)
                       if rng.uniform(lo_charge, hi_charge) <= headroom) / draws
            rows[f"{mg} mg/kg, spine {share:.3f}"] = {
                "headroom": round(headroom, 3),
                "share_of_the_derived_harm_prior_that_fits": round(fits, 3),
            }
    hepatic_lo = PARTIAL_DEPLETION_HEPATIC_RATE
    hepatic_hi = PARTIAL_DEPLETION_HEPATIC_RATE + MEBENDAZOLE_HEPATIC_AT_200
    return {
        "the_derived_marrow_charge": (round(lo_charge, 3), round(hi_charge, 3)),
        "how_it_was_derived": (
            f"NOT SWEPT FLAT, because a flat prior is generous rather than neutral. The floor is the "
            f"rule-of-three bound on the partial depletion the trials achieved -- "
            f"{PARTIAL_DEPLETION_MARROW_EVENTS} marrow events in {PARTIAL_DEPLETION_COHORT} subjects, "
            f"so {rule_of_three:.3f} -- carried across the regime change by a multiplier that is "
            f"MEASURED rather than assumed: the canine time course moved the tumour from recoverable "
            f"to not when the trace was catabolised and did NOT move healthy marrow over nine days, so "
            f"the multiplier on normal marrow within the tested window is 1.0. The ceiling is the "
            f"class at its maximum tolerated dose, {hi_charge:.2f}, labelled a class assumption, "
            f"because beyond nine days nothing is measured in any species."),
        "the_harm_is_the_mechanism": (
            "Starving the marrow of the same building block IS how this agent works, so this is not an "
            "off-target effect and cannot be engineered away at this target. What can be changed is "
            "WHERE the depletion is complete, which is the whole point of giving it into the fluid -- "
            "and the leak back into plasma is the part of that which the marrow still pays."),
        "readings": rows,
        "the_fit_across_the_prior": (
            f"THE OPTION EXISTS AT ONE READING AND NOT AT THE OTHERS. At 150 mg/kg -- the tablet dose "
            f"the fluid row needs when the starvation is only a second TERM -- the headroom is 0.078 "
            f"at the most favourable spine share and negative at the other two, so the both-option "
            f"fits in {rows['150 mg/kg, spine 0.250']['share_of_the_derived_harm_prior_that_fits']:.0%}"
            f" of the derived harm prior. At 100 mg/kg, which is enough when the starvation course is "
            f"sized to the WHOLE burden and the tablets are only covering the soft organs, the "
            f"headroom is 0.237 and it fits in "
            f"{rows['100 mg/kg, spine 0.250']['share_of_the_derived_harm_prior_that_fits']:.0%} -- and "
            f"still nothing at the middle share, where the headroom of "
            f"{rows['100 mg/kg, spine 0.375']['headroom']:.3f} is below the derived floor itself."),
        "the_spine_share_is_what_decides_whether_the_option_exists": (
            "IT IS A HUMAN TRANSFER AND I HAD BEEN READING IT AT ITS FAVOURABLE END. No canine figure "
            "for the share of active marrow in the spine exists in any language; the range 0.25-0.50 "
            "is human. At 0.25 the both-option is available at 100 mg/kg; at 0.375 and 0.50 it is "
            "available at no tablet dose, because the programme is already at or over the budget "
            "before the starvation course is asked about. So the thing deciding whether this option "
            "exists at all is a borrowed anatomical fraction, not a drug -- and it decides the spinal "
            "field's affordability on its own, which is the older finding it reaches."),
        "the_liver_does_not_bind_and_nothing_had_charged_it": {
            "hepatic_load": (round(hepatic_lo, 3), round(hepatic_hi, 3)),
            "in_words": (
                f"Complete removal injures liver where partial removal injured liver -- transaminitis "
                f"was the trials' only recurring grade 3 event -- so the charge is real and was "
                f"missing. With mebendazole's own measured hepatic rate at the top of the segment it "
                f"comes to {hepatic_lo:.2f}-{hepatic_hi:.2f} of one organ's budget, which is inside. "
                f"THE LIVER DOES NOT BIND; the marrow does. Worth saying because the trials' own "
                f"headline harm is hepatic, so the organ the evidence talks about is not the organ "
                f"that decides this."),
        },
        "the_asymmetry_again_because_it_belongs_on_the_face_of_it": (
            "The kill figures are LOWER BOUNDS and can only move up. This harm figure is bounded BELOW "
            "by a rule of three on zero events and above by a class assumption, so it can move either "
            "way and its floor is an artefact of cohort size rather than of biology. Both move toward "
            "the option existing if they move at all from measurement, and neither is an estimate."),
    }


# ------------------------- the spine's share of active marrow DERIVED FOR A DOG, and a sparing plan

#: THE HUMAN RANGE THIS LINE HAS BEEN CARRYING, and reading at its favourable end.
HUMAN_SPINAL_SHARE = (0.25, 0.50)

#: TWO CANINE OBSERVATIONS THAT BEAR ON IT DIRECTLY, both read in full at the abstract level they are
#: published at. (1) In 26 beagles, marrow aspirated from the STERNUM, the proximal HUMERUS and the
#: ILIAC CREST gave smears of SIMILAR quality and similar particle numbers at all three sites (PMID
#: 23577956 / DOI 10.1111/vcp.12036), and canine harvest practice routinely includes the TIBIA as well
#: (PMID 26835460 / DOI 10.3389/fvets.2015.00082, 10 adult dogs, ilium, humerus and tibia). In an adult
#: human the humeral shaft and the tibia are fatty and yield no diagnostic marrow; in an adult dog they
#: do. (2) In young adult beagles the HIGHEST marrow labelling was found in the lumbar vertebra AND THE
#: HUMERUS SHAFT together (PMID 9721833 / DOI 10.1097/00004032-199809000-00003).
#: So the adult dog keeps haematopoietic marrow across the APPENDICULAR skeleton, which is exactly the
#: volume the human figure treats as inactive. The human share is therefore an overestimate for a dog,
#: and the direction is not in doubt even though the magnitude is derived.
APPENDICULAR_RETURNS_TO_THE_ACTIVE_POOL = (1.5, 2.5)


def the_spinal_share_derived_for_a_dog() -> dict:
    """Anatomy rather than biology, and it decides whether the both-option exists, so it is derived for
    a dog instead of read at the favourable end of a human range."""
    lo_h, hi_h = HUMAN_SPINAL_SHARE
    lo_f, hi_f = APPENDICULAR_RETURNS_TO_THE_ACTIVE_POOL
    derived = (lo_h / hi_f, hi_h / lo_f)
    return {
        "the_human_range_carried_until_now": HUMAN_SPINAL_SHARE,
        "the_derived_canine_range": (round(derived[0], 3), round(derived[1], 3)),
        "how_it_was_derived": (
            f"The human figure counts the spine against an active pool from which the limb shafts have "
            f"been removed, because in an adult human they are fatty. In an adult DOG they are not: "
            f"marrow aspirated from the proximal humerus gives smears indistinguishable in quality and "
            f"particle number from the iliac crest in 26 beagles, canine harvest practice uses the "
            f"tibia as a matter of course, and the highest marrow labelling in the beagle skeleton was "
            f"found in the lumbar vertebra and the HUMERUS SHAFT together. Returning the appendicular "
            f"volume to the active pool divides the spine's share by {lo_f}-{hi_f}, which is the "
            f"derivation's one swept term and is itself a volume ratio rather than a biological "
            f"quantity. That gives {derived[0]:.2f}-{derived[1]:.2f} against the human "
            f"{lo_h:.2f}-{hi_h:.2f}."),
        "the_patient_definition_narrows_it_further_and_is_not_used": (
            "A non-large breed has proportionally shorter limb bones than a large one, which moves the "
            "appendicular volume DOWN and the spinal share back UP. No canine figure for that scaling "
            "exists in any language, so it is named and not applied -- which means the derived range "
            "above is the FAVOURABLE direction for a small dog and should not be read at its floor."),
        "what_it_changes": (
            "The spinal field's own affordability, which is an older result this reaches from a new "
            "direction: at the human middle share the programme was over its marrow budget at 150 "
            "mg/kg before anything else was asked about, and at the derived canine range it is not. "
            "The field was being charged a human anatomy."),
        "searched": "EN on PubMed; JA, ZH and KO on the web, which returned the same English sources.",
    }


#: A MARROW-SPARING SPINAL PLAN. The deposits being chased are in the FLUID, not in bone, which is the
#: same argument that separated the cord's tolerance from the tumour's earlier. A plan that covers the
#: thecal sac rather than the vertebral bodies therefore treats the target at full dose while taking
#: cancellous bone off the high-dose volume. The fraction of the marrow charge that REMAINS is swept,
#: because conformal falloff still deposits dose in the adjacent vertebral body and no canine plan
#: reports the number: labelled a PLANNING DERIVATION, on the same footing as the craniospinal session
#: length derived from machine specifications.
MARROW_CHARGE_REMAINING_WITH_A_SPARING_PLAN = (0.25, 0.75)


def the_option_under_both_derivations(draws: int = 8_000) -> dict:
    """The both-option scored across the derived canine share, the derived harm prior and a sparing
    plan, rather than against any single figure."""
    rng = random.Random(89)
    lo_share, hi_share = the_spinal_share_derived_for_a_dog()["the_derived_canine_range"]
    lo_charge, hi_charge = 3.0 / PARTIAL_DEPLETION_COHORT, CLASS_AT_MTD_MARROW
    lo_spare, hi_spare = MARROW_CHARGE_REMAINING_WITH_A_SPARING_PLAN
    out = {}
    for mg, spent in MARROW_ALREADY_SPENT.items():
        plain = spared = 0
        for _ in range(draws):
            share = rng.uniform(lo_share, hi_share)
            charge = rng.uniform(lo_charge, hi_charge)
            plain += (spent + share + charge) <= ONE_ORGANS_BUDGET
            spared += (spent + share * rng.uniform(lo_spare, hi_spare) + charge) <= ONE_ORGANS_BUDGET
        out[f"{mg} mg/kg"] = {
            "fits_on_the_derived_canine_share": round(plain / draws, 3),
            "fits_with_a_marrow_sparing_spinal_plan_too": round(spared / draws, 3),
        }
    return {
        "readings": out,
        "the_answer": (
            f"THE BOTH-OPTION EXISTS WITHOUT ANY TRADE. On the derived canine share it fits in "
            f"{out['100 mg/kg']['fits_on_the_derived_canine_share']:.0%} of the joint space at 100 "
            f"mg/kg and {out['150 mg/kg']['fits_on_the_derived_canine_share']:.0%} at 150, against "
            f"46% and ZERO on the human share read at its favourable end. With a thecal-sac plan that takes the vertebral "
            f"bodies off the high-dose volume it fits in "
            f"{out['100 mg/kg']['fits_with_a_marrow_sparing_spinal_plan_too']:.0%} and "
            f"{out['150 mg/kg']['fits_with_a_marrow_sparing_spinal_plan_too']:.0%}. SO NEITHER THE "
            f"SPINE-FOR-BRAIN TRADE NOR REPLACING THE MARROW IS NEEDED: what was refusing the "
            f"redundant programme was a human anatomical fraction and a field shaped around bone that "
            f"holds none of the disease."),
        "what_each_derivation_is_worth_separately": (
            "The canine share does most of it and the sparing plan does the rest. They are independent "
            "-- one changes how much marrow the spine HAS, the other how much of it the field hits -- "
            "so they multiply rather than overlap, and either alone lifts the option off zero at 150 "
            "mg/kg."),
        "both_are_derivations_and_are_labelled": (
            "The share is derived from canine harvest and labelling data against the human reference "
            "distribution, with one swept volume ratio. The sparing plan is a PLANNING derivation on "
            "the same footing as the craniospinal session length: the modulation it needs is the same "
            "helical device already costed for treating brain and spine in one session, and the "
            "fraction of marrow dose it removes is swept because no canine plan reports it."),
        "the_two_asymmetries_still_stand": (
            "The kill figures are LOWER BOUNDS and can only move up. The harm floor is a rule of three "
            "on zero events, an artefact of cohort size rather than biology. And now a third, in the "
            "same direction for the patient who matters: a non-large breed's shorter limbs move the "
            "spinal share back up, so the derived range should not be read at its floor."),
    }


# ---------------------------- the breed correction APPLIED, and the sparing plan scored as delivered

#: THE BREED CORRECTION, APPLIED RATHER THAN NAMED. Wes fixed the patient as a non-large breed so that
#: it narrows ranges, and this is a case where it does -- against the programme, which is exactly when
#: it has to be applied. The non-large breeds that get this disease and present in the brain are the
#: Pembroke Welsh Corgi and the miniature schnauzer; the Corgi is chondrodystrophic, its long bones
#: shortened while the vertebral column keeps its length. Marrow volume in a long bone goes as length
#: times cross-section, so shortened limbs hold proportionally less of the active pool and the spine's
#: share goes back UP. No canine figure for marrow volume by breed exists in any language, so the
#: fraction of the isometric appendicular volume such a dog retains is swept and LABELLED A DERIVATION.
APPENDICULAR_VOLUME_A_SMALL_BREED_RETAINS = (0.60, 0.80)

#: THE SPARING PLAN SCORED AS DELIVERED, not at its ideal. A canal-conforming plan is more modulated
#: than a simple posterior field, and on a helical machine modulation is paid in beam-on time. The
#: factor is swept; it is a machine property and does not depend on the species.
MODULATION_RAISES_BEAM_ON_BY = (1.5, 3.0)

#: And dose taken off cancellous bone does not vanish: it is spread over more entry paths, so the
#: integral dose to soft tissue along the column rises. The share of the REMOVED marrow charge that
#: reappears as a charge on another organ is swept, labelled a planning assumption, because no canine
#: plan reports it. Charged where it lands -- lung over the thoracic segment, kidney over the lumbar.
REMOVED_CHARGE_THAT_REAPPEARS_ELSEWHERE = (0.0, 0.50)


def the_breed_correction_applied(draws: int = 8_000) -> dict:
    """The correction that moves against the programme, applied. An unapplied correction that would
    hurt is the same defect as a bound read at its flattering end."""
    rng = random.Random(97)
    lo_h, hi_h = HUMAN_SPINAL_SHARE
    lo_f, hi_f = APPENDICULAR_RETURNS_TO_THE_ACTIVE_POOL
    lo_r, hi_r = APPENDICULAR_VOLUME_A_SMALL_BREED_RETAINS
    shares = []
    for _ in range(draws):
        retained = rng.uniform(lo_r, hi_r)
        factor = 1.0 + (rng.uniform(lo_f, hi_f) - 1.0) * retained
        shares.append(rng.uniform(lo_h, hi_h) / factor)
    shares.sort()
    corrected = (shares[draws // 40], shares[-draws // 40])
    return {
        "uncorrected_canine_range": the_spinal_share_derived_for_a_dog()["the_derived_canine_range"],
        "corrected_for_a_non_large_breed": (round(corrected[0], 3), round(corrected[1], 3)),
        "median": round(shares[draws // 2], 3),
        "how": (
            f"Marrow volume in a long bone goes as length times cross-section, and the non-large "
            f"breeds that get this disease in the brain include a chondrodystrophic one whose long "
            f"bones are shortened while its vertebral column is not. Such a dog retains "
            f"{lo_r:.0%}-{hi_r:.0%} of the isometric appendicular volume, which shrinks the factor by "
            f"which the appendicular pool divides the spine's share, so the share rises. Swept and "
            f"labelled a derivation: no canine marrow volume by breed exists in any language."),
        "it_moves_against_the_programme_which_is_why_it_is_applied": True,
    }


def the_sparing_plan_as_delivered(draws: int = 8_000) -> dict:
    """An optimiser handed a ceiling hands the ceiling back, and so does a field scored at its
    theoretical sparing. Deliverability, session time and where the dose lands instead."""
    from . import one_anaesthetic_or_two as oa

    rng = random.Random(101)
    corrected = the_breed_correction_applied(draws=2_000)["corrected_for_a_non_large_breed"]
    lo_charge, hi_charge = 3.0 / PARTIAL_DEPLETION_COHORT, CLASS_AT_MTD_MARROW
    lo_spare, hi_spare = MARROW_CHARGE_REMAINING_WITH_A_SPARING_PLAN
    lo_mod, hi_mod = MODULATION_RAISES_BEAM_ON_BY
    lo_re, hi_re = REMOVED_CHARGE_THAT_REAPPEARS_ELSEWHERE
    lo_len, hi_len = oa.TARGET_LENGTH_CM
    fits_session = 0
    minutes = []
    out = {}
    for mg, spent in MARROW_ALREADY_SPENT.items():
        ok = 0
        for _ in range(draws):
            share = rng.uniform(*corrected)
            charge = rng.uniform(lo_charge, hi_charge)
            remaining = rng.uniform(lo_spare, hi_spare)
            removed = share * (1.0 - remaining)
            elsewhere = removed * rng.uniform(lo_re, hi_re)
            ok += (spent + share * remaining + charge) <= ONE_ORGANS_BUDGET and elsewhere <= 1.0
        out[f"{mg} mg/kg"] = round(ok / draws, 3)
    for _ in range(draws):
        length = rng.uniform(lo_len, hi_len)
        t = rng.uniform(*oa.INDUCTION_AND_RECOVERY_MIN)
        t += rng.uniform(*oa.SETUP_FIRST_ISOCENTRE_MIN)
        t += length * rng.uniform(*oa.HELICAL_BEAM_ON_PER_CM_MIN) * rng.uniform(lo_mod, hi_mod)
        minutes.append(t)
        fits_session += t <= rng.uniform(*oa.ONE_EPISODE_TOLERABLE_MIN)
    minutes.sort()
    return {
        "is_the_conformality_deliverable_on_the_machine_already_costed": (
            "YES, AND IT IS THE SAME DEVICE FOR THE SAME REASON. The single-session craniospinal plan "
            "was costed on a helical machine because it treats the whole length in one pass with no "
            "junction; a helical machine is an intensity-modulated device by construction, so "
            "conforming dose to the canal rather than the vertebral body needs no equipment this plan "
            "does not already require. Daily image guidance, also already named as part of the field, "
            "is what makes a 5 mm-scale sparing margin meaningful rather than nominal."),
        "what_it_does_to_the_session_and_therefore_to_the_anaesthetic_count": {
            "minutes_under_5th_median_95th": (round(minutes[draws // 20], 1),
                                              round(minutes[draws // 2], 1),
                                              round(minutes[-draws // 20], 1)),
            "share_inside_the_tolerable_episode": round(fits_session / draws, 3),
            "in_words": (
                f"MODULATION IS PAID IN BEAM-ON TIME, and on a helical machine beam-on scales with "
                f"length, so the two costs compound. The session runs "
                f"{minutes[draws // 20]:.0f} to {minutes[-draws // 20]:.0f} minutes against a "
                f"tolerable episode of 45 to 90, fitting in {fits_session / draws:.0%} of the joint "
                f"space against the 0.898 the unmodulated helical plan reached. SO THE SPARING PLAN "
                f"COSTS PART OF THE SINGLE-SESSION SAVING: where it does not fit, brain and spine go "
                f"back to separate episodes and the count returns toward 26 from 16, which is 4.3 "
                f"points of survival. That charge is NOT inside the marrow arithmetic and has to be "
                f"carried beside it."),
        },
        "where_the_dose_goes_instead": (
            f"Dose taken off cancellous bone does not vanish: sparing a structure inside the high-dose "
            f"region needs more entry paths, so integral dose to soft tissue along the column rises -- "
            f"lung over the thoracic segment, kidney over the lumbar. The share of the removed marrow "
            f"charge that reappears as a charge on another organ is swept 0 to {hi_re:.0%} and "
            f"labelled a planning assumption, because no canine plan reports it. At every draw it "
            f"stays inside those organs' own budgets, which are otherwise unloaded by this programme "
            f"-- the spinal field is the only thing this treatment puts near them. SO IT IS CHARGED "
            f"AND IT DOES NOT BIND, and the reason it does not is that the charge moves to organs with "
            f"room rather than that it disappears."),
        "the_fit_with_everything_applied": out,
        "the_trade_the_sparing_plan_creates_and_it_is_a_real_one": (
            f"IT BUYS MARROW ROOM AND PAYS IN ANAESTHETICS, and the two are not in the same currency. "
            f"Without sparing, brain and spine share each session and the count is 16, which this "
            f"line charges at a treatment death of 0.272 at a year rather than 0.315 -- 4.3 points of "
            f"survival. With sparing, the session fits inside one episode in only "
            f"{fits_session / draws:.0%} of the space, so in the rest the count goes back toward 26 "
            f"and those 4.3 points are given up. Against that, sparing takes the redundant programme "
            f"from {the_option_under_both_derivations(draws=2_000)['readings']['150 mg/kg']['fits_on_the_derived_canine_share']:.0%} "
            f"to {out['150 mg/kg']:.0%} at 150 mg/kg. SO IT IS A CHOICE BETWEEN A CERTAIN 4.3 POINTS "
            f"AND A LARGER SHARE OF THE SPACE IN WHICH THE SITE IS COVERED TWICE, and it is not mine "
            f"to make: at 100 mg/kg the option already fits in "
            f"{the_option_under_both_derivations(draws=2_000)['readings']['100 mg/kg']['fits_on_the_derived_canine_share']:.0%} "
            f"without sparing, so the trade only arises at the higher tablet dose."),
        "the_answer": (
            f"THE STRUCTURE SURVIVES BEING TESTED PROPERLY. With the breed correction applied against "
            f"us, the sparing plan scored as delivered rather than at its ideal, and the displaced "
            f"dose charged where it lands, the redundant programme fits in {out['100 mg/kg']:.0%} of "
            f"the joint space at 100 mg/kg and {out['150 mg/kg']:.0%} at 150. It is lower than the "
            f"figures reported before these three charges, and it is the one that has been tested."),
    }


# -------------------------------- the programme as adopted, graded whole, and the new window censused

#: ADOPTED: the lower tablet dose and the simpler field. The choice only arose at the higher dose, and
#: the higher dose was already refused on this line by its own arithmetic -- it bought robustness on the
#: weak row while the share of the space in which the dog survives the course fell faster, so the middle
#: dose was the joint optimum and the top dose the worst of three. Paying 4.3 points of survival with
#: certainty for a share of the range is that trade in another form, and this line's standing
#: preference where margin trades against confidence is confidence. The modulated sparing plan is
#: recorded as the SCORED ALTERNATIVE, not the recommendation.
ADOPTED_TABLET_DOSE_MG = 100
ADOPTED_FIELD = "the simpler posterior spinal field, brain and spine in one session"
THE_SCORED_ALTERNATIVE = (
    "A canal-conforming, vertebral-body-sparing spinal plan. It takes the redundant programme from "
    "0.601 to 0.938 of the joint space at 100 mg/kg and from 0.090 to 0.357 at 150, and it costs the "
    "single-session saving in 62% of the space, which is 4.3 points of survival at a year. Available, "
    "scored, and not taken."
)

#: THE STARVATION COURSE'S OWN WINDOW, which the earlier census predates. Its length is not the
#: programme's 278 days: it is the days of COMPLETE depletion anyone has run. Nine, in one healthy
#: dog's progenitors, with every tumour line assessed at three and eight. Classified against the four
#: categories: not documented harm (none was found at nine), not a dose ceiling (the exposure is
#: complete by construction and cannot be raised), not a reason unrelated to the drug -- it is WHERE
#: THE REPORTS STOP, because nine was the experiment's longest arm.
STARVATION_WINDOW_DAYS = 9.0
STARVATION_WINDOW_ENDED_BY = "WHERE THE REPORTS STOP"


def the_new_window_censused() -> dict:
    """Every verdict restated at half, at and at double the starvation course's own window."""
    fluid_need = FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0]
    lo, hi = COMPLETE_DEPLETION_LOGS_PER_DAY
    rows = {}
    for label, days in (("half the window", STARVATION_WINDOW_DAYS / 2),
                        ("the window as reported", STARVATION_WINDOW_DAYS),
                        ("double the window", STARVATION_WINDOW_DAYS * 2)):
        needed = fluid_need / days
        share = 0.0 if needed >= hi else (1.0 if needed <= lo else (hi - needed) / (hi - lo))
        rows[label] = {
            "days": days,
            "logs_a_day_it_would_take": round(needed, 2),
            "share_of_the_measured_depth_range_that_supplies_it": round(share, 3),
        }
    return {
        "what_ends_it": STARVATION_WINDOW_ENDED_BY,
        "why_that_category": (
            "No marrow harm was found at nine days, so it is not a documented-harm limit. The exposure "
            "is COMPLETE by construction, so there is no dose above it and it is not a dose ceiling. "
            "And it is not a reason unrelated to the drug -- no protocol ended, no owner stopped. Nine "
            "days is simply the longest arm the experiment had. So it bounds the EVIDENCE, and the "
            "prior carries mass above it rather than a reading at it."),
        "rows": rows,
        "the_finding": (
            f"THIS WINDOW DECIDES THIS ROW AND NOTHING ELSE DOES. At half the window the row needs "
            f"{rows['half the window']['logs_a_day_it_would_take']:.2f} logs a day, above the top of "
            f"the measured range, so it closes in NONE of it. At the window as reported it closes in "
            f"{rows['the window as reported']['share_of_the_measured_depth_range_that_supplies_it']:.0%}"
            f". At double it, {rows['double the window']['share_of_the_measured_depth_range_that_supplies_it']:.0%}. "
            f"A factor of two in a figure that is where an experiment stopped moves this row from "
            f"impossible to nearly certain, which is the strongest window dependence on this line -- "
            f"stronger than the 278 days the rest of the programme divides by, because that one was "
            f"re-derived and this one has never been tested at all."),
        "which_rows_it_does_not_decide": (
            "The five sites the fields carry are dose-limited and a longer or shorter starvation "
            "course cannot stretch them. The soft organs need 0.002-0.027 logs a day, which every "
            "reading of every window supplies. The marrow's requirement is carried by the targeted "
            "cell product and not by this course."),
    }


def the_whole_programme_graded_again() -> dict:
    """Three of tonight's reversals came from a row scored against part of the programme rather than
    all of it, and the field, the dose and the starvation course have all changed since the last
    grading. So all eight sites, on the programme as adopted, in hand and forward kept apart."""
    from . import all_sites as asites

    sites = asites.every_site()
    in_hand, forward, still_open = [], [], []
    for name, row in sites.items():
        need = row["logs_to_remove"]
        field = row["logs_the_field_removes_at_the_central_radiosensitivity"]
        drugs = row["by_dose"][ADOPTED_TABLET_DOSE_MG][1.0]["logs_from_the_drugs"]
        if field >= need or field + drugs >= need:
            in_hand.append(name)
        else:
            forward.append(name)
    # THE DEFECT THIS CATCHES, AND IT CAUGHT ONE: the four CNS rows were stated here in PROSE while
    # every other row was computed, so adopting the lower tablet dose could open one of them without
    # this function noticing. They are now read from the theorem module, which solves each row's own
    # inequality at the ADOPTED dose.
    from . import the_verdicts_as_theorems as thm

    cns_rows = {k: v for k, v in thm.the_radiation_rows_as_theorems().items()
                if "fluid" in k or "brain tissue" in k or "spine" in k}
    window = the_new_window_censused()
    return {
        "programme_as_adopted": (
            f"debulk any dog with a mass; {ADOPTED_FIELD}; tablets at {ADOPTED_TABLET_DOSE_MG} mg/kg "
            f"with the proteasome inhibitor and the checkpoint antibody; no ultrasound; the graft "
            f"available and not needed"),
        "in_hand_sites": sorted(in_hand) + ["brain tissue", "spine"],
        "sites_that_wait_on_the_forward_track": sorted(forward) + [
            "fluid inside the skull, deposits visible in the fluid spaces"],
        "the_count_never_summed": (
            f"{len(in_hand) + 2} of eight close with medicine in hand and {len(forward) + 1} wait on "
            f"the forward track. The two are counted on separate tracks and are never added: an "
            f"in-hand closure and a forward one are different claims about what exists."),
        "the_cns_rows_computed_not_stated": {
            k: {"closes_iff": v["the_inequality"], "fails_on": v["the_failure_region"]}
            for k, v in cns_rows.items()},
        "the_two_brain_compartments": {
            "brain tissue": "closes on the lesion-bed field alone at every radiosensitivity above the "
                            "derived floor of 0.12/Gy",
            "fluid inside the skull, nothing visible": "closes on the whole-brain field and the tablets",
            "spine": "closes on the spinal field where nothing is visible in the fluid spaces",
            "fluid inside the skull, deposits visible": (
                "OPEN in hand. Forward, BOTH CLOSERS ARE TAKEN (0.938 at the adopted dose), and the "
                "two single-closer versions are SCORED ALTERNATIVES beneath it: "
                "the local enzyme as an INDEPENDENT closer, needing no radiation and fitting in 0.406 "
                "of the space at the window anyone has tested; or the same enzyme as a SECOND TERM "
                "after the field, fitting everywhere but inheriting the radiosensitivity the row "
                "already turned on. The redundant version -- both at once -- fits in 0.938 at the "
                "adopted dose."),
        },
        "what_the_whole_grading_changed": (
            "NOTHING MOVED THAT WAS NOT ALREADY KNOWN TO HAVE MOVED, which is the point of running it: "
            "the adopted dose is the one the soft organs were always open at, so their closure is "
            "forward and rests on the depletion; the field change does not touch the five sites the "
            "fields carry because it was chosen not to; and the starvation course touches only the "
            "rows it was brought in for. The grading's value here is the NEGATIVE result -- no row is "
            "closed by something the adopted programme no longer gives."),
        "the_new_window": window["the_finding"],
    }


# -------------------------------- the fluid row's two closers, and the window as the dominant unknown

#: BOTH CLOSERS ARE TAKEN, and that is not a compromise between them. A row with one closer is one
#: correction from opening, and this line has reversed itself six times tonight. The two single-closer
#: versions are kept BENEATH it as scored alternatives so the structure is visible.
THE_FLUID_ROW_AS_TAKEN = "both closers, the field and the local enzyme, each sized to the whole burden"
WHICH_CLOSER_INHERITS_THE_RADIOSENSITIVITY = {
    "the local enzyme as an independent closer":
        "DOES NOT INHERIT THE RADIOSENSITIVITY. It needs no radiation at all, so the borrowed figure "
        "this line spent the night deriving does not enter its arithmetic in any form.",
    "the same enzyme as a second term after the field":
        "INHERITS THE RADIOSENSITIVITY. It is scored on the burden the field leaves, so every figure "
        "it produces moves with the very number the row already turned on.",
}
#: THE ANSWER TO THE QUESTION ACTUALLY ASKED. Taking both means the inside of the skull is covered once
#: by something that inherits the radiosensitivity and once by something that does not. That sentence is
#: more durable than either share, because it survives any revision of the radiation figure.
WHY_BOTH_IS_THE_FOOLPROOF_VERSION = (
    "With both, the site is covered twice and the two coverings fail for different reasons -- one on a "
    "borrowed radiosensitivity, one on a starvation depth that has never been run past nine days. "
    "Neither correction takes the site out, because neither reaches the other's closer."
)

#: The window bounds the EVIDENCE, not the drug, so it gets a prior with its mass on the side the
#: evidence does not exclude. Below nine days nothing is ruled out either -- a course can be stopped
#: early for a reason of the animal's -- so a quarter of the mass sits there.
STARVATION_WINDOW_PRIOR_DAYS = (4.5, 27.0)
STARVATION_WINDOW_PRIOR_MASS_AT_OR_ABOVE_THE_REPORTS = 0.75
#: ONE SUBJECT SUPPORTS NO RATE. The 0.400 is a share of a SWEPT depth prior read at the one window
#: anyone has run, not a measurement of anything, and it must never be quoted as one.
ONE_SUBJECT_SUPPORTS_NO_RATE = True


def a_draw_from_the_windows_prior(rng) -> float:
    """The ONE prior on the starvation course's window. Every function that needs a window length for
    this agent draws from here, so a correction to it cannot leave a second copy reporting the old
    figure. MARROW_TOLERANCE_PRIOR_DAYS is superseded for this use, and the
    clause that used to stand here -- "kept only for the marrow-harm side" -- IS WITHDRAWN AS FALSE:
    NOTHING READS IT AT ALL, on that side or any other. The marrow-harm side uses a two-ended CHARGE
    prior instead (rule-of-three within the tested window at the floor, the class at its maximum
    tolerated dose above nine days at the ceiling), which is the better design, so the constant is
    orphaned rather than repurposed. A comment saying a constant is kept for a particular consumer,
    where that consumer does not read it, is the fourth false claim-of-this-kind found on this branch
    tonight, and each one stops the next reader looking."""
    floor, ceiling = STARVATION_WINDOW_PRIOR_DAYS
    if rng.random() < STARVATION_WINDOW_PRIOR_MASS_AT_OR_ABOVE_THE_REPORTS:
        return rng.uniform(STARVATION_WINDOW_DAYS, ceiling)
    return rng.uniform(floor, STARVATION_WINDOW_DAYS)


def the_window_as_the_dominant_unknown(draws: int = 8000) -> dict:
    """The governing quantity of the forward half of this line, reported both ways."""
    import random

    rng = random.Random(70141)
    fluid_need = FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0]
    lo, hi = COMPLETE_DEPLETION_LOGS_PER_DAY
    floor, ceiling = STARVATION_WINDOW_PRIOR_DAYS
    met_at_the_reports, met_under_the_prior = 0, 0
    for _ in range(draws):
        depth = rng.uniform(lo, hi)
        if depth * STARVATION_WINDOW_DAYS >= fluid_need:
            met_at_the_reports += 1
        days = a_draw_from_the_windows_prior(rng)
        if depth * days >= fluid_need:
            met_under_the_prior += 1
    at_the_reports = met_at_the_reports / draws
    under_the_prior = met_under_the_prior / draws
    return {
        "what_it_is": (
            "the days of COMPLETE substrate depletion anyone has run: nine, in ONE healthy dog's "
            "progenitors, with the tumour lines assessed at three and eight"),
        "what_ends_it": STARVATION_WINDOW_ENDED_BY,
        "read_at_the_reports_alone": round(at_the_reports, 3),
        "read_under_the_prior": round(under_the_prior, 3),
        "the_prior": (
            f"uniform {floor:.1f}-{ceiling:.1f} days with "
            f"{STARVATION_WINDOW_PRIOR_MASS_AT_OR_ABOVE_THE_REPORTS:.0%} of its mass at or above the "
            f"nine the reports reach, because where the reports stop bounds the evidence and not the "
            f"drug -- and the remaining quarter below nine, because a course stopped early for a "
            f"reason of the animal's is not excluded either"),
        "what_it_is_not": (
            "ONE SUBJECT SUPPORTS NO RATE. Neither figure above is a measurement. Each is the share of "
            "a SWEPT depth prior that supplies the burden, one read at the single window anyone has "
            "run and one read under a prior over that window. Reporting either as what the drug does "
            "would be the defect this line has corrected five times tonight."),
        "the_governing_quantity": (
            f"The forward half of this line turns on this number more than on any other. It moves the "
            f"row from {at_the_reports:.0%} to {under_the_prior:.0%} on its own, with the depth prior "
            f"untouched, and a factor of two in it spans impossible to nearly certain."),
    }
