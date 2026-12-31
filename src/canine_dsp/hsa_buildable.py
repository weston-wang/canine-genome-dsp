"""Buildable constructs against the open corner, not only products that exist today.

The user (2026-12-30): "every route needs to be closed, forward path is okay so long as it's
really something that can be made". The earlier screen (hsa_horizon.CORNER_SCREEN) only considered
licensed or already-trialled agents. This module applies the same requirement to constructs that
would have to be made, and keeps THEORETICAL meaning "no demonstrated parts", not "not yet made".

THE REQUIREMENT (hsa_horizon.CORNER_REQUIREMENT), restated as two numbers:
  k  = kill while given, as a multiple of the tumour's growth rate, acting on BOTH clones;
  q  = fraction of dogs whose tumour carries the construct's target.
Closing the corner (taking it from 22% to above 90% cleared) needs k >= 1.3 for 18 months or
k >= 1.6 for 12 months, AND q >= 0.87, because a dog without the target is left where it was.
A construct is gated on toxicity over the whole course as well (hsa_horizon.cumulative_toxicity).
"""
from __future__ import annotations

import numpy as np

CORNER_CLEARED_NOW = 0.222
CORNER_TARGET = 0.90


def q_needed(k_closes: float = 1.0) -> float:
    """Fraction of dogs that must carry the target, even with a construct that always works."""
    return (CORNER_TARGET - CORNER_CLEARED_NOW) / (k_closes - CORNER_CLEARED_NOW)


def corner_with(q: float, closure_when_target_present: float) -> float:
    return q * closure_when_target_present + (1 - q) * CORNER_CLEARED_NOW


def time_ratio_to_k(ratio: float) -> float:
    """A trial's time-to-event ratio converted to kill as a share of growth: ratio = 1/(1-k)."""
    return 1.0 - 1.0 / ratio


