"""Killing SUBTRACTS from the growth rate; arresting MULTIPLIES it.

Written 2026-12-31 from two cross-line relays. The first said the two cannot be carried in one
term, and that carrying arrest as a multiplier tells you which consumer was right. The second
asked a harder question: whether this line's macrophage ACTIVATOR, whose evidence is a survival
gain rather than a shrinkage, is an arrest agent being read through a kill term -- in which case
the brake and the activator describe one thing twice.

The first answer is that the fault is ABSENT: both layers already multiply. The second answer is
that it is the largest single uncertainty on this line, larger than anything else audited tonight,
and it is settled -- not by a choice -- by noticing that the collapse happens only at a kill share
of EXACTLY ZERO, which turns the question into a binary one that the agent's own canine assays
answer.

Also records the exception-handler audit, the arm-level scope of the harm ledger, and which kind
of bar derivation this line has, since the coupling's sign cannot be taken from another line.
"""

from __future__ import annotations

import ast
import pathlib

import numpy as np

from . import hsa_horizon as H

# ---------------------------------------------------------------------------
# 1. the relayed fault is absent, in both layers, and was absent before tonight
# ---------------------------------------------------------------------------

THE_FAULT_IS_ABSENT_IN_BOTH_LAYERS = {
    "the_claim": "killing subtracts from the growth rate, arresting multiplies it, and they "
                 "cannot be carried in one term.",
    "the_simulation": "hsa_horizon.simulate: `base = g * (1.0 - p['brake'])`. The brake is a "
                      "MULTIPLIER on growth and always was.",
    "the_optimiser": "hsa_optimize._worst_margin: "
                     "`growth = 1.0 - BRAKE_ARREST * min(1.0, (y_brake * 365.0) / REQUIRED_DAYS)` "
                     "and then `invisible = act_kill + epi_kill + rad_kill - growth`. The arrest "
                     "scales growth; the three kills are subtracted from what is left.",
    "so_the_repair_is_not_owed": "neither layer ever subtracted the arrest.",
    "the_relay_s_corollary_does_NOT_hold_here": (
        "the relay said that at a ten-year question an arrest 'does nothing and cannot, since "
        "multiplying a rate never drives it below zero'. That is true of an arrest acting ALONE. "
        "Here the net rate is g * (1 - brake) - g * kill, so the arrest LOWERS THE BAR the kills "
        "have to beat, and a draw that would not have cleared clears. Worth 10 points at the swept "
        "discount and 24 undiscounted. An arrest cannot clear a tumour by itself and can decide "
        "whether something else does."),
}

BRAKE_IS_A_MULTIPLIER = {
    "no arrest at all (brake = 0)": 0.555,
    "as swept (the measured 0.52-0.66 times a U(0,1) discount)": 0.652,
    "undiscounted (the measured 0.52-0.66 at face value)": 0.791,
    "what the discount is": "Matsuyama 2017 (PMID 28892429) found no gain from low-dose "
                            "cyclophosphamide after doxorubicin, so the derived arrest is swept "
                            "from zero rather than taken at face value.",
    "spread": 0.236,
    "why_this_is_a_fourth_assumption": (
        "0.236 is larger than the growth stratum's 0.221, and the record said the ten-year figure "
        "was a function of THREE assumptions. It was missed because this one is swept in the "
        "DEFAULT draw rather than held at one end, which is the same reason the persistence spread "
        "went unread for months. hsa_horizon.STORED now says four."),
}

ADDITIVITY_IS_THE_SMALLER_QUESTION = {
    "winner-takes-all (mix 0)": 0.564,
    "half credit (mix 0.5)": 0.665,
    "full addition (mix 1)": 0.709,
    "spread": 0.145,
    "the_finding": (
        "the relay predicted that the closure's dependence on partial additivity might drop out. "
        "It does not vanish, but it IS the smaller question: 0.145 against the arrest's 0.236. "
        "Nothing crosses zero in the conjunction either (worst-clone margin +0.1407 at "
        "winner-takes-all). So the standing record that 'this line's closure DEPENDS on partial "
        "additivity' overstates it -- the closure survives winner-takes-all; what partial "
        "additivity buys is 14 points of clearance share."),
}

# ---------------------------------------------------------------------------
# 2. the real question: is the activator an arrest agent read through a kill term
# ---------------------------------------------------------------------------

#: cleared share against the share of the activator's effect carried as a KILL rather than as an
#: arrest, over 80,000 draws of the recommended schedule. See `sweep_the_effect_kind`.
EFFECT_KIND_SWEEP = {
    0.00: 0.0342,
    0.25: 0.5152,
    0.50: 0.5712,
    0.75: 0.6099,
    1.00: 0.6475,
}

