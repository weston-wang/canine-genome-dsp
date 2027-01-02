"""The antigen-loss strata, and the closer for the both-antigens-lost row (M.115).

THE ROW THAT WAS OPEN.  M.85 split the B lineage by surface-marker retention and found three strata:
CD20-retaining (closed), CD20-lost (open, reachable but not deep enough) and BOTH CD19 AND CD20 LOST (open,
recorded as unreachable).  M.89-M.90 put forward an NK product as the target-free closer; M.112's coverage
theorem then bounded the intra-lesional route out of the systemic-closer job, so the row needed a
WHOLE-COMPARTMENT target-free closer or it was closed to search.

TWO RESULTS, AND THE FIRST IS A RE-SCORE THAT WAS OWED.  The row was last scored BEFORE the allogeneic graft
entered the stored programme, and a rejection is only valid for the model that produced it.  Re-scored against
the current store:
  - CD20 LOST NOW CLOSES IDENTICALLY to nothing-lost (0.11/day, share 1.000, day 173.9).  M.85's finding that
    CD20 loss returns the requirement to 0.30/day is SUPERSEDED: the tandem construct survives on CD19 and the
    graft carries the rest.  That stratum is no longer a stratum by this property.
  - BOTH LOST still failed, with three lineages surviving at the top of the swept range: drug-sensitive bulk
    (relapses), T-cell exhaustion, and antigen-presentation loss.

WHY THE GRAFT CANNOT CLOSE IT, which is a mechanism and not a rate, so no dose overturns it.  Every
IMMUNE_EFFECTOR agent in the stored programme -- both vaccines AND THE GRAFT -- carries
vulnerable_to={'antigen_presentation'}, because graft-versus-lymphoma is MHC-dependent: the recipient cell must
present for the donor cell to kill it.  So the presentation-loss lineage is reduced only by the non-immune
agents, which are division-gated cytotoxics, and a division-gated agent cannot clear a quiescent lineage.  Its
population is therefore non-decreasing at EVERY value of every immune agent's potency.  That disposes of the
coordinator's third class (a graft-type replacement) by proof rather than by search.

WHAT CLOSES IT: HYDROXYCHLOROQUINE, and it is licensed, in the right species and the right disease.
Offered every catalogue agent that is target-free, not division-gated and not vulnerable to antigen-presentation
loss, three qualified and only one closes: prednisolone no, zanubrutinib no, HCQ YES at 0.05/day (the bottom of
the swept range), share 1.000, day 188.4, all 23 lineages cleared.  Control: the same programme without it does
not close at any rate, so it is load-bearing rather than decorative.  Affordable: phase 1 stays at MARROW 0.600
and phase 2 IMPROVES to 0.997, because the LP backs other agents off once HCQ carries part of the kill.

WHY IT REACHES WHAT THE IMMUNE AGENTS CANNOT: it is lysosomotropic, so it kills through lysosomal inhibition
with no surface marker and no immune recognition, and carries vulnerable_to=() -- presentation-independent by
mechanism.  Potency TRANSFERRED (human CLL IC50 ~95 uM at 24 h, PMID 11167827, against the MEASURED canine
tumour concentration ~31 uM, PMID 24991836, 30 dogs with spontaneous lymphoma, ORR 93.3%).

THREE CONDITIONS, STATED RATHER THAN BURIED.
  (a) THE 5.2x EFFLUX PENALTY BELONGS TO THE CLONE, NOT THE BULK.  PMID 32992777 measured P-gp-overexpressing
      cells as 5.2x more resistant than parental.  Charged to the whole programme the closure FAILS; charged
      structurally (efflux_substrate=True, so HCQ does not reach E5) it holds, and E5 is covered by the graft's
      compartment replacement instead.  The structural charge is the correct reading because the figure was
      measured in overexpressing cells against parental, not in unselected tumour.
  (b) E5 CLEARS ON DAY 188.4, AFTER HCQ'S 150-DAY WINDOW AND THE GRAFT'S 166-DAY WINDOW.  That is admissible
      only on the project's second closure route -- a mechanism that keeps acting after dosing stops -- and here
      it is compartment replacement, which is permanent by construction and evidenced by engraftment and
      chimerism rather than assumed.  The closure is REPORTED AS TAKING THAT ROUTE, not the strict one.
  (c) THE LONG-TERM OCULAR COST IS NOT CLOSED.  Retinopathy is cumulative and irreversible, the canine dose is
      2.5x the human ceiling, and canine ocular data are NOT FOUND.  Carried as an ocular load of 0.3 with a
      150-day window; it is a bounded unknown, not a settled safety claim.
"""
from __future__ import annotations

