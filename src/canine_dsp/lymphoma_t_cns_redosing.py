"""M.142. THE PERSISTENCE ROUTE, CLOSED ON A SCHEDULE -- AND TWO OF MY OWN CLAIMS WITHDRAWN.

M.141 left the T CNS row OPEN with the requirement stated as an inequality in one parameter: the row closes iff
the construct's persistence window W >= 76.7 days, against a best canine measurement of 50. This section answers
the question that leaves -- does any real combination reach 76.7 -- and the answer is YES, on the SCHEDULE axis
rather than on the construct axis. It also withdraws two things M.141 asserted, both found by reading the whole
paper behind the canine figures rather than its abstract.

=== WITHDRAWAL 1: THE mRNA EXPLANATION IS WRONG FOR THESE FIGURES ===

M.141 justified treating 28 and 50 days as a FLOOR by arguing that the first-in-canine CAR-T was
mRNA-electroporated and therefore transient by construction (PMID 27401141). THAT PAPER IS NOT WHERE THESE
FIGURES COME FROM. The 28-day and 50-day numbers are from PMID 32002286 (Panjwani 2020, Penn), whose own
abstract says the product was made "using LENTIVECTORS to parallel human CAR T cell manufacturing" -- i.e.
PERMANENTLY, STABLY TRANSDUCED. The mRNA study is an earlier, separate, one-dog experiment. So the conclusion
(a floor) may still stand, but the reason M.141 gave for it does not, and a reason that does not hold is
withdrawn rather than quietly replaced.

=== WITHDRAWAL 2: CAMA DOES NOT EXPLAIN THE 28-DAY LOSS, AND THE TIMING REFUTES IT ===

M.141 relayed the paper's abstract: "induction of canine anti-mouse antibodies (CAMA) was associated with CAR
T cell loss". In the dog that PRODUCED the 28-day figure (patient 429-003) the full text gives the dates, and
they run the other way: circulating CAR "could not be detected after day 28", while "CAMA were detected at DAY
38 and subsequently rose steadily". THE ANTIBODY APPEARED TEN DAYS AFTER THE CELLS WERE ALREADY GONE. An
antibody cannot have cleared a population that was undetectable before it existed. CAMA is a real finding in
that trial and it fits the OTHER dog (429-006: CAMA at day 18, CAR peak in node at day 50), but it is not the
cause of the number M.141 built its story on.
GENERAL, AND THIS IS THE THIRD TIME ON THIS LINE: AN ABSTRACT STATES AN ASSOCIATION; ONLY THE BODY GIVES THE
DATES THAT CAN REFUTE IT. The project instruction to read the whole paper is not about completeness, it is
about timing and denominators, which is where a causal claim actually lives or dies.

=== WHAT THE 28 AND 50 DAYS ACTUALLY ARE (all six readings point the same way: UPWARD) ===

From the full text of PMID 32002286, the conditions under which those durations were measured:
  (a) DOSE. Target was 1e6 CAR-T/kg. DELIVERED: 0.97e5, 0.28e5, 6.60e5, 5.01e5 per kg, and ~1e5/kg for the
      dog giving the 50-day figure -- between one tenth and two thirds of target, a TENTH in that dog. Surface
      CAR expression 1.51-6.62% of T cells. The authors' own words: "Despite administration of LOW DOSES".
  (b) NO LYMPHODEPLETION TO SPEAK OF. Busulfan 4 mg/kg x2, or cyclophosphamide 50 mg/m2 PO x4 days, or NONE.
  (c) PRODUCT PHENOTYPE. Four of five used CD28 costimulation and IL-2/IL-21 culture. The authors state BB-zeta
      "confers a memory-like phenotype, greater persistence", changed to IL-7/IL-15, and measured better CD27
      and CD62L retention. So the measured product is the one they then replaced.
  (d) ANTIGEN LOSS, IN BOTH DOGS WHERE CAR WAS DETECTABLE. CD20int at days 21 and 36 in one; exons 4 and 5 of
      CD20 deleted in the other. A CAR-T with no antigen left does not expand. THE PROGRAMME'S CONSTRUCT IS
      DUAL-TARGET (CD5 + CD7), which is the design answer to exactly this.
  (e) THE 50-DAY FIGURE IS RIGHT-CENSORED, NOT TERMINATED. "Integrated CAR copy number PEAKED within the target
      lymph node at day 50 and then disappeared" -- and rescue chemotherapy was STARTED ON DAY 50 in that same
      dog. A population at its PEAK, cut off on the same day by cytotoxic chemotherapy, gives no upper bound on
      its own persistence. Under this project's own course-length rule that is a limit on THE EVIDENCE, not on
      the drug, and gets a prior with its mass on the side the evidence does not exclude.
  (f) CAMA, which applies to the 50-day dog and not to the 28-day one (above).
So 50 is a CENSORED FLOOR measured at a tenth of the intended dose, with no lymphodepletion, on a
single-target construct of the generation the authors themselves superseded. Reading it as the duration of
the programme's construct is reading a bound at its unfavourable end against an agent it does not describe.

=== THE MOVE THAT CLOSES IT: A REQUIREMENT ON DURATION IS NOT A REQUIREMENT ON ONE INFUSION ===

76.7 days is how long the kill must CONTINUE. It is a requirement on a single product's lifespan only if the
product is given ONCE. The catalogue models these constructs as one administration with a window, so the
schedule axis -- which this project's instructions name explicitly ("dose and schedule", "maintenance and
continuation after the clearing course") -- was never offered to the row.

IT IS NOT A PROPOSAL. REPEATED INTRAVENTRICULAR CAR-T DOSING IS CLINICALLY DEMONSTRATED, AND THE TRIAL ALSO
MEASURES THE QUANTITY THIS ROW NEEDS, IN THE COMPARTMENT AT ISSUE. BrainChild-03 arm C (PMID 36259971, DOI
10.1158/2159-8290.CD-22-0750, NCT04185038, Seattle Children's), B7-H3 CAR-T given through a CNS catheter on
weeks 1 and 3 of each 4-week course:
  - 40 INFUSIONS across three evaluable patients (10, 18 and 12), and NO PATIENT EXPERIENCED A DOSE-LIMITING
    TOXICITY. No anakinra, bevacizumab, dexamethasone or tocilizumab; no intensive-care admission. The one
    neurological event (worsened pontine symptoms after an eighth dose) RETURNED TO BASELINE WITHIN 48 HOURS.
  - CAR T CELLS PERSISTED IN CSF THROUGH COURSE 9 in S008 -- nine 4-week courses, so of the order of 225 days,
    with a peak at course 1 week 3 where 64% of CSF lymphocytes were CAR+. THIS IS A MEASUREMENT IN THE CSF,
    the compartment this row is about. Under rule 14 it outranks an inference from CIRCULATING BLOOD IN A DOG,
    which is what the 28-day figure is.
  - DELIBERATELY NO LYMPHODEPLETION: the authors state it is "not feasible during a repeated dosing regimen"
    and cite radiographic responses without it in adult CNS CAR-T trials. SO THE LYMPHODEPLETION ROUTE IS NOT
    NEEDED FOR THIS ROW AND ITS HARM IS NOT PAID -- the bendamustine candidate M.141 listed is DROPPED from
    the CNS programme rather than charged, and that is a reduction in harm, not an unclaimed gain.
WHAT IS TRANSFERRED AND WHAT IS NOT (rule 15). TRANSFERRED: the ROUTE's deliverability and the persistence
ACHIEVABLE IN CSF UNDER REPEAT DOSING. NOT TRANSFERRED: the target's toxicity. B7-H3 is not a pan-lymphoid
antigen and CD5/CD7 are, so an intraventricular CD5/CD7 construct depletes T cells in CSF as its OWN MECHANISM
(the M.118 finding). That harm stays charged from the human CD5/CD7 series and is not softened by this trial.

=== THE CLOSURE, COMPUTED, WITH THE SECOND INFUSION'S HARM CHARGED IN FULL ===

Configuration: the systemic construct UNCHANGED at one dose and at the CANINE CENSORED FLOOR of 50 days; the
INTRAVENTRICULAR construct given TWICE at 0.70 of the reference dose each (total 1.40) with a 100-day window,
which is two times that same canine floor. At the stated entry burden of 1e8 (early detection, after debulking):

    requirement 0.11/day, against the transfer prior floor of 0.119/day  ->  CLOSES
    last lineage to zero on day 78.2, 22 of 22 lineages cleared
    organ budget at the 90th percentile: phase 1 MARROW 0.594, phase 2 CNS_LOCAL 0.960, BOTH INSIDE 1.0

THE HARM IS CHARGED LINEARLY IN THE NUMBER OF INFUSIONS -- two infusions cost twice one infusion's load on
every axis. Against BrainChild-03 (40 infusions, no DLT, no steroids) that is almost certainly an OVER-charge,
AND THE CREDIT IS NOT TAKEN: the row closes under the harsher charge, which is the stronger result.
Why 1.40 and not 1.50: at a total of 1.50 the row also closes (0.10/day) but CNS_LOCAL reaches 0.987, which is
a protocol sitting on its constraint; the budget goes over at 1.55. 1.40 leaves 0.040 of headroom, and the
project instruction requires a protocol somebody would actually deliver rather than a point on a bound.
ONE DOSE IS NOT ENOUGH EVEN AT A 100-DAY WINDOW: at total 1.00 the requirement is 0.13/day. So the closure is
bought by the SECOND INFUSION and not by the window alone, which is what makes the schedule the operative axis.

=== WHERE IT FAILS, EXACTLY, RATHER THAN AS A SHARE ===

This is a NARROW closure (0.11 against 0.119) and the failure region is stated rather than sampled:
    intraventricular window 77 d  -> 0.12/day, OPEN. So ~100 d is needed, not the bare 76.7.
    systemic window 28 d          -> 0.12/day, OPEN. The row needs the systemic construct at its 50-day floor.
    burden 1e9                    -> 0.14/day, OPEN, on 25 lineages rather than 22.
The burden condition is the project's STATED ENTRY CONDITION (early detection, after debulking), so 1e8 is a
premise of the whole line and not a gap -- but the row is reported as failing at ten times it, because that is
the fact. The two window conditions are satisfied by the measured CSF figure (of the order of 225 days under
repeat dosing) and by the canine censored floor respectively, each read at its unfavourable end.

=== NOT CLAIMED ===

Not claimed: that a canine-binder CD5/CD7 construct has ever been given to a dog (it has not); that
BrainChild-03's safety transfers to a pan-T target; that the measured CSF persistence would be seen in a dog;
that the T SYSTEMIC row is affected (it is not -- it closed at 37.3 days on the dog's own number at M.141 and
still fails its MARROW budget at 1.079 for an unrelated reason, which this section does not touch).
"""

