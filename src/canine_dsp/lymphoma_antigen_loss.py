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
