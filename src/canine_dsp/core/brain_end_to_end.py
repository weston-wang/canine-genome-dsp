"""The brain site scored as one programme, end to end, with every one-time cost in the ledger.

Operation, then radiation in three nested fields (the bed, the whole brain, the spine), then the
tablets at the current 100 mg/kg, with and without a marrow graft. Every brain row is read at once
and the verdict is on the whole thing.

WHICH ROUTE TO THE BAR: every row here closes, where it closes, by cells reaching zero on or before
the last dose. The radiation and the graft are paid once at the start and the tablets run on behind
them. Nothing is credited to a mechanism that keeps killing after dosing: the graft's immune effect
is that kind of mechanism and has no measurement in this disease, so it is carried at zero.

THE WHOLE-BRAIN DOSE IS PRICED, NOT CAVEATED. In 105 dogs given 10 x 4 Gy for brain tumours, a
whole-brain equivalent dose above 30 Gy went with a hazard of death 1.72 to 2.22 times higher
(median 12.2 against 24.1 months; PMID 41420297, DOI 10.1111/vco.70038, read in full). The paper did
not record causes of death, so this is an association and is charged in full as if it were all harm:
an upper bound on the charge. Those dogs had other tumours; the brain is the same organ, so the harm
transfers and is labelled a transfer.
"""
from __future__ import annotations

import math
import random

from . import escape_by_escape as ebe
from . import net_survival as ns
from . import radiation_depth as rd
from . import the_marrow_graft_restored as graft

LN10 = math.log(10.0)
#: Equivalent uniform dose exponent and threshold, from the 105-dog analysis.
GEUD_EXPONENT = 4.0
WHOLE_BRAIN_GEUD_THRESHOLD_GY = 30.0
HAZARD_RATIO_ABOVE_THE_THRESHOLD = (1.72, 2.22)
MEDIAN_DAYS_BELOW_THE_THRESHOLD = 24.1 * 30.44
#: Share of the brain inside the full-dose bed field. Not a measurement of this dog; swept.
BED_SHARE_OF_THE_BRAIN = (0.05, 0.10, 0.15)
#: Whole-brain sessions out of the ten. Five is the course measured in dogs; ten is the whole axis.
WHOLE_BRAIN_SESSIONS = (5, 6, 10)
DOSE_PER_SESSION_GY = 4.0
TABLETS_MG_PER_KG = 100


def whole_brain_equivalent_dose(sessions: int, bed_share: float) -> float:
    """Equivalent uniform dose to the brain when the bed takes ten sessions and the rest `sessions`."""
    bed, rest = 10 * DOSE_PER_SESSION_GY, sessions * DOSE_PER_SESSION_GY
    a = GEUD_EXPONENT
    return (bed_share * bed ** a + (1.0 - bed_share) * rest ** a) ** (1.0 / a)


def _excess_death_from_the_brain_dose(sessions: int, horizon: float, rng: random.Random) -> float:
    worst = max(whole_brain_equivalent_dose(sessions, v) for v in BED_SHARE_OF_THE_BRAIN)
    if worst <= WHOLE_BRAIN_GEUD_THRESHOLD_GY:
        return 0.0
    base = math.log(2.0) / MEDIAN_DAYS_BELOW_THE_THRESHOLD
    hr = rng.uniform(*HAZARD_RATIO_ABOVE_THE_THRESHOLD)
    return 1.0 - math.exp(-(hr - 1.0) * base * horizon)


def _alive(sessions: int, with_graft: bool, n: int = 8_000, seed: int = 53) -> dict:
    """Alive at each horizon IF the programme clears, against standard care. The price, not the kill."""
    episodes = tuple(ns.PROGRAMME_OF_RECORD)
    if with_graft:
        episodes += (graft.BY_DISEASE_STATE["in remission at transplant"],)
    out = {}
    for h in ns.WITHIN_A_YEAR_GRID:
        rng = random.Random(seed)
        ours = soc = dead = 0.0
        for _ in range(n):
            d = ns.treatment_death(episodes, rng, True, h)
            d = 1.0 - (1.0 - d) * (1.0 - _excess_death_from_the_brain_dose(sessions, h, rng))
            ours += 1.0 - d
            dead += d
            soc += ns.standard_of_care_survival(rng, h)
        out[int(h)] = {"alive_if_it_clears": round(ours / n, 3), "treatment_death": round(dead / n, 3),
                       "net_against_standard_care": round((ours - soc) / n, 3)}
    return out


