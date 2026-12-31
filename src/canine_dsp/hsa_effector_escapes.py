"""Audit the escape catalogue against the list of KILLING MECHANISMS, not against its own papers.

Prompted by another line (2026-12-31), which ran this and found three holes. The generalisation it
drew is the useful part, and it holds here: what a catalogue built from the literature misses is not
"effectors are under-covered" but **a treatment failing WITH ITS TARGET FULLY DISPLAYED**. Every
escape in this line's catalogue is a cell becoming invisible (antigen loss, MHC-I loss, B2M/TAP
loss), unreachable (sanctuary), unkillable by a drug (resistance), or inert (dormancy). Not one is a
cell that is fully displayed, correctly recognised, and still not killed.

The audit therefore starts from the effector side: for each way this programme kills, what does the
effector require in addition to recognising the cell, and is the failure of that requirement in the
catalogue?

THE DECIDING DISTINCTION, which is what keeps most of this from opening a cell: an escape acting on
a mechanism whose effect size is CALIBRATED FROM AN OUTCOME is already inside that number -- the
dogs in the trial carried whatever "don't eat me" signal they carried, and the hazard ratio is what
happened anyway. An escape acting on a mechanism whose effect size is a MECHANISTIC ARGUMENT WITH NO
RATE is not priced in at all. This line has exactly one kill leg of the second kind, and that is
where the hole is.
"""
from __future__ import annotations


# =============================================================================================
# 1. HOW THIS PROGRAMME KILLS, AND WHAT EACH EFFECTOR NEEDS BEYOND RECOGNITION.
# =============================================================================================

KILL_MECHANISMS = (
    {"mechanism": "cytotoxic T cell (vaccine T-cell arm)",
     "needs_beyond_recognition": "peptide-MHC display, a functioning synapse, no local suppression",
     "effect_size_is": "OUTCOME-CALIBRATED (235 days against 136 in the vaccine's own dog trials)",
     "escape_in_the_catalogue": "routes 4, 14 (display), 6, 15 (suppression)"},
    {"mechanism": "antibody (vaccine antibody arm)",
     "needs_beyond_recognition": "an effector arm -- Fc-receptor phagocytosis or ADCC, or "
                                 "complement lysis. THE MODEL NEVER SAYS WHICH: this arm is "
                                 "defined in REACH and REACH_BASIS by where the antibody gets, "
                                 "and nowhere by how it kills once it is there.",
     "effect_size_is": "OUTCOME-CALIBRATED, inside the same vaccine trials",
     "escape_in_the_catalogue": "antigen loss only (route 4). Nothing about the effector arm."},
    {"mechanism": "macrophage phagocytosis (the macrophage activator, L-MTP-PE)",
     "needs_beyond_recognition": "the absence of a 'don't eat me' signal. An activated macrophage "
                                 "that has found the cell still does not eat it if CD47 is engaging "
                                 "SIRP-alpha.",
     "effect_size_is": "OUTCOME-CALIBRATED (the hazard ratio of its 32-dog randomised trial in "
                       "this disease)",
     "escape_in_the_catalogue": "NOTHING. See THE_THREE_HOLES."},
    {"mechanism": "NK missing-self killing, the backup the badge-loss routes lean on",
     "needs_beyond_recognition": "an activating ligand that reaches the receptor. A ligand "
                                 "EXPRESSED on the cell but also SHED as a soluble decoy blinds "
                                 "the receptor while the cell still displays it.",
     "effect_size_is": "A MECHANISTIC ARGUMENT WITH NO RATE -- 'badge-less cells also become "
                       "visible to natural killer cells'. No number, no trial, nothing calibrated.",
     "escape_in_the_catalogue": "NOTHING, and this is the leg where it matters."},
    {"mechanism": "cytotoxic chemotherapy (doxorubicin, oral cyclophosphamide)",
     "needs_beyond_recognition": "a dividing cell and intracellular drug",
     "effect_size_is": "OUTCOME-CALIBRATED from trial survival",
     "escape_in_the_catalogue": "routes 1-3, 12a (resistance), 13 (quiescence), efflux"},
    {"mechanism": "targeted toxin (eBAT)",
     "needs_beyond_recognition": "no neutralising antibody, target still present",
     "effect_size_is": "DERIVED log-kill from its dog trial",
     "escape_in_the_catalogue": "neutralising antibodies are on record; target loss sits in route 8"},
    {"mechanism": "radioligand (near-future)",
     "needs_beyond_recognition": "nothing immunological; it breaks DNA",
     "effect_size_is": "TRANSFERRED from the human trial",
     "escape_in_the_catalogue": "DNA repair; it is immune to every escape in this module"},
    {"mechanism": "epigenetic inhibitor (the corner's closer)",
     "needs_beyond_recognition": "nothing immunological; it blocks DNA repair",
     "effect_size_is": "a prior bounded by demonstrated shrinkage",
     "escape_in_the_catalogue": "target dependence; also immune to this module"},
)


