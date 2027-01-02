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

from .hsa_horizon import UNTREATED_MEDIAN_SURVIVAL_DAYS

# -------------------------------------------------------------------------------------------------
# WHICH SHARE THE GATE CONSUMES. Found 2026-12-31 by running the lymph node line's horizon check on
# this line's own gate, and it is a worse fault than theirs.
#
# This gate's `disease_free_share` is a share of DOGS: the fraction of treated animals whose tumour
# the programme cleared. It shipped defaulted to 0.9636, which is NOT that quantity. 0.9636 is the
# CORNER CLOSURE SHARE -- the fraction of the INPUT SPACE in which the routes close once the closing
# agent's kill prior is re-centred (hsa_flag_consumers: "honouring the flag costs under THREE POINTS
# of closure, 0.9929 -> 0.9636"). It is a statement about OUR UNCERTAINTY, not about dogs.
#
# This line had already named that conflation and withdrawn a blended figure for it. It was live in
# the gate the whole time, as a DEFAULT ARGUMENT in nine places, which is why no value-comparing
# check saw it: nothing was inconsistent, the wrong quantity was simply the default.
#
# The right figure is hsa_horizon.STORED's share_of_dogs_that_clear_at_central_beliefs. The
# confidence in the inputs (0.676) is reported BESIDE it and never multiplied with it; that product
# is the withdrawn blend.
# -------------------------------------------------------------------------------------------------

SHARE_OF_DOGS_THAT_CLEAR = 0.880            # hsa_horizon.STORED, at central beliefs
CONFIDENCE_IN_THE_INPUTS = 0.676            # reported beside it, NEVER multiplied with it
CLEARED_SHARE_BY_GROWTH_TERCILE = {"slowest": 0.543, "middle": 0.671, "fastest": 0.728}
CORNER_CLOSURE_SHARE_DO_NOT_USE_AS_A_SHARE_OF_DOGS = 0.9636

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
    # ADDED 2027-01-01 so that hsa_verdict can READ the strata it reports from this ledger instead
    # of carrying them as constants in a module nothing called. episodes 0: the default programme
    # (ruptured, resected) is unchanged, and a stratum programme names them explicitly.
    {"agent": "elective removal of an unruptured spleen",
     "kind": "course", "episodes": 0,
     "deaths": 1, "n": 136,
     "citation": "McGaffey 2022, JAVMA 260(11):1309-1315, PMID 35482563, "
                 "10.2460/javma.21.12.0536: 136 dogs without haemoabdomen, 1 death.",
     "cohort_gap": "laparoscopic-assisted, selected for no bleed; it is the early-detected "
                   "stratum the user assumes, and the wrong cohort for a ruptured dog."},
    {"agent": "pericardial decompression without thoracotomy (day 0)",
     "kind": "course", "episodes": 0,
     "deaths": 0, "n": 21,
     "citation": "class pooling of two canine series, 15 + 6 dogs, no deaths; see "
                 "DECOMPRESSION_CLASS below.",
     "cohort_gap": "a pooling, labelled as one. Enters through a Beta posterior at about 3%, "
                   "not at zero."},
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
    # ADDED 2026-12-31. This mechanism is a CREDITED CLOSER of route 16 at mineralised bone and
    # had no row here at all, so its harm was zero because it was in neither the programme list
    # nor the exclusion list. Entered per SESSION with zero episodes, like the other conditional
    # procedure, so the default programme figure does not move; the conditional charge is computed
    # in hsa_double_charge.radiation_anaesthetic_charge().
    {"agent": "palliative bone radiotherapy (conditional, NOT in the programme)",
     "kind": "session", "episodes": 0,
     "deaths": None, "n": 0,
     "class_anchor": (13, 1000),
     "conditional_on": "the 0.66% of dogs who develop a skeletal deposit (hsa_bone_coupling)",
     "citation": "no death is attributed to palliative bone irradiation itself; the per-session "
                 "hazard is the ANAESTHETIC one, since a canine course is anaesthetised once per "
                 "fraction, and the dog has a bone deposit so the sick-dog rate of 1.33% applies "
                 "rather than the healthy-dog 0.05%. Fraction count 1-3 from the canine protocols "
                 "(Nolan 2020, PMID 32048435, doi 10.1111/vco.12576: 14-20 Gy in 1-2 consecutive "
                 "daily fractions, or stereotactic 25 Gy in one or 36 Gy in three).",
     "cohort_gap": "the rate is the general canine sick-dog anaesthetic risk, not a figure from "
                   "irradiated dogs with this tumour. CLASS ASSUMPTION."},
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
    # ADDED 2026-12-31, from the unpriced-harm COUNT over the whole catalogue rather than over the
    # route closers alone. Craniotomy with resection of a solitary intracranial deposit sits in
    # hsa_agent_tiers.PROGRAM_AGENTS as an exists-today agent and had NO harm entry of any kind --
    # the second procedure on this line to be credited without being charged, after palliative bone
    # radiotherapy earlier tonight. Both were missed the same way: they are in neither the drug
    # programme list nor the exclusion list.
    {"agent": "craniotomy with resection of a solitary intracranial deposit "
              "(conditional, NOT in the programme)",
     "kind": "session", "episodes": 0,
     "deaths": None, "n": 0,
     "class_anchor": (16, 125),
     "conditional_on": "an operable solitary intracranial deposit, which is a minority of the "
                       "minority with brain disease. Episodes 0 in the recommended programme.",
     "citation": "Parker 2022, PMID 35170074, 10.1111/jvim.16391: 88 dogs, 125 intracranial "
                 "surgeries for rostrotentorial brain tumours; early postoperative seizures after "
                 "16 of 125 procedures (12.8%, 95% CI 7-19%), and the affected dogs were LESS "
                 "LIKELY TO SURVIVE TO DISCHARGE (p = 0.01). The 16 of 125 is charged as the "
                 "grade-3-plus neurologic event rate per procedure; the mortality is reported in "
                 "that paper only as a direction, so no death rate is taken from it. CLASS "
                 "ASSUMPTION for the death term, measurement for the event term.",
     "cohort_gap": "rostrotentorial brain tumours of mixed type rather than a secondary deposit of "
                   "this tumour. Rule 15 direction: a metastatic deposit in a dog already carrying "
                   "disseminated disease is the harder case, so 16 of 125 is a FLOOR."},
)


def _rate_draws(risk: dict, rng: np.random.Generator, n: int) -> np.ndarray:
    """A DISTRIBUTION per risk, not a point, conditioned on what varies."""
    if risk["agent"].startswith("splenectomy"):
        # the stratum the dog is actually in, not the cohort average
        phi = rng.uniform(0.60, 0.95, n)
        return 42.0 * phi / 240.0
    # `not risk["n"]` rather than `== 0`: a class-anchor row written with n: None instead of
    # n: 0 fell through this guard into the beta call below and raised. LATENT, found 2026-12-31
    # by a test written for another purpose -- the craniotomy row added hours earlier that night
    # is conditional, so treatment_mortality filters it out before this function sees it. Third
    # instance of that shape tonight. The row is corrected too; the guard is hardened so the next
    # one cannot do it.
    if not risk["n"]:
        a, b = risk["class_anchor"]
        return rng.beta(a + 1, b - a + 1, n)
    return rng.beta(risk["deaths"] + 1, risk["n"] - risk["deaths"] + 1, n)


def _known_or_raise(programme, episodes) -> None:
    """A name that matches no mortality row must RAISE (2027-01-01). It used to be dropped
    silently, which charged a mis-spelled procedure nothing."""
    names = {r["agent"] for r in DEATH_RISKS}
    unknown = (set(programme or ()) | set(episodes or {})) - names
    if unknown:
        raise KeyError(f"no mortality row for: {sorted(unknown)}")


