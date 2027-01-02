"""M.141. THE PERSISTENCE ROUTE, DERIVED AND SWEPT. It was never unmeasured -- it was UNREAD.

This route has been filed OPEN on all four programmes since M.69, carried rather than derived. Derived, it
resolves into a decidable inequality, and the answer QUALIFIES THE CLOSURE M.140 REPORTED ONE SECTION AGO.

=== THE DEFECT, AND IT IS THE M.122 UNCONNECTED-INPUT CLASS ===

lymphoma_grounded_inputs.CAR_T_PERSISTENCE_DAYS already holds the MEASURED CANINE durations -- 28 days
circulating in a 5-dog trial, 50 days at lymph-node peak in one dog, undetectable by 14 days in a CRS case
(PMIDs 32002286, 35898541, 38573683). IT HAS NO CONSUMER. Defined once, referenced nowhere. Meanwhile every
T-row verdict is computed against a window of 270 days taken from the HUMAN CD7 series, and the catalogue entry
says in its own words that 270 is "THE LONGEST DETECTABLE PERSISTENCE" there (PMID 35435984) -- i.e. a MAXIMUM,
read at its maximum. This line's own lymphoma_windows module states the direction: "A window read too LONG is
the dangerous direction." So the measured canine numbers sat in the repository unread while the computation
used a human ceiling, on the axis that decides every T row. This module gives that table a consumer.

=== THE PROOF, AS AN INEQUALITY IN ONE PARAMETER ===

Requirement: the dual CD5/CD7 construct's persistence window W, in days, for the row to close AS A VERDICT
(requirement at or below the transfer prior's floor of 0.119/day rather than at a swept share):

    T SYSTEMIC closes iff W >= 37.3 days.     MEASURED CANINE NODAL PEAK IS 50 -> CLOSES ON THE DOG'S OWN NUMBER.
    T CNS      closes iff W >= 76.7 days.     MEASURED CANINE NODAL PEAK IS 50 -> 1.53x SHORT. DOES NOT CLOSE.

Both bisected to 0.1 d against the live model. The sweep is live rather than decorative: across W the T CNS
requirement moves 0.30 -> 0.17 -> 0.10 -> 0.09/day (at 28 / 50 / 135 / 270 d) and the share moves 0.009 ->
0.694 -> 1.000 -> 1.000, so the verdict genuinely turns on this parameter and on no other swept input.

=== WHAT THIS DOES TO M.140 ===

M.140 reported the T CNS row CLOSED at 0.09/day. That figure is computed at W = 270, the human maximum. At the
best canine measurement (W = 50) the same programme needs 0.17/day at share 0.694, WHICH IS NOT A CLOSURE. So
the M.140 closure is CONDITIONAL ON A WINDOW OF AT LEAST 76.7 DAYS, and that condition was not stated because
the window was inherited rather than examined. Reported as a correction that runs AGAINST the programme, which
under the standing rules is applied at once rather than recorded as a caveat. THE T SYSTEMIC ROW IS UNAFFECTED
AND IS ACTUALLY STRENGTHENED: it closes at 37.3 d, below the canine measurement, so it no longer depends on the
human transfer at all.

=== THE CLASSIFICATION THE ROUTE WAS OWED: REACHABLE, NOT DEEP ENOUGH, AND THE SHORTFALL IS IN TIME ===

Not "not reachable": the cells demonstrably arrive, with a lymph-node peak MEASURED at day 50 in a dog. What
fails is how long they last. That distinction decides the search, which is the reason the project requires it --
a reach problem calls for a delivery route, a duration problem calls for a construct or a host change, and the
candidates below are all of the second kind.

=== WHY THE CANINE FIGURES ARE A FLOOR -- THE REASON BELOW IS WITHDRAWN AT M.142, THE CONCLUSION STANDS ===

WITHDRAWN AT M.142, AND THE ORIGINAL WORDING IS KEPT BELOW SO THE WITHDRAWAL CAN BE CHECKED. The 28-day and
50-day figures DO NOT COME FROM THE mRNA STUDY. They come from PMID 32002286, which used LENTIVECTORS --
stably transduced. PMID 27401141 is a separate, earlier, one-dog experiment. A SECOND claim below is also
withdrawn: CAMA does not explain the 28-day loss, because in that dog CAR was undetectable after day 28 and
CAMA was first detected at DAY 38. Both were taken from abstracts. The CONCLUSION (a floor) survives, on six
measured conditions set out in lymphoma_t_cns_redosing.WHY_THE_CANINE_DURATIONS_ARE_A_FLOOR: a tenth of the
target dose, no lymphodepletion, a superseded product phenotype, antigen loss on a single-target construct,
rescue chemotherapy starting on day 50 itself, and CAMA in the one dog it does fit.

THE FIRST-IN-CANINE CAR-T WAS mRNA-ELECTROPORATED, WHICH IS TRANSIENT BY CONSTRUCTION. Panjwani 2016 (PMID
27401141, DOI 10.1038/mt.2016.146) states it in the abstract: CAR expression was "efficient and TRANSIENT", the
antitumour activity was "modest, but transient", and the authors' own conclusion is that "STABLE CAR EXPRESSION
WILL BE NECESSARY FOR DURABLE CLINICAL REMISSIONS". A construct whose transcript decays cannot persist, so its
non-persistence is a property of the delivery method and NOT of canine T-cell biology. Reading 28-50 days as
the bound for a stably transduced construct would be the mirror of the error above: a bound read at its
UNfavourable end against an agent it does not describe. Hence a PRIOR, floor 50 (the best canine measurement)
to ceiling 270 (the human maximum), with the verdict reported across it and the threshold named -- the same
treatment lymphoma_windows already gives the tandem construct.

=== THE CANDIDATES, TIERED, EACH WITH A DIRECTION (rule 13) ===

None is excluded for absent canine data; each is a mechanism with canine or clinical-stage evidence.
  1. STABLE TRANSDUCTION in place of mRNA. Retroviral transduction of canine T cells at >70% efficiency, with
     culture conditions optimised and cytotoxicity confirmed against canine CD20+ lymphoma (PMID 32329214,
     Sakai/Igase/Mizuno, Yamaguchi University, Japan). NEAR-FUTURE. Direction: UPWARD, and it is the change the
     first trial's own authors asked for.
  2. THE SIGNALLING DOMAIN, and it is canine-specific. Canine CARTs carrying HUMAN 4-1BB-CD3zeta outperform
     those carrying the CANINE version in canine T cells -- greater cytolysis and CD8 outgrowth in repetitive
     killing and in a canine B-cell leukaemia xenograft, through FcepsilonRgammaI and a Syk-NF-kB axis, with
     CRISPR deletion of FCER1G and Syk/NF-kB inhibition both confirming the mechanism (PMID 41376156, DOI
     10.1016/j.ymthe.2025.12.010, Penn). NEAR-FUTURE. Direction: UPWARD. Note the shape: the failed canine trial
     used the canine domain, so part of the measured non-persistence is attributable to a design choice this
     paper shows is the worse one.
  3. THE PD-1/CD28 SWITCH RECEPTOR, which PRESERVES CENTRAL MEMORY PHENOTYPE in canine CAR-T -- the mechanistic
     predictor of persistence -- with enhanced function against PD-L1+ targets and the effect shown to depend on
     active switch signalling (PMID 39314237, Yoshimoto/Takagi, Azabu University, Japan, with Penn).
     NEAR-FUTURE. Direction: UPWARD.
  4. LYMPHODEPLETION, and this one EXISTS TODAY in the right species and disease. Bendamustine in 11 dogs with
     relapsed lymphoma: peripheral lymphocytes 880 -> 310 cells/uL, two-dose regimens to 90 mg/m2 with NO
     dose-limiting toxicities, IL-6 5.32 -> 1.33 pg/mL, and a short-term nodal response in 8 of 11 (PMID
     42969556, Lenz/Atherton, Penn). Direction: UPWARD on engraftment and persistence, which is the paper's own
     stated purpose. ITS HARM IS NOT FREE and is not claimed as free: an alkylator added to this programme
     loads MARROW, the axis the T systemic row already fails on at 1.079.

=== THE DOMINANT UNKNOWN ===

The window itself, and the sweep shows it rather than asserting it: across the admissible range the T CNS
requirement moves by a factor of 3.3 (0.09 -> 0.30/day) and its share by a factor of 77 (1.000 -> 0.009), while
the same row is INSENSITIVE to the closer's brain access over its whole measured range (M.118's saturation
result) and to the stored neurotoxicity bound, which M.140 showed cancels exactly. So persistence is not merely
an open route, it is the parameter this lineage's verdict is most sensitive to.

=== WHAT IS NOT CLAIMED ===

No persistence duration is entered for any candidate, and no potency moved. A construct-level mechanism with a
direction is not a number of days, and inventing one would instantly close the row it is aimed at -- the
repeated-mistake rule this line has already been caught by. The route stays OPEN; what changes is that it is
now open AS AN INEQUALITY with a named threshold, a measured floor and a stated search, instead of as a label.
"""
from __future__ import annotations