def the_whole_programme() -> dict:
    """Every brain row at once, per whole-brain option, with and without the graft."""
    from . import optimise as op
    from . import the_dose_lever as lever
    from .survivable import Organ

    lo, hi = graft.ALPHA_PER_GY
    central = (lo + hi) / 2.0
    regrown = rd.GROWTH_PER_DAY * 6.0 / LN10
    tablets = {s: rd.the_spine_on_the_tablets_alone()[
        f"tablets {TABLETS_MG_PER_KG} mg/kg, cells-lost share {s}"]["largest_burden_taken_to_zero_logs"]
        for s in ebe.SHARES}
    marrow_from_drugs = op.organ_loads(lever._x(TABLETS_MG_PER_KG / 200.0))[Organ.MARROW]
    room = 1.0 - marrow_from_drugs

    def clears_up_to(sessions: int) -> dict:
        field = rd.logs_removed(central, ((sessions, DOSE_PER_SESSION_GY),))
        return {s: round(field + t - regrown, 2) for s, t in tablets.items()}

    tissue = rd.brain_tissue()
    out = {"tablets_mg_per_kg": TABLETS_MG_PER_KG,
           "route_to_the_bar": "every row: cells reach zero on or before the last dose",
           "brain_tissue": {"field": "the bed, 10 sessions", "logs_to_remove": ebe.LOGS_AFTER_THE_OPERATION,
                            "clears_up_to_logs_by_cells_lost_reading": clears_up_to(10),
                            "detail": {k: v for k, v in tissue.items() if isinstance(v, (int, float, bool))}},
           "the_spine": {"field": "the spine, 10 sessions",
                         "clears_up_to_logs_by_cells_lost_reading": clears_up_to(10)},
           "marrow": {"load_from_the_drugs": round(marrow_from_drugs, 3),
                      "largest_fraction_of_marrow_in_the_spinal_field_that_fits": round(room, 3),
                      "fits_at_each_swept_marrow_fraction": {f: f <= room for f in rd.MARROW_IN_THE_SPINAL_FIELD},
                      "needs_the_graft": "ONLY IF the spine holds more than that share of the active "
                                         "marrow; below it the programme closes without a graft."},
           "by_whole_brain_sessions": {}}
    for k in WHOLE_BRAIN_SESSIONS:
        doses = [round(whole_brain_equivalent_dose(k, v), 1) for v in BED_SHARE_OF_THE_BRAIN]
        out["by_whole_brain_sessions"][k] = {
            "whole_brain_equivalent_dose_gy_across_bed_fractions": doses,
            "above_the_threshold": max(doses) > WHOLE_BRAIN_GEUD_THRESHOLD_GY,
            "fluid_inside_the_skull_clears_up_to_logs_by_cells_lost_reading": clears_up_to(k),
            "without_the_graft": _alive(k, False),
            "with_the_graft": _alive(k, True)}
    return out


#: THE ULTRASOUND SESSIONS ARE PAID FOR AND NOW BUY NOTHING. The audit removed their gain for a drug
#: taken by mouth every day (delivery_budget.time_averaged_log_effect), and no infused agent is in
#: hand for them to carry. Their anaesthetics and their own risk stayed in the mortality ledger.
#: A modality in the harm ledger and absent from the kill calculation is dropped, with this reason.
NO_LONGER_GIVEN = ns.NO_LONGER_GIVEN  # the ledger itself now drops them; kept for the comparison

#: The burden in the fluid when nothing is visible. Eight logs is NOT a measurement: it is this
#: line's imaging limit (one log under a visible 9-log mass, log_kill), so it is a bound from above.
#: Read at the bound it overstates every dog. Carried as a prior uniform in logs from one cell to
#: the bound, which puts all its mass below it; the share is robustness over an input, and the
#: burden also differs between dogs in a way nothing observable names, which is said and not hidden.
UNSEEN_BURDEN_LOGS = (0.0, 8.0)


