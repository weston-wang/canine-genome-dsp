"""What escapes challenge is an input whose effect on the verdict is MONOTONE.

This line produced the first half of the rule ("an input that runs AGAINST the programme does not
get questioned", hsa_stated_vs_consumed). The soft tissue line ran it and returned the mirror
image: two inputs that only ever HELPED, equally unchallenged, one of them an unsourced reduction
in a drug's spread and one converting a DELAY IN RECURRENCE into a REDUCTION as though the two
were the same quantity. Correcting them reversed that line's headline.

So the durable form of the rule is not about direction at all. Nobody argues with a number that is
always doing the same thing to the answer. Conservative and generous are the two ways a number can
be monotone; the defect is the monotonicity, not the sign. My own check as written would not have
caught the soft tissue line's pair, because it looked only for the conservative sign.

THE OPERATIONAL TEST, which is what makes this more than a slogan: for each live input, ask whether
its prior's SUPPORT CROSSES THE NO-EFFECT POINT. A prior that spans no-effect has been challenged
by construction, in every draw, because the model is already being run with the input doing nothing.
A prior bounded away from no-effect asserts a direction, and that assertion needs its own basis.

This module runs that test over this line's live inputs, in both directions.
"""
from __future__ import annotations

import sys
import types

import numpy as np

from canine_dsp import hsa_horizon as H


THE_RULE = {
    "earlier_form_on_this_line": "a transformation that runs against the programme does not get "
                                 "questioned (hsa_stated_vs_consumed, the U(1.0, 2.0) interaction "
                                 "multiplier that raises every toxicity load).",
    "the_mirror_image_from_the_soft_tissue_line": "two inputs that only ever helped, equally "
                                                  "unchallenged: a drug spread reduction of up to "
                                                  "a quarter with no source at all, and a delay "
                                                  "in recurrence consumed as a reduction. "
                                                  "Correcting them reversed that line's headline "
                                                  "-- grade III spread no longer closes in any of "
                                                  "192 combinations.",
    "the_durable_form": "what escapes challenge is an input whose effect on the verdict is "
                        "MONOTONE. Direction is incidental.",
    "the_operational_test": "does the prior's support cross the no-effect point? If it does, the "
                            "model is already being run with the input doing nothing, in some "
                            "share of every sweep, so the assumption is challenged by "
                            "construction. If it does not, the prior ASSERTS a direction and that "
                            "assertion needs a basis of its own.",
    "why_this_is_not_a_demand_for_symmetric_priors": "a randomised trial that measured a benefit "
                                                     "licenses a prior bounded away from zero. "
                                                     "The test asks for the licence, not for "
                                                     "symmetry.",
}


# =============================================================================================
# The census. Every live input of the ten-year simulation, classified by whether its prior
# crosses no effect. "No effect" differs per input: 1.0 for a multiplier, 0 for a share.
# =============================================================================================

