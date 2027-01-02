"""M.222. THE BODY CARRIED BOTH THE NUMBER AND AN ESCAPE THE ABSTRACT NEVER MENTIONS.

First agent on this row whose DERIVED kill exceeds its own requirement -- and the same figure's paper names,
in the figure legend and again in the discussion, the mechanism by which the survivors survive.

Row open at M.147, open now. Nothing scored: the escape is unclosed and the transporter boolean is unmeasured.
"""

import math

#: THE SOURCE, READ IN FULL (PMC12333229), with its correction already read at M.219.
THE_SOURCE = (
    "According to PubMed, Wang / Konopleva et al., 'Efficacy of a novel BCL-xL degrader, DT2216, in preclinical "
    "models of JAK2-mutated post-MPN AML', Blood 2025;146(3):341-355 (PMID 40163809, doi "
    "10.1182/blood.2024027117), read in full from PMC12333229. Its published correction (PMID 42241036) was read "
    "at M.219 and is a figure-label swap in the BH3 panel, not a data revision. "
    "PROVENANCE, recorded and not disqualifying: the conflict-of-interest statement says two authors 'are "
    "cofounders of, and have equity in, Dialectic Therapeutics, which develops BCL-xL PROTAC to treat cancer'. "
    "The compound's developers are among the authors."
)

#: THE KILL FIGURE, IN THE READOUT THIS ROW ACTUALLY NEEDS.
THE_CLONOGENIC_FIGURE = {
    "what_was_measured": "Colony-forming-unit assays on CD34+ cells sorted from patients with post-MPN AML, in "
        "methylcellulose for **10 to 14 days**, 3 primary JAK2-mut samples: AZA 100 nM alone gave a 30% colony "
        "reduction (25.7-36.4%, P=.0008); **DT2216 50 nM alone gave a 69% reduction (58.3-77.5%, P=.0003)**; the "
        "combination 76% (70.9-79.8%, P<.0001). DT2216 'also significantly reduced the SIZE of the colonies'.",
    "WHY_THIS_READOUT_AND_NOT_THE_IC50": "E5 is a CD34+/CD117+/CD133+ progenitor whose contribution to this row "
        "is CLONOGENIC POTENTIAL, not bulk viability. A colony count in sorted CD34+ primary cells is that exact "
        "quantity. Rule 14's preference for a measurement in the compartment at issue, applied to a cell state "
        "rather than an anatomical compartment.",
    "THE_INTERNAL_TENSION_THAT_MUST_TRAVEL_WITH_IT": "**The clonogenic assay was run at 50 nM while the viability "
        "IC50 in the SAME cell type is 2.19 +/- 1.64 uM (range 0.41-4.31) at 24 h** -- about 40-fold higher. The "
        "cell lines are 1.61 +/- 0.81 uM (parental) and 5.35 +/- 3.84 uM (ruxolitinib-resistant); only the "
        "iPSC-derived progenitors gave 43 nM. So a 69% clonogenic reduction sits two orders below the viability "
        "IC50 in the same cells. The reconciliation is that clonogenic potential is the more sensitive readout, "
        "which is ORDINARY for this assay -- but it means **THE TWO FIGURES MAY NOT BE COMBINED**, and a kill "
        "derived from the clonogenic assay may not later be 'checked' against the micromolar IC50 as though they "
        "measured one thing. Rule 18(b): which end, which state.",
}

#: THE DERIVATION. Stated as DERIVED, with both ranges propagated rather than a point.
CLONOGENIC_REDUCTION_RANGE = (0.583, 0.690, 0.775)   # low, central, high, from the paper's own range
ASSAY_DAYS_RANGE = (10.0, 14.0)                      # the paper's own "10 to 14 days"


def derived_clonogenic_kill_per_day(reduction: float, days: float) -> float:
    """Clonogenic kill as a first-order rate: -ln(surviving colony fraction) / assay length.

    DERIVED, not measured. The assay reports a SURVIVING FRACTION over a stated interval, so a rate follows
    only under the model's own first-order assumption -- which is the same assumption every other kill term
    on this line carries, so it introduces no new one here.
    """
    return -math.log(1.0 - reduction) / days


