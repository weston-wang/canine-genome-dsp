"""M.133 -- the cure fraction run BACKWARDS, and the attribution correction reading the whole paper forced.

M.132 found that PMID 34950726 reports a cure fraction and that this package consumes it only for harm. Two
corrections followed, one relayed in and one found by reading the paper rather than its abstract.

CORRECTION ONE, RELAYED, AND IN THIS LINE'S FAVOUR. A cure fraction is not weak evidence to be declined; it is on
this project's PERMITTED list for CLEARING evidence, and the bone line settled why: a MEDIAN measures how long a
tumour was held down, which is holding evidence, but a TAIL is clearing evidence, because an arrested tumour
resumes when the arrest is withdrawn and a dog still disease-free several course-lengths after the last dose had
cells removed rather than stopped. That makes a clinical endpoint the STRONGEST evidence on this project rather
than the weakest -- measured in the animal, over the right duration, with the treatment withdrawn, which is the one
condition a dish cannot reproduce. So M.132's "it may not become a potency" was too cautious about the evidence
class. The repair is to NAME THE STRATUM, not to decline the figure.

THE RATIO THAT MAKES IT CLEARING EVIDENCE, computed from the paper's own timings below: the treatment is withdrawn
roughly 3.7 course-lengths before the cure is scored (6.8 for the transplant-only series). Not a median held up
while dosing continued.

CORRECTION TWO, UNFAVOURABLE, AND IT CONTRADICTS THE MODULE THAT CITED THE PAPER. Reading the whole paper rather
than the abstract -- the defect class that has now changed an answer four times on this line -- the cure fraction
DOES NOT BELONG TO THE PERSISTENT EFFECTOR.
  * 40% cured WITH adoptive T cells against 30% in the same group's earlier CHOP + autoPBHSCT series, and the
    authors state the sample was "not sufficient to determine if the increased cure rate was due to the addition
    of ACT". They head a section "the lack of efficacy of ACT".
  * The disease-free interval was numerically WORSE, not better: median 199.5 days with ACT against 565 days in
    the historical transplant-only controls (p = 0.567).
  * Escalating the consolidation from 10 Gy to 12 Gy changed nothing either (DFI p = 0.296, OS p = 0.113, two
    cured dogs in each cohort) -- a measured dose-response NULL for the consolidation itself.
So `lymphoma_gap_closure.TBI_CONSOLIDATION_IS_NOT_PERSISTENT` says, citing this paper, that "consolidation sets up
the response; a persistent immune mechanism carries it". THE PAPER SAYS THE OPPOSITE: the consolidation carries the
cure fraction and the persistent mechanism did not separate from it. That sentence is withdrawn, and M.132's report
of it is corrected in the same motion.

WHAT THE NULL DOES NOT DO, per rule 15: it does not bound the CLASS, because it is not the same product. The
potency in this catalogue comes from PMID 22355761, whose product was CD8-DOMINANT (CD4:CD8 about 1:9) given as
three ESCALATING doses two weeks apart, mean 1.18e9 cells/m2. The product here was CD4-DOMINANT (about 2:1), given
as one to four infusions on an irregular schedule, mean 2.6e8 cells/m2 for the first infusion -- about 4.5x lower,
with the cytotoxic subset inverted, and the authors name both differences themselves as reasons the comparison
cannot be made. A null on a weaker, differently-composed product bounds THAT PRODUCT. It is not evidence against
the mechanism.

THE ARITHMETIC RUN BACKWARDS. Treating the cure fraction as an INPUT and asking what whole-course kill it implies,
rather than as an output checked against a median. In the cured dogs the burden went below one cell, so over the
course the net log-kill must cover the whole starting burden.
"""

from __future__ import annotations

import math

GROWTH_PER_DAY = 0.0903            # the line's bar
BURDEN_CLINICALLY_OBVIOUS = 1e11   # stage III-V high-grade B-cell LSA at diagnosis, this line's own figure

# --- the paper's own timings (PMID 34950726, DOI 10.3389/fvets.2021.787373), read from the text -------------
DIAGNOSIS_TO_TRANSPLANT_DAYS = 94.0    # mean (range 48-150): the CHOP induction
DISCHARGE_AFTER_TRANSPLANT_DAYS = 14.0  # "discharged from the hospital ~2 weeks after the transplant"
FIRST_ACT_AFTER_TRANSPLANT_DAYS = 74.0  # median (range 48-132)
SECOND_ACT_AFTER_FIRST_DAYS = 7.0       # median (range 5-28); 7 of 10 dogs had a second infusion
CURE_DEFINITION_DAYS = 730.0            # "disease-free for >= 2 years post-autoPBHSCT"
CURE_FRACTION_WITH_ACT = 0.40           # 4 of 10
CURE_FRACTION_TRANSPLANT_ONLY = 0.30    # the same group's earlier series, B-cell (19% for T-cell)

TBI_DOSE_ESCALATION_WAS_NULL = {
    "arms": "10 Gy in 2 fractions (5 dogs) vs 12 Gy in 2 fractions (5 dogs)",
    "dfi_p": 0.296, "os_p": 0.113, "cured_in_each_arm": 2,
    "reading": "a measured dose-response NULL for the consolidation, so more consolidation is not the lever",
}

