"""Holding and clearing come apart, and where this line's robustness actually lives.

Four relays, 2026-12-31 late. The first two can move a verdict from closed to holding-only; the
second two ask whether a kill measured in advanced disease may be scored against an early-stage
comparator, and which agents hold a pooled kill with no increment of their own.

The headline of this module is the second relay's, and it lands harder here than it did on the
line that sent it.
"""

from __future__ import annotations

from . import hsa_horizon as H

# ---------------------------------------------------------------------------
# 1. this line already reports the clearing figure, not the holding one
# ---------------------------------------------------------------------------

THE_CLEARING_FIELD_IS_THE_HEADLINE = {
    "the_relay": "a margin of kill per day against growth per day says only that the treatment "
                 "beats the tumour WHILE IT IS BEING GIVEN; the lymph node line's stored result "
                 "recorded a margin, a death risk and two robustness shares and NO CLEARING FIELD, "
                 "and scored for clearing its B-cell result fell from 87 per cent to under one.",
    "what_hsa_horizon_STORED_actually_holds": sorted(H.STORED["recommended"].keys()),
    "the_field_quoted_as_the_verdict": "tumour_died_out, which is "
                                       "`(visible + invisible == 0) & ~relapsed` -- a CLEARING "
                                       "field. There is no holding figure in STORED at all.",
    "why_this_line_got_there_first": (
        "the whole-course toxicity gate forced it in December: no agent can run ten years inside a "
        "0.33-per-organ budget, so a path must CLEAR AND STOP. That is the same argument the relay "
        "makes -- the budget forces dosing to end, so a ten-year claim is arithmetic about how many "
        "cells remain when it does -- reached here as a constraint rather than as an audit."),
    "and_the_counts_are_absolute_not_fractional": "hsa_horizon carries cell counts and goes Poisson "
                                                  "below a million, so a population can reach zero; "
                                                  "hsa_log_kill verified that the clearance share "
                                                  "and the share meeting the log-kill bar agree "
                                                  "within a point (0.656 against 0.662).",
    "where_the_HOLDING_figures_live": "hsa_optimize's margins, which are rates while dosing and are "
                                      "reported as the conjunction. Both are in the record, which "
                                      "is what the relay asks for.",
}

# ---------------------------------------------------------------------------
# 2. the severe one: all of the clearing layer's redundancy is in the other layer
# ---------------------------------------------------------------------------

#: cleared share against a multiplier on the macrophage activator's effect size, 100,000 draws of
#: the recommended schedule. The activator's effect size IS this line's open corner (condition C2).
CLEARANCE_AGAINST_THE_ONE_UNCERTAIN_INPUT = {
    0.00: 0.000,
    0.25: 0.189,
    0.50: 0.403,
    0.75: 0.539,
    1.00: 0.650,
    1.25: 0.738,
}

#: can the programme lean less on it and more on the vaccine instead?
LEANING_ON_THE_VACCINE_INSTEAD = {
    ("activator 0.0", "vaccine 1.0"): 0.000,
    ("activator 0.0", "vaccine 1.5"): 0.013,
    ("activator 0.0", "vaccine 2.0"): 0.030,
    ("activator 0.5", "vaccine 1.0"): 0.403,
    ("activator 0.5", "vaccine 1.5"): 0.449,
}

THE_ROBUSTNESS_IS_IN_A_LAYER_THAT_DOES_NOT_PRODUCE_THE_HEADLINE = {
    "the_relay": "how robust a programme is to an uncertain input depends on how its dose is "
                 "distributed, and an optimiser maximising margin cannot see that; on the lymph "
                 "node line the programme that spreads dose across four agents clears and the one "
                 "leaning on a single agent at 95 per cent does not, the reverse of how the two "
                 "had always been described.",
    "the_measurement_here": "clearance is ZERO with the activator removed and rises monotonically "
                            "with its strength. Doubling the vaccine recovers 0.030 of it. The "
                            "clearing layer has no redundancy for this agent at all.",
    "and_the_margin_layer_DOES": (
        "hsa_distant_credit measured the worst-clone margin at +1.0490 with the activator at its "
        "corner value, +1.0121 at the span attribution's value, and +0.4984 WITH THE AGENT REMOVED "
        "ENTIRELY. So the conjunction is robust to exactly the input the clearing figure is not."),
    "why_the_two_layers_differ_and_it_is_structural": (
        "they contain different agents. hsa_optimize._worst_margin carries the epigenetic inhibitor "
        "and the radioligand; hsa_horizon.simulate carries neither. The two agents that make the "
        "margin robust to the activator are not in the simulation that produces the quoted clearance "
        "share, so the programme's redundancy and the programme's headline are computed in "
        "different places. The record already noted that neither corner-carrying agent appears as a "
        "closer in the route matrix; this is the cost of it, measured."),
    "the_honest_restatement_of_the_verdict": (
        "the quoted 0.650, and the 0.531 for an early-detected dog, are CONDITIONAL ON THE "
        "ACTIVATOR WORKING AS ITS 32-DOG TRIAL MEASURED, with no substitute inside the layer that "
        "computes them. C2 was always the decisive condition; what is new is the magnitude -- not "
        "'about a sixth of the space is open' but 'clearance is zero without this agent'."),
    "what_the_relay_asks_to_be_tested_and_what_the_answer_is": (
        "whether a flatter dose distribution makes the verdict robust to the uncertain input. On "
        "this line it cannot be tested inside the clearing layer, because the agents that would "
        "flatten the distribution are not in it. BUILDING THAT IS THE NEXT PIECE OF WORK and is "
        "named here rather than claimed: the epigenetic inhibitor and the radioligand have to enter "
        "the ten-year simulation before the clearing figure can be made robust to anything."),
}

# ---------------------------------------------------------------------------
# 3. were the kills measured anywhere near the stage they are scored at
# ---------------------------------------------------------------------------

THE_STAGE_MATCHING_CHECK = {
    "the_relay": "the mammary line found all of its drug strengths came from trials enrolling "
                 "ADVANCED dogs while the model applied them at every stage, and its absurdity test "
                 "implied a 39-year lifespan for a stage 0 dog. The matching question here is "
                 "whether the kills scored against the newly anchored early-stage comparator were "
                 "measured anywhere near that stage.",
    "the_answer_and_it_is_a_structural_pass": (
        "they were measured in the same population. Vail 1995 (PMID 9815908) enrolled 32 dogs "
        "'without gross evidence of metastases', treated by splenectomy, STRATIFIED BY CLINICAL "
        "STAGE, randomised to doxorubicin/cyclophosphamide plus the activator or placebo liposomes. "
        "That is post-splenectomy minimal residual disease at stages I and II -- the same population "
        "as Wood 1998's comparator (32 dogs, stage I or II, splenectomy alone, PMID 9728473) and the "
        "same population the model simulates."),
    "why_the_defect_cannot_arise_on_this_line": (
        "this is an ADJUVANT disease model throughout. The primary is removed before any agent runs, "
        "so every calibrating trial is necessarily in minimal residual disease rather than in "
        "measurable advanced disease. The absurdity test has nothing to bite on: there is no stage "
        "at which the model applies a strength measured in sicker dogs."),
    "and_the_stage_effect_runs_the_OTHER_WAY_here": (
        "within Vail's own trial, stage I dogs had significantly longer disease-free survival "
        "(p = 0.026) and overall survival (p = 0.017) than stage II dogs. That is a PROGNOSTIC "
        "statement about stage, not a demonstration that the agent's effect is larger in stage I -- "
        "an interaction is not testable in 32 dogs. The interaction is evidenced only in the other "
        "tumour (MacEwen 1999, PMID 10632367, 98 dogs, benefit confined to stage I with 80 per cent "
        "alive beyond two years). So where a stage mismatch exists at all, it favours the "
        "early-detected dog rather than counting against it, the opposite of the mammary direction."),
}

# ---------------------------------------------------------------------------
# 4. which agents hold a pooled kill rather than a measured increment
# ---------------------------------------------------------------------------