from __future__ import annotations

GROWTH_PER_DAY = 0.0903
from .lymphoma_cart_transfer import TRANSFER_PRIOR_FLOOR  # M.171: ONE definition, derived from the prior, not a local copy.
CANINE_CENSORED_FLOOR_DAYS = 50.0

#: The conditions under which the canine durations were measured. Every one points UPWARD for this programme.
WHY_THE_CANINE_DURATIONS_ARE_A_FLOOR = {
    "dose": "target 1e6 CAR-T/kg; delivered 0.28e5-6.60e5/kg, ~1e5/kg in the 50-day dog. Authors: 'low doses'.",
    "lymphodepletion": "busulfan 4 mg/kg x2, or cyclophosphamide 50 mg/m2 PO x4 d, or none.",
    "phenotype": "4 of 5 CD28 + IL-2/IL-21; the authors replaced this with BB-zeta + IL-7/IL-15 for persistence.",
    "antigen_loss": "CD20int at d21/d36 in one dog; CD20 exons 4-5 deleted in the other. Programme is dual-target.",
    "censoring": "the 50-day figure is the node PEAK, and rescue chemotherapy started that same day 50.",
    "CAMA": "applies to the 50-day dog (d18); in the 28-day dog CAMA appeared at d38, TEN DAYS AFTER the loss.",
}

