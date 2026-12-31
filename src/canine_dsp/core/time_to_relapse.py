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

#: Measured in the one cohort reporting both numbers in the same dogs: 568 days of overall survival
#: against a 243-day disease-free interval (PMID 19453368).
MEASURED_OS_OVER_DFI: float = 568.0 / 243.0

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
        presentation = sites.SITE_PRESENTATION.get(site.key)
        if presentation is None:
            continue
        days = sites.MEDIAN_SURVIVAL_BY_PRESENTATION[presentation][0]
        lo, hi, why = TAIL_FACTOR[presentation]
        # The brain anchor is corrected too, by its own factor, so the ratio stays honest.
        cns_lo, cns_hi, _ = TAIL_FACTOR["central nervous system"]
        as_scaled = cat.GROWTH_PER_DAY * cns / days
        out[site.key] = {
            "presentation": presentation,
            "bar_as_scaled_from_survival": round(as_scaled, 4),
            "bar_corrected_low": round(as_scaled * lo / cns_hi, 4),
            "bar_corrected_high": round(as_scaled * hi / cns_lo, 4),
            "factor": (lo, hi),
            "why": why,
        }
    return out


def what_it_does_to_the_holding_count(n: int = 4_000, seed: int = 5) -> dict:
    """The holding count against the corrected bars, at the unfavourable end of each factor.

    The kills are untouched: this corrects the bar a kill is measured against, nothing else.
    """
    import random

    from . import sites
    from . import target_resynthesis as trs

    rng = random.Random(seed)
    lom = sum(trs.lomustine_kill_per_day(rng, True) for _ in range(n)) / n
    bars = corrected_bars()
    rows = hold_before = hold_after = 0
    lost = []
    for key, b in bars.items():
        for fold in (1.0, 4.0, 20.0):
            for state in ("responds", "does_not_respond"):
                rows += 1
                kill = sites.site_kill(key, fold) + (lom if state == "responds" else 0.0)
                before = kill - b["bar_as_scaled_from_survival"]
                after = kill - b["bar_corrected_high"]
                hold_before += before > 0
                hold_after += after > 0
                if before > 0 >= after:
                    lost.append((key, fold, state, round(before, 4), round(after, 4)))
    return {
        "rows": rows,
        "hold_against_the_survival_scaled_bars": hold_before,
        "hold_against_the_corrected_bars": hold_after,
        "rows_that_stop_holding": sorted(str(r) for r in lost),
        "the_kills_are_untouched": True,
        "what_this_is_not": (
            "Not the endpoint question. That one asks whether a kill figure proves cells were lost; "
            "this one asks whether the growth rate it is measured against was derived from the right "
            "clinical interval. They are independent and both are now applied."),
    }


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
                       "rate -- so the finding CONFIRMS the mark rather than changing it.",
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