#: THE BRACKET, both ranges propagated. Rule 21(a): graded at the worst of its inputs.
THE_DERIVED_RATE = {
    "bracket": "0.06248/day (58.3% reduction read over the LONGEST assay) to 0.14917/day (77.5% over the "
        "SHORTEST), central 0.08366-0.11712 depending on assay length, midpoint about **0.098/day**.",
    "GRADE": "DERIVED, and under rule 21(b) it inherits the shallowest reading among its inputs -- the figure is "
        "read in FULL_TEXT, so this one is not abstract-limited. But it is a human, MYELOID, in vitro figure: "
        "the transfer to a canine lymphoid progenitor is cross-species AND cross-lineage and must be written "
        "down before the number is entered, which has NOT been done here.",
    "WHICH_END_AND_WHICH_STATE": "Per patient-sample colony count, 3 samples, CD34+ sorted, 50 nM, human "
        "post-MPN AML, methylcellulose, 10-14 days, single agent. Not a dog, not a lymphoid cell, not in vivo, "
        "and not in a sanctuary compartment.",
}

#: THE COMPARISON AGAINST M.221's CURVE. The first time this row has had an agent clear its own requirement.
AGAINST_THE_REQUIREMENT = {
    "the_requirement, from M.221": "0.0134/day at zero harm; **0.03004 at the stored chronic intrathecal charge "
        "of 0.60; 0.03255 at 0.63; 0.04915 at 0.84; 0.17028 at 2.01**.",
    "THE_INEQUALITY": "**EVEN THE FLOOR OF THE DERIVED BRACKET (0.06248/day) EXCEEDS THE REQUIREMENT AT EVERY "
        "INTRATHECAL LOAD UP TO AND INCLUDING 0.84** -- 0.0625 against 0.0492, a margin of 27%. At the worst "
        "measured series (load 2.01, requirement 0.17028) NO POINT of the bracket suffices, not even the "
        "0.14917 ceiling. So the verdict is decidable over the range rather than at a point: it holds for three "
        "of the four anchors at every value of the derived bracket, and fails at the fourth at every value.",
    "WHY_THIS_IS_A_FIRST_ON_THIS_ROW": "Every previous candidate failed on MAGNITUDE or on an axis. M.203 "
        "recorded that the row 'has never been short of kill magnitude -- it is short of kill ON AN AFFORDABLE "
        "AXIS'. This is the first agent whose derived rate, on a route the programme already pays for, exceeds "
        "the requirement that route imposes.",
    "AND_IT_IS_STILL_NOT_A_CLOSURE, for three separate reasons": "(1) the transporter boolean is UNMEASURED "
        "(M.220), and at efflux=True the agent does not cover or reach E5 at all, so the whole comparison "
        "evaporates; (2) the cross-species, cross-lineage transfer is not written down; (3) **the escape below**, "
        "which is new and unclosed.",
}

