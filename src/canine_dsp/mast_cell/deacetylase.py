"""The deacetylase class: the second of the eight unassessed classes, and the only agent found so far that is not
defeated by the way this disease actually escapes a KIT drug.

WHY IT WAS SEARCHED NEXT, and the reason is structural rather than hopeful. Six of this line's escape routes defeat
`kit_inhibitor` and three defeat `kit_antibody`, and FOUR of them work by changing the KIT protein itself: a second
mutation in the kinase, an activating mutation the drug does not inhibit, more KIT than the drug can cover, and
signalling switched on below the receptor. `arrest.py` already established that the measured end of every KIT
inhibitor in dogs is a secondary mutation at a median 127 days. An agent that removes KIT by stopping its
TRANSCRIPTION is indifferent to which mutation the kinase carries, because the protein is not made; an agent that
also strips the pathway below the receptor is indifferent to the fourth route as well.

WHAT IS MEASURED, in this disease and in this species (Lin 2010, canine and mouse malignant mast cell lines carrying
VARIOUS KIT mutations, normal canine mast cells, and PRIMARY canine malignant mast cells):

    KIT falls, and it falls because transcription is inhibited -- not because the kinase is blocked
    KIT and HSP90 come apart, and HSP70 rises, which is the chaperone route this catalogue holds as a separate agent
    phosphorylated STAT3 and STAT5 fall, AND TOTAL STAT3/5 FALLS, which is the node below KIT
    phosphorylated Akt falls, and so does total Akt
    growth arrest, cell-cycle arrest, apoptosis, caspase 3/7 activation

So one molecule reaches three of this line's escape routes and a fourth agent's mechanism. That is the finding; what
follows is the arithmetic that decides whether it is usable, and it is deliberately the unflattering version.

THE REACH TEST IS RULE 14'S, AND IT IS PASSED ON THE CONSERVATIVE SIDE. The class has a measurement in the
compartment at issue, which almost nothing in this catalogue does: a phase ZERO surgical study dosed people for
three weeks and then measured the drug IN THE TUMOUR THAT WAS CUT OUT, with a pharmacodynamic readout in the same
tissue (Welling 2021). Every one of five tumours held more drug than the plasma that fed it, by 1.59 to 53.4 fold,
and phosphorylated Akt fell in three of four -- target engagement in the tissue, not inferred from a flask. NONE OF
THAT ACCUMULATION IS CREDITED HERE. Accumulation is a property of the tissue it was measured in, and a mast cell
tumour of the skin is not a schwannoma. The test below compares the canine working concentration against PLASMA
alone, which for a tumour sitting in perfused skin behind no barrier is the floor rather than the estimate.

WHAT STOPS IT BEING THE ANSWER, stated at the same strength as what recommends it:

    1. NO DOG HAS EVER TAKEN IT. Searched: there is no canine trial of this compound in any disease, so the tier
       is NEAR-FUTURE, and the dose question is a canine pharmacokinetic study rather than a potency problem.
    2. PART OF ITS HARM LANDS ON THE ORGAN THIS PROGRAMME HAS ALREADY SPENT. Grade 3 lymphopenia in 3 of 17 is an
       immune injury, and immune is this programme's worst axis at 0.5835 against a budget of 0.33. The rest lands
       on marrow (0.007) and gut (0.0654), which are nearly untouched, so the agent is not free but it is cheap
       where it matters most. `where_the_harm_falls()` reports both halves.
    3. THE LICENSED MEMBER OF THE CLASS IS THE WEAK ONE. Vorinostat is licensed and needs five times the
       concentration against canine mast cell cells; the compound with the canine mast cell mechanism is not
       licensed anywhere. This is the third class in a row where the rank-order of potency and the rank-order of
       availability point opposite ways.
    4. NO KILL RATE ENTERS THE CATALOGUE. A 48-hour halving concentration is not logs per day. The one time this
       project catalogued an assumed rate it became the best answer to almost every route at once.
"""

from __future__ import annotations

from .escapes import ESCAPES
from .evidence import fact, value

