"""M.220. THE ROW REDUCES TO ONE BOOLEAN AND ONE ACCESS FIGURE, NOT TO A POTENCY. And two numbers were
withdrawn on the way there, neither of which ever reached a report.

Row open at M.147, open now. The candidate is UNSCORED: no catalogue entry, and the two quantities the row
now turns on are unmeasured for this compound.
"""

# ---------------------------------------------------------------------------------------------------
# 1. THE TRANSPORTER QUESTION, WHICH M.214 MADE THE FIRST QUESTION FOR ANY CANDIDATE. IT DOES NOT RESOLVE.
# ---------------------------------------------------------------------------------------------------

THE_WARHEAD_IS_A_MEASURED_PGP_SUBSTRATE = {
    "source": "Vogler / Cohen, MRC Toxicology Unit Leicester, Biochem Biophys Res Commun 2011 (PMID 21514278, "
        "doi 10.1016/j.bbrc.2011.04.043), titled outright 'The B-cell lymphoma 2 (BCL2)-inhibitors, ABT-737 and "
        "ABT-263, are substrates for P-glycoprotein.'",
    "THREE_LEGS, which is why it is not a single-assay claim": "(1) with tritiated ABT-263, cells with high P-gp "
        "activity ACCUMULATED LESS DRUG -- a direct transport measurement, not an inference from resistance; "
        "(2) cells with increased P-gp expression were MORE RESISTANT to apoptosis induced by either compound; "
        "(3) tariquidar or verapamil SENSITISED those cells. Transport, phenotype and reversal all agree.",
    "THE_SPECIES_NOTE_AND_IT_IS_UNUSUALLY_FAVOURABLE_PROVENANCE_HERE": "The record's MeSH terms include **Dogs**, "
        "so the transport work is in dog-derived cells -- almost certainly the canonical MDCK/MDR1 assay. On a "
        "line whose standing problem is transferring human figures into a dog, a transporter measurement already "
        "in canine cells is the right species for once. Stated from the MeSH list; the body is UNREAD.",
    "why_it_matters_here_rather_than_generally": "M.214 established, on both legs and in two canine lymphoma cell "
        "lines, that E5's pump IS P-gp (ABCB1 and LRP higher in the side population, PMID 23167606), and refuted "
        "the obvious workaround under randomisation IN THIS DISEASE (valspodar, 20 dogs, double-blinded, no "
        "change in progenitor counts or survival, PMID 28357033). So a P-gp substrate is excluded from E5 by the "
        "same field that excludes hydroxychloroquine, and adding an inhibitor is already refuted.",
}

THE_CLASS_SAR_RUNS_THE_OTHER_WAY = {
    "source": "Zhao, AstraZeneca Gothenburg, Eur J Med Chem 2023 (PMID 37774507, doi "
        "10.1016/j.ejmech.2023.115830), a large-scale matched-molecular-pair kinetic analysis of P-gp efflux.",
    "what_it_says": "'Contrary to the rule-of-five compliant compounds, **proteolysis-targeting chimeras "
        "(PROTACs) have shown the OPPOSITE PREFERENCE of physicochemical properties to evade efflux**', and "
        "efflux mitigation 'is often driven by increased passive permeability'.",
    "WHY_THIS_IS_THE_RULE_15_ANSWER_AND_NOT_A_HOPE": "Rule 15 requires a written comparison and a DIRECTION "
        "before a figure moves between compounds. DT2216 carries an ABT-263-derived warhead, so the naive "
        "transfer is 'parent is a substrate, therefore so is the PROTAC'. This source is a mechanism-level reason "
        "the transfer does NOT hold at face value: the structure-activity relationship for efflux is different "
        "for this molecular class. It does not make the degrader non-effluxed; it removes the entitlement to "
        "assume either answer from the parent.",
}

BUT_A_CLINICAL_PROTAC_ENGAGES_PGP_HARD = {
    "source": "Yang / Tan, Pfizer and Arvinas, Br J Clin Pharmacol 2025, phase 1 (PMID 40825714, doi "
        "10.1002/bcp.70198).",
    "the_measurement": "A single 200 mg dose of vepdegestrant, a PROTAC oestrogen-receptor degrader, raised the "
        "exposure of dabigatran -- a probe P-gp substrate -- by **98% in AUC and 92% in Cmax** in healthy humans; "
        "the BCRP probe rosuvastatin moved only 11%.",
    "WHICH_DIRECTION_IT_PUSHES": "Doubling a probe substrate's exposure is P-gp INHIBITION, which means this "
        "PROTAC binds the transporter avidly at a clinical dose. It is not proof that a PROTAC is a substrate -- "
        "inhibitor and substrate are not the same role -- but it is direct human evidence that a clinical-stage "
        "molecule of this class INTERACTS STRONGLY WITH P-gp, which is the opposite of the reassurance the class "
        "SAR offers. Recorded because it runs against the candidate and rule 11 applies a correction at once.",
}

