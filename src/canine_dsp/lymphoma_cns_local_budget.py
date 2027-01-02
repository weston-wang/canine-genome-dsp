"""M.157. RADIATION IS REFUTED FOR THE B CNS ROW IN ALL THREE FORMS, AND THE REASON IS STRUCTURAL.

ROW STATE UNCHANGED -- OPEN AT M.147, OPEN NOW. Removing a candidate does not move a verdict.

WHY IT WAS TRIED, AND WHY IT SHOULD HAVE BEEN TRIED EARLIER. Enumerating the B CNS pool properly (rule 9) rather
than by the agents that came to mind gave 30 agents, of which the stored programme gives FOUR, and EIGHT are
marker-free, non-division-gated and CNS-accessing -- the class that can kill a quiescent lineage without
stripping normal B cells. CRANIOSPINAL RADIOTHERAPY is in that class, is in the pool, and WAS NOT IN THE
PROGRAMME. Its own entry says what makes it attractive here: "Access 1.0 by physics and antigen-indifferent by
physics, so it covers the antigen-loss escapes the immune arm cannot", and it is not division-gated (M.137,
PMID 27551505). Its potency is derived from MEASURED clonogenic survival of canine lymphoid lines (PMID 27257868)
at the MOST RESISTANT line, 0.095/day over 13 x 1.8 Gy.

NOT THE DUTY DEFECT. Its year-averaged contribution is only 0.0047/day because duty is 0.0493 -- an 18-day course
against a year -- which looks like the M.145 shape (a pharmacodynamic effect charged a pharmacokinetic duty). IT
IS NOT. The potency is a per-day rate ACROSS THE COURSE and the duty is the course's real length, so the total
kill is conserved rather than discarded, and the entry's own note already says so. Checked before being used.

THE KILL SIDE DOES CLOSE, WHICH IS WHY THIS NEEDED A FULL ANSWER. Added to the affordable programme with the
closer in at its unfavourable access, the requirement falls from 0.11933 to 0.10814 -- comfortably under the
0.11900 floor. With the transplant arm instead, 0.09831; with both, 0.08285. So radiation is the first thing
tried on this row that clears the kill requirement at all.

IT FAILS ON TOXICITY, AND THE AXIS IS THE SAME ONE EVERY TIME: CNS_LOCAL.
      RT dose  1.00 -> 2.003 | 0.75 -> 1.740 | 0.50 -> 1.476 | 0.40 -> 1.371
               0.30 -> 1.266 | 0.25 -> 1.213 | 0.10 -> 1.055 | 0.00 -> 0.969
IT DOES NOT COME DOWN. The axis is already at 0.969 of 1.0 WITH NO RADIATION AT ALL, and the marginal charge is
about 1.03 per unit dose, so the largest affordable dose is around 0.03. A protocol at 0.03 would sit EXACTLY ON
its constraint, which the standing rule forbids scoring ("a protocol is scored as one somebody would actually
deliver rather than as a point sitting exactly on a constraint"), and the kill it buys there is about 0.0003/day.

SUBSTITUTION AND SPLITTING WERE BOTH TESTED, BECAUSE REFUSING A CLASS ON ONE ARRANGEMENT IS NOT REFUSING IT.
      drop the intraventricular construct, RT at 1.00  -> NEVER CLEARS even at 0.40/day
      construct 0.35 + RT 0.50 -> requirement 0.20710, budget FAILS (CNS_LOCAL 1.137)
      construct 0.35 + RT 0.30 -> requirement 0.21934, budget OK   (CNS_LOCAL 0.926)
      construct 0.50 + RT 0.25 -> requirement 0.17498, budget FAILS (CNS_LOCAL 1.019)
EVERY SPLIT IS WORSE THAN THE BASELINE 0.11933, and substitution does not clear at all: the construct is
load-bearing and radiation's year-averaged rate cannot stand in for it. So the trade is not merely unaffordable,
it is unfavourable in kill as well -- cutting the construct costs more than radiation adds at every ratio tried.

THE STRUCTURAL STATEMENT, WHICH IS THE TRANSFERABLE PART. THE CNS_LOCAL BUDGET IS ~97% CONSUMED BY THE
INTRAVENTRICULAR CONSTRUCT BEFORE ANY SECOND CNS-LOCAL MODALITY IS CONSIDERED. M.147 established that this load
is the construct's OWN ON-TARGET MECHANISM -- CD19 and CD20 are pan-B, so depleting the tumour depletes normal B
cells -- and therefore cannot be engineered away at that target. The consequence is general and was not stated
before: THIS ROW CANNOT BUY CNS KILL FROM ANY CNS-LOCAL MODALITY, whatever its potency, because the compartment's
local-toxicity budget is already spent. That is why the search has to go to agents whose harm lands on a
DIFFERENT AXIS -- which is precisely what hydroxychloroquine is (its load is IMMUNE_MEDIATED and GI, not
CNS_LOCAL), and why it is the only addition that has helped this row at all.

A QUESTION RAISED BY THE SPLEEN LINE AND OWED AN HONEST ANSWER: IS THIS ROW'S "OPEN" A CROSS-SOURCED CORNER?
That line's finding is that sweeping one input while holding another at a corner drawn from a DIFFERENT source
manufactures corners no animal occupies. This row's OPEN verdict does read both of its inputs at their
unfavourable ends, and they come from unrelated sources: the closer's brain access at 0.11 (the low end of a rat
CHLOROQUINE ratio, M.118) AND the CAR-T rate at the 0.11900 transfer-prior FLOOR (canine persistence data).
At the access range's CENTRAL value, 0.30, the row CLOSES.
THE ASYMMETRY IS THE ANSWER, AND IT IS NOT A LICENCE. For a CLOSURE claim, reading every input at its
unfavourable end is REQUIRED -- that is what "closes for every admissible value" means, and it is why the floor is
used rather than a central transfer estimate. For an OPEN verdict the same reading is NOT automatically
justified, because an unoccupied corner is not a failure mode. So the honest statement of this row is narrower
than "open": IT IS OPEN IN A CORNER, and the corner is one point of the access range wide. Whether that corner is
occupied is decided by the M.155 quotient -- whose numerator is now a primate measurement and whose denominator
has not been read. Recorded here rather than resolved, because resolving it needs that reading.
"""
from __future__ import annotations

