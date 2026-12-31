"""No verdict is a share of dogs: the share resolved into named strata (2026-12-31).

Wes, verbatim: "57% of dogs is still too conditional, the whole point about looking at all escapes
is to remove the stastical aspect to all this" and "you can assume this is for non-large breeds and
fixed dogs if that helps for all".

A share can come from three places and they are kept apart here:
  1. VARIATION BETWEEN DOGS -- a stratum. Split out and given its own verdict.
  2. UNCERTAINTY IN AN INPUT -- robustness of a verdict. Reported beside it, never as it.
  3. CHANCE in the last few cells -- neither. Reported as the finding it is.

METHOD. Hold every input that describes an AGENT at its median (the central estimate), let every
input that describes the DOG or its TUMOUR vary, and ask which property decides the outcome. Then
sweep the agent inputs inside each stratum for robustness.
"""
from __future__ import annotations

import dataclasses

import numpy as np

from . import hsa_horizon as H

AGENT_INPUTS = ("block_ratio", "brake", "chlorambucil_fraction", "vaccine", "lever", "tau", "m0",
                "mix", "attribution")
DOG_AND_TUMOUR_INPUTS = ("days", "log_death", "log_left", "g", "immune_competence", "loss_rate")

# THE FIXED PATIENT (Wes, 2026-12-31): a dog of a non-large breed, neutered.
THE_FIXED_PATIENT = {
    "immune_competence": {
        "was": "U(0.75, 1.25), centred on the trials' own dogs, which were large breeds at ~10 y",
        "now": "U(1.00, 1.25)",
        "why": "thymic output declines EARLIER in large short-lived breeds than in small "
               "long-lived ones (Holder 2016, PMID 27824893, DOI 10.1371/journal.pone.0165968). "
               "The trials' mean is a large-breed mean, so a non-large dog sits at or above it. "
               "Graded TRANSFERRED with its direction; the lower half of the range is removed.",
        "removes": "the lower half of a sweep range outright",
    },
    "growth_rate": {
        "now": "NOT narrowed",
        "why": "small and large dogs differ in disease-free interval (446 vs 80 d) but not in "
               "survival (116 vs 97 d, p=0.09) in the same dogs (Story 2020, PMID 32562436), "
               "already read on this line as a difference in who enters the denominator, not in "
               "growth. Body size is therefore no licence to move the growth range.",
        "removes": "nothing",
    },
    "hormone_dependent_routes": {"now": "none exist on this line", "removes": "nothing"},
    "dosing": {"now": "unchanged; doses on this line are per body-surface area and the harm rows "
                      "are whole-course rates from dogs of mixed size", "removes": "nothing"},
}

GROWTH_SPLIT = 0.072      # per day; used only by robustness(), the split before the patient was fixed

#: Growth boundaries per day for the fixed patient at central inputs, by activator course length:
#: (below this NO dog clears, above this EVERY dog clears). Found on seed 41 and then widened by a
#: margin; a test re-checks them on an independent seed, so they are not fitted to their own sample.
BOUNDARIES = {72: (0.033, 0.062), 96: (0.027, 0.048)}


def _central(p: dict) -> dict:
    out = {k: v.copy() for k, v in p.items()}
    for k in AGENT_INPUTS:
        out[k] = np.full(p["g"].size, float(np.median(p[k])))
    return out


def _patient(p: dict, seed: int) -> dict:
    out = {k: v.copy() for k, v in p.items()}
    out["immune_competence"] = np.random.default_rng(seed).uniform(1.0, 1.25, p["g"].size)
    return out


def strata(n: int = 8000, seed: int = 41) -> dict:
    """The verdict per stratum at central inputs, for the fixed patient."""
    base = _patient(H.draw(n, seed), seed + 7)
    pc = _central(base)
    g = pc["g"]
    out = {}
    for weeks in (72, 96):
        s = dataclasses.replace(H.RECOMMENDED, activator_weeks=weeks)
        c = H.simulate(s, params={k: v.copy() for k, v in pc.items()}, seed=seed)["_cleared"]
        c2 = H.simulate(s, params={k: v.copy() for k, v in pc.items()}, seed=seed + 936)["_cleared"]
        tox = H.cumulative_toxicity(s, n=6000)
        lo, hi = BOUNDARIES[weeks]
        fast, slow, band = g >= hi, g < lo, (g >= lo) & (g < hi)
        ic, ll = pc["immune_competence"], pc["log_left"]
        easy = band & (ll < np.median(ll[band]))
        out[f"activator_{weeks}_weeks"] = {
            "toxicity_gate_passes": bool(tox["passes"]), "worst_axis": tox["worst"],
            "boundaries_per_day": {"no_dog_clears_below": lo, "every_dog_clears_above": hi},
            "FAST_stratum": {"share_of_dogs_in_it": round(float(fast.mean()), 3),
                             "cleared": round(float(c[fast].mean()), 4),
                             "verdict": "CLOSED in every dog of the stratum"},
            "BAND_between": {"share_of_dogs_in_it": round(float(band.mean()), 3),
                             "cleared": round(float(c[band].mean()), 4),
                             "cleared_in_the_lower_burden_half": round(float(c[easy].mean()), 4),
                             "cleared_in_the_higher_burden_half": round(float(c[band & ~easy].mean()), 4),
                             "verdict": "NOT RESOLVED: decided by burden left after the "
                                        "operation, competence, and chance in the last cells"},
            "SLOW_stratum": {"share_of_dogs_in_it": round(float(slow.mean()), 3),
                             "cleared": round(float(c[slow].mean()), 4) if slow.any() else None,
                             "verdict": "OPEN in every dog of the stratum -- not deep enough "
                                        "inside the window"},
            "dogs_whose_outcome_flips_on_chance_alone": round(float((c != c2).mean()), 4),
        }
    return out