CLOSER = "hydroxychloroquine (autophagy)"

#: (required kill per day, share of the transfer prior, clear day) per antigen-loss stratum, recomputed.
STRATA = {
    "nothing lost": (0.11, 1.000, 173.9),
    "CD20 lost": (0.11, 1.000, 173.9),
    "CD19 and CD20 both lost, without the closer": None,
    "CD19 and CD20 both lost, with hydroxychloroquine": (0.05, 1.000, 188.4),
}

#: Candidates offered to the both-lost row: target-free, not division-gated, not presentation-vulnerable.
CANDIDATES_OFFERED = {
    "prednisolone (glucocorticoid)": "does not close at any rate; vulnerable to gc_resistance, which the "
                                     "ledger carries as E1",
    "zanubrutinib (BTK inhibitor, human-licensed)": "does not close at any rate",
    CLOSER: "CLOSES at 0.05/day, share 1.000, day 188.4, 23 of 23 lineages",
}

#: The measured P-gp penalty, and where it belongs.
EFFLUX_PENALTY = 5.2
EFFLUX_PENALTY_SOURCE = "PMID 32992777: P-gp-overexpressing cells 5.2x more resistant than parental"


def the_graft_cannot_close_the_presentation_loss_lineage() -> dict:
    """The mechanism argument, which no dose overturns. Stated as a proposition, not a sweep."""
    return {
        "scope": "the agents STILL GIVEN once both antigens are lost. The tandem CAR-T is an IMMUNE_EFFECTOR "
                 "agent that is NOT presentation-vulnerable (a CAR is MHC-independent), but it has no target "
                 "left in this stratum and is therefore not given -- so it cannot carry the lineage here. "
                 "Scoping this wrongly to the whole programme was a fault in the first statement of this "
                 "argument, caught by its own guard.",
        "premise_1": "graft-versus-lymphoma is MHC-dependent: the recipient cell must present for the donor "
                     "cell to kill it, so the graft carries vulnerable_to={'antigen_presentation'}",
        "premise_2": "the other IMMUNE_EFFECTOR agents still given in this stratum (both vaccines) carry the "
                     "same vulnerability",
        "premise_3": "the remaining agents are division-gated cytotoxics, and a division-gated agent cannot "
                     "clear a quiescent lineage",
        "conclusion": "the presentation-loss lineage is non-decreasing at EVERY value of every immune agent's "
                      "potency, so a graft-type replacement cannot close this row at any dose",
        "disposes_of": "the graft-type-replacement class, by proof rather than by search",
    }


def verdict() -> dict:
    """The both-antigens-lost row's status and the route its closure takes."""
    return {
        "row": "CD19 and CD20 both lost",
        "status": "CLOSED",
        "closer": CLOSER,
        "closers_count": 1,
        "route": "not the strict route: E5 clears on day 188.4, after both the closer's 150-day window and the "
                 "graft's 166-day window, so the closure rests on compartment replacement persisting after "
                 "dosing stops -- the project's second admissible route, evidenced by engraftment rather than "
                 "assumed",
        "conditions": [
            f"the {EFFLUX_PENALTY}x P-gp penalty is charged to the efflux clone structurally and NOT to the "
            f"bulk; charged to the bulk the closure fails ({EFFLUX_PENALTY_SOURCE})",
            "the long-term ocular cost is a bounded unknown: cumulative irreversible retinopathy, canine dose "
            "2.5x the human ceiling, canine ocular data NOT FOUND",
        ],
        "superseded": "M.85's finding that CD20 loss returns the requirement to 0.30/day -- with the graft in "
                      "the stored programme that stratum now closes identically to nothing-lost",
    }


