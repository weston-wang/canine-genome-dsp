"""Treatment mortality as a term in the same calculation as the tumour (2026-12-31).

Wes, settling the question: "I don't get the mortality question, isn't the whole point about
finding a treatment to keep the patient from mortality" and "I thought I set a constraint that
the treatment can't kill the patient, also that 20% chance is a generalization right? Shouldn't
our constraint catch it".

He is right on both counts and both were defects.

1. A CAP IS THE WRONG OBJECT. The line carried MORTALITY_CAP = 0.05 and a bound of 0.0933, and
   nothing compared them -- but comparing them would also have been wrong. A standalone cap asks
   "does the treatment kill more than 5 in 100" when the question is "does the dog live longer
   with the treatment than without it". Against a disease that kills essentially every dog inside
   eighteen months, a 9% treatment mortality is not a reason to withhold treatment; it is a cost
   to be subtracted from a much larger benefit. Worse, the 0.0933 bound is a function of COHORT
   SIZE, so a cap would have rejected agents for the smallness of their trials. Replaced here by
   NET SURVIVAL: P(alive at the horizon | programme) against P(alive | no treatment). A programme
   fails when it kills more dogs than the disease would have.

2. THE 9.3% IS A COHORT AVERAGE AND MUST NOT BE ONE NUMBER. It was a single figure applied to
   every draw, which is the flat-prior error wearing different clothes. Decomposed below into
   per-episode and per-agent risks, each with its own denominator, each conditioned on what
   actually varies: which procedures the programme contains, how many episodes of each, and how
   the published cohort differs from the dog being treated.

HORIZON. Scored at 540 days, the window the corner requires, and at 3650 for the ten-year
question. Both are reported.
"""

from __future__ import annotations

import numpy as np

HORIZON_DAYS = 540.0
TEN_YEARS = 3650.0

# =============================================================================================
# THE DECOMPOSITION. One entry per death risk, with its own denominator and its own conditioning.
# =============================================================================================
#
# `kind` says what the risk is paid per: "course" once per programme, "session" per episode.
# `cohort_gap` says how the published cohort differs from the dog being treated, and which way
# that pushes the number -- rule 15, applied to mortality rather than to efficacy.

DEATH_RISKS = (
    {"agent": "splenectomy for a ruptured splenic mass",
     "kind": "course", "episodes": 1,
     "deaths": 42, "n": 542,
     "citation": "Lynch 2015, JAVMA 247(6):636-42, PMID 26331422, 10.2460/javma.247.6.636: 500 "
                 "of 542 dogs survived to discharge after splenectomy for a splenic mass.",
     "cohort_gap": "THE COHORT AVERAGE IS THE WRONG NUMBER FOR THIS DOG, and the paper says so "
                   "itself: hemoperitoneum and malignancy, hemangiosarcoma above all, were more "
                   "common in the 240 of 542 dogs who were transfused, and transfused dogs had "
                   "HIGHER odds of death in hospital. The case under analysis is a ruptured "
                   "splenic tumour with haemoperitoneum, so it sits in the transfused stratum. "
                   "7.7% is therefore a FLOOR for this dog, not its rate.",
     "stratum_prior": "the 42 deaths are split between the strata with the transfused share "
                      "swept 0.60 to 0.95, giving a transfused rate of 42*phi/240, i.e. 0.105 to "
                      "0.166. That range is the prior; its width is the thing that is unknown.",
     "floor_from_the_wrong_cohort": "laparoscopic-assisted splenectomy in 136 dogs explicitly "
                                    "WITHOUT haemoabdomen lost 1 dog, 0.7% (McGaffey 2022, JAVMA "
                                    "260(11):1309-1315, PMID 35482563, 10.2460/javma.21.12.0536). "
                                    "Recorded as the floor it is, and as the clearest example on "
                                    "this line of a real number from the wrong cohort."},
    {"agent": "pericardectomy with right-auricular resection",
     "kind": "course", "episodes": 1,
     "deaths": 3, "n": 23,
     "citation": "Weisse 2005, JAVMA 226(4):575-9, PMID 15742699, 10.2460/javma.2005.226.575: 20 "
                 "of 23 dogs discharged.",
     "cohort_gap": "charged ONLY to programmes that contain the operation, i.e. dogs with "
                   "pericardial involvement. A named fatal mode, intraoperative ventricular "
                   "fibrillation, has no denominator anywhere (Raleigh 2022, PMID 35257394) and "
                   "so cannot be added as a rate; it widens the upper tail without a number."},
    {"agent": "targeted toxin, one cycle",
     "kind": "course", "episodes": 1,
     "deaths": 0, "n": 23,
     "citation": "Borgatti 2017, PMID 28193671, 10.1158/1535-7163.MCT-16-0637.",
     "cohort_gap": "same disease, same stage, same schedule as the programme. No gap."},
    {"agent": "macrophage activator",
     "kind": "course", "episodes": 1,
     "deaths": 0, "n": 16,
     "citation": "randomised arm of Vail 1995, PMID 9815908.",
     "cohort_gap": "same disease and species. No gap."},
    {"agent": "chemoembolization (salvage only, NOT in the programme)",
     "kind": "session", "episodes": 0,
     "deaths": 2, "n": 27,
     "citation": "Cheng 2021, PMID 33955600.",
     "cohort_gap": "both deaths followed embolizing a large non-resectable liver tumour, so the "
                   "0.074 per session is a CEILING for an adjuvant bed. Per SESSION, which is "
                   "what makes repetition expensive."},
    {"agent": "epigenetic inhibitor",
     "kind": "course", "episodes": 1,
     "deaths": None, "n": 0,
     "class_anchor": (2, 120),
     "citation": "no canine exposure. Anchored on the class at its maximum tolerated dose: "
                 "treatment-related death in oncology phase-I programmes runs at roughly 1-2%, "
                 "so a Beta posterior on 2 of 120 is used and LABELLED A CLASS ASSUMPTION. This "
                 "replaces 'recorded as unknown', which excluded the two agents carrying the "
                 "corner from the only mortality figure the line had.",
     "cohort_gap": "humans, other tumours, a class rather than this agent. Transferred, never "
                   "measured, and it is the weakest input in this module."},
    {"agent": "radioligand",
     "kind": "course", "episodes": 1,
     "deaths": None, "n": 0,
     "class_anchor": (1, 106),
     "citation": "no canine exposure. Anchored on the 106 patients given Ac-225-PSMA-617 "
                 "(Lawal 2022, PMID 35384462, 10.1007/s00259-022-05778-w), where severe "
                 "haematological toxicity was rare and no treatment death is attributed; a Beta "
                 "posterior on 1 of 106 is the smallest defensible non-zero rate. CLASS "
                 "ASSUMPTION.",
     "cohort_gap": "humans, prostate cancer, a different carrier. Transferred."},
)


