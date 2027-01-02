"""M.145. THE THREE ABSTRACTS, READ IN FULL. Two figures change grade and BOTH run against the programme.

Rule 18(a) named three figures still resting on abstracts. Read at source, one is confirmed, one is re-graded
from a potency to a CEILING ON A COMBINATION, and a claim I made about a dosing schedule turns out to be
backwards. Also: the paper under the T CNS closure HAS A PUBLISHED ERRATUM that nothing in this repo noted.

Spleen's diagnosis, adopted: of its eight withdrawals only one came from not reading a source; the rest were
figures the code had already graded as a bound or a class assumption and that were REPORTED WITHOUT THE GRADE.
"The vocabulary lives in the store and my messages flattened it." That is this line's failure too, exactly.

=== (1) THE CD5 CAR-T SAFETY BOUND UNDER THE T CNS CLOSURE: CONFIRMED, WITH AN ERRATUM NOBODY HAD SEEN ===

PMID 38145560 (Hill, Blood 2024;143(13):1231-1241). The stored bound is "no grade >=3 CRS or neurotoxicity in 9
treated" -> rule of three, 3/9 = 0.333. CONFIRMED at source: 17 patients enrolled, product made for 13 of 14
attempted lines, ADMINISTERED TO 9, "No grade 3 or higher cytokine release syndrome or neurologic events
occurred". So the denominator of 9 is the INFUSED count and is right.
THE ERRATUM: Blood 2024;144(12):1349, PMID 39298161, doi 10.1182/blood.2024026457. Neither PMC nor this tool
serves its text, so WHAT IT CORRECTS IS NOT KNOWN HERE and the bound is marked accordingly. GENERAL AND CHEAP:
get_article_metadata returns a `notices` field naming corrections and retractions. NOTHING IN THIS REPO EVER
CHECKED IT. A retracted or corrected source would have passed every guard on this line.
TWO THINGS THE FULL ABSTRACT ADDS, both already consistent with the store: the most common grade >=3 events
were CYTOPENIAS (the profile carries secondary_axis=MARROW at 0.40), and the visual abstract says CRS and
neurotoxicity did OCCUR at LOW grade -- so 0.333 bounds grade >=3, not all grades, which is what the ledger's
convention wants.

=== (2) THE INTRAVENTRICULAR ANTIBODY'S POTENCY: RE-GRADED TO A CEILING ON A COMBINATION. AGAINST US. ===

PMID 38662527 (McLinden, J Vet Intern Med 2024;38(3):1666-1674), 42 dogs, canine anti-CD20 1E4-cIgGB. The store
takes potency 0.099/day from the CD21+ fall, 0.04 of baseline at day 7 to 0.01 at day 21: -ln(0.01/0.04)/14 =
0.0990. The ARITHMETIC RECONSTRUCTS EXACTLY. What the body of the paper shows that the abstract does not:
  (a) IT IS NOT A SINGLE-AGENT RATE. Every dog also received doxorubicin, and one of three immunomodulators --
      KPT-9274, TAK-981 or RV1001. The authors state TAK-981 "acted in an additive or synergistic manner with
      1E4-cIgGB to selectively deplete B-cells" is conceivable, and cite mouse data where TAK-981 alone
      depletes normal B cells. So 0.099/day is a COMBINATION rate attributed to the antibody. It is a CEILING
      for the antibody alone, and the store uses it as the agent's own potency -- an OVER-CREDIT.
  (b) THE STATE IT WAS MEASURED IN EXCLUDES THE COMPARTMENT THE ROW NEEDS. Dogs were EXCLUDED if they had
      "evidence of central nervous system involvement". So the rate is measured in PERIPHERAL BLOOD of dogs
      SELECTED FOR NOT HAVING CNS DISEASE, and the store applies it inside the CSF compartment at access 1.0.
  (c) IT IS NOT UNIVERSAL. In 3 of 42 dogs the antibody had minimal effect on CD21+ counts after the first
      infusion; two fluctuated to 4.8x and 7.15x baseline while in complete remission.
CONSEQUENCE: the M.143 refusal of a 1.5x multiplier on this agent was not merely procedurally right, it was
SUBSTANTIVELY right -- read at source the figure should if anything be LOWER, not higher. The B CNS row stays
open and the refused closure is now refused on evidence as well as on principle.

=== (3) MY OWN SCHEDULE CLAIM WAS BACKWARDS, AND THE DUTY IS DERIVED FROM THE WRONG QUANTITY ===

M.143 said "2/7 is already AT the documented frequency" on the strength of PMID 24190981 (intraventricular
rituximab), read from its abstract. That paper is a COMPLEMENT-ACTIVATION AND PHARMACOKINETIC study and its
abstract states no schedule at all. The documented CANINE schedule is in the paper above, and it is SLOWER, not
equal: 20 mg/kg loading then 10 mg/kg, q3w x4 in three cohorts, q1w x4 in one, day 0 + day 7 per 3-week cycle
in one. A duty of 2/7 is therefore ABOVE the canine dosing frequency, not at it. THE REFUSAL HOLDS AND GETS
STRONGER; the reason I gave for it was wrong and is withdrawn.
AND THE DEEPER POINT, WHICH RUNS THE OTHER WAY AND IS NOT CLAIMED AS A GAIN: duty 2/7 was derived from "~1 day
of CSF COVERAGE per dose", i.e. from how long the DRUG is present. The measured canine effect outlasts the drug
by months -- at day 196, 4 to 5 months after the last dose, 11 of 17 dogs were still depleted below half of
baseline, and in healthy dogs B cells were 41-48% of baseline 81 days after a single injection. In humans
rituximab depletion persists 6-9 months after R-CHOP. SO THE DUTY CYCLE IS DERIVED FROM PHARMACOKINETICS WHERE
THE AGENT'S EFFECT IS PHARMACODYNAMIC AND LONG-LIVED. That is a defect in the model's shape, not a number to
raise: the same curve shows the depletion PLATEAUS near 1% rather than continuing at 0.099/day, so a longer duty
does not straightforwardly buy more logs -- it buys a HOLD, and a hold earns nothing under the bar. Recorded as
a shape defect with the direction stated, and NO credit taken.
"""

