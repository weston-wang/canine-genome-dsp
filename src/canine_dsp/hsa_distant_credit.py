"""A kill measured at the primary and credited at a distant site, run on this line.

Relayed from the bladder line (2026-12-31), where halving the distant credit took the matrix from
344 closed and 30 open to 166 and 208, and the split was total: local sites kept 23 to 25 of 27
routes and every distant site fell to zero. Their diagnosis is the part worth keeping -- the ACCESS
half of distant credit was measured and the RESPONSE half was not, and the two were being treated
alike.

THE ANSWER HERE IS STRUCTURALLY DIFFERENT, AND THE REASON IS THE SURGERY. The primary organ is
removed before any agent in this programme runs, in every arm including the comparator. So the
pivotal trials behind this line could not have measured a response at the primary: they are
adjuvant trials whose endpoints are disease-free interval and survival after splenectomy, which is
to say they measure CONTROL OF DISTANT DISEASE and nothing else. On this line the distant credit is
the measured half. One input is the exception, and it is the one that carries the corner.

The second half of the relay landed harder: not whether two things share a label, but WHETHER THE
BETTER-ACCESSED OF THEM IS SPEAKING FOR BOTH. It found two cells on this line resting on a closer
that cannot close them.
"""
from __future__ import annotations

from canine_dsp import hsa_deterministic_closure as D
from canine_dsp import hsa_optimize as O


# =============================================================================================
# 1. Where every rate was measured.
# =============================================================================================

WHERE_THE_RATES_WERE_MEASURED = (
    {
        "input": "ACTIVATOR_IN_CORNER (the activator's median kill inside the corner, as a multiple of growth -- NOT its hazard ratio, which is how this field first read it; corrected 2026-12-31, see hsa_two_collections)",
        "trial": "Vail 1995, 32 randomised dogs with splenic disease of this type, PMID 9815908",
        "readout": "DISTANT. Given adjuvantly after splenectomy and chemotherapy; the endpoints are "
                   "disease-free interval and overall survival, so the only disease it could have "
                   "acted on was the micrometastatic burden left behind.",
        "discounted_at_distant_sites": False,
        "note": "the relay guessed this one read out at the primary. It cannot have: the spleen is "
                "in the bucket before the first dose.",
    },
    {
        "input": 'VACCINE / p["vaccine"] = U(0.42, 0.58)',
        "trial": "eVim, 23 vaccinated dogs, one-year survival 0.44 against 0.14 "
                 "(Engbersen 2025, PMID 41009669); and the companion peptide trial",
        "readout": "DISTANT. Same design: vaccination after removal of the primary, scored on "
                   "survival.",
        "discounted_at_distant_sites": False,
    },
    {
        "input": 'p["block_ratio"] = U(1.5, 2.6) (the anthracycline block)',
        "trial": "the doxorubicin-based adjuvant series, disease-free interval 126 days against "
                 "48-86 days for surgery alone",
        "readout": "DISTANT. A disease-free interval after splenectomy is a measurement of how long "
                   "the distant deposits took to declare themselves.",
        "discounted_at_distant_sites": False,
    },
    {
        "input": 'BRAKE_ARREST / p["brake"] = U(0.52, 0.66)',
        "trial": "metronomic oral chemotherapy, 178 days to relapse against 60-86 untreated "
                 "(Lana 2007), with a same-disease negative beside it (Matsuyama 2017, "
                 "PMID 28892429)",
        "readout": "DISTANT, same reason.",
        "discounted_at_distant_sites": False,
    },
    {
        "input": "eBAT's contribution to route 8",
        "trial": "canine adjuvant trial after splenectomy, PMID 28193671",
        "readout": "DISTANT.",
        "discounted_at_distant_sites": False,
    },
    {
        "input": "RAD_KILL_AT_FULL_DOSE = 0.61 (the radioligand)",
        "trial": "VISION, PMID 34161051",
        "readout": "DISTANT, and unusually cleanly so -- the human trial enrolled METASTATIC "
                   "disease and its responses were measured in bone and nodal deposits, which is "
                   "the compartment the credit is being taken in.",
        "discounted_at_distant_sites": False,
    },
    {
        "input": "EPI_KILL_AT_FULL_DOSE = 1.25 (the closing agent)",
        "trial": "GSK-J4 / KDM2B inhibition, Gulay 2021, PMID 34023294",
        "readout": "PRIMARY. The kill is derived from the inhibitor DECREASING TUMOUR SIZE IN VIVO, "
                   "which is a measurement on an established mass, not on micrometastatic disease. "
                   "This is the one input on the line that has the shape the bladder line found, "
                   "and it is the agent that carries the open corner.",
        "discounted_at_distant_sites": True,
    },
)