def treatment_mortality(programme: tuple[str, ...] | None = None,
                        episodes: dict | None = None,
                        n: int = 200_000, seed: int = 19) -> dict:
    """P(a treatment kills the dog), as a distribution over the programme's own components."""
    rng = np.random.default_rng(seed)
    episodes = episodes or {}
    _known_or_raise(programme, episodes)
    live = [r for r in DEATH_RISKS
            if (programme is None and r["episodes"] > 0) or
               (programme is not None and r["agent"] in programme)]
    survive = np.ones(n)
    per_agent = {}
    for r in live:
        k = episodes.get(r["agent"], max(r["episodes"], 1))
        # ADDED 2026-12-31, relayed from the mast cell line, where a whole-course death rate
        # compounded over its own cycles turned 3.9% into 22.4% and failed every programme. The
        # 'kind' field was already in this table and nothing read it, so an episode override would
        # compound a per-COURSE rate silently. A per-session rate may be repeated; a whole-course
        # rate may not. See hsa_double_charge.THE_COMPOUNDING_GUARD.
        if k > 1 and r["kind"] == "course":
            raise ValueError(
                f"{r['agent']!r} carries a WHOLE-COURSE rate; repeating it {k} times would "
                "compound a rate that already covers the course. Only a 'session' row may be "
                "repeated.")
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
    median = rng.uniform(*UNTREATED_MEDIAN_SURVIVAL_DAYS, n)
    return 0.5 ** (horizon / median)


def net_survival(programme: tuple[str, ...] | None = None,
                 episodes: dict | None = None,
                 disease_free_share: float | None = None,
                 horizon: float | None = None,
                 n: int = 200_000, seed: int = 19) -> dict:
    """Alive under the programme against alive under no treatment. THE GATE.

    `disease_free_share` is the share of the space in which the programme controls the tumour --
    by default SHARE_OF_DOGS_THAT_CLEAR; see the note at the top of this module for why the
    re-centred corner figure 0.9636 that shipped here was the wrong KIND of share.

    A dog alive at the horizon is one the programme did
    not kill AND whose tumour the programme held.
    """
    # READ INSIDE THE BODY, not taken as a default: this is the quantity
    # the_gate_bites() rigs, and a default is frozen at definition time, so a
    # rig-and-re-run that flips the module constant and calls this bare would
    # have passed vacuously. Demonstrated on 2027-01-01, then repaired.
    if disease_free_share is None:
        disease_free_share = SHARE_OF_DOGS_THAT_CLEAR
    if horizon is None:
        horizon = HORIZON_DAYS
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
    "standard_of_care": "splenectomy plus doxorubicin, median SURVIVAL 150-200 days "
                        "(STANDARD_OF_CARE_MEDIAN_DAYS). Share alive at 540 days 0.5^(540/175) = "
                        "0.119, against the 0.051 the disease-free interval of 126 days gave. The "
                        "126-day figure ends at RELAPSE and is the weaker comparator.",
    "the_recorded_programme": "this line's own programme, so that ADDING a component has to earn "
                              "its own mortality rather than merely beat doing nothing.",
}


def _comparator_alive(which: str, horizon: float, rng, n: int) -> np.ndarray:
    if which == "nothing":
        return _baseline_alive(horizon, rng, n)
    if which == "standard_of_care":
        # FIXED 2026-12-31. This read `rng.uniform(110.0, 140.0)` -- the DISEASE-FREE INTERVAL of
        # 126 days -- for hours after STANDARD_OF_CARE_CHOICE below recorded that the correction to
        # median SURVIVAL of 150-200 days had been made. The correction landed in
        # `_comparator_curve`, which the early-curve analysis calls, and NOT here, which is what
        # `net_survival_against` calls. TWO COMPARATOR PATHS, ONE CORRECTED. So the gate ran against
        # the weak comparator while the record said otherwise, and it is load-bearing in the
        # FAVOURABLE direction: a shorter comparator median makes this programme look better.
        # Found by the relayed survival-versus-relapse check, which is exactly the fault this was.
        median = rng.uniform(*STANDARD_OF_CARE_MEDIAN_DAYS, n)
        return 0.5 ** (horizon / median)
    if which == "the_recorded_programme":
        tox = treatment_mortality(None, None, n=n, seed=71)
        return (1.0 - tox["draws"]) * SHARE_OF_DOGS_THAT_CLEAR
    raise ValueError(which)


def net_survival_against(which: str, programme=None, episodes=None,
                         disease_free_share: float | None = None,
                         horizon: float | None = None,
                         n: int = 200_000, seed: int = 19) -> dict:
    """The gate, against a named comparator rather than against nothing."""
    # READ INSIDE THE BODY, not taken as a default: this is the quantity
    # the_gate_bites() rigs, and a default is frozen at definition time, so a
    # rig-and-re-run that flips the module constant and calls this bare would
    # have passed vacuously. Demonstrated on 2027-01-01, then repaired.
    if disease_free_share is None:
        disease_free_share = SHARE_OF_DOGS_THAT_CLEAR
    if horizon is None:
        horizon = HORIZON_DAYS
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
        disease_free_share=SHARE_OF_DOGS_THAT_CLEAR),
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
        c: net_survival_against(c, disease_free_share=SHARE_OF_DOGS_THAT_CLEAR) for c in COMPARATORS}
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
                          disease_free_share=SHARE_OF_DOGS_THAT_CLEAR)
    heart = net_survival(programme=("pericardectomy with right-auricular resection",),
                         disease_free_share=SHARE_OF_DOGS_THAT_CLEAR)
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


# =============================================================================================
# THE PATIENT MODEL: otherwise healthy (Wes, 2026-12-31).
# =============================================================================================
#
# "I think a lot of those statistics are due to patient already being in poor health going in
# right? I think we can assume otherwise healthy."
#
# The mechanism is real: a dog that is old, in heart or kidney failure, or in poor condition for
# reasons unrelated to the tumour dies around surgery more often, and the published series are
# full of such dogs. But this assumption moves every mortality in the flattering direction, so it
# is DERIVED here rather than applied as a discount, and the derivation turns out to bound how
# much it can move -- which is very little.
#
# THE LINE THAT MATTERS: strip the excess attributable to UNRELATED ill health. Keep everything
# the tumour itself causes. For this disease the abdominal bleeding STAYS, because bleeding is
# how the case presents and it is the tumour, not a comorbidity. "Otherwise healthy" must not be
# used to delete the haemoabdomen and then reach for the series of dogs without one, which this
# module has already shown is the wrong dog.

THE_PUBLISHED_STRATIFICATION = {
    "citation": "Brodbelt 2008, Vet Anaesth Analg 35(5):365-73, PMID 18466167, "
                "10.1111/j.1467-2995.2008.00397.x -- the Confidential Enquiry into Perioperative "
                "Small Animal Fatalities, a prospective cohort of 98,036 dogs across 117 UK "
                "practices.",
    "the_stratification": "anaesthetic and sedation-related death within 48 hours, reported "
                          "SEPARATELY for healthy and sick dogs: 0.05% in ASA 1-2 (1 in 1,849, "
                          "95% CI 0.04-0.07) against 1.33% in ASA 3-5 (1 in 75, 95% CI "
                          "1.07-1.60), with 0.17% overall.",
    "why_this_is_the_right_instrument": "it is exactly the quantity Wes is pointing at -- death "
                                        "attributable to the patient's fitness for anaesthesia "
                                        "rather than to the disease -- measured in dogs, "
                                        "prospectively, at a denominator nothing on this line "
                                        "comes close to, and already split by health status so no "
                                        "blanket factor of ours is needed for the split.",
    "the_ratio_it_licenses": "healthy / sick = 0.05 / 1.33 = 0.0376. A healthy dog's "
                             "anaesthesia-attributable risk is about a twenty-sixth of a sick "
                             "dog's.",
    "the_crucial_limit_on_it": "the paper's own definition is 'death where surgical or "
                               "pre-existing medical causes did not SOLELY cause death'. So this "
                               "is the ANAESTHESIA-ATTRIBUTABLE component, not the whole "
                               "perioperative mortality of a splenectomy for a bleeding tumour. "
                               "Haemorrhage, tamponade and intraoperative fibrillation are "
                               "surgical and disease causes; the healthy assumption does not "
                               "touch them.",
    "what_is_NOT_published": "no series splits a splenectomy's deaths into an "
                             "anaesthesia-attributable part and a disease part. That split is "
                             "OURS, and it is carried as a prior with a sweep, never as a point.",
}