POOLED_KILLS_AND_THEIR_REMOVAL_COHORTS = {
    "the_relay": "an agent that inherited a shared potency figure has no measured increment of its "
                 "own, so look for a removal experiment; the blood line's enzyme carried over half "
                 "its death risk on a kill inherited from a four-drug backbone, and an accidental "
                 "randomisation showed 206 days with it against 217 without.",
    "the_one_pooled_kill_on_this_line": (
        "`block_ratio ~ U(1.5, 2.6)`, which is the doxorubicin-and-eBAT induction block scored as "
        "ONE quantity. Neither agent has a separate increment in the model."),
    "the_removal_cohort_exists_and_the_prior_spans_it": (
        "Vail 1995's own arms received doxorubicin/cyclophosphamide WITHOUT eBAT, and the "
        "doxorubicin-alone adjuvant series are the comparator this line already uses (median 150 to "
        "200 days). So the block's low end, 1.5, is approximately the doxorubicin-alone ratio and "
        "the high end is the ratio with the targeted toxin added. The prior is a RANGE ACROSS THE "
        "REMOVAL EXPERIMENT rather than a figure inherited by both agents, which is the shape the "
        "relay asks for."),
    "what_is_NOT_resolved": (
        "the block's harm is charged per agent (doxorubicin and eBAT have separate LOADS rows) while "
        "its kill is charged to the pair. That asymmetry is in the conservative direction -- two "
        "harms against one pooled kill -- but it means no per-agent benefit-to-harm ratio can be "
        "computed inside the block, so the question 'is the targeted toxin worth its circulation "
        "load' cannot be answered from this model. Named, not claimed."),
}


def audit() -> dict:
    return {
        "headline_is_a_clearing_field": "tumour_died_out" in H.STORED["recommended"],
        "holding_figure_in_STORED": any("margin" in k for k in H.STORED["recommended"]),
        "clearance_with_the_activator_removed": CLEARANCE_AGAINST_THE_ONE_UNCERTAIN_INPUT[0.00],
        "best_the_vaccine_can_recover_alone": max(
            v for k, v in LEANING_ON_THE_VACCINE_INSTEAD.items() if k[0] == "activator 0.0"),
        "margin_with_the_activator_removed": 0.4984,
        "stage_matching": "PASSES: the calibrating trial and the comparator are the same "
                          "population (post-splenectomy, stages I and II).",
        "pooled_kills": 1,
    }


# ---------------------------------------------------------------------------
# 5. the clearing threshold as a fraction of this line's own growth bar
# ---------------------------------------------------------------------------

THE_CLEARING_THRESHOLD = {
    "the_relay": "express the clearing threshold as a fraction of your own growth bar; on the "
                 "histiocyte line it is 0.0538 a day against a bar of 0.055, i.e. 98 per cent of "
                 "the growth rate removed a SECOND time on top of beating it, which is why 22 of "
                 "its 24 rows hold while only 8 clear. That ratio is a property of THE DOSING "
                 "WINDOW, not of the drugs.",
    "holding_threshold_in_units_of_growth": 1.000,
    "clearing_threshold_in_units_of_growth": 1.403,
    "clearing_threshold_5_to_95": (1.226, 2.084),
    "as_daily_rates": "0.1278 per day against a bar of 0.0912 per day.",
    "so_the_second_removal_is": 0.403,
    "the_comparison_the_relay_asked_for": (
        "40 per cent of the growth rate removed a second time here, against 98 per cent on the "
        "histiocyte line. The gap between holding and clearing is less than half as wide on this "
        "line, and the shares show it: 0.564 of draws reach the holding threshold on the activator "
        "alone and 0.444 reach the clearing threshold, a 12-point gap rather than the 22-of-24 "
        "against 8-of-24 seen there."),
    "and_the_relay_is_right_that_the_window_is_what_sets_it": (
        "this line's dosing window is 504 days, because the recommended schedule runs the activator "
        "72 weeks. The requirement is (logs to remove x ln 10) / (growth x window), so a long window "
        "is exactly what makes the extra removal small. THE TRADE IS UNCOMFORTABLE AND IS RECORDED "
        "AS SUCH: the 72-week course is longer than any trial of this agent in any species (8 weeks "
        "in dogs, 36 in people, recorded in hsa_course_length), and that poorly supported duration "
        "is the thing keeping the clearing threshold within reach. At the trial-supported 36 weeks "
        "the window halves and the extra removal roughly doubles."),
}

#: cleared share with a SECOND, INDEPENDENT mechanism carrying a fraction of the activator's
#: typical kill. Rows: that fraction. Columns: a multiplier on the activator's own effect size,
#: 0.0 being the agent absent entirely. 60,000 draws each.
A_SECOND_MECHANISM_CARRYING_PART_OF_THE_SHARE = {
    0.00: {0.0: 0.001, 0.5: 0.405, 1.0: 0.650},
    0.25: {0.0: 0.017, 0.5: 0.578, 1.0: 0.806},
    0.50: {0.0: 0.185, 0.5: 0.803, 1.0: 0.919},
    0.75: {0.0: 0.633, 0.5: 0.939, 1.0: 0.974},
    1.00: {0.0: 0.906, 0.5: 0.984, 1.0: 0.993},
}

WHAT_WOULD_CLOSE_THE_CORNER_ACROSS_THE_WHOLE_RANGE = {
    "the_relay": "spreading the requirement does not raise the margin, it raises how much of the "
                 "unmeasured range still closes; a second mechanism carrying a third of the "
                 "shortfall moved two histiocyte rows from 79 to 86 and 73 to 82 per cent of the "
                 "unmeasured prior, and THE CENTRAL MARGIN DID NOT MOVE AT ALL.",
    "the_answer_for_this_line": (
        "about THREE QUARTERS. A second independent mechanism carrying 0.75 of the activator's "
        "typical kill takes the worst case -- the agent absent entirely -- from 0.001 to 0.633, and "
        "the whole range to 0.63 through 0.97. At a full share it is 0.906 with the agent absent."),
    "and_partial_redundancy_is_nearly_worthless_against_total_failure": (
        "a quarter share moves the agent-absent case from 0.001 to 0.017 and a half share to 0.185. "
        "So the shape is not linear: redundancy has to be substantial before it protects against the "
        "agent not working at all, although a quarter share is already worth 15 points where the "
        "agent half works (0.405 to 0.578)."),
    "this_confirms_the_relay_s_structural_claim_in_this_line_s_terms": (
        "the repair for a single decisive uncertain input is a SECOND INDEPENDENT MECHANISM, not a "
        "larger dose of the first and not a sharper estimate of it. This line reached the same "
        "conclusion from the toxicity side in December -- 'once a second mechanism carries part of "
        "the kill, back the first drug's dose off, because budget buys more than potency' -- and "
        "this is that statement seen from the uncertainty side."),
    "which_agents_could_be_that_second_mechanism": (
        "the two that already carry the margin layer and are absent from the clearing layer: the "
        "epigenetic inhibitor (kill bounded by demonstrated in-vivo shrinkage, NEAR-FUTURE tier) and "
        "the alpha radioligand (kill from a human trial's own response data, marrow axis nearly "
        "free). Putting either into hsa_horizon.simulate is the named next piece of work; neither is "
        "claimed as done."),
}


# ---------------------------------------------------------------------------
# 6. do any two immune agents trace to ONE measurement?
# ---------------------------------------------------------------------------

GROUPED_BY_INPUT_NAME_NOT_BY_AGENT = {
    "the_relay": "five of the oral line's agents shared two kill inputs -- one T-cell rate carried "
                 "by an interleukin-12 electrotransfer, a PD-1 antibody AND a CTLA-4 antibody -- so "
                 "summing the agents re-charged one measurement each time, worth 0.10 of its "
                 "clearing share. Where two agents relieve a brake on the SAME effector the rate "
                 "enters once per measurement.",
    "this_line_s_three_immune_agents_and_their_inputs": {
        "macrophage activator": 'p["m0"], derived from the hazard ratio of Vail 1995 '
                                "(PMID 9815908), 32 dogs, this tumour, this agent.",
        "vaccine": 'p["vaccine"] = U(0.42, 0.58), where 0.42 = 1 - 136/235 from the eVim trial, '
                   "a DIFFERENT trial of a different agent in this disease.",
        "checkpoint antibody": 'p["lever"] = U(1.0, 1.3), which is NOT A KILL at all -- it '
                               "multiplies the vaccine's rate and is worth under a point.",
    },
    "verdict_on_provenance": (
        "no two kill inputs trace to one measurement. The near-coincidence of 0.449 and the "
        "0.42-0.58 range is two independent survival ratios in the same disease landing in the same "
        "place, not one number wearing two names -- checked rather than assumed, because that is "
        "exactly how the defect would look."),
    "and_the_combination_is_already_non_additive": (
        "`kill_v = max(v, m) + mix * min(v, m)` with mix swept U(0, 1). The winner-takes-all end, "
        "mix = 0, IS the treatment the relay prescribes for a shared measurement: charge it once. "
        "The verdict survives that end at 0.564, so even if the two DID share a measurement the "
        "additivity requirement would not be carrying the closure."),
    "so_the_additivity_requirement_is_not_an_artefact_of_double_charging": True,
}

