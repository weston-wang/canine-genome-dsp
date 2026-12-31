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
        "status": SETTLED,
        "settled_by": "commit 99cb75a, 'The clearances are not robust: two routes to the backbone's "
                      "kill, and the result turns on which end'.",
        "what_it_has": "A DERIVED KILL IN PER-DAY UNITS, BY TWO INDEPENDENT ROUTES THAT OVERLAP -- "
                       "0.0445/day from a canine response rate (46% of 59 dogs, PMID 17338159) and "
                       "0.0206 to 0.0455/day from regrowth data (disease-free interval 243 d, 10 of "
                       "16 relapsing at median 201 d, PMID 19453368) read against the growth bar. "
                       "That overlap is the FIRST CROSS-CHECK ON THIS LINE between two canine "
                       "measurements of one drug.",
        "the_weakness_already_recorded_in_the_same_commit": "the credited value sits AT THE TOP of "
                                                            "the implied band: consistent at the "
                                                            "slowest-residual end, about double the "
                                                            "implied kill at the fastest. And the "
                                                            "term it turns on is the residual burden "
                                                            "after debulking, which is the one input "
                                                            "standard_audit.failing() still returns.",
        "so_my_claim_that_it_had_no_depth_was_WRONG": True,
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
        "the_honest_option_under_the_standing_rule": "a prior plus a sweep, not an assumption, and "
                                                     "reported both ways on the readout class -- "
                                                     "never a number typed in to make a cell close.",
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
            "PROGRAMME NO LONGER CONTAINS. That is a STALE closed_by, not a missing kill rate. Under "
            "the new definition those cells have no closer at all."),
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
    """The 60 ungradeable cells are two different problems, not one."""
    return {
        "routes_4_8_14_and_part_of_12b__lomustine_and_temozolomide": {
            "cells": 40,
            "the_agents_ARE_in_the_live_programme": True,
            "lomustine": "HAS a cross-checked derived depth (99cb75a). My earlier claim was wrong.",
            "temozolomide": "depth genuinely open; harms priced (3e31013).",
            "verdict": "gradeable in principle; one derivation outstanding, not four.",
        },
        "routes_6_and_15__losartan": {
            "cells": 20,
            "the_agent_IS_in_the_live_programme": False,
            "verdict": "STALE closed_by. These cells have no closer in the programme at all and are "
                       "OPEN under the new definition for that reason, which is a different and "
                       "worse problem than a missing kill rate.",
        },
        "the_correction_to_my_own_report": (
            "I told Wes four drugs had a rate and no measured depth. Two of those agents are not in "
            "the programme, and one of the remaining two already has a depth derived two ways. The "
            "real outstanding derivation is ONE agent, temozolomide."),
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