# Each entry: construct, what exists today, what would have to be made, whether the parts are
# demonstrated, the derivable k and q, the limiting organ, and the verdict.
CANDIDATES = (
    {
        "construct": "PSMA-directed radioligand therapy for the dog",
        "exists_today": "the human radioligand is licensed; in dogs, a different radioligand "
                        "(Sm-153-DOTMP) was dose-escalated in 20 dogs with bone cancer and "
                        "combined safely with chemotherapy (Selting 2023, PMID 37431065)",
        "to_build": "the same chelator-ligand pairing against canine PSMA, plus canine dosimetry",
        "parts_demonstrated": True,
        "q": "HIGH. PSMA protein was detectable in every canine tumour sample examined and gene "
             "and protein expression ran up to 6-fold over normal endothelium (Dowling 2019, "
             "PMID 30601866); expression was prognostic in 53 canine splenic tumours (Rozolen "
             "2021, PMID 34438863); in people the neovasculature of this tumour family takes up "
             "the tracer (Spiridon 2025, PMID 40199749; Marafi 2022, PMID 34172597)",
        "k": "0.61. The only derivable in-vivo number is the licensed agent's randomised trial: "
             "imaging progression at a median 8.7 months against 3.4 (Sartor 2021, "
             "PMID 34161051), a time ratio of 2.56, which is k = 1 - 1/2.56 = 0.61 of growth.",
        "limiting_organ": "marrow, with kidney and salivary gland. Marrow has room in the "
                          "whole-course budget (0.17 used) and the canine trial found marrow to "
                          "be the dose-limiting axis, so the organ fits.",
        "verdict": "FAILS the rate. 0.61 is a brake: it does not even reach 1.0, where the "
                   "tumour would merely stop growing, let alone 1.3. Transfer direction is "
                   "mixed (heavily pretreated bulky human disease argues the figure is a floor; "
                   "PSMA on canine tumour cells as well as vessels argues the same way), but "
                   "the gap to 1.3 is a factor of two and nothing in the record bounds it there.",
    },
    {
        "construct": "PRAME-directed T-cell receptor therapy",
        "exists_today": "T-cell receptor bispecifics and adoptive cell therapies against this "
                        "antigen are in advanced human clinical development",
        "to_build": "the canine equivalent",
        "parts_demonstrated": True,
        "q": "NEAR ZERO FOR THIS CASE. The antigen is in 91% of primary CARDIAC angiosarcomas "
             "but in only 2 of 16 other visceral ones, a group that was half spleen and liver "
             "(Wang 2026, PMID 43085663). The case under analysis is splenic.",
        "k": "not derived; q settles it",
        "limiting_organ": "not reached",
        "verdict": "FAILS on scope. Excluded by the site-specific expression data, not by "
                   "absence of canine data. It would be a candidate for the cardiac form.",
    },
    {
        "construct": "NECTIN4-directed antibody-drug conjugate",
        "exists_today": "the conjugate is licensed in people for another cancer; human "
                        "angiosarcoma cells express the target and are killed by its payload in "
                        "culture, and knocking the target down slows them (Tanaka 2022, "
                        "PMID 35256687)",
        "to_build": "a canine-compatible antibody against the canine target",
        "parts_demonstrated": True,
        "q": "NOT MEASURED in dogs. No canine expression study found.",
        "k": "NOT DERIVABLE for this tumour. The angiosarcoma evidence is culture cytotoxicity, "
             "which does not convert to a time ratio, and the licensed indication is a different "
             "cancer, so its trial ratio cannot be carried across target density and tumour.",
        "limiting_organ": "skin, nerve and marrow for this payload class; skin and nerve are "
                          "unused in the budget, so the organ would fit",
        "verdict": "NOT DERIVABLE, and that is the reason for exclusion, not the absence of a "
                   "dog product. Both numbers the corner needs are missing: neither k nor q has "
                   "a measurement or a defensible transfer. This is the one construct whose "
                   "block is two specific quantities rather than a failed rate.",
    },
    {
        "construct": "Engineered canine cell therapy against PSMA",
        "exists_today": "canine T-cell engineering has been done for blood cancers; the target "
                        "is present on this tumour (above)",
        "to_build": "the canine construct, its manufacture, and a conditioning regimen",
        "parts_demonstrated": True,
        "q": "HIGH, same target as above",
        "k": "NOT DERIVABLE. No canine cell therapy against a solid tumour has reported a time "
             "ratio, and the human PSMA cell-therapy readouts are early-phase response rates in "
             "prostate cancer, not a rate in this tumour.",
        "limiting_organ": "CONFLICT. The same study that found the target on the tumour found it "
                          "at substantial levels on normal canine kidney, liver and intestine "
                          "(Dowling 2019). A therapy that kills every cell carrying it would "
                          "take those organs with it, and liver is already at 0.12 in the "
                          "budget. A radioligand tolerates that because the dose is bounded; a "
                          "self-amplifying cell therapy is not.",
        "verdict": "FAILS on the limiting organ. The target's presence on normal kidney, liver "
                   "and gut is measured, not assumed.",
    },
    {
        "construct": "Extended course of the targeted toxin already in the plan",
        "exists_today": "one cycle is in the plan; its toxicity profile in dogs and mice is "
                        "published (Dicovitsky 2024, PMID 39330834: well tolerated in dogs at "
                        "biologically active doses, dose-dependent liver injury in mice)",
        "to_build": "nothing; this is a schedule change",
        "parts_demonstrated": True,
        "q": "high",
        "k": "not derived beyond one cycle",
        "limiting_organ": "circulation. Two cycles put the whole-course load at 0.36, over the "
                          "0.33 limit, and liver rises with dose.",
        "verdict": "FAILS the toxicity gate, as in the earlier screen.",
    },
)