THE_COLLAPSE_IS_A_CLIFF_AT_ZERO_NOT_A_SLOPE = {
    "what_the_numbers_show": (
        "carrying the whole of the activator's effect as an arrest takes the cleared share from "
        "0.6475 to 0.0342. That is the largest move any single change has produced on this line -- "
        "larger than the attribution of its survival gain (0.656 to 0.139), larger than the "
        "persistence spread (0.865 to 0.188), larger than everything else audited tonight. But a "
        "kill share of one QUARTER already gives 0.5152, and the rest of the range is nearly flat."),
    "why_the_shape_is_right_and_not_an_artefact": (
        "an arrest multiplies a positive rate and can never make it negative, so a programme whose "
        "only agent is an arrest cannot drive a population to zero at any strength, for any "
        "duration. One cytotoxic component restores the ability to reach zero, and from there the "
        "programme's other agents carry the margin. So the verdict turns on a BINARY question -- is "
        "ANY of the effect cytotoxic -- and not on the proportion."),
    "which_is_why_this_is_decidable": "a binary question about a mechanism is answerable from the "
                                     "agent's own pharmacodynamic assays; a proportion would not be.",
}

#: What the agent's own canine assays say, searched this session. Both readings exist, from the
#: same laboratory, on the same agent -- and they differ by EFFECTOR COMPARTMENT, not by opinion.
THE_AGENT_S_OWN_ASSAYS = {
    "cytostatic reading (ARREST)": {
        "source": "Kurzman 1994, Cancer Biother 9:113-21, PMID 7529085, "
                  "DOI 10.1089/cbr.1994.9.113",
        "what_was_measured": "monocyte CYTOSTATIC activity in dogs given L-MTP-PE; G-CSF alone did "
                             "not affect it, and dogs given G-CSF had a significant increase in it "
                             "following L-MTP-PE.",
        "effector_compartment": "peripheral blood monocytes",
    },
    "cytotoxic reading (KILL)": {
        "source": "Kurzman 1999, Cancer Biother Radiopharm 14:121-8, PMID 10850295, "
                  "DOI 10.1089/cbr.1999.14.121",
        "what_was_measured": "pulmonary alveolar macrophages from dogs treated with L-MTP-PE (with "
                             "and without doxorubicin) had enhanced CYTOTOXIC activity against "
                             "canine tumour cells; the paper's own framing is "
                             "'monocyte/macrophage-mediated tumor cell KILLING'.",
        "effector_compartment": "pulmonary alveolar macrophages, i.e. a TISSUE macrophage",
    },
    "which_compartment_this_line_needs": (
        "the agent targets lung, liver and spleen macrophages after intravenous injection "
        "(Nardin 2006, PMID 16529542, DOI 10.2174/156800906776056473), and this disease seeds to "
        "liver and lung. The cell that would do the work at a metastatic deposit is a TISSUE "
        "macrophage, which is the one measured cytotoxic; the cytostatic figure is from blood "
        "monocytes, a compartment where no tumour deposit sits. Under rule 14 a measurement in the "
        "compartment at issue outranks one from another compartment."),
    "the_direction_that_cuts_the_other_way_and_is_not_hidden": (
        "in the agent's largest randomised canine programme outside this tumour (MacEwen 1999, "
        "98 dogs, oral melanoma, PMID 10632367) there was NO difference in disease-free survival "
        "and none in survival overall; the benefit was confined to stage I, where 80% of treated "
        "dogs were alive beyond two years. A survival gain without a disease-free gain is closer to "
        "the arrest signature than to the kill signature."),
    "the_verdict_this_line_records": (
        "SOME of the effect is cytotoxic, measured in a tissue macrophage against canine tumour "
        "cells, and that is all the conjunction needs, because the collapse is a cliff at exactly "
        "zero. The honest statement of strength is that the EFFECT KIND is graded TRANSFERRED "
        "(a tissue-macrophage cytotoxicity assay in another tumour of the same species), not "
        "MEASURED in this tumour, and the cleared share is quoted as 0.52 to 0.65 across kill "
        "shares of a quarter and above rather than as 0.65."),
}

