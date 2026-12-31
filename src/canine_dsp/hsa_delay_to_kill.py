"""A survival delay converted into a kill rate, and the zeros that stand in for missing estimates.

Two structural findings from the mammary line (2026-12-31).

FIRST, AND IT REFRAMES THIS LINE'S DECISIVE OPEN ITEM. Converting a published survival time into a
kill rate yields a number MATHEMATICALLY BELOW GROWTH, however good the trial, because a tumour that
killed the dog later still grew. Their whole catalogue reaches 0.43 against a bar of 1.33 for that
reason alone. The consequence: an agent whose only evidence is a DELAY is not useless but
UNQUANTIFIABLE FOR CLOSURE, so closure must rest on agents with a CLEARANCE readout.

The macrophage activator's trial reports survival. So the question behind C2 may not be "is the
effect size real" but "to what interval is the measured gain attributed", and the arithmetic below
says that is the better framing: the two attributions disagree over exactly the share of the space
this line has been calling the corner.

SECOND. The failure of a fit is not evidence that the answer is zero -- their cure fraction was set
to zero in three of five stages because a curve would not fit, and the model then predicted 78%
recurrence against 76 of 350 measured. A zero is a claim like any other.
"""
from __future__ import annotations

import numpy as np


def two_attributions(n: int = 200_000, seed: int = 41) -> dict:
    """The same measured survival gain, attributed two ways.

    Both start from the trial's own hazard-ratio distribution and its control median. They differ
    only in the interval the gain is attributed to.
    """
    rng = np.random.default_rng(seed)
    hr = np.minimum(np.exp(rng.normal(-0.80, 0.37, n)), 1.0)
    control = rng.uniform(126, 172, n)
    gained = control * (1.0 / hr - 1.0)
    span = np.maximum(control / hr - 56.0, 1.0)
    tau = 10.0 ** rng.uniform(0.0, np.log10(3162.0), n)
    window = gained / (56.0 + tau * (1.0 - np.exp(-span / tau)))   # as hsa_horizon does it
    spread = gained / (control / hr)                               # as the mammary line does it
    return {
        "attributed_to_the_dosing_window": {
            "median_kill_as_a_multiple_of_growth": round(float(np.median(window)), 4),
            "share_at_or_above_growth": round(float((window >= 1).mean()), 3),
            "this_is_what_hsa_horizon_consumes": True,
        },
        "spread_over_the_survival_span": {
            "median_kill_as_a_multiple_of_growth": round(float(np.median(spread)), 4),
            "share_at_or_above_growth": round(float((spread >= 1).mean()), 3),
            "largest_value_anywhere_in_the_space": round(float(spread.max()), 3),
        },
        "the_theorem_holds": bool((spread < 1).all()),
    }


THE_CORNER_IS_THE_DISAGREEMENT = {
    "the_relay_s_theorem": "a kill rate derived by spreading a survival gain over the survival span "
                           "cannot reach growth, because a tumour that killed the dog later still "
                           "grew. Verified here: the largest value anywhere in 200,000 draws is "
                           "0.92 and the share at or above growth is EXACTLY ZERO.",
    "why_this_line_escapes_it": "hsa_horizon attributes the whole measured gain to the 56-day "
                                "DOSING WINDOW plus a swept persistence, not to the survival span. "
                                "That gives a median of 1.23 and puts 56.5% of the space at or "
                                "above growth.",
    "THE_REFRAMING": "43.5% of the space sits below growth on this line's own attribution, and that "
                     "is the share it has been calling THE CORNER. So the corner is not an "
                     "information gap about how strong the agent is -- it is the share of the space "
                     "in which the two attributions of the same measured gain disagree. The "
                     "pessimistic attribution is the relay's, and under it NO share of the space "
                     "closes on this agent.",
    "which_attribution_is_right": "neither is free. Attributing to the dosing window assumes the "
                                  "whole gain is bought while the drug is present; spreading over "
                                  "the span assumes the tumour grew at a reduced rate throughout, "
                                  "which is what a delay with no clearance readout looks like. The "
                                  "back-test is the tiebreaker and it lands BETWEEN them: at the "
                                  "trial's own eight-week course the model delivers 1.41 of the "
                                  "2.23 the trial's centre implies, so the window attribution is "
                                  "not fully realised in the simulation either "
                                  "(hsa_backtest.THE_FAULT_AND_WHY_IT_MATTERS).",
    "what_would_settle_it_is_not_a_measurement_request": "a clearance readout rather than a survival "
                                                        "readout for this agent. That is a property "
                                                        "of the EVIDENCE CLASS, not a test to be "
                                                        "ordered: the line already reports the "
                                                        "verdict with the activator removed "
                                                        "entirely, and the deciding clone still "
                                                        "shrinks at +0.568 on the other agents, "
                                                        "which is the honest answer to an "
                                                        "unquantifiable component.",
    "so_the_better_statement_of_C2": "not 'is the activator as strong as its trial measured' but "
                                     "'does a survival gain measured in 32 dogs license a kill rate "
                                     "at all'. The second question has a decidable answer and the "
                                     "first does not.",
}


THE_ZEROS_ON_THIS_LINE = (
    {"zero": "deaths = 0 for the targeted toxin (0 of 23) and the activator (0 of 16)",
     "is_it_a_stand_in": False,
     "why": "consumed through a Beta posterior with a +1/+1 prior, so 0 of 23 enters at about 2% "
            "and never at zero. This was fixed before tonight and the record says why."},
    {"zero": "the additivity floor, mix = 0", "is_it_a_stand_in": False,
     "why": "a swept END of a real prior (winner-takes-all is a coherent biological state), not a "
            "stand-in for an unavailable estimate."},
    {"zero": "organ shadow prices of exactly 0.0000 on every axis but marrow",
     "is_it_a_stand_in": False,
     "why": "COMPUTED by the solver, not assumed. A constraint with slack genuinely prices at zero."},
    {"zero": "the bone cell's residual", "is_it_a_stand_in": False,
     "why": "the share of dogs with a load-bearing deposit before the programme acts is SWEPT 0 to "
            "10%, not set to zero, and the cell is left PARTIALLY CLOSED precisely because the "
            "share is unmeasured. This is the case the relay asked about and it is the right shape "
            "already: an unmeasured share became a prior, and the mark records the uncertainty "
            "rather than resolving it either way."},
    {"zero": "a conditional procedure's harm charged at zero",
     "is_it_a_stand_in": True,
     "why": "THE ONE REAL INSTANCE, found and fixed earlier tonight by a different relay. Palliative "
            "bone radiotherapy was a credited closer with no row in the mortality ledger, so its "
            "charge was zero because the row did not exist. Now 1-3 anaesthetic episodes at the "
            "sick-dog rate. See hsa_double_charge.THE_RADIATION_COURSE_HAD_NO_ENTRY."},
)


def zeros(stand_ins_only: bool = False) -> list:
    return [z for z in THE_ZEROS_ON_THIS_LINE if z["is_it_a_stand_in"] or not stand_ins_only]


def audit() -> dict:
    a = two_attributions(n=50_000)
    return {
        "the_theorem_holds_here_too": a["the_theorem_holds"],
        "share_above_growth_window_attribution": a["attributed_to_the_dosing_window"][
            "share_at_or_above_growth"],
        "share_above_growth_spread_attribution": a["spread_over_the_survival_span"][
            "share_at_or_above_growth"],
        "zeros_censused": len(THE_ZEROS_ON_THIS_LINE),
        "zeros_that_stand_in_for_a_missing_estimate": [z["zero"] for z in zeros(True)],
        "already_fixed": True,
    }