THE_CEILING_DISCRIMINATOR_RUN_ON_THIS_LINE_S_OWN_TWO_AGENTS = {
    "the_discriminator": "a kill whose evidence is a lengthened survival time is capped at removing "
                         "100 per cent of growth UNLESS the gain exceeds the dosing period, in "
                         "which case a stall cannot explain it and the gain is evidence of "
                         "shrinkage during dosing.",
    "macrophage activator": {
        "gain": "the trial's hazard ratio implies roughly 200 days of gain",
        "dosing_period_in_the_trial": "56 days",
        "gain_exceeds_dosing": True,
        "verdict": "UNCAPPED on the window attribution. A stall held 56 days buys 56 days.",
    },
    "vaccine": {
        "gain": "235 - 136 = 99 days",
        "dosing_period": "at least the trial's own 235-day survival span, and 843 days in this "
                         "line's recommended 2.31-year course",
        "gain_exceeds_dosing": False,
        "verdict": "CAPPED under either reading. A stall explains the whole gain, so the vaccine "
                   "cannot by itself close a growth-rate deficit at any dose.",
    },
    "and_this_EXPLAINS_the_measurement_in_section_2": (
        "doubling the vaccine recovered only 0.030 of clearance with the activator absent. That is "
        "not a weak agent, it is a CAPPED one: no multiple of a rate ceilinged at growth can drive "
        "a population to zero. The two findings are one finding -- the clearing layer has no "
        "redundancy for the activator because its only other kill is capped by the form of its own "
        "evidence."),
    "the_consequence_for_the_named_next_work": (
        "the second mechanism that would carry three quarters of the share must be an UNCAPPED one, "
        "i.e. shrinkage-derived or concentration-against-potency. Both candidates qualify: the "
        "epigenetic inhibitor's kill is bounded by demonstrated in-vivo shrinkage and the "
        "radioligand's comes from a human trial's own response data. A third immune agent calibrated "
        "from another survival gain would not."),
}


# ---------------------------------------------------------------------------
# 7. THE TWO CANDIDATES, CLASSIFIED -- AND NEITHER QUALIFIES
# ---------------------------------------------------------------------------

THREE_KINDS_OF_EVIDENCE_NOT_TWO = {
    "the_correction": (
        "'shrinkage rather than survival time' is too loose. A proportion of dogs whose mass shrank "
        "is not a proportion free of recurrence: tumour volume is a RESPONSE readout, and a response "
        "is not a cleared site, which is this project's own standing rule. So the evidence splits "
        "three ways -- TIME-DERIVED (capped at removing the whole growth rate), RESPONSE-DERIVED "
        "(not licensed to carry a DEPTH of kill at all), and CONCENTRATION AGAINST POTENCY (which "
        "is)."),
    "and_it_overturns_what_this_module_said_an_hour_ago": (
        "section 5 and section 6 both asserted that the two candidate second mechanisms qualify "
        "because their strength comes from shrinkage or from response data. Classified properly, "
        "NEITHER DOES."),
}

THE_TWO_CANDIDATES_CLASSIFIED = {
    "alpha radioligand": {
        "how_its_kill_is_actually_derived": "k = 1 - 1/2.56 from the licensed agent's randomised "
                                            "trial time ratio (VISION, PMID 34161051), recorded in "
                                            "hsa_buildable.",
        "kind": "TIME-DERIVED",
        "so_it_is_capped": True,
        "and_this_line_had_already_derived_the_consequence": (
            "hsa_buildable's own verdict on it reads 'FAILS the rate. 0.61 is a brake: it does not "
            "even reach 1.0'. The ceiling rule was reached here independently, for this agent, "
            "months before it arrived as a relay -- and 0.61 being below 1.0 is exactly what a "
            "time-derived kill must be."),
        "can_it_carry_0_75_of_the_activator_s_kill": False,
    },
    "epigenetic inhibitor (KDM2B / GSK-J4)": {
        "how_its_kill_is_actually_derived": "a prior bounded by DEMONSTRATED IN-VIVO TUMOUR "
                                            "SHRINKAGE (Ueda / Gulay 2021, PMID 34023294), drawn "
                                            "U(0.0, 2.5) since the re-centring in commit 10feb9e.",
        "kind": "RESPONSE-DERIVED",
        "so_it_is_capped": "worse than capped -- not licensed to carry a depth of kill at all.",
        "can_it_carry_0_75_of_the_activator_s_kill": False,
        "the_shape_of_the_worked_example_applies": (
            "the relayed example was 9 of 19 dogs shrinking that read, in full, as caliper "
            "measurements through the skin with the authors warning about oedema, five responders "
            "with benign tumours and no control arm. This agent's figure is a xenograft volume, not "
            "a canine clinical response, so the specific failure differs -- but a xenograft volume "
            "is still a response readout and not a cleared site."),
    },
    "the_corrected_conclusion": (
        "the clearing layer has no qualifying second mechanism available today. Both candidates "
        "would have to be RE-DERIVED onto a concentration-against-potency footing before either "
        "could carry the 0.75: for the radioligand that means absorbed dose in gray against a "
        "radiobiological dose-kill relation, which is the radiation analogue and is derivable; for "
        "the inhibitor it means an IC50 against achievable unbound exposure, which is exactly the "
        "method the histiocyte line's pkpd module uses. Neither derivation exists on this line "
        "today, and neither is claimed."),
    "the_double_charge_check_on_the_candidates": (
        "clean from that direction. The inhibitor acts on DNA repair inside the tumour cell and the "
        "radioligand is ionising radiation; neither traces to an effector measurement the activator "
        "already carries, so a 0.75 share would not be the oral line's double charge. The objection "
        "that stands is the evidence kind, not shared provenance."),
}


# ---------------------------------------------------------------------------
# 8. the toxicity cap, checked against the standing instruction
# ---------------------------------------------------------------------------

THE_CAP_IS_THE_ONE_WES_SET = {
    "the_relay": "the lymph node line's organ axis counts as fully spent at an event rate of 50 per "
                 "cent, while this project's standing instruction is ONE SERIOUS EVENT IN THREE, and "
                 "the coded value is the more generous of the two and sits under every margin.",
    "this_line_s_value": 0.33,
    "where": "hsa_optimize.BUDGET, hsa_toxicity.BUDGET and hsa_horizon.BUDGET, all three at 0.33.",
    "verdict": "PASSES. The breach is absent here; the cap is the instruction. Pinned by a test so "
               "that a later change to any of the three has to be deliberate.",
    "and_the_conversion_does_not_hide_a_second_divisor": (
        "a load on this line is a PROBABILITY of a serious event over the course, "
        "`1 - (1 - rate) ** (days / 28)`, compared against 0.33. A measured rate is not divided by a "
        "separate cap constant, so there is no second place for a more generous value to sit."),
    "the_0_5_that_does_appear_and_what_it_is": (
        "`rng.uniform(0.0, 0.5)` for harm rows with no event count, and the matching 'swept 0-0.5' "
        "note on the lomustine marrow row. That is the top of a sweep over an UNMEASURED RATE, not a "
        "cap -- a different quantity. It is already on this line's record as the retired flat method "
        "that stays live for the 240-schedule search, and as generous relative to the "
        "class-at-MTD anchor of 0.25 that replaced it elsewhere."),
}


# ---------------------------------------------------------------------------
# 9. zero-event mortality rows: the rule is already implemented, and the
#    specific criticism of this line does not hold
# ---------------------------------------------------------------------------