THE_SIGNATURE_CANNOT_BE_READ_FROM_THE_CALIBRATING_TRIAL = {
    "the_relay_s_test": "high stable-disease share, long survival, negative incremental kill, "
                        "usually floored at zero.",
    "why_it_cannot_be_run_here": (
        "the calibrating trial (Vail 1995, 32 dogs, this tumour) is ADJUVANT after splenectomy, "
        "i.e. given to dogs with NO MEASURABLE DISEASE. There is no response category, no stable- "
        "disease share and no incremental kill to be negative. The signature is unobtainable from "
        "the trial that sets the number, which is why the question had to be taken to the "
        "pharmacodynamic assays instead."),
    "a_second_instance_of_the_proxy_rule": "rule 14 again: the concept 'is this a kill or an "
                                          "arrest' has an operational proxy, a cytotoxicity assay "
                                          "against tumour cells, and the proxy is what was searched.",
}

THE_BRAKE_AND_THE_ACTIVATOR_ARE_NOT_ONE_THING_TWICE = {
    "the_relay_s_worry": "if the activator is an arrest agent, the brake term and the kill term "
                         "describe the same thing twice.",
    "why_not": (
        "they are two different agents calibrated from two different trials. The brake is derived "
        "from metronomic cyclophosphamide (Lana 2007, 178 days against 60-86), and the activator "
        "from L-MTP-PE (Vail 1995). No measurement is used twice, so there is no double count even "
        "if both effects turn out to be arrests."),
    "what_WOULD_be_double_counted": (
        "nothing in the current code. If the activator were re-carried as an arrest it would "
        "multiply the same growth term the brake multiplies, which is addition of two arrests and "
        "not a double count of one."),
}

# ---------------------------------------------------------------------------
# 3. a caught numerical failure may set a flag; it may never set a parameter
# ---------------------------------------------------------------------------

THE_HANDLER_RULE = (
    "Relayed from the mammary line, where a caught root-finding bracket failure was written down "
    "as 'this stage admits no cured fraction' and then explained biologically; the stage admits 36 "
    "per cent. The resulting number arrives WITH AN EXPLANATION ATTACHED, which is what let it "
    "survive. A caught exception may set a flag; it may never set a parameter."
)

HANDLER_CENSUS = {
    "hsa_bone_coupling.py:439": {"catches": "KeyError", "writes": "unknown_key_raises = True",
                                 "kind": "a FLAG", "substantive": False},
    "hsa_cli.py:418": {"catches": "(ValueError, OSError)", "writes": "row['error'] = str(error)",
                       "kind": "an error STRING on a report row", "substantive": False},
    "count": 2,
    "verdict": "no handler on this line writes a substantive value.",
}

THE_ONE_THIS_FOUND, THE_ONE_THIS_FOUND_REPAIRED = (
    "the milder form of the same shape, and it was NOT in a handler. Both optimisers took `r.x` "
    "from scipy unconditionally and reported `r.success` BESIDE it as a field, so a failed solve "
    "would have produced a margin, a dose schedule and a full set of shadow prices with "
    "'success: False' printed next to them -- and nothing on this line reads that field "
    "(hsa_bone_coupling copies it into 'feasible', also reported-only). Both solves converge "
    "today, so it was LATENT: real in the machinery, unreached by the scored programme, which is "
    "not the same as absent.",
    "hsa_optimize.solve and solve_chance_constrained now raise RuntimeError on `not r.success` "
    "rather than returning a value from a failed solve.",
)


def handlers_write_no_substantive_value(root: str | None = None) -> dict:
    """Walk the AST of every hsa_* module and report what each except-handler assigns."""
    base = pathlib.Path(root or pathlib.Path(__file__).parent)
    found = []
    for path in sorted(base.glob("hsa_*.py")):
        for node in ast.walk(ast.parse(path.read_text())):
            if not isinstance(node, ast.ExceptHandler):
                continue
            writes = [ast.unparse(w) for w in ast.walk(node)
                      if isinstance(w, (ast.Assign, ast.Return))]
            found.append({"where": f"{path.name}:{node.lineno}", "writes": writes})
    return {"handlers": found, "count": len(found),
            "rule": THE_HANDLER_RULE}


# ---------------------------------------------------------------------------
# 4. the harm ledger's scope is every ARM, not every kill
# ---------------------------------------------------------------------------

#: Every arm of the Schedule object, i.e. everything that contributes to the verdict whether or not
#: it carries a kill, against the agent it is charged as in hsa_horizon.LOADS.
ARMS_AGAINST_THEIR_HARM_ROW = {
    "brake_years": "cyclophosphamide tablets with furosemide",
    "chlorambucil_years": "chlorambucil tablets",
    "activator_weeks": "macrophage activator",
    "checkpoint_months": "checkpoint antibody",
    "vaccine_years": "vaccine",
    "lomustine_in_block": "lomustine",
    "the block itself": "doxorubicin",
    "the targeted toxin in the block": "eBAT",
    "the brain leg": "temozolomide",
}

