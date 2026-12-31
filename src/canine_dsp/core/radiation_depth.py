"""The radiation course the programme pays for, credited with the depth it removes.

WHAT WAS LOST. The programme of record is resection, then a fractionated radiation course, then the
drug phase (`net_survival.PROGRAMME_OF_RECORD`). The course is charged in the mortality ledger: ten
fractions, ten anaesthetics, 0 deaths of 57 (PMID 35775129). But the reach-zero arithmetic written on
2026-12-31 (`log_kill`, `escape_by_escape`) starts from the residual after the operation and counts
drugs only. The radiation course was paid for and credited with nothing. The catalogue carries it as
a RATE, 0.30/day at a duty of 21/365, which is the form a one-time intervention disappears in: the
defect `the_objective_cannot_see_depth` names for the optimiser, here in the arithmetic itself.

WHAT THE ORIGINAL WORK SAID. Commit b6d9c80 (2026-08-23, `maintenance_durability.py`) recorded it:
"Local brain CONTROL is clinical, not modelled: 37 Gy radiation cleared an intracranial HS lesion in
a PREDISPOSED breed (Pembroke Welsh Corgi)" and "the real-world HS brain failure mode is named and
it is NOT local regrowth", with the spinal fluid as the compartment left open. The brain-row audit of
2026-12-31 (commit 1161dd8) read the ledger modules and missed this one.

THE CASE, READ IN FULL (PMID 34556593, DOI 10.1292/jvms.21-0206). A 9-year-old spayed Pembroke
Welsh Corgi, 16.5 kg: this line's fixed patient. An intracranial mass of 22 x 14 x 16 mm, NOT
operated on. Prednisolone, then 1 x 5 Gy and 4 x 8 Gy once weekly, 37 Gy. Complete disappearance on
imaging at day 94. At necropsy on day 164, 121 days after the last fraction: "Within the irradiated
area, no tumor was observed", with partial encephalomalacia attributed to delayed radiation toxicity.
The dog died of nodules along the ventricles, spread through the spinal fluid, with no disease
outside the skull. One dog. It is an anchor and a bound, not a rate.

A depth from radiation is a CELLS-LOST depth by construction: a cell that cannot divide again is the
endpoint a radiation dose is defined by, and histological absence in the field is its measurement.
"""

from __future__ import annotations

import math

from . import escape_by_escape as ebe
from . import the_dose_lever as dose
from . import the_marrow_graft_restored as graft

LN10 = math.log(10.0)

#: Ratio of the linear to the quadratic term. A CLASS ASSUMPTION, the conventional value for tumour
#: and early-responding tissue, labelled as one. It sets how much a larger fraction adds.
ALPHA_OVER_BETA_GY = 10.0

#: (fractions, Gy per fraction) for each course. The first is the programme of record and the one
#: whose harm is charged: no severe late effect in 57 dogs (PMID 35775129, a randomised trial).
COURSE_OF_RECORD = ((10, 4.0),)
#: The course the anchoring case received (PMID 34556593). Its late effect on normal brain is larger
#: than the course of record's and the case showed encephalomalacia, so it is used ONLY to read the
#: case and is not proposed.
COURSE_IN_THE_CASE = ((1, 5.0), (4, 8.0))

#: Days the course of record occupies, during which surviving cells regrow at the site's bar.
COURSE_DAYS = 12.0
GROWTH_PER_DAY = 0.055

#: The case, as measured.
CASE_MASS_MM = (22.0, 14.0, 16.0)
CASE_DAYS_FROM_LAST_FRACTION_TO_NECROPSY = 164 - 43
#: Cells per cubic centimetre, this line's convention (1.1 cm3 is nine logs).
CELLS_PER_CM3 = 1e9 / 1.1
#: The smallest in-field deposit a sectioned necropsy would have found. NOT MEASURED; a stated
#: prior, swept over two decades.
NECROPSY_DETECTS_CELLS = (1e4, 1e6)


def biologically_effective_dose(course) -> float:
    return sum(n * d * (1.0 + d / ALPHA_OVER_BETA_GY) for n, d in course)