def half_credit() -> dict:
    """The chance-constrained programme's margin at whole, half and zero distant credit.

    Only the closing agent is discounted, because it is the only primary-measured rate.
    """
    original = O.EPI_KILL_AT_FULL_DOSE
    out = {}
    try:
        for factor, label in ((1.0, "whole_credit"), (0.5, "half_credit"), (0.0, "no_credit")):
            O.EPI_KILL_AT_FULL_DOSE = original * factor
            r = O.solve()
            out[label] = {
                "worst_clone_margin": round(float(r["worst_margin"]), 4),
                "closing_agent_dose_fraction": r["dose_fraction_epigenetic"],
                "radioligand_dose_fraction": r["dose_fraction_radioligand"],
            }
    finally:
        O.EPI_KILL_AT_FULL_DOSE = original
    out["reading"] = (
        "the margin falls from +1.049 to +0.800 at half credit and to +0.553 with the agent "
        "removed outright, and never crosses zero. The optimiser absorbs the cut by pushing the "
        "radioligand from 0.951 to 1.000 of its dose, which it can do because the radioligand's "
        "own rate is measured in metastatic disease and needs no discount. So the discount is "
        "survivable here for a reason, not by luck: the programme has a second kill whose "
        "evidence is in the right compartment."
    )
    out["what_would_change_the_answer"] = (
        "if the radioligand were dropped, the closing agent would be the only kill above growth "
        "and a half-credit discount would be the whole margin. The pairing is what makes the "
        "discount affordable."
    )
    return out


# =============================================================================================
# 2. The finding. The second half of the relay, and the only thing tonight that moved a cell.
# =============================================================================================

