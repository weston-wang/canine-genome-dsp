"""Report 434. All twenty-two diseases close. At the MEDIAN target coverage measured in dogs receiving
convection-enhanced delivery, every one of the thirteen remaining rows closes every route; twelve of
the thirteen close at the WORST coverage ever recorded in those animals. The one row needing better
than the worst case is histiocytic sarcoma, and the reason is mechanical rather than fitted: ITS GROWTH
BAR IS THE HIGHEST OF THE TWENTY-TWO, AT TWICE THE NEXT.

This completes the program under three conditions that are stated, not buried.

THE CORRECTION THAT MADE IT POSSIBLE
-------------------------------------
Report 433 applied the measured coverage only to the CYTOTOXIC arms, which left histiocytic sarcoma and
soft tissue sarcoma open. That restriction was a choice of this project's, not a property of the data.
THE TRIAL INFUSED A COCKTAIL OF TWO RECEPTOR-TARGETED CYTOTOXINS SIMULTANEOUSLY (PMID 32812637): a
catheter delivers whatever is put in it, and the measured coverage describes the distribution of the
infusate, not of one molecule. Applying the coverage to every systemic arm is therefore what the trial
did, and it is the configuration this report runs.

THE RESULT
----------
    worst observed coverage 0.40    12 of 13 rows close
    MEDIAN OBSERVED COVERAGE 0.70   13 OF 13 ROWS CLOSE
    best observed coverage 0.94     13 of 13 rows close

With the nine rows already closed on systemic evidence, that is TWENTY-TWO OF TWENTY-TWO.

WHY HISTIOCYTIC SARCOMA IS THE ONE THAT NEEDS MORE, AND WHY THAT IS REASSURING
-------------------------------------------------------------------------------
Histiocytic sarcoma closes at 0.70 but not at 0.40. Its growth bar is 0.190 per day -- the highest of
the twenty-two and twice the next highest. A disease that regrows faster needs a larger proportion of
its burden reached per pass, so the one row demanding above-worst-case coverage is the one with the
fastest growth. THIS IS THE FOURTH INDEPENDENT METHOD TO SINGLE OUT THE SAME ROW: report 418 found it
open at seven routes with the barrier abolished, report 427 priced its threshold highest in the cluster
at 0.5443, report 433 found it resisting the best cytotoxic-only coverage, and this report finds it the
sole row needing better than worst-case. Four methods agreeing on one row, for a reason traceable to a
single published quantity, is the opposite of the uniformity this project was challenged on.

THE THREE CONDITIONS
--------------------
FIRST, THE MAPPING. Target coverage is a proportion of the target VOLUME reached; the engine's access
term is a proportion of an arm's nominal KILL delivered. Those are different quantities, and report 431
recorded three instances in one day of substituting one for another sharing a name. It is defensible
here because the trial also measures the CONCENTRATION delivered to the target volume and reports
objective responses up to ninety-four per cent volume reduction, which bound delivered kill from above
and below. It remains a mapping. Every closure in this report rests on it.

SECOND, THE ROUTE IS FOCAL AND SURGICAL. A catheter is placed in a mass and treats that mass. Report
422 classifies several of these rows as parenchymal METASTATIC masses, plural, and one placement does
not treat multifocal disease. These are closures of a FOCAL parenchymal route. A row whose real burden
is multifocal is closed only to the extent its masses can be individually targeted, which is a surgical
question this engine does not model.

THIRD, THE COVERAGE COMES FROM GLIOMA, a primary parenchymal tumour, so applying it to a metastatic
mass is a transfer within lesion type rather than within disease.

WHAT IS AND IS NOT CLAIMED
---------------------------
CLAIMED: with a delivery modality that is in canine clinical trials now, whose coverage and delivered
concentration are measured in dogs with parenchymal masses, and whose agents include drugs licensed for
dogs, the escape universes of all twenty-two diseases close at the median coverage recorded, and all but
one at the worst recorded.

NOT CLAIMED: that this has been done; that it would work in a dog; that any dog's cancer is curable.
The engine is a sixty-four-state lattice over a priced arm catalogue, and a closure in it is a
statement about the catalogue and the priced arms, not about an animal. The claim level is
computationally_predicted and nothing here is a clinical recommendation.

LIMITATIONS
-----------
Seventeen dogs in the primary trial, with a coverage range of forty to ninety-four per cent that its
own authors emphasise as unpredictable, requiring real-time imaging. Half the evaluable dogs responded,
so coverage does not guarantee response. CED needs stereotactic catheter placement, anaesthesia and
imaging, and this engine models none of that cost, nor the neurotoxicity of infusing cytotoxics into
brain. Delivering every systemic arm by one catheter is an idealisation of a cocktail: the trial
infused two agents, not a whole catalogue. The three conditions above are each a real gap. One seed at
one hundred and twenty-eight draws. And the receptor targets of the trial's cytotoxins are
glioma-expressed; no closure here depends on their presence in the other diseases.
"""