THE_COMPOUNDS_OWN_STATUS_IS_ABSENT_NOT_NEGATIVE = (
    "A PubMed search for DT2216's own efflux or transporter status returns **ZERO records**, and the broader "
    "PROTAC/P-gp/substrate search returns three, of which the two above are the only relevant ones. Per M.189's "
    "distinction that is an ABSENT result, not a negative one: nothing says the degrader escapes efflux and "
    "nothing says it does not. **SO THE BOOLEAN THE ROW TURNS ON IS UNMEASURED FOR THIS COMPOUND**, and entering "
    "it as False would assert the favourable end of an unmeasured quantity -- the exact defect M.210 caught here."
)

# ---------------------------------------------------------------------------------------------------
# 2. TWO NUMBERS WITHDRAWN BEFORE THEY REACHED ANYTHING. Both are the same defect at different levels.
# ---------------------------------------------------------------------------------------------------

WITHDRAWN_FIRST_A_CANDIDATE_IMMUNE_TO_THE_SWEEP = {
    "what_it_returned": "A first bisection swept the GLOBAL requirement with a candidate added, and returned "
        "0.04 -- the bottom of the bisection range -- at every potency from 0.05 to 1.6/day, and 0.11671 at "
        "efflux=True, also invariant. Both are below the 0.11900 floor.",
    "WHY_IT_IS_MEANINGLESS": "The swept quantity IS the pool's per-agent kill scalar: `_pools(ip, rate, 0.4)` "
        "multiplies every catalogue potency by `rate`. My candidate's potency was a FIXED LITERAL outside that "
        "scaling, so as the sweep drove the rest of the programme down the candidate kept its full kill. The "
        "bisection therefore measured 'how low can the REST go while one unscaled agent carries the row', which "
        "is not a requirement.",
    "THE_TELL_WAS_THE_INVARIANCE": "A requirement that does not move between potency 0.05 and 1.6 is not "
        "measuring potency. M.212 recorded the same tell and the same response -- suspect the stand-in before "
        "the catalogue -- and it is rule 21(c) one level up: a swept quantity and a fixed one were multiplied "
        "into one figure and read as though both were the same kind of thing.",
}

WITHDRAWN_SECOND_A_SCHEDULE_ARTEFACT_WEARING_A_KILL_THRESHOLD = {
    "what_it_returned": "Re-run properly -- global rate PINNED at the floor, the candidate's own kill bisected -- "
        "it returned 'clears iff candidate kill >= 0.01341/day' at efflux=False and **0.03182/day at "
        "efflux=True**.",
    "WHY_THE_SECOND_FIGURE_IS_WITHDRAWN_AND_IT_CONTRADICTED_A_SETTLED_FINDING": "An efflux-substrate candidate "
        "must not touch E5 at all, by M.214. Checked directly rather than argued: at efflux=True the candidate "
        "returns **covers(E5)=False and reaches(E5)=False**, at efflux=False both True. So raising an effluxed "
        "candidate's potency CANNOT clear E5 -- and yet the row cleared at 0.04. The cause is that "
        "`evaluate_best_schedule` searches over schedules, so ADDING ANY AGENT ENLARGES THE SEARCH SPACE and a "
        "different, better ordering becomes available in which the programme's own antigen-directed agents clear "
        "E5. **The 0.032 is a property of the schedule search, not a kill requirement on E5.**",
    "THE_GENERAL_FORM, which is the third instance this session": "A number moved for a reason other than the one "
        "it appeared to measure. M.211 was nominal-versus-charged; the first withdrawal above was scaled-versus-"
        "fixed; this is kill-versus-schedule. In all three every figure was individually correct. THE GUARD THAT "
        "CATCHES THIS IS NOT A PER-FIGURE CHECK: it is asking what else changed when the number changed, and for "
        "an agent-addition the answer always includes the schedule search.",
    "how_it_was_caught": "It contradicted M.214, which is a settled finding on this line, so under rule 18(d) "
        "the contradicting check was run before either was believed. A result that disagrees with the record is "
        "the cheapest defect to find and the most expensive to report.",
}

# ---------------------------------------------------------------------------------------------------
# 3. WHAT SURVIVES, AND IT IS A SHARPER STATEMENT OF THE ROW THAN ANYTHING BEFORE IT.
# ---------------------------------------------------------------------------------------------------

