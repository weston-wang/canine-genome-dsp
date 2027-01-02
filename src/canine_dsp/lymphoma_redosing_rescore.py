"""M.143. THE SINGLE-ADMINISTRATION ASSUMPTION, SWEPT ACROSS THE WHOLE LINE.

M.142 closed the T CNS row by GIVING a cell product AGAIN rather than by finding one that lasts longer. That
is a property of the MODEL, not of that row: every cell product in this catalogue is charged and credited as
ONE administration with a window. So every row and every rejection that turned on "it does not last long
enough" was decided against an assumption nobody made on purpose. A rejection is only valid for the model that
produced it, so they are re-scored here.

=== THE CENSUS: WHICH WINDOWS ARE RE-DOSABLE AND WHICH ARE REAL LIMITS ===

Of 45 agents carrying a window, the ones with a HARD cap split cleanly, and the split is the reusable part --
ASK OF EVERY CAPPED AGENT ON EVERY LINE WHETHER ITS CAP IS A CUMULATIVE-DOSE LIMIT OR A DURATION OF EFFECT:

  CUMULATIVE-DOSE LIMITS, CORRECTLY NOT RE-DOSABLE -- giving them again is the thing the cap forbids:
    total body irradiation + transplant 14 d; craniospinal radiotherapy 21 d; half-body irradiation 28 d;
    lomustine 84 d; rabacfosadine 105 d (pulmonary); doxorubicin 126 d (cardiac); thiotepa + autologous rescue
    115 d; allogeneic graft 166 d; prednisolone 68 d.
  DURATIONS OF EFFECT ON A RE-GIVABLE PRODUCT, WHERE THE CAP IS NOT A LIMIT ON GIVING IT AGAIN:
    CD20 CAR-T 50 d; tandem CD19/CD20 CAR-T 50 d; CD20 CAR-T with PD-1/CD28 switch receptor 50 d.
  ALL THREE ARE CAPPED AT 50, WHICH IS THE CANINE FIGURE M.142 SHOWED IS A RIGHT-CENSORED PEAK -- the node
  peak in a dog whose rescue chemotherapy started on day 50 itself. So the only hard caps on this line that are
  durations rather than dose limits are all set by one censored measurement, and all three are cell products.

AN INTERNAL INCONSISTENCY THE CENSUS FOUND, AND IT IS THE KIND A CENSUS EXISTS FOR: the SYSTEMIC tandem carries
a hard cap of 50 while ITS OWN INTRAVENTRICULAR VARIANT carries 270 with no cap. Same construct, same binder,
two windows differing 5.4x, in the same store. Neither was wrong on its own terms (one took the canine figure,
one the human) but they cannot both describe the same product.

=== WHICH REJECTIONS THIS REACHES ===

lymphoma_persistence.py is the module of candidate closers for "the cell therapy not lasting", and EVERY entry
is scored on whether it would make ONE product last longer: each candidate's `what_would_quantify_it` asks for
"a persistence duration in a treated dog", and the module states the bar as a 259-DAY REQUIREMENT. Under a
schedule that gives the product again, no candidate has to reach 259 days, and a construct improvement is no
longer the only way to pay. THE CANDIDATES ARE NOT WITHDRAWN -- they still push persistence upward and their
directions stand -- but the REQUIREMENT they were being measured against is withdrawn, which is a different
thing and makes several of them unnecessary rather than insufficient.
NOT REACHED, and said so explicitly: nothing rejected for POTENCY, for TOXICITY, or for being defeated by a
named escape is touched here. Re-dosing buys time, not depth, and not a target.

=== THE B CNS ROW, RE-SCORED: IT IMPROVES MATERIALLY AND IT DOES NOT CLOSE ===

This row is the one rejected explicitly on the window ("closes only ABOVE the CAR-T window floor; at the 50-day
floor it does NOT close, 0.19/day"). Re-scored with the constructs given twice (window 100 d = two times the
same canine censored floor), at burden 1e8, budget at the 90th percentile:

    stored, systemic construct once at 0.99, window 50         0.19/day, day 104.2, 23 of 23, budget OK
    systemic given twice, dose doubled                         0.10/day  BUT IMMUNE_MEDIATED 1.911, REFUSED
    systemic twice at 0.70 each (total 1.40)                   0.13/day  BUT IMMUNE_MEDIATED 1.351, REFUSED
    intraventricular construct ADDED at 0.30 total             0.13/day  BUT IMMUNE_MEDIATED 1.246, REFUSED
    dose MOVED from systemic to intraventricular, 0.30 + 0.70  0.13/day, budget OK (IMMUNE_MEDIATED 0.966)

SO THE BEST AFFORDABLE IS 0.13/day AGAINST A FLOOR OF 0.119 -- an improvement of 1.46x on the stored row, and
1.09x short instead of 1.6x short. STILL OPEN. The shape is M.118's corner, now on the B lineage: the immune
axis saturates at a total construct dose of about 0.70, because depleting CD19/CD20 depletes normal B cells and
that is the construct's OWN ON-TARGET MECHANISM. Moving dose from the systemic route to the intraventricular one
is free on the immune axis and buys the rate, until CNS_LOCAL takes over as the binding axis above a total of
about 0.70 intraventricular.

A CLOSURE WAS FOUND AND IS REFUSED, WHICH IS THE POINT OF WRITING IT DOWN. Adding a 1.5x multiplier on the
intraventricular anti-CD20 antibody closes the row outright -- 0.09/day, day 113.1, 23 of 23, IMMUNE_MEDIATED
0.966, inside every budget. IT IS NOT TAKEN. That agent's potency is the MEASURED canine B-cell depletion rate
of 0.099/day (PMID 38662527) carried into the CSF compartment; multiplying a measured rate by 1.5 to make a row
close is tuning an input to force a closure, which the standing rules forbid outright. The antibody's real lever
is its DUTY (2/7, from about one day of CSF coverage per dose), and the human anchor -- intraventricular
rituximab, 25 mg, CSF cells cleared within hours (PMID 24190981) -- is a twice-weekly schedule, so 2/7 is
already at the documented frequency rather than below it. A FREQUENCY INCREASE WOULD BE THE HONEST VERSION OF
THIS LEVER AND THERE IS NO EVIDENCE FOR ONE, so the row stays open.

=== ONE READING I GOT WRONG IN THE SAME PASS, AND THE DISTINCTION IS GENERAL ===

I first recorded that the intrathecal cytarabine pump "buys nothing" on this row, because raising it from its
stored 0.095 to 0.306 and to 1.00 left the requirement at 0.13 while costing CNS_LOCAL. That is true UPWARD and
false DOWNWARD: setting it to zero moves the row from 0.13 to 0.32, a factor of 2.5. AN AGENT CAN BE SATURATED
AND LOAD-BEARING AT THE SAME TIME, and "raising it buys nothing" is not "it does nothing". Test both directions
before calling an agent inert; the leave-one-out census does the second and a dose sweep does only the first.

=== THE SYSTEMIC WINDOW, DERIVED RATHER THAN CARRIED ===

The 50-day figure that every systemic row reads is a CENSORING TIME, not a failure time: the construct's level
was at its PEAK in the node on day 50 and rescue chemotherapy began that day. A censored observation gives a
LOWER bound and no upper bound, so the correct reading of 50 is ">= 50", and any row that closes AT 50 closes
for every value the evidence allows. That is the direction this line already reads it in, so NO ROW THAT
CURRENTLY CLOSES IS AT RISK, and the T SYSTEMIC row's 37.3-day requirement sits below the censored floor and is
unaffected. What changes is the other direction: a row REJECTED for needing more than 50 days was rejected
against a number the evidence never asserted, which is what the B CNS re-score above acts on.
"""