# The share of each surgical death rate that is anaesthesia-attributable rather than caused by
# the bleed or the procedure. Not published anywhere; swept, and the sweep is bounded ABOVE by
# the sick-dog rate itself, because the anaesthesia-attributable part of any canine procedure
# cannot exceed 1.33% in absolute terms.
ANAESTHETIC_SHARE_PRIOR = (0.0, 1.0)
SICK_DOG_ANAESTHETIC_RISK = 0.0133
HEALTHY_DOG_ANAESTHETIC_RISK = 0.0005

ADJUSTABLE = {
    "splenectomy for a ruptured splenic mass": "the dog presents in shock from a bleeding "
                                               "tumour, so it IS ASA 3-4 -- but because of the "
                                               "tumour. Only the part of its mortality driven by "
                                               "unrelated ill health may be stripped.",
    "pericardectomy with right-auricular resection": "same, with tamponade in place of "
                                                     "haemoabdomen.",
}


def otherwise_healthy(rate: float, n: int = 200_000, seed: int = 23) -> dict:
    """Strip the unrelated-ill-health excess from a surgical death rate, and bound the strip."""
    rng = np.random.default_rng(seed)
    share = rng.uniform(*ANAESTHETIC_SHARE_PRIOR, n)
    # the anaesthesia-attributable part of this rate, capped by the measured sick-dog risk
    anaes = np.minimum(share * rate, SICK_DOG_ANAESTHETIC_RISK)
    adjusted = rate - anaes + anaes * (HEALTHY_DOG_ANAESTHETIC_RISK / SICK_DOG_ANAESTHETIC_RISK)
    return {"unadjusted": round(rate, 4),
            "median": round(float(np.median(adjusted)), 4),
            "most_it_can_move": round(float(rate - adjusted.min()), 4),
            "draws": adjusted}


def mortality_under_the_patient_model(n: int = 200_000, seed: int = 29) -> dict:
    """The whole-course figure before and after the otherwise-healthy assumption."""
    rng = np.random.default_rng(seed)
    survive_raw = np.ones(n)
    survive_adj = np.ones(n)
    moved = {}
    for r in DEATH_RISKS:
        if r["episodes"] <= 0:
            continue
        p = _rate_draws(r, rng, n)
        survive_raw *= 1.0 - p
        if r["agent"] in ADJUSTABLE:
            share = rng.uniform(*ANAESTHETIC_SHARE_PRIOR, n)
            anaes = np.minimum(share * p, SICK_DOG_ANAESTHETIC_RISK)
            q = p - anaes * (1.0 - HEALTHY_DOG_ANAESTHETIC_RISK / SICK_DOG_ANAESTHETIC_RISK)
            moved[r["agent"]] = {
                "before": round(float(np.median(p)), 4),
                "after": round(float(np.median(q)), 4),
                # the adjustment at the FULL anaesthetic share, which is its ceiling. Comparing
                # a median against a draw-set minimum would overstate it.
                "most_it_could_move": round(float(np.median(
                    np.minimum(p, SICK_DOG_ANAESTHETIC_RISK)
                    * (1.0 - HEALTHY_DOG_ANAESTHETIC_RISK / SICK_DOG_ANAESTHETIC_RISK))), 4),
                "rests_on": "the published ASA stratification for the SPLIT BY HEALTH, and on an "
                            "assumption of ours for WHAT SHARE of this operation's deaths is "
                            "anaesthesia-attributable at all (swept 0 to 1, capped at the "
                            "measured sick-dog risk).",
            }
        else:
            q = p
            moved[r["agent"]] = {
                "before": round(float(np.median(p)), 4), "after": round(float(np.median(p)), 4),
                "most_it_could_move": 0.0,
                "rests_on": "nothing moves. A Beta posterior on 0 of 23 or 0 of 16 is a statement "
                            "about cohort size, not about the dog's health, and the two class "
                            "anchors are human trials with no canine health model attached. The "
                            "patient model cannot touch any of them.",
            }
        survive_adj *= 1.0 - q
    raw, adj = 1.0 - survive_raw, 1.0 - survive_adj
    return {
        "whole_course_before": round(float(np.median(raw)), 4),
        "whole_course_after": round(float(np.median(adj)), 4),
        "difference": round(float(np.median(raw) - np.median(adj)), 4),
        "per_agent": moved,
        "which_entries_moved": [a for a, v in moved.items() if v["most_it_could_move"] > 0],
        "why_it_moves_so_little": (
            "the measured ceiling does the work. Anaesthesia-attributable death in a SICK dog is "
            "1.33% in 98,036 dogs. The splenectomy this programme needs kills about 13.6%. So at "
            "most about a tenth of that rate is anaesthesia-attributable in the first place, and "
            "the healthy assumption removes 96% of that tenth. Everything else -- the "
            "haemorrhage, the transfusion requirement, the tamponade, the fibrillation -- is the "
            "tumour and the operation, and stays. 'Otherwise healthy' is a real correction worth "
            "about one percentage point on the whole course, not the large discount it looks "
            "like."),
        "what_rests_on_our_assumption_and_not_on_a_paper": (
            "the split by HEALTH is published, in dogs, at a denominator nothing else here "
            "approaches. The split between anaesthesia-attributable and disease-caused death "
            "WITHIN a splenectomy for a bleeding tumour is published nowhere, so it is swept 0 to "
            "1 and capped by the measured sick-dog risk. The figures above are therefore "
            "DERIVED-WITH-A-SWEPT-SPLIT, and the sweep is why the adjustment is reported as a "
            "range rather than a new point estimate."),
        "what_was_deliberately_NOT_done": (
            "the haemoabdomen was not deleted. 'Otherwise healthy' describes the dog's unrelated "
            "health, not its tumour, so it cannot move the case into the 136-dog laparoscopic "
            "series of dogs WITHOUT abdominal bleeding, whose 0.7% this module already records "
            "as a floor from the wrong cohort. If the standing early-detection assumption means "
            "the spleen comes out BEFORE it ruptures, that is a different case with a different "
            "rate, and it is a question for Wes rather than something to assume here."),
    }


def net_survival_both_ways(n: int = 200_000, seed: int = 29) -> dict:
    """The gate re-run with and without the patient model, against both real comparators."""
    m = mortality_under_the_patient_model(n=n, seed=seed)
    rng = np.random.default_rng(seed + 1)
    out = {}
    for label, tox in (("unadjusted", m["whole_course_before"]),
                       ("otherwise_healthy", m["whole_course_after"])):
        row = {}
        for comparator in ("nothing", "standard_of_care"):
            alive = (1.0 - tox) * SHARE_OF_DOGS_THAT_CLEAR
            base = _comparator_alive(comparator, HORIZON_DAYS, rng, n)
            net = alive - base
            row[comparator] = {"net_survival_median": round(float(np.median(net)), 4),
                               "passes": bool((net > 0).mean() > 0.95)}
        row["treatment_mortality"] = tox
        out[label] = row
    # checked, not asserted: the constructed failures must still fail under the patient model
    still_fail = {}
    for name, kw in FAILING_PROGRAMMES.items():
        still_fail[name] = {c: net_survival_against(c, **kw)["passes"]
                            for c in ("standard_of_care", "the_recorded_programme")}
    out["constructed_failures_still_fail"] = still_fail
    out["reading"] = ("the patient model changes the mortality by about two points and changes no "
                      "verdict. Both readings pass against both comparators, and the two "
                      "constructed failures still fail under either, because what rejects them is "
                      "a per-session hazard compounding and an absence of tumour control, neither "
                      "of which is a property of the dog's health. That last point is checked "
                      "above rather than asserted; note that the patient model makes the failing "
                      "programmes slightly LESS bad too, and they fail anyway.")
    return out


# =============================================================================================
# GATE ON THE WHOLE CURVE, NOT AN ENDPOINT (2026-12-31, from the lymph node line).
# =============================================================================================
#
# Its deliberately-failing test programme fails at four of five time points and passes at ten
# years: a dog killed during induction is not redeemed by a better ten-year number. That applies
# here with force, because this line's path is CLEAR AND STOP -- the mortality is front-loaded
# into two operations and an induction block, and the benefit is not.
#
# Scoring the curve immediately exposed a second error, which has nothing to do with timing:
# EVERY ARM CONTAINS THE SPLENECTOMY. "No treatment" in this disease means splenectomy alone, the
# 48-86 day figure, and standard of care means splenectomy plus doxorubicin. Charging the
# operation only to our own programme was wrong, and it was wrong in the direction that flatters
# nothing -- it made the programme look worse than it is at early times and made no difference at
# 540 days, which is why an endpoint-only gate never showed it.