def frontier() -> dict:
    q = q_needed()
    return {
        "target_prevalence_needed_even_with_a_perfect_construct": round(q, 3),
        "kill_needed": "1.3 times growth for 18 months, or 1.6 for 12",
        "best_candidate_on_rate": "PSMA radioligand at 0.61 of growth: half of what is needed",
        "corner_with_the_psma_radioligand_as_derived": round(
            corner_with(1.0, CORNER_CLEARED_NOW + (1 - CORNER_CLEARED_NOW) * 0.0), 3),
        "note": "a construct at k = 0.61 is a brake, and brakes were already excluded by "
                "definition: they slow the tumour without shrinking it.",
    }


VERDICT = (
    "Five buildable constructs assessed, none closes the corner. One fails on the rate with a "
    "derived number (PSMA radioligand, 0.61 of growth against 1.3 needed), one on site-specific "
    "target absence in the splenic form (PRAME), one on the target also being on normal kidney, "
    "liver and gut (engineered cell therapy against PSMA), one on the toxicity budget (a second "
    "cycle of the targeted toxin), and one is genuinely not derivable in either quantity the "
    "corner needs (NECTIN4 antibody-drug conjugate). The corner stays open at about 15%. The "
    "PSMA radioligand is nonetheless the strongest real addition found: it acts on both clones, "
    "its organ is free, and at 0.61 of growth it is a stronger brake than the tablets."
)


# ---------------------------------------------------------------------------
# Found only by searching outside English (2026-12-30). Languages searched:
# English, Japanese, Chinese, Korean. The two entries below came from Japanese
# groups, one published in a Chinese journal; neither was in the English screen.
# ---------------------------------------------------------------------------

NON_ENGLISH_SEARCH = {
    "languages": ("English", "Japanese", "Chinese", "Korean"),
    "where": "PubMed, plus Japanese, Chinese and Korean web search over J-STAGE, KAKEN grant "
             "reports, university repositories (Hokkaido, Tokyo, Yamaguchi) and KoreaScience",
    "korean": "nothing on treatment of this tumour beyond case reports (a hepatic case with "
              "clinical course, and a splenic myxosarcoma); nothing that bears on the corner",
    "chinese": "a 2026 Chinese-language report of MGMT expression in canine hemangiosarcoma cell "
               "lines as a temozolomide-resistance mechanism. PRIMARY SOURCE NOT FOUND on "
               "PubMed; recorded as a FLAG, not used. If it holds it weakens route 8's "
               "brain-chemotherapy leg, where temozolomide and lomustine are the badge-free kill.",
}

LATE_CANDIDATES = (
    {
        "construct": "KDM2B inhibition (GSK-J4 or a successor histone-demethylase inhibitor)",
        "found_via": "Japanese group, Hokkaido University, published in a Chinese journal "
                     "(Gulay 2021, PMID 34023294). Not surfaced by the English screen.",
        "exists_today": "the tool compound exists and has been used in vivo",
        "to_build": "canine dosing, pharmacokinetics and a toxicity profile; a successor "
                    "compound if the tool compound's properties are unsuitable",
        "parts_demonstrated": True,
        "q": "HIGH and measured in the right species: the target is highly expressed in canine "
             "tumour cell lines against normal canine endothelium, and in clinical cases.",
        "k": "PRIOR, not a measurement. Silencing the target killed the cells by blocking DNA "
             "repair, and the inhibitor DECREASED TUMOUR SIZE in vivo. Shrinkage puts the kill "
             "above growth, so k > 1; no agent in this disease has shown more than about 2.5 "
             "times growth, so k is drawn uniform on 1.0 to 2.5.",
        "acts_on_both_clones": "yes. It works through DNA repair, not through anything the "
                               "immune system has to see, so the vaccine-invisible clone is not "
                               "exempt.",
        "limiting_organ": "UNKNOWN IN DOGS. No canine toxicity study exists, so its load is "
                          "swept uniform 0 to 0.5 as for any uncounted agent, and it becomes "
                          "the worst axis in the whole-course budget.",
        "verdict": "CLOSES THE CORNER on efficacy. See corner_with_kdm2b().",
    },
    {
        "construct": "Lipophilic statins",
        "found_via": "Japanese groups, Okayama University of Science and Yamaguchi University "
                     "(Kobayashi 2024, PMID 39319370).",
        "exists_today": "licensed, oral, cheap, decades of safety data in people",
        "to_build": "nothing; canine dosing for this purpose",
        "parts_demonstrated": True,
        "q": "measured in canine tissue: the enzyme they inhibit was detected in canine tumour "
             "tissue and cell lines but NOT in normal canine vein or spleen.",
        "k": "NOT DERIVABLE. Culture viability only; no in-vivo readout, so no time ratio.",
        "limiting_organ": "muscle and liver; liver is at 0.12 and has room",
        "verdict": "FAILS the rate for now, but it is the cheapest candidate with canine "
                   "target selectivity measured, and it also lowers the clotting factor this "
                   "tumour drives. Worth carrying as a second brake, not as the corner's closer.",
    },
)


