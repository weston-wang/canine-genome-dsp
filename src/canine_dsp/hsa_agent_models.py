"""What the record ALREADY settles about each closer's evidence. Searched before re-deriving.

Wes, 2026-12-31: "i think we went over some of these, i know some of the drugs numbers have real
evidences, make sure to search all commit history and files to check if thats the case, if so, make
sure you dont end up coming back to the same question again".

He was right. The history answers most of it, and my own report that "four drugs have a rate and no
depth" was re-raising settled work -- failure mode 1 in CLAUDE.md. What follows names the commit that
settled each agent. Nothing here is re-derived; only what the history does not answer is new.
"""

from __future__ import annotations

SETTLED = "SETTLED IN THE RECORD -- do not re-raise"
GENUINELY_OPEN = "GENUINELY OPEN -- the history does not answer this"
NOT_IN_THE_PROGRAMME = "NOT A MODELLING GAP -- the agent was dropped from the programme"

AGENT_EVIDENCE = {
    "lomustine": {
        "status": GENUINELY_OPEN,
        "A_CORRECTION_TO_THIS_MODULE_S_FIRST_VERSION": (
            "the first version of this row said lomustine's depth was SETTLED by commit 99cb75a. "
            "THAT COMMIT IS ON THE HISTIOCYTE LINE AND ITS TWO-ROUTE DERIVATION IS IN ANOTHER TUMOUR "
            "(histiocytic sarcoma: 46% of 59 dogs, PMID 17338159; localized disease, PMID 19453368). "
            "It reached this search because `git log --all` spans every line's branch, and I did "
            "not check which branch or which disease it belonged to. On THIS branch lomustine has "
            "no kill figure anywhere. Rules 10 and 15: evidence from another tumour is indirect and "
            "a transfer needs a written comparison and a direction before it is used."),
        "the_transfer_done_properly": {
            "what_is_transferred": "the per-day kill in a RESPONDER, 0.0445/day, from the tumour "
                                   "that is this drug's best canine indication.",
            "what_differs_and_which_way_it_pushes": (
                "in THIS tumour the one in-disease series alternated lomustine with an "
                "anthracycline in 30 stage II dogs and reached a median survival of 158 days "
                "(Moore 2017, PMID 28828962, DOI 10.2460/javma.251.5.559), inside the 150-200 days "
                "doxorubicin reaches alone. So the in-disease evidence is of little or no "
                "increment, and the other tumour's figure is a CEILING here, not a central value."),
            "the_prior": "kill ~ U(0, 0.0445) per day, graded TRANSFERRED, ceiling stated.",
            "in_units_of_this_line_s_growth": "at most 0.0445 / 0.0912 = 0.49 of growth at the "
                                              "median bar, against a clearing threshold of 1.403.",
            "what_the_sweep_says_without_running_it": "the WHOLE prior lies below growth. As a sole "
                                                      "closer this drug cannot take a population to "
                                                      "zero at any point in its range; it can only "
                                                      "add to another agent's kill.",
        },
    },
    "temozolomide": {
        "status": GENUINELY_OPEN,
        "what_the_record_DOES_answer": "its HARMS, priced in commit 3e31013 after I made it a closer "
                                      "at four routes and charged it nothing: gut 0 of 12 (Cancedda "
                                      "2016, PMID 25382434) as Beta(1,13) at about 7%, never zero; "
                                      "marrow 1 of 21 given WITH an anthracycline (Dervisis 2007, "
                                      "PMID 17696856) used as a CEILING for the drug alone.",
        "what_is_still_open": "its DEPTH of kill. No canine cell-level measurement in this tumour "
                             "was found (searched: temozolomide + this tumour + cell lines + "
                             "cytotoxicity returns nothing on PubMed). This is the one agent of the "
                             "four for which the question is real.",
        "the_prior_now_stated": "kill ~ U(0, 0.0445) per day, the same ceiling as lomustine, graded "
                                "a CLASS ASSUMPTION and labelled as one. Direction written down: "
                                "both are alkylators whose lesion the same repair enzyme removes; "
                                "lomustine's lesion is a crosslink and temozolomide's a single "
                                "methyl adduct, which is the less lethal of the two per lesion, so "
                                "lomustine's ceiling is not exceeded by transfer.",
        "what_the_sweep_says": "the whole prior lies below growth (at most 0.49 of it). Not deep "
                               "enough as a sole closer anywhere in its range.",
    },
    "losartan": {
        "status": NOT_IN_THE_PROGRAMME,
        "settled_by": "commit 3e31013, whose own words are: 'Three remain unpriced BY DECLARATION, "
                      "each left in a closed_by list after being dropped from the programme: kinase "
                      "pair, losartan, anti-RANKL.'",
        "and_the_reason_it_was_dropped": "it blocks the monocytes the macrophage activator needs. A "
                                        "mechanism clash, recorded at the time.",
        "so_the_right_statement_is_not_that_it_needs_a_model": (
            "it is that routes 6 and 15, twenty cells, ARE CLOSED IN THE MATRIX BY AN AGENT THE "
            "PROGRAMME NO LONGER CONTAINS. That is a STALE closed_by, not a missing kill rate. "
            "CORRECTED: the first version said those cells then have no closer at all. They do -- "
            "route 6 also lists the checkpoint antibody and route 15 the checkpoint antibody and "
            "the targeted toxin, both of which are in the extinction model. Striking losartan "
            "leaves them gradeable."),
    },
    "MEK_plus_TORC1_2 (the kinase pair)": {
        "status": NOT_IN_THE_PROGRAMME,
        "settled_by": "commit 3e31013, same sentence. Replaced by programme D.",
        "but_one_thing_IS_new_and_is_recorded_here_rather_than_assumed": (
            "a dual PI3K/mTOR inhibitor has a real cell-level measurement IN THIS TUMOUR AND SPECIES: "
            "IC50 about 0.3 uM across three canine lines (DEN, CIN, SB-HSA), clinically achievable, "
            "with caspase and annexin-V evidence of apoptosis in the same cells and additive effect "
            "with doxorubicin (Pyuen 2018, PMID 30011343, DOI 10.1371/journal.pone.0200634). So the "
            "CLASS is measurable here even though this agent is out of the programme. Filed as a "
            "FORWARD candidate, not as an in-hand closer."),
    },
    "anti_RANKL / bone_seeking_agent / palliative_bone_radiotherapy": {
        "status": NOT_IN_THE_PROGRAMME,
        "settled_by": "commit 3e31013 for anti-RANKL; the bone row was re-filed as a MITIGATION "
                      "inside the survival calculation earlier.",
        "and_under_the_new_definition": "they were never closures. A fracture prevented is not a "
                                        "cell removed.",
    },
}