def _rate_draws(risk: dict, rng: np.random.Generator, n: int) -> np.ndarray:
    """A DISTRIBUTION per risk, not a point, conditioned on what varies."""
    if risk["agent"].startswith("splenectomy"):
        # the stratum the dog is actually in, not the cohort average
        phi = rng.uniform(0.60, 0.95, n)
        return 42.0 * phi / 240.0
    if risk["n"] == 0:
        a, b = risk["class_anchor"]
        return rng.beta(a + 1, b - a + 1, n)
    return rng.beta(risk["deaths"] + 1, risk["n"] - risk["deaths"] + 1, n)


def treatment_mortality(programme: tuple[str, ...] | None = None,
                        episodes: dict | None = None,
                        n: int = 200_000, seed: int = 19) -> dict:
    """P(a treatment kills the dog), as a distribution over the programme's own components."""
    rng = np.random.default_rng(seed)
    episodes = episodes or {}
    live = [r for r in DEATH_RISKS
            if (programme is None and r["episodes"] > 0) or
               (programme is not None and r["agent"] in programme)]
    survive = np.ones(n)
    per_agent = {}
    for r in live:
        k = episodes.get(r["agent"], max(r["episodes"], 1))
        p = _rate_draws(r, rng, n)
        survive *= (1.0 - p) ** k
        per_agent[r["agent"]] = {"episodes": k, "median_per_episode": round(float(np.median(p)), 4)}
    death = 1.0 - survive
    return {
        "components": per_agent,
        "median": round(float(np.median(death)), 4),
        "10th_90th": (round(float(np.quantile(death, 0.10)), 4),
                      round(float(np.quantile(death, 0.90)), 4)),
        "draws": death,
    }


# =============================================================================================
# THE DISEASE, which is what the treatment is being compared against.
# =============================================================================================

DISEASE_BASELINE = {
    "what_happens_without_treatment": "splenectomy alone gives a median survival of 48 to 86 days "
                                      "in this disease (Wendelburg 2015, PMID 26225611, and the "
                                      "record's splenic series). The tumour is already "
                                      "disseminated at diagnosis, so the untreated course is not "
                                      "a plateau.",
    "survival_at_the_horizon": "on an exponential with that median, the share alive at 540 days "
                               "is 0.5^(540/median), i.e. 0.0004 at a 48-day median and 0.013 at "
                               "86 days. Between four in ten thousand and thirteen in a thousand.",
    "why_this_is_the_whole_answer_to_the_cap": "the comparator kills about 99.5% of dogs inside "
                                               "the window the corner requires. A treatment "
                                               "mortality of 9%, or even 20%, cannot be the "
                                               "binding consideration against that, which is why "
                                               "a standalone 5% cap was the wrong instrument. It "
                                               "would have rejected every programme that works.",
}


