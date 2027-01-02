"""M.209. FOUR CHECKS FROM THE SPLEEN LINE VIA THE COORDINATOR. One real defect, one refuted, one negligible, and
one that is the most load-bearing finding on this line: THE AXIS THAT REFUSES EVERY CANDIDATE IS 86% ASSUMED.

Row open at M.147, open now. NOTHING SCORED.
"""

#: (1) A RATE DERIVED AS A FRACTION OF GROWTH AND THEN COMPARED TO GROWTH. REAL DEFECT, AND CONSERVATIVE.
GROWTH_DERIVED_RATES_ARE_FROZEN_AGAINST_THE_GROWTH_SWEEP = {
    "the_shape_exists_here": "core/lymphoma_universe.outcome_kill(ttp_ratio, growth=GROWTH_PER_DAY) returns "
        "growth * (1 - 1/ratio). All three vaccine rates on this line are therefore fractions of growth: "
        "outcome_kill(2.55) = 0.054888 = growth x 0.6078, and that IS the stored APAVAC potency.",
    "THE_DEFECT_IS_NOT_THE_ONE_THEY_FOUND": "Theirs was an IDENTITY -- a figure built as a multiple of growth then "
        "divided by growth, so '0.49 of growth' was arithmetic rather than a finding. MINE IS NOT AN IDENTITY: a "
        "2.55-fold prolongation of time to progression genuinely implies a kill of g(1 - 1/2.55) if the agent acts "
        "only on regrowing cells, which is a derivation with content. THE TRANSFERABLE HALF STILL BITES, in a "
        "different place.",
    "WHAT_ACTUALLY_BREAKS": "growth_sensitivity (standard_audit.py:2056-2078) mutates G.GROWTH_PER_DAY, but "
        "outcome_kill's `growth` is a DEFAULT ARGUMENT bound at import time to the CATALOGUE's GROWTH_PER_DAY, "
        "and the agent potencies are built at import. MEASURED: setting G.GROWTH_PER_DAY = 0.15 and re-reading "
        "the agent leaves APAVAC's potency at 0.054888, unchanged. SO THE GROWTH SWEEP DOES NOT RE-DERIVE "
        "GROWTH-DERIVED POTENCIES; three vaccine rates sit frozen at the import-time growth while the bar moves.",
    "DIRECTION_ACROSS_THE_WHOLE_SWEPT_RANGE": "The sweep runs 0.0903 / 0.12 / 0.15 / 0.204, every point AT OR "
        "ABOVE the base. A frozen-low vaccine rate UNDERSTATES the vaccine at raised growth, so every swept point "
        "errs against closing. CONSERVATIVE ACROSS THE ENTIRE RANGE, which makes it a proof over the range rather "
        "than a reading at a point, and it cannot have flattered M.29's closure of the failing end.",
    "THE_PART_NO_SWEEP_CAN_TEST": "The RATIO of a growth-derived rate to growth is invariant to growth by "
        "construction. So a growth sweep can never test those agents' relative contribution, whatever it returns. "
        "That is the residue of their point that survives here.",
}

#: (2) AGREEING NUMERALS BETWEEN SUCH FIGURES. CHECKED; THE COINCIDENCE IS REAL AND IS NOT CORROBORATION.
THE_0_60_COINCIDENCE = (
    "The coordinator flagged a two-different-0.600s coincidence. Located: outcome_kill(2.55) = growth x 0.6078, "
    "and M.177's selinexor brain:plasma 0.60-0.72 across three species. THESE ARE UNRELATED QUANTITIES -- a "
    "time-to-progression-derived fraction of a growth rate, and a tissue:plasma partition ratio. Neither "
    "corroborates the other and neither is evidence about the other. They are ALSO NOT the same-denominator "
    "artefact their line found, because only one of the two is growth-derived. Recorded so that a later pass "
    "reading both in one sitting does not treat the agreement as convergence."
)

#: (3) THE CHECK THAT MATTERS MOST. A FLAT PRIOR ON AN UNMEASURED HARM IS GENEROUS -- AND HERE IT IS LOAD-BEARING.
THE_AXIS_THAT_REFUSES_EVERYTHING_IS_86_PERCENT_ASSUMED = {
    "what_charges_CNS_LOCAL_on_the_open_row": {
        "continuous intrathecal cytarabine (pump) [buildable]": 0.60,
        "anti-CD20 monoclonal antibody, intraventricular/intrathecal [buildable route]": 0.10,
        "total": 0.70,
    },
    "THE_PROVENANCE_OF_THE_0_60": "Its own source field reads: 'ASSUMED budget; canine chronic intrathecal "
        "cytarabine toxicity NOT FOUND.' measured_in_dogs = False. The 0.10 reads 'HUMAN ... Dogs: NOT FOUND.'",
    "THE_CONSEQUENCE_AND_IT_IS_LARGE": "0.60 of 0.70 is 86% OF THE AXIS. That axis -- CNS_LOCAL, which M.157 "
        "measured 97% spent at the conservative quantile -- IS WHAT REFUSED EVERY CANDIDATE THIS SESSION: "
        "marizomib (M.207, load 0.40 on top of it), radiation in all three forms (M.157), and it is half the "
        "reason the catalogue's conditions are disjoint (M.205). SO THE CONSTRAINT THAT CLOSES OFF THE SEARCH IS "
        "ITSELF AN UNSOURCED LITERAL, and under rule 11 a number with no basis at all is one of only two things "
        "genuinely open.",
    "DIRECTION_IS_UNKNOWN_AND_THAT_IS_THE_HONEST_STATEMENT": "If the true charge is LOWER, the axis has room and "
        "every refusal this stretch must be re-scored -- favourable to closing. If HIGHER, it refuses harder. "
        "Their line's instantiation cuts the UNFAVOURABLE way (a flat 0-0.5 prior, mean 0.25, against a measured "
        "Beta(16,7), mean 0.696 -- above the prior's whole support), so the expectation is NOT that this is "
        "generous to the drug. No direction is claimed.",
    "WHAT_THE_INSTRUCTION_REQUIRES": "'An unmeasured side-effect rate is never swept flat -- a flat prior is "
        "generous, not neutral. Derive the rate at a reduced dose from the measured rate at full dose, and where "
        "no anchor exists in any species use the drug class at its maximum tolerated dose, labelled in code as a "
        "class assumption rather than a measurement.' An anchor DOES exist and the record already holds it: "
        "PMID 25041580, 112 dogs given BOLUS intrathecal cytarabine with methotrexate, ONE seizure. The entry's "
        "gap is CHRONIC exposure, so the derivation owed is bolus-to-continuous, not an absence of data.",
    "A_CENSUS_RATHER_THAN_ONE_ENTRY": "24 of the line's toxicity profiles carry absent or assumed harm "
        "provenance. The two on this row's CNS_LOCAL are the load-bearing ones; the others are recorded for the "
        "same treatment and are NOT claimed to be repaired.",
}

