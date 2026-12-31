"""A growth bar borrowed from the most advanced stratum, and the per-cycle compounding fault, again.

Two relays from the mammary line, 2026-12-31 late.

THE FIRST ONE IS REAL HERE AND IT RUNS AGAINST THE PROGRAMME. A growth rate derived from the most
advanced stratum and applied to every stratum HANDS EVERY STRATUM THE EASIEST TARGET, because every
agent's kill on this line is carried as a MULTIPLE OF GROWTH (``net = base - g * kill``, deliberately,
so that growth cancels out of the margin). Scaling the kill with g means a FASTER tumour gets a
bigger absolute kill and a shorter time to extinction, so the clearance share RISES with growth:

    slowest third of g   median 0.0568/day   clears 0.531
    middle third         median 0.0912/day   clears 0.666
    fastest third        median 0.1233/day   clears 0.752
    as drawn             median 0.0912/day   clears 0.651

That is backwards from the way anyone reads a growth rate, which is why it survived every sweep: the
record already said growth carries 63% of the variance and that the plan holds up to 0.0839/day, and
BOTH of those readings quietly assume that slower is safer.

WHERE THE BAR COMES FROM, AND WHY IT IS THE WRONG STRATUM. g is derived from surgery-alone survival,
48 to 86 days (Wendelburg 2015): dogs whose disease was advanced enough to kill them within three
months of the operation. THE USER'S STANDING ASSUMPTION IS EARLY DETECTION. An early-detected dog is
by construction at the slow end, and at the slow end this programme clears in 0.531 rather than
0.651 -- TWELVE POINTS WORSE than the headline, not better.

This does not open a route. The conjunction is scale-free: every term in ``_worst_margin`` is in
units of growth, so the sign of the margin does not move with g at all. What moves is the TIME to
extinction against a fixed horizon, which is the ten-year sensitivity statement.

THE SECOND ONE IS NOT PRESENT, for the fourth time, and the reason is architectural rather than
lucky. See THE_COMPOUNDING_FAULT_CANNOT_ARISE_HERE below.
"""
from __future__ import annotations

import numpy as np

from . import hsa_horizon as H


CLEARANCE_BY_GROWTH_TERCILE = {
    "slowest third": {"median_g_per_day": 0.0568, "cleared": 0.531},
    "middle third":  {"median_g_per_day": 0.0912, "cleared": 0.666},
    "fastest third": {"median_g_per_day": 0.1233, "cleared": 0.752},
    "as drawn":      {"median_g_per_day": 0.0912, "cleared": 0.651},
}


def clearance_by_growth(n: int = 9000, seed: int = 41) -> dict:
    """Recompute the table, so the direction is a result rather than a stored claim."""
    out = {}
    for lbl, lo, hi in (("slowest third", 0, 33), ("middle third", 33, 67),
                        ("fastest third", 67, 100)):
        p = H.draw(n, seed)
        a, b = np.percentile(p["g"], lo), np.percentile(p["g"], hi)
        keep = (p["g"] >= a) & (p["g"] <= b)
        p = {k: v[keep] for k, v in p.items()}
        r = H.simulate(H.RECOMMENDED, n=p["g"].size, seed=seed, params=p)
        out[lbl] = {"median_g_per_day": round(float(np.median(p["g"])), 4),
                    "cleared": round(float(r["tumour_died_out"]), 3)}
    return out


