"""L5 and L7 under combination pricing: one route's text is wrong, the other's framing inverts.

Reports 085-088 worked L3, L4, L6, L8 and L10. L5 and L7 had not been examined. Both turn out to
be instances of the same single-agent pricing defect, and each yields a different kind of finding.

L5 -- the route's own text is wrong about its arm count
-------------------------------------------------------
``_decide_l5``'s ``candidate_mechanism`` says *"the route currently rests on one arm, so a
tolerability failure on the nitrosourea takes the whole route with it"*, and the mechanism field
asserts that *"every other arm priced here is division-gated"*. The arm table says otherwise.
Against the route's own requirement of ``kp >= 0.0284/day``, three arms clear it individually in
the quiescent state:

==========================  ======  ========  ==============  ===========
arm                         kill    q_ret     quiescent kill  antigen-dep
==========================  ======  ========  ==============  ===========
tandem CD19/CD20 effector   0.1410  **1.00**  0.1410          yes
caninized anti-CD20 mAb     0.0990  **1.00**  0.0990          yes
nitrosourea                 0.1500  0.30      0.0450          no
==========================  ======  ========  ==============  ===========

The two immune arms carry ``quiescent_retention = 1.00`` with the table's own justification
*"ADCC/CDC do not require division"* -- which is exactly the property L5 needs -- and deliver
**2.2x and 3.1x** the nitrosourea's quiescent kill. So the route does not rest on one arm; it
rests on the arm the route chose to price, while two better-retained arms sit in the same table.

**But correcting the count makes L5's position worse, not better**, because its binding state is
a conjunction and both rescuing arms are antigen-dependent:

================================================  ==================  ==========
state                                             kill (momp 0.50)    vs bar
================================================  ==================  ==========
quiescent only                                    0.3021/day          3.36x
quiescent + antigen-negative                      0.0621/day          0.69x
quiescent + antigen-negative + chemo-resistant    **0.0101/day**      **0.11x**
================================================  ==================  ==========

In the triple state the route delivers a ninth of the bar and fails even the modest 0.0284/day
persister requirement. L5 is priced against a single trait while its residual is a triple
conjunction -- the same shape report 086 found in L4.

L7 -- the artifact was the pricing, and the heterogeneity story inverts
-----------------------------------------------------------------------
``_decide_l7`` requires the resistant subclone to retain ``bar/k`` of backbone sensitivity, with
``k`` from ``BACKBONE_SWEEP`` -- again topping out at one agent:

* backbone top 0.270/day -> retained ``>= 0.3333``
* nine-arm combination 0.6653/day -> retained ``>= **0.1353**``
* at ``momp_retention = 1.00``, 1.0651/day -> retained ``>= 0.0845``

**The point value report 056 called an artifact closes at the combination.** 056's argument was
that holding retained sensitivity at a constant 0.30 gives ``0.30 * k < bar`` across the whole
backbone range, so the closeable stratum is empty, and that the emptiness was an artifact of the
point-value FORM. At the combination rate the constant needs no rescuing: ``0.30 * 0.6653 =
0.1996/day``, **2.22x the bar**. The stratum was empty because 0.30 was multiplied by a single
agent (``0.30 * 0.270 = 0.0810``, just under a 0.090 bar), not because it was a point value.

And the stratum itself moves from a minority tail to a majority:

=======  ================  ====================  ====================
kappa    backbone sweep    combination 0.6653    combination 1.0651
=======  ================  ====================  ====================
200.0    0.0070            **1.0000**            1.0000
20.0     0.0592            0.9630                0.9966
5.0      0.1316            0.7826                0.8833
1.0      0.2213            0.5241                0.5883
=======  ================  ====================  ====================

**The sign of the heterogeneity effect inverts.** Under single-agent pricing, spread HELPED --
0.0070 at kappa 200 rising to 0.2213 at kappa 1 -- because only an upper tail could reach the
bar. Under combination pricing, spread HURTS -- 1.0000 falling to 0.5241 -- because the
requirement now sits below the mean and only a lower tail can miss it. Report 056's framing
("allowing the quantity to vary creates the stratum") is therefore specific to single-agent
pricing and reverses under the combination. That is a correction to a recorded conclusion, not a
refinement of it.

Why neither route is promoted
-----------------------------
**L5 stays PARTIAL and its open site is now named more precisely**: not "no second
persister-directed mechanism" (there are two, both better-retained than the priced one) but "no
persister-directed mechanism that is also antigen-independent AND chemo-resistance-independent",
which is the triple state where the route delivers 0.11x the bar.

**L7 stays PARTIAL.** (SUPERSEDED in report 104: L7 is now CLOSED, by an arm that is not the
backbone, so no retained fraction gates it. This report promoted nothing and that is unchanged.)
Closure needs every dog to clear, i.e. a stratum of exactly 1.0000. That
holds at ``kappa = 200`` and fails at 20, 5 and 1 -- and ``kappa`` is unmeasured, because the
route's own citation (PMID 38961691) reports associations rather than a distribution. A stratum
of 0.9630 is 3.7% of dogs uncovered, which is PARTIAL by ``ClosureStatus``'s definition. The
improvement is large and real and it is not a closure.

**Ledger effect: none.** 3 CLOSED / 6 PARTIAL / 1 OPEN -> NOT DURABLE.

Mathematical assumptions
------------------------
* The combination rate 0.6653/day inherits report 084's full-dose simultaneity assumption: nine
  arms summed Bliss-independently as if all were delivered at full dose at once.
* L7's retained-sensitivity mean of 0.30 is the ledger's own assumed value, held fixed exactly as
  report 056 held it, so the comparison isolates the PRICING rather than the central estimate.
* The Beta concentration ``kappa`` is swept over the same four values report 056 used.

Limitations
-----------
No quantity here is newly measured. L5's quiescent retentions are transfers (report 040's
0.10-0.50 class bracket for the nitrosourea; the 1.00 for ADCC/CDC is a mechanistic claim, not a
canine measurement). L7's mean retained sensitivity and its spread are both unmeasured in dogs.
This module re-prices existing assumptions against the program the platform actually models; it
supplies no new evidence and promotes no route.
"""

