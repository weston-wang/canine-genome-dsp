"""The T-lineage CNS row: a named corner, stated as disjoint intervals in one dose (M.118).

This is the last row on the line that does not close, and it is reported as a corner with its computation rather
than as a residue. Three things were tried in order, each as a proposition; the first two disposed of candidate
explanations and the third produced the corner.

(1) IS IT THE CLOSER'S BRAIN EXPOSURE? NO -- the row saturates.  The closer that took the both-antigens-lost row
improves this one too (0.23/day share 0.213 -> 0.17/day share 0.694) and is AFFORDABLE under the two-phase
charge, which contradicts M.102's single-phase refusal of it on MARROW 1.184.  Its brain exposure was an
UNSOURCED 0.3, so it was derived: rat tissue-to-plasma chloroquine ratios put brain in the 11-66 bracket (Liu and
Jusko, PMID 33277347, doi 10.1124/jpet.120.000385) against the MEASURED canine tumour ratio of about 100 (PMID
24991836), giving a brain-to-tumour exposure of 0.11 to 0.66.  The stored 0.3 sits inside that.  DIRECTION, per
the cross-compound rule: chloroquine and hydroxychloroquine differ by one hydroxyethyl group, HCQ being slightly
LESS lipophilic, so the chloroquine ratio is a CEILING for HCQ; and because this figure enters as an ACCESS
multiplier on kill, a ceiling FLATTERS, so the FLOOR (0.11) is the admissible end.  It does not matter either
way: the row returns 0.17/day share 0.694 at access 0.3, 0.66 and 1.00 alike, and 0.20/day share 0.427 at the
0.11 floor.  SO IMPROVING BRAIN EXPOSURE BUYS NOTHING HERE and the unsourced figure was not load-bearing above
0.3.

(2) DO THE REFUSALS CONCENTRATE ON ONE ORGAN? YES, AND IT IS NOT THE OBVIOUS ONE.  Of the four catalogue
additions that improve on the 0.694 baseline, three breach CNS_LOCAL and one breaches IMMUNE_MEDIATED -- but the
two that reach share 1.000 are both CD7-directed constructs, and the systemic one breaches IMMUNE_MEDIATED rather
than the CNS axis.  Both breach AT THE CENTRAL ESTIMATE as well as at the 90th percentile (1.179 and 1.159), so
these are real refusals and not the over-charging reading M.101 caught.

(3) THE CORNER.  Closure of this row requires a SECOND T-cell-directed construct, and every such construct loads
IMMUNE_MEDIATED as its own on-target mechanism: CD5 and CD7 are pan-T antigens, so depleting the tumour depletes
normal T cells.  PER THE STANDING RULE THAT IS A MECHANISM, NOT AN OFF-TARGET EFFECT, AND CANNOT BE ENGINEERED
AWAY AT THAT TARGET -- a better construct against CD5 or CD7 does not help; only a different target or a
non-T-directed kill would.  Sweeping the dual-target construct's dose with the CD7 construct at full dose gives
two requirements that are intervals in the same variable:

    CLOSURE  needs dual-target dose >= 0.95   (at 0.90 the share falls to 0.979)
    BUDGET   needs dual-target dose <= 0.70   (central IMMUNE_MEDIATED 0.986 at 0.70, 1.052 at 0.80)

THE TWO INTERVALS ARE DISJOINT.  That is the whole statement: there is no dose at which this row both clears and
is affordable, and the gap is a factor of about 1.36 in that dose, or about 15% on the immune budget (1.152
against 1.0 at the lowest closing dose).  Reducing the OTHER construct instead was also tried and is worse: the
share falls at every step from 1.000 at full dose, so the closure needs that one at full.

WHY THE GAP IS SMALL ENOUGH TO BE WORTH RECORDING RATHER THAN ABANDONING: 15% on one organ's budget is the size
of gap that a single measured event rate moves.  Both constructs' immune loads rest on ZERO-EVENT rule-of-three
bounds (M.42: the CD5+CD7 construct is anchored on 0 of 9 dogs), which OVER-charge by construction -- so the
honest statement is that the corner is real at the evidence now in hand, and one canine series reporting actual
immune-mediated event rates for either construct would move it in either direction.  That is a measurement that
changes a number, not an absence.
"""
from __future__ import annotations

#: The two requirements, as intervals in the dual-target construct's dose with the CD7 construct at full dose.
CLOSURE_NEEDS_DUAL_DOSE_AT_LEAST = 0.95
BUDGET_NEEDS_DUAL_DOSE_AT_MOST = 0.70