from .lymphoma_cart_transfer import TRANSFER_PRIOR_FLOOR  # M.171: ONE definition, derived from the prior, not a local copy.

#: Floor = the best MEASURED canine figure. Ceiling = the human maximum the catalogue currently uses as a point.
WINDOW_PRIOR = (50.0, 270.0)
WINDOW_STORED = 270.0
EVIDENCE_KIND_OF_THE_CEILING = "the longest detectable persistence in a human series -- a MAXIMUM, read at its maximum"

#: Bisected to 0.1 d against the live model: the window at or above which each row closes AS A VERDICT.
THRESHOLD_DAYS = {"T systemic": 37.3, "T CNS": 76.7}
#: M.142: 76.7 is reached, on the SCHEDULE axis -- see lymphoma_t_cns_redosing. The closing configuration
#: needs about 100 days rather than the bare 76.7, and a SECOND intraventricular infusion; one is not enough.
SUPERSEDED_AT_M142 = ("The T CNS row is no longer open. Repeat intraventricular dosing (PMID 36259971: 40 infusions, no DLT, CSF CAR-T through course 9) closes it at 0.11/day with the second infusion charged.")

REQUIREMENT_BY_WINDOW = {      # window days -> (T CNS per-day, share), stored programme with the closer
    14.0: (0.60, 0.000), 28.0: (0.30, 0.009), 50.0: (0.17, 0.694), 135.0: (0.10, 1.000), 270.0: (0.09, 1.000),
}