#: THE ESCAPE. IN THE FIGURE LEGEND AND THE DISCUSSION, NOT IN THE ABSTRACT. Rule 18(a) earning its keep again.
THE_SURVIVORS_UPREGULATE_MCL1 = {
    "the_observation, quoted": "Figure 5D's own text: 'In the combination treatment group, although the cell "
        "count was the lowest, **remaining cells expressed elevated level of MCL-1, suggesting a possible "
        "mechanism of cell survival under DT2216 pressure.**' And the Discussion, generalising it: 'Our previous "
        "work indicated that monotherapy with DT2216 or the second generation PROTAC 753B **may increase MCL-1 "
        "expression, conferring protection against apoptosis.**'",
    "WHY_IT_LANDS_SQUARELY_ON_THIS_ROW": "E5 is the lineage that PERSISTS -- the row is lost to a survivor, not "
        "to a bulk failure. An escape that is expressed specifically BY THE CELLS THAT SURVIVE THE AGENT is "
        "therefore aimed at exactly the quantity this row is decided by. It is not a side effect of the "
        "combination: the discussion reports it for MONOTHERAPY and for the second-generation degrader too.",
    "AND_IT_IS_A_RULE_9_ADDITION, not a caveat": "This is a NEW ESCAPE ROUTE for this candidate class, measured "
        "in the same paper that supplies its kill. Under rule 9 it must be enumerated and recorded, not carried "
        "as a qualification -- a candidate evaluated without it would be evaluated against an incomplete escape "
        "list, which is CLAUDE.md failure 5.",
    "THE_OBVIOUS_REPAIR_IS_REFUSED_AND_THE_PAPER_SAYS_SO": "DT2216 plus an MCL-1 inhibitor is the most "
        "synergistic pairing they tested (CI 0.130 +/- 0.043). The discussion refuses it: 'Although combination "
        "of DT2216 with MCL-1 inhibitor is highly potent, **clinical use of MCL-1 inhibitors is halted because of "
        "on-target cardiac toxicities**, and alternative strategies are needed.' Note the shape -- CARDIAC is a "
        "FREE axis on this row (M.202), so the refusal is NOT an affordability one in this model; it is that the "
        "class is halted, and per rule 13 a class may be excluded for a stated scientific reason, which an "
        "on-target halt is.",
    "THE_NON_TOXIC_REPAIR_AND_ITS_OWN_CATCH": "Azacitidine is the partner they chose, and it WORKS ON THIS "
        "ESCAPE: 'when DT2216 was combined with AZA or ruxolitinib, it reduced MCL-1, in part, through "
        "caspase-induced cleavage'. **BUT AZA IS A HYPOMETHYLATING AGENT AND ITS INCORPORATION REQUIRES DNA "
        "SYNTHESIS, SO IT IS DIVISION-GATED** -- which is the exact bar M.213 showed removes every cytotoxic in "
        "this pool from E5, the intrathecal pump included, and M.205 showed removes methotrexate. So the repair "
        "that is affordable cannot reach the lineage that needs it, and the repair that reaches it is halted. "
        "**NOT YET TESTED IN THE MODEL -- stated as the shape to test, not as a result.**",
}

#: TWO THINGS THE BODY SETTLED THAT WERE PREVIOUSLY INFERRED.
WHAT_THE_BODY_CONFIRMED = {
    "the_coherence_check_is_now_MEASURED_and_stronger_than_I_stated_it": "M.218 argued that a BCL-2-selective "
        "agent should fail on a BCL-xL-dependent lineage, and offered as evidence that venetoclax sits in this "
        "catalogue doing nothing -- which is an absence. The body measures it: venetoclax IC50 in JAK2-mut AML "
        "cells is **7.54 +/- 0.79 uM against 1.41 +/- 1.58 uM in non-JAK2-mut (P<.0001)**, and BH3 profiling "
        "showed those cells release LESS cytochrome c with venetoclax and MORE with the BCL-xL-selective HRK "
        "peptide, DT2216 and ABT-263. So the BCL-2 agent is measurably WORSE in the BCL-xL-dependent state, not "
        "merely inactive. The check passed on better evidence than it was made with.",
    "THE_RESPONSE_PREDICTOR_IS_A_RATIO_AND_IT_IS_A_CANDIDATE_STRATUM": "'a negative correlation between the "
        "BCL2L1/(BCL2 + BCL2L1 + MCL1) relative expression and IC50 (r = -0.9033; P = .0484)', with no "
        "correlation for the BCL2 or MCL1 shares. So responsiveness is set by BCL-xL's RELATIVE abundance among "
        "the three, which is a property of the cell and is measurable -- a proper stratum by the standing rule "
        "rather than a share of patients. **n=4, so it is a lead and not an input.**",
}

