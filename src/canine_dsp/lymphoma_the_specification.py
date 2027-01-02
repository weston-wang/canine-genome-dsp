"""M.202. THE OPEN ROW AS A SPECIFICATION A CATALOGUE CAN BE FILTERED AGAINST, rather than as a search.

Form borrowed from the spleen line via the coordinator. Everything below is computed from the store.
NOTHING SCORED. B CNS row open at M.147, open now.
"""

#: FIRST, A CORRECTION TO MY OWN M.189 AXIS CENSUS, found building this.
M189_MISSED_AN_AXIS = {
    "what_M189_said": "'B CNS loads only four axes -- MARROW 1.200, CNS_LOCAL 0.700, GI 0.550, IMMUNE_MEDIATED "
                      "0.350 -- and eleven carry zero, RENAL among them.'",
    "THE_CORRECTION": "FIVE axes are loaded, not four. Hydroxychloroquine carries extra_loads = "
                      "((Organ.OCULAR, 0.3),), so OCULAR 0.300 is loaded and TEN axes carry zero, not eleven. "
                      "M.189 read `axis` and `secondary_axis` and did not read `extra_loads`.",
    "direction": "UNFAVOURABLE -- one fewer free axis than I reported. Applied at once. My first attempt at this "
                 "census made the same omission and was caught before it reached the specification, which is "
                 "the only reason the figure below is right.",
    "the_general_point": "A TOXICITY PROFILE HERE CARRIES HARM IN THREE FIELDS, NOT ONE (axis, secondary_axis, "
                         "extra_loads), and extra_loads is a TUPLE OF PAIRS rather than a mapping, so code "
                         "written for a dict fails loudly but code written for one field fails silently.",
}

#: THE BRIEF. Computed, not recalled.
THE_SPECIFICATION = {
    "what_is_needed": {
        "requirement_at_the_stored_programme_with_the_closer": 0.14659,
        "transfer_prior_floor": 0.11900,
        "SHORTFALL_PER_DAY": 0.02759,
        "site": "disease behind an INTACT blood-brain barrier (not a resection bed, not enhancing tissue)",
        "what_it_must_do": "CLEAR -- every escape lineage below one cell inside every agent's own window. Not "
                           "out-pace growth, not hold, not delay.",
    },
    "FILTER_ON_THE_AXIS_FIRST_because_that_is_the_cheapest_discriminator": {
        "axes_loaded_and_therefore_barred": {"MARROW": 1.200, "CNS_LOCAL": 0.700, "GI": 0.550,
                                             "IMMUNE_MEDIATED": 0.350, "OCULAR": 0.300},
        "THE_TEN_FREE_AXES": ("HEPATIC", "CARDIAC", "RENAL", "PULMONARY", "BLADDER", "PERIPHERAL_NERVE",
                              "STEROID_CLASS", "SKIN", "ENDOCRINE", "PROCEDURAL"),
        "note": "Axes combine freely, so a fresh axis is why the metabolic candidate survived M.181 at all. "
                "PROCEDURAL is free but is NOT free of cost -- M.196 found the vaccine's node excision uncharged "
                "there, and the mortality gate reads procedures.",
    },
    "THEN_THESE_FIVE_PROPERTIES": (
        "NOT DIVISION-GATED. The two escapes with requires_division=False -- the quiescent efflux-high lymphoid "
        "progenitor and the non-dividing drug-tolerant persister -- are the two that decide this row, and are why "
        "hydroxychloroquine is its closer.",
        "NOT MARKER-DIRECTED AT A LINEAGE ANTIGEN. Easy coverage and bad selectivity are one fact read twice: a "
        "diagnostic marker sits on most cells of its lineage, so harm rises exactly in step with benefit. This "
        "is what refused the alpha emitter (M.189) and it is a property of picking a target off a diagnostic "
        "panel, not of any one construct.",
        "REACHES THE INTACT-BARRIER COMPARTMENT BY A ROUTE THAT IS NOT TIGHT-JUNCTION OPENING. For a cell that "
        "is the wrong door outright (M.201). For a small molecule the admissible evidence is rule 14's proxy -- a "
        "measured concentration in gadolinium-NON-ENHANCING tumour or in resected tissue -- never a rodent Kp.",
        "KILL CARRIES NO EXPONENT, or its concentration-effect shape is MEASURED. M.160/M.164: an unsourced Hill "
        "exponent is where this row's openness currently lives, and a second agent failing for an UNRELATED "
        "reason is worth more than a better figure for the first.",
        "ITS HARM RATE IS DERIVED AT THE DOSE GIVEN, not swept flat. A flat prior is generous, not neutral.",
    ),
    "ITS_RATE_MAY_BE_BELOW_GROWTH_AND_THIS_IS_A_SCOPE_CORRECTION": (
        "The coordinator relayed, from the spleen line, that 'a rate below the tumour's growth rate is not a "
        "slow kill, it is growth, so it removes nothing at any value'. THAT IS TRUE OF AN AGENT EXPECTED TO "
        "CLEAR ALONE AND FALSE OF A MEMBER OF A COMBINATION HERE. This line scores the programme as a sum of "
        "potency x access x duty against growth 0.09030/day, so a 0.0276/day agent -- which is exactly the size "
        "needed -- is below growth and still closes the gap. IMPORTING THAT REFUSAL WOULD EXCLUDE PRECISELY THE "
        "AGENT THIS ROW REQUIRES. The honest qualification is M.43's: closure on this line DEPENDS on partial "
        "additivity (the programme must be worth ~1.4-1.5x its strongest member), so the addition is real but "
        "not free, and an agent is credited through the evaluator rather than by arithmetic on its own rate. "
        "M.165's lesson again -- a result quoted one line over without its scope becomes an unsound "
        "reassurance."),
    "the_other_relayed_refusal_has_nothing_to_act_on_here": (
        "An oxygen-dependent radiation booster cannot be credited against sensitivity figures from a fully "
        "oxygenated dish, because that counts the same oxygen twice (rule 21(c)'s shape). CHECKED: radiation is "
        "already refused on this row in all three forms on CNS_LOCAL (M.157), and this line holds no "
        "oxygen-dependent agent, so there is nothing to double-count. Said rather than assumed."),
}