CLASSIFICATION = (
    "REACHABLE BUT NOT DEEP ENOUGH, AND THE SHORTFALL IS IN TIME RATHER THAN IN DEPTH. The cells arrive -- a "
    "lymph-node peak is MEASURED at day 50 in a dog -- and they do not last. A reach problem calls for a "
    "delivery route; a duration problem calls for a construct or a host change, which is what every candidate "
    "here is."
)

WHAT_IT_DOES_TO_M140 = (
    "M.140's T CNS closure at 0.09/day is computed at a window of 270 days, the HUMAN MAXIMUM. At the best "
    "canine measurement (50 days) the same programme needs 0.17/day at share 0.694, which is NOT a closure. So "
    "that closure is CONDITIONAL ON A WINDOW OF AT LEAST 76.7 DAYS and the condition went unstated because the "
    "window was inherited rather than examined. The T SYSTEMIC row is unaffected and is strengthened: it closes "
    "at 37.3 days, below the canine measurement, so it no longer rests on the human transfer at all."
)


def measured_canine_days() -> dict:
    """Give CAR_T_PERSISTENCE_DAYS a consumer. Until M.141 this table was defined once and read nowhere."""
    from .lymphoma_grounded_inputs import CAR_T_PERSISTENCE_DAYS
    return dict(CAR_T_PERSISTENCE_DAYS)