def the_sixty_cells_broken_down() -> dict:
    """Superseded by hsa_closed_means_zero.recount_against_extinction, which does this from the
    matrix instead of by hand. Kept as the record of two errors in the first version."""
    return {
        "two_errors_in_the_first_version_of_this_function": (
            "(1) it called lomustine's depth settled on a commit from ANOTHER LINE in ANOTHER "
            "TUMOUR; (2) it said the twenty cells on routes 6 and 15 had no closer once losartan "
            "was struck, when each route keeps a closer that is in the extinction model."),
        "the_outstanding_derivations": "TWO, not one and not four: lomustine and temozolomide, both "
                                       "now carrying a stated prior with a ceiling, and both below "
                                       "growth across the whole of it.",
        "see": "hsa_closed_means_zero.recount_against_extinction()",
    }


THE_FORWARD_PATH_IS_NOT_DROPPED = {
    "the_risk_this_tightening_created": (
        "a buildable agent that does not exist yet HAS NO MEASUREMENT OF CELLS LOST BY CONSTRUCTION. "
        "So a strict readout rule plus 'no assumed rate enters the catalogue' would silently delete "
        "every forward candidate, which neither instruction meant. Wes's standing rule stands: a "
        "forward path counts if it can really be built and its parts are demonstrated, and an open "
        "corner is not an acceptable stopping point."),
    "the_two_tracks_stay_distinct_and_both_visible": (
        "the IN-HAND verdict is scored under the strict definition. A FORWARD construct carries a "
        "kill derived from its demonstrated parts, graded TRANSFERRED or DERIVED and never MEASURED, "
        "with a prior and a sweep. It may not enter the in-hand catalogue and may not move the "
        "in-hand count."),
    "the_live_forward_list": {
        "epigenetic inhibitor (KDM2B / GSK-J4)": {
            "what_it_would_close": "the open corner, on the vaccine-invisible clone.",
            "its_basis": "target high in canine lines AND clinical cases, silencing kills via a "
                         "DNA-repair block, inhibitor shrank tumours in vivo (PMID 34023294).",
            "readout_class": "RESPONSE-DERIVED (xenograft volume). Licenses no depth under the "
                             "strict rule, which is exactly why it is forward and not in-hand.",
            "prior_and_sweep": "k ~ U(0.0, 2.5) after re-centring; corner 0.9636, and k=0 still "
                               "leaves 0.785, so the in-hand result does not depend on it.",
        },
        "alpha radioligand (Ac-225-PSMA-617 carrier)": {
            "what_it_would_close": "the corner on a marrow-sparing axis.",
            "its_basis": "106 patients, Beta 7/106 haematologic (PMID 35384462); target in every "
                         "canine sample (PMID 30601866).",
            "readout_class": "TIME-DERIVED (k = 1 - 1/2.56 from VISION, PMID 34161051). Licenses no "
                             "depth. Forward, not in-hand.",
            "prior_and_sweep": "k 0.61, below the 1.3 the corner needs alone; it earns its place by "
                               "freeing the binding marrow axis, worth margin 1.114 -> 1.183.",
        },
        "senescence inducer then platelet-sparing BCL-xL degrader": {
            "what_it_would_close": "nothing alone; a growth-independent PARTNER for the middle "
                                   "band and slow stratum. Scored in hsa_senolytic.",
            "its_basis": "one-two punch shown in human lines of this tumour type (PMID 38570028) "
                         "and after doxorubicin in mice (PMID 32652830).",
            "readout_class": "RESPONSE-DERIVED (volume, viable counts). Licenses no depth.",
            "prior_and_sweep": "median 0.94 logs over five cycles; closes the band in 0.019 of "
                               "its prior, the slow stratum in none. Not a closer because the "
                               "kill is a capped fraction per cycle.",
        },
        "dual PI3K/mTOR inhibitor": {
            "what_it_would_close": "routes 4, 8, 12b, 14 -- the same cells the dropped kinase pair "
                                   "was credited with, on a measured basis instead of an asserted "
                                   "one.",
            "its_basis": "IC50 about 0.3 uM in three canine cell lines OF THIS TUMOUR, with caspase "
                         "and annexin-V apoptosis in the same cells and additive effect with "
                         "doxorubicin (Pyuen 2018, PMID 30011343).",
            "readout_class": "BORDERLINE AND REPORTED BOTH WAYS. A proliferation IC50 is not an "
                             "LC50, so under the strict reading it licenses no depth; the caspase "
                             "and annexin evidence in the same cells is a cytotoxicity readout, so "
                             "under the permissive reading it does. NEW TONIGHT, and the only "
                             "candidate on this line with cell-level evidence in this tumour and "
                             "species.",
            "prior_and_sweep": "not yet derived into a per-day kill. Named, not claimed.",
        },
    },
    "candidates_that_fell_out_of_the_live_record_and_why": {
        "PSMA cell therapy": "target also on normal canine kidney, liver and gut. Excluded.",
        "PRAME TCR": "target absent in the splenic form (PMID 43085663). Excluded.",
        "NECTIN4 ADC": "neither kill nor exposure derivable. Excluded.",
        "oncolytic virus": "bounded from the dog osteosarcoma trial at a 12% ceiling (PMID "
                           "37965295) against the 90% the corner needs. Excluded ON EVIDENCE.",
        "second targeted-toxin cycle": "circulation axis 0.36. Excluded on toxicity.",
        "chemoembolization": "retained as SALVAGE for one-bed-dominant relapse, not as closure.",
    },
}


