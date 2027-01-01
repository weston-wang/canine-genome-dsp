"""A SURVIVAL TIME THAT INCLUDES THE MONTHS AFTER RELAPSE IS THE WRONG TIME.

From the bone line, which withdrew 308 closed cells on it: its drug strengths were read off how long
dogs LIVED, which includes the months a dog lives after the cancer has already come back, and no
amount of cell killing explains those. Two of its trials report both numbers in the same dogs, so the
size of the error is measured rather than argued -- its vaccine's strength falls FIVEFOLD once read
off time to relapse instead of time to death.

THIS IS A DIFFERENT FAULT FROM THE CEILING THIS LINE ALREADY APPLIES. The ceiling caps a time-derived
kill at the whole growth rate. This says the TIME WAS THE WRONG TIME, which no cap repairs.

WHERE IT BITES HERE: NOT ON A KILL, ON THE BARS. No credited kill on this line comes from a survival
figure -- two are concentration against potency and the third is an objective response share. But
EVERY PER-SITE GROWTH BAR is scaled from the brain's by the ratio of MEDIAN SURVIVALS, i.e. times to
death. A survival that contains a post-relapse tail is too long, so the bar derived from it is too
LOW, so every peripheral margin is too generous. That is the flattering direction.

WHY IT DOES NOT CANCEL IN THE RATIO, which was the first thing to check: the brain anchor is also a
survival figure, so a uniform inflation would cancel. It is not uniform. THE POST-RELAPSE TAIL GROWS
WITH THE SURVIVAL: a dog dead of central-nervous-system disease at a median of 44 days
(PMID 31919895) has almost no room for one, while a localized resected dog on adjuvant therapy spends 58% of its survival after
relapse -- 568 days of survival against a 243-day disease-free interval IN THE SAME DOGS
(PMID 19453368). So the correction is LARGEST EXACTLY WHERE THE BAR IS LOWEST, which is where this
line's sites clear most easily.

AND IT EXPLAINS A CONTRADICTION THIS LINE LEFT OPEN. The perfused site's own cohort implied net
regrowth under treatment of up to 0.0344/day against a whole untreated bar of 0.0228 -- impossible as
stated. With the tail removed the perfused bar reaches 0.0534, above that figure, which is the
relation that has to hold. The contradiction was a symptom of this fault.
"""

from __future__ import annotations

#: THE ALGEBRA, stated because getting its trigger condition backwards sends a line to correct the
#: wrong half (mammary line, correcting a relay of this result). Removing a tail of fraction f
#: multiplies an arm by (1-f). Where a quantity is a RATIO of two such arms, the (1-f) CANCELS EXACTLY
#: if the fraction is the same in both -- so THE CORRECTION BITES ONLY WHERE THE TWO FRACTIONS DIFFER.
#: A bar here is a ratio of two survivals at different SITES, so the 2.34 is doing work only to the
#: extent that the two presentations' tails differ as a fraction of their own survivals.
#:
#: THEY DIFFER ENORMOUSLY, AND THIS LINE CAN MEASURE BOTH ENDS RATHER THAN ASSUME THEM COMMON, which
#: is the one thing it has that the lines carrying this result do not:
#:   f(localized, resected)  = 1 - 243/568 = 0.572, MEASURED IN THE SAME DOGS (PMID 19453368)
#:   f(central nervous system) ~ 0, since a median of 44 days (PMID 31919895) leaves no room for one
#: giving a bar factor of (1 - f_cns)/(1 - f_site) = 1/0.428 = 2.337, which is identically the ratio
#: below. So the factor is not an assumption of a common fraction; it is two measured fractions, and
#: the asymmetry between them IS the reason the tail fails to cancel.
MEASURED_OS_OVER_DFI: float = 568.0 / 243.0

#: The tail fraction itself at each end, kept separately from the ratio so the algebra above is
#: checkable rather than asserted.
TAIL_FRACTION: dict[str, float] = {
    "localized, resected, adjuvant chemotherapy": 1.0 - 243.0 / 568.0,
    "central nervous system": 0.0,
}

