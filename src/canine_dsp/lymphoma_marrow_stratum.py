"""The marrow-infiltrated stratum, with its own route-by-site verdict (M.114).

M.112's coverage theorem named this stratum as the place a focal route's premise fails.  Carrying it as a
qualification on the existing rows would have been a share hiding a stratum, which this line's standing rule
forbids, so it is stored here with the arithmetic that decides it.

THE STRATUM IS REAL AND CUT-OFF-DEFINED, not a corner.  Marconato et al. 2013 (PMID 23735731,
doi 10.1016/j.tvjl.2013.05.003) prospectively staged 46 dogs with canine large B-cell lymphoma on a dose-intense
protocol and established 3% large CD21+ cells as the marrow cut-off with the strongest prognostic value;
Riondato et al. 2016 (PMID 26663674, doi 10.1002/cyto.b.21353) validated the assay and set 2.45%.

TWO SIDES, AND ONLY THE SECOND BITES.

(a) TOXICITY SURVIVES, for a reason that inverts M.113's fragility reading.  Marrow disease consumes marrow
capacity and so competes with drug myelosuppression.  But the stored programmes contain the allogeneic graft,
and `two_phase_budget` charges a compartment-replacing agent in two phases: phase 1 (conditioning and
pre-engraftment) is the graft alone at MARROW 0.600, leaving 0.400 of headroom, and phase 2's marrow limit is
RE-DERIVED because the compartment is new, so disease present at diagnosis does not charge it.  At the cut-off
the disease consumes of order 0.03 against 0.400.  The graft, whose loss M.113 showed is catastrophic to the B
row, is therefore also what makes this stratum affordable.

(b) THE KILL SIDE DOES NOT SURVIVE, and this is the verdict.  Both stored body closures break at a THREEFOLD
higher residual burden (table in `BURDEN_SENSITIVITY`).  Whether an infiltrated dog in complete remission carries
that is answered by the staged cohort's own outcomes rather than assumed: median time to progression 69 days
infiltrated against 149 not.  If relapse is declared at the same detectable burden D and both strata regrow at
the growth bar g, residual N0 = D*exp(-g*TTP), so the residual ratio between strata is exp(g*dTTP) -- 1372x if
the whole 80-day gap is extra residual, 1x if it is wholly faster regrowth.  Inverting for the 3x break point
gives the condition in `residual_share_that_still_closes`: AT MOST 15.2% of the gap (12.2 days) may be residual.
Nothing in the record supports that split and the paper points the other way, since infiltration correlated with
substage b and high LDH, both burden markers.  So both body rows are OPEN in this stratum, and the reason is
RECORDED AS REACHABLE BUT NOT DEEP ENOUGH (0.11 -> 0.13/day is a near-miss, not a collapse), because that calls
for a different search than unreachability does.

WHAT WOULD CHANGE IT: a measured residual burden after induction, stratified by marrow status -- which is a
measurement that would move a number, not an absence, so this is a verdict and not a gap under rule 11.
"""
from __future__ import annotations

import math

#: The established marrow cut-offs for calling a dog infiltrated. Not this model's choice; the field's.
MARROW_CUTOFFS = {"Marconato 2013 (PMID 23735731)": 0.03, "Riondato 2016 (PMID 26663674)": 0.0245}

#: Median time to progression by marrow status at the 3% cut-off, same cohort (PMID 23735731).
TTP_INFILTRATED_DAYS = 69
TTP_NOT_INFILTRATED_DAYS = 149

#: Phase-1 marrow load of the graft alone, and therefore the headroom marrow disease may consume.
PHASE_1_GRAFT_MARROW_LOAD = 0.600

#: Stored body rows re-verdicted at raised residual burden: burden -> {lineage: (kill/day, share)}.
BURDEN_SENSITIVITY = {
    1e8:  {"B": (0.11, 1.000), "T": (0.11, 1.000)},
    3e8:  {"B": (0.13, 0.979), "T": (0.13, 0.979)},
    1e9:  {"B": (0.16, 0.783), "T": (0.15, 0.864)},
    1e10: {"B": (0.20, 0.427), "T": (0.16, 0.783)},
}

#: The residual multiple at which both stored closures stop closing.
CLOSURE_BREAKS_AT_RESIDUAL_MULTIPLE = 3.0


def phase_1_marrow_headroom() -> float:
    """What marrow disease may consume before the conditioning phase breaches. 1.0 - the graft's own load."""
    return 1.0 - PHASE_1_GRAFT_MARROW_LOAD


def residual_ratio_from_ttp(residual_share_of_gap: float, growth_per_day: float) -> float:
    """exp(g * dTTP * share): the residual ratio implied if that share of the TTP gap is extra residual.

    The rest of the gap is attributed to faster regrowth. share=1 attributes it all to residual, share=0 none.
    """
    if not 0.0 <= residual_share_of_gap <= 1.0:
        raise ValueError(f"a share lies in [0, 1], got {residual_share_of_gap!r}")
    gap = TTP_NOT_INFILTRATED_DAYS - TTP_INFILTRATED_DAYS
    return math.exp(growth_per_day * gap * residual_share_of_gap)


def residual_share_that_still_closes(growth_per_day: float) -> float:
    """The largest share of the TTP gap that may be extra residual with both rows still closing."""
    gap = TTP_NOT_INFILTRATED_DAYS - TTP_INFILTRATED_DAYS
    return math.log(CLOSURE_BREAKS_AT_RESIDUAL_MULTIPLE) / (growth_per_day * gap)


def verdict(growth_per_day: float) -> dict:
    """The stratum's own route-by-site verdict, with the condition it would close under stated exactly."""
    share = residual_share_that_still_closes(growth_per_day)
    gap = TTP_NOT_INFILTRATED_DAYS - TTP_INFILTRATED_DAYS
    return {
        "stratum": "marrow infiltrated at or above the established cut-off",
        "toxicity_side": "SURVIVES: phase-1 headroom "
                         f"{phase_1_marrow_headroom():.3f} against about {max(MARROW_CUTOFFS.values()):.2f} "
                         "consumed at the cut-off, and phase 2's marrow limit is re-derived because the graft "
                         "replaces the compartment",
        "B_systemic": "OPEN",
        "T_systemic": "OPEN",
        "why_open": "reachable but not deep enough inside the window (0.11 -> 0.13/day is a near-miss)",
        "closes_only_if": f"at most {share:.1%} of the {gap}-day TTP gap ({share * gap:.1f} days) is extra "
                          f"residual and the remaining {(1 - share) * gap:.1f} days are faster regrowth",
        "evidence_points_the_other_way": "infiltration correlated with substage b and high LDH, both burden "
                                        "markers, which is the residual reading rather than the growth reading",
        "what_would_change_it": "a measured post-induction residual burden stratified by marrow status",
    }