def logs_removed(alpha_per_gy: float, course=COURSE_OF_RECORD) -> float:
    return alpha_per_gy * biologically_effective_dose(course) / LN10


def what_the_case_bounds() -> dict:
    """The radiosensitivity the one canine case implies, as a LOWER bound, swept over what is not
    measured: how small a deposit the necropsy would have found, and whether surviving cells regrew
    at the full rate or were held by the prednisolone the dog stayed on."""
    a, b, c = CASE_MASS_MM
    cells = math.pi / 6.0 * a * b * c / 1000.0 * CELLS_PER_CM3
    bed = biologically_effective_dose(COURSE_IN_THE_CASE)
    out = {}
    for detect in NECROPSY_DETECTS_CELLS:
        for label, g in (("regrowing at the full rate", GROWTH_PER_DAY), ("held by prednisolone", 0.0)):
            left_at_most = detect / math.exp(g * CASE_DAYS_FROM_LAST_FRACTION_TO_NECROPSY)
            logs = math.log10(cells / left_at_most)
            out[f"necropsy finds {detect:.0e} cells, survivors {label}"] = {
                "logs_removed_at_least": round(logs, 2),
                "alpha_per_gy_at_least": round(logs * LN10 / bed, 3)}
    alphas = [v["alpha_per_gy_at_least"] for v in out.values()]
    return {"cells_in_the_mass": f"{cells:.2e}", "dose_in_the_case_bed_gy": round(bed, 1),
            "readings": out, "alpha_at_least_range": (min(alphas), max(alphas)),
            "what_it_is": "one dog; a lower bound on one tumour, treated with prednisolone as well"}


def _prior_above(threshold: float) -> float:
    lo, hi = graft.ALPHA_PER_GY
    return round(min(1.0, max(0.0, (hi - threshold) / (hi - lo))), 3)


def brain_tissue() -> dict:
    """Brain tissue after the operation: the course of record, then the drugs at each measured dose.

    The radiosensitivity is the one unmeasured term, so the crossover is solved exactly and the
    share of its class prior above the crossover is reported as robustness, never as odds for a dog.
    """
    need = ebe.LOGS_AFTER_THE_OPERATION
    regrown = GROWTH_PER_DAY * COURSE_DAYS / LN10
    bed = biologically_effective_dose(COURSE_OF_RECORD)
    lo, hi = graft.ALPHA_PER_GY
    central = (lo + hi) / 2.0
    rows = {}
    for r in dose.along_the_measured_segment(n=200):
        if not r["measured_dose"]:
            continue
        for share, margin in r["margin_per_day_by_cells_lost_reading"].items():
            drug_logs = max(0.0, margin) * ebe.WINDOW_DAYS / LN10
            # a drug that does not hold cannot finish what radiation leaves: any survivor regrows
            from_radiation = need + regrown - drug_logs
            crossover = from_radiation * LN10 / bed
            rows[f"{r['mg_per_kg_per_day']} mg/kg, cells-lost share {share}"] = {
                "drug_margin_per_day": margin,
                "logs_the_drugs_remove": round(drug_logs, 2),
                "logs_radiation_must_remove": round(from_radiation, 2),
                "alpha_needed_per_gy": round(crossover, 3),
                "reaches_zero_at_the_central_radiosensitivity":
                    logs_removed(central) - regrown + drug_logs >= need,
                "robustness_in_the_class_prior": _prior_above(crossover),
            }
    return {
        "course": "10 x 4 Gy, the course the programme already pays for",
        "bed_gy": round(bed, 1),
        "logs_to_remove_after_the_operation": need,
        "logs_regrown_during_the_course": round(regrown, 2),
        "radiation_logs_across_the_class_prior": (round(logs_removed(lo), 2), round(logs_removed(hi), 2)),
        "radiation_logs_at_the_central_estimate": round(logs_removed(central), 2),
        "rows": rows,
        "dominant_unknown": "the radiosensitivity of this tumour's cells, a class prior with one "
                            "canine case bounding it from below",
        "the_case": what_the_case_bounds(),
    }


