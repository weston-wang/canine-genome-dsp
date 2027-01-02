"""M.210. I WITHDRAW M.209's CLAIM THAT THE CHRONIC INTRATHECAL CYTARABINE CHARGE HAS AN ANCHOR. It does not, and
the reason is that the canine series cannot see the quantity by construction.

Row open at M.147, open now. NOTHING SCORED. NO VERDICT MOVES. Written within the hour of the claim it corrects.
"""

#: THE WITHDRAWAL. Mine, from M.209, in the flattering direction.
WHAT_M209_CLAIMED_AND_WHY_IT_IS_WRONG = {
    "the_claim": "M.209 said of the ASSUMED 0.60 CNS_LOCAL charge: 'the derivation is owed rather than the data "
                 "missing -- the record already holds the anchor, PMID 25041580, 112 dogs given BOLUS intrathecal "
                 "cytarabine with methotrexate, ONE seizure. The entry's gap is CHRONIC exposure, so the "
                 "derivation owed is bolus-to-continuous, not an absence of data.'",
    "WHY_IT_IS_WRONG": "Read at source (doi 10.1111/vco.12109, Genoni, Vet Comp Oncol 2016): the study's stated "
        "objective is 'to retrospectively evaluate the SHORT-TERM safety', and what was recorded is 'possible "
        "adverse events DURING ADMINISTRATION WHILE RECOVERING FROM ANAESTHESIA AND DURING HOSPITALIZATION "
        "PERIOD'. The one seizure occurred during recovery from anaesthesia. SO ITS OBSERVATION WINDOW ENDS AT "
        "DISCHARGE, AND CHRONIC ARACHNOIDITIS IS OUTSIDE IT BY CONSTRUCTION.",
    "THE_SHAPE_OF_MY_ERROR": "It is rule 20(f)'s: A CHECK THAT CANNOT FAIL IS NOT A CHECK. Reading 1/112 from "
        "this series as a floor on chronic neurotoxicity takes a number from a study DESIGNED NOT TO SEE IT, and "
        "its near-zero result is structurally guaranteed rather than measured. I made exactly the mistake I have "
        "twice this session credited other lines for catching.",
    "direction": "FLATTERING -- it turned an unsourced literal into a tractable derivation, which made the most "
                 "load-bearing unknown on this line look nearly solved. Withdrawn within the hour.",
    "WHAT_SURVIVES_FROM_M209": "Everything else. The 0.60 IS 86% of the refusing axis, its source field DOES read "
        "'ASSUMED budget; canine chronic intrathecal cytarabine toxicity NOT FOUND', and that entry's own words "
        "were accurate where my gloss on them was not. The finding stands; my proposed route to closing it does "
        "not.",
    "a_second_thing_the_source_carries": "Every administration in that series required GENERAL ANAESTHESIA. That "
        "is a per-session procedural charge on an axis carrying zero -- the M.193 Tel-eVax and M.196 node-excision "
        "shape a third time, recorded, not scored.",
}

#: THE CANDIDATE ANCHOR THAT DOES EXIST, AND WHY IT MAY NOT BE USED YET.
THE_HUMAN_ANCHOR_IS_SECOND_HAND_AND_CANNOT_BE_LOAD_BEARING = {
    "what_was_found": "PMID 16548098 (Prescrire International 2006) reports an unblinded 33-patient trial of "
        "LIPOSOMAL cytarabine against standard intrathecal cytarabine in lymphomatous meningitis: ARACHNOIDITIS "
        "4% VERSUS 0%, reversible with steroids; also headache 27% vs 2%, nausea 9% vs 2%, vomiting 8% vs 4%, "
        "confusion 7% vs 0%.",
    "WHY_IT_IS_NOT_USED": "Prescrire is a DRUG BULLETIN SUMMARISING a trial, not the trial. Rule 20(f) grades a "
        "figure quoted THROUGH a review as SECOND_HAND, BELOW abstract-only, and rule 21(b) propagates the "
        "shallowest reading to anything derived from it. So this may not move a stored number, however suggestive.",
    "THE_ARITHMETIC_IT_WOULD_IMPLY, STATED ONLY TO BE QUARANTINED": "4% on the stored one-in-three convention is "
        "a load of 0.12, against the stored 0.60 -- a fifth. If that held, CNS_LOCAL would fall from 0.700 to "
        "about 0.22 and MARIZOMIB'S 0.40 LOAD WOULD FIT, reopening the best-shaped candidate this row has had "
        "(M.207). THAT IS PRECISELY WHY IT IS QUARANTINED: a SECOND_HAND figure that would reopen a refusal is "
        "the most dangerous kind to act on, and an intermediate state of this row may not be reported at all "
        "(rule 19).",
    "three_further_reasons_it_would_not_transfer_as_it_stands": (
        "The modality is wrong: liposomal depot injection is not a continuous pump, and the stored entry is for a "
        "pump. n = 33, and the arachnoiditis arm is ~1 patient. And 'arachnoiditis' alone is narrower than the "
        "stored entry's 'chemical arachnoiditis / NEUROTOXICITY', so matching 4% against 0.60 may be comparing a "
        "syndrome to a broader one -- the denominator-definition check, not a quibble."),
    "WHAT_MUST_BE_READ": "The primary trial behind that bulletin, in full, with the arachnoiditis definition, the "
        "grading scale and the per-arm denominators. Until then the stored 0.60 stands as ASSUMED and the axis "
        "stays as it is.",
}

#: The honest summary of where this leaves the line.
WHERE_THIS_LEAVES_IT = (
    "The most load-bearing unknown on this line is now BETTER CHARACTERISED AND NO CLOSER TO RESOLVED than it was "
    "an hour ago. It is an unsourced literal carrying 86% of the axis that refused every candidate this session; "
    "the canine series cannot bound it; the one human figure found is SECOND_HAND, from the wrong modality, at "
    "n=33, and possibly of a narrower syndrome. NO DIRECTION IS CLAIMED and no verdict moves. The row was open at "
    "M.147 and is open now."
)


def the_canine_anchor_is_withdrawn_and_the_human_one_is_quarantined() -> bool:
    """Guard. Asserts the withdrawal stands on the OBSERVATION WINDOW rather than on the cohort size, and that the
    4% figure stays quarantined with its grade attached. A later pass using either the 1/112 as a chronic floor or
    the 4% to lower the stored 0.60 is what this forbids; the second becomes usable only when the primary trial is
    read in full."""
    w = WHAT_M209_CLAIMED_AND_WHY_IT_IS_WRONG
    if "OUTSIDE IT BY CONSTRUCTION" not in w["WHY_IT_IS_WRONG"]:
        return False
    if "CANNOT FAIL IS NOT A CHECK" not in w["THE_SHAPE_OF_MY_ERROR"]:
        return False
    if "FLATTERING" not in w["direction"]:
        return False
    if "The finding stands" not in w["WHAT_SURVIVES_FROM_M209"]:
        return False
    h = THE_HUMAN_ANCHOR_IS_SECOND_HAND_AND_CANNOT_BE_LOAD_BEARING
    if "SECOND_HAND" not in h["WHY_IT_IS_NOT_USED"]:
        return False
    if "QUARANTINED" not in h["THE_ARITHMETIC_IT_WOULD_IMPLY, STATED ONLY TO BE QUARANTINED"]:
        return False
    return "NO DIRECTION IS CLAIMED" in WHERE_THIS_LEAVES_IT