THE_SURVIVING_RESULT = {
    "the_measurement": "With the global rate pinned at the 0.11900 floor and the candidate charged NOTHING on a "
        "free axis -- a best case that cannot flatter a refusal -- the B CNS row clears IFF a non-effluxed, "
        "non-division-gated, direct-apoptosis agent at access 1.0 delivers about **0.0134/day of effective "
        "kill**. Verified per point, not only by bisection: at 0.010 and 0.0134 the row leaves E5 uncleared; at "
        "0.020, 0.0318 and 0.040 every lineage clears inside every window.",
    "AND_TWO_LINEAGES_ARE_UNCLEARED_AT_THE_FLOOR_NOT_ONE": "Without the candidate the floor leaves **'drug-"
        "sensitive bulk' AND E5** uncleared. Every previous section on this row named E5 alone. A candidate at "
        "0.010/day already clears the bulk and leaves only E5, so the bulk is the cheap half and E5 is the "
        "binding one -- which is what M.212 said, now with the bulk's separate requirement visible.",
    "THE_RECONCILIATION_WITH_M213_AND_IT_IS_A_4.5x_DISCREPANCY": "M.213 derived a brief of about 0.06/day. This "
        "says 0.0134. **BOTH ARE RIGHT ABOUT DIFFERENT OBJECTS AND NEITHER IS WITHDRAWN.** M.213 asked what the "
        "ANTIGEN-INDEPENDENT agents need to total in order to beat growth BY THEMSELVES, having found they sum "
        "to 0.0409 against growth 0.0903. This asks what ONE agent must add ON TOP OF a programme whose "
        "antigen-directed agents already reach E5 at 0.5985/day. The second is the question the row actually "
        "poses, and the first is the question of what happens if the antigen-directed agents fail -- which is "
        "E7's conjunction. M.203's shape a third time: two true figures about two different objects.",
    "SO_THE_ROW_IS_NOT_SHORT_OF_POTENCY_AND_NEVER_WAS": "0.0134/day is a SMALL rate -- a sixth of "
        "hydroxychloroquine's excluded 0.0852, and inside what any BH3-pathway agent with real activity would "
        "deliver. **The row does not turn on how hard a BCL-xL degrader kills. It turns on ONE BOOLEAN (is it a "
        "P-gp substrate) AND ONE ACCESS FIGURE (does it reach the intact compartment), and both are unmeasured "
        "for this compound.** That is a far sharper statement than 'find a stronger agent', and it is the form "
        "the standing instruction asks for: the closure reduced to an inequality in named parameters.",
    "WHAT_IS_NOT_CLAIMED": "That the row closes. The candidate has no catalogue entry, no measured transporter "
        "status, no access figure, no canine BCL-xL dependence, and its dependence evidence is ABSTRACT_ONLY "
        "from a human myeloid disease. The 0.0134 is a REQUIREMENT, not a contribution -- nothing has been shown "
        "to meet it. And the zero toxicity charge is a best case held deliberately: it makes the refusal "
        "direction safe and the closure direction worthless.",
}


def the_row_reduces_to_a_boolean_and_an_access_figure_and_two_numbers_were_withdrawn() -> bool:
    """Guard. Asserts the transporter evidence is recorded in BOTH directions with the compound's own status
    marked absent rather than negative; that both withdrawn figures are held with their causes; that the
    surviving figure is recorded as a requirement with its per-point verification and its reconciliation to
    M.213; and that the zero toxicity charge is labelled a best case. A later pass entering efflux_substrate
    False on this candidate, or quoting 0.032 as a kill threshold, is what this forbids."""
    w = THE_WARHEAD_IS_A_MEASURED_PGP_SUBSTRATE
    if "ACCUMULATED LESS DRUG" not in w["THREE_LEGS, which is why it is not a single-assay claim"]:
        return False
    if "Dogs" not in w["THE_SPECIES_NOTE_AND_IT_IS_UNUSUALLY_FAVOURABLE_PROVENANCE_HERE"]:
        return False
    if "OPPOSITE PREFERENCE" not in THE_CLASS_SAR_RUNS_THE_OTHER_WAY["what_it_says"]:
        return False
    if "98%" not in BUT_A_CLINICAL_PROTAC_ENGAGES_PGP_HARD["the_measurement"]:
        return False
    if "ABSENT result" not in THE_COMPOUNDS_OWN_STATUS_IS_ABSENT_NOT_NEGATIVE:
        return False
    if "UNMEASURED FOR THIS COMPOUND" not in THE_COMPOUNDS_OWN_STATUS_IS_ABSENT_NOT_NEGATIVE:
        return False
    a = WITHDRAWN_FIRST_A_CANDIDATE_IMMUNE_TO_THE_SWEEP
    if "FIXED LITERAL outside that scaling" not in a["WHY_IT_IS_MEANINGLESS"]:
        return False
    if "does not move between potency" not in a["THE_TELL_WAS_THE_INVARIANCE"]:
        return False
    b = WITHDRAWN_SECOND_A_SCHEDULE_ARTEFACT_WEARING_A_KILL_THRESHOLD
    k = "WHY_THE_SECOND_FIGURE_IS_WITHDRAWN_AND_IT_CONTRADICTED_A_SETTLED_FINDING"
    if "covers(E5)=False" not in b[k] or "schedule search" not in b[k]:
        return False
    g = b["THE_GENERAL_FORM, which is the third instance this session"]
    if "kill-versus-schedule" not in g or "what else changed" not in g:
        return False
    s = THE_SURVIVING_RESULT
    if "0.0134" not in s["the_measurement"] or "per point" not in s["the_measurement"]:
        return False
    if "BOTH ARE RIGHT ABOUT DIFFERENT OBJECTS" not in s["THE_RECONCILIATION_WITH_M213_AND_IT_IS_A_4.5x_DISCREPANCY"]:
        return False
    if "ONE BOOLEAN" not in s["SO_THE_ROW_IS_NOT_SHORT_OF_POTENCY_AND_NEVER_WAS"]:
        return False
    return "best case" in s["WHAT_IS_NOT_CLAIMED"]