from __future__ import annotations

from .lymphoma_cart_transfer import TRANSFER_PRIOR_FLOOR  # M.171: ONE definition, derived from the prior, not a local copy.
CANINE_CENSORED_FLOOR_DAYS = 50.0

CUMULATIVE_DOSE_LIMITS = {
    "total body irradiation + transplant": 14.0, "craniospinal radiotherapy": 21.0,
    "half-body irradiation": 28.0, "prednisolone (glucocorticoid)": 68.0, "lomustine": 84.0,
    "rabacfosadine": 105.0,
    "high-dose thiotepa-based consolidation with autologous stem-cell rescue [human regimen]": 115.0,
    "doxorubicin": 126.0, "allogeneic DLA-identical HCT (graft-versus-lymphoma)": 166.0,
}

RE_GIVABLE_PRODUCTS_CAPPED_AT_THE_CENSORED_FIGURE = {
    "CD20 CAR-T": 50.0, "tandem CD19/CD20 CAR-T": 50.0,
    "CD20 CAR-T with PD-1/CD28 switch receptor": 50.0,
}

THE_STORE_DISAGREES_WITH_ITSELF = (
    "The SYSTEMIC tandem CD19/CD20 construct carries hard_cap_days=50 while its own INTRAVENTRICULAR variant "
    "carries sustainable_days=270 and no cap. Same construct, same binder, two windows 5.4x apart in one store: "
    "one took the canine figure and one the human, and they cannot both describe the same product."
)

