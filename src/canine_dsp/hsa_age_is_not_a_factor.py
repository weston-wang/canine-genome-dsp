"""Age is not a factor in the search. Wes, 2026-12-31, verbatim:

    "dont look at age as part of this, im saying that shouldnt be a factor in our search from the
    getgo"

This module is the audit of every place age or remaining natural life enters, and the record of what
was struck. The bar is TEN YEARS ALIVE WITH THE DISEASE CLEARED, and whether the dog is old is not an
input to finding the treatment.

THE DISTINCTION THAT DECIDES EACH ROW, and it must be got right or half this line's work would be
deleted for nothing:

  * A BOUND, PRIZE WEIGHT OR PRIORITY -- "this is worth less because the dog has few years left",
    "ten years read literally exceeds the lifespan so the bar is soft", "this stratum deserves less
    search". BARRED. Struck wherever found.
  * A REPORTED CONSEQUENCE -- "curing this returns 1.9 years per saved dog and 15% of breed deaths".
    STANDS. Wes asked that question directly and this is the answer to it. It simply may not feed
    back into the search.
  * A SURVIVABILITY CONSTRAINT -- treatment mortality, the toxicity budget. STANDS, because the
    standing rule is that the therapy cannot kill the patient. The 84%-injured result for a ten-year
    holding course says the course cannot be SURVIVED, not that the dog has too few years left.
  * A MECHANISM -- a physiological quantity that happens to vary with age and determines whether an
    agent works at all, like a protein binding or an efflux status. Kept, flagged, and NOT relaxed.
"""

from __future__ import annotations

BARRED = "BARRED -- struck"
STANDS_AS_A_REPORTED_CONSEQUENCE = "STANDS -- a reported consequence, not an input to the search"
STANDS_AS_A_SURVIVABILITY_CONSTRAINT = "STANDS -- the therapy cannot kill the patient"
KEPT_AS_A_MECHANISM = "KEPT as a mechanism, flagged, and deliberately NOT relaxed"

