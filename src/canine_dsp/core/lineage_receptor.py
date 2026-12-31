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