#: The compound, under both of its names, and why they are one compound rather than two. This is NOT the
#: "sister compound" move rule 15 forbids: Kisseberth 2008 names the molecule it screened in full, and Lin 2010
#: opens by citing THAT paper for what "AR-42" did to a canine mast cell line. Same laboratory, same molecule.
THE_COMPOUND = (
    "AR-42, also published as OSU-HDAC42, the two names of S(+)-N-hydroxy-4-(3-methyl-2-phenyl-butyrylamino)"
    "benzamide. Lin 2010 cites Kisseberth 2008 for its own compound's prior canine mast cell result, which is the "
    "authors' own statement that the names denote one molecule, so potency and exposure here belong together.")

#: What the agent does to each node, and in which cells it was measured. The point of keeping the measurement
#: population beside each mechanism is that two of these were seen in PRIMARY canine malignant mast cells and not
#: only in a line, which is the difference between a mechanism and a cell-culture artefact.
WHAT_IT_DOES = {
    "removes KIT by blocking its transcription": (
        "canine and mouse malignant mast cell lines carrying various KIT mutations",
        "This is the mechanism that matters. A kinase inhibitor is defeated by a mutation that changes the drug's "
        "binding site; a transcriptional block does not have a binding site on the kinase at all."),
    "separates KIT from HSP90 and raises HSP70": (
        "the same lines",
        "The chaperone route. This catalogue holds an HSP90 inhibitor as a separate agent whose kill is assumed "
        "and swept; this reaches the same node with a measured mechanism."),
    "lowers phosphorylated AND total STAT3/5": (
        "the same lines",
        "The node below KIT. Lowering the phosphorylated form is what a kinase inhibitor upstream achieves; "
        "lowering the TOTAL protein is what makes it independent of upstream signalling."),
    "lowers phosphorylated and total Akt": ("the same lines", "The second arm of the same pathway."),
    "arrests the cycle and induces apoptosis with caspase 3/7": (
        "lines, normal canine mast cells, and primary canine malignant mast cells",
        "Apoptosis rather than arrest alone, which matters on this line because `arrest.py` showed an arrest "
        "cannot change clearance arithmetic however deep it is."),
}