THE_PRODUCT_IS_NOT_THE_SAME_PRODUCT = {
    "this_paper": "CD4-dominant (CD4:CD8 about 2:1), 1-4 infusions on an irregular schedule, first infusion mean "
                  "2.6e8 cells/m2, highest single dose 7.6e8 cells/m2",
    "the_potency_source_PMID_22355761": "CD8-dominant (CD4:CD8 about 1:9), THREE ESCALATING doses two weeks "
                                        "apart, mean 1.18e9 cells/m2",
    "direction": "about 4.5x lower dose with the cytotoxic subset INVERTED, both named by the authors themselves "
                 "as reasons the two outcomes cannot be compared",
    "consequence": "the null bounds THIS product, not the mechanism or the class (rule 15)",
}


def last_dose_day(with_act: bool = True) -> float:
    """Days from diagnosis to the last dose of the protocol, for the typical dog in the series."""
    if not with_act:
        return DIAGNOSIS_TO_TRANSPLANT_DAYS + DISCHARGE_AFTER_TRANSPLANT_DAYS
    return (DIAGNOSIS_TO_TRANSPLANT_DAYS + FIRST_ACT_AFTER_TRANSPLANT_DAYS + SECOND_ACT_AFTER_FIRST_DAYS)


def course_lengths_of_withdrawal(with_act: bool = True) -> float:
    """THE RATIO THAT MAKES THIS CLEARING EVIDENCE: how many course-lengths of withdrawal precede the scoring."""
    course = last_dose_day(with_act)
    withdrawn = (DIAGNOSIS_TO_TRANSPLANT_DAYS + CURE_DEFINITION_DAYS) - course
    return withdrawn / course


def implied_whole_course_kill(with_act: bool = True, burden: float = BURDEN_CLINICALLY_OBVIOUS,
                              growth: float = GROWTH_PER_DAY) -> float:
    """Run the cure fraction BACKWARDS: the gross per-day kill the cured stratum must have sustained.

    In the cured dogs the burden reached below one cell by the last dose, so over `course` days the NET rate
    (kill - growth) must cover ln(burden). Gross kill = net + growth. This is an INPUT-side derivation: nothing
    here is checked against a median, so it cannot be circular with the survival figures.
    """
    course = last_dose_day(with_act)
    return math.log(burden) / course + growth


#: The derivation, computed. Gross whole-course kill per day implied by each arm's cure fraction.
IMPLIED_KILL = {
    "chop_plus_transplant_plus_act": implied_whole_course_kill(True),
    "chop_plus_transplant_only": implied_whole_course_kill(False),
}

#: What it exceeds in this line's own catalogue and requirements. Context for the number, not a closure claim.
FOR_COMPARISON = {
    "T CNS requirement (the open row)": 0.17,
    "B systemic requirement": 0.04,
    "doxorubicin": 0.28, "tandem CAR-T": 0.20, "thiotepa consolidation": 0.13, "marrow graft": 0.106,
    "strongest vaccine (T-cell add-back)": 0.07133,
}

ATTRIBUTION = (
    "THE IMPLIED KILL BELONGS TO THE COMBINATION CHOP + TBI + AUTOLOGOUS TRANSPLANT, AND NOT TO THE ADDED T "
    "CELLS. No arm separates them -- 40% with ACT against 30% without, not significant, on ten dogs, with the "
    "disease-free interval numerically worse. So it may be used as evidence that a real canine protocol sustained "
    "a whole-course kill of this size, and may NOT be credited to any persistent-effector agent in this catalogue."
)

THE_STRATUM, STRATUM_EVIDENCE = (
    "disease status at apheresis: complete remission versus partial remission",
    "The one dog in PARTIAL remission at apheresis had the series' shortest disease-free interval (40 days) and "
    "shortest overall survival (182 days). Eight of ten were in complete remission. THIS LINE'S ENTRY CONDITION "
    "ALREADY CARRIES THAT SPLIT -- every row is scored after debulking, from complete remission after induction -- "
    "so the stratum is named and is already the one being modelled, rather than a new one. Not named by stage "
    "(III 5, IV 2, V 3) and not by consolidation dose (two cured in each TBI arm).",
)

WHAT_IS_WITHDRAWN = (
    "lymphoma_gap_closure.TBI_CONSOLIDATION_IS_NOT_PERSISTENT's sentence 'consolidation sets up the response; a "
    "persistent immune mechanism carries it', and M.132's report of it. The paper it cites says the opposite: the "
    "consolidation carries the cure fraction and the persistent mechanism did not separate from it. The rest of "
    "that entry -- that a one-time burst does not by itself produce a decade of holding -- was computed against "
    "the superseded ten-year bar and is neither confirmed nor denied here."
)


def the_cure_fraction_is_clearing_evidence_not_holding_evidence() -> bool:
    """The treatment is withdrawn for several course-lengths before the cure is scored."""
    return course_lengths_of_withdrawal(True) > 3.0 and course_lengths_of_withdrawal(False) > 6.0


def the_implied_kill_exceeds_the_open_rows_requirement() -> bool:
    """Favourable, and applied: a real canine protocol sustained more than the open row asks for."""
    return IMPLIED_KILL["chop_plus_transplant_plus_act"] > FOR_COMPARISON["T CNS requirement (the open row)"]


def it_is_not_credited_to_a_persistent_effector() -> bool:
    """The unfavourable half, asserted so it cannot be quietly dropped."""
    return ("not to the added t cells" in ATTRIBUTION.lower()
            and CURE_FRACTION_WITH_ACT - CURE_FRACTION_TRANSPLANT_ONLY < 0.11
            and THE_PRODUCT_IS_NOT_THE_SAME_PRODUCT["consequence"].startswith("the null bounds THIS product"))