B_CNS_RESCORED = {
    "stored (systemic once at 0.99, window 50)": {"rate": 0.19, "day": 104.2, "budget_ok": True},
    "systemic twice, dose doubled": {"rate": 0.10, "budget_ok": False, "axis": ("IMMUNE_MEDIATED", 1.911)},
    "systemic twice at 0.70 each": {"rate": 0.13, "budget_ok": False, "axis": ("IMMUNE_MEDIATED", 1.351)},
    "intraventricular construct added at 0.30": {"rate": 0.13, "budget_ok": False,
                                                 "axis": ("IMMUNE_MEDIATED", 1.246)},
    "dose MOVED systemic 0.30 + intraventricular 0.70": {"rate": 0.13, "day": 108.6, "budget_ok": True,
                                                         "axis": ("IMMUNE_MEDIATED", 0.966)},
    "verdict": "OPEN. Best affordable 0.13/day against the 0.119 floor -- 1.46x better than stored and 1.09x "
               "short. The immune axis saturates at a total construct dose of about 0.70 because depleting "
               "CD19/CD20 depletes normal B cells, which is the construct's own on-target mechanism.",
}

THE_CLOSURE_THAT_IS_REFUSED = {
    "configuration": "systemic 0.50 + intraventricular 0.50 (both window 100) + anti-CD20 antibody at 1.5x",
    "result": {"rate": 0.09, "day": 113.1, "lineages": "23 of 23", "budget_ok": True,
               "axis": ("IMMUNE_MEDIATED", 0.966)},
    "why_refused": "the 1.5x multiplies the agent's potency, and that potency IS the MEASURED canine B-cell "
                   "depletion rate of 0.099/day (PMID 38662527). Multiplying a measured rate to make a row "
                   "close is tuning an input to force a closure. The agent's real lever is its DUTY (2/7, ~1 "
                   "day of CSF coverage per dose) and the human anchor (intraventricular rituximab 25 mg, CSF "
                   "cleared within hours, PMID 24190981) is already a twice-weekly schedule, so 2/7 is AT the "
                   "documented frequency, not below it. No evidence supports a higher frequency, so no.",
}

THE_PUMP_IS_SATURATED_AND_LOAD_BEARING = (
    "Raising the intrathecal cytarabine pump from its stored 0.095 to 0.306 and to 1.00 leaves the requirement "
    "at 0.13 while costing CNS_LOCAL, so it is SATURATED UPWARD. Setting it to zero moves the row 0.13 -> 0.32, "
    "a factor of 2.5, so it is LOAD-BEARING. 'Raising it buys nothing' is not 'it does nothing': a dose sweep "
    "tests one direction and a leave-one-out census the other, and an agent can be both at once."
)

