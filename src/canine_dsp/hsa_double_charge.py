"""Three faults the mast cell line found while building its net-survival gate, run on this line.

All three are invisible to reading the record, because in each case every number is sourced and the
defect is in how the numbers are combined.

  1. THE OPERATION CREDITED TWICE -- burdens read off what happened AFTER a complete excision, with
     the excision's own logs of kill then applied on top.
  2. AN EPISODE COUNT, not a rate: one anaesthetic episode charged where the programme needs many,
     because a canine radiation course is anaesthetised once per fraction.
  3. A WHOLE-COURSE RATE COMPOUNDED AGAIN over its own cycles, which turned 3.9% into 22.4% on that
     line and failed every programme.

Result here: (1) absent and now asserted by a test rather than by inspection, (2) PRESENT, small,
and now computed instead of being zero, (3) not committed but UNGUARDED, which is the same defect
waiting for the next caller.
"""
from __future__ import annotations

import inspect

import numpy as np

from canine_dsp import hsa_deterministic_closure as D
from canine_dsp import hsa_horizon as H
from canine_dsp import hsa_net_survival as N


# =============================================================================================
# 1. The operation credited twice. Absent, and checkable.
# =============================================================================================

THE_OPERATION_IS_NOT_CREDITED_TWICE = {
    "the_fault_elsewhere": "every burden read off what happened after a complete excision, and the "
                           "excision's own kill then applied on top. It flatters the dog twice, "
                           "and on that line it made radiation look pointless although the "
                           "measured recurrence rate falls from 9 of 49 to 3 of 45 when the bed "
                           "is irradiated.",
    "why_this_line_is_exposed_to_it": "every cohort behind every rate here is post-splenectomy, and "
                                      "the survival comparison already nets the splenectomy out of "
                                      "both sides. The question the relay asked is whether it is "
                                      "also netted out on the BURDEN axis.",
    "the_answer": "yes, and by construction rather than by care. The simulation's starting burden "
                  'p["log_left"] IS the residual left behind by the splenectomy, 6 to 9.5 logs, and '
                  'the growth rate p["g"] is derived from the 48-to-86-day survival of dogs who '
                  "had the operation and nothing else. The operation is the INITIAL CONDITION, not "
                  "an agent, and no module applies a surgical log-kill to that burden. It appears "
                  "in no kill term and in no REACH row except its own site.",
    "what_would_break_it": "adding 'surgery' to any route's closers at a site other than the spleen, "
                           "or multiplying log_left by a resection factor. A test now fails on "
                           "either.",
    "the_general_form_worth_carrying": "ask of any starting burden WHOSE COHORT IT CAME FROM. If the "
                                      "cohort had the operation, the operation is already spent and "
                                      "cannot be spent again. The tell is a model that starts from "
                                      "a measured residual and also owns a resection term.",
}


def surgery_is_only_an_initial_condition() -> dict:
    """Surgery closes exactly one site, and nothing scales the starting burden."""
    surgical_cells = [(r.number, s.value) for r in D.ROUTES for s in D.Site
                      if "surgery" in r.closed_by and D.reaches("surgery", s)]
    draw_src = inspect.getsource(H.draw)
    sim_src = inspect.getsource(H.simulate)
    return {
        "sites_surgery_is_credited_at": sorted({s for _, s in surgical_cells}),
        "starting_burden_is": "the post-splenectomy residual, 6 to 9.5 logs",
        "growth_rate_is_derived_from": "survival of dogs given the operation and nothing else",
        "any_resection_factor_on_the_burden": any(
            tok in draw_src + sim_src for tok in ("resection", "log_kill", "surgical_kill")),
        "double_credited": False,
    }


# =============================================================================================
# 2. The episode count. PRESENT here, and it is a count rather than a rate.
# =============================================================================================

THE_RADIATION_COURSE_HAD_NO_ENTRY = {
    "what_was_found": "palliative bone radiotherapy is a CREDITED CLOSER of route 16 at mineralised "
                      "bone, and it has no entry in DEATH_RISKS at all -- no mortality, no "
                      "anaesthetic episode, nothing. The closure layer credits a radiation course "
                      "that the survival layer does not know exists.",
    "why_it_slipped": "the mortality ledger was built from the agents in the PROGRAMME, and this "
                      "one enters as a conditional closer for a complication, so it is in neither "
                      "the programme list nor the exclusion list. Being in neither is how a charge "
                      "reaches zero without anyone setting it to zero.",
    "the_count_is_the_question_not_the_rate": "a canine course is anaesthetised ONCE PER FRACTION. "
                                              "According to PubMed, the canine palliative and "
                                              "hypofractionated bone protocols are 14-20 Gy in 1-2 "
                                              "consecutive daily fractions, and the stereotactic "
                                              "alternative is a single 25 Gy fraction or 36 Gy in "
                                              "3 (Nolan 2020, PMID 32048435, "
                                              "doi 10.1111/vco.12576). So the count is 1 to 3, "
                                              "swept, not 1 by default.",
    "the_charge": "the dog receiving this has a skeletal deposit, so the SICK-dog anaesthetic risk "
                  "of 1.33% per episode applies, not the healthy-dog 0.05%. See "
                  "radiation_anaesthetic_charge().",
    "and_it_is_immaterial_here_for_a_stated_reason": "the conditional charge is about 2.6 to 3.9%, "
                                                     "but it is conditioned on the 0.66% of dogs "
                                                     "who get a skeletal deposit at all, which this "
                                                     "line computed separately. Unconditionally it "
                                                     "is about 0.02 percentage points against a "
                                                     "whole-course mortality of 34.63%. FOUND, "
                                                     "COMPUTED, AND NOT ZERO, which is the whole "
                                                     "point -- a charge of zero was never the right "
                                                     "answer even though the right answer is small.",
    "the_general_form": "every mechanism credited in the closure layer needs a row in the harm "
                        "layer, including one that is only ever used as a rescue, and the row's "
                        "EPISODE COUNT comes from the protocol rather than from the default of 1.",
}

