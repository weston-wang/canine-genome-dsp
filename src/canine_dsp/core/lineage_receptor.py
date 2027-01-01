"""CSF1R INHIBITION, the strongest candidate for the reopened marrow site, DERIVED AND REFUSED.

THE SEARCH, run while the marrow graft stood withdrawn on a bar Wes never gave (since restored, see
core/the_marrow_graft_restored.py); it still answers for a dog with no matched donor. The
requirement is specific: 0.0582/day at twentyfold resistance from a mechanism that is NOT marrow-toxic,
because the efficacy gate and the toxicity gate read the same organ at that site. Searched across the
axes this project requires -- mechanism class, lineage dependency, delivery, dose and schedule -- in
English, Japanese, Chinese and Korean. The mechanism axis produced the lead, and it is a good one on
every count except the one that matters.

WHY IT IS THE RIGHT SHAPE. CSF1R is the LINEAGE RECEPTOR of the macrophage and histiocyte lineage,
which is the lineage this tumour IS, so the dependency is on the cell's own survival signalling rather
than on an antigen or on division. It is licensed and obtainable today, so it meets Wes's buildable
test outright. Its dose-limiting organ is the LIVER, not the marrow. And its measured setting is
anatomically adjacent to one of this line's own sites, since tenosynovial giant cell tumour is a
CSF1-driven synovial proliferation.

WHAT IS MEASURED (PubMed, ENLIVEN phase 3, DOI 10.1016/S0140-6736(19)30764-0, PMID 31229240): 24 of 61
patients responded by RECIST at week 25 against 0 of 59 on placebo, p<0.0001. The dose-limiting harm is
mixed or cholestatic hepatotoxicity -- three patients with aminotransferases at three or more times the
upper limit of normal together with bilirubin and alkaline phosphatase at two or more times -- which
stopped enrolment six patients short of target. NO CANINE DATA EXISTS: searched, none found.

THE DERIVATION, by this line's own convention of reading a depth from the response THRESHOLD rather
than from the response SHARE. A RECIST partial response is at least a 30% fall in longest diameter,
which is a volume ratio of 0.343, over a 175-day assessment: a net rate of 0.0061/day. So the response
licenses (kill - growth OF THAT DISEASE) = 0.0061/day, and tenosynovial giant cell tumour is indolent,
so the kill itself is about 0.006 to 0.007/day.

THAT IS A TENTH OF WHAT THE MARROW NEEDS, so the site does not close on it. The result is worth having
anyway, and better than the alternative it replaces: the row's previous candidate had an ASSUMED rate
and closed the site in 62 to 100% of its potency prior, which this line refuses; this one has a
placebo-controlled measurement and refuses itself. A MEASURED NEGATIVE BEATS AN ASSUMED POSITIVE.

AND THE CATCH THAT WOULD BITE EVEN IF THE RATE WERE LARGER: the liver is already loaded by this
programme's second agent, so the two would compete on the same axis, which is the organ-conflict
structure this line has repeatedly found to be the binding constraint rather than potency.
"""

from __future__ import annotations

import math

#: ENLIVEN, DOI 10.1016/S0140-6736(19)30764-0 (PMID 31229240): 24 of 61 responded by RECIST at week 25
#: against 0 of 59 on placebo.
RESPONSE: tuple[int, int] = (24, 61)
PLACEBO_RESPONSE: tuple[int, int] = (0, 59)
ASSESSMENT_DAYS: float = 25.0 * 7.0

#: RECIST 1.1 partial response is at least a 30% fall in LONGEST DIAMETER, i.e. a volume ratio of
#: 0.7 cubed. Reading a diameter threshold as a volume is the step that makes it comparable with a
#: burden model at all, and it is stated here because leaving it implicit is the transformation fault
#: this line already tests for.
RECIST_PR_VOLUME_RATIO: float = 0.7 ** 3


def kill_implied_by_the_response(assessment_days: float = ASSESSMENT_DAYS) -> float:
    """The depth a response of that threshold licenses, over that window, in THAT disease.

    Returns (kill - growth of tenosynovial giant cell tumour). That tumour is indolent, so the figure
    is very nearly the kill itself; stating it as a difference keeps the growth rate of the measured
    disease visible rather than silently borrowing this line's own bar.
    """
    return -math.log(RECIST_PR_VOLUME_RATIO) / assessment_days


