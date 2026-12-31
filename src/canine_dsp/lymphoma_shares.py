"""Every percentage this line publishes, with the AXIS it is a share of and the GATE it speaks to.

The fault this exists to stop, found on another line: its "43%" and "33%" were the share of drawn worlds in which every
organ load stayed inside the budget -- the TOXICITY axis -- while its counts were tumour residual at the central estimate.
Two different gates, so they neither multiply nor compare, and a reader had to infer which was which. A TOXICITY SHARE AND
A CLOSURE SHARE READ ALIKE AND ARE NOT COMPARABLE. That line's guard, written expecting to confirm four declarations,
failed on first run and named four more.

This line now publishes four kinds of percentage at once -- a share of the transfer prior for HOLDING, a share of the same
prior for CLEARING, a budget-feasibility share, and a mortality frequency that is not a share of any prior at all -- so
each is declared here and nothing may be published undeclared.

TWO AXES AND THREE GATES ARE IN USE:

  axis TRANSFER   the prior on how much of the human CAR-T kill carries into a dog (`lymphoma_cart_transfer.TRANSFER`)
  axis TOXICITY   the per-agent posterior over organ loads, drawn from each trial's own counts
  axis JOINT      the whole unknowns sweep (`lymphoma_unknowns_mc`), which moves several inputs at once

  gate HOLDING    the programme's kill rate beats the growth rate while it is being given
  gate CLEARING   the burden goes below one cell inside every agent's documented window
  gate BUDGET     every organ axis stays at or under 1.0

A mortality is NONE of these: it is a frequency in a named cohort, and saying "30%" beside an "87%" invites exactly the
comparison that cannot be made.
"""

from __future__ import annotations

TRANSFER, TOXICITY, JOINT, COHORT = "TRANSFER", "TOXICITY", "JOINT", "COHORT (not a prior)"
HOLDING, CLEARING, BUDGET, NONE = "HOLDING", "CLEARING", "BUDGET", "no gate: a frequency"

#: name -> (axis, gate, value, where it is published, one line on what it means)
DECLARED = {
    "M.56 margin crossover share, B body": (TRANSFER, HOLDING, 0.87, "M.56",
        "share of the transfer prior at which the kill rate still beats growth in the body"),
    "M.56 margin crossover share, T body": (TRANSFER, HOLDING, 0.87, "M.56", "as above, T lineage"),
    "M.56 margin crossover share, B brain": (TRANSFER, HOLDING, 0.25, "M.56", "as above, behind the barrier"),
    "M.56 margin crossover share, T brain": (TRANSFER, HOLDING, 0.24, "M.56", "as above, T lineage"),
    "M.57 clearing share, B body": (TRANSFER, CLEARING, 0.009, "M.57",
        "share of the SAME prior at which the burden actually reaches zero inside the window"),
    "M.57 clearing share, B brain": (TRANSFER, CLEARING, 0.009, "M.57", "as above"),
    "M.57 clearing share, T body": (TRANSFER, CLEARING, 0.78, "M.57", "as above"),
    "M.57 clearing share, T brain": (TRANSFER, CLEARING, 0.21, "M.57", "as above"),
    "share_inside_budget, B body": (TOXICITY, BUDGET, 0.975, "REPORTED_PROGRAMME_RESULT",
        "share of drawn worlds in which every organ axis stays at or under 1.0"),
    "share_inside_budget, T body": (TOXICITY, BUDGET, 0.998, "REPORTED_PROGRAMME_RESULT", "as above"),
    "share_inside_budget, B brain": (TOXICITY, BUDGET, 0.902, "REPORTED_PROGRAMME_RESULT", "as above"),
    "share_inside_budget, T brain": (TOXICITY, BUDGET, 1.000, "REPORTED_PROGRAMME_RESULT", "as above"),
    "share_closed, all four": (JOINT, HOLDING, 1.00, "REPORTED_PROGRAMME_RESULT",
        "share of the joint unknowns sweep in which every reachable route still holds"),
    "M.62 graft mortality ceiling": (COHORT, NONE, 0.30, "M.62",
        "rule-of-three ceiling on 0 deaths in the 10 in-remission dogs; NOT a share of any prior"),
    "M.62 graft mortality counting the post-discharge death": (COHORT, NONE, 0.10, "M.62", "1 of the same 10"),
    "M.62 graft benefit past four years": (COHORT, NONE, 0.80, "M.62", "8 of the same 10 dogs; the paper's own outcome"),
}

#: Not a share and deliberately not in the table above: section M.58's cap sweep publishes THRESHOLDS in cap units
#: (T body 0.159, T brain 0.300) against HOLDING margins, with no prior over the cap at all.
CAP_SWEEP_IS_NOT_A_SHARE = {"axis": TOXICITY, "gate": HOLDING, "units": "the cap itself, not a probability"}


def comparable(a: str, b: str) -> bool:
    """Two published percentages may be compared only when they share an axis AND a gate."""
    (ax1, g1, *_), (ax2, g2, *_) = DECLARED[a], DECLARED[b]
    return ax1 == ax2 and g1 == g2


def undeclared(values: dict) -> list:
    """Anything a caller is about to publish that is not declared here. The guard, not the documentation."""
    return sorted(k for k in values if k not in DECLARED)


def positive_controls() -> dict:
    """The traps this is for: a holding share and a clearing share off the same prior must NOT be comparable, and neither
    must a budget share and a closure share, even though all three read as percentages."""
    return {
        "holding_vs_clearing_on_one_prior": comparable("M.56 margin crossover share, B body",
                                                       "M.57 clearing share, B body"),
        "budget_vs_closure": comparable("share_inside_budget, B body", "share_closed, all four"),
        "same_axis_same_gate": comparable("M.57 clearing share, T body", "M.57 clearing share, T brain"),
        "a_mortality_is_not_a_share": DECLARED["M.62 graft mortality ceiling"][1] == NONE,
    }