def routes_it_survives() -> dict:
    """Every escape route that defeats one of this programme's KIT agents, classified -- and the count is 18, not
    the 8 that the KIT-named routes alone suggest.

    THE FIRST VERSION OF THIS FUNCTION LEFT TEN ROUTES IN AN UNEXPLAINED BUCKET, having read a truncated listing
    of the escape table and assumed it was the whole table. An unaccounted route is how a route-crossing claim gets
    overstated, so the bucket must come out EMPTY and a test asserts it. Four groups:

        KIT PROTEIN      changed so a KIT drug no longer works -- this agent is NOT defeated, because a
                         transcriptional block has no binding site on the kinase to lose
        KIT DEPENDENCE   the cell never needed KIT -- this agent is still limited, though only partly, since
                         the pathway below KIT and the chaperone are reached independently of the receptor
        ANTIBODY EFFECTOR  the escape works by defeating antibody biology, which an oral small molecule does
                         not have, so these do not apply to it at all
        GENERIC          true of any drug, this one included. TWO OF THESE ARE LIVE AGAINST THIS AGENT
                         SPECIFICALLY and are reported on the face of the result rather than listed as generic.
    """
    kit_agents = {"kit_inhibitor", "kit_antibody"}
    not_defeated = {
        "second_kit_mutation": "A second mutation changes where a kinase inhibitor binds. Transcription has no "
                               "binding site to change, and the mechanism was measured across lines carrying "
                               "DIFFERENT KIT mutations.",
        "activating_mutation_not_inhibited": "Same reason: the mutation decides whether the drug fits the kinase, "
                                             "not whether the gene is transcribed.",
        "kit_overproduction": "The strongest fit of the four. Overproduction IS transcription, so a cell escaping "
                              "by making more KIT escapes along the axis this agent blocks.",
        "signal_below_kit": "Total STAT3/5 and total Akt fall, not only the phosphorylated forms, so the node is "
                            "removed rather than starved of its upstream input.",
    }
    still_limited = {
        "kit_not_the_driver": "If the cell does not depend on KIT, removing KIT buys nothing. Partial: the STAT "
                              "and chaperone arms do not run through the receptor.",
        "other_drivers": "Same, and partial for the same reason.",
        "less_kit_on_the_surface": "A cell that has already shed KIT has nothing left for this agent to take away. "
                                   "Partial on the same two arms.",
        "barrier_sanctuary": "Not about KIT. An oral small molecule is better placed here than an antibody, but no "
                             "concentration behind a barrier has been measured for this compound, so nothing is "
                             "claimed.",
    }
    does_not_apply = {
        k: "Defeats antibody biology (%s), which an oral small molecule does not have." % ", ".join(sorted(
            ESCAPES[k].defeats))
        for k in ("shed_decoy_receptor", "complement_regulators_raised", "effector_engagement_lost",
                  "do_not_eat_me_signal", "innate_effectors_depleted")}
    generic = {
        "under_exposure": "LIVE AGAINST THIS AGENT. The margin below is 1.48 fold on plasma and no dog has ever "
                          "taken the compound, so this is the route the class is most exposed to.",
        "dose_lost_to_side_effects": "LIVE AGAINST THIS AGENT. The same drug's trial in blood cancers set its "
                                     "maximum tolerated dose at 40 mg, not the 60 mg the reach figure uses, so "
                                     "the tolerable dose may sit below the dose that reaches.",
        "evolution_under_treatment": "True of any drug given long enough.",
        "lesions_that_differ": "True of any systemic drug in a dog with more than one lesion.",
        "new_primary": "Defeats every agent in the catalogue including surgery; a predisposition is not treated "
                       "by treating a tumour.",
    }
    relevant = {k: sorted(e.defeats) for k, e in ESCAPES.items() if kit_agents & set(e.defeats)}
    classified = set(not_defeated) | set(still_limited) | set(does_not_apply) | set(generic)
    live = sorted(k for k, v in generic.items() if v.startswith("LIVE"))
    return {
        "routes_that_defeat_a_kit_agent": relevant,
        "not_defeated_by": not_defeated,
        "still_limited_by": still_limited,
        "does_not_apply_to_a_small_molecule": does_not_apply,
        "generic_to_any_drug": generic,
        "live_generic_routes": live,
        "unexplained": sorted(set(relevant) - classified),
        "count": ("%d of the %d routes that beat a KIT agent do not beat this one; %d still limit it; %d need "
                  "antibody biology it does not have; %d are generic, of which %d are live against it"
                  % (len(not_defeated), len(relevant), len(still_limited), len(does_not_apply), len(generic),
                     len(live))),
    }