# =============================================================================================
# THE FORWARD PI3K/mTOR CANDIDATE: A PER-DAY EFFECT DERIVED FROM ITS OWN CURVES (2026-12-31)
# =============================================================================================
# Source, read in full: Pyuen 2018, PMID 30011343, DOI 10.1371/journal.pone.0200634. Three canine
# lines of THIS tumour. What the paper measures and what it does not:
#   MEASURED  72-hour growth-inhibition IC50 0.23 / 0.69 / 0.71 uM (CIN, SB, DEN), in 10% serum.
#   MEASURED  pathway knock-down: Akt 50% at ~0.25 uM, the downstream target at 0.5-1.0 uM.
#   STATED    "concentrations in excess of 1 uM are predicted to be supra-pharmacologic" -- the
#             authors' own ceiling on exposure. The dog pharmacokinetics are unpublished.
#   NOT GIVEN a lethal concentration, a clonogenic survival, a protein-bound fraction, any brain
#             figure. Apoptosis is shown as an area under a curve with no count.
#
# THE DERIVATION. A viable fraction v of control at 72 hours means the NET rate fell by
# -ln(v)/3 per day. In units of the cells' own in-vitro growth (doubling 24-30 h, a class
# assumption for adherent tumour lines, swept) that is kappa = (-ln v / 3) / g_vitro, which is the
# same growth-normalised quantity every kill on this line is carried in. v follows a Hill curve
# of slope 1 through the measured IC50.
#
# WHAT IT CANNOT SAY. kappa from a viable-cell count at a fixed hour does not separate arrest
# from kill (the forbidden-readout rule), so it licenses a NET-RATE effect, reported both ways.

