"""M.187. THE ROW REDUCES TO ONE INEQUALITY AGAIN, AND THIS TIME IT IS A RATE WITH TWO COHORTS BRACKETING IT.

According to PubMed; DOIs below. NOTHING SCORED. B CNS row open at M.147, open now.
"""

#: THE INEQUALITY, computed rather than argued. Same form as M.158's effective-access result.
THE_INEQUALITY = {
    "statement": "The B CNS row admits asparaginase ONLY IF its clinical immune-mediated event rate is below "
                 "1.47%. Below that it fits; at or above it the budget refuses at full dose.",
    "derivation": "M.181 measured phase-2 IMMUNE_MEDIATED at 0.956 at the conservative quantile, leaving 0.044 "
                  "of headroom. A load is rate / (one-in-three serious-event budget), so the admissible rate "
                  "is 0.044 x 0.3333 = 0.0147.",
    "why_dose_reduction_does_not_rescue_it": (
        "At a 10% event rate the load is 0.300 and the largest dose that fits is 0.147 of full. BUT THE SAME "
        "TRIAL MEASURED THE THRESHOLD: GRASPA reached asparagine depletion in 85% at 100 IU/kg, 71% at 150, AND "
        "NOT AT ALL AT 50 IU/kg. So half dose is already measured as insufficient, and 0.147 is far below half. "
        "THE DOSE THAT FITS THE BUDGET IS BELOW THE DOSE AT WHICH THE MECHANISM WORKS AT ALL -- which is a "
        "refusal by inequality, not an absence of data."),
    "WHICH_READING_THIS_IS_AND_WHY_IT_IS_THE_RIGHT_ONE": (
        "0.956 is the CONSERVATIVE QUANTILE. At the central estimate IMMUNE_MEDIATED is 0.346 (M.181), leaving "
        "0.654 of headroom, which admits asparaginase easily. M.157 settled which reading applies and M.148 "
        "settled the evidential direction: reading each input at its unfavourable end is REQUIRED for a closure "
        "claim, and M.148 read the row at each agent's OWN posterior and found the carrier UNDERCHARGED 3.333x, "
        "so the corner WIDENS. The conservative reading is the evidentially supported one and is not a choice."),
}

#: THE TWO COHORTS, AND THEY BRACKET THE THRESHOLD WITHOUT RESOLVING IT.
THE_RATE_IS_BRACKETED = {
    "upper_cohort_AND_IT_IS_A_CEILING_BY_CONSTRUCTION": (
        "NOR-GRASPALL 2016, 55 patients aged 1-45 with non-high-risk ALL (PMID 35344210, doi 10.1111/bjh.18152, "
        "Nordic/Baltic). 'Five patients (9.1%) developed clinical allergy associated with enzyme inactivation.' "
        "CRUCIALLY, EVERY PATIENT WAS ENROLLED BECAUSE THEY HAD ALREADY REACTED TO PEG-ASPARAGINASE -- the "
        "cohort is SELECTED FOR THE EVENT BEING MEASURED. So 9.1% is a CEILING on the rate in a naive patient, "
        "and by M.177's form a ceiling can only be pushed the way it points. Load 0.273, which refuses the row. "
        "Right disease, right age range, n=55, and the construct delivered: 96.1% reached enzyme activity "
        ">=100 iu/l at day 14, 90.9% completed replacement therapy, terminal half-life 15.3 days confirming a "
        "two-week schedule."),
    "lower_cohort_AND_IT_IS_A_BOUND": (
        "GRASPALL/GRAALL-SA2-2008, 30 unselected elderly patients, ZERO allergic reactions (PMID 26094614). "
        "Rule of three bounds that at 10%, i.e. load 0.300. M.186 already established this cannot show the "
        "construct safe; it is an absence in too small a cohort."),
    "THE_HONEST_STATEMENT": (
        "THE TRUE RATE FOR AN UNSELECTED PATIENT LIES BETWEEN 0 AND 9.1%, AND THE THRESHOLD THAT DECIDES THE "
        "ROW (1.47%) SITS INSIDE THAT INTERVAL. Neither cohort resolves it: one is an absence in 30, the other "
        "a presence in a population enriched for it. This is M.155's shape -- the row turns on one number whose "
        "two available readings straddle the line -- and under the standing rule it gets a prior and a sweep "
        "rather than a request for an assay."),
    "the_mechanism_that_makes_the_ceiling_a_strong_one": (
        "The 9.1% arose in patients with PRIOR SENSITISATION to PEG-asparaginase, so the event there is "
        "cross-reactivity against an antigen the immune system had already seen. A naive dog has no such prior "
        "exposure. That is a reason the naive rate should sit toward the bottom of the interval, stated as a "
        "direction and NOT as a number."),
}