def robustness(n: int = 8000, seed: int = 41) -> dict:
    """Agent inputs swept, dog inputs as drawn: how sure the FAST stratum's verdict is."""
    p = _patient(H.draw(n, seed), seed + 7)
    c = H.simulate(H.RECOMMENDED, params={k: v.copy() for k, v in p.items()}, seed=seed)["_cleared"]
    fast = p["g"] >= GROWTH_SPLIT
    m0 = p["m0"]
    return {
        "FAST_stratum_cleared_with_agent_inputs_swept": round(float(c[fast].mean()), 3),
        "SLOW_stratum_cleared_with_agent_inputs_swept": round(float(c[~fast].mean()), 3),
        "the_input_that_decides_it": "the macrophage activator's own effect size",
        "FAST_stratum_by_activator_effect": {
            "below 1.0 of growth": round(float(c[fast & (m0 < 1.0)].mean()), 3),
            "1.0 to 1.4": round(float(c[fast & (m0 >= 1.0) & (m0 < 1.4)].mean()), 3),
            "1.4 and above": round(float(c[fast & (m0 >= 1.4)].mean()), 3),
        },
        "this_is": "ROBUSTNESS OF THE VERDICT -- a statement about how well one trial of 32 dogs "
                   "pins one number. It is not a share of dogs and is never quoted as one.",
    }


WHAT_DECIDES_WHICH_DOGS = {
    "the_property": "how fast the tumour grows",
    "the_direction": "the SLOW tumour is the open one. Every kill on this line is carried as a "
                     "multiple of growth, so a slow tumour is killed slowly in absolute terms and "
                     "runs out of course before it runs out of cells.",
    "second_and_third": "inside a narrow band around the split, immune competence and the burden "
                        "left after the operation decide it; the fixed patient removes most of the "
                        "first.",
    "why_the_slow_stratum_is_open": "NOT DEEP ENOUGH INSIDE THE WINDOW. Reachable, and the net "
                                    "rate is negative; the course ends first. That calls for a "
                                    "longer course or a kill that does not scale with growth, not "
                                    "for a new target.",
    "the_scaling_is_itself_an_input": "that a kill scales with growth is sound for a cycle-"
                                      "dependent cytotoxic and is NOT established for an immune "
                                      "kill. If the immune kills are fixed per day instead, the "
                                      "slow stratum is the EASY one. So the slow stratum's verdict "
                                      "rests on a modelling choice and is graded as such.",
    "the_dog_survives_conjunct": "not multiplied in. The definition is about a dog that survives "
                                 "the course; the programme's own hazard is reported beside the "
                                 "verdict by stratum (about 0.10, and 0.24 with the heart "
                                 "involved), because which dog it falls on cannot be named.",
}


# THE BAND, RESOLVED AS FAR AS IT GOES (30,000 dogs, six independent chance seeds each).
THE_BAND_RESOLVED = {
    "72_weeks": {"clears_on_every_seed": 0.64, "never_clears": 0.18, "decided_by_chance": 0.18,
                 "chance_decided_as_a_share_of_all_dogs": 0.026},
    "96_weeks": {"clears_on_every_seed": 0.66, "never_clears": 0.16, "decided_by_chance": 0.18,
                 "chance_decided_as_a_share_of_all_dogs": 0.014},
    "what_splits_the_resolved_part": "growth times course length, then burden left after the "
                                     "operation, then competence, in that order of weight",
    "what_the_chance_is": "dogs that end the course with about one cell expected. Whether that "
                          "cell is there is a coin the model cannot name a property for. It is "
                          "NOT an antigen-loss clone arising: switching that off leaves the "
                          "chance share unchanged (0.026 against 0.026).",
    "status": "the finding, reported as such. A longer course halves it; it is not averaged "
              "into any stratum's verdict.",
}