THE_SHARED_BAR_IS_NOT_THE_CONSERVATIVE_CHOICE = {
    "the_mechanism": "every kill on this line is a multiple of growth, by design, so that the "
                     "margin is scale-free. The price of that design is that the ABSOLUTE kill "
                     "scales with g, so a faster tumour is cleared sooner and a fixed horizon "
                     "rewards it.",
    "why_no_sweep_caught_it": "the growth prior was swept wide (0.038-0.137/day) and its variance "
                              "share computed, but a sweep reports MAGNITUDE and nobody checked the "
                              "SIGN. 'The plan holds for growth up to 0.0839/day' reads as though "
                              "the risk were at the top of the range. It is at the bottom.",
    "the_stratum_mismatch": "g comes from surgery-alone survival of 48-86 days, i.e. the advanced "
                            "stratum. The user assumes EARLY DETECTION, which is the slow end. So "
                            "the bar is borrowed from the stratum the analysis is least about.",
    "the_size_of_it": "0.651 as drawn against 0.531 in the slowest third: TWELVE POINTS, against the "
                      "programme.",
    "what_it_does_NOT_do": "it does not open a route. hsa_optimize._worst_margin is entirely in "
                           "units of growth, so the SIGN of every margin is invariant to g. The "
                           "conjunction does not move; the ten-year figure does.",
    "the_honest_statement": "the ten-year figure should be quoted as 0.53 to 0.75 across the growth "
                            "strata with the EARLY-DETECTED DOG AT THE LOW END, not as a single 0.65 "
                            "whose cohort is the one stratum the programme is not aimed at.",
    "what_would_fix_it_properly": "a growth rate derived from an early-stage cohort's own survival. "
                                  "There is no serial-imaging doubling time for this tumour in dogs "
                                  "(searched, and recorded), so the honest form is a stratum-indexed "
                                  "prior over the surgery-alone survival a stage-I dog would have, "
                                  "not a single bar. Named, and NOT silently rewired: changing g's "
                                  "prior moves every figure on this line.",
}


THE_COMPOUNDING_FAULT_CANNOT_ARISE_HERE = {
    "the_fault": "a side-effect figure counting dogs over a WHOLE TRIAL, compounded as if it were a "
                 "per-cycle rate. Four lines now; the mammary line's vaccine was compounded over "
                 "nineteen cycles and, fixed, toxicity stopped binding at all and its dose "
                 "reductions were an artefact.",
    "checked_here_for_the_fourth_time": "and absent again, for an architectural reason. The Load "
                                        "record has an `exposure` field WHOSE UNITS DEPEND ON THE "
                                        "`chronic` FLAG, and the two kinds are consumed by different "
                                        "estimators that cannot be confused: a finite course takes a "
                                        "Beta on events/DOGS and is charged ONCE, never multiplied "
                                        "by a cycle count; chronic dosing takes a Gamma on "
                                        "events/DOG-DAYS and is projected as 1-exp(-hazard*days). "
                                        "There is no single rate with a repeat count anywhere, so "
                                        "there is nothing to compound.",
    "verified_row_by_row": "every chronic exposure is genuinely dog-days -- 7,020 is 39 dogs x 180 "
                           "days, 4,284 is 51 x 84, 68 is about 4 laboratory dogs x 17 days -- and "
                           "every course exposure is genuinely dogs (23, 494, 179, 16).",
    "the_live_gate_charges_each_agent_once": "hsa_horizon.cumulative_toxicity is whole-course and "
                                             "multiplies by `given[agent]` only in the chronic "
                                             "branch, which a course agent never reaches. "
                                             "hsa_toxicity.gate is per-phase and would charge a "
                                             "course agent twice if one were given in two phases; "
                                             "none is, and the whole-course gate is the live one.",
    "so_the_dose_reductions_are_not_an_artefact": "this line's doses are cut on the MARROW axis, "
                                                  "whose load is built from chronic dog-day hazards "
                                                  "and one Beta on 494 dogs. The trend worth quoting "
                                                  "is still marrow room 0.330 -> 0.218 -> 0.183 "
                                                  "across three independent corrections, none of "
                                                  "them a compounding error.",
}