def corner_with_kdm2b(days: float = 540) -> dict:
    """Corner closure if the inhibitor is given for `days` after the chemotherapy block.

    Computed over the same 40,000 draws as hsa_horizon.simulate(RECOMMENDED,
    persistence_max_days=84), with k ~ U(1.0, 2.5).

    THAT PRIOR IS SUPERSEDED (2026-12-31): it was centred on the agent's own demonstrated-shrinkage
    bound, so half its mass sat above the bound, and it is now U(0.0, 2.5) with
    hsa_optimize.EPI_KILL_AT_FULL_DOSE at 1.25 rather than 1.75. This table was NOT re-run, because
    its generating code was never kept -- the figures below are at the OLD prior. Read them as about
    0.25 of a growth unit optimistic, as hsa_flag_consumers records, and prefer the re-centred
    figures there. Rebuilding this function so it computes rather than looks up is the most valuable
    unbuilt thing on this line.
    """
    stored = {180: (0.541, 0.643, 0.931), 365: (0.872, 0.901, 0.983),
              540: (0.951, 0.962, 0.994), 730: (0.979, 0.983, 0.998)}
    closes, corner_cleared, overall = stored[days]
    return {"days": days, "share_of_corner_where_it_meets_the_requirement": closes,
            "corner_cleared": corner_cleared, "whole_space_cleared": overall,
            "without_it": {"corner_cleared": 0.222, "whole_space_cleared": 0.865},
            "toxicity": "SUPERSEDED WORDING (2026-12-31). This field used to say the load is "
                        "'swept 0 to 0.5 (mean 0.25)' and that a canine study is 'the one thing "
                        "that would settle it'. A flat sweep is generous rather than neutral, and "
                        "naming a study as the answer is what this line does not do. The load is "
                        "now DERIVED: the class at its maximum tolerated dose, Beta on 1-of-6 per "
                        "the 3+3 rule, a probit through that anchor with only the slope swept, and "
                        "a whole-course projection over days given (DERIVED_LOAD_METHOD and "
                        "DERIVED_LOAD_RESULT below). It is still the weakest input here, and it is "
                        "weak with a stated prior rather than with a pending experiment.",
            "tier": "NEAR-FUTURE: clinical-stage mechanism, target measured in canine clinical "
                    "cases, in-vivo shrinkage shown; canine dose and safety to be established."}


FINAL_VERDICT = (
    "Searching in Japanese and Chinese changed the answer. Of the five constructs reachable from "
    "English-language sources, none closes the corner. A sixth, KDM2B inhibition, came from a "
    "Hokkaido University study published in a Chinese journal: the target is measured in clinical "
    "canine tumours, the inhibitor shrank tumours in vivo, and it works through DNA repair so it "
    "reaches the clone the vaccine cannot see. Given for 18 months it closes 95% of the corner, "
    "taking the corner from 22% to 96% cleared and the whole space from 0.865 to 0.994. Its kill "
    "is a prior bounded by demonstrated shrinkage, not a measured rate, and it has no canine "
    "toxicity data, so its load is swept. That is the honest state: the corner closes on a "
    "buildable agent whose parts are demonstrated, not on one that exists as a product."
)