def why_the_response_is_attributable() -> dict:
    """The control arm, which is what makes this a measurement of the DRUG rather than of the dogs.

    Written because the placebo denominator was sitting in this module unread on its first run, caught
    by this line's consumer guard -- and an unread control arm is exactly the field whose absence
    turns a measurement back into an observation.
    """
    hits, n = RESPONSE
    p_hits, p_n = PLACEBO_RESPONSE
    return {
        "treated": f"{hits} of {n}",
        "placebo": f"{p_hits} of {p_n}",
        "placebo_responses": p_hits,
        "why_it_matters": (
            "ZERO of 59 responded on placebo. Nothing in this tumour's natural history shrinks it by "
            "the threshold amount, so the whole of the treated arm's response is attributable. That "
            "is stronger than this line's own standard drug anchor, which is single-arm, and it is "
            "the reason a figure from another disease is admissible here at all."),
    }


def against_the_marrow_requirement(requirement_per_day: float = 0.0582) -> dict:
    k = kill_implied_by_the_response()
    return {
        "attribution": why_the_response_is_attributable(),
        "implied_kill_per_day": round(k, 5),
        "marrow_requirement_per_day": requirement_per_day,
        "share_of_the_requirement_supplied": round(k / requirement_per_day, 4),
        "closes_the_marrow": k >= requirement_per_day,
        "verdict": (
            "REFUSED ON ITS OWN MEASUREMENT. It supplies about a tenth of what the site needs. The "
            "mechanism is right, the organ is right, the agent is licensed, and the number is not "
            "there -- which is a better answer than the assumed rate it replaces, because it is one "
            "this line can be held to."),
        "the_organ_conflict_that_would_bite_anyway": (
            "The liver is already loaded by this programme's second agent, so the two compete on one "
            "axis. On this line the binding constraint has repeatedly been a single organ loaded by "
            "two agents rather than potency."),
        "what_would_change_it": (
            "A canine figure in this disease, which does not exist; or a response measured over a "
            "SHORTER window, since the same threshold over a shorter assessment licenses a deeper "
            "kill. The 25-week window is doing much of the work here and it belongs to an indolent "
            "tumour's trial design, not to this one."),
    }


# =============================================================================================
# RE-READ IN FULL, 2027-01-01, AND THE FIGURE WAS UNDERSTATED SEVERAL-FOLD
# =============================================================================================
# The refusal above was derived from the abstract's response SHARE and the RECIST partial-response
# THRESHOLD. The full text (PMC6860022) carries three things the threshold reading could not see,
# and they are the defect class this project has now found five times: a negative finding accepted
# on less than the whole paper.
#
# 1. COMPLETE RESPONSES EXIST. 9 of 61 (15%) were COMPLETE by RECIST at week 25, and 3 of 61 by
#    tumour volume score. A complete response is not a 30% fall; it is target lesions no longer
#    detectable. Reading the PR threshold as the depth treats those nine patients as if they had
#    shrunk by 30%.
# 2. THE RESPONSES DEEPEN AFTER WEEK 25. Best overall response rose from 39% to 53% by RECIST and
#    from 56% to 64% by volume score at 22 months, and the paper states the rise "reflects
#    additional tumour size decrease that occurred with longer treatment". So week 25 is not the
#    asymptote, which is the opposite of what a single-timepoint threshold assumes.
# 3. THE RESPONSES PERSIST. No responder had progressed at six months; median duration of response
#    was NOT REACHED at 22 months by either measure. That is a statement about the clock, which the
#    margin reading of this agent never had.
#
# WHAT IT DOES NOT CHANGE: the direction. Even read from the complete responses the agent supplies
# less than the marrow needs, so the refusal stands - now on a full read rather than an inherited
# one, which is the difference between a documented rejection and a borrowed one.
#
# AND THE CELL-IDENTITY CAVEAT THE FULL TEXT SUPPLIES, which cuts BOTH ways and is why this figure
# stays out of the catalogue: in this tumour "a minority of cells are neoplastic", and dysregulated
# CSF1 "attracts histiocytoid and inflammatory cells that compose the bulk of the tumour". So the
# measured shrinkage is largely the loss of RECRUITED cells of our tumour's lineage rather than of a
# clone. The right cell type, the wrong clonality. In histiocytic sarcoma the tumour cell IS the
# lineage cell, so the target is present; whether it is a survival dependency in a transformed cell
# is the open question, and this trial cannot answer it either way.

#: A complete response is target lesions undetectable on MRI. Turning that into a depth needs a
#: DETECTION FLOOR, which is not measured, so it is a stated prior swept over the range an MRI of a
#: joint can resolve, against the trial's own minimum eligible lesion of 20 mm.
MINIMUM_ELIGIBLE_LESION_MM = 20.0
MRI_DETECTS_RESIDUAL_MM = (2.0, 5.0)
COMPLETE_RESPONSE: tuple[int, int] = (9, 61)
COMPLETE_RESPONSE_BY_VOLUME_SCORE: tuple[int, int] = (3, 61)
BEST_OVERALL_RESPONSE_AT_22_MONTHS = {"RECIST": 0.53, "tumour volume score": 0.64}
RESPONSES_PERSIST = ("no responder had progressed at six months; median duration of response not "
                     "reached at 22 months by RECIST (range 0+ to 25+ months) or by volume score "
                     "(0+ to 28+ months)")


