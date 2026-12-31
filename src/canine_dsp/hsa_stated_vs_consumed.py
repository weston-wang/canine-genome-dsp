"""Does the value a record STATES match the value the code CONSUMES?

Prompted by the lymph node line (2026-12-31), where 16 of 18 records failed a check of this shape
with no wrong number anywhere: the field states a MEASURED rate and the model consumes that rate
transformed, without saying so. A citation check cannot see it, because the citation is right. A
pointer test cannot see it, because the pointer is right. The record and the code disagree while
both look sourced.

This line has exactly the shape the relay predicted it would -- a per-session versus whole-course
distinction, and a probit on log dose -- so the divergences below are mostly LEGITIMATE
transformations that were simply never written beside the number. One is not a transformation at
all but two code paths consuming the same stated figure differently.

Direction matters as much as size. A transformation that raises a toxicity load is conservative and
harmless however large; one that raises a kill is the dangerous shape. Three of the four below are
conservative. The fourth makes one module more generous than another.
"""
from __future__ import annotations

import numpy as np

from canine_dsp import hsa_horizon as H


# =============================================================================================
# 1. THE UNDECLARED INTERACTION MULTIPLIER. The largest divergence on the line.
# =============================================================================================

THE_SYNERGY_MULTIPLIER = {
    "where_it_lives": "hsa_horizon.cumulative_toxicity line ~197 and hsa_toxicity.phase_load: "
                      "`synergy = rng.uniform(1.0, 2.0, n) if len(items) > 1 else ones`, applied "
                      "to the per-day hazard of EVERY agent on an axis that carries more than one.",
    "what_the_records_state": "a count and an exposure, e.g. ('checkpoint antibody', 'immune'): "
                              "3 events in 4,284 dog-days, Chon 2026. Nothing about an interaction.",
    "what_the_code_consumes": "that hazard multiplied by U(1.0, 2.0) whenever a second agent "
                              "shares the axis, so the consumed load is up to twice the rate the "
                              "record states.",
    "why_nobody_noticed": "it only ever RAISES a load, so it makes every gate harder and every "
                          "verdict more conservative. A transformation that runs against the "
                          "programme does not get questioned.",
    "why_it_still_has_to_be_written_down": "0.283 is the single most-quoted toxicity figure on "
                                           "this line -- it is in the status document, in the "
                                           "schedule record and on the published page -- and it "
                                           "sits 38% ABOVE the 0.205 the trials alone give, so "
                                           "28% of the consumed figure is the multiplier rather "
                                           "than the trial. The "
                                           "binding axis is affected too: marrow 0.136 -> 0.172 "
                                           "against a 0.33 budget. Anyone reading the LOADS table "
                                           "to check 0.283 cannot reproduce it.",
    "is_it_defensible": "yes, as a modelling choice: two agents on one organ plausibly interact, "
                        "and a factor of 1 to 2 is a reasonable bound. It is an ASSUMPTION, not a "
                        "measurement, and it was carried with neither label nor citation.",
}


def synergy_contribution(n: int = 20_000) -> dict:
    """How much of each axis load is the multiplier rather than the trial."""
    base = H.cumulative_toxicity(H.RECOMMENDED, n=n)
    real = np.random.default_rng

    class _NoSynergy:
        """Pass the same stream through, with the interaction factor forced to 1."""

        def __init__(self, inner):
            self._inner = inner

        def uniform(self, lo, hi, size):
            if (lo, hi) == (1.0, 2.0):
                return np.ones(size)
            return self._inner.uniform(lo, hi, size)

        def __getattr__(self, name):
            return getattr(self._inner, name)

    np.random.default_rng = lambda seed=None: _NoSynergy(real(seed))
    try:
        without = H.cumulative_toxicity(H.RECOMMENDED, n=n)
    finally:
        np.random.default_rng = real

    out = {}
    for axis, rec in base["axes"].items():
        stated = without["axes"][axis]["expected"]
        consumed = rec["expected"]
        if abs(consumed - stated) > 0.005:
            out[axis] = {"from_the_trials_alone": stated, "as_consumed": consumed,
                         "multiplier_share": round((consumed - stated) / consumed, 3),
                         "agents": rec["agents"]}
    return {"axes_where_the_multiplier_moves_the_load": out,
            "both_runs_pass_the_budget": bool(base["passes"] and without["passes"]),
            "direction": "conservative: the multiplier only raises load"}


# =============================================================================================
# 2. A DENOMINATOR THAT IS NOT THE SOURCE'S OWN COURSE LENGTH.
# =============================================================================================

THE_ACTIVATOR_DENOMINATOR = {
    "what_the_record_states": "'people, 36-week course, 20 of 204 with a related grade 3-5 event' "
                             "(Anderson 2014, PMID 23997016).",
    "what_the_code_consumes": "20 events in 204 x 200 = 40,800 person-days. A 36-week course is "
                              "252 days, not 200.",
    "the_effect": "the per-day hazard is 26% higher than the source's own course implies, and the "
                  "axis reads 0.228 where 204 x 252 gives 0.185.",
    "direction": "conservative, and the record already calls the human count an upper bound "
                 "because 83% of those people were on chemotherapy as well.",
    "what_is_wrong_with_it_anyway": "the number consumed is not the number stated, and the "
                                    "conversion is nowhere. A reader checking 0.228 against "
                                    "'20 of 204 over 36 weeks' gets 0.185 and concludes the model "
                                    "is wrong. 200 is not derived from anything; it looks like a "
                                    "round number for 'days on drug'.",
    "left_as_it_is": "deliberately, because changing it would LOWER a load, and lowering a load on "
                     "an unmeasured transfer is the one direction this line does not move an input "
                     "without evidence. It is now stated in the record instead.",
}


