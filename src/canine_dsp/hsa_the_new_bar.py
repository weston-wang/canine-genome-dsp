"""The bar is no longer ten years alive. Wes, 2026-12-31, verbatim:

    "you are thinking statistics, im thinking if you remove that as a failure mode, and start
     introducing anti aging things, 20+ is probably much more possible right"
    "ok so anchor everything on that"

THE BAR IS THAT THE DISEASE IS REMOVED AS A FAILURE MODE, PERMANENTLY, WITH THE DOG SURVIVING THE
TREATMENT. The years the dog then lives belong to the anti-ageing side, not to this search, because
removing a cause of death and lowering the ageing rate compound rather than add. It also completes
what the age ruling started: we were told not to count the dog's remaining years, and now we are not
asked to.

The bar is a CONJUNCTION OF TWO CLAIMS and both must be answered:
  1. the disease is gone, permanently -- answered by the EXTINCTION DAY, not by a flat curve;
  2. the dog survived the treatment -- answered by the mortality attributable to THIS programme.

Nothing new is computed here. This module states which figure answers which bar, so a later reader
does not mix the two, and assembles the conjunction from quantities already on the record.
"""

from __future__ import annotations

import numpy as np

from canine_dsp import hsa_horizon as H
from canine_dsp import hsa_net_survival as N

# -------------------------------------------------------------------------------------------------
# 1. which figure answered which bar
# -------------------------------------------------------------------------------------------------

WHICH_FIGURE_ANSWERS_WHICH_BAR = {
    "answered_THE_OLD_BAR_ten_years_alive__DO_NOT_QUOTE_AS_THE_VERDICT": {
        "net survival against standard care at ten years, +0.647":
            "a share of dogs ALIVE. Under the new bar the dog's years are not the question. Keep it "
            "as evidence that the programme beats conventional care, which is still worth knowing.",
        "the growth-stratum range 0.40 / 0.54 of dogs alive at ten years":
            "same quantity, stratified. SUPERSEDED as the headline by the CLEARED share below, "
            "which is the same strata asking the new question.",
        "net survival behind standard care out to 180 days in both strata":
            "a statement about the first six months of SURVIVAL. It does not bear on whether the "
            "disease is removed, but it is a real cost of the programme and is kept on the record.",
        "the 84%-injured result for a ten-year holding course":
            "CHANGES ROLE, NOT VALUE. It was the reason holding was forbidden HERE; holding is now "
            "disqualified everywhere by the bar itself. Keep it, because it is the only MEASURED "
            "version of that claim on the project -- an argument from arithmetic is cheaper to "
            "dispute than one from a toxicity budget.",
    },
    "answers_THE_NEW_BAR_the_disease_removed_as_a_failure_mode": {
        "the cleared share by growth stratum": "the share of dogs whose tumour reached ZERO CELLS.",
        "the extinction day": "the day it reached zero, against the day of the last dose. THIS IS "
                              "THE EVIDENCE FORM OF THE NEW BAR. A flat curve after year five is "
                              "not evidence of removal -- it is equally what an unmodelled tail "
                              "looks like. An extinction day before the last dose is evidence, "
                              "because nothing is being credited after the course.",
        "the programme's own attributable mortality": "the second conjunct. The bar says the dog "
                                                      "survives the treatment, so this is now a "
                                                      "FIRST-CLASS PART OF THE VERDICT rather than "
                                                      "a side constraint.",
    },
    "the_one_line_for_a_later_reader": (
        "figures about how long the dog LIVES answered the old bar; figures about whether the TUMOUR "
        "IS GONE and whether the DOG SURVIVED THE COURSE answer the new one. The extinction day is "
        "the new bar's evidence and this line already measured it."),
}


# -------------------------------------------------------------------------------------------------
# 2. the second conjunct, decomposed, because the headline figure is the wrong one to use
# -------------------------------------------------------------------------------------------------