SHARED_WITH_EVERY_ARM = ("splenectomy for a ruptured splenic mass",)

# When each death risk is paid, as a day on the course. The operations are day 0; the induction
# block is the first eight weeks; the two long agents are spread over their dosing windows.
WHEN_PAID = {
    "splenectomy for a ruptured splenic mass": (0.0, 2.0),
    "pericardectomy with right-auricular resection": (0.0, 2.0),
    "targeted toxin, one cycle": (14.0, 28.0),
    "macrophage activator": (28.0, 532.0),
    "epigenetic inhibitor": (56.0, 540.0),
    "radioligand": (56.0, 421.0),
    "chemoembolization (salvage only, NOT in the programme)": (0.0, 56.0),
}

CURVE_POINTS = (30.0, 90.0, 180.0, 365.0, 540.0, 1095.0, 3650.0)


def _mortality_paid_by(t: float, programme=None, episodes=None, n: int = 100_000,
                       seed: int = 31, net_out_shared: bool = True) -> np.ndarray:
    """The share of each component's death risk already paid by day t, linearly over its window."""
    rng = np.random.default_rng(seed)
    episodes = episodes or {}
    _known_or_raise(programme, episodes)
    live = [r for r in DEATH_RISKS
            if (programme is None and r["episodes"] > 0) or
               (programme is not None and r["agent"] in programme)]
    survive = np.ones(n)
    for r in live:
        if net_out_shared and r["agent"] in SHARED_WITH_EVERY_ARM:
            continue
        start, end = WHEN_PAID[r["agent"]]
        frac = 0.0 if t <= start else min(1.0, (t - start) / max(end - start, 1e-9))
        if frac == 0.0:
            continue
        k = episodes.get(r["agent"], max(r["episodes"], 1))
        p = _rate_draws(r, rng, n)
        survive *= (1.0 - p) ** (k * frac)
    return 1.0 - survive


# The strongest honest version of standard care, not the weakest. The record's standard-of-care
# range is 120-180 days of median survival with a doxorubicin-based protocol after splenectomy;
# the 126-day figure is a DISEASE-FREE interval, which is a shorter event than survival and would
# make conventional treatment look worse and this line's gate easier to pass. The comparator is
# therefore built on the TOP of the survival range.
STANDARD_OF_CARE_MEDIAN_DAYS = (150.0, 200.0)

STANDARD_OF_CARE_CHOICE = {
    "what_was_used_before": "a disease-free interval of 126 days, swept 110-140.",
    "why_that_was_the_weak_version": "a disease-free interval ends at RELAPSE and survival ends at "
                                     "DEATH, so using the former as a survival comparator "
                                     "understates conventional treatment and makes this line's "
                                     "gate easier to pass. It is the same category error as "
                                     "summing a relapse with a death.",
    "what_is_used_now": "median SURVIVAL of 150-200 days, the top of the record's own "
                        "standard-of-care range for a doxorubicin-based protocol after "
                        "splenectomy in stage I-II disease.",
    "the_effect": "it raises the bar this programme has to clear, and the programme still clears "
                  "it. Choosing the weaker comparator would have raised the net figure by about "
                  "two points and bought nothing.",
}


#: THE SHAPE OF EVERY COMPARATOR CURVE ON THIS LINE, AND IT IS A PREMISE RATHER THAN A QUANTITY.
#: Both comparator arms are 0.5**(t/median), i.e. an EXPONENTIAL pinned to a published median. That
#: is one quantity read at every horizon, so this line's comparator is NOT spliced across studies --
#: but being unspliced is bought by assuming a shape, and no sweep over stored numbers finds an
#: assumed shape. Relayed in 2027-01-02 from another line that reached the same point independently.
#: A published interval is a confidence interval on the MEDIAN and bounds nothing about individual
#: survival, so nothing in the sources constrains k. Swept as a Weibull pinned to the same median:
#: k = 1 IS the exponential exactly, k > 1 is heavier early and thinner late, k < 1 the reverse.
COMPARATOR_CURVE_SHAPE_PRIOR = (0.5, 3.0)

#: THE EXPOSURE IS ASYMMETRIC AND THE ASYMMETRY IS ARITHMETIC ON A STORED CONSTANT. The comparator
#: carries the shape on ALL of itself; this programme carries it only on its NON-cleared fraction,
#: 1 - SHARE_OF_DOGS_THAT_CLEAR = 0.120. So the arms are not exposed to the premise together, by a
#: factor of 1/0.120 = 8.33, and a monotone sweep over k would read as reassurance while actually
#: being a property of that asymmetry. Stated beside the sweep, never instead of it.
SHAPE_EXPOSURE_ASYMMETRY = "comparator 1.000 of itself against the programme's 1 - 0.880 = 0.120"


def _survival_from_median(t: float, median, k) -> np.ndarray:
    """Share alive at day t for a Weibull pinned to `median`, shape k. k = 1 is the exponential."""
    lam = median / (np.log(2.0) ** (1.0 / k))
    return np.exp(-((t / lam) ** k))


def _comparator_curve(which: str, t: float, rng, n: int, shape=1.0) -> np.ndarray:
    """Share alive at day t under the comparator, with the shared splenectomy netted out.

    `shape` is the Weibull k of COMPARATOR_CURVE_SHAPE_PRIOR; its default 1.0 reproduces the
    exponential exactly, so no stored figure moves unless a caller sweeps it.
    """
    if which == "nothing":
        median = rng.uniform(*UNTREATED_MEDIAN_SURVIVAL_DAYS, n)
        return _survival_from_median(t, median, shape)
    if which == "standard_of_care":
        median = rng.uniform(*STANDARD_OF_CARE_MEDIAN_DAYS, n)
        # standard care also pays a doxorubicin course; its own treatment mortality in this
        # disease is not separately reported, so it is left at zero, which FAVOURS the comparator
        return _survival_from_median(t, median, shape)
    raise ValueError(which)


def survival_curve(programme=None, episodes=None, disease_free_share: float | None = None,
                   n: int = 100_000, seed: int = 31, shape=1.0) -> dict:
    """Net survival at every point on the curve, against both comparators.

    The programme is a clear-and-stop path, so a dog that survives it and whose tumour it held is
    alive thereafter; a dog it fails is on the untreated curve from the point of failure. Modelled
    simply: alive(t) = (1 - mortality paid by t) * (held + (1 - held) * untreated(t)).
    """
    # READ INSIDE THE BODY, not taken as a default: this is the quantity
    # the_gate_bites() rigs, and a default is frozen at definition time, so a
    # rig-and-re-run that flips the module constant and calls this bare would
    # have passed vacuously. Demonstrated on 2027-01-01, then repaired.
    if disease_free_share is None:
        disease_free_share = SHARE_OF_DOGS_THAT_CLEAR
    rng = np.random.default_rng(seed)
    rows = {}
    for t in CURVE_POINTS:
        paid = _mortality_paid_by(t, programme, episodes, n=n, seed=seed)
        # THE SAME SHAPE IS APPLIED TO BOTH ARMS, so a sweep exposes them together as far as they
        # are exposable. They are NOT equally exposed and the residue is SHAPE_EXPOSURE_ASYMMETRY:
        # this term reaches only the 1 - disease_free_share fraction, the comparator reaches all.
        untreated = _survival_from_median(t, rng.uniform(*UNTREATED_MEDIAN_SURVIVAL_DAYS, n), shape)
        alive = (1.0 - paid) * (disease_free_share + (1.0 - disease_free_share) * untreated)
        row = {"treatment_mortality_paid_by_then": round(float(np.median(paid)), 4),
               "alive_under_the_programme": round(float(np.median(alive)), 4)}
        for c in ("nothing", "standard_of_care"):
            base = _comparator_curve(c, t, rng, n, shape)
            net = alive - base
            row[c] = {"net": round(float(np.median(net)), 4),
                      "passes": bool((net > 0).mean() > 0.95)}
        rows[int(t)] = row
    failed = [t for t, r in rows.items()
              if not (r["nothing"]["passes"] and r["standard_of_care"]["passes"])]
    return {
        "points": rows,
        "time_points_where_it_fails_either_comparator": failed,
        "passes_the_whole_curve": failed == [],
        "the_splenectomy_is_netted_out": "it is in every arm, including no treatment, so charging "
                                         "it to this programme alone was wrong. Netted out of "
                                         "both sides here; it is still charged in full in "
                                         "treatment_mortality(), which answers the different "
                                         "question of what the whole course costs.",
    }


