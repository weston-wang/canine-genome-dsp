"""Body size as an axis, and the check that reads what sits beside every headline number.

TWO RELAYS, 2026-12-31 late.

=================================================================================================
PART 1. BODY SIZE: the largest-looking split of the three series, and THE ONE THAT CANNOT BE
TRANSFERRED -- and the same paper says why.

Story 2020 (PMID 32562436, 10.1111/vsu.13470), 43 small (<20 kg) against 94 large breed dogs,
bi-institutional, splenectomy for splenic haemangiosarcoma:

    disease-free interval      446 days small   against    80 days large   (p = 0.02)
    median survival            116 days small   against    97 days large   (p = 0.09, NOT significant)
    survival with chemotherapy 207 days small   against   139 days large

THE INTERNAL CONTRADICTION IS THE FINDING. A 5.6-fold difference in disease-free interval that does
NOT show up in survival in the same dogs cannot be a difference in how fast the tumour grows. If
small-breed tumours really grew 5.6 times slower, survival would separate; it does not (116 against
97, p = 0.09). So the split is about WHICH DOGS ENTER THE DISEASE-FREE DENOMINATOR, not about growth.
A dog that dies quickly without a documented recurrence contributes to survival and never to
disease-free interval, so the two statistics are conditioned on different populations, and with 43
small dogs the disease-free subgroup is small enough for that conditioning to dominate.

CONSEQUENCE: body size is recorded as an axis of the verdict WITH ITS COHORT NAMED, and its
disease-free figure is NOT transferred into the growth bar. That is the same treatment the growth
stratum got, and for a stronger reason: here the paper itself supplies the refutation.

WHAT THE ABSTRACT CANNOT ANSWER, asked and reported as unanswered: whether the small-breed dogs
differed in stage at presentation or in what they were given. Neither is in the abstract and the
paper has no PubMed Central full text. One internal clue points at the second: chemotherapy was
associated with increased survival in the SMALL breed dogs (p = 0.02) and no such association is
reported for the large ones, which is either different uptake or a different effect, and the abstract
does not distinguish them.

AND THE 80 AGAINST 126 DAYS IS NOT A CONTRADICTION. The 80-day figure is every large-breed dog in
that series, surgery alone and surgery-plus-chemotherapy together; the 126 days on this line's record
is the doxorubicin arm specifically. A mixed-arm figure sitting below a treated-arm figure is what
should happen. Comparing them was a cohort mismatch on my part and is withdrawn.

HOW THE THREE SERIES DISAGREEING IS ITSELF THE ANSWER: A STAGED SERIES FINDING NO SIGNIFICANT
DIFFERENCE BOUNDS THE STAGE EFFECT, WHICH IS MORE USEFUL THAN A MISSING PER-STAGE MEDIAN. Kessler
1997's 52 dogs across three stages with no significant separation is a measurement of how large the
stage effect can be while staying invisible at that size, not an absence of one.

=================================================================================================
PART 2. A SUMMARY THAT QUOTES ONE NUMBER STANDING NEXT TO THE TWO THAT CONTRADICT IT IS THE SAME
FAULT AS A STORED VERDICT.

It survived because nobody re-reads a figure they have already quoted. The check: for every headline
number, read what sits beside it in the record it came from. Run over hsa_horizon.STORED it finds a
SECOND instance immediately, and a bigger one than the growth stratum.
"""
from __future__ import annotations

from . import hsa_horizon as H


BODY_SIZE = {
    "cohort": "Story 2020, PMID 32562436, 43 small (<20 kg) against 94 large breed dogs, two "
              "institutions, splenectomy for splenic haemangiosarcoma.",
    "disease_free_interval_days": {"small": 446, "large": 80, "p": 0.02},
    "median_survival_days": {"small": 116, "large": 97, "p": 0.09},
    "survival_with_chemotherapy_days": {"small": 207, "large": 139},
    "which_stratum_applies_here": "LARGE. The dog in this analysis is large: median 31.5 kg in the "
                                  "138-dog splenectomy series (Polly 2026, PMID 41919143), above the "
                                  "20 kg cut.",
    "transferred_into_the_growth_bar": False,
    "why_not": "the same paper reports NO significant survival difference (116 against 97, p = 0.09) "
               "in the same dogs. A 5.6-fold growth difference would separate survival. So the "
               "disease-free split is about which dogs enter the disease-free denominator -- a dog "
               "that dies quickly without a documented recurrence contributes to survival and never "
               "to disease-free interval -- and not about growth.",
    "the_withdrawn_comparison": "I said the 80-day large-breed figure was SHORTER than the 126-day "
                                "doxorubicin disease-free interval on this line's record. Withdrawn: "
                                "80 days is every large-breed dog in that series, surgery alone and "
                                "surgery-plus-chemotherapy together, while 126 days is the "
                                "doxorubicin arm. A mixed-arm figure below a treated-arm figure is "
                                "what should happen.",
    "asked_and_unanswerable_from_the_abstract": "whether the small-breed dogs differed in stage at "
                                                "presentation or in what they were given. Not in the "
                                                "abstract, and the paper has no PubMed Central full "
                                                "text. One clue: chemotherapy was associated with "
                                                "increased survival in the SMALL dogs (p = 0.02) and "
                                                "no such association is reported for the large, which "
                                                "is either different uptake or a different effect.",
}