THE_FAILURE_SHAPE = (
    "A catalogue built from the papers it was assembled from enumerates what the TUMOUR does. The "
    "escapes it misses are the ones where the tumour does nothing at all: the target is fully "
    "displayed, the effector arrives and recognises it, and the kill still does not happen because "
    "a second signal vetoes it. Three of the eight kill mechanisms above have such a requirement "
    "and none of the three had its failure in the catalogue."
)


# =============================================================================================
# 2. THE THREE HOLES, WITH WHAT IS ACTUALLY MEASURED.
# =============================================================================================

THE_THREE_HOLES = {
    "the_do_not_eat_me_signal": {
        "what_it_is": "CD47 on the tumour cell engaging SIRP-alpha on the macrophage, which vetoes "
                      "phagocytosis of a cell the macrophage has already found.",
        "why_it_lands_on_THIS_line": "the macrophage activator is the agent that CARRIES this "
                                     "line's verdict -- condition C2, whether it is as strong as "
                                     "its own 32-dog trial measured, is the decisive condition. Its "
                                     "whole mechanism is switching macrophages into a tumour-"
                                     "killing state, and this signal acts DOWNSTREAM of "
                                     "polarisation.",
        "evidence_human": "1,242 sarcoma specimens across 24 types: CD47 staining is BIMODAL (most "
                          "cases either 0% or >90% of tumour cells) and the HIGHEST scores of any "
                          "subtype are in chordoma, ANGIOSARCOMA and pleomorphic liposarcoma, with "
                          "SIRP-alpha correlating. Macrophages outnumber tumour-infiltrating "
                          "lymphocytes across nearly all types, and M2 outnumber M1 (Dancsok 2020, "
                          "PMID 32313727, 10.1080/2162402X.2020.1747340).",
        "evidence_systematic": "a 2026 systematic review of 50 studies, searched without language "
                               "restriction: expression 'consistent in chordoma and angiosarcoma', "
                               "blockade consistently increased phagocytosis preclinically, and "
                               "only two single-arm interventional trials have enrolled sarcoma "
                               "patients at all (Xiao 2026, PMID 42939993, "
                               "10.3390/biomedicines14102187).",
        "evidence_canine": "the canine CD47/SIRP-alpha axis is 'conserved biochemically and "
                           "functionally'; high-affinity SIRP-alpha variants antagonise canine CD47 "
                           "and stimulate phagocytosis of canine cancer cells (Weiskopf 2016, PMID "
                           "27856424, 10.1158/2326-6066.CIR-16-0105).",
        "grade": "TRANSFERRED. The human counterpart of this tumour is one of the two subtypes "
                 "where the signal is consistently high, and the axis is shown conserved in this "
                 "species. It is NOT measured in canine hemangiosarcoma.",
        "does_it_open_a_cell": "NO, and the reason is the deciding distinction, not luck. The "
                               "activator's effect size is the hazard ratio of a randomised trial "
                               "IN THIS DISEASE IN THIS SPECIES. Those dogs' tumours carried "
                               "whatever CD47 they carried, and 14.4 months against 9.8 is what "
                               "happened anyway. The escape is already inside the number.",
        "what_it_DOES_change": "it bounds the headroom. Any claim that the activator could be "
                               "pushed ABOVE its trial value by better macrophage recruitment is "
                               "now answered: recruitment is not the binding step, the veto is. And "
                               "C2's weak tail -- the activator being weaker than its trial "
                               "measured -- now has a named mechanism rather than being pure "
                               "sampling uncertainty.",
    },
    "the_soluble_decoy": {
        "what_it_is": "an activating ligand expressed on the tumour cell AND shed into plasma, "
                      "where it occupies the NK receptor and blinds the synapse while the cell goes "
                      "on displaying the ligand.",
        "why_it_lands_on_THIS_line": "routes 4 and 14 (antigen loss, B2M/TAP loss) are closed on "
                                     "the antibody arm, the checkpoint antibody and the activator, "
                                     "with NK missing-self killing as the stated backup. That "
                                     "backup is THE ONE KILL LEG ON THIS LINE WITH NO CALIBRATED "
                                     "RATE: it is the sentence 'badge-less cells also become "
                                     "visible to natural killer cells' and nothing else. An escape "
                                     "against an uncalibrated leg is not priced in anywhere.",
        "evidence_canine": "measured in dogs, in another tumour: in canine lymphoma MIC-A is "
                           "positive in 7 of 27 and MIC-B in 20 of 27, AND soluble sMIC-A and "
                           "sMIC-B are significantly higher than in healthy dogs; the authors state "
                           "the mechanism directly, that the soluble molecules interfere with the "
                           "immune synapse between NK cells and tumour cells and impede NK "
                           "cytotoxicity (Lopez-Montano 2023, PMID 37672843, "
                           "10.1016/j.vetimm.2023.110647).",
        "grade": "INDIRECT (rule 10): same species, different tumour. Not measured in this disease.",
        "does_it_open_a_cell": "NO, but only because the NK backup was never load-bearing: routes 4 "
                               "and 14 are closed by the antibody arm and the activator, with NK "
                               "killing named as an additional argument. THE CORRECT EFFECT IS TO "
                               "WITHDRAW THE NK SENTENCE as a closure argument, not to open the "
                               "cell. It was carrying rhetorical weight it could not support even "
                               "before this escape: no rate, no trial, no transfer.",
        "what_it_DOES_change": "the two badge-loss routes now rest on two agents instead of two "
                               "agents plus a free argument. That is a narrowing of the basis, "
                               "which is the honest direction.",
    },
    "complement_regulators": {
        "what_it_is": "CD46, CD55 and CD59 turned up on the tumour cell, which aborts "
                      "complement-dependent lysis after the antibody has bound.",
        "why_it_cannot_be_scored_here_yet": "because THE ANTIBODY ARM NEVER STATES ITS EFFECTOR "
                                            "MECHANISM. It is defined by reach -- roughly 0.1% of "
                                            "serum concentration into the compartment -- and "
                                            "nowhere by whether the kill is Fc phagocytosis, ADCC "
                                            "or complement. An escape against an unstated mechanism "
                                            "cannot be graded, and the gap is in the ARM, not in "
                                            "the escape list.",
        "search_result": "searched and effectively empty in this species: one 2001 record for "
                         "CD55/CD59 in canine tumours and nothing on this tumour. So even with the "
                         "arm specified, this would be a class-level transfer from human work.",
        "grade": "NOT ASSESSABLE, with the reason being a defect in the kill description rather "
                 "than absent data. Recorded as the smallest of the three and as the one that "
                 "names a job: say how the antibody arm kills.",
    },
}