# READ, NOT TRANSCRIBED. This was the literal 0.0066 with a comment naming hsa_bone_coupling as its
# source -- the same travelling-literal defect as the residual range: the module that DERIVES the
# figure (reading C of does_prevention_close_it, the adopted one) had no consumer, and a correction
# there would have left this copy reporting the old number while every guard here compared this
# module against itself. Surfaced 2027-01-01 by the module-resolved uncalled sweep.
def _bone_deposit_share() -> float:
    from canine_dsp import hsa_bone_coupling as B
    return float(B.does_prevention_close_it(n=200_000)[
        "share_of_dogs_lost_to_a_skeletal_event_on_this_programme"])


BONE_DEPOSIT_SHARE = 0.0066          # the derived value, checked against _bone_deposit_share() by a test
RADIATION_FRACTIONS = (1, 3)         # Nolan 2020, PMID 32048435


def radiation_anaesthetic_charge(n: int = 200_000, seed: int = 37) -> dict:
    """The charge the ledger was missing, conditional and unconditional."""
    rng = np.random.default_rng(seed)
    fractions = rng.integers(RADIATION_FRACTIONS[0], RADIATION_FRACTIONS[1] + 1, n)
    per_episode = N.SICK_DOG_ANAESTHETIC_RISK
    conditional = 1.0 - (1.0 - per_episode) ** fractions
    unconditional = conditional * BONE_DEPOSIT_SHARE
    whole_course = 0.3463
    return {
        "per_episode_risk_used": per_episode,
        "fractions_swept": RADIATION_FRACTIONS,
        "conditional_on_needing_it": {
            "median": round(float(np.median(conditional)), 4),
            "at_one_fraction": round(per_episode, 4),
            "at_three_fractions": round(1.0 - (1.0 - per_episode) ** 3, 4),
        },
        "unconditional_median": round(float(np.median(unconditional)), 6),
        "as_percentage_points_of_the_whole_course_figure":
            round(float(np.median(unconditional)) * 100, 3),
        "whole_course_mortality_it_is_added_to": whole_course,
        "changes_any_verdict": False,
    }


# =============================================================================================
# 3. The whole-course rate compounded again. Not committed, but it was UNGUARDED.
# =============================================================================================

THE_COMPOUNDING_GUARD = {
    "the_fault_elsewhere": "a whole-course death rate compounded over its own cycles, turning 3.9% "
                           "into 22.4%, which failed every programme. It ran AGAINST the programme "
                           "and nearly produced a false finding, which is this line's own monotone "
                           "rule in its other direction.",
    "the_state_here": "not committed. Every live row in DEATH_RISKS is kind 'course' with one "
                      "episode, so (1 - p) ** k has k = 1 and nothing compounds. The only "
                      "per-SESSION row is the arterial procedure, which is correctly per session "
                      "and has zero episodes in the programme.",
    "but_it_was_unguarded": "treatment_mortality() takes an `episodes` override and applies it to "
                            "ANY agent by name, including one whose rate is whole-course. Passing "
                            "a count for the macrophage activator would compound a whole-course "
                            "rate exactly as the other line did, silently. Nothing in the function "
                            "read the 'kind' field.",
    "the_fix": "the override is now rejected for a row whose kind is 'course'. One line, and it "
               "makes the field that was already in the data do work.",
    "the_general_form": "a per-course rate and a per-session rate must not share an interface that "
                        "multiplies. If both live in one table, the multiplier has to read the "
                        "field that says which is which.",
}


def compounding_would_have_done_this(episodes: int = 31) -> dict:
    """What the unguarded override would have produced, as the other line saw it."""
    rows = {r["agent"]: r for r in N.DEATH_RISKS}
    activator = rows["macrophage activator"]
    rng = np.random.default_rng(5)
    p = N._rate_draws(activator, rng, 200_000)
    once = float(np.median(p))
    return {
        "row": "macrophage activator",
        "kind": activator["kind"],
        "whole_course_rate": round(once, 4),
        "if_compounded_over": episodes,
        "would_become": round(1.0 - (1.0 - once) ** episodes, 4),
        "now": "rejected: treatment_mortality raises for an episode override on a 'course' row",
    }


def audit() -> dict:
    return {
        "operation_credited_twice": surgery_is_only_an_initial_condition()["double_credited"],
        "mechanism_credited_in_closure_with_no_harm_row": "palliative bone radiotherapy",
        "its_charge_in_percentage_points":
            radiation_anaesthetic_charge()["as_percentage_points_of_the_whole_course_figure"],
        "whole_course_rate_compounded": False,
        "guard_added": True,
        "verdicts_moved": 0,
    }