WHAT_THE_CURVE_FOUND = {
    "the_headline": "THE PROGRAMME FAILS THE EARLY CURVE. At 30 days it is 8 points BEHIND "
                    "standard of care and behind doing nothing on the chance-constrained test; at "
                    "90 days it is still behind standard of care. It passes from 180 days "
                    "onwards, and at 540 days -- the only point the gate used to be scored at -- "
                    "it is ahead by 0.59. An endpoint gate could not see this.",
    "why": "the path is CLEAR AND STOP, so its cost is front-loaded into two operations and an "
           "induction block while its benefit accrues over eighteen months. A dog killed in the "
           "first month is not redeemed by a better ten-year number.",
    "the_curve": {30: -0.0808, 90: 0.0889, 180: 0.2758, 365: 0.4956, 540: 0.5909, 1095: 0.6955,
                  3650: 0.7091},
    "which_charge_does_it": "the heart operation. It is 0.151 paid on day 0, against 0.0289 of "
                            "everything else paid by day 30. For a dog WITHOUT pericardial "
                            "involvement the programme is +0.073 at 30 days and passes every "
                            "later point, failing only the 95% requirement at 30 days with a "
                            "positive median.",
    "so_the_finding_is_stratified": "two different answers for two different dogs. Without "
                                    "pericardial involvement the early deficit is noise. WITH it, "
                                    "the first three months are a real deficit against "
                                    "conventional care.",
    "the_likely_resolution_and_why_it_is_NOT_applied_here": (
        "the comparator is probably the wrong dog for that stratum. A dog in recurrent tamponade "
        "does not have the doxorubicin survival curve on standard care -- it dies of tamponade, "
        "which standard care does not treat. Building the right comparator for the "
        "heart-involvement stratum is owed work, and until it exists this line reports the "
        "stratum as FAILING THE EARLY CURVE rather than assuming the fix. Choosing the "
        "comparator that makes the gate pass is the move this whole evening has been about not "
        "making."),
    "what_does_not_change": "no route, cell or condition. The 540-day and ten-year figures stand "
                           "exactly as recorded. What changes is that the gate is now scored at "
                           "seven points and two of them fail.",
}


# =============================================================================================
# CATEGORY AUDIT. Are the things being summed the same kind of event?
# =============================================================================================
#
# From the lymph node line, which found a human eye-damage PREVALENCE from years of dosing for an
# unrelated disease being added to surgical mortality -- neither a death nor a dog. Audited here
# for that shape rather than for wrong magnitudes.

CATEGORY_AUDIT = (
    {"entry": "every entry in DEATH_RISKS", "verdict": "CONSISTENT",
     "detail": "each is a death or a failure to survive to discharge, in dogs, except the two "
               "class anchors, which are human treatment-related DEATH rates and are labelled as "
               "transferred. No non-fatal harm is summed into the mortality ledger."},
    {"entry": "splenectomy 42 of 542, pericardectomy 3 of 23", "verdict": "CONSISTENT, WITH A NOTE",
     "detail": "both are survived-to-discharge failures, which include euthanasia. Euthanasia is "
               "a decision as well as an outcome, so these are deaths-or-elected-deaths rather "
               "than biological deaths. Kept, because for a net-survival question the dog is "
               "equally not alive, but labelled so it is not read as operative killing."},
    {"entry": "radioligand class anchor 1 of 106", "verdict": "CHECKED AGAINST A NEAR MISS",
     "detail": "the same 106-patient trial supplies 7 of 106 to hsa_marrow_axis. That 7 is SEVERE "
               "HAEMATOLOGICAL TOXICITY, not death; the paper attributes no treatment death. "
               "Using 7 of 106 here would have been exactly the category error being hunted -- a "
               "harm count summed into a mortality ledger. It was not done, and the check is "
               "recorded so the two figures are not later merged."},
    {"entry": "('cyclophosphamide tablets with furosemide', 'bladder') in hsa_horizon.LOADS",
     "verdict": "CATEGORY ERROR, conservative in direction",
     "detail": "2 of 55 dogs with cystitis of ANY GRADE, counted against a budget defined on "
               "grade 3 or worse. An any-grade count is not a grade-3 count. It OVER-charges the "
               "bladder axis, so it works against the programme and changes no verdict, but it "
               "is a mismatch and is now labelled. The honest repair is a grade-3 count, which "
               "the source does not separate."},
    {"entry": "('macrophage activator', 'inflammation') in hsa_horizon.LOADS",
     "verdict": "TWO CATEGORY ERRORS, both conservative",
     "detail": "20 of 204 PEOPLE with a related grade 3-to-5 event, used as a canine inflammation "
               "load. First, it is cross-species, which the entry already says. Second, and not "
               "previously noted, GRADE 5 IS A DEATH, so a mortality is summed into an organ "
               "load -- the same kind of event sitting in two ledgers, since this agent also "
               "carries 0 of 16 in the mortality ledger. Both push the same way, against the "
               "programme. The repair is to split the grade 3-4 events from the grade 5s, which "
               "the abstract does not do."},
    {"entry": "('lomustine', 'marrow')", "verdict": "NOT A CATEGORY ERROR BUT NOT A COUNT EITHER",
     "detail": "'no count found; swept 0-0.5'. Already recorded as a flat sweep over an "
               "unmeasured rate, which the standing rule forbids. The drug is out of the routine "
               "block, so it is not load-bearing."},
)

CATEGORY_AUDIT_SUMMARY = {
    "entries_checked": 6,
    "category_errors_found": 2,
    "both_in_the_organ_load_table_not_the_mortality_ledger": True,
    "direction": "both over-charge the programme, so neither flatters anything and neither moves "
                 "a verdict. That is luck rather than design: nothing in the code checks that a "
                 "summed count is the kind of event its budget is defined on.",
    "the_structural_gap": "hsa_horizon.LOADS stores (events, dog_days, cadence, citation) and has "
                         "no field for WHAT KIND OF EVENT the count is. Until it does, an "
                         "any-grade count, a grade 3-4 count and a death can all be added to the "
                         "same axis without anything noticing. Adding that field is a small "
                         "change with a real guard attached, and it is recommended rather than "
                         "made here, because re-deriving the two affected loads would move "
                         "numbers.",
}


# =============================================================================================
# THE COMPARATOR FOR THE TAMPONADE STRATUM, built rather than asserted to be wrong.
# =============================================================================================
#
# The previous pass said the comparator was the wrong dog for the pericardial-involvement group
# and then left that group reported as failing against it. Building it exposes a sharper version
# of the error than the one that was named.

TAMPONADE_COMPARATORS = {
    "drainage_alone": {
        "median_days": (16.0, 18.0),
        "citation": "Murphy 2017, J Vet Emerg Crit Care 27(5):531-540, PMID 27669112, "
                    "10.1111/vec.12529: 67 dogs with right atrial masses and pericardial "
                    "effusion. Median survival 16 days on pericardiocentesis alone and 18 days "
                    "with Yunnan Baiyao plus aminocaproic acid, a difference the trial reports as "
                    "not significant. This is the UNTREATED-TAMPONADE CURVE, derived from the "
                    "drainage arms of a trial already in the record.",
        "what_it_is": "what happens to a dog in recurrent tamponade from this tumour when the "
                      "fluid is drained and nothing else is done.",
    },
    "surgery_without_chemotherapy": {
        "median_days": (35.0, 50.0),
        "citation": "Weisse 2005, PMID 15742699: median survival 42 days after pericardectomy "
                    "and mass resection WITHOUT adjuvant chemotherapy, against 175 with it.",
        "what_it_is": "the operation alone, which is the sac problem solved and the systemic "
                      "disease untouched.",
    },
    "the_strongest_honest_standard_of_care": {
        "median_days": (150.0, 200.0),
        "citation": "Weisse 2005: 175 days with pericardectomy, resection AND adjuvant "
                    "chemotherapy. Swept 150-200 to match the whole-disease comparator.",
        "what_it_is": "real, available care for a dog in tamponade from this tumour, and "
                      "therefore the comparator the gate must use.",
    },
}

