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
from .catalogue import GROWTH_PER_DAY  # declared once, in the leaf; see the note there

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


#: A whole-brain field measured in dogs: 5 x 4 Gy on consecutive days to the whole brain plus 2 mm,
#: ten dogs, no radiation side effect seen clinically or in four brains examined, survivors followed
#: a median of 1,033 days; none of the three early deaths was attributed to radiation (PMID
#: 37020978, DOI 10.3389/fvets.2023.1132736, read in full). The dogs had inflammatory brain disease,
#: not this tumour: the FIELD AND ITS HARM transfer, its effect on these cells is the class prior.
WHOLE_BRAIN_COURSE = ((5, 4.0),)

HOW_THE_WHOLE_BRAIN_FIELD_FITS = (
    "It is the first five fractions of the ten-fraction course the programme already pays for, given "
    "to the whole brain instead of the resection bed alone; the last five go to the bed. The bed "
    "still receives 10 x 4 Gy, the anaesthetic count does not change, and the whole brain receives "
    "20 Gy, below the 30 Gy whole-brain equivalent dose above which survival was poorer in 105 dogs "
    "treated with 10 x 4 Gy (PMID 41420297, ABSTRACT ONLY, so that threshold is a pointer and not a "
    "credited figure). It covers the ventricles and the fluid spaces inside the skull, which is "
    "where the anchoring case failed. IT DOES NOT COVER THE SPINE."
)

#: Logs of cells in the fluid spaces. Nine is a compartment with visible deposits that no operation
#: reduced. A dog with nothing visible there on imaging is below the imaging limit, which this line
#: puts one log under a visible mass; how far below is not measured, so it is swept.
FLUID_BURDEN_LOGS = {"visible deposits in the fluid spaces": (9.0,),
                     "nothing visible in the fluid spaces on imaging": (8.0, 6.0, 4.0)}


def the_fluid_inside_the_skull_with_a_whole_brain_field() -> dict:
    """The intracranial fluid spaces: whole-brain 5 x 4 Gy, then the tablets at each measured dose.

    Reported by stratum, the stratum being what imaging shows in the fluid spaces at presentation,
    which is observable before treatment. Within a stratum the crossover in the radiosensitivity is
    solved and its share of the class prior is robustness."""
    from . import full_ledger as fl

    bed = biologically_effective_dose(WHOLE_BRAIN_COURSE)
    regrown = GROWTH_PER_DAY * 6.0 / LN10
    lo, hi = graft.ALPHA_PER_GY
    central = (lo + hi) / 2.0
    out = {"field": "whole brain, 5 x 4 Gy", "bed_gy": round(bed, 1),
           "logs_removed_across_the_class_prior": (round(logs_removed(lo, WHOLE_BRAIN_COURSE), 2),
                                                   round(logs_removed(hi, WHOLE_BRAIN_COURSE), 2)),
           "logs_removed_at_the_central_estimate": round(logs_removed(central, WHOLE_BRAIN_COURSE), 2),
           "how_it_fits": HOW_THE_WHOLE_BRAIN_FIELD_FITS, "rows": {}}
    original = fl.ROUTE
    try:
        fl.ROUTE = "oral, systemic (the current best programme)"
        tablets = {}
        for mg, frac in ((100, 0.5), (150, 0.75), (200, 1.0)):
            for share in ebe.SHARES:
                tablets[(mg, share)] = fl.margin_with_potency_penalty(
                    1.0, fl.LEPTOMENINGEAL, mebendazole_share=share,
                    oral_level_multiple=dose.level_multiple(frac))
    finally:
        fl.ROUTE = original
    for stratum, burdens in FLUID_BURDEN_LOGS.items():
        for logs in burdens:
            for (mg, share), margin in tablets.items():
                drug_logs = max(0.0, margin) * ebe.WINDOW_DAYS / LN10
                must = logs + regrown - drug_logs
                crossover = must * LN10 / bed
                out["rows"][f"{stratum}, {logs:g} logs; tablets {mg} mg/kg, cells-lost share {share}"] = {
                    "logs_the_tablets_remove": round(drug_logs, 2),
                    "logs_the_field_must_remove": round(max(0.0, must), 2),
                    "alpha_needed_per_gy": round(max(0.0, crossover), 3),
                    "reaches_zero_at_the_central_radiosensitivity":
                        logs_removed(central, WHOLE_BRAIN_COURSE) >= must,
                    "robustness_in_the_class_prior": _prior_above(crossover)}
    return out