def can_it_reach_its_own_concentration() -> dict:
    """Plasma at the recommended human dose against the concentration that halves canine mast cell tumour cells.

    DELIBERATELY THE UNFLATTERING COMPARISON. The working concentration is taken at its ceiling (1.0 micromolar,
    where the paper says the mast cell line sits BELOW one), and the exposure is PLASMA, crediting none of the
    1.59-to-53.4-fold accumulation measured in removed tumour tissue. A cutaneous or subcutaneous tumour sits in
    perfused tissue behind no barrier, so plasma is the floor for the site at issue.
    """
    ic50 = value("ar42_canine_mast_cell_ic50_ceiling_micromolar")
    lo, hi = value("ar42_canine_line_ic50_low_micromolar"), value("ar42_canine_line_ic50_high_micromolar")
    plasma = value("ar42_peak_plasma_micromolar_at_the_recommended_dose")
    tissue_lo = value("ar42_tumour_tissue_low_micromolar")
    tissue_hi = value("ar42_tumour_tissue_high_micromolar")
    licensed = value("vorinostat_canine_mast_cell_ic50_ceiling_micromolar")
    return {
        "working_concentration_micromolar": ic50,
        "across_the_canine_lines_that_responded": (lo, hi),
        "plasma_at_the_recommended_dose_micromolar": plasma,
        "fold_over_the_working_concentration_on_plasma_alone": round(plasma / ic50, 3),
        "fold_at_the_hardest_canine_line": round(plasma / hi, 3),
        "reaches_it_on_plasma_alone": plasma >= ic50,
        "measured_in_removed_tumour_tissue_micromolar": (tissue_lo, tissue_hi),
        "tissue_was_measured_below_the_recommended_dose": "40 mg, where the recommendation is 60 mg",
        "accumulation_credited": "none",
        "the_licensed_member_needs_micromolar": licensed,
        "fold_the_licensed_member_is_short_by": round(licensed / ic50, 1),
        "the_endpoint_this_margin_is_measured_against": (
            "CYTOSTATIC-LEANING. The IC50 is the concentration halving cell VIABILITY, a metabolic readout of the "
            "population, so this margin says the drug can reach a concentration at which the tumour stops "
            "growing. Its direction is the honest one -- a viability assay registers death later than a clonogenic "
            "assay would, so it understates survivors rather than overstating them -- but its maximum effect is "
            "still the loss of growth, not a log kill. See `endpoints.py`."),
        "the_cytotoxic_position": (
            "Apoptosis with caspase 3/7 activation is measured in canine mast cell lines, in NORMAL canine mast "
            "cells and in PRIMARY canine malignant mast cells, which is the strongest cytotoxic evidence in this "
            "catalogue -- and it is reported at NO STATED CONCENTRATION in any of the three. So the mechanism is "
            "shown and its potency is not, and there is nothing to compare a plasma level against."),
        "what_is_not_claimed": (
            "No kill rate. A concentration that halves a cultured population over 48 hours is not logs per day, "
            "and no dog has taken this compound in any disease, so no canine response or freedom-from-disease "
            "figure exists to calibrate one against. The rate stays out of the catalogue and is swept. What would "
            "replace the sweep is a canine pharmacokinetic study and then a response figure in dogs -- a trial, "
            "not an assay."),
    }


def where_the_harm_falls() -> dict:
    """Its harm against the organs this programme has ALREADY spent -- which is the question that decides whether
    the class is worth pursuing here, not whether the drug is safe in the abstract.

    Charged to the organ each event injured, which is this project's rule. Lymphopenia is an immune injury and is
    reported as one even though immune is the axis where it hurts this programme most; a harm that runs against
    the agent is exactly the one not to re-file somewhere cheaper.
    """
    from . import audit as audit_module
    from . import closure as closure_module
    spent = closure_module.survivable(audit_module.REPORTED_PROGRAMME)["totals"]
    budget = value("whole_course_organ_budget")
    rows = {
        "marrow": [("ar42_grade_three_thrombocytopenia", "platelets, recovered on a dose hold"),
                   ("ar42_grade_three_anaemia", "anaemia")],
        "immune": [("ar42_grade_three_lymphopenia", "lymphocyte count")],
        "gut": [("ar42_grade_three_nausea", "nausea")],
        "circulation": [("ar42_grade_three_clot", "venous clot")],
        "nerve": [("ar42_grade_four_psychosis", "psychosis, at 80 mg and only possibly related")],
        "life": [("ar42_death_attributed_to_treatment", "no treatment-related death in 17 people")],
    }
    out = {}
    for organ, items in rows.items():
        worst = max(fact(n).measurement.value for n, _ in items)
        already = float(spent.get(organ, 0.0))
        out[organ] = {
            "worst_single_rate_in_people": round(worst, 4),
            "what_it_was": [w for _, w in items],
            "this_programme_has_already_spent": round(already, 4),
            "headroom_left_in_this_organ": round(budget - already, 4),
            "organ_is_already_over_budget": already > budget,
        }
    over = sorted(o for o, v in out.items() if v["organ_is_already_over_budget"])
    free = sorted(o for o, v in out.items() if not v["organ_is_already_over_budget"])
    return {
        "budget": budget,
        "by_organ": out,
        "lands_on_an_organ_already_over_budget": over,
        "lands_on_an_organ_with_headroom": free,
        "verdict": ("Part of its harm lands on %s, already overspent by this programme, and the rest on %s, which "
                    "have headroom. So the honest summary is cheap where it matters most, not cheap."
                    % (", ".join(over) or "no overspent organ", ", ".join(free))),
    }