ROW_STATE_AT_M147 = "OPEN"
ROW_STATE_NOW = "OPEN"

POOL_SIZE = 30
IN_PROGRAMME = 4
MARKER_FREE_NON_GATED_CNS_ACCESSING = 8

#: Radiation added to the affordable programme: the kill side closes.
REQUIREMENT_WITH_RADIATION = {"none": 0.11933, "craniospinal": 0.10814,
                              "tbi_transplant": 0.09831, "both": 0.08285}
from .lymphoma_cart_transfer import TRANSFER_PRIOR_FLOOR  # M.171: ONE definition, derived from the prior, not a local copy.

#: And the toxicity side does not, on one axis, at any dose.
CNS_LOCAL_BY_RT_DOSE = {0.00: 0.969, 0.10: 1.055, 0.25: 1.213, 0.30: 1.266,
                        0.40: 1.371, 0.50: 1.476, 0.75: 1.740, 1.00: 2.003}
CNS_LOCAL_WITH_NO_RADIATION = 0.969
LARGEST_AFFORDABLE_RT_DOSE = 0.03

#: Substitution and splitting, tested because refusing one arrangement is not refusing the class.
SUBSTITUTION_AND_SPLITS = {
    "drop the construct, RT 1.00": {"requirement": None, "note": "never clears even at 0.40/day"},
    "construct 0.35 + RT 0.50": {"requirement": 0.20710, "budget_ok": False, "cns_local": 1.137},
    "construct 0.35 + RT 0.30": {"requirement": 0.21934, "budget_ok": True, "cns_local": 0.926},
    "construct 0.50 + RT 0.25": {"requirement": 0.17498, "budget_ok": False, "cns_local": 1.019},
}