THE_ERROR_THE_BUILT_COMPARATOR_EXPOSES = {
    "what_was_said_last_pass": "that a dog in recurrent tamponade does not get the doxorubicin "
                              "survival curve on standard care, because it dies of tamponade. "
                              "True as far as it goes.",
    "what_is_actually_wrong_and_is_worse": (
        "standard care for a dog in tamponade from this tumour IS pericardectomy plus "
        "doxorubicin, 175 days. So the comparator curve already REQUIRES the operation -- and "
        "therefore already pays its mortality. The gate charged the 0.151 to this programme's "
        "arm alone while handing the comparator a survival curve that cannot be reached without "
        "the same operation. That is exactly the splenectomy error, in the same module, one "
        "stratum over, and the previous pass walked past it while naming something milder."),
    "so_the_pericardectomy_is_shared_too": "for the pericardial-involvement stratum it joins the "
                                           "splenectomy as a charge common to every arm, and nets "
                                           "out of both sides.",
    "and_the_untreated_curve_is_the_other_bookend": "if the comparison is against doing nothing "
                                                    "for the sac, the comparator is 16-18 days "
                                                    "from the 67-dog trial, not 48-86 days from "
                                                    "the whole-disease series. A dog in tamponade "
                                                    "left alone dies three to five times sooner "
                                                    "than the untreated whole-disease curve says.",
}

SHARED_IN_THE_TAMPONADE_STRATUM = ("splenectomy for a ruptured splenic mass",
                                   "pericardectomy with right-auricular resection")


def tamponade_stratum(disease_free_share: float | None = None, n: int = 100_000,
                      seed: int = 37) -> dict:
    """The pericardial-involvement group, re-scored against comparators that apply to it.

    The previous result is kept alongside, so the change is legible rather than silent.
    """
    # READ INSIDE THE BODY, not taken as a default: this is the quantity
    # the_gate_bites() rigs, and a default is frozen at definition time, so a
    # rig-and-re-run that flips the module constant and calls this bare would
    # have passed vacuously. Demonstrated on 2027-01-01, then repaired.
    if disease_free_share is None:
        disease_free_share = SHARE_OF_DOGS_THAT_CLEAR
    rng = np.random.default_rng(seed)
    programme = tuple(r["agent"] for r in DEATH_RISKS if r["episodes"] > 0)
    rows = {}
    for t in CURVE_POINTS:
        # the operation is in every arm here, so it nets out of both sides
        paid = _mortality_paid_by(t, programme, None, n=n, seed=seed, net_out_shared=False)
        paid_net = np.copy(paid)
        shared = np.ones(n)
        for name in SHARED_IN_THE_TAMPONADE_STRATUM:
            r = [x for x in DEATH_RISKS if x["agent"] == name][0]
            start, end = WHEN_PAID[name]
            frac = 0.0 if t <= start else min(1.0, (t - start) / max(end - start, 1e-9))
            if frac:
                shared *= (1.0 - _rate_draws(r, rng, n)) ** frac
        paid_net = 1.0 - (1.0 - paid) / np.maximum(shared, 1e-12)
        untreated = 0.5 ** (t / rng.uniform(16.0, 18.0, n))
        alive = (1.0 - np.clip(paid_net, 0.0, 1.0)) * (
            disease_free_share + (1.0 - disease_free_share) * untreated)
        row = {"alive_under_the_programme": round(float(np.median(alive)), 4)}
        for name, spec in TAMPONADE_COMPARATORS.items():
            base = 0.5 ** (t / rng.uniform(*spec["median_days"], n))
            net = alive - base
            row[name] = {"net": round(float(np.median(net)), 4),
                         "passes": bool((net > 0).mean() > 0.95)}
        rows[int(t)] = row
    failed = [t for t, r in rows.items()
              if not r["the_strongest_honest_standard_of_care"]["passes"]]
    return {
        "points": rows,
        "fails_against_the_strongest_honest_standard_of_care_at": failed,
        "passes_the_whole_curve": failed == [],
        "kept_alongside_the_previous_result": {
            "previous": "scored against the whole-disease doxorubicin curve with the operation "
                        "charged to this arm only: FAILED at 30 days (-0.081) and 90 days "
                        "(+0.089 on the median but failing the 95% requirement).",
            "why_it_changed": "the operation is in the comparator's own care pathway, so it nets "
                              "out of both sides. Nothing about the dog or the agents changed.",
        },
        "the_three_bookends": {
            "drainage alone, 16-18 d": "the untreated-tamponade curve from the 67-dog trial",
            "surgery without chemotherapy, 35-50 d": "the sac solved, the systemic disease not",
            "surgery with chemotherapy, 150-200 d": "the comparator the gate uses",
        },
    }


# =============================================================================================
# THE NEAR MISS, recorded on its own so a future reader does not repeat it.
# =============================================================================================

ONE_TRIAL_SUPPLIES_TWO_DIFFERENT_EVENTS = {
    "the_trial": "Lawal 2022, Eur J Nucl Med Mol Imaging, PMID 35384462, "
                 "10.1007/s00259-022-05778-w: 106 patients given Ac-225-PSMA-617.",
    "the_two_numbers_it_supplies_to_this_line": {
        "7 of 106": "SEVERE HAEMATOLOGICAL TOXICITY. Used by hsa_marrow_axis to re-price the "
                    "radioligand's marrow load for the alpha-carrier swap. Correct there.",
        "1 of 106": "a DEATH anchor, used by hsa_net_survival.DEATH_RISKS. The paper attributes "
                    "NO treatment death, so 1 of 106 is this analysis's smallest defensible "
                    "non-zero rate and is labelled a class assumption, not a measurement.",
    },
    "the_error_that_was_available": "using 7 of 106 as the radioligand's mortality. It is from the "
                                   "right trial, the right agent, the right denominator and the "
                                   "right species for a transfer, and it is seven times larger. "
                                   "Nothing about the citation would look wrong. It is a HARM "
                                   "COUNT summed into a MORTALITY ledger, which is precisely the "
                                   "category error being hunted.",
    "why_a_future_reader_is_likely_to_make_it": "the two figures sit in different modules with the "
                                                "same PMID beside them, so a consistency check "
                                                "that notices one PMID carrying two different "
                                                "numbers will look like it has found a defect and "
                                                "will be tempted to reconcile them. THEY MUST NOT "
                                                "BE RECONCILED. One is a blood count and one is a "
                                                "death.",
    "the_general_rule": "a single source can legitimately supply several numbers of DIFFERENT "
                        "KINDS. Before merging two figures that share a citation, check that they "
                        "are the same kind of event, not merely that they come from the same "
                        "paper.",
}


# =============================================================================================
# CLOSING THE EARLY-CURVE DEFICIT IN THE PERICARDIAL STRATUM (2026-12-31).
# =============================================================================================
#
# Wes: "remember the objective is to close the routes. So if this opens one up go back to the
# drawing board and close it." So the 30-day deficit is treated as an open problem, not a
# resting place. Axes searched, as the project instructions require: ROUTE and VARIANT of the
# procedure, SEQUENCE, and a drainage-plus-systemic path. Languages: English, and Japanese via
# the technique already on file.

AXES_SEARCHED_FOR_THE_HEART_CHARGE = {
    "route and variant": "thoracoscopic pericardial window and percutaneous balloon "
                         "pericardiotomy, below; plus the Japanese patch-graft reconstruction "
                         "already on file.",
    "sequence": "defer the resection past the early curve and decompress the sac on day 0 by a "
                "lower-risk route. This is the one that works.",
    "drainage plus systemic": "covered by the same finding, since a window IS durable drainage; "
                              "repeated pericardiocentesis alone is the 16-18 day arm and is not a "
                              "path.",
    "formulation and dose": "not applicable -- the charge is a procedure, not an exposure.",
}