#: WHAT THE SPECIFICATION IMMEDIATELY DISQUALIFIES, so the next pass does not re-test them.
ALREADY_FILTERED_OUT_BY_THIS_BRIEF = {
    "asparaginase / the metabolic candidate": "Loads IMMUNE_MEDIATED (barred) and PANCREATIC (an axis that does "
                                              "not exist). M.191 computed it out independently; the axis filter "
                                              "reaches the same answer in one step, which is the point of "
                                              "writing the brief.",
    "both catalogue vaccines": "APAVAC loads IMMUNE_MEDIATED; Tel-eVax loads it and breaks the budget (M.195). "
                               "And the access they would need is unreachable (M.198, M.201).",
    "IL-12 or another recruiting cytokine": "IMMUNE_MEDIATED -- barred. Named at M.200 as the next thing to "
                                            "price; the brief says it does not survive the first filter.",
    "focused ultrasound and osmotic disruption": "Wrong door for a cell (M.201); for a small molecule they are a "
                                                 "delivery route and not a kill.",
    "alpha emitters on CD19/CD20": "Marker-directed at a lineage antigen (M.189).",
    "radiation in all three forms": "CNS_LOCAL (M.157).",
}


def the_specification_is_computed_and_the_below_growth_scope_correction_stands() -> bool:
    """Guard: the axis list must stay at ten (M.189's eleven was wrong), the shortfall must equal the stored
    arithmetic, and the below-growth refusal must stay scoped OUT rather than imported. A later pass excluding a
    sub-growth agent on this row is what this forbids -- it would exclude the only size of agent that fits."""
    w = THE_SPECIFICATION["what_is_needed"]
    if abs((w["requirement_at_the_stored_programme_with_the_closer"] - w["transfer_prior_floor"])
           - w["SHORTFALL_PER_DAY"]) > 1e-5:
        return False
    f = THE_SPECIFICATION["FILTER_ON_THE_AXIS_FIRST_because_that_is_the_cheapest_discriminator"]
    if len(f["THE_TEN_FREE_AXES"]) != 10 or len(f["axes_loaded_and_therefore_barred"]) != 5:
        return False
    if "eleven" not in M189_MISSED_AN_AXIS["THE_CORRECTION"] and "TEN axes" not in M189_MISSED_AN_AXIS["THE_CORRECTION"]:
        return False
    s = THE_SPECIFICATION["ITS_RATE_MAY_BE_BELOW_GROWTH_AND_THIS_IS_A_SCOPE_CORRECTION"]
    if "FALSE OF A MEMBER OF A COMBINATION" not in s or "partial additivity" not in s:
        return False
    return "nothing to double-count" in THE_SPECIFICATION["the_other_relayed_refusal_has_nothing_to_act_on_here"]