# ---------------------------------------------------------------------------------------------------------
# M.116: the ocular bound, derived from the human exposure-duration relation rather than from the absence of
# canine data, and the stratum result that came with it.
#
# WHY IT MATTERS HERE AND NOT ELSEWHERE.  Wes ruled that the eye is not removable ("Eye removal is not an
# option, look for other therapy"), so an irreversible retinopathy cannot be traded away by enucleation the way
# another organ's harm might be.  The closer is now load-bearing for three rows, so its ocular cost has to be
# bounded rather than flagged.
#
# THE HUMAN RELATION, from the American Academy of Ophthalmology's 2016 screening revision (Marmor et al.,
# PMID 26992838, doi 10.1016/j.ophtha.2016.01.058), read in full rather than from its headline number:
#   - recommended maximum daily dose <= 5.0 mg/kg REAL weight;
#   - "The risk of toxicity is dependent on DAILY DOSE AND DURATION OF USE" -- two factors, stated as such;
#   - at recommended doses, risk is under 1% to 5 years, under 2% to 10 years, rising to almost 20% at 20;
#   - retinopathy is NOT reversible and there is no therapy;
#   - annual screening begins after 5 years for patients on acceptable doses without other risk factors.
#
# THE CANINE COURSE against that.  The dog dose is 12.5 mg/kg/day (the trial's MTD, PMID 24991836), i.e. 2.5x
# the human ceiling.  The clearing courses this closer is used in run 148 to 248 days.  Two readings, and the
# honest answer needs both because the paper names both factors:
#
#   DURATION HALF -- NOT APPROACHED, and this part is a bound rather than a reassurance.  248 days is 13.6% of
#   the 5-year mark at which human risk is still under 1%, and screening is not even recommended to begin
#   before then.  No course on this line reaches a twentieth of the 20-year figure.
#
#   DAILY-DOSE HALF -- OVER THE CEILING, and this is what the duration reading does not capture.  At 2.5x the
#   human maximum, equating 1 day at 12.5 mg/kg to 2.5 days at 5 mg/kg is a CUMULATIVE-DOSE EQUIVALENCE, which
#   is an assumption and NOT the paper's own model: the paper treats daily dose as a risk factor in its own
#   right, not merely as a multiplier on time.  Taken at that equivalence the longest course is 34.0% of the
#   <1% threshold; taken as the paper frames it, the daily dose sits outside the range the <1% figure was
#   measured in, which is a statement about the data and is the one to report.
#
# SO THE GRADE IS BOUNDED, NOT CLOSED, and the limit is named: the course would have to run about 2.0 years at
# the canine dose to reach the cumulative exposure at which human risk is still under 1%, against a longest
# clearing course of 0.68 years.  What would settle it is a canine ocular measurement at this dose and duration
# -- a measurement that moves a number, not an absence.
# ---------------------------------------------------------------------------------------------------------

HUMAN_MAX_DAILY_MG_PER_KG = 5.0
CANINE_DOSE_MG_PER_KG = 12.5
HUMAN_RISK_BY_YEARS = {5: 0.01, 10: 0.02, 20: 0.20}
OCULAR_SOURCE = "Marmor et al. 2016, PMID 26992838 (AAO screening revision); canine dose from PMID 24991836"

#: Clearing-course lengths this closer is used in, across the rows it carries (days).
COURSE_DAYS = {"B both-antigens-lost": 188.4, "B marrow-infiltrated, worst tested": 248.1,
               "T marrow-infiltrated, worst tested": 242.6}