THE_ARM_LEVEL_SCOPE = {
    "the_relay": "the harm audit's scope is every agent contributing to a verdict, not every agent "
                 "carrying a kill. The bladder line's arrest agent sat in its catalogue as an ARM "
                 "with no agent declaration, so it had neither a kill nor a harm entry and nothing "
                 "counted it as missing.",
    "same_mechanism_as_this_line_s_own": "a charge reaching zero because the item sits in NEITHER "
                                         "list -- found independently on both lines.",
    "result_here": "every one of the nine arms has a row in hsa_horizon.LOADS. The arrest agent in "
                   "particular is charged, because the arrest is derived from the cyclophosphamide "
                   "arm and that arm is charged on bladder and marrow.",
    "the_two_agents_not_in_LOADS": "the epigenetic inhibitor and the radioligand, which are charged "
                                   "through the derived-probit path instead and are counted in "
                                   "hsa_unpriced_closers.CATALOGUE.",
}


def arms_all_have_a_harm_row() -> dict:
    charged = {key[0] for key in H.LOADS}
    missing = sorted(a for a in ARMS_AGAINST_THEIR_HARM_ROW.values() if a not in charged)
    return {"arms": len(ARMS_AGAINST_THEIR_HARM_ROW), "charged_agents": len(charged),
            "arms_with_no_harm_row": missing, "passes": not missing}


# ---------------------------------------------------------------------------
# 5. which kind of bar derivation this line has
# ---------------------------------------------------------------------------

WHICH_KIND_OF_BAR_DERIVATION = {
    "the_relay": "the coupling's sign depends on the bar's derivation, so do not take the 79 per "
                 "cent correlation's direction from another line: a burden-to-death traverse makes "
                 "the two ends COMPOUND, regrowth under drug makes them OPPOSE, and a ratio makes "
                 "the fault impossible.",
    "this_line_s_kind": "a BURDEN-TO-DEATH TRAVERSE. The growth rate is derived from "
                        "surgery-alone survival of 48-86 days (Wendelburg 2015, PMID 26225611), "
                        "i.e. the rate that takes the post-splenectomy residual to a lethal burden "
                        "in the observed time.",
    "so_the_derivation_is_the_mammary_kind": True,
    "but_the_consequence_here_is_OPPOSITION_not_compounding": (
        "in a traverse the time is fixed by the data, so a LARGER residual forces a SMALLER growth "
        "rate: measured corr(log_left, g) = -0.794. For clearance those pull against each other -- "
        "a larger residual is more logs to kill but a lower bar to beat -- which is why clearance "
        "across residual terciles falls only 0.734 / 0.668 / 0.557, and why permuting one against "
        "the other moves the headline 0.652 to 0.652."),
    "the_lesson_the_relay_is_right_about": "the DERIVATION kind and the CONSEQUENCE kind are not "
                                           "the same thing, and only the first can be read off "
                                           "another line. This line measured its own.",
    "corr_log_left_g": -0.794,
}

ONE_DOG_OR_MANY = {
    "the_relay": "a clearance share computed across a prior over parameters is not the same thing "
                 "as a population of dogs differing from one another, and the bone line's data "
                 "cannot be fitted by a single-value model at any value.",
    "what_this_line_does": "hsa_horizon.draw samples every parameter per draw and the loop runs "
                           "each draw as its own trajectory, so the draws ARE a population of dogs "
                           "differing from one another. The structural failure the bone line found "
                           "-- a single-value model predicting that no dog is ever free of disease "
                           "-- cannot arise here.",
    "the_real_ambiguity_and_it_is_not_resolved": (
        "a single prior cannot say which part of its width is ignorance about ONE dog and which is "
        "variation ACROSS dogs, and this line's priors mix the two: the growth prior is derived "
        "from a spread of survival times across a cohort (variation across dogs), while the "
        "activator's hazard-ratio prior is that trial's own sampling distribution (ignorance about "
        "the agent, identical for every dog). So the cleared share reads as 'this share of dogs "
        "clears' for the first and 'this is our confidence that the programme clears' for the "
        "second, and the reported figure is a blend."),
    "what_would_separate_them": "drawing the agent-level parameters ONCE per programme and the "
                                "dog-level parameters per dog, which turns one number into a "
                                "distribution of per-dog shares. Named, not wired in, because it "
                                "changes what every figure in the record means.",
}