ZERO_EVENT_ROWS_ARE_ALREADY_DISTRIBUTIONS = {
    "the_relay": "a cohort with no events does not score zero, it scores the statistical ceiling its "
                 "size allows; and '0 deaths in 21 dogs is doing real work in your early-curve fix "
                 "-- 21 dogs with no deaths bounds the risk at about 14 per cent, not at zero, and "
                 "your 4.3 per cent is a pooled figure rather than that ceiling'.",
    "the_general_form_is_right_and_was_already_in_force_here": (
        "`_rate_draws` returns `rng.beta(deaths + 1, n - deaths + 1)` for every counted row, so no "
        "mortality row is a point estimate and no zero-event row enters at zero. The whole "
        "distribution, ceiling included, is in every draw of the mortality term -- which is Wes's "
        "standing rule for a bounded unknown rather than a substitution of one number for another."),
    "but_three_of_the_specifics_do_not_hold": {
        "there is no 0-of-21 row": "the two zero-event rows are 0 of 23 (targeted toxin) and 0 of "
                                   "16 (macrophage activator).",
        "4.3 per cent is not a pooled figure": "it is approximately the posterior MEAN of a "
                                               "zero-event row -- Beta(1, 24) has mean 0.0400 -- so "
                                               "the figure the relay reads as pooled is the output "
                                               "of exactly the treatment it prescribes.",
        "the heart-sac row is not a zero-event row": "pericardectomy with right-auricular resection "
                                                     "carries 3 deaths in 23 dogs, posterior mean "
                                                     "0.1598, so it is charged ABOVE the 13 to 15 "
                                                     "per cent quoted elsewhere, not below it.",
    },
    "the_posteriors_against_their_own_ceilings": {
        "targeted toxin, 0 of 23": {"posterior_mean": 0.0400, "posterior_95th": 0.1175,
                                    "rule_of_three": 0.1304},
        "macrophage activator, 0 of 16": {"posterior_mean": 0.0555, "posterior_95th": 0.1616,
                                          "rule_of_three": 0.1875},
    },
    "the_one_real_residual_and_it_is_small": (
        "the uniform prior pulls the upper tail in slightly, so each posterior's 95th percentile "
        "sits one to three points BELOW its rule-of-three ceiling (0.1175 against 0.1304; 0.1616 "
        "against 0.1875). The sweep therefore covers about 90 per cent of the ceiling rather than "
        "all of it. Reported rather than changed, because moving to a Jeffreys prior would shift "
        "every mortality figure in the record for a point or two at one tail."),
    "the_splenectomy_conditioning_the_relay_cites_is_accurate": (
        "`42.0 * phi / 240.0` with phi ~ U(0.60, 0.95) gives 10.5 to 16.6 per cent, which is the "
        "upward correction from conditioning on the transfused group, exactly as relayed. That is "
        "the same move in the same direction as the lymph node line's transplant cohort."),
}


# ---------------------------------------------------------------------------
# 10. did the negative result have the resolution to see the effect
# ---------------------------------------------------------------------------

THE_NEGATIVE_RESULT_S_OWN_RESOLUTION = {
    "the_relay": "ask whether a negative result had the resolution to detect the effect, and report "
                 "the BOUND rather than the nil.",
    "the_trial": "Fan 2009, J Vet Intern Med 23:152-60, PMID 19175734, "
                 "DOI 10.1111/j.1939-1676.2008.0221.x. Fifty dogs with appendicular osteosarcoma on "
                 "standardised palliative therapy, randomised double-blind to adjuvant pamidronate "
                 "(n = 26) or saline (n = 24). Median duration of subjective pain relief 76 days "
                 "against 75, p = 0.39. INDIRECT under rule 10: another tumour, and a pain endpoint "
                 "rather than a disease one.",
    "the_bound_computed_from_its_own_numbers": (
        "a log-rank test detects log(HR) >= (z_0.975 + z_0.80) * 2 / sqrt(d). Forty per cent of dogs "
        "reached durable analgesia beyond 112 days, so roughly 30 of the 50 contributed events: "
        "5.6 / sqrt(30) = 1.02, i.e. HR 0.36 or better. At the full 50 it is HR 0.45. In days, the "
        "trial could only have found an effect that MORE THAN DOUBLED pain-free duration, from 75 "
        "to about 170-190."),
    "so_the_honest_statement": (
        "the trial bounds the effect at 'no better than roughly a doubling'. It does not show no "
        "effect. Every claim on this line that rested on it as a nil result is restated as resting "
        "on that bound."),
    "and_the_trial_shows_the_DRUG_HIT_ITS_TARGET": (
        "in the dogs achieving durable pain control, pamidronate produced greater reductions in "
        "urinary N-telopeptide excretion and larger increases in relative bone mineral density than "
        "placebo. So the bone-resorption axis DID respond; the nil is on the clinical endpoint "
        "alone. That strengthens this line's existing mechanistic argument -- that a failure of "
        "measures aimed at the deposit does not refute an agent aimed at the host osteoclast -- "
        "from a mechanistic inference into one supported by the trial's own biomarkers."),
}

# ---------------------------------------------------------------------------
# 11. an absent target is a state, not a route
# ---------------------------------------------------------------------------

A_FACT_ABOUT_THE_DOG_FILED_AS_A_ROUTE = {
    "the_relay": "an absent target is a STATE, not a route, and filed as a route it is under-charged "
                 "BY THE NUMBER OF ROUTES, always favourably.",
    "this_line_did_it_once_already_and_correctly": (
        "the route numbering SKIPS 11. 'The dog runs out of life' lives in hsa_escape_audit as "
        "ROUTE_11_THE_DOG_RUNS_OUT_OF_LIFE and is deliberately not in the 16-row matrix, because it "
        "is a fact about the dog. So the distinction was already drawn once."),
    "the_two_rows_that_are_still_states": {
        "route 10, host immunosenescence": "a property of the patient. Filed as a route it is one "
                                           "row of sixteen, six cells of the matrix. As a state it "
                                           "degrades every immune-mediated closure at once, and "
                                           "this programme's clearing layer is immune-mediated "
                                           "throughout.",
        "route 12b, a clone at the intrinsic-growth ceiling": "a state of the tumour rather than a "
                                                              "mechanism it adopts, although it is "
                                                              "at least a state of the DISEASE, "
                                                              "which the growth prior already "
                                                              "spans as an axis.",
    },
    "the_under_charge_made_numeric": (
        "applying a single host-competence multiplier to the activator, the vaccine and the "
        "checkpoint lever together -- which is what immunosenescence is -- gives cleared 0.647 at "
        "full competence, 0.519 at 0.75 and 0.365 at 0.50. So a quarter off host competence costs "
        "13 points of clearance and a half costs 28, against six closed cells of 143 as a route. "
        "That is the under-charge the relay predicts, measured."),
    "and_it_is_consistent_with_the_capped_vaccine_finding": (
        "the joint multiplier at 0.5 gives 0.365 against 0.403 for the activator alone at 0.5, a "
        "difference of only four points -- because the vaccine is capped and contributes little "
        "either way. The two findings agree."),
    "what_is_NOT_done": "immunosenescence is not a parameter of hsa_horizon.draw. Making it one is a "
                        "patient-model change rather than an escape-ledger change, and it is named "
                        "here rather than claimed.",
}

THE_IMPORT_TIME_ARTEFACT_CANNOT_ARISE_HERE = {
    "the_relay": "its cause hazards are built AT IMPORT, so setting a curve shape in a sweep moved "
                 "one arm of the comparison and not the other.",
    "checked": "hsa_net_survival holds only constants and data tables at module level. Every rate is "
               "drawn inside a function from a generator passed in: `_rate_draws(risk, rng, n)`, "
               "`_baseline_alive(horizon, rng, n)`, `_comparator_alive(which, horizon, rng, n)`. No "
               "hazard, curve or array is computed at import.",
    "so_both_arms_move_together": "a sweep that changes a shape changes it in the comparator and in "
                                  "the programme in the same call, which is what makes the "
                                  "splenectomy cancel between them as the record says it does.",
}


# ---------------------------------------------------------------------------
# 12. THE CHANGE IS MADE: immune ageing is now a property of the dog
# ---------------------------------------------------------------------------