INPUT_CENSUS = (
    {
        "input": 'hsa_horizon.draw p["attribution"]',
        "prior": "a point mass at 1.0 by default; U(0, 1) when draw(attribution='swept')",
        "no_effect_at": "there is no no-effect point: this is not a strength, it is WHICH INTERVAL "
                        "the activator's measured survival gain is attributed to. 1.0 is the 56-day "
                        "dosing window plus swept persistence, 0.0 the whole survival span.",
        "crosses_no_effect": False,
        "direction_on_the_verdict": "favourable, and it is the LARGEST monotone-favourable input on "
                                    "this line by a wide margin: the default sits at the most "
                                    "generous end of its own range, and moving to the other end "
                                    "takes the ten-year figure 0.656 -> 0.139 and the delivered log "
                                    "kill 19.18 -> 2.74.",
        "verdict": "MONOTONE, FAVOURABLE, AND NOW SWEEPABLE. Added 2026-12-31, caught by this "
                   "module's own guard on the night it was written. It is reported at both ends and "
                   "swept rather than silently defaulted, and the conjunction is checked at the "
                   "pessimistic end too (margin +1.0121 against +1.0490, and +0.4984 with the agent "
                   "removed altogether), which is why the route verdict does not depend on it even "
                   "though the ten-year figure depends on little else. "
                   "hsa_delay_to_kill.THE_CORNER_IS_THE_DISAGREEMENT, hsa_log_kill.DELIVERED.",
    },
    {
        "input": 'hsa_horizon.draw p["mix"]',
        "prior": "U(0, 1)",
        "no_effect_at": "0 (winner-takes-all, the two kill arms do not add)",
        "crosses_no_effect": True,
        "direction_on_the_verdict": "monotone favourable in SIZE, but the prior includes the "
                                    "no-addition end, so the run is done both ways",
        "verdict": "CHALLENGED BY CONSTRUCTION",
    },
    {
        # CENSUSED 2027-01-01, after this module's own guard reported it uncensused. It entered when
        # the patient was fixed to a non-large breed and neutered, and no pass had graded it since.
        "input": 'hsa_horizon.draw p["immune_competence"]',
        "prior": "U(1.0, 1.25)",
        "no_effect_at": "0 (no immune response at all); the prior's support does not reach it",
        "crosses_no_effect": False,
        "direction_on_the_verdict": "favourable, and MONOTONE: it multiplies the vaccine kill, the "
                                   "macrophage term and (lever - 1), so every draw raises all three",
        "verdict": "MONOTONE FAVOURABLE AND NOT CHALLENGED BY ANY DRAW. The lower half of the range "
                   "was removed on purpose, because thymic decline starts earlier in large breeds "
                   "and the patient is a non-large breed (Holder 2016 direction). So this input is "
                   "favourable BY THE PATIENT DEFINITION rather than by an assumption, which is the "
                   "honest reading -- but it is the second monotone-favourable input on the line and "
                   "it is named here so it cannot be mistaken for a conservative one.",
    },
    {
        "input": 'hsa_horizon.draw p["brake"]',
        "prior": "U(0.52, 0.66) x U(0, 1)",
        "no_effect_at": "0 (the oral chemotherapy does nothing)",
        "crosses_no_effect": True,
        "direction_on_the_verdict": "favourable",
        "verdict": "CHALLENGED BY CONSTRUCTION, and deliberately: the second uniform honours a "
                   "same-disease negative (Matsuyama 2017, PMID 28892429). Four other modules "
                   "consume it undiscounted and ARE the monotone case -- already named in "
                   "hsa_stated_vs_consumed.THE_BRAKE_IS_CONSUMED_TWO_WAYS.",
    },
    {
        "input": 'hsa_horizon.draw p["chlorambucil_fraction"]',
        "prior": "U(0, 1)",
        "no_effect_at": "0",
        "crosses_no_effect": True,
        "direction_on_the_verdict": "favourable",
        "verdict": "CHALLENGED BY CONSTRUCTION",
    },
    {
        "input": 'hsa_horizon.draw p["tau"] (activator persistence)',
        "prior": "log-uniform 1 to 3,162 days",
        "no_effect_at": "1 day, i.e. the effect is gone almost at once",
        "crosses_no_effect": True,
        "direction_on_the_verdict": "favourable",
        "verdict": "CHALLENGED BY CONSTRUCTION",
    },
    {
        "input": 'hsa_horizon.draw p["m0"] via hr ~ exp(N(-0.80, 0.37)) truncated at 1',
        "prior": "the Vail 1995 sampling distribution, truncated",
        "no_effect_at": "hazard ratio 1",
        "crosses_no_effect": True,
        "direction_on_the_verdict": "favourable",
        "verdict": "CHALLENGED BY CONSTRUCTION, and then some -- the truncation piles 10.3% of the "
                   "corner at exactly hazard ratio 1, which OVER-charges. Already on the record as "
                   "an artefact in hsa_routes.",
    },
    {
        "input": 'hsa_horizon.draw p["loss_rate"] (antigen-loss clone generation)',
        "prior": "log-uniform 1e-9 to 1e-6 per division",
        "no_effect_at": "0 (no invisible clone ever arises)",
        "crosses_no_effect": False,
        "direction_on_the_verdict": "UNFAVOURABLE -- a floor on how fast the programme's blind "
                                    "spot is populated",
        "verdict": "MONOTONE, UNFAVOURABLE, UNCHALLENGED. Harmless in the sense that it can only "
                   "cost the programme, which is exactly why nobody argued with it.",
    },
    {
        "input": 'hsa_horizon.draw p["vaccine"]',
        "prior": "U(0.42, 0.58)",
        "no_effect_at": "0",
        "crosses_no_effect": False,
        "direction_on_the_verdict": "favourable",
        "verdict": "MONOTONE, FAVOURABLE, LICENSED. 0.42 is 1 - 136/235 from the eVim trial's own "
                   "median survivals (PMID 41009669) and 0.58 is the record's 0.030 against its "
                   "0.0515 bar. A measured benefit licenses a prior bounded away from zero; the "
                   "licence is written in hsa_toxicity.EFFECTS.",
    },
    {
        "input": 'hsa_horizon.draw p["block_ratio"]',
        "prior": "U(1.5, 2.6)",
        "no_effect_at": "1.0 (the chemotherapy block buys no time at all)",
        "crosses_no_effect": False,
        "direction_on_the_verdict": "favourable",
        "verdict": "MONOTONE, FAVOURABLE, LICENSED AND CORRECTLY CONVERTED. See "
                   "THE_CONVERSION_THE_OTHER_LINE_GOT_WRONG below: this is the delay-into-rate "
                   "conversion, it is consumed AS A DELAY, and the arithmetic checks out.",
    },
    {
        "input": 'hsa_horizon.draw p["lever"]',
        "prior": "U(1.0, 1.3)",
        "no_effect_at": "1.0",
        "crosses_no_effect": False,
        "direction_on_the_verdict": "favourable, and it can never be anything else",
        "verdict": "MONOTONE, FAVOURABLE, AND THE ONE WITH NO RECORD IN ITS OWN MODULE. This is "
                   "the find of the pass. Detail in THE_LEVER_WITH_NO_RECORD.",
    },
)