def sweep_the_effect_kind(kill_shares=(0.0, 0.25, 0.5, 0.75, 1.0), n: int = 80_000,
                          seed: int = 41) -> dict:
    """Re-run the ten-year simulation with the activator's effect split between kill and arrest.

    `kill_share` 1.0 is what the model does today (the whole effect subtracted from growth);
    0.0 carries the whole effect as a multiplier on growth, floored at zero.
    """
    s = H.RECOMMENDED
    out = {}
    for share in kill_shares:
        p = H.draw(n, seed)
        size = p["g"].size
        rng = np.random.default_rng(seed + 1)
        g = p["g"]
        left, death = 10.0 ** p["log_left"], 10.0 ** p["log_death"]
        log_n112 = p["log_death"] - g * (p["block_ratio"] * p["days"] - H.BLOCK_DAYS) / np.log(10)
        block_rate = (log_n112 - p["log_left"]) * np.log(10) / H.BLOCK_DAYS
        invisible = rng.poisson(np.minimum(35.0 * p["loss_rate"] * left, 1e9)).astype(float)
        visible = left - invisible
        frac_v, frac_i = np.zeros(size, bool), np.zeros(size, bool)
        brake_end = H.BLOCK_DAYS + s.brake_years * 365
        chl_end = brake_end + s.chlorambucil_years * 365
        act_start = H.BLOCK_DAYS if s.activator_after_block else 0
        act_end = act_start + s.activator_weeks * 7
        chk_end = H.BLOCK_DAYS + s.checkpoint_months * 30.4
        vac_end = s.vaccine_years * 365
        relapsed = np.zeros(size, bool)
        for t in range(H.HORIZON):
            if t < H.BLOCK_DAYS:
                base = block_rate
            elif t < brake_end:
                base = g * (1.0 - p["brake"])
            elif t < chl_end:
                base = g * (1.0 - p["brake"] * p["chlorambucil_fraction"])
            else:
                base = g
            if t < act_start:
                m = np.zeros_like(p["m0"])
            elif t < act_end:
                m = p["m0"]
            else:
                m = p["m0"] * np.exp(-(t - act_end) / p["tau"])
            v = 0.0
            if 30 <= t < vac_end:
                ramp = min(1.0, (t - 30) / 21.0)
                v = p["vaccine"] * ramp * (p["lever"] if H.BLOCK_DAYS <= t < chk_end else 1.0)
            m_kill, m_arr = share * m, (1.0 - share) * m
            arrest = np.clip(1.0 - m_arr, 0.0, 1.0)
            kill_v = np.maximum(v, m_kill) + p["mix"] * np.minimum(v, m_kill)
            net_v, net_i = base * arrest - g * kill_v, base * arrest - g * m_kill
            for pop, net, frac in ((visible, net_v, frac_v), (invisible, net_i, frac_i)):
                settle = frac & (net >= 0) & (pop < 1e6)
                if settle.any():
                    pop[settle] = rng.poisson(pop[settle])
                    frac[settle] = False
                frac |= net < 0
                pop *= np.exp(np.clip(net, -30, 30))
            invisible += rng.poisson(np.minimum(p["loss_rate"] * g * visible, 1e7))
            total = visible + invisible
            relapsed |= (total >= death) | ((t >= 200) & (total >= 1e9))
            np.minimum(visible, death, out=visible)
            np.minimum(invisible, death, out=invisible)
        for pop, frac in ((visible, frac_v), (invisible, frac_i)):
            small = frac & (pop < 1e6)
            pop[small] = rng.poisson(pop[small])
        out[round(float(share), 2)] = round(
            float(((visible + invisible == 0) & ~relapsed).mean()), 4)
    return out


def audit() -> dict:
    return {
        "the_fault_is_absent": THE_FAULT_IS_ABSENT_IN_BOTH_LAYERS["so_the_repair_is_not_owed"],
        "arrest_spread": BRAKE_IS_A_MULTIPLIER["spread"],
        "additivity_spread": ADDITIVITY_IS_THE_SMALLER_QUESTION["spread"],
        "arrest_is_the_larger_question": (BRAKE_IS_A_MULTIPLIER["spread"]
                                          > ADDITIVITY_IS_THE_SMALLER_QUESTION["spread"]),
        "effect_kind_cliff": {"pure arrest": EFFECT_KIND_SWEEP[0.0],
                              "one quarter a kill": EFFECT_KIND_SWEEP[0.25],
                              "as modelled": EFFECT_KIND_SWEEP[1.0]},
        "handlers": handlers_write_no_substantive_value()["count"],
        "arms": arms_all_have_a_harm_row(),
        "bar_derivation": WHICH_KIND_OF_BAR_DERIVATION["this_line_s_kind"],
    }


# ---------------------------------------------------------------------------
# 6. three more relays, arriving while this module was being written
# ---------------------------------------------------------------------------