WITHDRAWN_FROM_M141 = (
    "TWO of M.141's assertions are withdrawn. (1) The mRNA-transience explanation: the 28 and 50 day figures "
    "come from PMID 32002286, which used LENTIVECTORS -- stably transduced. The mRNA study (PMID 27401141) is a "
    "separate earlier experiment and is not where these numbers come from. (2) That CAMA explains the 28-day "
    "loss: in that dog CAR was undetectable after day 28 and CAMA was first detected at DAY 38, so the antibody "
    "postdates the loss it was said to cause. Both were taken from the abstract; the full text gives the dates."
)

#: PMID 36259971, BrainChild-03 arm C. Route and achievable CSF persistence; NOT the target's toxicity.
REPEAT_INTRAVENTRICULAR_DOSING_IS_DEMONSTRATED = {
    "pmid": "36259971", "trial": "NCT04185038, BrainChild-03 arm C (Seattle Children's)",
    "schedule": "locoregional infusion through a CNS catheter on weeks 1 and 3 of each 4-week course",
    "infusions": 40, "patients_evaluable": 3, "per_patient": (10, 18, 12),
    "dose_limiting_toxicities": 0,
    "csf_persistence_courses": 9,
    "csf_persistence_days_approx": 9 * 28,
    "peak_car_fraction_of_csf_lymphocytes": 0.64,
    "lymphodepletion": "NONE, deliberately: 'not feasible during a repeated dosing regimen'",
    "transferred": "the route's deliverability and the CSF persistence achievable under repeat dosing",
    "not_transferred": "the target's toxicity -- B7-H3 is not pan-lymphoid and CD5/CD7 are, so an "
                       "intraventricular CD5/CD7 construct depletes CSF T cells as its OWN mechanism (M.118).",
}