def _baseline_alive(horizon: float, rng: np.random.Generator, n: int) -> np.ndarray:
    median = rng.uniform(48.0, 86.0, n)
    return 0.5 ** (horizon / median)


def net_survival(programme: tuple[str, ...] | None = None,
                 episodes: dict | None = None,
                 disease_free_share: float = 0.9636,
                 horizon: float = HORIZON_DAYS,
                 n: int = 200_000, seed: int = 19) -> dict:
    """Alive under the programme against alive under no treatment. THE GATE.

    `disease_free_share` is the share of the space in which the programme controls the tumour --
    by default the re-centred figure, 0.9636. A dog alive at the horizon is one the programme did
    not kill AND whose tumour the programme held.
    """
    rng = np.random.default_rng(seed)
    tox = treatment_mortality(programme, episodes, n=n, seed=seed)
    alive_treated = (1.0 - tox["draws"]) * disease_free_share
    alive_untreated = _baseline_alive(horizon, rng, n)
    net = alive_treated - alive_untreated
    return {
        "horizon_days": horizon,
        "treatment_mortality_median": tox["median"],
        "treatment_mortality_10th_90th": tox["10th_90th"],
        "alive_under_the_programme": round(float(np.median(alive_treated)), 4),
        "alive_under_no_treatment": round(float(np.median(alive_untreated)), 4),
        "net_survival_median": round(float(np.median(net)), 4),
        "share_of_draws_where_the_programme_is_better_than_nothing":
            round(float((net > 0).mean()), 4),
        "passes": bool((net > 0).mean() > 0.95),
        "components": tox["components"],
    }


# =============================================================================================
# DOES THE GATE BITE? A programme built to fail it, and the two operations tested on their own.
# =============================================================================================

COMPARATORS = {
    "nothing": "splenectomy alone, median 48-86 days. Share alive at 540 days 0.0004 to 0.013.",
    "standard_of_care": "splenectomy plus doxorubicin, disease-free interval 126 days (the "
                        "record's corrected figure, which replaced 133). Share alive at 540 days "
                        "0.5^(540/126) = 0.051.",
    "the_recorded_programme": "this line's own programme, so that ADDING a component has to earn "
                              "its own mortality rather than merely beat doing nothing.",
}


def _comparator_alive(which: str, horizon: float, rng, n: int) -> np.ndarray:
    if which == "nothing":
        return _baseline_alive(horizon, rng, n)
    if which == "standard_of_care":
        median = rng.uniform(110.0, 140.0, n)      # 126 days, with the record's spread
        return 0.5 ** (horizon / median)
    if which == "the_recorded_programme":
        tox = treatment_mortality(None, None, n=n, seed=71)
        return (1.0 - tox["draws"]) * 0.9636
    raise ValueError(which)


def net_survival_against(which: str, programme=None, episodes=None,
                         disease_free_share: float = 0.9636,
                         horizon: float = HORIZON_DAYS,
                         n: int = 200_000, seed: int = 19) -> dict:
    """The gate, against a named comparator rather than against nothing."""
    rng = np.random.default_rng(seed)
    tox = treatment_mortality(programme, episodes, n=n, seed=seed)
    alive = (1.0 - tox["draws"]) * disease_free_share
    base = _comparator_alive(which, horizon, rng, n)
    net = alive - base
    return {"comparator": which,
            "treatment_mortality_median": tox["median"],
            "alive_under_the_programme": round(float(np.median(alive)), 4),
            "alive_under_the_comparator": round(float(np.median(base)), 4),
            "net_survival_median": round(float(np.median(net)), 4),
            "share_better_than_the_comparator": round(float((net > 0).mean()), 4),
            "passes": bool((net > 0).mean() > 0.95)}


FAILING_PROGRAMMES = {
    "twenty embolization sessions": dict(
        programme=("chemoembolization (salvage only, NOT in the programme)",
                   "splenectomy for a ruptured splenic mass"),
        episodes={"chemoembolization (salvage only, NOT in the programme)": 20},
        disease_free_share=0.9636),
    "two operations and almost no tumour control": dict(
        programme=("splenectomy for a ruptured splenic mass",
                   "pericardectomy with right-auricular resection"),
        disease_free_share=0.05),
}