THE_KILL_AND_THE_BAR_COME_FROM_ONE_DRAW = {
    "the_relay": "a kill derived from the growth rate must be drawn against the same dog's growth; "
                 "the oral line found draws scoring a fast tumour's drug against a slow tumour's "
                 "growth, and its clearance fell from 19 per cent to 3 once the pair came from one "
                 "draw per dog.",
    "why_it_cannot_arise_here": (
        "every kill on this line is expressed as a MULTIPLE of growth and is multiplied by `g` "
        "taken from the same draw's parameter dict in the same expression: `net_v = base - "
        "g * kill_v`, with `base` built from that same `g`. There is one `g` per draw and both "
        "sides of the subtraction use it. Held by a test rather than asserted here."),
    "the_shape_that_would_break_it": "a kill stored in absolute cells per day beside a growth rate "
                                    "drawn separately, or a potency looked up from a table indexed "
                                    "by a different draw's stratum. Neither exists on this line.",
}

THE_ARREST_CAP_FROM_THE_OTHER_SIDE = {
    "the_relay": "a drug whose only evidence is longer survival can at best take growth to zero, "
                 "so it is capped at removing 100 per cent of the rate; 88 per cent of the mammary "
                 "line's catalogue turned out to be capped that way.",
    "what_it_means_here": (
        "it is the same statement as this line's own delay-to-kill theorem reached from the other "
        "end. hsa_delay_to_kill already records that spreading the activator's published survival "
        "gain over the survival span gives a kill that NEVER reaches growth in 200,000 draws "
        "(largest value anywhere 0.92, share at or above growth exactly 0.000). A kill that cannot "
        "reach 1.0 in units of growth IS a rate capped at removing 100 per cent of growth. The two "
        "lines derived the same ceiling from a trial's arithmetic and from the mechanics of an "
        "arrest."),
    "so_the_cap_is_not_a_new_constraint_to_add": "it is already the pessimistic end of this line's "
                                                 "attribution axis, and the record names it.",
}

THE_SPREAD_IS_A_PROPERTY_OF_THE_TUMOUR = {
    "the_relay": "reporting the fifth percentile as the answer is the same mistake as reporting the "
                 "best case; where the spread is a property of the tumour that the measurement "
                 "already brackets, the condition is the result, not a percentile of it.",
    "it_applies_to_this_line_s_0_53_to_0_75": (
        "the growth stratum IS a property of the tumour, bracketed by the surgery-alone survival "
        "window of 48 to 86 days, so neither end of 0.53 to 0.75 is the answer and neither is the "
        "middle. hsa_horizon.STORED already carries it in the right form -- by_growth_tercile, "
        "each end named with the stratum that produces it -- rather than as a percentile of one "
        "distribution."),
    "the_one_thing_that_still_needs_saying_beside_it": (
        "which stratum the dog under analysis is in. Wes's standing assumption is early detection, "
        "which is the SLOW end, so the figure to quote for his case is 0.531 and not 0.651. That is "
        "a conditional result, not a pessimistic reading of a spread."),
}


# ---------------------------------------------------------------------------
# 7. the comparator at the far end of the curve, and what checking it corrected
# ---------------------------------------------------------------------------

THE_COMPARATOR_AT_THE_FAR_END = {
    "the_relay": "the bone line's guessed standard-care curve put 2.8 per cent of dogs alive at two "
                 "years against 18, 22 and 26 per cent measured, i.e. six to eight times too easy "
                 "at exactly the horizon the verdict is read from.",
    "this_line_s_comparator": "hsa_net_survival._comparator_alive uses a constant hazard, "
                              "`0.5 ** (horizon / median)`, with the median drawn U(110, 140).",
    "the_structural_worry": "a constant hazard understates the tail of a real survival curve, "
                            "because a curve with a decelerating hazard has long survivors an "
                            "exponential does not.",
    "the_back_test": {
        "source": "Wood 1998, J Am Anim Hosp Assoc 34:417-21, PMID 9728473, "
                  "DOI 10.5326/15473317-34-5-417",
        "what_it_reports": "32 dogs, STAGE I OR II splenic disease, splenectomy alone, median "
                           "survival 86 days (mean 116, range 14 to 470) and a ONE-YEAR SURVIVAL "
                           "RATE of 6.25 per cent -- the only published far-end point this disease "
                           "has for a surgery-alone curve.",
        "what_the_exponential_predicts": "0.5 ** (365 / 86) = 0.0528, i.e. 5.3 per cent.",
        "measured": 0.0625,
        "predicted": 0.0528,
        "verdict": "PASSES, within one point. The constant-hazard form is not six to eight times "
                   "too easy here; it reproduces the one measured far-end figure. This is the "
                   "back-test at the far end that matches the earlier one at the median (the "
                   "chemotherapy arm, 208 days against its measured 150-200).",
    },
    "what_is_still_untested": "the SAME check on the doxorubicin arm, which has no published "
                              "one-year or two-year figure found in this search. The form is "
                              "validated on the surgery-alone curve and transferred to the treated "
                              "one.",
}