def activator_denominator_effect(n: int = 20_000) -> dict:
    key = ("macrophage activator", "inflammation")
    events, exposure, kind, source = H.LOADS[key]
    out = {}
    try:
        for label, days in (("as consumed, 200 day-units", 200), ("the source's 36 weeks", 252)):
            H.LOADS[key] = (events, 204 * days, kind, source)
            out[label] = H.cumulative_toxicity(H.RECOMMENDED, n=n)["axes"]["inflammation"]["expected"]
    finally:
        H.LOADS[key] = (events, exposure, kind, source)
    return out


# =============================================================================================
# 3. THE SAME STATED FIGURE CONSUMED TWO DIFFERENT WAYS. Not a transformation: a disagreement.
# =============================================================================================

THE_BRAKE_IS_CONSUMED_TWO_WAYS = {
    "what_every_record_states": "growth arrest 0.52 to 0.66, derived from 178 days to relapse on "
                                "low-dose oral chemotherapy against 60-86 untreated (Lana 2007).",
    "what_hsa_horizon_consumes": "U(0.52, 0.66) * U(0.0, 1.0) -- the range scaled by a second "
                                 "uniform, which sweeps the agent's effect from NOTHING to the "
                                 "measured arrest. That is the Matsuyama 2017 negative (PMID "
                                 "28892429: no significant gain from low-dose cyclophosphamide "
                                 "after doxorubicin) being honoured, and it is right.",
    "what_four_other_modules_consume": "plain U(0.52, 0.66): hsa_conditions, hsa_toxicity, "
                                       "hsa_input_ledger and hsa_forward_path_simulation. "
                                       "hsa_optimize.BRAKE_ARREST = 0.59 is the midpoint of the "
                                       "UNDISCOUNTED range.",
    "so_the_defect_is_not_the_transformation": "it is that the transformation reached ONE consumer. "
                                               "The negative is swept in the module that produced "
                                               "the clear-and-stop schedule and not in the module "
                                               "that prices the organs, so the optimiser is working "
                                               "with a brake twice as strong on average as the "
                                               "schedule simulation's.",
    "direction": "the OTHER way from the first two: the un-swept consumers are the GENEROUS ones. "
                 "This is the dangerous shape, a kill term consumed above the value its own "
                 "evidence supports.",
    "does_it_move_the_verdict": "no, and the reason is structural rather than lucky: the clone "
                                "that sets the verdict shrinks at +0.568 with none of the closing "
                                "agent, and the brake is not what closes the deciding route. It "
                                "moves a MARGIN, in a direction that flatters the margin.",
    "what_was_done": "stated in each record rather than silently unified. Unifying it means "
                     "choosing which consumer is right, and that is a modelling decision with a "
                     "margin attached, not a typo to correct. It is named here as the next "
                     "decision rather than taken quietly.",
}


# =============================================================================================
# 4. AN INERT PLACEHOLDER, AND WHICH CODE PATH USES IT (rule 11).
# =============================================================================================

THE_FLAT_SWEEP_THAT_IS_NOT_CONSUMED = {
    "the_entry": "('lomustine', 'marrow'): (None, None, 'unbacked', 'no count found; swept 0-0.5')",
    "what_the_code_consumes": "U(0.0, 0.5) -- a flat sweep over an unmeasured rate, which the "
                              "standing instruction forbids as generous dressed as neutral, and "
                              "which the derived-load method (class at MTD, Beta on 1 of 6, probit "
                              "on log dose) exists to replace.",
    "why_it_is_not_a_live_defect": "it is NEVER CONSUMED in the recommended schedule. "
                                   "Schedule.lomustine_in_block is False, so the agent is not in "
                                   "`given` and cumulative_toxicity never reaches this entry. The "
                                   "code path that would use it is an imaged-brain-disease "
                                   "schedule, which is reported separately and is not checked "
                                   "against the budget at all -- hsa_horizon says so in its own "
                                   "record.",
    "so_it_is_an_inert_placeholder": "named under rule 11 rather than listed as an open gap. If "
                                     "lomustine ever re-enters the routine block, this entry must "
                                     "be derived before the run, not swept.",
}


def divergences() -> dict:
    """Every load-bearing figure where the stated value and the consumed value differ."""
    return {
        "the_interaction_multiplier": {**THE_SYNERGY_MULTIPLIER, **synergy_contribution()},
        "the_activator_denominator": {**THE_ACTIVATOR_DENOMINATOR,
                                      "computed": activator_denominator_effect()},
        "the_brake_consumed_two_ways": THE_BRAKE_IS_CONSUMED_TWO_WAYS,
        "the_inert_flat_sweep": THE_FLAT_SWEEP_THAT_IS_NOT_CONSUMED,
        "transformations_that_ARE_stated_in_their_own_record": (
            "checked and clean: the probit on log dose through the class anchor "
            "(hsa_optimize._rate_at_fraction, stated in DERIVED_LOAD_METHOD); the whole-course "
            "projection 1-(1-rate)^(days/28) (stated in the budget definition); the time-ratio "
            "kill k = 1 - 1/ratio (stated beside every ratio); the radioligand's 50-100% overlap "
            "discount and its pro-rating over a 365-of-540-day window (stated where it is applied); "
            "and the Beta posterior 0.143 for the checkpoint platelet event, which the record "
            "states IS the posterior and not the raw 8.3%."
        ),
        "the_shape_to_carry": (
            "ask of every figure not 'is it cited' but 'is the value the code consumes the value "
            "this field states'. Three of the four found here are conservative transformations "
            "that were never written down, which is why no audit flagged them: an input that runs "
            "against the programme does not get questioned. The fourth is worse than a missing "
            "label -- the same stated figure is consumed two different ways by two modules, so one "
            "of them is generous, and that cannot be fixed by writing anything down."
        ),
    }
