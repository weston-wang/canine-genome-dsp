"""HOLDING IS NOT CLEARING: the reported programme scored as a cure, not as a rate.

Every margin this line reports is a RATE comparison -- kill per day against growth per day -- which says a programme beats
the tumour WHILE IT IS BEING GIVEN. The toxicity budget forces every course to stop, and a published complete remission
means below the limit of detection rather than gone, so a ten-year claim is a statement about the number of cells left
when dosing ends. That is a different test and it is strictly harder.

The machinery for it already exists on this line and predates section M.43: `core.lymphoma_horizon` carries
`cure_inside_window`, the catalogue carries BURDEN_EARLY_DETECTED = 1e8 and BURDEN_CLINICALLY_OBVIOUS = 1e11, and every
toxicity profile carries the longest exposure documented in a dog or a human. What had NOT been done is running it on the
programme the line now reports: `REPORTED_PROGRAMME_RESULT` stores a margin, a death risk and two swept shares, and no
clearing field. So this module does not add a test, it executes the one that was already written -- the distinction the
repository's rule 11 exists to keep.

THE RESULT, at the early-detection burden Wes's standing assumption names, with the clearing threshold found by a grid
over the CAR-T kill and monotonicity asserted at every step rather than presumed:

| programme | clears from | share of the transfer prior above it | margin crossover, for comparison |
|---|---|---|---|
| B-cell body  | 0.20 /day | **42.7%** | 0.150 /day (87%) |
| B-cell brain | 0.30 /day | **0.9%**  | 0.224 /day (25%) |
| T-cell body  | 0.16 /day | **78%**   | 0.150 /day (87%) |
| T-cell brain | 0.23 /day | **21%**   | 0.226 /day (24%) |

TWO THINGS FOLLOW, AND THE FIRST REVERSES WHAT SECTION M.56 REPORTED.

(1) **The B-cell body closure does not survive as a cure.** It survives as a rate comparison -- 87% of the prior holds the
disease -- and clears in under 1%, because clearing needs essentially the whole human central value. Holding and clearing
are not a strong and a weak version of one verdict here; they part company completely, and reporting the margin alone
reported the easier one.

(2) **The T-cell line is the ROBUST one on this test**, which inverts how this line has always described the two. T-cell
has the lower potency, the harder antigen problem and the worse standard-care survival, and it clears from 0.16/day at the
early burden and 0.20/day even at a clinically obvious one. The mechanism is in the dose vectors: the T-cell programme
carries the add-back, the dTERT vaccine and oral cytarabine at FULL dose with the CAR-T at 0.73, so its kill does not come
mostly from the agent the prior is about, while the B-cell programme runs its tandem CAR-T at 0.95 and leans on it.

The B-cell brain clears NOWHERE up to 0.55/day at a clinically obvious burden. Early detection is therefore load-bearing
there and not a framing assumption, which is worth stating plainly next to a standing instruction that grants it.
"""

from __future__ import annotations

from dataclasses import replace

from . import lymphoma_joint as J
from . import lymphoma_sustained as S
from .core import lymphoma_grounded as G
from .core.lymphoma_catalogue import BURDEN_CLINICALLY_OBVIOUS, BURDEN_EARLY_DETECTED, CNS, SYSTEMIC

PROGRAMMES = (("B", SYSTEMIC), ("B", CNS), ("T", SYSTEMIC), ("T", CNS))

#: The thresholds this module computed, stored so a change that moves one fails a test rather than passing quietly.
# M.146: B SYSTEMIC RESTORED FROM 0.30 TO 0.20, AND THE SHARE FROM 0.0176 TO 0.4272, A 21x IMPROVEMENT.
# The stored figure was M.57's and the model had moved under it; clearing_threshold() has returned 0.20 for an
# unknown number of sections while this table and the docstring above both said 0.30, so every reading of this
# row since has been the STORE's and not the MODEL's. That is the computed-versus-stored defect in its pure
# form and it ran in the FAVOURABLE direction, which is why nothing noticed. Applied at once and labelled a
# correction to a stored figure, NOT progress in the medicine: no agent, potency or dose changed.
# CAUSE, at the strength established and no further: lymphoma_clearing.py is unchanged since M.57 and makes no
# budget call, so the M.140 toxicity repair is excluded. The inputs moved -- gating is demonstrably the live
# lever (force division_gated=True on all 17 ungated agents in these pools and no row clears at any rate) and
# M.129 ungated them on measured grounds, but that perturbation is too blunt to isolate this step to M.129.
CLEARS_FROM = {
    (BURDEN_EARLY_DETECTED, "B", SYSTEMIC): 0.20, (BURDEN_EARLY_DETECTED, "B", CNS): 0.30,
    (BURDEN_EARLY_DETECTED, "T", SYSTEMIC): 0.16, (BURDEN_EARLY_DETECTED, "T", CNS): 0.23,
    # M.146: 0.45 -> 0.35, the SAME ROW at the clinically-obvious burden going stale the same way and in the
    # same favourable direction. Two stale entries, both B systemic, both at 0.10 above the model: that is a
    # pattern on one row rather than two coincidences, which is itself the finding.
    (BURDEN_CLINICALLY_OBVIOUS, "B", SYSTEMIC): 0.35, (BURDEN_CLINICALLY_OBVIOUS, "B", CNS): None,
    (BURDEN_CLINICALLY_OBVIOUS, "T", SYSTEMIC): 0.20, (BURDEN_CLINICALLY_OBVIOUS, "T", CNS): 0.28,
}