def where_the_treatment_death_comes_from(n: int = 20_000, seed: int = 5) -> dict:
    """Each source of treatment death at one year on its own denominator, then three programmes."""
    def death(episodes, marizomib=True):
        rng = random.Random(seed)
        return sum(ns.treatment_death(episodes, rng, marizomib, 365.0) for _ in range(n)) / n

    # read the ledger AS IT STOOD, so the decomposition still shows what the sessions cost
    record = tuple(ns.PROGRAMME_AS_IT_READ_WITH_THE_ULTRASOUND)
    each = {e.name: {"alone": round(death((e,), False), 3),
                     "denominator": f"{e.deaths} of {e.cohort}" if e.cohort else "per-episode range",
                     "times": e.times, "still_given": e.name not in NO_LONGER_GIVEN} for e in record}
    each["marizomib"] = {"alone": round(death((), True), 3), "denominator": "range", "times": 1,
                         "still_given": True}
    given = tuple(e for e in record if e.name not in NO_LONGER_GIVEN)
    no_operation = tuple(e for e in given if "craniotomy" not in e.name)
    return {"each_source": each,
            "programme_of_record_as_it_read": round(death(record), 3),
            "programme_of_record": round(death(tuple(ns.PROGRAMME_OF_RECORD)), 3),
            "what_the_two_corrections_did": (
                "dropping the ultrasound sessions lowers the charge and counting an anaesthetic per "
                "fraction over all three radiation fields raises it; the second is the larger, so the "
                "corrected ledger charges MORE than the one it replaces"),
            "without_the_ultrasound_sessions": round(death(given), 3),
            "without_the_ultrasound_sessions_or_the_operation": round(death(no_operation), 3)}


def without_the_operation() -> dict:
    """What skipping the operation costs: the radiosensitivity the bed field then needs.

    The anchoring case was not operated on and its field held no tumour at necropsy, so this is a
    measured possibility and not a thought experiment; what it costs is margin in the one borrowed
    quantity."""
    lo, hi = graft.ALPHA_PER_GY
    bed = rd.biologically_effective_dose(rd.COURSE_OF_RECORD)
    regrown = rd.GROWTH_PER_DAY * 6.0 / LN10
    tablets = rd.the_spine_on_the_tablets_alone()[
        f"tablets {TABLETS_MG_PER_KG} mg/kg, cells-lost share 1.0"]["largest_burden_taken_to_zero_logs"]
    a, b_, c = rd.CASE_MASS_MM
    mass_logs = math.log10(math.pi / 6.0 * a * b_ * c * 1e6)   # 1e6 cells per cubic millimetre
    out = {}
    for name, logs in (("after the operation", ebe.LOGS_AFTER_THE_OPERATION),
                       ("no operation, a mass the size of the anchoring case", mass_logs)):
        for label, t in (("tablets killing", tablets), ("tablets only arresting", 0.0)):
            need = (logs + regrown - t) * LN10 / bed
            out[f"{name}; {label}"] = {
                "logs_to_remove": round(logs, 2), "alpha_needed_per_gy": round(need, 3),
                "robustness_in_the_class_prior": round(max(0.0, min(1.0, (hi - need) / (hi - lo))), 3)}
    return out