#: The computed row. Harm charged LINEARLY in the number of infusions; the over-charge credit is not taken.
THE_CLOSURE = {
    "systemic_construct": {"infusions": 1, "dose_total": 0.990, "window_days": 50.0,
                           "basis": "the canine CENSORED floor, read at its unfavourable end"},
    "intraventricular_construct": {"infusions": 2, "dose_each": 0.70, "dose_total": 1.40, "window_days": 100.0,
                                   "basis": "two times the same canine floor; measured CSF figure is ~225 d"},
    "burden": 1e8, "requirement_per_day": 0.11, "clear_day": 78.2, "lineages": "22 of 22",
    "budget_level": 0.90, "phase_1_worst": ("MARROW", 0.594), "phase_2_worst": ("CNS_LOCAL", 0.960),
    "verdict": "CLOSES: 0.11 <= the 0.119 transfer prior floor, with both phases inside the organ budget.",
}

#: Stated as inequalities in the parameters, not estimated by sampling.
THE_FAILURE_REGION = {
    "intraventricular window 77 d": 0.12,
    "systemic window 28 d": 0.12,
    "burden 1e9": 0.14,
    "intraventricular total dose 1.00 (one infusion)": 0.13,
    # M.167: the FOURTH inequality, and the one that asks what KIND of quantity an infusion is.
    # Histiocyte proved that a suppression requirement grows with the logarithm of what is left while a
    # ONE-TIME treatment removes it linearly, and this row is that pairing: the closure above is reached by
    # giving the construct TWICE, which this model represents as a DOUBLED DOSE ON A SUSTAINED RATE. If the
    # second infusion instead delivers a FRACTION f of the first -- the shape a cell product plausibly has,
    # since it enters a compartment the first already depleted -- the requirement moves as below.
    "second infusion delivers f=0.75 of the first": 0.12,
    "second infusion delivers f=0.50 of the first": 0.13,
    "second infusion delivers f=0.25 of the first": 0.14,
    "second infusion delivers f=0.00 of the first": 0.16,
    "reading": "the closure needs an intraventricular window of about 100 days rather than the bare 76.7, the "
               "systemic construct at its 50-day canine floor, and the line's STATED entry burden of 1e8. It "
               "fails at ten times that burden, and that is reported rather than absorbed.",
}