LOWER_RISK_ROUTES_TO_THE_SAME_COMPARTMENT = (
    {"route": "thoracoscopic pericardial window",
     "deaths": 0, "n": 15,
     "citation": "Atencia 2013, J Small Anim Pract 54(11):564-9, PMID 24106985, "
                 "10.1111/jsap.12138: 15 dogs, three-cannula technique. Complications in 4 (26%), "
                 "ONE conversion to sternotomy, median time to discharge ONE day, and no "
                 "perioperative death reported -- every death was from the illness.",
     "what_it_does": "decompresses the sac durably. It does NOT remove the mass: median survival "
                     "in the neoplastic dogs was 30 days against 635 for idiopathic effusion, "
                     "which is the measure of how little palliation alone buys.",
     "what_transfers": "its PROCEDURAL RISK and its decompression, both measured. Its 30-day "
                       "survival does NOT transfer, because that is palliation alone and the "
                       "programme supplies the tumour control."},
    {"route": "percutaneous balloon pericardiotomy",
     "deaths": 0, "n": 6,
     "citation": "Sidley 2002, J Vet Intern Med 16(5):541-6, PMID 12322703, "
                 "10.1892/0891-6640(2002)016<0541:pbpaat>2.3.co;2: 6 dogs with recurrent tamponade, "
                 "5 from heart-base tumours. NO serious complications; successful in 4 of 6; one "
                 "alive without recurrence at a year and three dead of unrelated disease without "
                 "recurrence at 5, 19 and 32 months.",
     "what_it_does": "the same decompression with no thoracotomy at all.",
     "what_transfers": "nothing better than the window, because 6 dogs gives a WORSE Beta "
                       "posterior than 15 despite the same zero deaths. Recorded as the second "
                       "member of the class, not as an improvement."},
    {"route": "right atrioventricular ePTFE patch-graft reconstruction (Japanese, on file)",
     "deaths": None, "n": 1,
     "citation": "Aoki 2019, PMID 31433222: one dog in recurrent tamponade from this tumour "
                 "survived 434 days.",
     "what_it_does": "resects and reconstructs, so it is the high-control end of the axis.",
     "what_transfers": "NOTHING NUMERICAL. One dog is an existence proof for the technique and "
                       "not a rate, so under rule 13 it cannot lower the day-zero charge. Searched "
                       "and recorded, not used."},
)

# Pooling the two non-thoracotomy decompression routes: same mechanism class, both zero deaths.
DECOMPRESSION_CLASS = {"deaths": 0, "n": 21,
                       "grade": "CLASS POOLING of two canine series of pericardial decompression "
                                "without thoracotomy (15 + 6 dogs, zero deaths in both). Labelled "
                                "a pooling, not a single measurement.",
                       "beta_posterior_median": round(1 / 23, 4)}

THE_CLOSING_SEQUENCE = {
    "what_it_is": "decompress on day 0 by thoracoscopic window or balloon pericardiotomy, run the "
                  "systemic programme, and DEFER the resection to day 90-120 for the dogs that "
                  "still need it.",
    "why_it_closes_the_early_curve": "the deficit was never about the operation being unaffordable "
                                     "over the course -- it is affordable, and it is charged once. "
                                     "It was about WHEN the charge falls. A 0.151 paid on day 0 "
                                     "against a comparator that is still 89% alive at day 30 "
                                     "cannot be recovered by day 30. Moving the same charge to day "
                                     "90-120 puts it where the comparator's own curve has already "
                                     "dropped.",
    "what_it_costs": "the sac is decompressed but the mass is still there for three months. The "
                     "systemic programme is what has to hold it, and that is exactly what the "
                     "programme is for; the 30-day median survival of window-only dogs is the "
                     "measure of what decompression alone does NOT buy.",
    "tier": "EXISTS-TODAY. Both decompression routes are published canine procedures and the "
            "resection is the operation already in the programme. Nothing here is to-build.",
}


def closing_the_early_curve(n: int = 100_000, seed: int = 41) -> dict:
    """Score the sequence that defers the day-zero charge, both arms charged explicitly.

    Here the operation is NOT netted out, because the two arms no longer share it: the comparator
    reaches 175 days via pericardectomy and pays its 0.151 on day 0, while this arm pays a
    decompression on day 0 and the resection later. Charging both sides explicitly is the fair
    comparison and is less favourable to this arm than netting would be at late times.
    """
    rng = np.random.default_rng(seed)
    disease_free_share = SHARE_OF_DOGS_THAT_CLEAR
    rows = {}
    for t in CURVE_POINTS:
        # this arm: decompression on day 0, resection deferred to day 90-120, plus the programme
        decomp = rng.beta(DECOMPRESSION_CLASS["deaths"] + 1,
                          DECOMPRESSION_CLASS["n"] - DECOMPRESSION_CLASS["deaths"] + 1, n)
        resect = _rate_draws([x for x in DEATH_RISKS
                              if x["agent"].startswith("pericardectomy")][0], rng, n)
        defer_start, defer_end = 90.0, 120.0
        frac_resect = 0.0 if t <= defer_start else min(
            1.0, (t - defer_start) / (defer_end - defer_start))
        # everything except the heart charge, which is handled explicitly below. Without this
        # exclusion the pericardectomy would be counted twice.
        rest = tuple(r["agent"] for r in DEATH_RISKS if r["episodes"] > 0
                     and not r["agent"].startswith("pericardectomy"))
        other = _mortality_paid_by(t, rest, None, n=n, seed=seed)   # splenectomy netted (shared)
        survive = (1.0 - other) * (1.0 - decomp) * (1.0 - resect) ** frac_resect
        alive = survive * (disease_free_share + (1.0 - disease_free_share)
                           * 0.5 ** (t / rng.uniform(16.0, 18.0, n)))
        # the comparator pays its own pericardectomy on day 0 to reach its 175-day curve
        comp_mort = _rate_draws([x for x in DEATH_RISKS
                                 if x["agent"].startswith("pericardectomy")][0], rng, n)
        base = (1.0 - comp_mort) * 0.5 ** (t / rng.uniform(*STANDARD_OF_CARE_MEDIAN_DAYS, n))
        net = alive - base
        rows[int(t)] = {"alive_under_the_sequence": round(float(np.median(alive)), 4),
                        "alive_under_standard_care": round(float(np.median(base)), 4),
                        "net": round(float(np.median(net)), 4),
                        "passes": bool((net > 0).mean() > 0.95)}
    failed = [t for t, r in rows.items() if not r["passes"]]
    return {
        "points": rows,
        "fails_at": failed,
        # WITHDRAWN AS A FINDING 2026-12-31: this computed True only while the gate consumed the
        # CORNER CLOSURE SHARE as a share of dogs. On the share of DOGS the sequence still fails the
        # 95% requirement at 30 days with a positive median (+0.095), so deferring the heart charge
        # SOFTENS the early deficit without closing it. The field is left computing, not re-pinned.
        "closes_the_early_curve": failed == [],
        "what_the_correction_to_the_share_did_to_this_finding": (
            "it withdrew it. Deferring the resection moves 30 days from -0.081 to +0.095 -- a real "
            "improvement and still not a pass. The honest claim is that the deferral SOFTENS the "
            "early deficit; the claim that it CLOSES the curve rested on the wrong share."),
        "kept_beside_it": {
            "the_recorded_programme_in_this_stratum": "fails at 30 days (+0.058 median, failing "
                                                      "the 95% requirement) when the operation is "
                                                      "netted out of both sides, and failed at 30 "
                                                      "and 90 days (-0.081 at 30) before that "
                                                      "netting.",
            "what_the_sequence_changes": "nothing about the agents, the tumour or the toxicity "
                                         "budget. Only WHEN the heart charge is paid, and by which "
                                         "route.",
        },
        "axes_searched": AXES_SEARCHED_FOR_THE_HEART_CHARGE,
    }