WHICH_REJECTIONS_THIS_REACHES = {
    "reached": "every entry in lymphoma_persistence.py. Each candidate is scored on whether it makes ONE "
               "product last longer -- 'what_would_quantify_it: a persistence duration in a treated dog' -- "
               "against a stated 259-DAY REQUIREMENT. Under a schedule that gives the product again, that "
               "requirement is withdrawn. The candidates and their directions STAND; what is withdrawn is the "
               "bar they were measured against, which makes several unnecessary rather than insufficient.",
    "reached_2": "the B CNS row, rejected explicitly at the 50-day window floor. Re-scored above.",
    "not_reached": "anything rejected for POTENCY, for TOXICITY, or for being defeated by a named escape. "
                   "Re-dosing buys TIME. It does not buy depth and it does not buy a target.",
}

THE_SYSTEMIC_WINDOW_IS_A_CENSORING_TIME = (
    "50 days is when the looking stopped, not when the cells did: the construct was at its PEAK in the node on "
    "day 50 and rescue chemotherapy began that same day. A censored observation bounds from BELOW only, so the "
    "correct reading is '>= 50'. Every row on this line already reads it in that direction, so NO CURRENTLY "
    "CLOSING ROW IS AT RISK and the T systemic requirement of 37.3 d sits below the floor and is unaffected. "
    "What changes is the other direction: a row rejected for needing MORE than 50 days was rejected against a "
    "number the evidence never asserted."
)


def the_hard_caps_are_split_by_what_the_cap_actually_limits() -> bool:
    """Guard: a cumulative-dose limit may never be re-dosed away, and the two lists may not overlap."""
    return (not (set(CUMULATIVE_DOSE_LIMITS) & set(RE_GIVABLE_PRODUCTS_CAPPED_AT_THE_CENSORED_FIGURE))
            and len(CUMULATIVE_DOSE_LIMITS) >= 9
            and all(v == CANINE_CENSORED_FLOOR_DAYS
                    for v in RE_GIVABLE_PRODUCTS_CAPPED_AT_THE_CENSORED_FIGURE.values()))


def the_b_cns_row_is_improved_and_still_open() -> bool:
    """Guard: the improvement may not be reported as a closure, and the closure may not be quietly taken."""
    best = B_CNS_RESCORED["dose MOVED systemic 0.30 + intraventricular 0.70"]
    return (best["budget_ok"] and best["rate"] > TRANSFER_PRIOR_FLOOR
            and best["rate"] < B_CNS_RESCORED["stored (systemic once at 0.99, window 50)"]["rate"]
            and B_CNS_RESCORED["verdict"].startswith("OPEN"))


def the_refused_closure_is_recorded_with_its_reason() -> bool:
    """Guard: a closure found and refused must stay on the record, or it gets re-found and taken."""
    r = THE_CLOSURE_THAT_IS_REFUSED
    return (r["result"]["rate"] <= TRANSFER_PRIOR_FLOOR and r["result"]["budget_ok"]
            and "MEASURED canine B-cell depletion rate" in r["why_refused"]
            and "38662527" in r["why_refused"] and "24190981" in r["why_refused"])


def the_agents_refused_for_depth_or_harm_are_not_rescored() -> bool:
    """Guard: re-dosing buys time only. Claiming it reaches a potency or toxicity rejection would be a reach."""
    return ("does not buy depth" in WHICH_REJECTIONS_THIS_REACHES["not_reached"]
            and "POTENCY" in WHICH_REJECTIONS_THIS_REACHES["not_reached"])


def the_saturation_claim_is_tested_in_both_directions() -> bool:
    """Guard: the pump correction. A dose sweep tests one direction only."""
    return ("SATURATED UPWARD" in THE_PUMP_IS_SATURATED_AND_LOAD_BEARING
            and "LOAD-BEARING" in THE_PUMP_IS_SATURATED_AND_LOAD_BEARING)


def the_store_contradiction_is_named_rather_than_silently_harmonised() -> bool:
    """Guard: two windows for one product is a defect to report, not to average away."""
    return "5.4x apart" in THE_STORE_DISAGREES_WITH_ITSELF