def ocular_bound() -> dict:
    """Bound the ocular cost from the human exposure-duration relation, with the assumption named."""
    longest = max(COURSE_DAYS.values())
    threshold_cumulative = HUMAN_MAX_DAILY_MG_PER_KG * 5 * 365.0          # mg/kg at which human risk is <1%
    canine_days_to_threshold = threshold_cumulative / CANINE_DOSE_MG_PER_KG
    return {
        "source": OCULAR_SOURCE,
        "longest_course_days": longest,
        "duration_half": f"{longest / (5 * 365.0):.1%} of the 5-year mark at which human risk is still under "
                         f"1%, and annual screening is not recommended to begin before then",
        "daily_dose_half": f"the canine dose is {CANINE_DOSE_MG_PER_KG / HUMAN_MAX_DAILY_MG_PER_KG:.1f}x the "
                           f"human ceiling, which the duration reading does not capture",
        "cumulative_equivalence": f"{longest * CANINE_DOSE_MG_PER_KG / threshold_cumulative:.1%} of the "
                                  f"cumulative exposure at which human risk is under 1%",
        "equivalence_is_an_assumption": "the paper treats daily dose as a risk factor in its own right, not as "
                                        "a multiplier on time, so cumulative equivalence is not its model",
        "binds_at_days": canine_days_to_threshold,
        "binds_at_years": canine_days_to_threshold / 365.0,
        "grade": "BOUNDED, not closed",
        "what_would_settle_it": "a canine ocular measurement at this dose and duration",
    }


#: M.116: the closer reaches into the marrow-infiltrated stratum, which M.114 had reported OPEN on both body
#: rows. Burden -> {lineage: (kill/day, share, clear day)} WITH the closer added. M.114's openness was a
#: property of the STORED programme, not of the stratum: every row below closes.
MARROW_STRATUM_WITH_THE_CLOSER = {
    1e8:  {"B": (0.04, 1.000, 148.1), "T": (0.05, 1.000, 242.8)},
    3e8:  {"B": (0.04, 1.000, 159.3), "T": (0.06, 1.000, 238.2)},
    1e9:  {"B": (0.04, 1.000, 192.5), "T": (0.07, 1.000, 235.3)},
    1e10: {"B": (0.06, 1.000, 248.1), "T": (0.08, 1.000, 242.6)},
}

#: M.119 -- A SCOPE CORRECTION TO M.116, FOUND WHILE CHARGING THE EYE AND REPORTED AGAINST THE PROGRAMME.
#: M.116 recorded that the closer shuts the marrow-infiltrated stratum on BOTH systemic rows. The budget was
#: verified on the B row and the agent was then applied to both. It is not affordable on the T row.
T_ROW_MARROW = {
    "with_the_closer": 1.192,
    "without_the_closer": 0.999,
    "allowed": 1.0,
    "cost_of_the_closer_on_this_axis": 0.193,
    "headroom_without_it": 0.001,
    "phase": "phase 2, after engraftment; phase 1 is 0.600 either way",
    "which_kind_of_limiter": (
        "AN EVENT BUDGET, not a dose ceiling. Relayed from spleen, 2027-01-01: the two are different limiters and "
        "only the second is a budget, and applying the harm test to a depth problem blames the wrong thing. Here "
        "the axis is myelosuppression scored from measured event rates, so the harm test IS the right test and "
        "the figure means what it says.",
    ),
}