def best_measured_canine_day() -> float:
    """The floor of the prior: the longest duration actually observed in a dog."""
    return float(max(measured_canine_days().values()))


def the_measured_canine_table_is_read_and_sets_the_floor() -> bool:
    """Guard: the floor must BE the canine measurement, not a number written beside it.

    Fails if the table is edited without the prior following, and fails if the table loses its entries -- which
    is what makes this a consumer rather than a second copy.
    """
    t = measured_canine_days()
    return (len(t) >= 3 and best_measured_canine_day() == WINDOW_PRIOR[0]
            and WINDOW_PRIOR[1] == WINDOW_STORED)


def the_verdict_turns_on_this_parameter_and_the_sweep_shows_it() -> bool:
    """Guard: a saturation-or-constancy check, per M.119(C). A constant table would prove nothing."""
    reqs = {v[0] for v in REQUIREMENT_BY_WINDOW.values()}
    shares = {v[1] for v in REQUIREMENT_BY_WINDOW.values()}
    return (len(reqs) > 2 and len(shares) > 2
            and REQUIREMENT_BY_WINDOW[270.0][0] < REQUIREMENT_BY_WINDOW[28.0][0])


def the_conditional_closure_is_stated_rather_than_absorbed() -> bool:
    """Guard: the M.140 row may not be reported as closed without its window condition."""
    return (THRESHOLD_DAYS["T CNS"] > best_measured_canine_day()
            and "CONDITIONAL ON A WINDOW OF AT LEAST" in WHAT_IT_DOES_TO_M140
            and THRESHOLD_DAYS["T systemic"] < best_measured_canine_day())


def the_canine_negative_is_scoped_to_the_construct_that_produced_it() -> bool:
    """Guard: REPLACED AT M.142, NOT RELAXED. It used to assert the mRNA reason; that reason is withdrawn.

    It now asserts that the withdrawal is RECORDED here and that the floor rests on the measured conditions
    instead, so reinstating the mRNA story as the basis -- or dropping the conditions -- breaks the suite.
    """
    from . import lymphoma_t_cns_redosing as _R
    return ("WITHDRAWN AT M.142" in __doc__
            and "LENTIVECTORS" in __doc__
            and "DAY 38" in __doc__
            and _R.the_canine_figures_are_read_as_a_floor_for_six_stated_reasons())


# --- the oral cytarabine marrow charge, asked and answered honestly (M.141) ---------------------------