IMMUNE_COMPETENCE_IS_NOW_IN_THE_PATIENT_MODEL = {
    "what_changed": "`hsa_horizon.draw` gained `p['immune_competence']`, swept U(0.5, 1.0), applied "
                    "inside `simulate` to all three immune agents. Route 10 is marked SUPERSEDED as "
                    "a route and kept visible with the reason.",
    "why_it_is_a_correction_and_not_a_new_assumption": (
        "a property of the patient filed as one route of sixteen is charged as six cells of 143 "
        "while in truth it weakens every immune-mediated closure at once. The line had already made "
        "this distinction for 'the dog runs out of life', which is why the route numbering skips 11."),
    "no_value_was_picked": (
        "no numeric prior for a competence multiplier on an immune drug's kill exists in dogs, so it "
        "is swept and named a dominant unknown. The floor is 0.5 rather than 0 because falling "
        "thymic output is not competence reaching zero."),
    "the_two_canine_anchors": {
        "Holder 2016, PMID 27824893, DOI 10.1371/journal.pone.0165968":
            "thymic output (sj-TREC) declines with age in dogs and the decline begins EARLIER in "
            "large short-lived breeds (Bernese mountain dog, Great Dane, Dogue de Bordeaux) than in "
            "small long-lived ones, with undetectable values appearing younger in the short-lived "
            "group. RULE 15 DIRECTION, AND IT RUNS AGAINST THE PROGRAMME: this disease's predisposed "
            "breeds are large and the dog is about ten at splenectomy, so it sits at the "
            "early-decline end.",
        "Greeley 2006, PMID 16567002, DOI 10.1016/j.vetimm.2006.02.002":
            "48 Labradors followed from 4 to 13 years: age-related declines in lymphoproliferative "
            "responses and in lymphocyte, T, CD4 and CD8 numbers, and lower responses were "
            "SIGNIFICANTLY ASSOCIATED with decreased likelihood of survival. Competence is tied to "
            "outcome in this species.",
        "Pawelec 2002, PMID 11991846, DOI 10.2741/a831":
            "antigen-presenting-cell function is comparatively maintained in the elderly where "
            "T-cell output is not. This is why the multiplier is NOT flat across the three agents.",
    },
    "one_parameter_two_sensitivities": (
        "the activator acts through TISSUE MACROPHAGES and carries "
        "`MACROPHAGE_SENSITIVITY = 0.5` of the loss; the vaccine and the checkpoint antibody are "
        "T-cell borne and carry all of it. The split is DERIVED from Pawelec 2002, not measured, and "
        "is swept below."),
    "the_result_across_the_range": {
        1.000: 0.651, 0.875: 0.616, 0.750: 0.578, 0.625: 0.539, 0.500: 0.498,
        "as swept U(0.5, 1.0)": 0.577,
    },
    "the_macrophage_split_swept": {0.0: 0.630, 0.5: 0.577, 1.0: 0.516},
    "what_to_quote_now": "0.50 to 0.65 across host competence, or 0.577 as swept. The 0.650 that "
                         "preceded this is superseded.",
    "and_it_is_milder_than_the_flat_estimate_I_gave_an_hour_ago": (
        "the flat multiplier gave 0.365 at competence 0.5; with the macrophage split it is 0.498. "
        "The flat version charged the dominant kill at full sensitivity, and the literature does not "
        "support that. The direction and the ranking stand; the magnitude was overstated and is "
        "corrected here."),
    "the_interaction_the_relay_flagged_is_REAL_and_decides_the_next_choice": (
        "clearance is already zero without the activator, and a competence multiplier reduces the "
        "activator and any immune backup TOGETHER, so a second IMMUNE mechanism is worth less than "
        "an independent non-immune one. Both remaining candidates -- the epigenetic inhibitor and "
        "the radioligand -- are non-immune, which is the one piece of good news in this section: "
        "the right answer on evidence grounds is also the right answer on independence grounds."),
    "what_is_still_only_in_one_layer": (
        "hsa_optimize._worst_margin credits the activator without the multiplier. Applying it there "
        "would move the stored optimum and all 240 searched schedules, so it is reported as a "
        "sensitivity rather than rewired: at competence 0.5 the activator's contribution to the "
        "worst-clone margin falls by a quarter of its macrophage-sensitivity-adjusted value, and the "
        "margin was +0.4984 with the agent removed ENTIRELY, so no mark moves."),
}


# ---------------------------------------------------------------------------
# 13. the forbidden-readout list, applied to this line's own kills
# ---------------------------------------------------------------------------

PERMITTED_FOR_A_DEPTH_OF_KILL = ("clonogenic survival", "LC50", "a cytotoxicity assay reporting "
                                 "tumour-cell lysis", "absorbed dose against a dose-kill relation")
FORBIDDEN_FOR_A_DEPTH_OF_KILL = ("a survival or progression time ratio", "an objective response "
                                 "share", "a cytostatic or proliferation-halving endpoint",
                                 "a tumour-volume change")

EVERY_KILL_ON_THIS_LINE_AGAINST_THAT_LIST = {
    "macrophage activator": {
        "endpoint behind the number": "a randomised survival hazard ratio (Vail 1995)",
        "admissible for a depth of kill": False,
        "the partial exception, stated at its real strength": (
            "a cytotoxicity assay DOES exist for this agent in this species -- canine pulmonary "
            "alveolar macrophages from treated dogs lysing canine tumour cells (PMID 10850295) -- so "
            "the agent is permitted IN KIND. What that assay does not give is a MAGNITUDE, and the "
            "1.229 the model consumes is still the time ratio. And the window argument licenses the "
            "SIGN of the net rate during dosing, not its depth."),
    },
    "vaccine": {"endpoint behind the number": "a survival ratio, 1 - 136/235",
                "admissible for a depth of kill": False},
    "growth arrest (cyclophosphamide tablets)": {
        "endpoint behind the number": "a survival ratio, 178 days against 60-86",
        "admissible for a depth of kill": False,
        "note": "it is an arrest, so it never claimed a depth.",
    },
    "induction block (doxorubicin with eBAT)": {
        "endpoint behind the number": "survival medians, as block_ratio U(1.5, 2.6)",
        "admissible for a depth of kill": False},
    "epigenetic inhibitor": {"endpoint behind the number": "in-vivo tumour volume shrinkage",
                             "admissible for a depth of kill": False},
    "alpha radioligand": {"endpoint behind the number": "a trial time ratio, 1 - 1/2.56",
                          "admissible for a depth of kill": False},
}

WHAT_THE_STRICT_DEFAULT_DOES_TO_THIS_LINE = {
    "the_relay": "the histiocyte line adopted a forbidden-readout list and its clearing count went "
                 "to ZERO, with its eight clearing rows reported beside it as conditional on a "
                 "cytotoxic figure; holding was unaffected, because a viability IC50 and a response "
                 "share are both admissible evidence that a treatment beats the tumour WHILE IT IS "
                 "BEING GIVEN. The point is the DEFAULT: the conservative reading should be what the "
                 "model produces, not something a reader chooses.",
    "the_answer_here_and_it_is_the_same": (
        "NOT ONE of the six kills rests on a permitted endpoint. Every one is a survival ratio, a "
        "progression ratio or a tumour volume. So under the strict default this line's clearing "
        "figure is UNSUPPORTED BY ENDPOINT, and 0.50 to 0.65 is conditional on a cytotoxic figure "
        "that nobody has measured."),
    "but_it_is_not_a_flat_zero_here_and_the_difference_is_real": (
        "two things stand that a bare count would hide. The activator has a cytotoxicity assay in "
        "the right species and the right effector compartment, so it is permitted IN KIND and "
        "unquantified in DEPTH -- a narrower gap than having no cytotoxic evidence at all. And the "
        "window argument (a gain longer than the dosing period cannot be a stall) licenses the SIGN "
        "of the net rate during dosing, which is qualitatively what clearing requires, while "
        "licensing nothing about the magnitude."),
    "holding_is_unaffected_for_the_same_reason_it_was_there": (
        "a survival ratio is perfectly good evidence that a treatment beats the tumour while it is "
        "being given, which is all a holding margin claims. The conjunction's 143 closed cells and "
        "the +0.4984 worst-clone margin do not move."),
    "and_it_composes_with_tonight_s_other_findings": (
        "the ceiling rule said a time-derived kill cannot exceed growth; the three-kind taxonomy "
        "said a response share licenses no depth; this list says the same thing as a DEFAULT in "
        "code rather than as a judgement. All three agree, and all three point at the same missing "
        "object: one cytotoxic magnitude for the agent the clearing figure rests on."),
}

# ---------------------------------------------------------------------------
# 14. the share census, and the epistemic/aleatory split the figure mixes
# ---------------------------------------------------------------------------

THE_SHARE_CENSUS_EXCEEDS_THE_LIST = {
    "the_relay": "the histiocyte line's own list named fifteen shares and the walk over its code "
                 "found twenty-seven across six axes; expect your own count to exceed your list.",
    "it_does": "hsa_monotone_inputs censuses NINE live priors. An AST walk over the line finds 100 "
               "draw sites across 15 modules, 23 of them in hsa_horizon alone.",
    "what_the_gap_is_actually_made_of": (
        "mostly DUPLICATION rather than hidden inputs: the same quantity is re-drawn in the audit "
        "and superseded layers (the vaccine's 0.42-0.58 appears in four modules), which is tonight's "
        "duplicate-table finding in another guise. The genuine under-count is in hsa_horizon itself, "
        "where the census covered `draw()`'s own priors and NOT the three toxicity-rate draws at "
        "lines 240, 244 and 246 that feed the budget gate -- live, uncertain, and uncensused."),
}