A_CORRECTION_TO_TONIGHT_S_OWN_FINDING = {
    "what_was_reported_hours_ago": (
        "that the growth bar comes from 'surgery-alone survival of 48 to 86 days, i.e. the ADVANCED "
        "stratum', while Wes assumes early detection, so the bar is from the wrong stratum; and "
        "that no early-stage cohort's own survival exists, so the prior could not be rewired."),
    "what_the_comparator_search_turned_up": (
        "Wood 1998 (PMID 9728473) is 32 dogs of STAGE I OR II -- the early stratum -- treated by "
        "splenectomy alone, with a median of 86 days, and survival explicitly NOT influenced by "
        "stage within that cohort. 86 days is the TOP of this line's 48-to-86 window."),
    "so_the_correction": (
        "the window is not an advanced-stratum window. Its slow end is an EARLY-STAGE cohort's own "
        "median and its fast end is the advanced one, so the prior already spans both strata and "
        "the early-detected dog sits at the slow end of a window whose slow end is measured in "
        "early-stage dogs. The stratum mismatch I reported is half of what I said it was."),
    "and_the_derivation_I_said_could_not_be_done_can_be": (
        "'no early-stage cohort's own surgery-alone survival exists' was WRONG. It exists, it is "
        "86 days, and it is already the end of the window that produces the slowest growth tercile. "
        "So the figure to quote for Wes's early-detected dog is the slowest tercile's 0.531, and it "
        "is now a derived conditional result rather than a pessimistic reading of a spread."),
    "why_it_was_missed": (
        "the 86-day figure was in the code attributed as 'its upper figure for stage II' inside the "
        "arrest derivation in hsa_input_ledger, three modules away from the growth-bar record that "
        "called the same window advanced. The number travelled; its stratum did not."),
    "the_honest_shape_of_this": "a correction against my own headline of a few hours ago, found by "
                               "running a check aimed at something else.",
}


# ---------------------------------------------------------------------------
# 8. THE SECTIONS ABOVE ARE QUALIFIED. Read this before quoting 0.0342.
# ---------------------------------------------------------------------------

WHY_THE_ARREST_SWEEP_OVERSTATES_ITS_CASE = {
    "the_qualification": (
        "relayed from the mammary line after the sweep above was run: where the kill term is "
        "ALREADY NORMALISED BY GROWTH -- kappa = k/g with d(lnN)/dt = g(1 - sum kappa) -- a kill "
        "and an arrest give the SAME kappa through the survival identity, so kappa = 1 - T0/T is "
        "mechanism-agnostic and there is nothing to correct."),
    "this_line_IS_that_form": (
        "hsa_horizon.simulate computes `net = base - g * kill_v` with `base = g * (1 - brake)`, "
        "which is d(lnN)/dt = g(1 - brake - kappa). Every kill on this line is a multiple of "
        "growth, by design, so that the margin is scale-free."),
    "the_identity_in_full": (
        "lengthening the time to a fixed burden from T0 to T. Carried as a kill subtracted, the net "
        "rate is g(1 - kappa) and T = T0/(1 - kappa), so kappa = 1 - T0/T. Carried as an arrest "
        "multiplying growth by (1 - a), the net rate is g(1 - a) and T = T0/(1 - a), so "
        "a = 1 - T0/T. THE SAME NUMBER, entering the same equation identically. There is no "
        "difference to sweep."),
    "so_what_is_the_0_0342": (
        "an artefact of double-converting. The sweep multiplied growth by (1 - m) where m was "
        "ALREADY a growth-normalised rate, and clipped the multiplier at zero, so the net rate "
        "could never become negative and nothing could clear at any strength or duration. It is "
        "arithmetically correct about a quantity this model does not have."),
    "what_survives_from_the_sweep": (
        "the shape of the dependence, not the figure: the verdict needs the net rate to be able to "
        "go negative, and on this line it can, because the kill is subtracted from a growth-"
        "normalised rate rather than multiplied into it. The cliff is a statement about model form, "
        "not about the agent."),
    "the_relay_s_closing_observation_is_also_this_line_s_own": (
        "'this is why your faster tumours clear more often' -- which is exactly the growth-stratum "
        "finding recorded hours earlier in hsa_growth_bar_stratum, reached there by measurement and "
        "here by the identity."),
    "what_the_agent_s_assays_still_settle": (
        "nothing about kappa, which is mechanism-agnostic, but the mechanism question was worth "
        "asking and the answer is recorded in THE_AGENT_S_OWN_ASSAYS: cytostatic in blood "
        "monocytes, cytotoxic in tissue macrophages. Under the identity neither reading changes a "
        "number."),
}