# =============================================================================================
# The find. Small, but it is the shape the soft tissue line's first defect had.
# =============================================================================================

THE_LEVER_WITH_NO_RECORD = {
    "what_it_is": 'p["lever"] = rng.uniform(1.0, 1.3) in hsa_horizon.draw, multiplying the '
                  "vaccine's kill while the checkpoint antibody runs. Born in commit 934b563 with "
                  "no comment, and it has carried no comment since.",
    "what_it_asserts": "that adding a microenvironment agent beside the vaccine raises the "
                       "vaccine's effect by 0 to 30% and CANNOT LOWER IT. The floor at exactly "
                       "1.0 is the whole assertion.",
    "is_there_a_basis": "yes, but in another module: hsa_toxicity.EFFECTS['vaccine_levers'] reads "
                        "'multiplier uniform 1.0-1.4 (the graded 0.012/day increment at the top, "
                        "nothing at the bottom); 1.0-1.3 where losartan is dropped.' So the number "
                        "is derived and the floor is deliberate. What is missing is the record "
                        "BESIDE THE CONSUMER -- the same propagation defect this line has now "
                        "found three times, in a module that is read far more often than "
                        "hsa_toxicity.",
    "the_assumption_the_floor_makes": "that releasing a brake cannot blunt the thing it is "
                                      "released beside. That is a mechanistic claim, not a "
                                      "measurement, and it is the kind of claim a monotone prior "
                                      "hides. Checkpoint blockade beside a vaccine has produced "
                                      "no gain in randomised human trials of other diseases, which "
                                      "is a reason a floor BELOW 1.0 is arguable.",
    "but_it_is_not_load_bearing": "measured, not argued. See lever_sensitivity(): over 20,000 "
                                  "draws the recommended schedule clears the tumour in 0.653 of "
                                  "the space as consumed, 0.650 with the lever removed entirely, "
                                  "and 0.652 with the floor dropped to 0.7. The whole input is "
                                  "worth 0.3 of a point, because it acts for 91 days of an 840-day "
                                  "vaccine course.",
    "so_what_changes": "the comment, not the number. Under rule 11 an input that exists, is "
                       "derived and is labelled is not an open gap; what this pass owes is the "
                       "code path and the size, and both are now written.",
    "the_real_divergence_it_exposed": "hsa_toxicity and hsa_forward_path_simulation consume the "
                                      "SAME multiplier over the WHOLE vaccine course, not just "
                                      "the checkpoint window. Applied that way in the live "
                                      "simulation it is worth 0.661 against 0.653 -- still under a "
                                      "point here, but it is one more instance of one stated "
                                      "figure consumed two ways, with the un-windowed consumers "
                                      "the generous ones. Same pattern as the brake.",
}


def lever_sensitivity(n: int = 20_000, seed: int = 41) -> dict:
    """Recompute the ten-year verdict with the monotone multiplier honoured four ways."""
    p = H.draw(n, seed)
    rng = np.random.default_rng(seed + 7)

    def run(mod, lever):
        q = {k: v.copy() for k, v in p.items()}
        if lever is not None:
            q["lever"] = lever
        return mod.simulate(mod.RECOMMENDED, params=q)["tumour_died_out"]

    src = open(H.__file__).read()
    # RE-POINTED 2027-01-01. The patch used to target '(p["lever"] if ...)'; the expression became
    # '(lever if ...)' when the competence prior was scaled into a local, so this guard had been
    # failing ever since. It is keyed on SOURCE TEXT, which this project's own rule says a guard
    # must not be -- recorded here rather than papered over, because the counterfactual it tests
    # (the lever applied for the whole course instead of the checkpoint window) has no declared
    # field to key on yet.
    alt_src = src.replace('(lever if BLOCK_DAYS <= t < chk_end else 1.0)', 'lever')
    assert alt_src != src, "the windowed application moved again; re-point this patch"
    alt = types.ModuleType("_alt_horizon")
    alt.__file__, alt.__name__ = H.__file__, "_alt_horizon"
    sys.modules["_alt_horizon"] = alt
    try:
        exec(compile(alt_src, H.__file__, "exec"), alt.__dict__)
        out = {
            "as_consumed_windowed_to_the_checkpoint": run(H, None),
            "lever_removed_entirely": run(H, np.ones(n)),
            "floor_dropped_to_0_7": run(H, rng.uniform(0.7, 1.3, n)),
            "applied_over_the_whole_vaccine_course": run(alt, None),
        }
    finally:
        sys.modules.pop("_alt_horizon", None)
    out["spread"] = round(max(out.values()) - min(out.values()), 4)
    out["reading"] = ("the monotone multiplier is worth under one point of the ten-year verdict "
                      "however it is honoured, so it is named rather than changed")
    return out