def the_spinal_fluid() -> dict:
    """The compartment the case died of. A field over the resection bed does not treat it.

    Not closed here. What is computed is the requirement a wider field would have to meet, so the
    next search is specific."""
    from . import full_ledger as fl

    need = ebe.LOGS_WITHOUT_AN_OPERATION
    lo, hi = graft.ALPHA_PER_GY
    central = (lo + hi) / 2.0
    injected = max(0.0, ebe.brain("fluid", 1.0, 1.0)["margin"]) * ebe.WINDOW_DAYS / LN10
    original = fl.ROUTE
    try:
        fl.ROUTE = "oral, systemic (the current best programme)"
        tablets = max(0.0, fl.margin_with_potency_penalty(1.0, fl.LEPTOMENINGEAL))
    finally:
        fl.ROUTE = original
    tablets *= ebe.WINDOW_DAYS / LN10
    bed_record = biologically_effective_dose(COURSE_OF_RECORD)

    def field(drug_logs: float) -> dict:
        must = need - drug_logs
        crossover = must * LN10 / bed_record
        return {"logs_the_drugs_remove": round(drug_logs, 2),
                "logs_the_field_must_remove": round(must, 2),
                "bed_gy_needed_across_the_class_prior": (round(must * LN10 / hi, 1),
                                                         round(must * LN10 / lo, 1)),
                "bed_gy_needed_at_the_central_radiosensitivity": round(must * LN10 / central, 1),
                "alpha_needed_if_the_field_carried_the_course_of_record": round(crossover, 3),
                "robustness_in_the_class_prior_at_that_dose": _prior_above(crossover)}

    return {
        "logs_to_remove": need,
        "in_hand_tablets_only": field(tablets),
        "forward_with_an_injectable_form_of_the_first_drug": field(injected),
        "course_of_record_bed_gy": round(bed_record, 1),
        "why_open": "reachable by a field that covers the ventricles and the spinal fluid spaces, "
                    "and not yet scored: the dose such a field can carry in a dog, and its harm to "
                    "marrow and cord, have not been read from a full paper",
        "evidence_it_is_the_failure": "PMID 34556593: death at day 164 from nodules along the "
                                      "ventricles, nothing outside the skull, nothing in the field",
    }


def the_other_two_ways_to_meet_the_bar() -> dict:
    """Wes: the bar is the disease removed as an end mode, and reaching zero by the last dose is one
    way to meet it. The other two, computed.

    (b) Something keeps killing after dosing stops. It meets the bar only if what persists out-kills
        regrowth on its own, since the drugs are gone.
    (c) A residual too small to regrow. A single surviving cell founds a regrowing clone with
        probability one minus the ratio of cell death to cell birth, so N survivors all die out with
        probability (death/birth)^N.
    """
    from . import catalogue as cat

    persisting = {a.name: a.potency for a in cat.agents_in(cat.LOCAL)
                  if getattr(a, "antigen_directed", False) and not getattr(a, "division_gated", True)}
    by_cell_loss = {}
    for loss in (0.5, 0.7, 0.9):
        cells_allowed = math.log(0.95) / math.log(loss)
        by_cell_loss[f"death is {loss:.0%} of birth"] = {
            "survivors_allowed_for_a_95_percent_chance_of_no_regrowth": round(cells_allowed, 2),
            "logs_this_takes_off_the_requirement": round(max(0.0, math.log10(cells_allowed)), 2)}
    return {
        "b_keeps_killing_after_dosing": {
            "what_it_must_do_alone_per_day": GROWTH_PER_DAY,
            "immune_agents_in_hand_and_their_asserted_kill_per_day": persisting,
            "meets_it": any(v >= GROWTH_PER_DAY for v in persisting.values()),
            "reading": "no immune agent in hand out-kills regrowth alone, and none has persistence "
                       "after dosing evidenced in this disease; a persisting cell product is a "
                       "forward construct and is scored on the forward track",
        },
        "c_a_residual_too_small_to_regrow": {
            "by_cell_loss": by_cell_loss,
            "reading": "fewer than one surviving cell at every cell-loss ratio swept, so this way "
                       "of meeting the bar is the same number as reaching zero; the strict reading "
                       "and the bar do not disagree through it",
        },
    }