#: dose -> (required kill per day, share of the transfer prior, central IMMUNE_MEDIATED load). Computed.
DUAL_DOSE_SWEEP = {
    0.99: (0.12, 1.000, 1.179),
    0.95: (0.12, 1.000, 1.152),
    0.90: (0.13, 0.979, 1.119),
    0.80: (0.13, 0.979, 1.052),
    0.70: (0.14, 0.931, 0.986),
    0.60: (0.15, 0.864, 0.919),
}

#: The closer's brain exposure, derived rather than left unsourced. Floor is the admissible end.
BRAIN_ACCESS_BRACKET = (0.11, 0.66)
BRAIN_ACCESS_STORED = 0.30
BRAIN_ACCESS_SOURCE = ("rat tissue-to-plasma chloroquine ratios, brain in the 11-66 bracket (PMID 33277347), "
                       "against the measured canine tumour ratio of about 100 (PMID 24991836)")
BRAIN_ACCESS_DIRECTION = ("chloroquine and hydroxychloroquine differ by one hydroxyethyl group, HCQ slightly LESS "
                          "lipophilic, so the chloroquine ratio is a CEILING for HCQ; the figure enters as an "
                          "ACCESS multiplier on kill, where a ceiling FLATTERS, so the floor is admissible")

#: Row verdict by the closer's brain access: it saturates, so this is not what binds.
BY_BRAIN_ACCESS = {0.11: (0.20, 0.427), 0.30: (0.17, 0.694), 0.66: (0.17, 0.694), 1.00: (0.17, 0.694)}

#: M.119 -- THE SATURATION CHECKED TWO WAYS, AFTER SPLEEN WITHDREW ITS OWN SATURATION RESULT. Spleen reported a
#: row saturating in deposit size; the identity was real and the REASON was wrong -- a clamp at one cell caught
#: 98.6% of cases, so every centile returned the one-cell requirement. A clamp, not a saturation. And the
#: requirement here is found by a GRID SEARCH at rate_step=0.01, so three equal table entries could equally be
#: three distinct thresholds inside one grid cell. Both possibilities are excluded:
#:
#: (a) RE-RUN AT A TEN-TIMES FINER GRID. rate_step=0.001 gives 0.199 / 0.168 / 0.168 / 0.168 -- still two distinct
#:     values, in the same places. So it is not quantisation.
#: (b) AND THE REASON, WHICH IS THE FORM THAT CANNOT HAVE THE DEFECT, because it is a proof and not a table.
#:     The requirement is a MAXIMUM over lineages of each lineage's own requirement. At every access at or above
#:     0.30 the argmax is E5, THE QUIESCENT EFFLUX-HIGH PROGENITOR, clearing on day 189.55 identically -- and
#:     hydroxychloroquine carries efflux_substrate=True, so IT CANNOT REACH E5 AT ANY ACCESS WHATEVER. A maximum
#:     is independent of a parameter that only enters non-argmax terms, so the row is independent of HCQ's brain
#:     access by CONSTRUCTION above the crossover, not by coincidence. Below it (0.11) an HCQ-reachable lineage
#:     becomes the argmax again, which is exactly why 0.11 differs and why the table is not constant.
SATURATION_IS_STRUCTURAL = {
    "fine_grid_0_001": {0.11: 0.199, 0.30: 0.168, 0.66: 0.168, 1.00: 0.168},
    "binding_lineage_at_and_above_0_30": "E5 quiescent efflux-high lymphoid progenitor",
    "clear_day_identical": 189.55,
    "why_the_closer_cannot_touch_it": "hydroxychloroquine is efflux_substrate=True, so it never reaches E5",
    "the_proof": ("a requirement that is a maximum over lineages does not depend on a parameter appearing only in "
                  "non-argmax terms; above access 0.30 the argmax is a lineage the closer is structurally excluded "
                  "from, so no increase in its brain access can move the row"),
    "why_the_table_is_not_constant": "below the crossover an HCQ-reachable lineage is the argmax again, which is "
                                     "what the 0.11 entry shows",
    # M.119, THIRD CHECK, relayed from histiocyte: AN ARGMAX-BASED INDEPENDENCE PROOF IS ONLY AS STRONG AS THE
    # ARGMAX BEING STABLE OVER THE WHOLE ADMISSIBLE SET. Histiocyte built this same form and found its argmax
    # MOVES -- at the least favourable reading of one parameter the argmax became a row that DOES carry the drug
    # term, and its requirement rose from 0.279 to 0.353. So the argmax was swept here rather than asserted, over
    # the two parameters the row depends on, and it does not move:
    #   burden 1e8 and 1e9 (ten-fold), window at half, stored and double (25 / 50 / 100 days) -- six combinations,
    #   and in EVERY ONE the argmax is E5 and the requirement is identical across access 0.30, 0.66 and 1.00.
    #   The requirement itself moves with burden (0.17 -> 0.19) and not at all with the window, which is the
    #   evidence that the sweep is live rather than decorative.
    "argmax_swept_not_asserted": {
        "burdens": (1e8, 1e9), "windows": (25.0, 50.0, 100.0),
        "argmax_everywhere": "E5 quiescent efflux-high lymphoid progenitor",
        "requirement_by_burden": {1e8: 0.17, 1e9: 0.19},
        "access_saturates_in_all_six": True,
    },
    # AND THE PAIRED CHECK, because a proof conditional on a parameter plus a silent flattering read of that
    # parameter looks exactly like an unconditional proof. Census of every min/max in this section's modules, each
    # asked whether it is a physical floor or a choice of the flattering reading. Clean, directions VERIFIED rather
    # than read off the comment beside them: max(COURSE_DAYS) takes the LONGEST course, so the most cumulative
    # exposure and the pessimistic end for the ocular bound; min(break-even thresholds) takes the SHORTEST window,
    # hence the LOWEST coverage a focal route would need, which is the end most favourable to the route being
    # argued against; max(MARROW_CUTOFFS) takes the HIGHER cut-off, so the most marrow consumed and the hardest
    # test of the headroom claim. All three run against the argument they appear in.
    "min_max_census": "3 calls, all conservative, directions verified not assumed",
}


