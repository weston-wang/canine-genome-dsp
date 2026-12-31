"""Re-scoring the allogeneic graft with its risk and its benefit in the same currency.

THE FAULT. The graft entered this model with its benefit as a RATE (0.106/day gross, from a Poisson cure model on the dog
plateau fractions) and its risk as a POPULATION FIGURE (0.133, two deaths among fifteen dogs). A transplant is not a rate:
the donor marrow takes and holds, or it does not. Scoring it as a per-day kill lets the solver trade dose against it as
though a smaller transplant were a thing, and the shadow-price result that followed -- "the graft is not worth its
mortality at any cap" (section M.43) -- was obtained from that mismatched pair.

Two corrections, applied together because each alone is misleading.

(1) THE MORTALITY, CONDITIONED ON THE DOG THE PROGRAMME ACTUALLY TREATS. Both deaths in PMID 35789057 were dogs NOT in
remission at transplant, and every programme here transplants in remission. So the right denominator is the thirteen dogs
who were, among whom the count is ZERO. **This makes the graft look WORSE, not better**, and the reason is this line's own
rule rather than a judgement: a zero-event cohort never scores 0, it scores the rule-of-three bound, and 3/13 = 0.231
against the 0.133 it was carrying. Conditioning on the right dog shrank the denominator faster than it removed the deaths.
An earlier note on this line said the rejection "may not survive" the re-score; the opposite is true.

(2) THE BENEFIT, AS THE ONE-OFF IT IS. The record's own derivation is 2.6 e-folds, range 0.65-4.2, over a 166-day window.
Clearing a burden of 1e8 requires ln(1e8) = 18.42 e-folds. So the graft delivers **14% of the required log-kill at its
central estimate, 3.5% at the low end of its own range and 23% at the high end** -- for a 23% chance of killing the dog.

THE VERDICT IS UNCHANGED AND THE REASON IS STRONGER. The graft stays out, now because a one-off that removes a seventh of
what has to be removed cannot pay a near-one-in-four mortality, rather than because a shadow price computed from a rate
said so. The two agents affected are the DLA-identical graft and `total body irradiation + transplant`; the TBI component
is CONDITIONING, not therapy -- no kill of its own, access recorded, toxicity still charged -- which is how the blood line
files it, and its kind taxonomy (RATE / ONE_OFF_CLEARANCE / CONDITIONING) is the one to port here rather than invent a
second spelling of.
"""

from __future__ import annotations

import math

#: Both deaths were in dogs not in remission at transplant (PMID 35789057), and every programme here transplants in
#: remission, so the cohort that answers the question is the other thirteen.
DEATHS_IN_THE_WHOLE_SERIES = (2, 15)
DEATHS_AMONG_DOGS_TRANSPLANTED_IN_REMISSION = (0, 13)

#: The record's own derivation, in e-folds over a 166-day window, central and range.
EFOLDS = {"low": 0.65, "central": 2.6, "high": 4.2}
WINDOW_DAYS = 166

#: `core.lymphoma_catalogue.BURDEN_EARLY_DETECTED`, restated so this module's arithmetic is readable on its own.
BURDEN = 1e8


def conditioned_mortality() -> dict:
    """The graft's mortality for the dog the programme treats, under this line's own zero-event rule."""
    k, n = DEATHS_AMONG_DOGS_TRANSPLANTED_IN_REMISSION
    assert k == 0, "the rule-of-three bound applies only to a zero-event cohort"
    return {"point_estimate": 0.0, "rule_of_three_bound": round(3.0 / n, 3),
            "as_carried_before": 0.133,
            "direction": "WORSE: conditioning on the right dog shrank the denominator faster than it removed the deaths"}


def share_of_the_required_log_kill(burden: float = BURDEN) -> dict:
    """What a one-off of this size is worth against the clearing requirement, rather than against a growth rate."""
    need = math.log(burden)
    return {"e_folds_required": round(need, 2),
            **{k: round(v / need, 3) for k, v in EFOLDS.items()}}


def verdict() -> dict:
    """Risk and benefit in the same currency, which is the whole point: a share of a cure against a chance of death."""
    m = conditioned_mortality()
    s = share_of_the_required_log_kill()
    return {"mortality": m["rule_of_three_bound"], "share_of_cure_central": s["central"],
            "share_of_cure_range": (s["low"], s["high"]),
            "stays_out": s["high"] < 1.0,
            "why": "a one-off removing %.0f%% of what must be removed (%.0f-%.0f%% across its own range) cannot pay a %.0f%% "
                   "chance of death; the earlier rejection stands, on better grounds than the shadow price that produced it"
                   % (100 * s["central"], 100 * s["low"], 100 * s["high"], 100 * m["rule_of_three_bound"])}