from __future__ import annotations

import math
import random

from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY, state_kill_per_day
from canine_onc.escape.l7_stratification import (
    ASSUMED_RETAINED_SENSITIVITY,
    BACKBONE_SWEEP,
)

__all__ = [
    "KAPPA_SWEEP",
    "L5_PERSISTER_REQUIREMENT_PER_DAY",
    "L7_REQUIRED_RETAINED_BY_PRICING",
    "QUIESCENT_RETENTION_FULL_ARMS",
    "heterogeneity_helps_only_under_single_agent_pricing",
    "l5_arms_clearing_the_persister_requirement",
    "l5_binding_state_is_a_triple_conjunction",
    "l7_stratum_at_kill",
    "the_point_value_closes_under_combination_pricing",
]

#: L5's own requirement: persister-directed kill to clear 3 logs in 180 d at a 0.01/day wake rate.
L5_PERSISTER_REQUIREMENT_PER_DAY: float = 0.0284

#: Arms whose quiescent retention is total, with the arm table's own justification.
QUIESCENT_RETENTION_FULL_ARMS: dict[str, str] = {
    "caninized anti-CD20 mAb": "ADCC/CDC do not require division",
    "tandem CD19/CD20 effector": "effector lysis does not require division",
}

#: Beta concentrations report 056 swept, reused so the comparison isolates pricing.
KAPPA_SWEEP: tuple[float, ...] = (200.0, 20.0, 5.0, 1.0)

#: Retained sensitivity L7 demands, by what the backbone is priced as.
L7_REQUIRED_RETAINED_BY_PRICING: dict[str, float] = {
    "backbone sweep top (one agent, 0.270/day)": 0.3333,
    "nine-arm combination (0.6653/day, momp 0.50)": 0.1353,
    "nine-arm combination (1.0651/day, momp 1.00)": 0.0845,
}