GROWTH_STRATUM_IS_AN_AXIS_OF_THE_VERDICT = {
    "the_decision": "the growth stratum is reported as an AXIS of the ten-year result, not as a "
                    "sensitivity around a central figure. The single 0.65 is retired as superseded "
                    "and is NOT replaced by another single number.",
    "what_to_quote": "0.53 to 0.75 across the growth strata, naming the stratum the bar's own cohort "
                     "came from (surgery-alone survival of 48-86 days, i.e. the advanced stratum) "
                     "and saying that an early-detected dog sits at the SLOW end, which is the worst "
                     "end.",
    "why_not_rewire_the_prior": "there is no serial-imaging doubling time for this tumour in dogs, "
                                "so a rewire would mean inventing the number that moves every figure "
                                "on the line -- the opposite of the user's standing rule, which is to "
                                "put a prior on a bounded unknown and sweep it rather than to pick a "
                                "value. The stratum carries the uncertainty instead.",
    "I_DID_NOT_DISCOVER_THE_DIRECTION": "hsa_horizon's own stored record already held "
                                        "by_growth_half_swept = {slower 0.582, faster 0.716}. The "
                                        "sign was there, in two numbers, and every summary quoted "
                                        "the single 0.651 beside them without reading it. What was "
                                        "added here is the MECHANISM (kills carried as multiples of "
                                        "growth) and the STRATUM MISMATCH against the "
                                        "early-detection assumption. Recording that plainly matters "
                                        "more than the finding.",
}


CAN_AN_EARLY_STAGE_GROWTH_RATE_BE_DERIVED = {
    "searched": "English and German (the one explicitly stage-stratified series is German). "
                "Japanese, Chinese and Korean were searched earlier for this tumour's growth rate "
                "and returned nothing on doubling time.",
    "answer": "NO, and the two series that bear on it DISAGREE, which is why the stratum must carry "
              "the uncertainty rather than a derived number.",
    "the_cohort_the_bar_comes_from": "Wendelburg 2015 (PMID 26225611, 10.2460/javma.247.4.393), 208 "
                                     "dogs, splenectomy alone median survival 1.6 months -- about 49 "
                                     "days, the low end of this line's 48-86 day window. CLINICAL "
                                     "STAGE WAS THE ONLY PROGNOSTIC FACTOR SIGNIFICANTLY ASSOCIATED "
                                     "WITH SURVIVAL, so the stage effect is real in the very cohort "
                                     "the growth bar is derived from. No per-stage median is "
                                     "published, so it cannot be converted into a stage-I rate.",
    "the_one_explicitly_staged_series": "Kessler 1997 (PMID 9459832, German, Munich), 52 dogs "
                                        "assigned to three clinical stages -- 10 stage I (tumour "
                                        "confined to the spleen, no metastasis), 18 stage II, 24 "
                                        "stage III -- median survival 100 days, and NO STATISTICALLY "
                                        "SIGNIFICANT DIFFERENCE between stages because of the "
                                        "variance. A genuine negative from 10 stage-I dogs, not a "
                                        "missing number: it bounds how large the stage effect can be "
                                        "while staying invisible at that size.",
    "a_third_axis_that_is_larger_than_stage": "Story 2020 (PMID 32562436, 10.1111/vsu.13470), 43 "
                                              "small against 94 large breed dogs: disease-free "
                                              "interval 446 days small against 80 large (p = 0.02 "
                                              "for DFI, not for survival). The dog here is large "
                                              "(median 31.5 kg), so the 80-day figure is the "
                                              "relevant one and it is SHORTER than the 126-day "
                                              "doxorubicin disease-free interval already on this "
                                              "line's record. BODY SIZE separates disease-free "
                                              "interval where stage does not, in these series.",
    "so_the_honest_form": "a stratum-indexed verdict, 0.53 to 0.75, with the early-detected dog at "
                          "the slow end and the reason stated. Not a derived stage-I growth rate, "
                          "and not a single figure.",
}


def audit() -> dict:
    t = clearance_by_growth(n=4000)
    return {
        "clearance_rises_with_growth": t["fastest third"]["cleared"] > t["slowest third"]["cleared"],
        "spread_across_growth_strata": round(
            t["fastest third"]["cleared"] - t["slowest third"]["cleared"], 3),
        "the_early_detected_dog_is_at": "the slow end, which is the worst end",
        "compounding_fault_present": False,
        "reason_it_cannot_arise": "course and chronic are different code paths with different "
                                  "exposure units and different estimators",
    }