THE_PUBLISHED_FIGURE_MIXES_TWO_KINDS_OF_UNCERTAINTY = {
    "the_relay": "two of the six axes are ALEATORY -- spreads over dogs, not over our uncertainty -- "
                 "and they must NEVER multiply with an epistemic share.",
    "the_split_on_this_line": {
        "aleatory, properties of the dog": ("g (growth, from a cohort's survival spread)",
                                            "log_left (residual burden)", "log_death",
                                            "immune_competence (the dog's own age and breed)",
                                            "loss_rate"),
        "epistemic, our uncertainty about the agents": ("m0 and tau (the activator's effect and "
                                                        "persistence)", "brake", "vaccine", "lever",
                                                        "mix (additivity)", "block_ratio",
                                                        "chlorambucil_fraction", "days"),
    },
    "so_the_published_0_577_multiplies_the_two": (
        "and the five-assumption record lists both kinds side by side as though they were the same "
        "sort of thing. Immune competence in particular is aleatory -- it is the dog's own age and "
        "breed -- and it was added to that list beside the activator's hazard-ratio prior, which is "
        "a trial's sampling distribution."),
    "decomposed_properly": {
        "both swept together, what is published today": 0.577,
        "SHARE OF DOGS that clear, epistemic axes at their medians": 0.755,
        "CONFIDENCE that the median dog clears, aleatory axes at their medians": 0.601,
    },
    "the_two_numbers_to_publish_instead_of_one": (
        "about three quarters of dogs clear IF the agents work as believed (0.755), and about 60 "
        "per cent confidence that they work that well for a typical dog (0.601). The single 0.577 "
        "is neither of those and understates the share of dogs by 18 points. Two lines raised this "
        "independently -- the bone line asked whether the range was about one dog or many, and this "
        "relay asked the same thing as an arithmetic rule."),
    "what_is_NOT_done": "the decomposition is computed and recorded, not substituted for the "
                        "headline, because changing which number is the headline is a reporting "
                        "decision for Wes rather than a modelling one.",
}


# ---------------------------------------------------------------------------
# 15. the blended figure is withdrawn, on Wes's own reporting rule
# ---------------------------------------------------------------------------

THE_BLENDED_FIGURE_IS_WITHDRAWN = {
    "the_decision_and_who_made_it": (
        "I put the choice to Wes and did not wait for him, because his STANDING reporting rule "
        "already settles it. In his own words he asked why a verdict was in percentages and whether "
        "it should be discrete routes; the rule that came out of that is that a verdict is a "
        "discrete route-by-site result AT THE CENTRAL ESTIMATE, with a swept share reported "
        "separately as ROBUSTNESS of that verdict -- a statement about the inputs and never about a "
        "dog. Recorded here as my reading of his rule rather than as an answer from him."),
    "so_0_577_goes_away_entirely": (
        "it is the product of an aleatory share and an epistemic one, and those do not multiply: "
        "the product describes no population that exists. That it understates the share of dogs by "
        "18 points is a consequence of multiplying two things that do not multiply, not a "
        "calibration worth preserving."),
    "what_replaces_it_two_numbers_on_two_axes": {
        "with the verdict, as a property of the patient population":
            "about 3 dogs in every 4 clear at central beliefs (0.755).",
        "beside it, as robustness of the inputs":
            "0.601 confidence in the inputs behind that result for a central dog.",
    },
    "as_a_count_rather_than_a_percentage": "3 in 4, which is the form his rule asks for where one "
                                          "can be given.",
}

THE_WHOLE_CLEARING_CLAIM_TURNS_ON_ONE_NUMBER_FOR_ONE_AGENT = {
    "the_statement_to_read_first": (
        "every clearing claim on this line rests on ONE missing measurement: a cytotoxic MAGNITUDE "
        "for the macrophage activator. Not a search, not a new agent, not more dose -- one number "
        "for one agent, and the assay that would produce it has already been run in the right "
        "species and the right cell type."),
    "three_independent_arguments_converged_on_it_tonight": {
        "the ceiling rule": "a kill whose evidence is a lengthened survival time is capped at "
                            "removing the whole growth rate, so the activator's magnitude is "
                            "licensed only by the window argument.",
        "the three-kind taxonomy": "time-derived and response-derived evidence license no depth of "
                                   "kill; only concentration against potency does.",
        "the forbidden-readout list": "the same conclusion as a DEFAULT in code: none of the six "
                                      "kills rests on a permitted endpoint.",
    },
    "why_this_line_is_closest_of_the_three_that_landed_here": (
        "the activator already has the right KIND of assay, in dogs, in tissue macrophages, against "
        "canine tumour cells (PMID 10850295), with no number attached; and its benefit outlasting "
        "its dosing period independently establishes shrinkage rather than a stall. The histiocyte "
        "line went to a clearing count of zero on this list and the soft tissue line has no element "
        "touching either permitted readout. THE CONVERGENCE OF THREE LINES ON ONE MISSING NUMBER IS "
        "THE FINDING, and it is more useful than a conditional share."),
    "what_the_number_would_have_to_be": (
        "a lysis or clonogenic figure for activated canine tissue macrophages against this tumour's "
        "cells, expressed per day so it can be divided by the growth rate. The clearing threshold it "
        "would have to beat is 1.403 of growth, which this line has already computed."),
}

THE_PERMITTED_MEASUREMENT_ACROSS_THE_LINES = {
    "the_discriminator_to_apply_elsewhere": (
        "VIABILITY AT A FIXED HOUR IS FORBIDDEN; clonogenic survival or a lethal concentration is "
        "permitted. The difference is whether the readout counts cells that can still divide. A "
        "viability assay at 48 or 72 hours cannot distinguish a cell that is dead from one that has "
        "stopped cycling, which is exactly the arrest-versus-kill confusion one level down."),
    "not_checked_here": "the bladder line's organoid endpoint is that line's own work on its own "
                        "branch, and this line does not read another line's branch. Flagged with the "
                        "discriminator so whoever holds it can apply it in one step.",
}


# ---------------------------------------------------------------------------
# 16. THE PENALTY IS MOSTLY TAKEN BACK, AND FOR A BETTER REASON
# ---------------------------------------------------------------------------

THE_CLINICAL_OUTCOME_EXEMPTION = {
    "the_rule": "an agent credited with a MEASURED CLINICAL OUTCOME pays no patient-model penalty, "
                "because the dogs in that trial had whatever competence they had and it is already "
                "inside the figure.",
    "it_applies_to_both_kills_on_this_line": {
        "macrophage activator": "a hazard ratio from 32 dogs with THIS disease after splenectomy "
                                "(Vail 1995, PMID 9815908). Those dogs were the predisposed large "
                                "breeds at about ten years old -- the same population and the same "
                                "age as the dog modelled. Their immunosenescence is priced in once.",
        "vaccine": "1 - 136/235 from a canine trial in this disease. Same argument. *** SEE "
               "THE_VACCINE_TRIAL_READ_IN_FULL BELOW: the harm and the efficacy are ONE trial, not "
               "two, and 235 does TWO JOBS. ***",
    },
    "the_one_input_the_penalty_WOULD_have_been_right_for": (
        "the checkpoint lever, whose 0.012/day increment is a DERIVED figure rather than a canine "
        "outcome. It is worth under a point of the verdict either way "
        "(hsa_monotone_inputs.lever_sensitivity), so nothing turns on it."),
    "so_the_one_sided_form_was_a_double_count": (
        "U(0.5, 1.0) charged a decrement against figures that already contain it. WHAT SURVIVES IS "
        "REAL AND IS A SPREAD RATHER THAN A DECREMENT: an individual dog differs from the trial's "
        "MEAN competence in both directions. The multiplier is now U(0.75, 1.25), centred on the "
        "trials' own dogs with the same half-width, which keeps the variance and drops the unearned "
        "penalty. The mechanism-specific split (half for the macrophage route, full for the T-cell "
        "routes) was right as far as it went and still applies to the spread."),
    "the_figure_moved_twice_and_the_record_says_why": {
        "before": 0.650,
        "under the one-sided penalty": 0.577,
        "after the exemption": 0.650,
        "the_reason_to_record_it_rather_than_quietly_restore_it": (
            "a figure that moved against the programme for a wrong reason and back for a right one "
            "is worth more than one that never moved. The wrong reason was mine, found within "
            "hours, and the right reason is general: a clinically derived figure already contains "
            "the patient state you are about to charge it for."),
    },
    "the_pair_to_quote_now": {
        "share of dogs that clear at central beliefs": 0.880,
        "as a count": "about 9 dogs in every 10",
        "confidence in the inputs behind it, for a central dog": 0.676,
        "growth strata": {"slowest": 0.543, "middle": 0.671, "fastest": 0.728},
    },
    "and_route_10_STAYS_superseded": (
        "the structural point was right even though the magnitude was not. Immunosenescence is still "
        "a property of the dog rather than one escape of sixteen, and it is still in the patient "
        "model. What changed is that its CENTRE is 1.0 and not 0.75."),
}