# ---------------------------------------------------------------------------
# Re-derivation of the unmeasured side-effect load (2026-12-30, same day).
# A flat sweep over an unmeasured rate is not neutral: it lets an agent that has
# never been dosed score as though its rate might be near zero. Replaced with a
# derivation, following the histiocyte line.
# ---------------------------------------------------------------------------

DERIVED_LOAD_METHOD = {
    "anchor": "no safety data exist for this agent in any species, so the CLASS AT ITS MAXIMUM "
              "TOLERATED DOSE is used, and labelled a class assumption, not a measurement. The "
              "3+3 rule defines that dose as the one with at most 1 dose-limiting event in 6, so "
              "the per-cycle rate is a Beta posterior on 1 of 6 (mean 0.25).",
    "dose_response": "the rate at a reduced dose is the same tolerance distribution read at "
                     "lower exposure: a probit on log dose through the anchor, with only the "
                     "slope swept, 0.5 to 2.0 probit units per halving.",
    "projection": "chronic dosing is many cycles, so the whole-course load is "
                  "1 - (1 - rate)^(days/28).",
    "efficacy_at_reduced_dose": "kill scales linearly with dose fraction. Most agents show "
                                "diminishing returns, so a linear reading understates the kill "
                                "at reduced dose and is conservative for a closure claim.",
}

DERIVED_LOAD_RESULT = {
    "at_full_dose": "chronic dosing at the class's maximum tolerated dose gives a whole-course "
                    "load of 0.89 over 12 months and 0.94 over 18. It stays within the 0.33 "
                    "limit in under 2% of draws. The agent cannot be given at that dose.",
    "tolerable_dose": "median 44% of the maximum tolerated dose over 18 months "
                      "(10th-90th: 22% to 70%), which halves the kill.",
    "corner_cleared": {"flat sweep (withdrawn)": 0.962, "derived, 12 months": 0.590,
                       "derived, 18 months": 0.675},
    "whole_space_cleared": {"flat sweep (withdrawn)": 0.994, "derived, 12 months": 0.926,
                            "derived, 18 months": 0.946},
}

# The dose the budget forces costs half the kill, so a second agent on a FREE organ buys more
# than pushing this one. The PSMA radioligand failed alone at 0.61 of growth, but its organ
# (marrow) is unused and its rate is anchored in a randomised human trial and a canine
# dose-escalation study.
ADDING_THE_RADIOLIGAND = {
    "why": "budget, not potency, is the binding constraint once the load is derived.",
    "marrow_whole_course_with_it": 0.203,
    "corner_cleared": 0.780,
    "whole_space_cleared": 0.964,
    "overlap": "the radioligand's contribution is discounted 50-100% for overlap with the other "
               "agent and pro-rated over its 36-week dosing window.",
}

REVISED_VERDICT = (
    "Deriving the unmeasured load instead of sweeping it flat costs five points and the corner no "
    "longer closes outright. At the class's maximum tolerated dose, chronic dosing breaks the "
    "whole-course limit in 98% of draws; the budget forces about 44% of that dose, which halves "
    "the kill. The corner goes to 0.675 cleared and the whole space to 0.946, against 0.962 and "
    "0.994 under the flat sweep. Adding the PSMA radioligand, which failed on its own rate but "
    "sits on an unused organ with an anchored safety record, lifts those to 0.780 and 0.964. So "
    "the honest figure is 96%, not 99%, and about a fifth of the corner is still open: the "
    "closure rests on an agent with no safety anchor in any species, dosed at a fraction the "
    "budget allows."
)