# =============================================================================================
# The conversion the other line got wrong. Worth writing out, because the arithmetic is the
# whole of the defence and it takes two lines.
# =============================================================================================

THE_CONVERSION_THE_OTHER_LINE_GOT_WRONG = {
    "the_defect_there": "a delay in recurrence consumed as a reduction, as though the two were the "
                        "same quantity.",
    "where_this_line_does_the_same_conversion": "twice. The oral-chemotherapy brake is 0.52-0.66 "
                                                "'from 178 days to relapse against 60-86 "
                                                "untreated', and the chemotherapy block is a time "
                                                "ratio of 1.5-2.6 from the disease-free intervals.",
    "why_the_brake_conversion_is_sound": "under exponential growth to a fixed lethal burden the "
                                         "time to that burden is inversely proportional to the "
                                         "rate, so a delay ratio R becomes a rate reduction of "
                                         "1 - 1/R, not R - 1 and not anything else. 1 - 60/178 = "
                                         "0.663 and 1 - 86/178 = 0.517, which IS the stated "
                                         "0.52-0.66. The range was produced by this conversion "
                                         "rather than asserted beside it.",
    "why_the_block_conversion_is_sound": "it is never converted at all. hsa_horizon consumes "
                                        "block_ratio by extending the time to the lethal burden "
                                        "(`log_death - g * (block_ratio * days - BLOCK_DAYS)`) and "
                                        "then back-computing the rate over the 112-day block, so a "
                                        "delay stays a delay and the growth rate cancels out of "
                                        "the comparison.",
    "the_check_anyone_can_rerun": "conversion_arithmetic() recomputes both ends from the published "
                                  "medians and asserts they reproduce the stated range.",
    "the_general_point": "a delay-to-rate conversion is legitimate and has exactly one correct "
                         "form. The way to audit one is not to object to it but to recompute it "
                         "from the published medians, which takes one line.",
}


def conversion_arithmetic() -> dict:
    """Recompute the brake range from the published medians, as 1 - 1/R."""
    treated = 178.0
    ends = {"untreated_60_days": 1.0 - 60.0 / treated, "untreated_86_days": 1.0 - 86.0 / treated}
    lo, hi = round(min(ends.values()), 2), round(max(ends.values()), 2)
    return {
        "recomputed": {k: round(v, 4) for k, v in ends.items()},
        "rounded_range": (lo, hi),
        "the_range_the_records_state": (0.52, 0.66),
        "reproduces": (lo, hi) == (0.52, 0.66),
        "form_used": "1 - 1/R for exponential growth to a fixed burden",
    }


def monotone(favourable: bool | None = None) -> list:
    """Every input whose prior does not cross its no-effect point."""
    rows = [r for r in INPUT_CENSUS if not r["crosses_no_effect"]]
    if favourable is None:
        return rows
    want = "favourable" if favourable else "UNFAVOURABLE"
    return [r for r in rows if r["direction_on_the_verdict"].startswith(want)]


def audit() -> dict:
    return {
        "inputs_censused": len(INPUT_CENSUS),
        "challenged_by_construction": sum(1 for r in INPUT_CENSUS if r["crosses_no_effect"]),
        "monotone": len(monotone()),
        "monotone_favourable": len(monotone(True)),
        "monotone_unfavourable": len(monotone(False)),
        "monotone_and_unrecorded_in_its_own_module": [r["input"] for r in INPUT_CENSUS
                                                      if "NO RECORD" in r["verdict"]],
        "verdict_moves_by": "under one point, whichever way the one unrecorded monotone input is "
                            "honoured",
        "the_conversion_check": conversion_arithmetic()["reproduces"],
    }