#: Axes searched for the spinal fluid on 2026-12-31, and what each returned. Languages: English
#: (PubMed), Japanese, Chinese, Korean (web); the three Asian-language searches returned the
#: anchoring case and no wider-field or intrathecal treatment of this disease.
AXES_SEARCHED_FOR_THE_FLUID = {
    "radiation field": "SCORED above: whole brain 5 x 4 Gy inside the course already paid for.",
    "oral dose": "SCORED above: the fluid level of the first drug rises 3.15-fold from 100 to 200 "
                 "mg/kg, so the tablets alone reach zero in the fluid at 200 mg/kg at a cells-lost "
                 "share of 1.0; the_dose_lever carries the harm (65% of harm priors inside the "
                 "budget at 150 mg/kg, 22% at 200).",
    "intrathecal injectable agent": "NOT CREDITED, FORWARD. Cytarabine with or without methotrexate "
        "into the cisterna magna is measured as a route in dogs (one seizure in 112 dogs and 8 cats, "
        "PMID 25041580, abstract only). No kill figure for either drug in these cells exists in any "
        "language searched; the one treated dog (lymphoma) relapsed at 3.5 weeks (PMID 37732143).",
    "another agent class": "NOT CREDITED. Dasatinib, 9-10 nM in two canine lines of this tumour "
        "(PMID 29490634, read in full): a 72 h viability reading with no death readout, so by this "
        "line's per-term rule it cannot carry depth until one is found.",
    "spinal field": "NOT SCORED. The whole-brain field stops at the skull; the spine is covered by "
                    "the tablets only.",
    "still to search": "direct infusion paid once, intra-arterial, an infused non-crossing agent "
                       "for the ultrasound sessions, a cell product that persists in the fluid.",
}


def the_spine_on_the_tablets_alone() -> dict:
    """The spinal fluid below the skull: no field reaches it in this programme, so tablets only.

    No canine series of a craniospinal field was found (PubMed, 2026-12-31), so none is scored.
    Reported as the largest burden, in logs, that each tablet dose takes to zero inside the window:
    a threshold, so no burden has to be assumed."""
    whole = the_fluid_inside_the_skull_with_a_whole_brain_field()["rows"]
    out = {}
    for key, row in whole.items():
        if key.startswith("visible deposits"):
            dose_and_share = key.split("; ", 1)[1]
            out[dose_and_share] = {"largest_burden_taken_to_zero_logs": row["logs_the_tablets_remove"],
                                   "cells": f"{10 ** row['logs_the_tablets_remove']:.1e}"}
    return out


AXES_SEARCHED_FOR_THE_FLUID["direct infusion into brain tissue"] = (
    "DOES NOT ADDRESS THIS COMPARTMENT. In dogs with spontaneous brain tumours the limit on "
    "infusion was leakage into the ventricular and subarachnoid spaces (PMID 20488958, abstract "
    "only): it fills tissue, which the radiation course already takes to zero, and what reaches "
    "the fluid is an uncontrolled intrathecal dose.")
AXES_SEARCHED_FOR_THE_FLUID["spinal field"] = (
    "NO CANINE SERIES FOUND of a craniospinal field (PubMed), so it is SCORED ON A TRANSFER in "
    "the_spinal_field, with its cord and marrow harm charged; the tablets alone are in "
    "the_spine_on_the_tablets_alone.")

AXES_SEARCHED_FOR_THE_FLUID["an agent that crosses on its own"] = (
    "NOT CREDITED, POINTER. Intravenous nimustine shrank an intracranial mass of this tumour in a "
    "castrated Pembroke Welsh Corgi, with regrowth by day 124 (PMID 39545189, abstract only): a "
    "response, which this line does not let carry depth. Vinorelbine, 7 of 18 responses as rescue "
    "(PMID 40260858, abstract only), the same class of evidence.")
AXES_SEARCHED_FOR_THE_FLUID["a cell product that persists in the fluid"] = (
    "FORWARD, NOTHING EVIDENCED IN DOGS. No canine report of a cell product given into the brain or "
    "its fluid with persistence measured (PubMed). The second way to meet the bar therefore has no "
    "evidenced agent at this site; the CD204 cell therapy stays on the forward list unscored here.")
AXES_SEARCHED_FOR_THE_FLUID["still to search"] = (
    "intra-arterial delivery; an infused non-crossing agent for the ultrasound sessions, which "
    "needs a drug with a death readout in these cells that does not cross alone.")