def the_fluid_inside_the_skull_cheaper_than_ten_sessions() -> dict:
    """Six whole-brain sessions with a modest rise in the tablets, against the unseen-burden prior."""
    from . import full_ledger as fl
    from . import optimise as op
    from . import the_dose_lever as lever
    from .survivable import Organ

    lo, hi = graft.ALPHA_PER_GY
    field = rd.logs_removed((lo + hi) / 2.0, ((6, DOSE_PER_SESSION_GY),)) - rd.GROWTH_PER_DAY * 6.0 / LN10
    top = UNSEEN_BURDEN_LOGS[1]
    out = {}
    original = fl.ROUTE
    try:
        fl.ROUTE = "oral, systemic (the current best programme)"
        for mg in (100, 125, 150):
            f = mg / 200.0
            row = {}
            for s in ebe.SHARES:
                m = fl.margin_with_potency_penalty(1.0, fl.LEPTOMENINGEAL, mebendazole_share=s,
                                                   oral_level_multiple=lever.level_multiple(f))
                clears = field + max(0.0, m) * ebe.WINDOW_DAYS / LN10
                row[s] = {"clears_up_to_logs": round(clears, 2),
                          "robustness_in_the_unseen_burden_prior": round(min(1.0, clears / top), 3)}
            marrow = op.organ_loads(lever._x(f))[Organ.MARROW]
            out[f"tablets {mg} mg/kg"] = {
                "by_cells_lost_reading": row, "marrow_load_from_the_drugs": round(marrow, 3),
                "largest_fraction_of_marrow_in_the_spinal_field_that_fits": round(1.0 - marrow, 3)}
    finally:
        fl.ROUTE = original
    out["forward"] = (
        "A senolytic given with the arrest raises the cells-lost reading towards 1.0 "
        "(arrest_then_senolytic, FORWARD, nothing credited): at 125 mg/kg that reading clears the "
        "whole prior. It adds platelet harm on the marrow axis, which the spinal field also loads.")
    return out


def the_operation_decided_by_net_survival() -> dict:
    """Operate or not, decided by who is alive and cleared, per presentation.

    Clearing depends on one borrowed quantity, the radiosensitivity. So the answer is given as bands
    of that quantity, which is exact, and then as the expectation over its prior, which is a
    statement about an input and is labelled so. Alive-and-cleared is against no treatment, under
    which this disease is not survived at a year (net_survival.UNTREATED_MEDIAN_DAYS, 3-22 days).

    WHAT THE NO-OPERATION ARM RESTS ON: one dog (PMID 34556593), unoperated, no tumour in the
    irradiated area at necropsy on day 164. One animal bounds the radiosensitivity from below; it
    does not measure how often an unoperated mass clears.

    WHAT SKIPPING IT CHANGES ELSEWHERE: only the brain-tissue row. The 6.5 logs is what the operation
    leaves in the bed; the fluid, the spine and every site outside the skull start from their own
    burdens and are not debulked by a craniotomy. It does depart from the entry condition the user
    set for the project (after debulking), so it is computed here and not adopted.
    """
    d = where_the_treatment_death_comes_from()
    alive_op = 1.0 - d["without_the_ultrasound_sessions"]
    alive_no = 1.0 - d["without_the_ultrasound_sessions_or_the_operation"]
    lo, hi = graft.ALPHA_PER_GY
    bed = rd.biologically_effective_dose(rd.COURSE_OF_RECORD)
    regrown = rd.GROWTH_PER_DAY * 6.0 / LN10

    def robust(logs: float) -> float:
        need = (logs + regrown) * LN10 / bed          # tablets counted as arresting only
        return max(0.0, min(1.0, (hi - need) / (hi - lo)))

    r_op = robust(ebe.LOGS_AFTER_THE_OPERATION)
    out = {"alive_at_a_year_if_it_clears": {"operated": round(alive_op, 3), "not operated": round(alive_no, 3)},
           "by_presentation": {}}
    a, b_, c = rd.CASE_MASS_MM
    case_logs = math.log10(math.pi / 6.0 * a * b_ * c * 1e6)
    for name, logs in (("disease in the fluid only, no mass", None),
                       ("a mass 5 mm across", math.log10(math.pi / 6.0 * 5 ** 3 * 1e6)),
                       ("a mass 10 mm across", math.log10(math.pi / 6.0 * 10 ** 3 * 1e6)),
                       ("a mass the size of the anchoring case", case_logs)):
        if logs is None:
            out["by_presentation"][name] = {
                "winner": "not operated", "by": round(alive_no - alive_op, 3),
                "why": "there is nothing for the operation to remove, so it adds only its death"}
            continue
        r_no = robust(logs)
        e_op, e_no = alive_op * r_op, alive_no * r_no
        out["by_presentation"][name] = {
            "logs_in_the_mass": round(logs, 2),
            "radiosensitivity_needed_per_gy": {"operated": round((ebe.LOGS_AFTER_THE_OPERATION + regrown) * LN10 / bed, 3),
                                               "not operated": round((logs + regrown) * LN10 / bed, 3)},
            "alive_and_cleared_over_the_prior": {"operated": round(e_op, 3), "not operated": round(e_no, 3)},
            "winner": "operated" if e_op > e_no else "not operated", "by": round(abs(e_op - e_no), 3)}
    # the mass at which the two arms are equal
    lo_l, hi_l = 3.0, 10.0
    for _ in range(60):
        mid = (lo_l + hi_l) / 2.0
        if alive_no * robust(mid) > alive_op * r_op:
            lo_l = mid
        else:
            hi_l = mid
    out["break_even_mass_mm_across"] = round((10 ** lo_l / 1e6 * 6.0 / math.pi) ** (1.0 / 3.0), 1)
    return out