def the_gate_bites() -> dict:
    """Constructed to fail, so the gate is shown to REJECT and not merely to report.

    The first run of this exposed the real finding: against NOTHING almost nothing fails, because
    the comparator kills 99.5% of dogs. That is not a loose threshold, it is the truth about this
    disease, and it is the whole answer to the cap question. The gate only discriminates once the
    comparator is the best available alternative.
    """
    rows = {}
    for name, kw in FAILING_PROGRAMMES.items():
        rows[name] = {c: net_survival_against(c, **kw) for c in COMPARATORS}
    rows["the recorded programme"] = {
        c: net_survival_against(c, disease_free_share=0.9636) for c in COMPARATORS}
    return {
        "results": {n: {c: (r["net_survival_median"], r["passes"]) for c, r in v.items()}
                    for n, v in rows.items()},
        "against_nothing_almost_nothing_fails": "every constructed programme beats doing nothing, "
                                                "including twenty embolization sessions that kill "
                                                "four dogs in five. Doing nothing leaves 0.004 "
                                                "alive. So 'the treatment must not kill the "
                                                "patient', read literally as a comparison with no "
                                                "treatment, cannot bind in this disease at this "
                                                "horizon. That is the finding, not a failure of "
                                                "the gate.",
        "against_standard_of_care_it_bites": "splenectomy plus doxorubicin leaves 0.051 alive at "
                                             "540 days. A programme with real operative mortality "
                                             "and almost no tumour control falls below that and "
                                             "is REJECTED, which is exactly the case neither the "
                                             "organ budget nor a mortality cap can catch, since "
                                             "each operation passes both on its own.",
        "against_the_recorded_programme_it_bites_hardest": "this is the test a NEW component has "
                                                           "to pass: twenty embolization sessions "
                                                           "lose heavily against the programme "
                                                           "they would be added to, which is the "
                                                           "comparison that stops a per-session "
                                                           "hazard being repeated. A cap cannot "
                                                           "express it, because a cap cannot "
                                                           "distinguish a hazard paid once from "
                                                           "one paid twenty times.",
        "which_comparator_governs": "admitting a programme at all is judged against STANDARD OF "
                                    "CARE. Adding a component to the recorded programme is judged "
                                    "against THE RECORDED PROGRAMME. Against nothing is reported "
                                    "for completeness and governs no decision.",
    }


def the_two_operations_on_their_own() -> dict:
    """Wes's question applied to the procedures: do they earn their own mortality?"""
    spleen = net_survival(programme=("splenectomy for a ruptured splenic mass",),
                          disease_free_share=0.9636)
    heart = net_survival(programme=("pericardectomy with right-auricular resection",),
                         disease_free_share=0.9636)
    return {
        "splenectomy": {
            "mortality_median": spleen["treatment_mortality_median"],
            "mortality_10th_90th": spleen["treatment_mortality_10th_90th"],
            "net_survival": spleen["net_survival_median"],
            "passes": spleen["passes"],
            "reading": "it kills about 1 dog in 8 in the stratum this dog belongs to -- NOT the "
                       "1 in 13 the cohort average gives, and not the 1 in 136 of the "
                       "no-haemoabdomen series -- and every downstream agent depends on it. It "
                       "passes overwhelmingly because the alternative is a ruptured bleeding "
                       "tumour."},
        "pericardectomy": {
            "mortality_median": heart["treatment_mortality_median"],
            "mortality_10th_90th": heart["treatment_mortality_10th_90th"],
            "net_survival": heart["net_survival"] if "net_survival" in heart
            else heart["net_survival_median"],
            "passes": heart["passes"],
            "reading": "about 1 dog in 7 on the Beta posterior, higher than the 13% the record "
                       "carried, because 3 of 23 with a +1/+1 posterior is 0.16 and not 0.13. It "
                       "still passes, and the comparison that matters is not against no surgery "
                       "in a well dog but against recurrent tamponade, which is itself fatal. "
                       "Charged once, not per session."},
        "the_general_point": "both operations survive the test, and they survive it for a reason "
                            "a cap cannot express: their comparator is death from the thing they "
                            "treat. A cap asks whether 16% is too much in the abstract. Net "
                            "survival asks what the 84% buys.",
    }


WHAT_CHANGED = {
    "the_cap_is_withdrawn": "MORTALITY_CAP = 0.05 in hsa_delivery is superseded as a gate. It is "
                            "kept only where it was ever used, bounding the number of "
                            "chemoembolization sessions, and it is no longer the line's "
                            "mortality test.",
    "the_0_0933_bound_is_superseded": "it was one cohort-average figure applied to every draw and "
                                      "it excluded the two agents carrying the corner. Replaced "
                                      "by seven per-agent distributions, each with its own "
                                      "denominator and its own statement of how the published "
                                      "cohort differs from this dog.",
    "the_two_unexposed_agents_now_carry_a_number": "they were 'recorded as unknown'. Under the "
                                                   "standing rule that an unmeasured rate gets a "
                                                   "derived anchor and never a flat sweep, they "
                                                   "now carry Beta posteriors on a class anchor, "
                                                   "labelled class assumptions.",
    "what_the_gate_does_not_do": "it does not replace the per-organ toxicity budget. A dog can be "
                                 "left alive and badly harmed, which is what the 0.33 limit is "
                                 "for. The two gates are both live and neither subsumes the "
                                 "other.",
}
