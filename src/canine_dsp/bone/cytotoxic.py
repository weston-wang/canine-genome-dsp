"""The first kill on this line measured by cells failing to form colonies, and what it is worth.

Every other figure in this line's catalogue comes from a clinical time-to-event readout, so under
the project's standing rule none of them may stand behind a clearing claim on its own and the
whole clearing claim rests on the TAIL of one survival curve (bone.readout). This module holds
the exception, and it was found by searching for the measurable proxy rather than the concept:
"does this treatment kill cells of this tumour" has no answer, but "is there a CLONOGENIC
COLONY-FORMING dose-response curve for canine cells of this tumour" does.

There is. Four canine cell lines of this tumour, a colony-forming assay, six radiation doses, a
linear-quadratic fit (Fitzpatrick 2008, PMID 18764694, doi 10.2460/ajvr.69.9.1197). A colony that
never forms is a cell that cannot divide again, which is the definition of a dead clonogen, so
this is a permitted readout and it is the only one on the line.

AND THE AGENT IT LICENSES IS NOT THE BEAM. A beam has to be pointed, and in a dog enrolled free
of gross metastatic disease there is nothing outside the limb to point it at (bone.reach). The
same curve applies to any absorbed dose however it is delivered, and one delivery here needs no
aiming at all: a bone-seeking radionuclide is carried to mineralising bone by its own chemistry,
so it reaches a deposit nobody can see, which is the whole adjuvant problem. That agent was
already in this line's catalogue, carried as "arrives, no kill".
"""
from __future__ import annotations

import math

# ---------------------------------------------------------------------------------------------
# The dose-to-kill relation, measured in this tumour's own canine cells.
CLONOGENIC_SOURCE = ("Fitzpatrick 2008, PMID 18764694, doi 10.2460/ajvr.69.9.1197; four canine "
                     "cell lines of this tumour (HMPOS, POS, COS 31, D17), clonogenic "
                     "colony-forming assay at 0, 1, 2, 3, 6 and 9 Gy, fitted to a linear "
                     "quadratic model; no significant difference between the four lines")
SURVIVING_FRACTION_AT_2_GY = 0.62
ALPHA_OVER_BETA = 3.47
SUBLETHAL_REPAIR = ((2.8, 3.9), "fold increase in survival when two 3 Gy doses are separated by "
                                "24 hours rather than given consecutively, which is what fixes "
                                "the repair term as substantial rather than assumed")
WHAT_THE_AUTHORS_CONCLUDED = (
    "that these lines are FAIRLY RADIORESISTANT, with a ratio like late-responding normal tissue. "
    "That is a finding against the agent, not for it, and it is the reason the numbers below are "
    "modest: a surviving fraction of 0.62 at 2 Gy is high.")


def alpha_and_beta() -> tuple[float, float]:
    """Solve the measured pair for the two coefficients. Nothing here is chosen."""
    # ln(SF2) = -(alpha*2 + beta*4) and alpha/beta = 3.47.
    total = -math.log(SURVIVING_FRACTION_AT_2_GY)
    alpha = total / (2.0 + 4.0 / ALPHA_OVER_BETA)
    return alpha, alpha / ALPHA_OVER_BETA


# ---------------------------------------------------------------------------------------------
# The absorbed dose a bone-seeker delivers, and the transfer that carries it into the dog.
ABSORBED_DOSE_SOURCE = ("Vigna 2011, PMID 20864370, doi 10.1016/j.ejmp.2010.08.001; 20 patients "
                        "given 37 MBq/kg, the SAME activity per kilogram used in every canine "
                        "trial of this agent, with blood and urine sampled for 24 hours")
BONE_SURFACE_DOSE_GY = (11.5, 5.0, 18.4)      # median, low, high
RED_MARROW_DOSE_GY = (2.1, 0.7, 3.5)

THE_TRANSFER = (
    "HUMAN TO DOG, AND WHAT TRANSFERS IS A PHYSICAL QUANTITY AT AN IDENTICAL DOSE PER KILOGRAM. "
    "The canine trials and this dosimetry both give 37 MBq/kg, so no scaling of activity is "
    "involved; what could differ between the species is the fraction of that activity the "
    "skeleton takes up and how much of the skeleton is marrow. DIRECTION, and it runs in this "
    "agent's favour for once: the dog's own biodistribution work reports more than half the "
    "administered dose localising in bone, which matches or exceeds the human figure; a dog's "
    "skeleton is a larger share of its body mass than an elderly cancer patient's; and the same "
    "dosimetry found uptake significantly HIGHER where the lesion is bone-forming than where it "
    "is bone-dissolving, while a bone-forming lesion is the defining feature of this tumour. So "
    "11.5 Gy is carried as a FLOOR on the dose to a deposit of this tumour, not as a ceiling, and "
    "the kill derived from it is a floor on the kill."
)
THE_TRANSFER_SOURCES = ("Holmes 1992, PMID 1589805, doi 10.1016/s0001-2998(05)80156-4, for the "
                        "bone-localising fraction; Vigna 2011 for the blastic-against-lytic "
                        "difference within one cohort")