#: Per presentation: the factor by which its median survival overstates its time to relapse.
#: MEASURED where both numbers exist; ONE where the survival is too short to contain a tail; SWEPT
#: between the two where neither applies, because this line does not assume a factor it cannot source.
TAIL_FACTOR: dict[str, tuple[float, float, str]] = {
    "localized, resected, adjuvant chemotherapy": (
        MEASURED_OS_OVER_DFI, MEASURED_OS_OVER_DFI,
        "MEASURED in the same dogs: 568 d overall survival, 243 d disease-free (PMID 19453368)."),
    "central nervous system": (
        1.0, 1.0,
        "ONE. A median of 44 days (PMID 31919895) leaves no room for a post-relapse tail; these "
        "dogs are dying of "
        "the tumour, not living past it. The 95% CI reaches only 97 days."),
    "marrow compromised at presentation": (
        1.0, 1.0,
        "ONE, for the same reason and more strongly: the figure IS a sub-one-month survival, so "
        "there is no interval to separate."),
    "disseminated or non-resectable": (
        1.0, MEASURED_OS_OVER_DFI,
        "SWEPT. The 59-dog series reports median survival and no disease-free interval, so the "
        "factor is bounded below by one and above by the only measured value on this line."),
}


def corrected_bars() -> dict:
    """Every derivable site bar, as scaled from survival and as corrected for the post-relapse tail."""
    from . import catalogue as cat
    from . import sites

    cns = sites.MEDIAN_SURVIVAL_BY_PRESENTATION["central nervous system"][0]
    out = {}
    for site in sites.SITES:
        # Indexed, not .get: every member of sites.SITES is in SITE_PRESENTATION by construction, and
        # if one ever is not, this must fail rather than quietly omit that site from the table.
        presentation = sites.SITE_PRESENTATION[site.key]
        if presentation is None:
            continue  # deliberate: no canine survival anchor for this presentation
        days = sites.MEDIAN_SURVIVAL_BY_PRESENTATION[presentation][0]
        lo, hi, why = TAIL_FACTOR[presentation]
        # The brain anchor is corrected too, by its own factor, so the ratio stays honest.
        cns_lo, cns_hi, _ = TAIL_FACTOR["central nervous system"]
        as_scaled = sites.growth_bar(site.key, correct_the_post_relapse_tail=False)
        out[site.key] = {
            "presentation": presentation,
            "bar_as_scaled_from_survival": round(as_scaled, 4),
            "bar_corrected_low": round(sites.growth_bar(site.key), 4),
            # Read from the live function, so this report cannot drift from what the verdicts use.
            "bar_corrected_high": round(sites.growth_bar(site.key, tail_at="high"), 4),
            "factor": (lo, hi),
            "why": why,
        }
    return out


# `what_it_does_to_the_holding_count` WAS HERE AND IS DELETED, not allow-listed. It existed to report
# corrected bars BESIDE the live ones, which is the twin-function fault itself; now that the factor is
# applied inside `sites.growth_bar`, every verdict reads it and a parallel reporter would be the thing
# that let the two drift. The cost it used to report is asserted directly in the tests instead.