from __future__ import annotations

import math

#: The one figure confirmed at source, with the thing nobody had checked.
CD5_CAR_T_SAFETY_BOUND = {
    "pmid": "38145560", "doi": "10.1182/blood.2023022204",
    "enrolled": 17, "manufactured": "13 of 14 attempted lines", "infused": 9,
    "grade_3_or_higher_CRS_or_neurologic": 0,
    "rule_of_three": 3.0 / 9.0,
    "grade": "MEASURED denominator, DERIVED bound (rule of three on zero events)",
    "confirmed": True,
    "erratum": {"pmid": "39298161", "citation": "Blood 2024;144(12):1349",
                "doi": "10.1182/blood.2024026457",
                "text_available_here": False,
                "what_it_corrects": "UNKNOWN -- neither PMC nor this tool serves the erratum's text"},
    "also_consistent": "most common grade >=3 events were CYTOPENIAS (the profile carries MARROW at 0.40); "
                       "CRS and neurotoxicity occurred at LOW grade, so 0.333 bounds grade >=3 only.",
}

ANTIBODY_POTENCY_REGRADED = {
    "pmid": "38662527", "doi": "10.1111/jvim.17080", "dogs": 42,
    "stored_potency_per_day": 0.099,
    "reconstructed": -math.log(0.01 / 0.04) / 14.0,
    "was_graded": "TRANSFER of a MEASURED canine depletion rate into the CSF compartment",
    "now_graded": "CEILING ON A COMBINATION, measured in peripheral blood, in dogs SELECTED FOR NOT HAVING "
                  "CNS INVOLVEMENT",
    "why": {
        "combination": "every dog also received doxorubicin plus one of KPT-9274, TAK-981 or RV1001; the "
                       "authors allow that TAK-981 acted additively or synergistically to deplete B cells, "
                       "and cite mouse data where TAK-981 alone depletes normal B cells.",
        "state": "dogs were EXCLUDED for 'evidence of central nervous system involvement', and the store "
                 "applies the rate inside the CSF compartment at access 1.0.",
        "not_universal": "3 of 42 dogs had minimal depletion after the first infusion; two fluctuated to 4.8x "
                         "and 7.15x baseline while in complete remission.",
    },
    "direction": "DOWNWARD. The figure is an over-credit to the antibody, not an under-credit.",
    "consequence": "the M.143 refusal of a 1.5x multiplier is now refused on EVIDENCE as well as on principle.",
}