def lea_catcheside(repair_half_time_hours: float = 1.5,
                   physical_half_life_hours: float = 46.3) -> float:
    """How much of the quadratic term survives a dose delivered slowly rather than in fractions.

    A radionuclide delivers its dose continuously as it decays, so sublethal damage is repaired
    while the irradiation is still going on and the quadratic term is largely spared. That is
    REQUIRED here rather than optional: the same cell lines were shown to recover 2.8 to 3.9-fold
    over 24 hours, so assuming no repair would credit the agent with damage the measurement says
    those cells repair. The factor cuts the kill, which is the conservative direction.
    """
    lam = math.log(2.0) / physical_half_life_hours
    mu = math.log(2.0) / repair_half_time_hours
    return lam / (lam + mu)


def logs_from_absorbed_dose(dose_gy: float, repair_half_time_hours: float = 1.5) -> float:
    """Log kill from an absorbed dose, through the measured curve for these canine cells."""
    alpha, beta = alpha_and_beta()
    g = lea_catcheside(repair_half_time_hours)
    return (alpha * dose_gy + beta * g * dose_gy * dose_gy) / math.log(10.0)


def what_a_bone_seeker_delivers(doses: int = 1) -> dict:
    """The one admissible clearing kill on this line, at the sites nothing else reaches."""
    alpha, beta = alpha_and_beta()
    med, lo, hi = BONE_SURFACE_DOSE_GY
    return {
        "alpha_per_gy": alpha,
        "beta_per_gy_squared": beta,
        "repair_sparing_factor": lea_catcheside(),
        "absorbed_dose_gy_per_course": tuple(d * doses for d in BONE_SURFACE_DOSE_GY),
        "marrow_dose_gy_per_course": tuple(d * doses for d in RED_MARROW_DOSE_GY),
        # PER DOSE, THEN MULTIPLIED, NEVER THE SUMMED DOSE PUT THROUGH THE CURVE ONCE. Doses are
        # given a week or more apart and the same cells were shown to repair over 24 hours, so
        # each dose is its own protracted irradiation with repair complete in between. Feeding
        # the total dose into the quadratic term would credit interaction between doses that the
        # split-dose experiment measured as absent: at four doses it reads 4.29 logs that way
        # against 3.36 done correctly, so the error flatters the agent by a fold and a half.
        "logs": {"median": doses * logs_from_absorbed_dose(med),
                 "low": doses * logs_from_absorbed_dose(lo),
                 "high": doses * logs_from_absorbed_dose(hi)},
        "logs_per_dose": logs_from_absorbed_dose(med),
        "doses": doses,
        "readout": "cells failing to form colonies",
        "grade": "DERIVED from a permitted readout, with a cross-species dose transfer stated",
        "sources": f"{CLONOGENIC_SOURCE}. {ABSORBED_DOSE_SOURCE}",
        "transfer": THE_TRANSFER,
        "and_it_is_a_floor": "both halves point the same way: the dose is a floor for a "
                             "bone-forming lesion and the repair factor is charged in full",
    }


# ---------------------------------------------------------------------------------------------
# What the canine trials of this agent actually showed, which decides WHERE it may be credited.
WHERE_IT_WORKED_IN_DOGS = {
    "small lesions with little bone destruction": "responded well",
    "deposits away from the primary": "responded well",
    "lesions of the spine and trunk": "responded well",
    "large primary lesions making little bone": "responded poorly",
    "primary lesions making a lot of bone": "a transient response only",
}
WHERE_IT_WORKED_SOURCE = ("Lattimer 1990, PMID 2384798; 40 dogs with spontaneous skeletal "
                          "tumours, both primary and secondary lesions treated, at 37 MBq/kg "
                          "once or twice a week apart")
WHY_THE_PATTERN_IS_THE_POINT = (
    "THE AGENT IS BEST EXACTLY WHERE THIS PROGRAMME IS WORST, AND WORST WHERE THE PROGRAMME IS "
    "ALREADY FINE. Its poor responders are large primary lesions, and the primary leaves with the "
    "limb. Its good responders are small deposits, deposits away from the primary, and lesions of "
    "the spine and trunk -- which is a description of the three sites this line leaves open. That "
    "is not a coincidence to be grateful for: it follows from the delivery. The agent goes where "
    "bone is being laid down, and a small deposit in the skeleton is almost all growing surface, "
    "while a large primary is mostly bulk the chemistry never reaches."
)
AND_ONE_DOG_CLEARED = (
    "A scapular tumour underwent COMPLETE INVOLUTION after a single dose and the dog was free of "
    "disease at twenty months (Milner 1998, PMID 9646255, doi 10.4102/jsava.v69i1.802, 9 dogs). "
    "Eight of the nine progressed, so this is not a rate and may not be used as one. What it is "
    "is an existence proof in the right direction: a tumour that measurably went to nothing lost "
    "cells, since no multiplier on a growth rate yields a smaller tumour than you started with. "
    "It corroborates the derivation above without being allowed to replace it."
)

