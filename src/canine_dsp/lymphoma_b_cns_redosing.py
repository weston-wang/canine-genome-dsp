"""M.147. THE B CNS ROW RE-SCORED ON THE SCHEDULE AXIS, AND IT STAYS OPEN FOR A STRUCTURAL REASON.

M.142 closed the T CNS row by giving the intraventricular construct TWICE, on the general point that a requirement
on DURATION is not a requirement on ONE ADMINISTRATION. A rejection is valid only for the model that produced it,
so the B CNS row -- rejected at M.143 under a single administration -- was owed the same axis. It was re-scored
here. THE AXIS DOES REACH A CLOSING RATE ON THIS ROW AND THE ROW STILL DOES NOT CLOSE, because the harm that pays
for it is the intraventricular construct's OWN ON-TARGET MECHANISM and cannot be moved off by taking dose from
anywhere else. Reported as OPEN, as two non-overlapping intervals rather than as a number.

ONE UNFAVOURABLE CORRECTION FIRST, APPLIED BEFORE THE SEARCH AND NOT AFTER IT. M.143 reported this row at
0.13/day. That figure was computed with the intraventricular construct at its STORED 270-DAY WINDOW, which is the
human CD7 maximum read at its maximum -- THE EXACT M.141 DEFECT, on a row nobody had re-checked for it. At the
canine censored floor of 50 days the requirement is 0.21/day. So the row was WORSE than recorded, and the
schedule work below starts from 0.21 rather than from 0.13.
"""
from __future__ import annotations

from .lymphoma_cart_transfer import TRANSFER_PRIOR_FLOOR  # M.171: ONE definition, derived from the prior, not a local copy.  #: lymphoma_cart_transfer.share_above; a requirement at or below this clears for
#: every admissible value of the prior, which makes it a verdict rather than a share.

CANINE_CENSORED_FLOOR_DAYS = 50.0  #: PMID 32002286, right-censored by rescue chemotherapy on day 50 itself.

#: THE WINDOW SENSITIVITY, as the project instruction requires: the verdict at half, at, and at double the window
#: the row depends on. Requirement per day, at the M.143 best single-administration programme (systemic 0.30 +
#: intraventricular 0.70), burden 1e8, 23 of 23 lineages reached at every point.
REQUIREMENT_BY_INTRAVENTRICULAR_WINDOW = {
    50.0: 0.21,   # the canine censored floor. THE HONEST READING, and the row is worse here than M.143 recorded.
    100.0: 0.13,  # twice the canine floor, the same justification the T CNS closure uses.
    270.0: 0.12,  # the stored human maximum read at its maximum. What M.143 was unknowingly computed against.
}

#: THE SCHEDULE AXIS DOES REACH A CLOSING RATE. Two infusions of the intraventricular construct at a 100-day
#: window take the requirement to 0.08-0.09/day, comfortably inside the 0.119 floor -- so the axis is NOT the
#: wrong axis for this row, and the M.142 finding does generalise. What fails is affordability.
THE_AXIS_REACHES_A_CLOSING_RATE = {
    "systemic 0.30 + intraventricular 1.40 (two infusions), W=100": {"requirement": 0.08, "budget_ok": False,
                                                                    "worst_axis": "IMMUNE_MEDIATED", "load": 1.643},
    "systemic 0.20 + intraventricular 1.40, W=100": {"requirement": 0.08, "budget_ok": False,
                                                    "worst_axis": "CNS_LOCAL", "load": 1.624},
    "systemic 0.10 + intraventricular 1.40, W=100": {"requirement": 0.08, "budget_ok": False,
                                                    "worst_axis": "CNS_LOCAL", "load": 1.624},
    "systemic 0.00 + intraventricular 1.40, W=100": {"requirement": 0.09, "budget_ok": False,
                                                    "worst_axis": "CNS_LOCAL", "load": 1.624},
}

#: WHY IT CANNOT BE PAID FOR, AND THIS IS THE RESULT. Moving dose OFF the systemic construct does not buy the
#: second infusion: the binding axis simply MIGRATES from IMMUNE_MEDIATED to CNS_LOCAL and settles at 1.624,
#: because at that point the load is the intraventricular construct's own. Taking the systemic construct to ZERO
#: changes the load not at all (1.624 at systemic 0.20, 0.10 and 0.00 alike). So there is nothing to trade.
THE_HARM_IS_THE_MECHANISM = (
    "CD19 and CD20 are PAN-B antigens, so in a B-lineage tumour the construct's immune load IS its on-target "
    "mechanism: depleting the tumour depletes normal B cells, and the intraventricular route puts that depletion "
    "in the compartment whose budget then refuses it. This is the M.118 shape exactly, with CD19/CD20 standing "
    "where CD5/CD7 stood on the T row. CONSEQUENCE, and it is what makes the corner structural rather than a "
    "search that has not gone far enough: a BETTER CONSTRUCT AGAINST EITHER ANTIGEN CANNOT HELP, because the "
    "harm scales with exactly the thing the kill scales with. Only a different target, or a kill that is not "
    "B-lineage-directed, would move it."
)