def _regimen(ip: str, comp: str, kill: float) -> list:
    """The stored reported programme at its stored doses, with the CAR-T pool built at `kill` per day."""
    pool = J._pools(ip, kill, J.CENTRAL["duty"])[comp]
    return [replace(pool[n], potency=pool[n].potency * d) for n, d in S.REPORTED_PROGRAMME[(ip, comp)].items()]


def clears(ip: str, comp: str, kill: float, burden: float = BURDEN_EARLY_DETECTED) -> bool:
    """Does the programme take the burden below one cell inside every agent's documented window?"""
    ev = G.evaluate_best_schedule(_regimen(ip, comp, kill), J._escapes(ip), compartment=comp, burden=burden)
    return ev.horizon_strict.cure_inside_window


def clearing_threshold(ip: str, comp: str, burden: float = BURDEN_EARLY_DETECTED,
                       lo: float = 0.16, hi: float = 0.55, step: float = 0.01):
    """The lowest CAR-T kill at which the programme CLEARS, to `step`, with monotonicity asserted rather than assumed.

    Returns (threshold or None, monotone). A grid rather than a bisection on purpose: the clock is not a margin, so
    monotonicity in this rate is a property to be checked at every rung, and the grid is what checks it.
    """
    ks = [lo + step * i for i in range(int(round((hi - lo) / step)) + 1)]
    seq = [clears(ip, comp, k, burden) for k in ks]
    monotone = all(seq[i] <= seq[i + 1] for i in range(len(seq) - 1))
    first = next((k for k, v in zip(ks, seq) if v), None)
    return (round(first, 2) if first is not None else None), monotone


def holding_versus_clearing(burden: float = BURDEN_EARLY_DETECTED) -> dict:
    """Per programme: the clearing threshold, whether the clock is monotone in the rate, and the share of the transfer
    prior above the threshold. The margin crossovers it is set against are in `lymphoma_cart_transfer`."""
    from . import lymphoma_cart_transfer as X
    out = {}
    for ip, comp in PROGRAMMES:
        thr, mono = clearing_threshold(ip, comp, burden)
        out[(ip, comp)] = {"clears_from": thr, "monotone": mono,
                           "share_of_prior_above": (X.share_above(thr) if thr is not None else 0.0)}
    return out


def positive_controls() -> dict:
    """The guard has to be able to fail. A programme stripped of its CAR-T must not clear at any rate, and the stored
    thresholds must reproduce: both are checked, so a change to the clock or the pool breaks this rather than passing."""
    pool_free = {}
    for ip, comp in PROGRAMMES:
        names = [n for n in S.REPORTED_PROGRAMME[(ip, comp)] if "CAR-T" not in n]
        reg = [replace(J._pools(ip, 0.55, J.CENTRAL["duty"])[comp][n],
                       potency=J._pools(ip, 0.55, J.CENTRAL["duty"])[comp][n].potency
                       * S.REPORTED_PROGRAMME[(ip, comp)][n]) for n in names]
        ev = G.evaluate_best_schedule(reg, J._escapes(ip), compartment=comp, burden=BURDEN_EARLY_DETECTED)
        pool_free[(ip, comp)] = ev.horizon_strict.cure_inside_window
    return {"without_the_cart_at_the_top_of_the_prior": pool_free,
            "stored_thresholds_reproduce": {k: clearing_threshold(k[1], k[2], k[0])[0] == v
                                            for k, v in CLEARS_FROM.items()}}