MY_SCHEDULE_CLAIM_WAS_BACKWARDS = {
    "what_I_said": "2/7 is already AT the documented intraventricular frequency (PMID 24190981).",
    "why_it_was_wrong": "PMID 24190981 is a complement-activation and pharmacokinetic study and states no "
                        "schedule in its abstract, which is all I had read.",
    "the_documented_canine_schedule": "20 mg/kg loading then 10 mg/kg: q3w x4 in three cohorts, q1w x4 in one, "
                                      "day 0 + day 7 per 3-week cycle in one (PMID 38662527).",
    "corrected_reading": "a duty of 2/7 is ABOVE the canine dosing frequency, not at it. The refusal holds and "
                         "gets stronger; the reason given for it is withdrawn.",
}

THE_DUTY_IS_DERIVED_FROM_THE_WRONG_QUANTITY = (
    "Duty 2/7 comes from '~1 day of CSF COVERAGE per dose' -- how long the DRUG is present. The measured canine "
    "EFFECT outlasts the drug by months: at day 196, 4-5 months after the last dose, 11 of 17 dogs were still "
    "below half of baseline, and in healthy dogs B cells were 41-48% of baseline 81 days after ONE injection "
    "(PMID 38662527); in humans rituximab depletion persists 6-9 months after R-CHOP. So a PHARMACODYNAMIC "
    "effect is being charged a PHARMACOKINETIC duty. NO CREDIT IS TAKEN: the same curve PLATEAUS near 1% rather "
    "than continuing at 0.099/day, so a longer duty buys a HOLD, and a hold earns nothing under the bar. "
    "Recorded as a defect in the model's shape, with its direction, and not as a number to raise."
)

NOTHING_IN_THIS_REPO_EVER_CHECKED_FOR_RETRACTIONS = (
    "get_article_metadata returns a `notices` field naming corrections and retractions. No module, guard or "
    "audit on this line has ever read it, so a retracted or corrected source would have passed every check. "
    "The T CNS closure's own safety bound sits on a paper WITH a published erratum, found only on this pass."
)


def the_confirmed_bound_reconstructs_from_its_own_counts() -> bool:
    """Guard: the stored 0.333 must BE the rule of three on the infused denominator, not a number beside it."""
    b = CD5_CAR_T_SAFETY_BOUND
    return (b["infused"] == 9 and b["grade_3_or_higher_CRS_or_neurologic"] == 0
            and abs(b["rule_of_three"] - 1.0 / 3.0) < 1e-9)


def the_antibody_potency_reconstructs_and_is_graded_downward() -> bool:
    """Guard: the arithmetic must reproduce, AND the grade must carry the direction the full text implies."""
    a = ANTIBODY_POTENCY_REGRADED
    return (abs(a["reconstructed"] - a["stored_potency_per_day"]) < 5e-4
            and a["direction"].startswith("DOWNWARD")
            and "CEILING ON A COMBINATION" in a["now_graded"])


def the_refusal_now_rests_on_evidence_and_not_only_on_principle() -> bool:
    """Guard: the M.143 refusal must not be re-opened by a later pass that only sees the principle."""
    from . import lymphoma_redosing_rescore as R
    return (R.THE_CLOSURE_THAT_IS_REFUSED["result"]["rate"] <= R.TRANSFER_PRIOR_FLOOR
            and "EVIDENCE" in ANTIBODY_POTENCY_REGRADED["consequence"].upper())