# =============================================================================================
# 3. THE AUDIT RUN IN REVERSE, which is where the sharpest finding is.
# =============================================================================================

THE_REVERSE_AUDIT = {
    "the_question": "is any escape filed somewhere OTHER than as an escape, and so never set "
                    "against a way of killing?",
    "the_finding": "YES, and it is the same molecule. hsa_coverage_verification files "
                   "'macrophage checkpoint agents (CD47/SIRPa, CSF1R)' as a TREATMENT CLASS, "
                   "assessed and set aside: 'they act on the axis routes 6 and 15 already close "
                   "with two existing agents; no canine agent exists, so they would be to-build "
                   "and add no closure'.",
    "what_is_wrong_with_that_in_two_ways": (
        "(1) IT ANSWERS THE WRONG QUESTION. Whether CD47 blockade is a useful AGENT is a different "
        "question from whether CD47 is an ESCAPE against the agent this line's verdict already "
        "depends on. Filing a molecule under treatments can retire it from the escape list without "
        "anyone deciding to. "
        "(2) ITS STATED REASON IS FACTUALLY WRONG. 'No canine agent exists' -- a canine-"
        "antagonising high-affinity SIRP-alpha variant was made, shown to stimulate phagocytosis "
        "of canine cancer cells, given as an Fc fusion with single-agent efficacy in a xenograft, "
        "and in combination with a canine-specific anti-CD20 produced cures in 100% of mice "
        "bearing canine lymphoma, with an animal-health company on the paper (Weiskopf 2016). "
        "Under rule 13 that is NEAR-FUTURE, not to-build."
    ),
    "the_generalisation": "run the catalogue BOTH ways. Forwards it answers 'is every escape "
                          "closed'. Backwards it answers 'is every molecule that appears anywhere "
                          "in the record set against both questions -- can it kill, and can it stop "
                          "a kill'. A molecule filed under one heading is invisible to the other.",
}