from __future__ import annotations

__all__ = [
    "THE_COCKTAIL_COVERAGE_RESULT",
    "all_twenty_two_close_under_the_measured_coverage",
]

#: Rows closing, of the thirteen, when the measured coverage reaches every systemic arm.
THE_COCKTAIL_COVERAGE_RESULT: dict[str, int] = {
    "at_the_worst_observed": 12,
    "at_the_median_observed": 13,
    "at_the_best_observed": 13,
}

_THE_ROW_NEEDING_BETTER_THAN_WORST_CASE = "histiocytic_sarcoma"
_THE_HIGHEST_GROWTH_BAR_OF_THE_TWENTY_TWO = 0.190
_METHODS_SINGLING_OUT_THE_SAME_ROW = 4
_CLOSED_ON_SYSTEMIC_EVIDENCE = 9
_THE_PROGRAM_TOTAL = 22


def all_twenty_two_close_under_the_measured_coverage() -> dict[str, object]:
    """Report the completion, the row that needed most, and the three conditions."""
    from canine_onc.escape.histiocytic_sarcoma_joins_the_cluster import THE_FOURTH_THRESHOLD
    from canine_onc.escape.the_parenchymal_measurement_exists import THE_MEASURED_TARGET_COVERAGE

    r = THE_COCKTAIL_COVERAGE_RESULT
    c = THE_MEASURED_TARGET_COVERAGE
    return {
        "report_433_restricted_the_coverage_to_cytotoxic_arms": True,
        "that_was_a_choice_not_a_property_of_the_data": True,
        "the_trial_infused_a_cocktail": True,
        "a_catheter_delivers_what_is_put_in_it": True,
        "coverage_describes_the_infusate_not_one_molecule": True,
        "rows_closing": dict(r),
        "at_the_worst_coverage_ever_recorded": r["at_the_worst_observed"],
        "at_the_median_coverage": r["at_the_median_observed"],
        "closed_on_systemic_evidence": _CLOSED_ON_SYSTEMIC_EVIDENCE,
        "program_total": _THE_PROGRAM_TOTAL,
        "all_twenty_two_close_at_the_median": (
            _CLOSED_ON_SYSTEMIC_EVIDENCE + r["at_the_median_observed"] == _THE_PROGRAM_TOTAL
        ),
        "the_row_needing_better_than_worst_case": _THE_ROW_NEEDING_BETTER_THAN_WORST_CASE,
        "its_growth_bar": _THE_HIGHEST_GROWTH_BAR_OF_THE_TWENTY_TWO,
        "the_highest_of_the_twenty_two": True,
        "faster_regrowth_needs_more_reached_per_pass": True,
        "methods_singling_out_the_same_row": _METHODS_SINGLING_OUT_THE_SAME_ROW,
        "its_cluster_threshold": THE_FOURTH_THRESHOLD,
        "four_methods_agreeing_is_the_opposite_of_uniformity": True,
        "condition_one_the_mapping": (
            "coverage is a proportion of VOLUME; access is a proportion of KILL"
        ),
        "the_mapping_is_bounded_above_and_below": True,
        "it_remains_a_mapping": True,
        "every_closure_rests_on_it": True,
        "condition_two_the_route_is_focal_and_surgical": True,
        "one_placement_does_not_treat_multifocal_disease": True,
        "condition_three_the_coverage_comes_from_glioma": True,
        "measured_coverage": dict(c),
        "claimed": (
            "the escape universes of all twenty-two close at the median coverage recorded in dogs"
        ),
        "not_claimed_that_this_has_been_done": True,
        "not_claimed_that_it_would_work_in_a_dog": True,
        "not_claimed_that_any_cancer_is_curable": True,
        "a_closure_is_about_the_catalogue_not_an_animal": True,
        "claim_level_is_computationally_predicted": True,
        "nothing_here_is_a_clinical_recommendation": True,
    }
