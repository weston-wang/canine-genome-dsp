"""M.148. THE TWO OPEN ROWS RE-READ AT EACH AGENT'S OWN POSTERIOR INSTEAD OF A FLAT QUANTILE.

Wes's standing rule: where an answer would otherwise rest on a measurement that does not exist, UPGRADE THE MODEL
AND RUN IT, rather than naming the assay. The upgrade available here is not hypothetical -- `lymphoma_corner_search
.posterior_bound_scale` already derives, per agent, the load multiplier supported at the 97.5th percentile of that
agent's OWN posterior, in place of the flat 90th-percentile reading `two_phase_budget` uses. An agent with a trial
anchor gets the ratio its trial supports (often BELOW 1, because linear de-rating and the stored ordinal judgement
both overcharge); an agent with only a class assumption gets the TOP of its class range. That is a prior whose mass
sits where the evidence does not exclude, which is the admissible form.

BOTH OPEN ROWS SURVIVE THE UPGRADE, AND THE B CNS CORNER WIDENS UNDER IT. Neither verdict depends on the flat
reading, which is the thing worth knowing and the reason this section exists.
"""
from __future__ import annotations

#: Multiplier at the 97.5th percentile of each agent's own posterior; 1.0 means the stored judgement is kept
#: because the agent has neither counts nor a class anchor, and that is FLAGGED rather than hidden.
B_CNS_POSTERIOR_MULTIPLIERS = {
    "tandem CD19/CD20 CAR-T, intraventricular/intrathecal [buildable]": 3.333,
    "tandem CD19/CD20 CAR-T (canine binder) [buildable]": 2.857,
    "cytarabine CRI (q14d)": 1.936,
    "cytarabine CRI (q7d)": 1.928,
    "continuous intrathecal cytarabine (pump) [buildable]": 1.000,
}

#: AND TWO AGENTS THE PROGRAMME ACTUALLY GIVES HAVE NO POSTERIOR ENTRY AT ALL. The intraventricular anti-CD20
#: antibody and the thiotepa consolidation are both in the stored B CNS programme and NEITHER appears in
#: `full_space` for this site, so the posterior reading covers only PART of the programme it is applied to. That
#: is the same structural gap as below, one level deeper: not merely that the vector cannot reach the budget, but
#: that the vector is not even defined over the whole programme. Recorded rather than quietly dropped, because a
#: sensitivity analysis over a subset of the agents is a statement about that subset.
AGENTS_WITH_NO_POSTERIOR_ENTRY = (
    "anti-CD20 monoclonal antibody, intraventricular/intrathecal [buildable]",
    "high-dose thiotepa-based consolidation with autologous stem-cell rescue",
)

#: THE B CNS COR­NER IS NOT AN ARTEFACT OF THE FLAT READING -- IT IS WIDER AT THE POSTERIOR. The construct that
#: carries the corner is UNDERCHARGED by 3.3x at the 97.5th percentile of its own posterior, so reading the loads
#: at the agents' own evidence makes the affordable intraventricular dose SMALLER, not larger, and the two
#: intervals of M.147 separate further. A corner that survives its own sensitivity analysis in the unfavourable
#: direction is a verdict about the programme rather than about the reading.
THE_CORNER_WIDENS = (
    "M.147 put closure at an intraventricular total of >= ~0.90 and affordability at <= ~0.74, at the flat 90th "
    "percentile. At each agent's own posterior the construct carrying that load is undercharged 3.3x, so the "
    "affordable ceiling falls and the gap grows. THE ROW IS OPEN UNDER BOTH READINGS, and the posterior reading "
    "is the unfavourable one, so no revision toward the evidence rescues it."
)

T_SYSTEMIC_POSTERIOR_MULTIPLIERS = {
    "cytarabine ocfosfate, oral continuous": 1.000,   # has counts; the posterior reproduces the stored charge
    "hydroxychloroquine (autophagy)": 0.793,          # overcharged: comes DOWN at its own posterior
    "CD5 + CD7 dual-target CAR-T (canine binder) [buildable]": 0.712,  # overcharged: comes DOWN
}

#: THE T SYSTEMIC SHORTFALL IS NOT RESCUED BY THE POSTERIOR READING, AND THIS IS A BOUND RATHER THAN AN ESTIMATE.
#: The phase-2 MARROW charge is 1.079 against 1.0, a shortfall of 0.079. Per-agent MARROW contributions by
#: leave-one-out: oral cytarabine 0.600, hydroxychloroquine 0.080, dual-target CAR-T 0.018, cyclophosphamide 0.018
#: (its drop makes GI bind instead), T-cell add-back and dTERT both NEGATIVE (~0.00). Only two contributors come
#: down at their own posteriors, and the total they can give back is bounded above by
#:     0.080 x (1 - 0.793) + 0.018 x (1 - 0.712) = 0.0166 + 0.0052 = 0.0218
#: which is strictly less than the 0.079 shortfall. SO THE ROW CANNOT BE CLOSED BY READING THE LOADS AT THEIR OWN
#: POSTERIORS, whatever else changes -- an inequality, not a sampled share, and it holds for every value inside
#: those posteriors because the multipliers are already read at the 97.5th percentile.
T_SYSTEMIC_SHORTFALL = 0.079
T_SYSTEMIC_MAX_POSTERIOR_RELIEF = 0.0218