def the_senolytic_on_the_fluid_row() -> dict:
    """FORWARD. The pairing on the one row it now decides: the fluid inside the skull.

    Solved, not sampled: the cells-lost reading at which six whole-brain sessions and the tablets
    clear the whole unseen-burden bound, then how much of the second drug's in-dish conversion has to
    be achieved IN THE FLUID to get there from each reading. Nothing carries the second drug in: the
    fluid sees the free level in blood, so what it achieves there is its own crossing, unmeasured,
    and for a drug more than 99% protein-bound the free level is small. The harm is platelets, on
    the marrow axis the spinal field also loads, so the room left for it is reported beside it."""
    from . import arrest_then_senolytic as sen
    from . import full_ledger as fl
    from . import optimise as op
    from . import the_dose_lever as lever
    from .survivable import Organ

    lo, hi = graft.ALPHA_PER_GY
    field = rd.logs_removed((lo + hi) / 2.0, ((6, DOSE_PER_SESSION_GY),)) - rd.GROWTH_PER_DAY * 6.0 / LN10
    target = UNSEEN_BURDEN_LOGS[1]
    dish = sum(sen.CONVERSION_IN_A_DISH) / 2.0
    out = {}
    original = fl.ROUTE
    try:
        fl.ROUTE = "oral, systemic (the current best programme)"
        for mg in (100, 125, 150):
            f = mg / 200.0

            def clears(share: float) -> float:
                m = fl.margin_with_potency_penalty(1.0, fl.LEPTOMENINGEAL, mebendazole_share=share,
                                                   oral_level_multiple=lever.level_multiple(f))
                return field + max(0.0, m) * ebe.WINDOW_DAYS / LN10

            if clears(1.0) < target:
                out[f"tablets {mg} mg/kg"] = {"closes_at_this_axis_ceiling": False,
                                              "clears_up_to_logs_at_the_ceiling": round(clears(1.0), 2)}
                continue
            a, b_ = 0.0, 1.0
            for _ in range(50):
                mid = (a + b_) / 2.0
                a, b_ = (a, mid) if clears(mid) >= target else (mid, b_)
            marrow = op.organ_loads(lever._x(f))[Organ.MARROW]
            out[f"tablets {mg} mg/kg"] = {
                "closes_at_this_axis_ceiling": True,
                "cells_lost_reading_needed": round(b_, 3),
                "in_dish_effect_needed_in_the_fluid": {
                    s: round(max(0.0, (b_ - s) / (1.0 - s)) / dish, 3) for s in sen.SHARE_RANGE},
                "marrow_room_left_for_its_platelet_harm": {
                    frac: round(max(0.0, 1.0 - marrow - frac), 3) for frac in rd.MARROW_IN_THE_SPINAL_FIELD}}
    finally:
        fl.ROUTE = original
    out["track"] = "FORWARD: nothing here enters the in-hand count"
    return out


#: RULED BY THE USER, 2027-01-01, on a card asking "Allow a no-operation arm when the disease is only
#: in the spinal fluid?": the option chosen reads "Fluid-only dogs skip it". It covers that
#: presentation and nothing wider: a dog with a mass is still operated on, whatever its size, and
#: the project's entry condition (after debulking) stands for every dog with a mass.
THE_OPERATION_BY_PRESENTATION = {
    "disease in the fluid only, no mass": "not operated",
    "a mass of any size": "operated",
}