#: THE SPINAL FIELD, SCORED ON A TRANSFER RATHER THAN DROPPED. A craniospinal field is the same beam
#: carried down the cord; the kill per Gy is the class prior already used. What is specific to the
#: spine is its harm, and both figures are transfers, labelled:
#: - CORD. In beagles given 4 Gy fractions to 20 cm of thoracic cord the lowest total tested was 44 Gy
#:   and the dose injuring half was 56.9 Gy (PMIDs 1612954, 9572623, ABSTRACTS ONLY). 20 Gy and 40 Gy
#:   are both below the lowest dose tested, so no injury rate is measured at them; that is a bound
#:   from above on the dose, not a measured zero.
#: - MARROW. The share of a dog's active marrow lying in the vertebral column and sacrum is not
#:   published in a form found here; the adult human share is roughly 0.25-0.50 depending on which
#:   bones are counted, used as a CLASS TRANSFER and swept. Marrow in a 20 Gy field is taken as lost
#:   for the course (marrow progenitors die at one to two Gy per e-fold), so the field is charged to
#:   the marrow exactly as this line charges marrow the disease has consumed.
CORD_LOWEST_DOSE_TESTED_GY = 44.0
MARROW_IN_THE_SPINAL_FIELD = (0.25, 0.375, 0.50)
SPINAL_COURSES = {"5 x 4 Gy to brain and spine, then 5 x 4 Gy to the bed": ((5, 4.0),),
                  "10 x 4 Gy to brain and spine": ((10, 4.0),),
                  # the spine takes all ten sessions, the whole brain only the first five, the bed all
                  # ten: the whole brain stays at 20 Gy, so the unpriced 40 Gy whole-brain harm is
                  # not incurred; the fluid inside the skull then reads from the whole-brain table.
                  "10 x 4 Gy to the spine, 5 x 4 Gy to the whole brain, 10 x 4 Gy to the bed": ((10, 4.0),)}


def the_spinal_field() -> dict:
    """A craniospinal field: what it removes, and what it costs the marrow beside the tablets."""
    from . import optimise as op
    from .survivable import Organ
    from . import the_dose_lever as lever

    lo, hi = graft.ALPHA_PER_GY
    central = (lo + hi) / 2.0
    spine = the_spine_on_the_tablets_alone()
    out = {}
    for name, course in SPINAL_COURSES.items():
        total = sum(n * d for n, d in course)
        field_logs = logs_removed(central, course)
        rows = {}
        for mg, frac in ((100, 0.5), (150, 0.75), (200, 1.0)):
            marrow_from_drugs = op.organ_loads(lever._x(frac))[Organ.MARROW]
            rows[f"tablets {mg} mg/kg"] = {
                "largest_burden_taken_to_zero_logs_by_cells_lost_reading": {
                    s: round(field_logs + spine[f"tablets {mg} mg/kg, cells-lost share {s}"]
                             ["largest_burden_taken_to_zero_logs"], 2) for s in ebe.SHARES},
                "marrow_load_from_the_drugs": round(marrow_from_drugs, 3),
                "marrow_load_with_the_field": {f: round(marrow_from_drugs + f, 3)
                                               for f in MARROW_IN_THE_SPINAL_FIELD},
                "inside_the_marrow_budget": {f: marrow_from_drugs + f <= 1.0
                                             for f in MARROW_IN_THE_SPINAL_FIELD}}
        out[name] = {"logs_the_field_removes_at_the_central_radiosensitivity": round(field_logs, 2),
                     "total_gy": total, "below_the_lowest_cord_dose_tested": total < CORD_LOWEST_DOSE_TESTED_GY,
                     "rows": rows}
    out["with_the_marrow_graft"] = (
        "A graft replaces the marrow, so the field's marrow charge leaves the organ budget and is paid "
        "once as the graft's own treatment death, which this line derived as 0.43 for a dog with a "
        "brain mass in remission (the_marrow_graft_restored). The pairing is the same one total-body "
        "conditioning already is: the conditioning dose would itself irradiate the whole spine.")
    return out

AXES_SEARCHED_FOR_THE_FLUID["intra-arterial delivery"] = (
    "DOES NOT ADDRESS THE OPEN COMPARTMENT, NOT CREDITED. It raises first-pass exposure in the "
    "tissue fed by the injected artery, which the radiation course already takes to zero; the "
    "fluid is fed by secretion from plasma and gains nothing from the first pass. One canine "
    "report in spontaneous brain tumours was found and is unread (PMID 9576256).")
AXES_SEARCHED_FOR_THE_FLUID["still to search"] = (
    "an infused non-crossing agent for the ultrasound sessions, which needs a drug with a death "
    "readout in these cells that does not cross alone; none is in hand.")