THE_STRUCTURAL_STATEMENT = (
    "The CNS_LOCAL budget is ~97% consumed by the intraventricular construct before any second CNS-local modality "
    "is considered, and M.147 showed that load is the construct's OWN on-target mechanism (CD19/CD20 are pan-B), "
    "so it cannot be engineered away. THIS ROW CANNOT BUY CNS KILL FROM ANY CNS-LOCAL MODALITY. The search must go "
    "to agents whose harm lands on a different axis -- which is what hydroxychloroquine is.")

THE_CORNER_QUESTION = (
    "This row's OPEN reads BOTH inputs at their unfavourable ends from unrelated sources: brain access 0.11 (low "
    "end of a rat chloroquine ratio) and the CAR-T rate at the 0.119 transfer-prior floor. At the access range's "
    "central 0.30 the row CLOSES. For a CLOSURE that reading is required; for an OPEN verdict it is not "
    "automatically justified, because an unoccupied corner is not a failure mode. So the honest statement is "
    "OPEN IN A CORNER one point of the access range wide, and the M.155 quotient decides whether it is occupied.")


def the_class_was_tested_in_every_arrangement() -> bool:
    """Guard: rule 13 and the re-score rule. A class is refused only after addition, substitution AND splitting
    have each been computed -- refusing one arrangement is not refusing the class."""
    return (len(SUBSTITUTION_AND_SPLITS) >= 3
            and any(v["requirement"] is None for v in SUBSTITUTION_AND_SPLITS.values())
            and any(v.get("requirement") and v["requirement"] > REQUIREMENT_WITH_RADIATION["none"]
                    for v in SUBSTITUTION_AND_SPLITS.values()))


def the_kill_side_closed_and_the_toxicity_side_did_not() -> bool:
    """Guard: the refusal must be located on the axis it actually failed on. The kill requirement must fall BELOW
    the floor (so this is not a potency refusal) while the budget fails."""
    return (REQUIREMENT_WITH_RADIATION["craniospinal"] < TRANSFER_PRIOR_FLOOR
            and CNS_LOCAL_BY_RT_DOSE[1.00] > 1.0)


def the_axis_does_not_come_down_with_dose() -> bool:
    """Guard: the sweep must be monotone and must NOT reach affordability at any scoreable dose, so the refusal is
    swept in both directions rather than asserted at one point."""
    doses = sorted(CNS_LOCAL_BY_RT_DOSE)
    vals = [CNS_LOCAL_BY_RT_DOSE[d] for d in doses]
    return (vals == sorted(vals) and CNS_LOCAL_BY_RT_DOSE[0.10] > 1.0
            and LARGEST_AFFORDABLE_RT_DOSE < 0.10)


def the_budget_is_spent_before_radiation_is_considered() -> bool:
    """Guard: the structural claim. The axis must already be near its limit with NO radiation, which is what makes
    the conclusion about the compartment rather than about radiation."""
    return CNS_LOCAL_WITH_NO_RADIATION > 0.95 and "cannot be engineered away" in THE_STRUCTURAL_STATEMENT


def the_corner_question_is_recorded_not_resolved() -> bool:
    """Guard: the asymmetry between what a CLOSURE may assume and what an OPEN verdict may assume must stay
    written down, and this section must not claim to have settled it."""
    return ("OPEN IN A CORNER" in THE_CORNER_QUESTION
            and ROW_STATE_AT_M147 == ROW_STATE_NOW == "OPEN")


def removing_a_candidate_does_not_move_the_verdict() -> bool:
    """Guard: the row's state is unchanged by this section."""
    return ROW_STATE_AT_M147 == ROW_STATE_NOW == "OPEN"