def l5_arms_clearing_the_persister_requirement(
    arms: tuple, *, requirement_per_day: float = L5_PERSISTER_REQUIREMENT_PER_DAY
) -> dict:
    """Which arms clear L5's requirement in the quiescent state, individually."""
    rows = tuple(
        {
            "arm": a.name,
            "kill_per_day": a.kill_per_day,
            "quiescent_retention": a.quiescent_retention,
            "quiescent_kill_per_day": a.kill_per_day * a.quiescent_retention,
            "defeated_by_antigen_loss": a.defeated_by_antigen_loss,
            "clears_alone": a.kill_per_day * a.quiescent_retention >= requirement_per_day,
        }
        for a in sorted(arms, key=lambda x: -x.kill_per_day * x.quiescent_retention)
    )
    clearing = tuple(r for r in rows if r["clears_alone"])
    return {
        "requirement_per_day": requirement_per_day,
        "rows": rows,
        "arms_clearing_alone": tuple(r["arm"] for r in clearing),
        "count_clearing_alone": len(clearing),
        "the_route_claims_one_arm": (
            "_decide_l5's candidate_mechanism says 'the route currently rests on one arm' and "
            "its mechanism field says 'every other arm priced here is division-gated'. Both are "
            "contradicted by the arm table's own quiescent_retention values."
        ),
        "fully_retained_arms": dict(QUIESCENT_RETENTION_FULL_ARMS),
    }