def mortality_attributable_to_this_programme(n: int = 200_000, seed: int = 29) -> dict:
    """The 0.365 whole-course figure answers a different question and must not be used here.

    Two of its six components do not belong to this programme's own cost. The SPLENECTOMY is in
    every arm including no treatment at all -- it is how the diagnosis is made and the bleeding
    stopped -- and was already netted out of the survival gate for that reason. The PERICARDECTOMY
    is CONDITIONAL on cardiac involvement, which is 8.7% of dogs, and charging it to every dog was
    the error corrected earlier in this line's history.
    """
    m = N.treatment_mortality(n=n, seed=seed)
    comp = m["components"]
    shared = "splenectomy for a ruptured splenic mass"
    conditional = "pericardectomy with right-auricular resection"
    own = {k: v["median_per_episode"] for k, v in comp.items()
           if k not in (shared, conditional)}
    survive = 1.0
    for p in own.values():
        survive *= 1.0 - p
    added = 1.0 - survive
    with_heart = 1.0 - survive * (1.0 - comp[conditional]["median_per_episode"])
    return {
        "the_whole_course_figure_that_answers_a_different_question": m["median"],
        "why_it_is_the_wrong_one_here": "it charges the splenectomy, which every arm pays including "
                                       "doing nothing, and the pericardectomy, which only 8.7% of "
                                       "dogs undergo.",
        "shared_with_every_arm": {shared: comp[shared]["median_per_episode"]},
        "conditional_on_cardiac_involvement_8_7_percent": {
            conditional: comp[conditional]["median_per_episode"]},
        "this_programme_s_OWN_added_mortality": round(added, 4),
        "its_components": own,
        "for_the_cardiac_stratum": round(with_heart, 4),
        "the_combination_rule": "independent events across episodes, 1 - prod(1 - p). Stated "
                                "because a sum would be wrong above a few per cent and this line "
                                "requires the rule to be named wherever a rate is arithmetic.",
    }


# -------------------------------------------------------------------------------------------------
# 3. the verdict in the new bar's own currency
# -------------------------------------------------------------------------------------------------

def the_verdict(n: int = 9_000, persistence_max_days: float = 3162.0) -> dict:
    """Disease removed AND dog alive, by growth stratum, with the extinction day beside each."""
    ext = H.when_does_the_tumour_actually_die_out(n=n, persistence_max_days=persistence_max_days)
    mort = mortality_attributable_to_this_programme(n=50_000)
    survives = 1.0 - mort["this_programme_s_OWN_added_mortality"]
    survives_heart = 1.0 - mort["for_the_cardiac_stratum"]
    rows = {}
    for name, row in ext["by_growth_stratum"].items():
        rows[name] = {
            "growth_rate_median": row["growth_rate_median"],
            "disease_removed": row["cleared_share"],
            "median_extinction_day": row["median_extinction_day"],
            "extinction_before_the_last_dose": row[
                "share_of_its_cleared_dogs_reaching_zero_before_the_last_dose"],
            "removed_AND_survived_the_treatment": round(row["cleared_share"] * survives, 4),
            "removed_AND_survived__cardiac_stratum": round(
                row["cleared_share"] * survives_heart, 4),
        }
    return {
        "last_dose_day": ext["last_dose_day"],
        "by_growth_stratum": rows,
        "the_second_conjunct": {
            "own_added_mortality": mort["this_programme_s_OWN_added_mortality"],
            "cardiac_stratum": mort["for_the_cardiac_stratum"],
        },
        "what_is_NOT_in_this_number": "the dog's remaining years, by instruction. Whatever the dog "
                                      "lives after the disease is removed belongs to the ageing "
                                      "side of the question, not to this search.",
        "the_honest_weak_half": "the SECOND conjunct, not the first. The disease is removed in 0.55 "
                                "to 0.74 of dogs and the extinction day is measured; what costs the "
                                "verdict most is that this programme's own agents kill about a "
                                "tenth of the dogs it treats, before any heart operation.",
    }


THE_EARLY_DETECTION_TENSION_SURVIVES_BUT_IS_NO_LONGER_A_TENSION_WITH_THE_BAR = {
    "what_stays_true": "a slower tumour is still hit less hard in absolute terms, because every kill "
                       "on this line is calibrated as a multiple of growth. The slowest stratum "
                       "clears least, 0.55 against 0.74.",
    "what_stops_being_a_problem": "it was a tension with the OLD bar, which asked how long the dog "
                                  "lives and therefore set the early-detected dog against the "
                                  "ten-year horizon. The new bar asks whether the disease is gone, "
                                  "and early detection unambiguously helps that -- a smaller burden "
                                  "needs fewer logs removed.",
    "the_residual_and_it_is_real": "the two effects pull opposite ways on the CLEARED share and the "
                                   "model carries both, which is why the slowest stratum is still "
                                   "the weakest. Early detection is a net help under the new bar "
                                   "and not a free one.",
}