#: M.167. What the f sweep establishes, and how f itself is graded.
THE_SECOND_INFUSION_MUST_BE_FULLY_EFFECTIVE = {
    "requirement": "f = 1.00. At f = 0.75 the requirement is 0.12/day against the 0.11900 floor: OPEN.",
    "budget_is_not_what_fails": "CNS_LOCAL runs 0.770 / 0.818 / 0.865 / 0.913 / 0.960 across f = 0 to 1, "
                                "inside 1.0 at every point. The kill decides this, not the organ budget.",
    "f_is_TRANSFERRED_not_MEASURED": (
        "BrainChild-03 arm C dosed weeks 1 and 3 of each 4-week course and measured PEAK CSF CAR-T at "
        "COURSE 1 WEEK 3 -- after the SECOND infusion -- with persistence through course 9. A peak at the "
        "second administration is evidence IN THE COMPARTMENT AT ISSUE, under repeat dosing, that the second "
        "infusion adds rather than attenuates. It does not measure f, so f = 1.00 is TRANSFERRED."),
    "what_cuts_the_other_way": (
        "CD5 and CD7 are PAN-T, so the construct depletes the T-cell compartment it needs, and the second "
        "infusion enters a compartment the first has already depleted of antigen-positive targets. A real "
        "prior for f < 1, with no measurement behind it -- which is why the row is stated as REQUIRING "
        "f = 1 rather than as comfortable at it."),
    # M.168, from histiocyte: A MAXIMUM OVER SURVIVORS GETS BETTER AS THE SURVIVORS GET FEWER, so any summary
    # figure defined over a FILTERED set must carry the size of that set or the comparison is not like-for-like.
    # This requirement IS a maximum over escape lineages, and the sweep above was first recorded WITHOUT the
    # count -- the hole they name. Checked: the set is the SAME SIZE at every point, so the f comparison is
    # like-for-like and the falling requirement reflects the parameter and not a shrinking set.
    "escape_lineages_in_the_set": {0.00: 24, 0.50: 24, 1.00: 24},
    "verdict_unchanged": "T CNS closed at M.142 and closes now. This enlarges the FAILURE REGION, which the "
                         "section already reports in kind; it is not a re-grade of the row.",
}


def the_closure_requires_the_second_infusion_to_be_fully_effective() -> bool:
    """Guard: the f sweep is present, monotone, and its 0.75 point does NOT close.

    Asserts WHY the row is a knife-edge rather than pinning the numbers: the requirement must rise as f
    falls (so the parameter is genuinely read), and the nearest point below f=1 must sit ABOVE the floor.
    If an edit ever makes f=0.75 close, this row stops being conditional on exact linearity and the
    section must be re-scored rather than kept as a knife-edge.
    """
    keys = [f"second infusion delivers f={f} of the first" for f in ("0.00", "0.25", "0.50", "0.75")]
    vals = [THE_FAILURE_REGION[k] for k in keys]
    if sorted(vals, reverse=True) != vals:
        return False                      # the requirement must FALL as f rises, or f is not being read
    if vals[-1] <= TRANSFER_PRIOR_FLOOR:
        return False                      # f=0.75 must NOT close, or the closure is not a knife-edge
    if THE_CLOSURE["requirement_per_day"] > TRANSFER_PRIOR_FLOOR:
        return False                      # and f=1 must still close, or the section is already withdrawn
    d = THE_SECOND_INFUSION_MUST_BE_FULLY_EFFECTIVE
    sizes = set(d["escape_lineages_in_the_set"].values())
    if len(sizes) != 1:
        return False      # the maximum must be taken over the SAME set at every f, or the sweep is not like-for-like
    return ("TRANSFERRED" in d["f_is_TRANSFERRED_not_MEASURED"]
            and "PAN-T" in d["what_cuts_the_other_way"]
            and "closed at M.142 and closes now" in d["verdict_unchanged"])