#: THE MISATTRIBUTION, AND IT IS THE MOST USEFUL THING IN THIS SECTION. The row has been recorded since M.119 as
#: "the closer is not affordable on the T row". The decomposition says the closer contributes 0.080 of the 1.079
#: and that REMOVING IT LEAVES 0.999 -- a near-miss, not slack. Sixty per cent of the axis is ONE AGENT, oral
#: cytarabine at 0.600. So the row's problem is not the closer, and a search for a cheaper closer cannot fix it:
#: the closer would have to cost <= 0.001. M.145 also found oral cytarabine's marrow charge UNDERSTATED (grade
#: III-IV neutropenia uncharged; grade >=3 marrow events could reach 7 of 26, a charge up to 0.808 against the
#: stored 0.346), so this route is both the largest and the one whose figure is least flattering to us.
#: CORRECTED AT M.150 -- READ `lymphoma_charge_attribution.T_SYSTEMIC_MARROW` FOR THE SHARES. The figures below
#: are LEAVE-ONE-OUT DELTAS ("what does removing this buy"), not per-agent shares of the axis, and the two are
#: different quantities. The graft has no row here because it CANNOT be left out (compartment-replacing: dropping
#: it collapses the two-phase charge and the call raises), so its absence is a hole in the table rather than a
#: zero. The deltas themselves are correct for the question they answer, and the conclusion drawn from them --
#: that a cheaper closer cannot fix this row, since removing the closer leaves 0.999 -- stands on exactly that
#: question. What did NOT follow from them is attribution: M.150's exact decomposition gives oral cytarabine
#: 0.600 of 1.079 (55.6%) and the graft NONE of it.
WHERE_THE_SHORTFALL_ACTUALLY_SITS = {
    "oral cytarabine": 0.600, "hydroxychloroquine (the closer)": 0.080,
    "dual-target CAR-T": 0.018, "cyclophosphamide": 0.018,
    "T-cell add-back": -0.003, "dTERT vaccine": -0.002,
    "without the closer": 0.999, "with the closer": 1.079, "allowed": 1.0,
}

#: A STRUCTURAL GAP FOUND WHILE DOING THIS, worth more than either row. `posterior_bound_scale` HAS NO PATH INTO
#: `two_phase_budget`. The budget that decides every row verdict takes only a FLAT `level` quantile; the per-agent
#: posterior vector is consumed by `lymphoma_corner_search.search`, a different computation on a different object.
#: So the repo derives the right reading of its own harm evidence and CANNOT APPLY IT WHERE THE VERDICTS ARE MADE.
#: This is the cap-in-one-module-and-the-quantity-it-caps-in-another defect, on the harm side. Recorded, not
#: silently worked around: the figures above are therefore a BOUND on what the posterior reading could give back,
#: computed per agent, and not a budget re-run -- which is why the T systemic statement is framed as an inequality.
THE_POSTERIOR_VECTOR_CANNOT_REACH_THE_BUDGET = True


def the_posterior_reading_does_not_cover_the_whole_programme() -> bool:
    """Guard: the two uncovered agents are NAMED, so the scope of the sensitivity analysis is explicit and a
    later pass cannot read it as covering the programme."""
    return len(AGENTS_WITH_NO_POSTERIOR_ENTRY) == 2 and all(
        n not in B_CNS_POSTERIOR_MULTIPLIERS for n in AGENTS_WITH_NO_POSTERIOR_ENTRY)


def the_corner_widens_rather_than_closes_at_the_posterior() -> bool:
    """Guard: the agent carrying the B CNS corner is UNDERcharged at its own posterior, so the unfavourable
    direction is the evidential one. If this ever inverts, M.147's corner must be re-scored, not kept."""
    return B_CNS_POSTERIOR_MULTIPLIERS[
        "tandem CD19/CD20 CAR-T, intraventricular/intrathecal [buildable]"] > 1.0


def the_t_row_cannot_be_closed_by_the_posterior_reading() -> bool:
    """Guard: the relief available is bounded strictly below the shortfall. An inequality, so no value inside
    those posteriors closes the row."""
    relief = sum(WHERE_THE_SHORTFALL_ACTUALLY_SITS[k] * (1.0 - m) for k, m in
                 (("hydroxychloroquine (the closer)", 0.793), ("dual-target CAR-T", 0.712)))
    return abs(relief - T_SYSTEMIC_MAX_POSTERIOR_RELIEF) < 1e-3 and relief < T_SYSTEMIC_SHORTFALL


def the_shortfall_is_misattributed_to_the_closer() -> bool:
    """Guard: removing the closer leaves a NEAR-MISS and one agent carries most of the axis, so a cheaper closer
    cannot fix this row. Asserts the shape, not the figures."""
    w = WHERE_THE_SHORTFALL_ACTUALLY_SITS
    return (w["without the closer"] < w["allowed"]
            and w["allowed"] - w["without the closer"] < w["hydroxychloroquine (the closer)"]
            and w["oral cytarabine"] > 0.5 * (w["with the closer"] - w["allowed"]) * 5)