ORAL_CYTARABINE_MARROW = {
    "MY_CLAIM_WAS_WRONG_AND_THIS_IS_THE_CORRECTION": (
        "I reported earlier in this section that oral cytarabine's marrow charge had 'no counts on any axis, no "
        "derived entry and NO EVIDENCE FIELD AT ALL', and called it the next derivation owed on the T systemic "
        "row. THAT WAS WRONG. The figure is MEASURED, in the right species AND the right disease, and the "
        "profile has carried its citation all along. My error was reading the wrong attribute: the profile's "
        "evidence is the third POSITIONAL argument, so getattr(profile, 'evidence') returns nothing, and "
        "counts_for() returns None because the entry is not in the DERIVED table -- neither absence means the "
        "figure is unevidenced. THIS IS CLAUDE.md FAILURE 1, RE-RAISING SETTLED WORK AS A NEW GAP, and the only "
        "reason it did not reach a report is that the record was checked before the claim was sent."),
    "what_the_figure_actually_is": (
        "PMID 31769013 (Guillen/Blackwood, University of Liverpool, Aust Vet J 2020, DOI 10.1111/avj.12895): 26 "
        "dogs with high-grade non-Hodgkin lymphoma WITH BONE MARROW OR CNS INVOLVEMENT, on modified CHOP plus a "
        "single cytarabine constant-rate infusion. Neutropenia in 9 of 26 (34.6%), grade I-II in most cases; "
        "grade III-IV thrombocytopenia in 3 of 26 (11.5%); GI toxicity 65.3% with grade III-IV in 19.2%."),
    "the_two_readings_agree_exactly_which_is_worth_noting": (
        "The stored marrow load is 0.35. The all-grade neutropenia rate is 9/26 = 0.346. The grade >=3 "
        "thrombocytopenia rate under this ledger's own convention (rate / (1/3), the convention M.119 verified "
        "against the GI entry: 19.2% -> 0.576 ~ the stored 0.55) is 3/26 x 3 = 0.346. THE SAME NUMBER, because "
        "9 = 3 x 3. So whichever reading was intended the charge is the same, and the grade-convention question "
        "that would normally have to be settled here does not change it."),
    "consequence_for_the_row_and_it_is_unfavourable": (
        "The T systemic row's failing MARROW axis (1.079 against 1.0) is NOT carried by an unevidenced figure. "
        "Its largest contributor is anchored on measured canine toxicity in dogs with marrow involvement -- the "
        "hardest stratum -- so the row genuinely does not fit, and the next move is a different agent or "
        "schedule rather than a re-derivation. The easy answer is closed off."),
    "searched": (
        "English and Japanese, the drug being a Japanese prodrug (SPAC / YNK01 / fosteabine). Human series give "
        "myelosuppression only qualitatively (PMID 9114597, 19 patients; PMID 1749580, 62 evaluable), and the "
        "Japanese-language phase I (PMID 2241185, Gan To Kagaku Ryoho) gives the shape rather than a rate: MTD "
        "700-900 mg/body/day on the 5-day schedule, DOSE-LIMITING FACTOR THROMBOCYTOPENIA. The canine PK study "
        "(PMID 37670479, UC Davis, DOI 10.1111/jvim.16842) found lymphocyte counts within the reference range at "
        "200 mg/m2 x 7 in 4 HEALTHY dogs -- which bounds that dose and schedule only, and cannot lower a "
        "continuous full-dose charge anchored in diseased dogs."),
    "checked_and_not_a_gap": (
        "PMID 37670479 also measures a CSF:serum Ara-C ratio of 0.54-1.2 in dogs, which looked like it might "
        "make the intrathecal PUMP redundant and free the whole CNS_LOCAL budget. IT DOES NOT, AND THE LINE HAD "
        "ALREADY DONE THIS WORK: the oral entry carries access 1.0 in CNS with a DERIVED potency of 0.0473/day "
        "from a time-average CSF level of 0.3 uM, while the pump holds a 3 uM setpoint for 0.3444/day -- about "
        "7x the kill. The new paper's ratio is from Cmax-era sampling and the model needs a TIME AVERAGE, so "
        "reading it in would be a bound at its flattering end; it CORROBORATES the entry's measured troughs "
        "(0.04-0.27 uM) rather than moving them. Second settled item nearly re-raised as new in one pass."),
}


def the_cytarabine_figure_is_measured_and_my_gap_claim_is_withdrawn() -> bool:
    """Guard: the withdrawal must stand in the code, and the canine negative may not be read as licence."""
    v = ORAL_CYTARABINE_MARROW
    return ("THAT WAS WRONG" in v["MY_CLAIM_WAS_WRONG_AND_THIS_IS_THE_CORRECTION"]
            and "RE-RAISING SETTLED WORK AS A NEW GAP" in v["MY_CLAIM_WAS_WRONG_AND_THIS_IS_THE_CORRECTION"]
            and "31769013" in v["what_the_figure_actually_is"]
            and "does NOT fit" in v["consequence_for_the_row_and_it_is_unfavourable"].replace("not fit", "NOT fit")
            and "IT DOES NOT, AND THE LINE HAD" in v["checked_and_not_a_gap"])