PI3K_MTOR_IC50_UM = {"CIN": 0.23, "SB": 0.69, "DEN": 0.71}       # PMID 30011343, Fig 3B
PI3K_MTOR_EXPOSURE_CEILING_UM = 1.0                               # the authors' own statement
PI3K_MTOR_ASSAY_DAYS = 3.0
CLEARING_THRESHOLD = 1.403                                        # hsa_holding_and_clearing
ROUTE_12B_VACCINE_SHORTFALL = (3.0, 3.9)                          # route 12b's own note


def pi3k_mtor_per_day_effect(n: int = 200_000, seed: int = 20261231) -> dict:
    """Prior + Monte Carlo sweep for the forward candidate's growth-normalised effect.

    Priors, each stated: line uniform over the three measured; total concentration U(0.25, 1.0) uM
    (pathway IC50 up to the authors' ceiling); a serum-shift factor U(0.3, 1.0) on the active
    concentration because the assay ran in 10% serum and the dog's plasma is whole (unmeasured;
    the direction is down, so no mass above 1); in-vitro doubling U(24, 30) h.
    """
    import numpy as np
    rng = np.random.default_rng(seed)
    ic50 = rng.choice(list(PI3K_MTOR_IC50_UM.values()), n)
    conc = rng.uniform(0.25, PI3K_MTOR_EXPOSURE_CEILING_UM, n) * rng.uniform(0.3, 1.0, n)
    g_vitro = np.log(2.0) / (rng.uniform(24.0, 30.0, n) / 24.0)
    v = 1.0 / (1.0 + conc / ic50)
    kappa = (-np.log(v) / PI3K_MTOR_ASSAY_DAYS) / g_vitro
    lo, hi = ROUTE_12B_VACCINE_SHORTFALL
    need = 1.0 - 1.0 / rng.uniform(lo, hi, n)     # arrest that brings the vaccine's shortfall to 1x
    best = (-np.log(1 / (1 + 1.0 / 0.23)) / 3.0) / (np.log(2.0) / 1.25)
    return {
        "kappa_median": round(float(np.median(kappa)), 3),
        "kappa_5_95": (round(float(np.quantile(kappa, 0.05)), 3),
                       round(float(np.quantile(kappa, 0.95)), 3)),
        "kappa_at_the_most_generous_corner": round(float(best), 3),
        "share_reaching_the_clearing_threshold_alone": round(float((kappa >= CLEARING_THRESHOLD).mean()), 4),
        "share_supplying_the_arrest_route_12b_needs": round(float((kappa >= need).mean()), 4),
        "arrest_route_12b_needs": (round(1 - 1 / lo, 3), round(1 - 1 / hi, 3)),
        "grade": "DERIVED from the agent's own curves in this tumour and species; exposure a "
                 "stated ceiling, serum shift a labelled assumption",
        "the_dominant_unknown": "the concentration actually reached (ceiling x serum shift)",
        "the_readout_both_ways": {
            "strict": "a viable-cell count at a fixed hour is a forbidden readout for a DEPTH, so "
                      "this licenses no closure at all",
            "permissive": "read as a net-rate effect it removes about three tenths of growth (median 0.29), "
                          "below the clearing threshold in every draw",
        },
        "verdict_for_the_open_cells": (
            "DOES NOT CLOSE THEM. Alone it never reaches the clearing threshold, and it supplies "
            "the arrest route 12b needs only at the generous corner. It stays on the forward "
            "track as a partner, not a closer, and the in-hand count does not move."),
        "brain": "no brain figure exists for this compound and at 685 Da none should be assumed; "
                 "the class's brain-penetrant member is a different compound with no potency "
                 "measured in this tumour, so it is named as the next candidate, not scored",
    }


ROUTE_12B_READ_BOTH_WAYS = {
    "the_count_keeps_it_OPEN": "ten cells, because its recorded arresting agent was dropped and "
                               "its own note says the vaccine alone falls short 3.0-3.9x.",
    "the_other_reading": (
        "hsa_holding_and_clearing already records this route as a state of the tumour the growth "
        "prior spans. On that reading its nine non-brain cells are the fastest growth stratum of "
        "the simulation, which reaches zero in 0.735 of dogs, and only the brain cell stays open."),
    "why_the_count_does_not_take_the_favourable_one": (
        "the simulation clears a faster tumour MORE often because every kill is carried as a "
        "multiple of growth. That scaling is sound for a cycle-dependent cytotoxic and is not "
        "established for an immune kill, and the two layers disagree on exactly this clone. A "
        "figure is not moved in the favourable direction on a contested assumption."),
    "so_the_open_cells_are": "13 on the count, 4 on the other reading, and ALL of the 4 are at the "
                             "brain. Either way the brain is where depth is missing.",
}