THE_AUDIT = {
    "hsa_escape_audit.ROUTE_11_THE_DOG_RUNS_OUT_OF_LIFE": {
        "what_it_said": "ten years from diagnosis needs a roughly twenty-year-old dog, so the "
                        "practical target is easier than the one being modelled.",
        "verdict": BARRED,
        "action": "marked SUPERSEDED in place, not deleted. Part (1) was already withdrawn earlier "
                  "today for using an all-cause median as a ceiling; the whole route is now "
                  "superseded as a reason the bar is soft. The SECOND PRIMARY TUMOUR half of it is "
                  "a real event and keeps its own standing, because that is a disease question.",
    },
    "hsa_horizon_and_guards.THE_HORIZON_IS_NOT_A_LIVE_ASSUMPTION": {
        "what_it_said": "ten years from treatment requires roughly a twenty-year-old dog; the bar "
                        "read as ten more years of life exceeds the natural lifespan.",
        "verdict": BARRED,
        "action": "that sentence is marked superseded. What survives on its own evidence and does "
                  "NOT depend on any lifespan figure: five years and ten years give the same answer "
                  "to within 0.001, because everything that fails has failed by year three.",
    },
    "hsa_coverage_verification": {
        "what_it_said": "ten years against a remaining lifespan the record puts at 4-7 years with "
                        "early detection.",
        "verdict": BARRED,
        "action": "marked superseded in place.",
    },
    "hsa_escape_audit.remaining_natural_lifespan": {
        "what_it_is": "years from diagnosis to the breed's median lifespan.",
        "verdict": "NOW CORRECTLY UNCALLED. It has no production caller, which was recorded hours "
                   "ago as a DEFECT -- a figure graded MEASURED that nothing consumes. Under this "
                   "ruling that is the RIGHT STATE, not a defect. The grade is left as it is and "
                   "the finding is re-labelled.",
    },
    "hsa_cause_deleted_lifespan": {
        "what_it_is": "what curing this tumour returns to the population: a median 1.9 years per "
                      "saved dog, 0.42 years on the breed's average age at death, 15% of all deaths "
                      "in the breed.",
        "verdict": STANDS_AS_A_REPORTED_CONSEQUENCE,
        "action": "unchanged, with the barred use written into the module so it is not reintroduced: "
                  "this number may NOT become a ceiling on the value of a cure, a weight on the "
                  "prize, or a reason one stratum is worth less search.",
    },
    "hsa_net_survival treatment mortality and hsa_horizon.cumulative_toxicity": {
        "what_they_are": "deaths and dose-limiting events in the real animal, including the "
                         "84%-injured result for a ten-year holding course.",
        "verdict": STANDS_AS_A_SURVIVABILITY_CONSTRAINT,
        "action": "untouched. Nothing in them is scaled by age or by remaining life; they are "
                  "per-episode and per-dog-day rates from trial cohorts.",
    },
    "hsa_horizon.draw p['immune_competence']": {
        "what_it_is": "a multiplier on the three immune agents, U(0.75, 1.25), anchored on canine "
                      "thymic output falling earlier in large short-lived breeds and on lower "
                      "responses being associated with decreased survival.",
        "verdict": KEPT_AS_A_MECHANISM,
        "why_it_is_not_what_Wes_barred": "it does not bound the value of a cure, weight the prize, "
                                         "or deprioritise a stratum. It is a physiological quantity "
                                         "that determines whether an immunotherapy works at all, in "
                                         "the same family as protein binding or efflux status. "
                                         "Removing it would make this line's figures BETTER, which "
                                         "is the direction this line does not move without saying "
                                         "so -- hence kept, flagged, and named here for the user to "
                                         "strike if he means it to go.",
        "and_it_is_already_nearly_neutral": "it was set to U(0.75,1.25) rather than U(0.5,1.0) on "
                                            "the clinical-outcome exemption, because both kills come "
                                            "from canine trials in this disease whose dogs were the "
                                            "predisposed large breeds at about ten years. So the "
                                            "age-derived penalty has already been removed once, for "
                                            "a reason independent of this ruling.",
        "DELIBERATELY KEPT, NOT AN OVERSIGHT": (
            "recorded so the next reader does not file this as something missed. The clinching "
            "argument is its own direction: A TERM WHOSE REMOVAL FLATTERS US IS EXACTLY THE TERM TO "
            "KEEP UNTIL SOMEONE WITH A REASON REMOVES IT. Wes's ruling is about what the search may "
            "AIM FOR, not about which mechanisms are real, and this one decides whether a treatment "
            "works in the animal it is given to -- the same class as protein binding or whether a "
            "drug crosses into the brain."),
        "what_striking_it_would_cost": "cleared share 0.651 at competence 1.00 against 0.578 at 0.75 "
                                       "and 0.717 at 1.25. Striking it entirely pins competence at "
                                       "1.0 and moves the headline by about one point upward.",
    },
    "hsa_deterministic_closure Route 10, host immunosenescence": {
        "verdict": "ALREADY SUPERSEDED AS A ROUTE, earlier today, for a different reason -- it is a "
                   "property of the patient rather than an escape of the cancer. That withdrawal "
                   "happens to be exactly what this ruling asks for, and it stands.",
    },
}


def barred_rows() -> list[str]:
    return [k for k, v in THE_AUDIT.items() if v.get("verdict") == BARRED]


def what_moves_in_the_numbers() -> dict:
    """Nothing. Stated as a result rather than an assurance."""
    return {
        "routes_cells_conditions": "unchanged. No barred item was an argument to any function.",
        "the_ten_year_figure": "unchanged. It is the share of dogs whose tumour died out, and no "
                               "age or lifespan term enters hsa_horizon.simulate except the immune "
                               "competence multiplier, which is kept.",
        "the_survival_gate": "unchanged. Its comparators are survival medians from trial cohorts, "
                             "not life tables.",
        "why_nothing_moves": "every barred item was PROSE -- a statement about how to read the bar, "
                             "never a term in the arithmetic. remaining_natural_lifespan() having no "
                             "caller is what made that true, and it is now the right state rather "
                             "than the defect it was filed as.",
    }