# =================================================================================================
# THE CONTROL BAND. Added 2026-12-31, after the platform comparison pointed out that a programme
# with ZERO disease control cannot demonstrate that the mortality gate bites, because on the
# platform's own numbers 4% control already beats palliative care and 72% beats standard care.
# the_gate_bites() above constructs failures at 0.05 control and at 20 procedure sessions. Those
# are rejected, but the first of them is rejected for the WRONG REASON: it has almost no benefit,
# so any comparator with any benefit beats it, and the mortality term never has to be consulted.
# The demonstration is the BAND: the disease-control level at which the verdict flips, for each
# comparator, with the programme's real mortality charged. If the band is wide the gate is doing
# work; if it sits at the bottom of the range the gate is decorative.
# =================================================================================================

def control_band(programme: tuple[str, ...] | None = None, episodes=None,
                 n: int = 60_000, seed: int = 47) -> dict:
    """For each comparator, the disease-control share at which the gate flips from fail to pass.

    Reported two ways, because they answer different questions: the share at which the MEDIAN net
    survival crosses zero (does the average dog gain), and the share at which the chance constraint
    is met (does it gain in 95% of the space). The second is the gate the programme is actually
    held to.
    """
    grid = [round(x, 3) for x in np.arange(0.0, 1.001, 0.01)]
    out = {}
    for which in COMPARATORS:
        median_cross = None
        gate_cross = None
        for share in grid:
            r = net_survival_against(which, programme, episodes, disease_free_share=share,
                                     n=n, seed=seed)
            if median_cross is None and r["net_survival_median"] > 0:
                median_cross = share
            if gate_cross is None and r["passes"]:
                gate_cross = share
            if median_cross is not None and gate_cross is not None:
                break
        out[which] = {"control_needed_for_a_positive_median": median_cross,
                      "control_needed_to_PASS_the_gate": gate_cross,
                      "the_recorded_programme_delivers": SHARE_OF_DOGS_THAT_CLEAR}
    # "the_recorded_programme" is a SELF-comparison and is excluded from the band: a programme
    # cannot beat itself in 95% of draws, so it returns None by construction and would otherwise
    # be read as the binding constraint. Kept in the output as a sanity anchor -- its median
    # crossing should sit at the programme's own control share, and it does.
    real = {k: v for k, v in out.items() if k != "the_recorded_programme"}
    worst = max((v["control_needed_to_PASS_the_gate"] or 1.0) for v in real.values())
    return {
        "bands": out,
        "the_binding_comparator": max(
            real, key=lambda k: real[k]["control_needed_to_PASS_the_gate"] or 1.0),
        "highest_control_any_comparator_demands": worst,
        "headroom_of_the_recorded_programme": round(SHARE_OF_DOGS_THAT_CLEAR - worst, 4),
        "the_gate_is_doing_work": bool(worst > 0.05),
        "the_self_comparison_is_a_sanity_anchor_not_a_band":
            "comparing the programme with itself can never pass a 95% chance constraint, so its "
            "gate column is None by construction. Its MEDIAN column is the check: it crosses at "
            "the programme's own delivered share back within the grid step.",
        "why_this_replaces_the_zero_control_demonstration":
            "a constructed failure at 0.05 disease control is rejected by every comparator with "
            "any benefit at all, so it never exercises the mortality term. The band does: it is "
            "the control level at which the programme's OWN mortality is exactly paid for. Read "
            "the band, not the single rejection.",
    }


# =================================================================================================
# THE HORIZON CHECK, RUN ON THIS LINE'S OWN GATE (2026-12-31)
#
# Ported from the lymph node line, which found its survival calculation answering "is the disease
# under control" with the HOLDING figure at every horizon. This line's structure survives that
# check and its NUMBER did not.
# =================================================================================================

def which_share_at_which_horizon(n: int = 40_000, seed: int = 31) -> dict:
    """The curve under every candidate share, so the substitution is visible rather than asserted."""
    out = {}
    for label, share in (
            ("the corner closure share, as shipped -- A SHARE OF THE INPUT SPACE",
             CORNER_CLOSURE_SHARE_DO_NOT_USE_AS_A_SHARE_OF_DOGS),
            ("the share of DOGS that clear at central beliefs -- the right quantity", 0.880),
            ("the slowest growth tercile, which is the EARLY-DETECTED dog", 0.543),
            ("the fastest growth tercile", 0.728)):
        c = survival_curve(disease_free_share=share, n=n, seed=seed)
        out[label] = {
            "share": share,
            "net_against_standard_care": {t: r["standard_of_care"]["net"]
                                          for t, r in c["points"].items()},
            "fails_at": c["time_points_where_it_fails_either_comparator"],
        }
    return out


THE_HORIZON_CHECK_ON_THIS_LINE = {
    "what_the_lymph_node_line_found": "its survival calculation answered 'is the disease under "
                                      "control' with the HOLDING figure at every horizon -- right "
                                      "at thirty days and wrong at ten years.",

    "this_line_s_STRUCTURE_passes_that_check": (
        "the path is CLEAR AND STOP, so the share it carries is a CLEARED share, and a cleared "
        "tumour does not resume when dosing ends. A constant cleared share across horizons is "
        "therefore correct here, not a defect: the time dependence that matters enters through the "
        "untreated curve for the dogs it failed and through the mortality paid by each date, and "
        "both are already functions of t."),

    "but_the_NUMBER_was_wrong_and_this_is_a_worse_fault_than_theirs": (
        "the gate shipped with disease_free_share defaulted to 0.9636 in NINE places. That is the "
        "CORNER CLOSURE SHARE -- the fraction of the INPUT SPACE in which the routes close -- and "
        "it was being consumed as a share of DOGS. This line had already named that exact "
        "conflation and withdrawn a blended figure for it; it was live in the gate the whole time. "
        "A DEFAULT ARGUMENT IS WHY NO VALUE-COMPARING CHECK SAW IT: nothing was inconsistent, the "
        "wrong quantity was simply the default everywhere."),

    "what_it_costs": {
        "ten_year_net_against_standard_care": "0.709 as shipped -> 0.647 at the share of dogs. "
                                              "About six points, in the unfavourable direction.",
        "the_early_curve_is_unchanged_in_its_verdict": "still fails at 30 and 90 days; the heart "
                                                       "operation's day-zero charge drives that, "
                                                       "not the cleared share.",
    },

    "AND_THE_FINDING_THAT_MATTERS_MOST_TONIGHT": (
        "scored at the GROWTH TERCILES, which is the reporting unit this line adopted when the "
        "single figure was superseded, the programme is BEHIND STANDARD CARE OUT TO 180 DAYS IN "
        "BOTH STRATA -- a THIRD failing time point that the aggregate share hides. Ten-year net "
        "0.399 at the slowest tercile and 0.535 at the fastest. The SLOWEST tercile is the "
        "EARLY-DETECTED dog, so the two standing assumptions pull against each other in this gate: "
        "earlier detection means a slower tumour, and this line's kills are multiples of growth, "
        "so a slower tumour clears LESS. That inversion was already on the record as a closure "
        "figure; this is the first time it has been carried into the survival gate, where it adds "
        "a failing time point rather than moving a share."),

    "AND_A_COMPARABILITY_PROBLEM_THE_SUBSTITUTION_EXPOSED": (
        "0.880 is HIGHER than every growth-tercile figure (0.543 / 0.671 / 0.728), which cannot be "
        "true of the same quantity. They are not the same quantity: 0.880 is the share of dogs with "
        "the INPUT uncertainty set aside, and the terciles are the cleared share WITHIN a growth "
        "third CARRYING it. So 0.880 is the right KIND of share and still not a figure to lead "
        "with. The defensible statement of the gate is the TERCILE RANGE, and on that range the "
        "180-day point fails."),

    "what_does_NOT_change": "no route, cell or condition. The conjunction is scored at the corner "
                           "value and is untouched by which share the survival gate consumes.",

    "the_reusable_rule": "A DEFAULT ARGUMENT IS A STORED FIGURE WITH NO RECORD. It is consumed "
                         "everywhere, it is quoted nowhere, and a check that compares a record "
                         "against the code it describes cannot see it because there is no record. "
                         "Census the default arguments of every function a verdict passes through, "
                         "and name the quantity each one is -- not just its value.",
}