#: (4) AN ORGAN WITH NO METER TRIVIALLY HAS ROOM. CHECKED AND LARGELY REFUTED HERE.
EVERY_NAMED_INJURY_OF_THE_INTRAVENTRICULAR_PRODUCTS_IS_METERED = {
    "the_worry": "Their ledger had nine chargeable organs and no nervous-system axis while a requirement credited "
                 "skin and nerve with headroom. Mine meters the brain, but does every axis an intraventricular "
                 "product can injure have a meter at all?",
    "REFUTED_FOR_THE_CELL_PRODUCTS": "Both intraventricular CAR-T entries name 'cytokine release' in their "
        "dose_limiting_event AND carry secondary_axis = IMMUNE_MEDIATED at 0.30. The named injury IS metered. My "
        "own M.202 census reads secondary_axis, so this is consistent rather than newly discovered.",
    "ONE_UNCHARGED_HAZARD, NEGLIGIBLE AND RECORDED": "The intraventricular antibody's text names 'reservoir "
        "infection ~0.2% per device-year', a device hazard, and PROCEDURAL carries zero on this row. Load would "
        "be about 0.006 -- M.196's uncharged-procedure shape again, direction unfavourable, magnitude negligible. "
        "Recorded rather than banked as clean.",
    "A_SAFETY_PROPERTY_CONFIRMED_IN_PASSING": "profile_for RAISED on 'anti-CD20 monoclonal antibody, "
        "intraventricular/intrathecal' as AMBIGUOUS between two entries rather than falling through to a default. "
        "That is the no-fall-open rule working, M.188 re-confirmed on a different name.",
}

#: Their fourth item, a practical one, accepted without needing a check.
ACCEPTED_PRACTICE = ("`git checkout --` after planting a fault rewinds to HEAD and deletes uncommitted work in the "
                     "same file. Commit first, then plant, then restore. Adopted; no planted fault on this branch "
                     "was restored that way, and the earlier stale-plant grep came back clean.")


def the_growth_freeze_is_conservative_and_the_spent_axis_is_mostly_assumed() -> bool:
    """Guard. Asserts the growth-freeze keeps its CONSERVATIVE direction statement, that the 0.60 ASSUMED charge
    stays recorded as 86% of the refusing axis with NO direction claimed, and that the metered-injury check stays
    recorded as refuted rather than as a catch. A later pass treating the CNS_LOCAL ceiling as a measured
    constraint, or claiming the assumed charge is generous, is what this forbids."""
    g = GROWTH_DERIVED_RATES_ARE_FROZEN_AGAINST_THE_GROWTH_SWEEP
    if "unchanged" not in g["WHAT_ACTUALLY_BREAKS"]:
        return False
    if "CONSERVATIVE ACROSS THE ENTIRE RANGE" not in g["DIRECTION_ACROSS_THE_WHOLE_SWEPT_RANGE"]:
        return False
    if "NOT AN IDENTITY" not in g["THE_DEFECT_IS_NOT_THE_ONE_THEY_FOUND"]:
        return False
    a = THE_AXIS_THAT_REFUSES_EVERYTHING_IS_86_PERCENT_ASSUMED
    w = a["what_charges_CNS_LOCAL_on_the_open_row"]
    if abs(w["continuous intrathecal cytarabine (pump) [buildable]"] / w["total"] - 0.857) > 0.01:
        return False
    if "No direction is claimed" not in a["DIRECTION_IS_UNKNOWN_AND_THAT_IS_THE_HONEST_STATEMENT"]:
        return False
    if "25041580" not in a["WHAT_THE_INSTRUCTION_REQUIRES"]:
        return False
    e = EVERY_NAMED_INJURY_OF_THE_INTRAVENTRICULAR_PRODUCTS_IS_METERED
    if "IS metered" not in e["REFUTED_FOR_THE_CELL_PRODUCTS"]:
        return False
    return "not corroborates" in THE_0_60_COINCIDENCE.replace("Neither corroborates", "not corroborates")