def is_there_a_clinical_clearing_ENDPOINT_on_this_line() -> dict:
    """THE OTHER HALF: DOGS STILL FREE OF DISEASE SEVERAL TREATMENT-LENGTHS AFTER THE LAST DOSE
    CANNOT HAVE BEEN MERELY HELD (bone line).

    Structurally incompatible with arrest, because a multiplier on a growth rate does nothing once the
    drug is gone, so the tumour would return within a treatment-length or two. It is not a laboratory
    endpoint at all, and it is better evidence than a dish: the right species, the right drug, the
    right dose. Asked of every cohort this line carries.
    """
    return {
        "THE_STANDARD_DRUG_COHORT": {
            "interval": "243-day disease-free interval, 16 dogs, localized disease on adjuvant "
                        "lomustine (PMID 19453368)",
            "dosing_length": "roughly 150 days, four to five cycles at four-to-five-week intervals",
            "treatment_lengths_past_the_last_dose": 0.6,
            "verdict": "DOES NOT QUALIFY. About one and a half treatment-lengths in total and under "
                       "one past the last dose, against the several the argument requires. An arrest "
                       "that decays over a few months explains it.",
        },
        "THE_MARROW_RESCUE_ARM": {
            "interval": "5 of 15 dogs in remission at 524 days (PMID 22882500)",
            "dosing_length": "a ONE-OFF conditioning and graft, not a course at all",
            "treatment_lengths_past_the_last_dose": "many; the whole 524 days is after the procedure",
            "verdict": "QUALIFIES, AND IT IS THE ONE PLACE ON THIS LINE WHERE A CLINICAL CLEARING "
                       "ENDPOINT EXISTS. Nothing is being given, so nothing is being held: a "
                       "multiplier on a growth rate does nothing after the last dose. This line "
                       "already marks that site CLOSED BY CLEARING AND REPLACING THE COMPARTMENT and "
                       "keeps it outside both the holding and the clearing tests because it is not a "
                       "rate -- so the finding CONFIRMS the mark rather than changing it. "
                       "SINCE RE-SCORED (core/the_marrow_graft_restored.py): the graft is an "
                       "obtainable candidate, the endpoint was measured in lymphoma, and the "
                       "depth does not transfer to this disease, so the site reads OPEN.",
        },
        "THE_DOCUMENTED_INTRACRANIAL_CASE": {
            "interval": "359 days of survival on 278 days of dosing (PMID 39761568)",
            "treatment_lengths_past_the_last_dose": 0.3,
            "verdict": "DOES NOT QUALIFY, and it is the clearest instance of the fault: the gain "
                       "beyond dosing is 81 days against 278 days of dosing.",
        },
        "consequence_for_the_clearing_count": (
            "THE DEFAULT ZERO STANDS FOR THE DRUG PROGRAMME. No cohort of a given drug on this line "
            "reports a disease-free interval several treatment-lengths past its last dose, so there "
            "is no clinical endpoint to put in place of the missing cytotoxic one. The marrow arm's "
            "524 days is real clearing evidence and it attaches to A PROCEDURE, not to a rate, which "
            "is why it was already outside the count."),
        "the_limit_the_bone_line_states_and_it_applies_here": (
            "Such an interval attaches to the COURSE, not to an agent, so it could not be "
            "apportioned between this line's three drugs without a further argument even if one "
            "existed."),
    }


def the_standard_drug_cohorts_SHAPE_rather_than_its_median() -> dict:
    """A MEDIAN IS HOLDING EVIDENCE AND A TAIL IS CLEARING EVIDENCE (bone line).

    An arrested tumour resumes when the arrest is withdrawn, so a dog still free of disease several
    course-lengths after the last dose had cells removed. Re-read the one cohort here with a relapse
    figure for its SHAPE, since a falling relapse hazard says the same thing a tail does.
    """
    return {
        "cohort": "16 dogs, localized disease, aggressive local therapy plus adjuvant lomustine "
                  "(PMID 19453368)",
        "what_is_reported": "10 of 16 relapsed, at a median of 201 days; disease-free interval 243 "
                            "days; median survival 568 days.",
        "the_shape_argument": (
            "SIX OF SIXTEEN DID NOT RELAPSE, and the cohort's median survival of 568 days means "
            "follow-up ran well past the 201-day median relapse time, so that share is not simply "
            "short follow-up. A relapse hazard that falls away after the first year is the same "
            "observation as a tail."),
        "why_it_still_does_not_QUALIFY": (
            "The rule asks for a share still free of disease SEVERAL COURSE-LENGTHS PAST THE LAST "
            "DOSE. Adjuvant lomustine here runs roughly 150 days, so 568 days of survival is about "
            "3.8 course-lengths of SURVIVAL, and the relapse-free follow-up of the six non-relapsing "
            "dogs is not recoverable from a median. It is SUGGESTIVE AND NOT SUFFICIENT, and this "
            "line does not close on suggestive."),
        "the_figure_that_would_settle_it": (
            "The relapse-free survival curve's plateau, or simply the follow-up times of the six dogs "
            "that did not relapse. Either is a number in that paper's figures rather than an "
            "experiment anyone has to run -- which is the same shape as the endpoint question, and "
            "the second time tonight that this line's largest open item is a figure already printed "
            "somewhere."),
        "if_it_did_qualify": (
            "It would license a clearing claim for the STANDARD DRUG, the one agent here whose "
            "endpoint is unambiguous about cells being lost, which is exactly the agent whose "
            "evidence the clearing gate currently refuses. So this is the most valuable single "
            "figure outstanding on the line."),
    }