def the_closer_is_not_affordable_on_the_t_row() -> dict:
    """The closer costs more marrow than the T row has to spare, so M.116's claim halves in scope.

    M.146: THE COST FIGURE IS NOT QUOTED HERE ANY MORE. This docstring said "0.193", which was true of the M.119
    budget and is 0.08 under the repaired one, while the conclusion -- over 1.0 either way -- is unchanged. A
    docstring carrying a figure the function recomputes is the same defect as a guard pinned to an equality: it
    goes stale silently and in whichever direction the model moves. State the INEQUALITY, read the figure.

    Note the shape of the number it leaves behind: 0.999 against 1.0 is A NEAR-MISS, NOT SLACK -- the same shape
    M.113 flagged when dropping cyclophosphamide left 0.9998. A protocol sitting exactly on a constraint is not
    one anybody delivers, so the T row does not become comfortable by removing the closer; it becomes marginal.
    """
    # M.140. THESE FIGURES ARE NOW COMPUTED, AND THAT CHANGED THE VERDICT. They were typed literals
    # (T_ROW_MARROW), and a typed literal cannot notice that the model moved underneath it: after the M.140
    # budget repair the live charge is 1.079, not 1.192, so this function was reporting a figure the model no
    # longer produces while the audit item above it carried a hardcoded passes=False. That is the
    # computing-rather-than-storing defect ON THE AUDIT ITSELF -- the same defect this very function was written
    # to record, one layer up. The stored literals are kept as `as_of_M119` so the movement can be read.
    t = dict(T_ROW_MARROW)
    try:
        from . import lymphoma_clearing_objective as _C
        from . import lymphoma_sustained as _S
        from .core.lymphoma_catalogue import SYSTEMIC as _SYS
        _with = _S.CLEARING_PROGRAMME_WITH_CLOSER[("T", _SYS)]
        _without = {k: v for k, v in _with.items() if "hydroxychloroquine" not in k}
        _bw = _C.two_phase_budget("T", _SYS, _with)["phase_2_after_engraftment"]
        _bo = _C.two_phase_budget("T", _SYS, _without)["phase_2_after_engraftment"]
        t["as_of_M119"] = dict(T_ROW_MARROW)
        t["with_the_closer"] = round(float(_bw["value"]), 3)
        t["without_the_closer"] = round(float(_bo["value"]), 3)
        t["worst_axis_with_the_closer"] = _bw["worst_axis"]
        t["cost_of_the_closer_on_this_axis"] = round(t["with_the_closer"] - t["without_the_closer"], 3)
        t["headroom_without_it"] = round(t["allowed"] - t["without_the_closer"], 3)
        t["affordable_now"] = t["with_the_closer"] <= t["allowed"]
        t["what_moved_it"] = (
            "The M.140 repair of budget_ok, not a change to any agent: the Jeffreys posterior was floored at 1.0 "
            "on every axis, so each agent's stored rule-of-three bound was an absolute floor on its charge. "
            "Labelled a correction to a BOUND, not progress in the medicine."
        )
    except Exception as exc:                      # never let the audit go silent on a computation failure
        t["computation_failed"] = repr(exc)
        t["affordable_now"] = False
    return {
        "marrow": t,
        "what_M116_claimed": "the closer shuts the marrow-infiltrated stratum on both systemic rows, at every "
                             "residual to 1e10, and the both-antigens-lost row",
        "what_survives": "all of it on the B row, none of it on the T row",
        "why_it_was_missed": (
            "The budget was checked on the B row when the closer was added, and the agent was then written into "
            "both systemic rows of the store. A figure verified on one row and applied to another is the defect "
            "the standing rules name as computing rather than storing, and it sat in the store for three "
            "sections. It was not the eye pass that created it; the eye pass is only what ran the budget again."
        ),
        "alternatives_tested": {
            "drop cyclophosphamide": "1.094, still over",
            "drop the T-cell add-back": "1.194, no help",
            "drop dTERT": "1.194, no help",
            "drop the dual-target CAR-T": "GI 1.061, still over and it is the row's main kill",
            "drop oral cytarabine": "passes at IMMUNE_MEDIATED 0.905, but M.113 records it as load-bearing",
            "drop the closer": "passes at MARROW 0.999, a near-miss rather than slack",
        },
        "verdict": (
            "SUPERSEDED AT M.151, AND THE NARROWING IS REVERSED. This read: 'on the T systemic row the closer is "
            "NOT affordable, so the marrow-infiltrated stratum and the both-antigens-lost row close on the B "
            "lineage and NOT on the T lineage.' It was right for the programme it was computed against and the "
            "diagnosis was wrong. THE CLOSER WAS NEVER WHAT MADE THE ROW UNAFFORDABLE: it costs 0.087 of the "
            "phase-2 MARROW axis, against the oral cytarabine's 0.600 at its then-stored dose of 1.0 -- 55.6% of "
            "a total that failed at 1.079, carried for 0.2 days of clearing by an agent that defeats no escape. "
            "With that dose backed off to 0.50 the axis reads 0.779 and THE CLOSER FITS WITH ROOM, so M.116's "
            "claim stands on BOTH lineages. No agent was added and no potency revised. The figures below still "
            "compute live, so `affordable_now` now reads True; they are kept because they are what identified "
            "the real payer."
        ),
        "what_superseded_it": "M.151: lymphoma_sustained.CLEARING_PROGRAMME_WITH_CLOSER[('T', SYSTEMIC)] "
                              "overrides the oral cytarabine dose to 0.50; see lymphoma_charge_attribution.",
    }