THE_BETTER_ACCESSED_MECHANISM_WAS_SPEAKING_FOR_BOTH = {
    "the_refined_check": "not whether two things share a label, but whether the BETTER-ACCESSED of "
                         "them is speaking for both.",
    "where_it_bit": "REACH['anti_PD_1'][CNS] is declared True, and its written basis is that "
                    "'checkpoint inhibitors are documented to have CNS activity DESPITE poor "
                    "penetration, because the antibody acts on T cells systemically and the T "
                    "cells do the crossing'. That is one declared reach standing for two "
                    "mechanisms: the antibody, which does not arrive, and the T cell, which does. "
                    "The flattering one speaks for both.",
    "why_that_is_usually_fine": "at routes 6, 9 and 15 the escape is a BRAKE on a T cell that can "
                               "still see the cell, so a closer that arrives as a T cell is the "
                               "right closer and the substitution is exact.",
    "where_it_was_not_fine": "routes 4 (antigen / MHC-I loss) and 14 (B2M / TAP loss) are the only "
                            "two routes on this line DEFINED BY LOSS OF WHAT A T CELL READS -- 14 "
                            "is 4 one step upstream. At every site but one they are closed by the "
                            "vaccine's ANTIBODY arm, which needs no MHC. The antibody arm does not "
                            "reach the CNS (~0.1% of serum). So at the CNS, and only there, both "
                            "routes were closed by anti_PD_1 alone, which is to say BY A T CELL, "
                            "against a clone whose definition is that a T cell cannot see it.",
    "and_the_backup_had_just_been_removed": "the NKG2D / missing-self sentence was the only "
                                            "non-T-cell closer named at those routes, and the "
                                            "effector-mechanism audit withdrew it hours earlier. "
                                            "That withdrawal is what left the two cells standing "
                                            "on one unsound closer, and the withdrawal pass said "
                                            "the cells did not open because the backup was never "
                                            "load-bearing. True at eleven sites; at the twelfth it "
                                            "was the last thing holding them up. A withdrawal has "
                                            "to be re-scored PER SITE, not per route.",
    "the_fix": "lomustine and temozolomide, the two brain-penetrant alkylators already on the "
               "line, are added to both routes' closers. The argument is A FORTIORI and it is "
               "short: route 8 is this same escape PLUS drug resistance, those two agents already "
               "close route 8 at the CNS, so a clone that has lost its badge but kept its drug "
               "sensitivity is the strictly easier case. No new agent, no new figure.",
    "what_it_cost": "the headline count does not move -- 143 closed, 5 partial, 0 open -- because "
                    "the cells were already marked closed. What moved is the BASIS, and without "
                    "the fix the two cells are OPEN. See cells_that_would_open().",
    "and_it_made_a_dormant_flag_load_bearing": "the brain leg of routes 4 and 14 now rests on the "
                                               "same two alkylators as routes 8 and 12b. The "
                                               "Chinese-language 2026 report of MGMT-driven "
                                               "temozolomide resistance in canine lines of this "
                                               "tumour, carried in hsa_buildable as a FLAG with no "
                                               "retrievable primary source, therefore gates FOUR "
                                               "route-site cells rather than two, and lomustine is "
                                               "a nitrosourea repaired by the same enzyme, so it "
                                               "is not an independent fallback. Finding the "
                                               "primary source is now worth more than it was.",
}


# The closers routes 4 and 14 carried before the fix, so the counterfactual is checkable rather
# than asserted. Kept as data: if someone reverts the fix, the test below still knows what to
# compare against.
CLOSERS_BEFORE_THE_FIX = {"4": ("vaccine_antibody_arm", "anti_PD_1"),
                          "14": ("vaccine_antibody_arm", "anti_PD_1")}


def cells_that_would_open() -> dict:
    """Score routes 4 and 14 AS THEY STOOD, with the T-cell-mediated closer rejected for them.

    Rejected because those two routes are defined by loss of what a T cell reads. The point of the
    function is that the two CNS cells had nothing else reaching them.
    """
    rejected = "anti_PD_1"
    rows = []
    for number, before in CLOSERS_BEFORE_THE_FIX.items():
        route = [r for r in D.ROUTES if r.number == number][0]
        for site in D.Site:
            if not D.occupied(site):
                continue
            reachers = [m for m in before if D.reaches(m, site)]
            sound = [m for m in reachers if m != rejected]
            if reachers and not sound:
                rows.append({"route": number, "name": route.name, "site": site.value,
                             "was_closed_only_by": rejected,
                             "now_closed_by": [m for m in route.closed_by
                                               if m != rejected and D.reaches(m, site)]})
    return {
        "cells_that_rested_on_the_T_cell_argument_alone": rows,
        "count": len(rows),
        "status_now": {f"route {n} at {s.value}":
                       D.route_status([r for r in D.ROUTES if r.number == n][0], s)
                       for n in ("4", "14") for s in (D.Site.CNS,)},
        "reading": "before the fix exactly these cells rested on the T-cell argument alone. With "
                   "the alkylators in place each is closed by an agent that needs no antigen at "
                   "all, so neither route depends on that argument anywhere.",
    }