def the_intervals_are_disjoint() -> dict:
    """The corner as a checkable statement, not a sweep."""
    gap = CLOSURE_NEEDS_DUAL_DOSE_AT_LEAST / BUDGET_NEEDS_DUAL_DOSE_AT_MOST
    return {
        "closure_needs_at_least": CLOSURE_NEEDS_DUAL_DOSE_AT_LEAST,
        "budget_needs_at_most": BUDGET_NEEDS_DUAL_DOSE_AT_MOST,
        "disjoint": CLOSURE_NEEDS_DUAL_DOSE_AT_LEAST > BUDGET_NEEDS_DUAL_DOSE_AT_MOST,
        "gap_in_dose": gap,
        "gap_on_the_immune_budget": DUAL_DOSE_SWEEP[CLOSURE_NEEDS_DUAL_DOSE_AT_LEAST][2] - 1.0,
        "why_not_engineerable": "CD5 and CD7 are pan-T antigens, so the immune load is the construct's own "
                                "on-target mechanism and not an off-target effect; a better construct against "
                                "either antigen does not help, only a different target or a non-T-directed kill",
        "what_would_move_it": "both loads rest on zero-event rule-of-three bounds, which over-charge by "
                              "construction; one canine series reporting actual immune-mediated event rates for "
                              "either construct would move this in either direction",
    }


def brain_exposure_is_not_what_binds() -> dict:
    """The first candidate explanation, disposed of: the row saturates in the closer's brain access."""
    return {
        "bracket": BRAIN_ACCESS_BRACKET,
        "stored": BRAIN_ACCESS_STORED,
        "source": BRAIN_ACCESS_SOURCE,
        "direction": BRAIN_ACCESS_DIRECTION,
        "by_access": BY_BRAIN_ACCESS,
        "conclusion": "the row returns 0.17/day share 0.694 at access 0.30, 0.66 and 1.00 alike, so improving "
                      "brain exposure buys nothing and the unsourced figure was not load-bearing above 0.3",
    }

# --- SUPERSEDED AT M.140 -------------------------------------------------------------------------------
SUPERSEDED_AT_M140 = (
    "M.118's verdict on the T CNS row is SUPERSEDED, and the arithmetic in this module is NOT withdrawn: it was "
    "correct for the budget it was computed against. What changed is the budget, not the medicine. "
    "lymphoma_clearing_objective.budget_ok floored the Jeffreys posterior at 1.0 on every axis, so each agent's "
    "stored rule-of-three bound was an ABSOLUTE FLOOR on its charge and the posterior could only ever raise a "
    "charge, never lower one. With that repaired -- and with an axis ORGAN_OF_INJURY copied from the anchored "
    "axis counting as anchored, since it is the same observation -- the row closes at 0.09/day, below the "
    "transfer prior's 0.119 floor, with the budget passing at both the 90th percentile and the central "
    "estimate. See lymphoma_t_cns_closure. The intervals this module reports as DISJOINT now OVERLAP, which is "
    "exactly what M.118's own guard was written to catch, and it caught it."
)