def my_backwards_schedule_claim_is_withdrawn_with_the_right_source_named() -> bool:
    """Guard: the withdrawal must name what I read, what it actually says, and the real schedule."""
    m = MY_SCHEDULE_CLAIM_WAS_BACKWARDS
    return ("24190981" in m["why_it_was_wrong"] and "q3w" in m["the_documented_canine_schedule"]
            and "ABOVE the canine dosing frequency" in m["corrected_reading"])


def the_duty_defect_is_recorded_without_taking_the_credit() -> bool:
    """Guard: a favourable-looking shape defect may not become a silent potency or duty increase."""
    return ("NO CREDIT IS TAKEN" in THE_DUTY_IS_DERIVED_FROM_THE_WRONG_QUANTITY
            and "a hold earns nothing" in THE_DUTY_IS_DERIVED_FROM_THE_WRONG_QUANTITY)


def the_erratum_is_recorded_as_unread_rather_than_as_checked() -> bool:
    """Guard: an erratum whose text could not be obtained is NOT the same as an erratum reviewed."""
    e = CD5_CAR_T_SAFETY_BOUND["erratum"]
    return e["text_available_here"] is False and e["what_it_corrects"].startswith("UNKNOWN")


# --- (4) the cytarabine marrow charge: CONFIRMED, and the row fails by MORE than recorded ------------

#: PMID 31769013 is not in PMC, so the body is not retrievable here. Its ABSTRACT, however, reports explicit
#: PER-GRADE COUNTS, which is the datum itself rather than a claim about it. That distinction refines rule
#: 18(a): the trap the rule was written for is an abstract asserting an ASSOCIATION without the dates or
#: denominators that could refute it (CAMA). An abstract that states "three dogs: one grade III and two grade
#: IV" is not that -- it IS the count. So this figure is confirmed at the best source obtainable, and labelled
#: as abstract-sourced rather than silently promoted.
CYTARABINE_MARROW_CONFIRMED = {
    "pmid": "31769013", "doi": "10.1111/avj.12895", "dogs": 26,
    "in_pmc": False,
    "thrombocytopenia_grade_3_or_4": 3,
    "thrombocytopenia_rate": 3 / 26,
    "stored_marrow_load": 0.346,
    "under_the_ledger_convention": (3 / 26) / (1 / 3),
    "verdict": "CONFIRMED. The stored 0.346 IS the grade >=3 thrombocytopenia rate under the ledger's "
               "rate/(1/3) convention, and all three thrombocytopenia events were grade III-IV. My M.141c "
               "note that the two admissible readings 'agree exactly because 9 = 3x3' was arithmetically "
               "right but conflated two different events; the charge is the thrombocytopenia one.",
    "what_is_NOT_charged_and_runs_against_us": (
        "Grade III-IV NEUTROPENIA. Nine dogs (34.6%) had neutropenia, 'grade I or II in most cases', so up to "
        "four were grade III-IV and none of them is charged. Grade >=3 marrow events could therefore be up to "
        "7 of 26 (26.9%), a charge of up to 0.808 against the stored 0.346 -- about 2.3x. This does NOT change "
        "the T systemic verdict, which already FAILS at MARROW 1.079: the row fails by MORE than recorded, not "
        "less. Recorded because an unfavourable correction is applied at once, and because a later pass that "
        "re-derives this figure must not read the omission as headroom."
    ),
}


def the_cytarabine_charge_reconstructs_and_its_omission_is_named() -> bool:
    """Guard: the stored load must BE the convention applied to the counts, and the uncharged half recorded.

    Fails if the grade >=3 neutropenia omission is ever dropped from the record, because the next pass would
    then see an under-charge as spare headroom on a row that already fails.
    """
    c = CYTARABINE_MARROW_CONFIRMED
    return (abs(c["under_the_ledger_convention"] - c["stored_marrow_load"]) < 1e-3
            and c["verdict"].startswith("CONFIRMED")
            and "fails by MORE than recorded" in c["what_is_NOT_charged_and_runs_against_us"])