THE_CEILING_IS_THE_PART_THAT_BINDS = {
    "the_rule": "any kappa whose evidence is a LENGTHENED SURVIVAL TIME is capped at 1.0 however "
                "much drug is given, because an arrest can at best take growth to zero; only "
                "shrinkage-derived or concentration-against-potency kills are uncapped.",
    "which_derivation_this_line_s_decisive_input_comes_from": (
        "a LENGTHENED SURVIVAL TIME. The macrophage activator's effect size is a hazard ratio from "
        "a 32-dog randomised trial in this tumour (Vail 1995), given adjuvant with no measurable "
        "disease, so there is no shrinkage and no concentration-against-potency anywhere in its "
        "derivation."),
    "so_the_cap_should_bind_and_here_is_why_it_binds_on_ONE_attribution_only": (
        "spreading the gain over the whole survival span gives kappa = 1 - T0/T, which is BELOW 1 "
        "by construction -- and hsa_delay_to_kill measured exactly that, a largest value anywhere "
        "of 0.92 in 200,000 draws and a share at or above growth of exactly 0.000. The cap is "
        "already honoured on that attribution; it was not imposed, it fell out."),
    "why_the_window_attribution_ESCAPES_the_cap_legitimately": (
        "attributing the whole gain to the 56-day dosing window gives a median kappa of 1.229, "
        "above the ceiling. That is not a violation: if 56 days of dosing buys 200 days of survival "
        "then stalling cannot explain it, because an arrest held for 56 days buys exactly 56 days. "
        "A gain EXCEEDING THE DOSING WINDOW is itself evidence of net shrinkage during dosing, and "
        "a shrinkage-derived kappa is uncapped. So the ceiling and the window attribution are "
        "consistent, and the ceiling is the reason the two attributions differ at all."),
    "the_sharpest_statement_of_this_line_s_corner_yet": (
        "the attribution corner is not an information gap about the activator and it is not a "
        "disagreement about its strength. It is the question of whether a survival gain longer than "
        "the dosing window is read as shrinkage during dosing (uncapped, median 1.229, 56.5 per "
        "cent at or above growth) or as a stall spread over the whole span (capped below 1 by "
        "construction, 0.000 per cent at or above growth). Those are the only two readings and the "
        "back-test lands between them, at 1.41 of the trial's own 2.23."),
    "no_number_of_capped_agents_sums_past_the_ceiling": (
        "true, and it does not bite here, because the programme's other kills are not "
        "survival-derived: the epigenetic inhibitor's is bounded by demonstrated SHRINKAGE in vivo "
        "and the radioligand's comes from a human trial's own response data. The activator is the "
        "only survival-derived kill in the programme."),
}

WHOSE_MEASUREMENT_EACH_SWEEP_BOUND_IS = {
    "the_relay": "check not whether a sweep's bounds are sourced but WHOSE MEASUREMENT each bound "
                 "is; the bladder sweep started at the best result measured in that disease for a "
                 "DIFFERENT agent, which asserts the new agent is at least that good.",
    "the_activator's hazard ratio": "log HR ~ N(-0.80, 0.37), which IS Vail 1995's own sampling "
                                    "distribution for this agent in this tumour (two-sided p = "
                                    "0.031 against the trial's reported 0.029/0.037). Same agent, "
                                    "same disease. Correct.",
    "the closing agent's kill": "U(0.0, 2.5) since commit 10feb9e. It was U(1.0, 2.5) -- centred on "
                                "the agent's OWN demonstrated-shrinkage bound with half its mass "
                                "above it, which is the bladder shape with the agent's own number "
                                "rather than another agent's. Floored to zero this pass's "
                                "predecessor, costing under 3 points.",
    "the brake's discount": "U(0, 1) on a rate derived from this disease's own metronomic "
                            "cyclophosphamide survival, floored at zero because Matsuyama 2017 "
                            "found no gain. The floor is another trial's NEGATIVE, not another "
                            "agent's positive.",
    "the unmeasured side-effect rates": "a probit through a Beta(2,6) class anchor at MTD, labelled "
                                        "a class assumption. The bound is the CLASS's measurement, "
                                        "and it is used as a harm, where a loose bound over-charges "
                                        "and is harmless.",
    "verdict": "no bound on this line is another agent's best result standing in for this one's.",
}