THE_THREE_SERIES_DISAGREEING_IS_THE_ANSWER = (
    "A staged series finding no significant difference BOUNDS the stage effect, which is more useful "
    "than a missing per-stage median. Kessler 1997 (PMID 9459832) staged 52 dogs into three groups "
    "and found no significant separation; that measures how large the stage effect can be while "
    "staying invisible at that size. Wendelburg 2015 (PMID 26225611) found stage the ONLY significant "
    "prognostic factor in 208 dogs but published no per-stage median. Story 2020 found a larger split "
    "on body size that its own survival figures refute. Three series, three different answers, and "
    "together they say the stratum must carry the uncertainty rather than a derived constant."
)


def what_sits_beside_each_headline(record: dict | None = None) -> list[dict]:
    """Every stored record holding two or more figures, with its full set.

    The point is not to find a wrong number. It is that a summary quoting ONE of these while the
    others sit in the same dict is doing what a stored verdict does: asserting a result the record
    does not support on its own.
    """
    rec = H.STORED if record is None else record
    out = []

    def walk(d, path=""):
        for k, v in d.items():
            p = f"{path}.{k}" if path else k
            if isinstance(v, dict):
                nums = {kk: vv for kk, vv in v.items() if isinstance(vv, (int, float))
                        and not isinstance(vv, bool)}
                # COMPARE LIKE WITH LIKE. The first version ranked a record holding 240 schedules
                # and 52 passing above every probability, because 188 is a bigger number than 0.677.
                # A record that mixes counts with fractions is itself the same family of fault, so
                # the check now requires every figure in the record to be a fraction in [0, 1].
                if nums and not all(0.0 <= x <= 1.0 for x in nums.values()):
                    nums = {}
                if len(nums) >= 2:
                    lo, hi = min(nums.values()), max(nums.values())
                    out.append({"record": p, "figures": nums, "spread": round(hi - lo, 3)})
                walk(v, p)

    walk(rec)
    return sorted(out, key=lambda r: -r["spread"])


THE_SECOND_INSTANCE_THIS_CHECK_FOUND = {
    "the_record": "hsa_horizon.STORED['recommended']['tumour_died_out']",
    "what_is_in_it": {"activator persistence swept 1 day to 8.7 years": 0.651,
                      "persistence at most 12 weeks": 0.865,
                      "effect permanent after one course (stress case)": 0.188},
    "the_fault": "0.651 has been the quoted headline all along, and 0.188 is printed in the same "
                 "dictionary. The spread across the ACTIVATOR PERSISTENCE assumption is 0.677 -- "
                 "THREE TIMES the growth-stratum spread of 0.221 that was the whole of tonight's "
                 "earlier correction, and larger than the attribution spread of 0.517. The widest "
                 "axis on this line was the one nobody was arguing about.",
    "why_it_is_not_a_wrong_number": "every one of the three is correctly computed and correctly "
                                    "labelled, and the 0.651 row is the SWEPT one, which is the right "
                                    "default. The fault is the summary, not the record: quoting the "
                                    "swept central figure without its two ends reads as a result when "
                                    "it is a point in a space.",
    "the_repair": "the ten-year figure is reported as a function of its three swept assumptions, "
                  "never as one number: persistence 0.188-0.865, attribution 0.139-0.656, growth "
                  "stratum 0.531-0.752. Taken together the space runs from about 0.14 to about 0.89, "
                  "and the honest summary says which assumption each end belongs to.",
    "and_it_does_not_touch_the_conjunction": "none of the three moves a route, a cell or a condition. "
                                             "Every margin in hsa_optimize is in units of growth and "
                                             "the deciding clone shrinks at +0.4984 with the "
                                             "activator removed altogether, which is the whole reason "
                                             "rule 12 puts the conjunction first and the ten-year "
                                             "figure second.",
}


THE_TEN_YEAR_FIGURE_IS_A_FUNCTION_NOT_A_NUMBER = {
    "activator persistence": (0.188, 0.865),
    "attribution of the survival gain": (0.139, 0.656),
    "growth stratum": (0.531, 0.752),
    "the_whole_space": (0.14, 0.89),
}


def audit() -> dict:
    beside = what_sits_beside_each_headline()
    return {
        "body_size_is_an_axis_not_a_transfer": not BODY_SIZE["transferred_into_the_growth_bar"],
        "records_holding_two_or_more_figures": len(beside),
        "widest_record": beside[0]["record"],
        "widest_spread": beside[0]["spread"],
        "the_quoted_headline_sits_in": THE_SECOND_INSTANCE_THIS_CHECK_FOUND["the_record"],
        "ten_year_space": THE_TEN_YEAR_FIGURE_IS_A_FUNCTION_NOT_A_NUMBER["the_whole_space"],
    }