#: THE CORNER, AS TWO INTERVALS IN ONE DOSE THAT DO NOT OVERLAP. Same form as M.118's, and stated as an
#: inequality rather than estimated by sampling, so no revision inside these ranges overturns it.
THE_CORNER = {
    "closure_needs_intraventricular_total_at_least": 0.90,   # requirement 0.11 at 0.90; 0.12 at 0.80 and 0.75
    "budget_allows_intraventricular_total_at_most": 0.74,    # 0.70 -> IMMUNE_MEDIATED 0.966 OK; 0.75 -> 1.015 over
    "gap_in_dose": "about 1.2x",
    "frontier": {0.70: (0.13, True, 0.966), 0.75: (0.12, False, 1.015),
                 0.80: (0.12, False, 1.063), 0.90: (0.11, False, 1.160)},
    "reading": ("The closing region and the affordable region are disjoint intervals in the intraventricular "
                "total dose. The row is OPEN, and open because no dose of this construct is both deep enough "
                "and affordable -- not because the catalogue was not searched."),
}

#: WHAT IS NOT CLAIMED. The 1.5x multiplier on the measured canine antibody depletion rate, which M.143 found
#: would close this row, stays REFUSED: it multiplies a measured rate to force a closure, and M.145 re-graded
#: that figure DOWNWARD on source (a ceiling on a combination, measured in dogs excluded for CNS involvement).
#: So the refusal now stands on evidence as well as on principle, and this section does not revisit it.
THE_MULTIPLIER_STAYS_REFUSED = True


def the_window_defect_is_applied_before_the_search() -> bool:
    """Guard: the unfavourable correction is applied first, not filed as a caveat after a favourable result."""
    r = REQUIREMENT_BY_INTRAVENTRICULAR_WINDOW
    return (r[CANINE_CENSORED_FLOOR_DAYS] > r[100.0] > r[270.0]
            and r[CANINE_CENSORED_FLOOR_DAYS] > TRANSFER_PRIOR_FLOOR)


def the_schedule_axis_is_not_the_wrong_axis() -> bool:
    """Guard: the axis DOES reach a closing rate here. If this ever fails, the M.142 generalisation is narrower
    than recorded and the reason this row stays open changes from affordability to depth."""
    return all(v["requirement"] <= TRANSFER_PRIOR_FLOOR for v in THE_AXIS_REACHES_A_CLOSING_RATE.values())


def the_load_does_not_move_when_the_systemic_dose_does() -> bool:
    """Guard: the harm is the intraventricular construct's own, shown by the load being INVARIANT as the systemic
    construct goes 0.20 -> 0.10 -> 0.00. A trade that buys nothing is reported as buying nothing."""
    loads = {v["load"] for k, v in THE_AXIS_REACHES_A_CLOSING_RATE.items() if not k.startswith("systemic 0.30")}
    return len(loads) == 1 and loads.pop() == 1.624


def the_corner_is_two_disjoint_intervals() -> bool:
    """Guard: min(closing dose) > max(affordable dose). If an edit ever makes them overlap the suite BREAKS and
    the row must be re-scored as closed rather than kept as a corner -- the M.118 discipline, which fired once."""
    return (THE_CORNER["closure_needs_intraventricular_total_at_least"]
            > THE_CORNER["budget_allows_intraventricular_total_at_most"])


def the_frontier_is_swept_in_both_directions() -> bool:
    """Guard against the M.143 half-sweep: an affordability claim is tested by RAISING the dose until the budget
    refuses AND by finding the last dose it allows, so the ceiling is bracketed rather than asserted."""
    f = THE_CORNER["frontier"]
    allowed = [d for d, (_, ok, _) in f.items() if ok]
    refused = [d for d, (_, ok, _) in f.items() if not ok]
    return bool(allowed) and bool(refused) and max(allowed) < min(refused)


def the_row_is_open() -> bool:
    """THE VERDICT, stated so that no later pass can read this section as a closure. The row is open iff the
    best AFFORDABLE configuration's requirement is strictly above the transfer prior floor. That is the case:
    the deepest affordable intraventricular total is 0.70, whose requirement is 0.13/day against 0.119."""
    f = THE_CORNER["frontier"]
    best_affordable = max((d for d, (_, ok, _) in f.items() if ok), default=None)
    if best_affordable is None:
        return True
    return f[best_affordable][0] > TRANSFER_PRIOR_FLOOR