# The near-future upgrade, and it moves the limit rather than the kill.
THE_LIMIT_IS_THE_MARROW_AND_THE_CARRIER_DECIDES_IT = (
    "WHAT STOPS THIS AGENT IS NOT ITS KILL BUT HOW OFTEN IT MAY BE GIVEN, and the carrier rather "
    "than the isotope decides that. At an EQUIVALENT SKELETAL DOSE, lutetium-177 on a different "
    "phosphonate produced no significant change in white cells or platelets in four dogs followed "
    "for 84 days, with no microscopic toxicity at necropsy (Bryan 2009, PMID 19223431, doi "
    "10.2967/jnmt.108.054700). Four normal dogs is an existence proof rather than a rate, so no "
    "dose count is credited from it; what it establishes is that the marrow ceiling here is a "
    "property of the carrier and is therefore movable, which is the difference between an agent "
    "that may be given once and one that may be given until the logs are paid for."
)
TIER = ("exists-today for the samarium agent, which is licensed and has been given to at least 69 "
        "dogs with this tumour across the retrieved trials; NEAR-FUTURE for the lutetium carrier, "
        "which has canine safety data and no efficacy data in this tumour")


def how_many_doses_the_marrow_allows(budget_per_organ: float = 0.33) -> dict:
    """The binding question for this agent, since its kill scales with how often it is given.

    The limit is charged from the canine trial's own marrow events, not from the absorbed dose:
    a dose in gray says what the marrow receives, and the trial says what happened to the dogs
    who received it. Both are kept, because they answer different questions.
    """
    from . import harms as _harms
    rows = [h for h in _harms.HARMS if "samarium" in h.agent]
    per_course = max((h.rate for h in rows if h.organ == _harms.MARROW), default=0.0)
    allowed = 0
    while allowed < 12:
        if 1.0 - (1.0 - per_course) ** (allowed + 1) > budget_per_organ:
            break
        allowed += 1
    return {
        "measured_harm_share_per_course": per_course,
        "its_rows": tuple((h.agent, h.organ, h.rate, h.dogs) for h in rows),
        "doses_the_budget_allows": allowed,
        "whole_course_load_at_that_many": 1.0 - (1.0 - per_course) ** max(allowed, 1),
        "logs_at_that_many": what_a_bone_seeker_delivers(max(allowed, 1))["logs"],
        "and_the_dose_in_gray_agrees": (
            f"{RED_MARROW_DOSE_GY[0]:.1f} Gy to the red marrow a course, so at the allowed "
            f"number the marrow takes {RED_MARROW_DOSE_GY[0] * max(allowed, 1):.1f} Gy, which is "
            f"inside the range a marrow tolerates and consistent with the measured events being "
            f"transient depressions rather than failures"),
        "what_would_lift_it": THE_LIMIT_IS_THE_MARROW_AND_THE_CARRIER_DECIDES_IT,
    }


def the_contribution_at_the_open_sites() -> dict:
    """What this closes and what it does not, at the three sites the programme leaves open."""
    from . import clearance as _cl
    allowed = how_many_doses_the_marrow_allows()
    required = _cl.the_clearing_ledger()["logs_required_of_the_adjuvant_course"]
    have = _cl.the_clearing_ledger()["logs_clearing_evidence_supports"]
    adds = allowed["logs_at_that_many"]["median"]
    return {
        "sites_it_reaches_that_nothing_else_does": ("the distant skeleton", "the vertebrae",
                                                    "the marrow"),
        "sites_it_does_not_reach": ("the brain", "the lung", "every soft tissue"),
        "logs_required": required,
        "logs_already_supported": have,
        "logs_this_adds": adds,
        "logs_still_missing": required - have - adds,
        "share_of_the_gap_it_closes": adds / (required - have),
        "doses": allowed["doses_the_budget_allows"],
        "verdict": (
            "IT IS THE FIRST ADMISSIBLE CLEARING KILL ON THIS LINE AND IT DOES NOT CLOSE THE "
            "SITES IT REACHES. The arithmetic is not close: the gap is about three and a half "
            "logs and the agent pays about a log of it. What it changes is the KIND of problem "
            "at those three sites, which had been marked as nothing arriving, then as something "
            "arriving with no kill, and is now something arriving with a kill that is real, "
            "measured by the right assay, and too small. That is the first time any site on this "
            "line has had a clearing kill of any size behind it."),
        "and_the_brain_is_untouched": (
            "a bone-seeker goes where bone is being laid down, so it does nothing for the one "
            "open site that is not bone. The brain stays open on delivery, and no agent in this "
            "catalogue reaches it with anything."),
    }