#: Recorded per rule 20(f): the notices field returned a correction again, on the sibling paper.
A_PUBLISHED_CORRECTION_EXISTS_AND_IS_UNREAD = (
    "PMID 31760314 (eryaspase phase IIb in pancreatic cancer, doi 10.1016/j.ejca.2019.10.020) carries a "
    "published erratum: Eur J Cancer 2020;130:275-276, PMID 32151460, doi 10.1016/j.ejca.2020.02.004. Its "
    "abstract is not available. RECORDED UNREAD. It is on the PANCREATIC-CANCER paper, not on the ALL paper "
    "that supplies the 9.1%, so no figure used here depends on it -- but M.154 established this field is not "
    "vacuous on this line, and a null from it grades SWEPT, not CLEARED."
)

WHAT_WOULD_MOVE_THE_ROW = (
    "Not an assay. (1) A prior over the naive-patient clinical-allergy rate on the interval [0, 0.091], with "
    "the mechanism above putting its mass low, swept against the 0.0147 threshold -- this is the computation "
    "owed. (2) Whether a clinical allergy is the right thing to charge to a WHOLE-COURSE budget at all: the "
    "ledger carries a `reversible` field, and an acute premedicable reaction is a different object from the "
    "cumulative on-target B-cell aplasia that makes up most of the 0.956. THAT QUESTION IS ABOUT THE LEDGER'S "
    "CONVENTION AND IT MAY MATTER MORE THAN THE RATE, because it decides whether the 9.1% belongs on this axis."
)


def the_ceiling_is_not_read_as_the_naive_rate_and_the_threshold_is_inside_the_interval() -> bool:
    """Guard: the 9.1% must stay labelled a CEILING from a cohort selected for the event, the 0/30 must stay a
    BOUND, and the deciding threshold must stay recorded as INSIDE the interval rather than resolved either
    way. Both ends are places a later pass would read the half that suits it."""
    b = THE_RATE_IS_BRACKETED
    if "SELECTED FOR THE EVENT" not in b["upper_cohort_AND_IT_IS_A_CEILING_BY_CONSTRUCTION"]:
        return False
    if "too small a cohort" not in b["lower_cohort_AND_IT_IS_A_BOUND"]:
        return False
    if "SITS INSIDE THAT INTERVAL" not in b["THE_HONEST_STATEMENT"]:
        return False
    if "NOT as a number" not in b["the_mechanism_that_makes_the_ceiling_a_strong_one"]:
        return False
    # The conservative quantile must stay justified rather than merely chosen.
    if "is not a choice" not in THE_INEQUALITY["WHICH_READING_THIS_IS_AND_WHY_IT_IS_THE_RIGHT_ONE"]:
        return False
    return "Not an assay" in WHAT_WOULD_MOVE_THE_ROW


# M.188. THE CONVENTION QUESTION M.187 RAISED IS RESOLVED, AND IT RESOLVES AGAINST MY OWN SPECULATION.
# Read through the resolver (core/lymphoma_toxicity.profile_for), not by indexing PROFILES directly -- my first
# attempt used `.get(name)` and returned None for two agents, because the resolver does head-matching and RAISES
# on both unknown and ambiguous names. The standing rule about a lookup that must not fall open is SATISFIED
# here (lymphoma_toxicity.py:203-207), and my lookup was the thing that was wrong, not the model.
THE_AXIS_HAS_EXACTLY_ONE_CONTRIBUTOR = {
    "measured_from_the_store": (
        "Of the five agents the scored B CNS programme gives, exactly ONE loads IMMUNE_MEDIATED: the tandem "
        "CD19/CD20 CAR-T, primary axis, budget_fraction 0.350. The stored immune fractions sum to 0.350, not to "
        "0.956 -- M.181's 0.956 is the PHASE-2 figure at the conservative quantile, i.e. this fraction carried "
        "through derate and the quantile multiplier. Both numbers are right and they are different objects; "
        "quoting one as the other would be the M.142 defect."),
    "IT_RESOLVES_M187s_OPEN_QUESTION_AGAINST_ME": (
        "M.187 speculated that charging an acute premedicable allergy to this axis might be wrong because the "
        "0.956 is 'mostly cumulative on-target B-cell aplasia', and said that question might matter more than "
        "the rate. IT IS NOT. The sole contributor carries reversible=True and cumulative=False. So the axis's "
        "only existing load is ALREADY a reversible, non-cumulative event, and an asparaginase hypersensitivity "
        "is the same kind of object. CHARGING IT THERE IS CONSISTENT WITH THE CONVENTION THE AXIS ALREADY USES, "
        "and the escape hatch M.187 flagged does not exist. Applied at once rather than held, because it is "
        "unfavourable: it removes the one route by which the 9.1% might not have loaded this axis."),
    "what_is_worth_recording_about_the_0_350_ITSELF": (
        "Its dose_limiting_event reads 'in vitro only (PMID 42480604); toxicity and persistence in vivo NOT "
        "FOUND'. So the figure that refuses asparaginase rests on an agent whose in vivo toxicity was never "
        "measured. Under rule 11 that is NOT a gap -- it is a graded input with a written basis, and M.148 "
        "already read this row at each agent's own posterior and found the carrier UNDERCHARGED 3.333x, so the "
        "evidential direction is toward a LARGER load rather than a smaller one. Recorded so a later pass does "
        "not mistake 'in vitro only' for 'unsupported' and try to relax it."),
}