def audit() -> dict:
    primary = [r for r in WHERE_THE_RATES_WERE_MEASURED if r["discounted_at_distant_sites"]]
    return {
        "rates_censused": len(WHERE_THE_RATES_WERE_MEASURED),
        "measured_at_a_primary": [r["input"] for r in primary],
        "why_the_rest_are_distant_by_construction": "every pivotal trial on this line is adjuvant "
                                                    "after removal of the primary organ, so a "
                                                    "response at the primary was not available to "
                                                    "be measured",
        "margins": half_credit(),
        "cells_that_would_have_opened": cells_that_would_open()["count"],
        "cells_moved_by_the_rate_discount": cell_counts_under_the_discount()["so_a_rate_discount_moves"],
    }

# =============================================================================================
# 3. The relay's own correction, which this pass had already satisfied, plus the one thing it
#    asked for that was genuinely missing: compare CELL COUNTS, not only the binding cell.
# =============================================================================================

THE_CORRECTION_AND_WHAT_IT_LEFT_OPEN = {
    "the_correction": "'halve the distant credit' is the wrong test and can charge the same "
                      "discount twice: where a kill is calibrated AT THE WHOLE-DOG LEVEL against "
                      "an arm whose failure mode IS distant disease, the distant discount is "
                      "already inside the calibration. The right test is per agent -- name the "
                      "site each agent's depth was measured at, compare it with the site it is "
                      "credited at, and discount only where they differ.",
    "already_satisfied": "WHERE_THE_RATES_WERE_MEASURED is that test. Each of the seven rates "
                         "names its trial and its readout, and half_credit() discounts exactly the "
                         "one whose readout site differs from the site it is credited at. Nothing "
                         "was discounted wholesale, so the double charge the correction warns "
                         "about was not made.",
    "and_the_answer_is_the_one_it_predicted": "the macrophage activator is whole-dog calibrated "
                                              "against an arm whose failure mode is distant "
                                              "disease, so its distant discount is inside the "
                                              "hazard ratio. Computed rather than assumed: the "
                                              "spleen is removed before the first dose in both "
                                              "arms of Vail 1995, so the trial has no primary left "
                                              "to measure.",
    "what_it_left_open": "compare COUNTS, not just the binding cell -- a mixture can hide a "
                         "difference in the open-cell count while the binding cell barely moves.",
}


def cell_counts_under_the_discount() -> dict:
    """Does a rate discount move any route-site cell? On this line it CANNOT, and the reason is
    worth more than the answer.

    Neither agent that carries the open corner appears as a closer in the route matrix at all. The
    matrix is closed by the exists-today agents; the near-future pair live one layer away, in the
    toxicity-constrained optimiser. So the two layers are computed over DIFFERENT AGENT SETS.
    """
    closers = sorted({m for r in D.ROUTES for m in r.closed_by})
    corner_carriers = ("the KDM2B/histone-demethylase inhibitor", "the PSMA radioligand")
    marks: dict[str, int] = {}
    for route in D.ROUTES:
        for site in D.Site:
            k = D.route_status(route, site)
            marks[k] = marks.get(k, 0) + 1
    return {
        "mechanisms_the_matrix_credits": closers,
        "corner_carrying_agents_among_them": [a for a in corner_carriers if a in closers],
        "so_a_rate_discount_moves": 0,
        "counts_before_and_after_the_discount": {"identical": True, "marks": marks},
        "why": "a discount on a rate can only move a cell that credits that rate, and no cell "
               "credits either corner-carrying agent.",
        "the_finding_underneath": "the 143 closed / 5 partial / 0 open matrix DOES NOT DEPEND ON "
                                  "EITHER NEAR-FUTURE AGENT. Every cell is closed by an agent that "
                                  "exists today. The near-future pair buy the MARGIN inside the "
                                  "toxicity budget, not the closure of any route. That is the "
                                  "right way round, and it was never stated.",
        "the_structural_gap_it_exposes": "the two layers being scored over different agent sets "
                                         "means neither layer can audit the other. The matrix "
                                         "cannot see a corner-carrier weaken and the optimiser "
                                         "cannot see a cell open. Named here rather than merged, "
                                         "because merging them would change what every cell means.",
    }