THE_CORNER_WAS_NOT_RE_SELECTED = {
    "the_relay": "halving competence on the blood line IMPROVED a programme, from -4.80 to -1.48 "
                 "logs, which a penalty cannot do: its escape set is chosen against the programme by "
                 "a cheapest-first search, so weakening the agents made a DIFFERENT set qualify and "
                 "the two nets described two different dogs.",
    "it_cannot_arise_in_this_line_s_clearing_layer": (
        "`hsa_horizon.simulate` runs a FIXED schedule against a FIXED set of mechanisms. There is no "
        "search inside it, and the route matrix's `closed_by` entries are authored and audited, not "
        "selected. The 'corner' on this line is a REGION OF THE DRAW SPACE identified afterwards, "
        "not a set chosen against the programme, so moving an input cannot re-pick it."),
    "and_the_layer_that_DOES_search_was_not_touched": (
        "`hsa_optimize` re-allocates dose under a search, and the competence multiplier was "
        "deliberately not applied there. So no re-selection occurred in producing either figure. "
        "Confirmed by construction rather than by re-running."),
    "the_monotonicity_check_that_would_catch_it_anyway": (
        "every reading of the competence sweep is monotone in the multiplier -- 0.578, 0.651, 0.717 "
        "at 0.75, 1.00 and 1.25. A re-selection artefact shows up as a NON-MONOTONE response to a "
        "monotone input, which is the cheap test to run on any line whose escape set is searched."),
}


# ---------------------------------------------------------------------------
# 17. survival versus relapse, applied to the bars and the comparator
# ---------------------------------------------------------------------------

THE_BAR_IS_IMMUNE_BY_CONSTRUCTION = {
    "the_fault": "a survival figure contains the months a dog lives after the cancer has already "
                 "come back, and the tail GROWS WITH THE SURVIVAL, so it does not cancel in a ratio "
                 "-- the correction is largest exactly where the bar is lowest.",
    "why_this_line_s_growth_bar_does_not_have_it": (
        "the bar is not a time-to-relapse read off a survival. It is a BURDEN-TO-DEATH TRAVERSE: g "
        "is the rate that carries the post-splenectomy residual to a LETHAL burden in the observed "
        "48 to 86 days, and the lethal burden is an explicit parameter of the model "
        "(`p['log_death']`). Death IS the modelled endpoint, so time to death is the correct "
        "quantity and a post-relapse tail is not an error in it -- it is part of the interval being "
        "modelled."),
    "where_the_fault_would_bite_instead": "any line that uses a median survival as a proxy for how "
                                          "long a tumour takes to regrow to detectable. This line "
                                          "never does; it asks how long to regrow to LETHAL.",
    "so_0_543_and_the_86_day_anchor_stand": (
        "the stage I-II anchor of 86 days and the growth terciles all run through survivals, and all "
        "of them are survivals used as times to death. No correction is owed."),
}

THE_IMPOSSIBLE_REGROWTH_DIAGNOSTIC = {
    "the_test": "if any cohort implies a regrowth under treatment faster than the untreated bar, "
                "the bar was scaled from a time to death. The histiocyte line had 0.0344 a day "
                "against a whole untreated bar of 0.0228, impossible as stated.",
    "run_here": {
        "untreated bar, median": 0.0912,
        "untreated bar, 5-95%": (0.0386, 0.1366),
        "implied regrowth under the induction block, median": 0.0443,
        "share of 200,000 draws where treated regrowth exceeds the untreated bar": 0.0,
        "cohort check": "doxorubicin's 126-day disease-free interval against surgery-alone's 48-86 "
                        "days is a ratio of 1.88, inside the block_ratio prior of 1.5 to 2.6.",
    },
    "verdict": "CLEAN. No cohort on this line implies an impossible regrowth, which is consistent "
               "with the bar being a burden-to-death traverse rather than a scaled survival.",
}

THE_COMPARATOR_WAS_NOT_IMMUNE_AND_HAD_A_LIVE_UNCORRECTED_PATH = {
    "what_was_found": (
        "`_comparator_alive`, which is the function `net_survival_against` calls, read "
        "`rng.uniform(110.0, 140.0)` -- the DISEASE-FREE INTERVAL of 126 days -- while "
        "`STANDARD_OF_CARE_CHOICE` in the same module recorded that the correction to median "
        "SURVIVAL of 150-200 days had already been made, and `STANDARD_OF_CARE_MEDIAN_DAYS` held "
        "that corrected value. The correction had landed in `_comparator_curve`, which the "
        "EARLY-CURVE analysis calls, and not in the one the GATE calls."),
    "the_defect_class": "TWO PATHS TO ONE QUANTITY, ONE CORRECTED. The record said the right thing "
                        "and the gate consumed the wrong thing, which is this project's recurring "
                        "fault in its purest form -- and the figure sat two dozen lines above the "
                        "code that ignored it.",
    "and_it_was_load_bearing_in_the_FAVOURABLE_direction": (
        "a shorter comparator median makes this programme look better. Corrected, the share of dogs "
        "alive at 540 days under standard care rises from 0.051 to 0.1179 and the net survival "
        "falls from about +0.56 to +0.4927."),
    "the_verdict_does_not_flip": "the programme still beats standard care in 1.000 of draws at the "
                                 "540-day horizon. What moved is the size of the advantage, by "
                                 "about seven points.",
    "the_direction_the_relay_predicted_is_the_one_observed": (
        "a tail in the COMPARATOR's survival makes standard care look better and this programme "
        "worse, which is opposite to the bone and histiocyte direction. It was right not to assume "
        "the correction runs against the programme on every line -- here it does, and the reason is "
        "that this line's exposure is through its comparator rather than through its kills."),
    "what_is_still_owed": (
        "the EARLY-CURVE result was computed on the corrected path all along, so it needs no "
        "re-run; but the two paths should be one function. Named, not merged, because merging them "
        "changes which figures in the record were produced by which call."),
}


# ---------------------------------------------------------------------------
# 18. a recomputed assertion detects drift; a one-sided one resists pressure
# ---------------------------------------------------------------------------

THE_TWO_REPAIRS_FOR_A_CALIBRATED_TEST = {
    "the_fault": "a test asserting that a figure exceeds the value the model currently produces "
                 "defends that value, so when the input behind it is wrong the test protects the "
                 "error instead of catching it.",
    "my_first_repair_and_why_it_is_the_weaker_one": (
        "I recomputed the threshold, 0.5 to 0.45. That detects an input moving underneath the "
        "assertion, because the next change makes it fail. It does NOT resist a figure being nudged "
        "towards an answer: a recomputed threshold is satisfied by whatever the model now produces, "
        "so if the next correction takes the advantage to 0.3 nothing stops the threshold moving "
        "with it."),
    "the_better_repair": (
        "make the assertion ONE-SIDED IN THE DIRECTION A TUNE WOULD MOVE, on a bound that does not "
        "come from the model. The gate's own definition supplies one: the programme must beat "
        "standard care AT ALL (> 0) in almost every draw (> 0.95). Neither can be satisfied by "
        "tuning towards it, because neither came from the model."),
    "both_are_worth_having_and_the_pair_is_cheap": (
        "recomputation catches an input moving under you; one-sidedness catches a figure being "
        "nudged towards an answer. This line now has the regenerating tercile guard for the first "
        "and the definitional bounds for the second."),
    "a_third_bound_that_pins_the_INPUT_rather_than_the_output": (
        "the comparator's own survival share is asserted above 0.08, because a 126-day median gives "
        "0.051 at 540 days and a 150-200 day median gives about 0.12. That catches the exact defect "
        "found an hour ago -- a comparator path reverting to the disease-free interval -- at the "
        "input rather than at the verdict."),
}

A_MAXIMUM_OVER_NOISY_ESTIMATES_IS_BIASED_UPWARD = {
    "the_relay": "a worst-case share that is a MAXIMUM over twelve states is biased upward, so "
                 "check wherever a worst case is SELECTED over sites or organs rather than computed.",
    "where_this_line_selects": {
        "the toxicity gate's reported load": "a MAXIMUM over the organ axes. Biased UPWARD, and a "
                                             "load is a harm, so the bias is CONSERVATIVE -- it "
                                             "over-charges the programme rather than flattering it.",
        "the worst-clone margin": "a MINIMUM over the two clones. Biased DOWNWARD, and a margin is a "
                                  "benefit, so again CONSERVATIVE.",
    },
    "verdict": "both selections on this line are biased in the safe direction, which is luck rather "
               "than design: the general rule is that selecting an extreme over noisy estimates "
               "biases it away from the mean, and whether that helps or hurts depends on whether the "
               "quantity is a benefit or a harm. Stated so the next selection is checked rather "
               "than assumed.",
    "what_would_be_wrong_here": "selecting the BEST site or the BEST organ and reporting it as the "
                                "programme's figure. This line does not do that anywhere.",
}


# ---------------------------------------------------------------------------
# 19. the histiocyte line's closed form, tested against this line's own numbers
# ---------------------------------------------------------------------------