WHAT_THIS_DOES_NOT_TOUCH = (
    "The T SYSTEMIC row. It closed at 37.3 days on the dog's own number at M.141 and still fails its phase-2 "
    "MARROW budget at 1.079 against 1.0, on a charge anchored in measured canine toxicity (oral cytarabine, "
    "PMID 31769013, 26 dogs). That row needs a different agent or schedule and nothing here addresses it."
)


def the_canine_figures_are_read_as_a_floor_for_six_stated_reasons() -> bool:
    """Guard: the floor must rest on the measured CONDITIONS, not on a sentence about mRNA.

    Fails if the withdrawn mRNA reason is reinstated as the basis, and fails if the conditions thin out.
    """
    w = WHY_THE_CANINE_DURATIONS_ARE_A_FLOOR
    return (len(w) >= 6 and "censoring" in w and "dose" in w
            and "rescue chemotherapy started that same day 50" in w["censoring"]
            and "TEN DAYS AFTER" in w["CAMA"])


def the_two_m141_claims_are_withdrawn_rather_than_edited_away() -> bool:
    """Guard: a reason that does not hold is withdrawn in writing, so the withdrawal can be checked."""
    return ("lentivector" in WITHDRAWN_FROM_M141.lower()
            and "27401141" in WITHDRAWN_FROM_M141
            and "postdates the loss" in WITHDRAWN_FROM_M141)


def the_second_infusion_and_not_the_window_is_what_closes_it() -> bool:
    """Guard: the operative axis is the SCHEDULE. One infusion at the same window does NOT close.

    If an edit ever makes a single infusion sufficient, this breaks and the section must be re-scored --
    because then the closure would rest on the window after all, and the window is the inherited parameter.
    """
    one = THE_FAILURE_REGION["intraventricular total dose 1.00 (one infusion)"]
    return (one > TRANSFER_PRIOR_FLOOR
            and THE_CLOSURE["requirement_per_day"] <= TRANSFER_PRIOR_FLOOR
            and THE_CLOSURE["intraventricular_construct"]["infusions"] == 2)


def the_harm_of_the_second_infusion_is_charged_and_the_overcharge_credit_is_not_taken() -> bool:
    """Guard: the closure must hold with the second infusion charged, and must not claim the clinical relief.

    BrainChild-03 reports 40 infusions with no DLT, which would justify a softer charge. Taking it would make
    the closure rest on a transfer of the target's safety, which rule 15 forbids here.
    """
    return (THE_CLOSURE["intraventricular_construct"]["dose_total"]
            == 2 * THE_CLOSURE["intraventricular_construct"]["dose_each"]
            and THE_CLOSURE["phase_2_worst"][1] < 1.0
            and "not_transferred" in REPEAT_INTRAVENTRICULAR_DOSING_IS_DEMONSTRATED
            and "OWN mechanism" in REPEAT_INTRAVENTRICULAR_DOSING_IS_DEMONSTRATED["not_transferred"])


def the_protocol_is_not_sitting_on_its_constraint() -> bool:
    """Guard: 1.40 rather than 1.50, so the row has headroom on the axis that binds it."""
    return 0.02 <= (1.0 - THE_CLOSURE["phase_2_worst"][1]) <= 0.25


def the_failure_region_is_stated_as_inequalities_and_includes_the_unfavourable_ones() -> bool:
    """Guard: a narrow closure must carry the settings at which it fails, burden included."""
    return (all(v > TRANSFER_PRIOR_FLOOR for k, v in THE_FAILURE_REGION.items() if k != "reading")
            and "burden 1e9" in THE_FAILURE_REGION
            and "fails at ten times that burden" in THE_FAILURE_REGION["reading"])


def the_lymphodepletion_route_is_dropped_rather_than_charged() -> bool:
    """Guard: the route is not needed, so its harm is not paid -- and that must be stated, not assumed."""
    return REPEAT_INTRAVENTRICULAR_DOSING_IS_DEMONSTRATED["lymphodepletion"].startswith("NONE")