def kill_implied_by_the_complete_responses() -> tuple[float, float]:
    """The depth the COMPLETE responses license, over the same 25-week window, as a range."""
    out = []
    for floor_mm in MRI_DETECTS_RESIDUAL_MM:
        logs = -math.log10((floor_mm / MINIMUM_ELIGIBLE_LESION_MM) ** 3)
        out.append(logs * math.log(10.0) / ASSESSMENT_DAYS)
    return (min(out), max(out))


def re_read_in_full(marrow_requirement_per_day: float = 0.1345) -> dict:
    """What the whole paper changes, and what it does not."""
    from . import metabolic as met

    lo, hi = kill_implied_by_the_complete_responses()
    threshold = kill_implied_by_the_response()
    rows = met.the_three_open_rows_on_a_depletion(n=8_000)["by_site"]
    covers = {}
    for site, v in rows.items():
        if "marrow" in site:
            continue
        for reading, cell in v["by_cells_lost_reading"].items():
            need = cell["rate_still_needed_per_day"]
            covers[f"{site} at cells-lost {reading}"] = {
                "needs_per_day": round(need, 4),
                "covered_at_the_low_end": lo >= need,
                "covered_at_the_high_end": hi >= need,
            }
    return {
        "as_derived_from_the_partial_response_threshold": round(threshold, 5),
        "as_derived_from_the_complete_responses": (round(lo, 4), round(hi, 4)),
        "understated_by": round(lo / threshold, 1),
        "best_overall_response_at_22_months": BEST_OVERALL_RESPONSE_AT_22_MONTHS,
        "and_they_persist": RESPONSES_PERSIST,
        "complete_responses": f"{COMPLETE_RESPONSE[0]} of {COMPLETE_RESPONSE[1]} by RECIST, "
                              f"{COMPLETE_RESPONSE_BY_VOLUME_SCORE[0]} of "
                              f"{COMPLETE_RESPONSE_BY_VOLUME_SCORE[1]} by volume score",
        "marrow_requirement_per_day": marrow_requirement_per_day,
        "still_short_of_the_marrow": hi < marrow_requirement_per_day,
        "what_it_would_cover_instead": covers,
        "the_liver_conflict_now_quantified": {
            "grade_3_or_4_AST": "6 of 61", "grade_3_or_4_ALT": "6 of 61",
            "grade_3_or_4_alkaline_phosphatase": "4 of 61",
            "discontinued_for_an_adverse_event": "8 of 61, seven of them liver-related",
            "mixed_and_cholestatic": "3 of 61, one lasting seven months with biopsy-confirmed "
                                     "ductopenia; in the wider programme one liver transplant and "
                                     "one death",
            "the_dose_axis_the_trial_itself_found": "patients starting at 800 mg/d rather than "
                                                    "1000 mg/d had fewer liver enzyme rises and no "
                                                    "bilirubin rise or cholestatic signal at all, "
                                                    "with a comparable response rate",
        },
        "why_it_stays_out_of_the_catalogue": (
            "in this tumour a minority of cells are neoplastic and CSF1 recruits the histiocytoid "
            "bulk, so the measured shrinkage is largely loss of RECRUITED cells of our tumour's "
            "lineage rather than of a clone: the right cell type, the wrong clonality. The rate is "
            "therefore carried on the FORWARD track as a labelled transfer and swept, never summed "
            "into the in-hand catalogue"),
        "verdict": (
            "THE REFUSAL STANDS AND THE FIGURE DOES NOT. Read from the complete responses the agent "
            f"supplies {lo:.3f} to {hi:.3f}/day against {marrow_requirement_per_day}/day for the "
            f"marrow, so the marrow still does not close on it - but that is {lo / threshold:.0f} to "
            f"{hi / threshold:.0f} times the figure the threshold reading produced. That is enough "
            "to cover the SOFT-ORGAN requirement at the two favourable cells-lost readings and at "
            "the top of the range at the strict one. So the line gains a licensed, obtainable agent "
            "on the forward track for a row the depletion was carrying alone, and the binding "
            "constraint there becomes the LIVER rather than the depth, since this programme's "
            "tablets already load that organ."),
        "the_fluid_row_is_NOT_claimed": (
            "the arithmetic covers it, and access does not: this agent's concentration in the fluid "
            "inside the skull is unmeasured in any species here, and the brain-penetrant compound in "
            "this class is a DIFFERENT molecule. A rate that clears a row it cannot reach is the "
            "reached-is-not-engaged fault, so the fluid row keeps the depletion as its closer"),
    }