#: WHAT THE IN VIVO ARM IS, STATED AT ITS STRENGTH.
THE_IN_VIVO_ARM_IS_HOLDING_NOT_CLEARING = (
    "The xenograft arm is 4 mice per group, SET2 cells, DT2216 15 mg/kg intraperitoneally every 4 days from day "
    "7 to day 35, and it reports 'significantly DELAYED SET2 AML cells progression' with reduced bioluminescence "
    "and 'prolonged survival' (P=.01), plus over 60% BCL-xL degraded after two doses. **UNDER RULE 17 THAT IS "
    "HOLDING AND EARNS NOTHING TOWARD THE BAR**: burden reduced and survival extended while dosing, with no "
    "statement that burden reached zero and no off-treatment observation. Recorded at that strength deliberately "
    "-- it is the arm a reader would most easily over-read. What it DOES supply is a duty-cycle input: dosing "
    "every fourth day sufficed to maintain degradation, which the discussion states explicitly."
)


def the_body_gave_the_number_and_an_escape_the_abstract_did_not() -> bool:
    """Guard. Asserts the derived rate is held as a bracket from both of the paper's own ranges and computed by
    the function rather than stored as a literal; that the clonogenic/IC50 tension is recorded as
    non-combinable; that the inequality against M.221's curve names both the anchors it clears and the one it
    does not; that the MCL-1 escape is recorded as a rule-9 addition with both repairs and each repair's own
    refusal; and that the in vivo arm is graded as holding. A later pass entering a kill from this paper
    without the escape, or reading the xenograft as a clearing, is what this forbids."""
    lo = derived_clonogenic_kill_per_day(CLONOGENIC_REDUCTION_RANGE[0], ASSAY_DAYS_RANGE[1])
    hi = derived_clonogenic_kill_per_day(CLONOGENIC_REDUCTION_RANGE[2], ASSAY_DAYS_RANGE[0])
    if not (abs(lo - 0.06248) < 1e-4 and abs(hi - 0.14917) < 1e-4):
        return False                      # the bracket must be computed, not quoted
    if not lo > 0.04915:
        return False                      # clears the 0.84-load requirement at its floor
    if not hi < 0.17028:
        return False                      # and fails the 2.01-load requirement at its ceiling
    t = THE_CLONOGENIC_FIGURE
    if "MAY NOT BE COMBINED" not in t["THE_INTERNAL_TENSION_THAT_MUST_TRAVEL_WITH_IT"]:
        return False
    if "2.19" not in t["THE_INTERNAL_TENSION_THAT_MUST_TRAVEL_WITH_IT"]:
        return False
    a = AGAINST_THE_REQUIREMENT
    if "0.06248" not in a["THE_INEQUALITY"] or "2.01" not in a["THE_INEQUALITY"]:
        return False
    if "UNMEASURED" not in a["AND_IT_IS_STILL_NOT_A_CLOSURE, for three separate reasons"]:
        return False
    e = THE_SURVIVORS_UPREGULATE_MCL1
    if "remaining cells expressed elevated level of MCL-1" not in e["the_observation, quoted"]:
        return False
    if "RULE 9" not in e["AND_IT_IS_A_RULE_9_ADDITION, not a caveat"].upper():
        return False
    if "halted" not in e["THE_OBVIOUS_REPAIR_IS_REFUSED_AND_THE_PAPER_SAYS_SO"]:
        return False
    if "DIVISION-GATED" not in e["THE_NON_TOXIC_REPAIR_AND_ITS_OWN_CATCH"]:
        return False
    if "NOT YET TESTED" not in e["THE_NON_TOXIC_REPAIR_AND_ITS_OWN_CATCH"]:
        return False
    c = WHAT_THE_BODY_CONFIRMED
    if "7.54" not in c["the_coherence_check_is_now_MEASURED_and_stronger_than_I_stated_it"]:
        return False
    if "n=4" not in c["THE_RESPONSE_PREDICTOR_IS_A_RATIO_AND_IT_IS_A_CANDIDATE_STRATUM"]:
        return False
    if "HOLDING AND EARNS NOTHING" not in THE_IN_VIVO_ARM_IS_HOLDING_NOT_CLEARING:
        return False
    return "cofounders" in THE_SOURCE