def l5_binding_state_is_a_triple_conjunction(
    arms: tuple,
    *,
    momp_retention: float = 0.50,
    requirement_per_day: float = L5_PERSISTER_REQUIREMENT_PER_DAY,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> dict:
    """Why correcting L5's arm count makes its position worse rather than better."""
    if not 0.0 < momp_retention <= 1.0:
        raise ValueError("MOMP retention must lie in (0, 1]")
    states = (
        ("quiescent only", False, False),
        ("quiescent + antigen-negative", True, False),
        ("quiescent + antigen-negative + chemo-resistant", True, True),
    )
    rows = []
    for label, antigen_negative, chemo_resistant in states:
        traits = {
            "chemo_resistant": chemo_resistant,
            "antigen_negative": antigen_negative,
            "quiescent": True,
            "adherent": False,
            "plastic": False,
        }
        kill = state_kill_per_day(
            arms, traits, in_cns=False, momp_retention=momp_retention
        )
        rows.append(
            {
                "state": label,
                "kill_per_day": kill,
                "fold_over_bar": kill / bar_per_day,
                "clears_bar": kill >= bar_per_day,
                "clears_persister_requirement": kill >= requirement_per_day,
            }
        )
    return {
        "momp_retention": momp_retention,
        "rows": tuple(rows),
        "binding_state": rows[-1]["state"],
        "binding_fold": rows[-1]["fold_over_bar"],
        "why_the_correction_hurts": (
            "both arms that rescue the quiescent state are antigen-dependent, and the priced "
            "nitrosourea is chemo-resistance-dependent, so the triple state strips all three"
        ),
        "the_open_site_renamed": (
            "not 'no second persister-directed mechanism' -- there are two, both better retained "
            "than the priced one -- but 'no persister-directed mechanism that is ALSO "
            "antigen-independent and chemo-resistance-independent'"
        ),
    }


def l7_stratum_at_kill(
    kappa: float,
    kill_per_day: float | None = None,
    *,
    mean_retained: float = ASSUMED_RETAINED_SENSITIVITY,
    draws: int = 20000,
    seed: int = 0,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> float:
    """P(a dog closes) at a FIXED combination kill, or over BACKBONE_SWEEP when kill is None."""
    if kappa <= 0.0:
        raise ValueError("Beta concentration must be positive")
    if draws <= 0:
        raise ValueError("a Monte Carlo needs at least one draw")
    if kill_per_day is not None and kill_per_day <= 0.0:
        raise ValueError("the combination kill must be positive")
    a, b = mean_retained * kappa, (1.0 - mean_retained) * kappa
    lo, hi = BACKBONE_SWEEP
    rng = random.Random(seed)
    hits = 0
    for _ in range(draws):
        retained = rng.betavariate(a, b)
        k = (
            kill_per_day
            if kill_per_day is not None
            else math.exp(rng.uniform(math.log(lo), math.log(hi)))
        )
        if retained * k >= bar_per_day:
            hits += 1
    return hits / draws


def the_point_value_closes_under_combination_pricing(
    arms: tuple,
    *,
    mean_retained: float = ASSUMED_RETAINED_SENSITIVITY,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> dict:
    """Report 056 called the empty stratum an artifact of the point value. It was the pricing."""
    naive = {
        "chemo_resistant": False, "antigen_negative": False, "quiescent": False,
        "adherent": False, "plastic": False,
    }
    combination = state_kill_per_day(arms, naive, in_cns=False, momp_retention=0.50)
    single = BACKBONE_SWEEP[1]
    return {
        "mean_retained": mean_retained,
        "single_agent_kill_per_day": single,
        "point_value_at_single_agent": mean_retained * single,
        "point_value_closes_at_single_agent": mean_retained * single >= bar_per_day,
        "combination_kill_per_day": combination,
        "point_value_at_combination": mean_retained * combination,
        "point_value_closes_at_combination": mean_retained * combination >= bar_per_day,
        "fold_over_bar_at_combination": mean_retained * combination / bar_per_day,
        "required_retained_at_single_agent": bar_per_day / single,
        "required_retained_at_combination": bar_per_day / combination,
        "what_056_concluded": (
            "that holding retained sensitivity at a constant 0.30 gives an empty closeable "
            "stratum, and that the emptiness was an artifact of the point-value FORM"
        ),
        "what_this_shows": (
            "the stratum was empty because 0.30 was multiplied by ONE AGENT (0.30 * 0.270 = "
            "0.0810, just under a 0.090 bar). At the combination the constant needs no rescuing."
        ),
    }


def heterogeneity_helps_only_under_single_agent_pricing(
    arms: tuple,
    *,
    kappas: tuple[float, ...] = KAPPA_SWEEP,
    draws: int = 20000,
    seed: int = 0,
) -> dict:
    """The sign of the heterogeneity effect inverts between the two pricings."""
    naive = {
        "chemo_resistant": False, "antigen_negative": False, "quiescent": False,
        "adherent": False, "plastic": False,
    }
    combination = state_kill_per_day(arms, naive, in_cns=False, momp_retention=0.50)
    sweep = tuple(l7_stratum_at_kill(k, None, draws=draws, seed=seed) for k in kappas)
    combo = tuple(
        l7_stratum_at_kill(k, combination, draws=draws, seed=seed) for k in kappas
    )
    # kappas descend from homogeneous to heterogeneous, so "spread helps" means ascending.
    spread_helps_under_sweep = list(sweep) == sorted(sweep)
    spread_helps_under_combination = list(combo) == sorted(combo)
    return {
        "kappas_homogeneous_to_heterogeneous": kappas,
        "stratum_under_backbone_sweep": sweep,
        "stratum_under_combination": combo,
        "combination_kill_per_day": combination,
        "spread_helps_under_single_agent_pricing": spread_helps_under_sweep,
        "spread_helps_under_combination_pricing": spread_helps_under_combination,
        "the_sign_inverts": spread_helps_under_sweep != spread_helps_under_combination,
        "why": (
            "under single-agent pricing the requirement sits ABOVE the mean, so only an upper "
            "tail reaches the bar and spread is the route's friend. Under combination pricing it "
            "sits BELOW the mean, so only a lower tail misses and spread is its enemy."
        ),
        "what_this_corrects": (
            "report 056's framing -- that allowing the quantity to vary is what creates the "
            "stratum -- is specific to single-agent pricing and reverses under the combination"
        ),
        "still_partial": (
            "closure needs a stratum of exactly 1.0000, which holds only at the most homogeneous "
            "kappa; kappa is unmeasured, because PMID 38961691 reports associations rather than "
            "a distribution"
        ),
    }