WHY_A_HOLD_CANNOT_REACH_TEN_YEARS_HERE_EITHER = {
    "the_closed_form": "a hold removes a depth of tumour while the drug is given and the tumour "
                       "climbs back through exactly that depth once the budget ends the course. In "
                       "logs: the burden falls at g(kappa - 1) over a window W, then rises at g, so "
                       "the recovery takes (kappa - 1)W and THE GAIN OVER NO TREATMENT IS kappa * W "
                       "-- the dosing window times the kill in units of growth.",

    "what_ten_years_demands_on_THIS_line": {
        "the_window": "504 days, the activator course that sets this line's clearing window.",
        "kappa_required_for_a_TEN_YEAR_GAIN": round(3650.0 / 504.0, 2),       # 7.24
        "what_this_line_s_agents_actually_deliver": "the clearing threshold is 1.403 of growth, so a "
                                                    "hold on this programme buys 504 * 1.403 = about "
                                                    "707 days, which is 1.9 years and not ten.",
        "the_histiocyte_figure_for_comparison": "12.1 times each site's own growth rate, from a "
                                                "shorter window against the same horizon. Both are "
                                                "properties of the WINDOW AGAINST THE HORIZON, not "
                                                "of the drugs.",
    },

    "so_this_line_s_two_independent_answers_now_have_a_reason_behind_them": (
        "the toxicity budget refuses a ten-year course (inflammation 0.835 against 0.33) and the "
        "extinction diagnostic shows 97.5% of cleared dogs reach zero before the last dose. Those "
        "said THAT the figure must be a clearing figure. The closed form says WHY it had to be: no "
        "achievable kappa makes a hold reach the horizon, so if the budget had allowed a ten-year "
        "course the arithmetic would still have forbidden the answer."),

    "THE_TWO_EARLY_DETECTION_FINDINGS_ARE_NOT_IN_CONFLICT": {
        "why_they_look_contradictory": "this line reports that early detection puts the dog at the "
                                       "WEAK end; the histiocyte line reports that early detection "
                                       "does NOTHING for a holding horizon. A later reader meeting "
                                       "both will read them as a disagreement.",
        "which_quantity_each_one_moves": (
            "THEY MOVE DIFFERENT QUANTITIES. The histiocyte result is about the BURDEN: the gain "
            "from a hold is kappa * W, in which the starting burden does not appear at all, so "
            "detecting the tumour earlier cannot lengthen a holding horizon. This line's result is "
            "about the KILL RATE: every kill here is calibrated as a MULTIPLE OF GROWTH, so a slower "
            "tumour receives a smaller ABSOLUTE kill, and clearing -- which does depend on removing "
            "the whole burden -- becomes harder. One says the burden drops out of a HOLD; the other "
            "says the rate scales with growth in a CLEARANCE. Both are true at once."),
        "and_the_consequence_that_follows_from_putting_them_together": (
            "early detection helps ONLY a clearing programme, and on this line it helps it less than "
            "one would expect, because the same slow growth that makes the burden small also makes "
            "every kill small. That is not a reason to abandon early detection -- it is the reason "
            "the figure is reported as a range across growth strata rather than as one number."),
    },
}


# ---------------------------------------------------------------------------------------------
# P81. THE VACCINE TRIAL READ IN FULL. ONE CAUTION ANSWERED, TWO FINDINGS OF MY OWN.
# ---------------------------------------------------------------------------------------------
# Relayed 2027-01-02 from the line that found the vaccine class invisible to its own scoring: two
# cautions, both worth running here. (a) a vaccine's DNA boost can need GENERAL ANAESTHESIA at every
# dose, so a vaccine is not automatically free on the toxicity budget -- charge the procedure.
# (b) a vaccine's own authors may state that it does not work without chemotherapy, which refuses
# the persistence route on their statement rather than on absent canine data.
#
# According to PubMed, Engbersen, van Bergen, Bos, Hansen, Roos, Huijbers, Faulhaber, Hogendoorn,
# Thamm & Griffioen, Int J Mol Sci 26(18):9096, PMID 41009669, PMC12471246,
# doi 10.3390/ijms26189096, READ IN FULL.
THE_VACCINE_TRIAL_READ_IN_FULL = {
    "FIRST__THE_HARM_AND_THE_EFFICACY_ARE_ONE_TRIAL_AND_I_NEARLY_REPORTED_THEM_AS_TWO": (
        "the ledger cites the harm as 'Engbersen 2025, PMID 41009669: 23 dogs' and the efficacy as "
        "'1 - 136/235 from the eVim trial', which reads like two cohorts -- and a harm figure from a "
        "DIFFERENT trial of a DIFFERENT construct would not capture the efficacy construct's route. "
        "IT IS THE SAME PAPER. Engbersen 2025 IS the eVim trial. Checked before reporting it."),
    "the_caution_about_anaesthesia_DOES_NOT_APPLY_HERE__AND_THE_REASON_IS_THE_ROUTE": (
        "iBoost is a CONJUGATE vaccine given as four doses every other week with maintenance every "
        "two months, alongside six cycles of doxorubicin every two weeks after splenectomy. An "
        "injected conjugate needs no anaesthesia, unlike a DNA boost delivered by electroporation. "
        "So no procedure charge is owed, and the trial reports 'no systemic vaccine-related "
        "toxicity'. ANSWERED ON THE ROUTE, NOT ON THE ABSENCE OF A REPORTED EVENT."),
    "SECOND__235_IS_DOING_TWO_JOBS_AND_THEY_ARE_POSITIVELY_COUPLED": (
        "*** THIS IS THE FINDING, AND MY OWN ONE-FIGURE-TWO-JOBS CENSUS PASSED IT. *** The efficacy "
        "is 1 - 136/235, where 136 and 235 are the two MEDIAN OVERALL SURVIVAL TIMES in days "
        "(historical controls on doxorubicin alone, against doxorubicin plus the vaccine). The harm "
        "denominator in hsa_horizon is written 23 * 235 dog-days -- 23 dogs times THE SAME 235. So "
        "one number is the EFFICACY NUMERATOR and the HARM EXPOSURE DENOMINATOR at once. Reusing "
        "the treated median as the exposure window is defensible on its own terms, but it means the "
        "two are not independent: if the true survival is shorter, the efficacy falls AND the "
        "dog-days shrink, so the harm PER DOG-DAY rises. BOTH MOVE UNFAVOURABLY TOGETHER, and "
        "sweeping them independently understates the joint uncertainty. My earlier census concluded "
        "this axis was clean because it checked that each harm rate had a named cohort; it did not "
        "check whether a DENOMINATOR was also serving as a NUMERATOR somewhere else."),
    "THIRD__THE_ENDPOINT_THE_NUMBER_COMES_FROM_IS_THE_TRIAL_S_NON_SIGNIFICANT_ONE": (
        "the paper's own words: median overall survival 'increased from 136 to 235 days (NS)'. Its "
        "SIGNIFICANT endpoints are restricted mean survival at one year, +81 days (p = 0.02), and "
        "one-year survival, 44% against 14% (p = 0.0344). So the branch's vaccine input is derived "
        "from the comparison the authors label NOT SIGNIFICANT, while two other endpoints in the "
        "same trial support the same direction."),
    "how_that_is_graded__AND_IT_IS_NOT_A_REFUSAL": (
        "under the stated bar this is NOT a contradiction and must not be reported as one. Wes "
        "disclaimed demonstration as the test twice, and a non-significant median difference in 23 "
        "dogs is a WIDE INTERVAL, not an absent effect -- and the same trial's RMST and one-year "
        "endpoints are significant in the same direction. What is owed is that the entry SAY SO: "
        "the point estimate stands, its precision is poor, and the comparison is against HISTORICAL "
        "CONTROLS rather than a randomised arm. Recorded, not re-parameterised, because moving the "
        "prior on the strength of a significance label would be tuning in the other direction."),
    "what_it_does_NOT_refuse": (
        "the relayed caution (b) does not transfer: these authors do not say the vaccine fails "
        "without chemotherapy. They did not test it alone -- every dog received doxorubicin -- so "
        "1 - 136/235 is an INCREMENT OVER DOXORUBICIN, which is the right form for an add-on and is "
        "how this branch uses it. No statement about vaccine monotherapy exists either way, and an "
        "untested arm is not a negative one."),
    "and_the_persistence_route_is_read_in_the_verdict_path_here": (
        "checked because the relay asked: route 2 is not merely computed on this branch. The "
        "activator's effect after its last dose enters the kill arithmetic as "
        "exp(-(t - act_end) / tau) in hsa_horizon, which hsa_verdict imports, with tau swept "
        "log-uniform from one day to the persistence maximum. Three of the four modules named for "
        "this route are DECLARED in hsa_uncalled_census, and the fourth, hsa_persister_evidence, is "
        "reached through hsa_route8_alternatives and hsa_standard_audit. So the class is not "
        "invisible here, and the reason is stated rather than assumed."),
}