# ---------------------------------------------------------------------------------------------
# THREE CONDITIONS ON THE DERIVATION ABOVE, written here because the result runs FOR the agent
# and that is the direction this project has learned to audit hardest. Every correction tonight
# ran against the programme; this one does not, so it is held to a stricter standard than a
# correction that costs something would be.
DOSES_THE_CANINE_TRIALS_ACTUALLY_GAVE = (
    2, "one dose or two a week apart, at 37 MBq/kg (Lattimer 1990, PMID 2384798, 40 dogs). No "
       "canine series retrieved gave more. The marrow budget allows five, but five is an "
       "EXTRAPOLATION BEYOND THE EXPOSURE THE HARM FIGURE COVERS, and a bound earned on a course "
       "of one or two doses may not be compounded as though each of five were the same event. So "
       "the credited number is two and five is reported beside it as what the budget would allow "
       "if the harm held, which nothing has shown.")

THE_DOSE_IS_TO_A_SURFACE_NOT_TO_A_VOLUME = (
    "THE FIGURE IS A BONE-SURFACE DOSE, AND THAT IS A GEOMETRIC CONDITION RATHER THAN A UNIT. The "
    "radiopharmaceutical fixes to the mineral where bone is being laid down, so the dose is "
    "delivered at the growing surface and the beta particle carries it only a millimetre or so "
    "further; the dosimetry that reports lesion doses models exactly this, an active shell a few "
    "millimetres thick rather than a uniformly loaded sphere. FOR A MICROSCOPIC DEPOSIT THAT IS "
    "THE WHOLE DEPOSIT, which is why this derivation is admissible in the adjuvant setting and "
    "why the canine trials found small lesions responding and large primaries not. It is NOT "
    "admissible for a deposit large enough to have an inside, and the arithmetic above may not be "
    "carried to one."
)

AND_THE_FAVOURABLE_DIRECTION_IS_ITSELF_A_WARNING = (
    "EVERY OTHER CORRECTION ON THIS LINE TONIGHT COST THE PROGRAMME SOMETHING AND THIS ONE PAYS "
    "IT, so the three conditions above are stated before the number rather than after it. What "
    "survives all three is modest and real: two doses, the dose given to a deposit small enough "
    "to be all surface, the quadratic term charged in full for repair, and a dose transferred "
    "from human dosimetry at an identical activity per kilogram with the direction argued. That "
    "is 1.7 logs, against a shortfall of 3.45. It is the first clearing kill on this line that "
    "rests on cells failing to form colonies, and it closes half of what is missing."
)


def credited_contribution() -> dict:
    """The agent's contribution under all three conditions, which is the figure to quote."""
    from . import clearance as _cl
    doses = DOSES_THE_CANINE_TRIALS_ACTUALLY_GAVE[0]
    delivered = what_a_bone_seeker_delivers(doses)
    allowed = how_many_doses_the_marrow_allows()
    ledger = _cl.the_clearing_ledger()
    gap = ledger["the_gap"]
    return {
        "doses_credited": doses,
        "why_not_more": DOSES_THE_CANINE_TRIALS_ACTUALLY_GAVE[1],
        "doses_the_budget_would_allow": allowed["doses_the_budget_allows"],
        "logs_credited": delivered["logs"]["median"],
        "logs_credited_range": (delivered["logs"]["low"], delivered["logs"]["high"]),
        "logs_if_the_budget_count_held": what_a_bone_seeker_delivers(
            allowed["doses_the_budget_allows"])["logs"]["median"],
        "the_gap_it_is_paying_into": gap,
        "share_of_the_gap_credited": delivered["logs"]["median"] / gap,
        "still_missing_at_the_bone_sites": gap - delivered["logs"]["median"],
        "only_where_the_deposit_is_microscopic": THE_DOSE_IS_TO_A_SURFACE_NOT_TO_A_VOLUME,
        "and_the_direction_is_a_warning": AND_THE_FAVOURABLE_DIRECTION_IS_ITSELF_A_WARNING,
        "marrow_load_at_the_credited_count": 1.0 - (
            1.0 - allowed["measured_harm_share_per_course"]) ** 1,
        "sites": ("the distant skeleton", "the vertebrae", "the marrow"),
        "not_the_brain": "a bone-seeker does nothing outside bone, so the brain stays open",
    }