AGENT_CLASS_CHECK = {
    "class": "CD47 / SIRP-alpha blockade",
    "was_it_in_the_catalogue": "no -- present only as a coverage-verification line item that set "
                               "it aside, with a reason that does not survive contact with the "
                               "literature.",
    "tier_under_rule_13": "NEAR-FUTURE: clinical-stage mechanism in humans, the canine axis shown "
                          "conserved, a canine-antagonising molecule built and tested in vivo, and "
                          "an animal-health company among the authors. Not exists-today (no "
                          "licensed veterinary product) and not theoretical.",
    "what_it_would_be_FOR_here": "not a new route closer. It is the only candidate that could lift "
                                 "the activator ABOVE the hazard ratio of its own trial, because it "
                                 "removes the veto that was in force during that trial. Every other "
                                 "lever on C2 found so far moves the schedule or the dose.",
    "what_is_missing_before_it_counts": "a dose in the dog; CD47 measured in canine "
                                        "hemangiosarcoma, which has not been done in any species' "
                                        "veterinary literature found here; and the anaemia that "
                                        "the human class is known for, which lands on the one "
                                        "binding axis on this line (red cells and marrow). That "
                                        "last point is why it is not simply free: the agent that "
                                        "would raise the kill spends the budget that is already "
                                        "short.",
}


def audit() -> dict:
    """The whole audit, forwards and backwards."""
    uncalibrated = [m for m in KILL_MECHANISMS
                    if "MECHANISTIC ARGUMENT WITH NO RATE" in m["effect_size_is"]]
    uncovered = [m for m in KILL_MECHANISMS if m["escape_in_the_catalogue"].startswith("NOTHING")]
    return {
        "kill_mechanisms": len(KILL_MECHANISMS),
        "with_an_effector_side_requirement": 3,
        "whose_failure_was_in_the_catalogue": 0,
        "mechanisms_with_no_calibrated_rate": [m["mechanism"] for m in uncalibrated],
        "mechanisms_with_no_escape_listed": [m["mechanism"] for m in uncovered],
        "cells_opened": 0,
        "why_not": "the two scoreable holes act on mechanisms whose effect sizes are calibrated "
                   "from outcomes in this disease and this species, so the escape is already "
                   "inside the measured number. The exception is the NK backup, which has no "
                   "calibrated rate at all -- and the right response there is to WITHDRAW the "
                   "argument rather than to open the cell, because it was never load-bearing.",
        "what_changed": ("one closure ARGUMENT withdrawn (NK missing-self as a backup for the "
                         "badge-loss routes); one agent class promoted from 'set aside, no canine "
                         "agent' to NEAR-FUTURE with its own canine molecule; one named mechanism "
                         "put behind C2's weak tail; and one job named -- say how the antibody arm "
                         "kills, because an arm defined only by reach cannot be audited for "
                         "effector escapes at all."),
        "languages_searched": "English. PubMed does not index CJK query strings (a tool limit "
                              "already on this line's record, not a literature result), so the "
                              "non-English cover here comes from Xiao 2026, a systematic review "
                              "run WITHOUT LANGUAGE RESTRICTION over three databases and three "
                              "trial registers by a Shanghai group, which is a better instrument "
                              "for this question than a keyword search would have been.",
    }