def the_convention_question_is_closed_against_the_favourable_reading() -> bool:
    """Guard: M.187's convention escape hatch must stay closed, and the 0.350 must not be re-opened as a gap."""
    d = THE_AXIS_HAS_EXACTLY_ONE_CONTRIBUTOR
    if "reversible=True and cumulative=False" not in d["IT_RESOLVES_M187s_OPEN_QUESTION_AGAINST_ME"]:
        return False
    if "does not exist" not in d["IT_RESOLVES_M187s_OPEN_QUESTION_AGAINST_ME"]:
        return False
    return "NOT a gap" in d["what_is_worth_recording_about_the_0_350_ITSELF"]


# M.191. THE SWEEP M.187 OWED, RUN. THE CANDIDATE DOES NOT CLOSE THE ROW, AND THE DOMINANT UNKNOWN IS THE PRIOR.
THE_SWEEP = {
    "method": "The two cohorts are NOT pooled, because they are different populations: the 55-patient cohort "
              "was enrolled FOR HAVING ALREADY REACTED and is a ceiling on the wrong population, while the "
              "30-patient cohort is unselected and is the only evidence about a naive subject. Beta-binomial "
              "on 0 of 30.",
    "results": {
        "uniform prior, Beta(1,31)": 0.368,
        "Jeffreys prior, Beta(0.5,30.5)": 0.656,
        "posterior median rate (uniform)": 0.0221,
        "posterior 95th percentile (uniform)": 0.0921,
        "threshold the row requires": 0.0147,
    },
    "THE_DOMINANT_UNKNOWN_IS_THE_PRIOR_ITSELF_AND_THAT_IS_THE_FINDING": (
        "P(closes) moves from 0.368 to 0.656 on NOTHING BUT THE CHOICE BETWEEN TWO STANDARD UNINFORMATIVE "
        "PRIORS. With zero events in thirty subjects and a threshold at 1.47%, the answer is set by the prior "
        "rather than by the evidence -- so naming a dominant unknown here does not name a measurable quantity, "
        "it names my own modelling choice. That is the honest report and it is worth more than either number."),
    "THE_CENTRAL_ESTIMATE_FAILS": (
        "The posterior MEDIAN rate is 0.0221 against a threshold of 0.0147, so at the central estimate the row "
        "does not admit the agent. Under the standing rule a swept share is robustness and never the verdict, "
        "and the verdict at the central estimate is NO."),
    "THE_VERDICT": (
        "THE METABOLIC CANDIDATE DOES NOT CLOSE THE B CNS ROW. Not refused outright -- it closes in 37-66% of "
        "the posterior depending on a prior I am choosing, with the central estimate failing. Under the rule "
        "that no verdict is a share, that is not a closure."),
    "THE_CORNER_NAMED_WITH_ITS_COMPUTATION": (
        "The failure region is EXACT: naive clinical immune-event rate >= 0.0147. Dose reduction cannot reach "
        "it (M.187: the fitting dose sits below the measured depletion threshold). A lower-immunogenicity "
        "construct is the only other lever and ERYTHROCYTE ENCAPSULATION IS ALREADY THAT CONSTRUCT -- the class "
        "has spent its best one. So this is the instruction's permitted end point: a corner no real combination "
        "closes, with the computation behind it."),
    "what_would_settle_it_stated_as_arithmetic_rather_than_as_a_request": (
        "Zero events in about 201 unselected subjects puts P(closes) past 0.95; thirty exist. THE SHORTFALL IS "
        "COHORT SIZE, NOT MECHANISM -- recorded as a property of the evidence, not as an assay to commission, "
        "because proposing one is not an answer."),
}


def the_candidate_is_not_reported_as_closing_and_the_prior_is_named_as_dominant() -> bool:
    """Guard: the swept share must never stand as the verdict, the central estimate must stay recorded as
    failing, and the dominant unknown must stay named as the PRIOR rather than as a measurable quantity."""
    t = THE_SWEEP
    if "DOES NOT CLOSE" not in t["THE_VERDICT"]:
        return False
    if "not a closure" not in t["THE_VERDICT"]:
        return False
    if "my own modelling choice" not in t["THE_DOMINANT_UNKNOWN_IS_THE_PRIOR_ITSELF_AND_THAT_IS_THE_FINDING"]:
        return False
    if "the verdict at the central estimate is NO" not in t["THE_CENTRAL_ESTIMATE_FAILS"]:
        return False
    if t["results"]["posterior median rate (uniform)"] <= t["results"]["threshold the row requires"]:
        return False  # if the median ever drops below the threshold this guard must be revisited, not bypassed
    return "not as an assay to commission" in t["what_would_settle_it_stated_as_arithmetic_rather_than_as_a_request"]
