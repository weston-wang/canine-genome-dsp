"""M.233. THE SENSITISER'S FOLD HAS TO BE DELIVERED, AND THE FIRST REAL CANDIDATE BARELY ENTERS THE COMPARTMENT.

M.231 built the machinery that lets one agent scale another's rate and found a licensed candidate for it
(lenalidomide, M.232), leaving one number to pin: the fold. This section pins the fold, finds that the fold was
never the binding question, and moves the candidate to a different member of the same class.

ROW STATE: B CNS open at M.147, open now. Nothing here is scored and nothing is reported.
"""

# ---------------------------------------------------------------------------------------------------------
# 1. THE FOLD, FROM A RANDOMISED PLACEBO-CONTROLLED TRIAL IN WHICH BOTH ARMS GET THE ANTIBODY
# ---------------------------------------------------------------------------------------------------------
THE_FOLD = {
    "source": "AUGMENT, PMID 30897038, doi 10.1200/JCO.19.00010, J Clin Oncol 2019;37(14):1188-99. READ IN FULL "
              "via PMC7035866 (body and appendix).",
    "design": "Phase III, 358 patients, 97 centres, 15 countries, relapsed/refractory follicular (82%) or "
              "marginal-zone (18%) lymphoma. Lenalidomide 20 mg po d1-21 + rituximab vs PLACEBO + rituximab.",
    "why_this_shape_is_the_right_one_for_an_enhancement_factor": (
        "BOTH ARMS GET THE SAME RITUXIMAB ON THE SAME SCHEDULE AND THE COMPARATOR IS A PLACEBO, so the contrast "
        "isolates what adding the second agent does to the first. That is the definition of an enhancement "
        "factor, and it is why this trial is worth more here than any in-vitro ADCC fold: M.232 could not read "
        "one (no PMC record for either mechanism paper), and a dish figure would have been ABSTRACT_ONLY and "
        "cross-compartment anyway."),
    "medians_irc": (39.4, 14.1),          # months, independent radiology review
    "medians_investigator": (25.3, 14.3),  # the paper's own second reading of the same endpoint
    "hazard_ratios": {"irc": 0.46, "investigator": 0.51},
    "fold_ceiling_irc": 39.4 / 14.1,            # 2.794
    "fold_at_investigator_reading": 25.3 / 14.3,  # 1.769
    "WHICH_END_AND_WHY_BOTH_ARE_CARRIED": (
        "Rule 18(b). The paper NAMES the IRC-versus-investigator gap as a limitation of the study. 39.4 months is "
        "the more favourable reading of the same endpoint in the same patients, so quoting it alone would be "
        "reading a figure at its flattering end. The bracket 1.77-2.79 is carried and the low end is used wherever "
        "one value is needed."),
    "AND_IT_IS_A_CEILING_NOT_A_VALUE": (
        "RULE 21(c), AND THIS IS THE LOAD-BEARING QUALIFICATION. Lenalidomide has its OWN direct antilymphoma "
        "activity -- the paper's introduction states the mechanism (cereblon-dependent ubiquitination of Aiolos "
        "and Ikaros) -- so the arm difference contains direct kill PLUS any enhancement, and attributing all of it "
        "to enhancement double-counts. The ratio therefore BOUNDS the enhancement factor from above and is not "
        "equal to it. The decomposition exists and is unread: the same paper cites a previous study in which "
        "lenalidomide + rituximab beat LENALIDOMIDE ALONE (its ref 23), which is the arm that would split own-kill "
        "from enhancement. UNTIL THAT IS READ, 2.794 IS AN UPPER BOUND."),
    "counterweight_carried_with_it": (
        "The effect is NOT uniform across B-lineage histologies. In the marginal-zone subgroup (n=63) the "
        "unstratified hazard ratio is 1.00 (0.47-2.13) -- no benefit at all. The authors attribute this to sample "
        "size and baseline imbalance, which is fair, but a class effect that vanishes in one B-cell histology "
        "cannot be transferred to another B-cell disease as though it were uniform."),
    "depth": "FULL_TEXT for the trial. Rule 21(b): anything derived from it inherits FULL_TEXT from this input and "
             "the SHALLOWEST depth among its other inputs.",
    "grade": "OUTCOME-calibrated, from a randomised placebo-controlled comparison. Per rule 21's saving "
             "convention the compartment is written down here: MEASURED SYSTEMICALLY, at nodal and extranodal "
             "sites, in patients in whom CNS involvement was an EXPLICIT EXCLUSION CRITERION.",
}

# ---------------------------------------------------------------------------------------------------------
# 2. AND THE FOLD WAS NEVER THE BINDING QUESTION. THE ACCESS IS, AND IT IS MEASURED -- TWICE.
# ---------------------------------------------------------------------------------------------------------
THE_ACCESS_IS_MEASURED_IN_THE_COMPARTMENT_AT_ISSUE = {
    "rule_14_proxy": "For 'does the enhancer reach the sanctuary', the operational quantity is a measured "
                     "CSF-to-plasma ratio at a clinically given oral dose. It exists for this compound.",
    "human": {
        "value": (0.013, 0.024),
        "source": "Ogiya, Murayama, Yamazaki et al., Ann Hematol 2022;101(9):2013-19, PMID 35732975, "
                  "doi 10.1007/s00277-022-04893-w. Tokai University School of Medicine and Showa Pharmaceutical "
                  "University.",
        "state": "THREE patients with haematologic malignancies, JAPANESE cohort, ORAL 20 mg -- the same dose and "
                 "route AUGMENT used. Plasma and CSF by LC/MS at 1.5 h.",
        "mechanism_named_in_the_same_paper": (
            "Not a pharmacokinetic accident: influx permeability measured in a MONKEY blood-brain-barrier model "
            "and human placental cell systems was ONE ORDER OF MAGNITUDE LOWER than thalidomide, pomalidomide and "
            "a caffeine permeability control. The authors' own conclusion is that lenalidomide 'exerts its "
            "favorable immunomodulatory effects via SYSTEMIC exposures'."),
        "grade": "MEASURED", "depth": "ABSTRACT_ONLY",
    },
    "primate": {
        "value": 0.11,
        "source": "Muscal, Berg et al., Cancer Chemother Pharmacol 2012;69(4):943-7, PMID 22109830, PMC3685292, "
                  "doi 10.1007/s00280-011-1781-y. Texas Children's / Baylor.",
        "state": "THREE rhesus monkeys, oral 20 mg, CSF penetration as AUC(CSF)/AUC(plasma). DETECTED IN ONLY 2 OF "
                 "3 ANIMALS, 11% in each. Thalidomide in the same study: 42%.",
        "grade": "MEASURED", "depth": "ABSTRACT_ONLY",
    },
    "WHICH_ONE_GOVERNS": (
        "Rule 14 prefers a measurement in the compartment at issue over an inference into it, and prefers the "
        "agent's own numbers EVEN WHEN THEY ARE WORSE. Both of these are measurements in CSF; the human one is in "
        "the species whose dose and outcome the fold came from, and it is 4-8x LOWER than the primate one. THE "
        "HUMAN FIGURE IS THEREFORE THE ONE CARRIED, and it is the unfavourable of the two."),
}

# ---------------------------------------------------------------------------------------------------------
# 3. A DEFECT IN M.231, MINE, FOUND BY THE FIRST CANDIDATE THAT COULD EXPOSE IT
# ---------------------------------------------------------------------------------------------------------
THE_FOLD_WAS_BEING_DECLARED_RATHER_THAN_DELIVERED = {
    "what_M231_did": "`_effective_agents_for` multiplied every same-axis agent's potency by `enhancement_factor` "
                     "FLAT, with no access term anywhere in the enhancement path. The enhancer's own `access` "
                     "field was read for its own kill and ignored for its fold.",
    "why_no_control_in_M231_caught_it": (
        "All five of M.231's controls were built with the probe at access 1.0, because the question then was "
        "whether a fold could propagate at all. A mechanic tested only at full access cannot show that it ignores "
        "access. The defect needed a candidate whose access is MEASURED AND SMALL to become visible, which is the "
        "same shape as M.224's check-that-cannot-fail one level up."),
    "direction": "FLATTERING, and by a large factor: it granted a drug that reaches 1.3-2.4% of the compartment "
                 "the whole of a 2.8-fold enhancement inside it.",
    "the_repair": "The delivered fold is now `1 + (f - 1) * access`, interpolating between inert at access 0 and "
                  "the nominal fold at access 1.0, UNLESS the agent sets `enhancement_is_primed_systemically`. "
                  "Linear because no shape has been measured; a shape would have to be measured to be claimed.",
    "and_the_harm_side_is_DELIBERATELY_NOT_SYMMETRICAL": (
        "`_non_selective_enhancement_for` still reads the NOMINAL factor. This looks like the other half of the "
        "same bug and is the physics: a systemically dosed drug reaches marrow, liver and lung at full plasma "
        "concentration whatever its CSF ratio is. SO POOR COMPARTMENT ACCESS IS A PURE LIABILITY -- it cuts the "
        "benefit and leaves the cost untouched. Making the two symmetrical would hand a badly penetrating "
        "sensitiser a harm discount it has not earned. The note is in the docstring so it is not 'fixed' later."),
}

# ---------------------------------------------------------------------------------------------------------
# 4. THE CLASS CONSTANT WOULD HAVE FLIPPED THE SIGN. The histiocyte line's warning, instantiated.
# ---------------------------------------------------------------------------------------------------------
THE_CLASS_CONSTANT_FLATTERS_THIS_AGENT_AND_FLIPS_THE_MARGIN = {
    "the_warning": "The histiocyte line (2027-01-02) asked every line to grep any access, penetration or uptake "
                   "constant keyed by CLASS rather than by agent, and to check whether a verdict divides by it. "
                   "Their own crossover rests on one molecule's brain:plasma ratio standing in for ten.",
    "what_the_grep_found_here": "`core/lymphoma_catalogue.py:61` -- `SMALL_MOLECULE_ACCESS = {SYSTEMIC: 1.0, "
                               "CNS: 0.05}`, read at catalogue.py:144 and grounded.py:261, i.e. ONE figure for "
                               "every small molecule in the pool regardless of chemistry. M.178 already recorded "
                               "it as a class assumption for doxorubicin and bounded it rather than replacing it.",
    "and_here_it_is_load_bearing_in_the_unfavourable_direction": (
        "Lenalidomide entered as an ordinary small molecule would take CNS access 0.05. Its OWN measured human "
        "figure is 0.013-0.024, so THE CLASS CONSTANT IS 2-4x MORE GENEROUS THAN THE DRUG'S OWN MEASUREMENT. "
        "COMPUTED, and it does not merely shift a number: kill reaching E5 is 0.0950/day at the class constant "
        "against GROWTH 0.0903/day, and 0.0892/day at the drug's own low end. THE CLASS CONSTANT PUTS THE MARGIN "
        "ABOVE GROWTH AND THE MEASUREMENT PUTS IT BELOW. A verdict taken at the class figure would have the "
        "opposite sign to a verdict taken at the agent's."),
    "consequence_for_the_catalogue": "Any IMiD entered on this line carries its OWN access, never "
                                     "SMALL_MOLECULE_ACCESS. The class spans 1.3% to 42% across three compounds "
                                     "measured in one assay, so there is no defensible class value.",
}

# ---------------------------------------------------------------------------------------------------------
# 5. THE BIFURCATION, COMPUTED AT BOTH ENDS BY THE CODE THAT COMPUTES THE VERDICT
# ---------------------------------------------------------------------------------------------------------
THE_DECIDING_QUESTION_IS_NOT_THE_FOLD = {
    "the_two_states": (
        "CONCURRENT -- the enhancement needs the drug present where the killing happens, so it is throttled by "
        "CSF access. PRIMED -- the drug changes a trafficking effector cell's STATE in the blood (the mechanism "
        "papers report granzyme B and Fas-ligand upregulation, which are cell-state changes) and the state "
        "travels with the cell, so compartment access does not throttle it."),
    "it_is_the_project_instruction_s_own_shape_inverted": (
        "'A resistance or non-expression measurement on the parent state does not bound an induced state.' Here "
        "the mirror: A DRUG CONCENTRATION IN A COMPARTMENT DOES NOT BOUND THE STATE OF A CELL THAT WAS INDUCED "
        "ELSEWHERE AND THEN ENTERED IT. Which is why the CSF ratio, on its own, does not settle this."),
    "what_is_NOT_claimed": (
        "Neither state is established. The in-vitro ADCC work has drug present throughout the assay, so it cannot "
        "distinguish priming from a concurrent requirement; and the Ogiya authors' 'systemic exposures' conclusion "
        "is about lenalidomide's activity in systemic disease, not about an effector cell crossing into CSF."),
    # measured by lymphoma_grounded._effective_agents_for at the stored B CNS programme doses, transfer-prior
    # floor rate 0.119, E5 = the quiescent efflux-high lymphoid progenitor that binds this row.
    "kill_reaching_E5_per_day": {
        "baseline_no_enhancer":        0.0872,
        "concurrent_human_low_0.013":  0.0892,
        "concurrent_human_high_0.024": 0.0909,
        "concurrent_class_const_0.05": 0.0950,
        "concurrent_primate_0.11":     0.1044,
        "primed_systemically":         0.2436,
    },
    "growth_per_day": 0.0903,
    "THE_INEQUALITY": (
        "At the fold's own CEILING of 2.794, the concurrent reading gives a margin against growth of +0.0006/day "
        "and the primed reading gives +0.1533/day. A 0.7% margin is a tie, not a clearing, and the bar is clearing. "
        "SO THE ROW TURNS ENTIRELY ON WHICH STATE THE ENHANCEMENT IS IN, AND NOT AT ALL ON THE SIZE OF THE FOLD: "
        "even the ceiling cannot carry the concurrent reading, and a fold well below it still carries the primed "
        "one. M.232 recorded 'the fold is the whole question'. IT WAS NOT. That is withdrawn here, before it was "
        "reported anywhere."),
    "WHAT_THESE_FIGURES_ARE_AND_ARE_NOT": (
        "Rule 18(b). These are the KILL TERM reaching the binding lineage, at the stored programme's own doses and "
        "at the transfer-prior floor -- NOT a closure verdict, which comes from `evaluate_best_schedule` over the "
        "whole escape ledger and has not been run with this agent entered. They are not comparable to M.231's "
        "0.2033, which was measured at FULL dose on the same quantity."),
    "controls_that_could_have_failed_and_did_not": (
        "An enhancer with factor 1.0 leaves the kill at 0.0872 exactly; an enhancer at access 0.0 leaves it at "
        "0.0872 exactly, so the interpolation reaches inert rather than merely approaching it; an enhancer aimed "
        "at an axis no programme agent carries leaves it at 0.0872. And the four interpolated values were computed "
        "by passing the RAW fold and the real access to `_effective_agents_for`, then checked against the "
        "arithmetic done independently -- rule 18(c), the verdict path doing the division and not a scratch "
        "script."),
}

# ---------------------------------------------------------------------------------------------------------
# 6. SO THE CANDIDATE MOVES WITHIN THE CLASS, AND THE COMPARISON RULE 15 DEMANDS IS IN ONE OF THE SOURCES
# ---------------------------------------------------------------------------------------------------------
THE_CONCURRENT_CORNER_MAY_CLOSE_ON_A_DIFFERENT_IMID = {
    "why_this_is_the_move": "The project instruction: the only acceptable end point short of a verdict is a corner "
                            "no real combination closes. The concurrent corner is not that corner until the class "
                            "has been searched, and the class is not a guess here -- three of its members were "
                            "measured side by side in one assay.",
    "the_rule_15_comparison_is_MEASURED_rather_than_argued": (
        "Ogiya (PMID 35732975) reports lenalidomide, thalidomide and pomalidomide in the SAME monkey BBB model and "
        "the SAME human placental cell system, and names the structure: lenalidomide is thalidomide with one keto "
        "group removed and an amino group added. Lenalidomide's influx permeability is ONE ORDER OF MAGNITUDE "
        "LOWER than either of the other two. Muscal (PMID 22109830) measures thalidomide CSF penetration at 42% "
        "against lenalidomide's 11% in the same primates. THE RANK ORDER IS MEASURED, NOT INFERRED FROM STRUCTURE, "
        "which is what rule 15 asks for and rarely gets."),
    "and_the_class_has_an_OUTCOME_IN_THIS_COMPARTMENT_AND_THIS_DISEASE": {
        "source": "Tun, Johnston, DeAngelis, Grommes, Witzig et al., Blood 2018;132(21):2240-48, PMID 30262659, "
                  "PMC6265643, doi 10.1182/blood-2018-02-835496. Mayo / MSKCC / UVA.",
        "design": "Phase 1 dose escalation, 29 patients, 25 assessable, median 3 prior treatments, "
                  "RELAPSED/REFRACTORY PRIMARY CNS LYMPHOMA and primary VITREORETINAL lymphoma. Pomalidomide "
                  "3/5/7/10 mg po d1-21 + dexamethasone 40 mg weekly; MTD 5 mg.",
        "result": "ORR 48% (12/25), comprising 6 COMPLETE RESPONSES, 2 unconfirmed CR and 4 partial. MTD cohort "
                  "50% (8/16) with 5 CR. Median PFS 5.3 months overall, 9 months in responders.",
        "why_it_outranks_the_ratio": (
            "Rule 14: a measurement in the compartment at issue outranks any inference into it. COMPLETE RESPONSES "
            "IN LYMPHOMA BEHIND AN INTACT BLOOD-BRAIN AND BLOOD-RETINA BARRIER are an outcome measured in this "
            "row's own compartment and this row's own disease. Whatever the plasma ratio says, an IMiD does "
            "something there."),
        "harm_as_reported": "Grade 3/4 haematologic: neutropenia 21%, anaemia 8%, thrombocytopenia 8%. Grade 3/4 "
                            "non-haematologic: lung infection 12%, respiratory failure 8%, fatigue 8%, sepsis 4%, "
                            "syncope 4%, dyspnoea 4%, hypoxia 4%, rash 4%.",
        "THE_CONFOUND_NAMED_BEFORE_USE": (
            "RULE 21(c). This is POMALIDOMIDE PLUS DEXAMETHASONE, and corticosteroids are independently active in "
            "CNS lymphoma -- a steroid alone produces radiographic responses in this disease. So the 48% contains "
            "dexamethasone and may not be attributed to the IMiD. It is M.206's confound with the roles reversed: "
            "there pomalidomide was the contaminant in a marizomib arm, here dexamethasone is the contaminant in a "
            "pomalidomide arm. And this line ALREADY gives prednisolone, so a steroid contribution would be "
            "double-counted twice over."),
        "AND_IT_IS_A_KILL_FIGURE_NOT_AN_ENHANCEMENT_FIGURE": (
            "Rule 15's last requirement, kept: pomalidomide here is given essentially as a single agent, so what "
            "this trial measures is its OWN antilymphoma activity in the compartment -- a different quantity from "
            "the ADCC enhancement factor AUGMENT bounds. The two must not be multiplied together and must not be "
            "substituted for one another. A candidate built on this agent has TWO separable contributions and owes "
            "a separate derivation for each."),
        "depth": "ABSTRACT_ONLY. PMC serves the body and it is UNREAD. Nothing from it is scored.",
    },
    "what_this_does_NOT_do": (
        "It does not close the concurrent corner. Pomalidomide's own CSF ratio is not quoted in either source as a "
        "number -- only as 'one order of magnitude higher than lenalidomide's', which bounds it from below at "
        "roughly 13-24% and is a BOUND, not a value. And the outcome above is confounded and unread."),
}

WHAT_IS_OWED_NEXT = (
    "1. READ PMC6265643 IN FULL -- it is the in-compartment outcome the concurrent corner turns on, and the "
    "dexamethasone confound can only be sized from the body. 2. READ AUGMENT's ref 23 (lenalidomide + rituximab "
    "vs LENALIDOMIDE ALONE) to split own-kill from enhancement; until then 2.794 is an upper bound. 3. Find "
    "pomalidomide's own measured CSF ratio rather than a bound relative to lenalidomide's. 4. Sweep the "
    "corrections for all four new sources (rule 20(f)) -- NOT DONE HERE, so every figure in this module is SWEPT "
    "AT ZERO. 5. Enter nothing in the catalogue until 1-4 are done; the budget gate is priceable since M.227 but "
    "has NOT been run on either IMiD."
)


def the_fold_has_to_be_delivered_and_the_access_is_what_binds() -> bool:
    """Guard on WHY this holds, not on what it equals.

    Four things must stay true or the section is wrong: the human CSF figure must still be the carried one and
    still be below the class constant; the M.231 defect must still be recorded as flattering; the bifurcation must
    still be the thing that decides the row rather than the fold; and the fold must still be labelled a ceiling.
    """
    hum = THE_ACCESS_IS_MEASURED_IN_THE_COMPARTMENT_AT_ISSUE["human"]
    if hum["value"][1] >= 0.05:                      # the class constant must still be the generous one
        return False
    if hum["depth"] != "ABSTRACT_ONLY" or hum["grade"] != "MEASURED":
        return False
    if "FLATTERING" not in THE_FOLD_WAS_BEING_DECLARED_RATHER_THAN_DELIVERED["direction"].upper():
        return False
    # NB: assert on the VALUE, not the key. The word "CEILING" is in this entry's KEY and the value says
    # "UPPER BOUND"; asserting the former passed nothing and is the third time this line has made that slip.
    if "UPPER BOUND" not in THE_FOLD["AND_IT_IS_A_CEILING_NOT_A_VALUE"].upper():
        return False
    k = THE_DECIDING_QUESTION_IS_NOT_THE_FOLD["kill_reaching_E5_per_day"]
    g = THE_DECIDING_QUESTION_IS_NOT_THE_FOLD["growth_per_day"]
    # the whole point: the concurrent reading does not beat growth by a usable margin and the primed one does
    if not (k["concurrent_human_high_0.024"] - g < 0.005 < k["primed_systemically"] - g):
        return False
    # and the class constant must sit on the other side of growth from the drug's own measurement
    if not (k["concurrent_human_low_0.013"] < g < k["concurrent_class_const_0.05"]):
        return False
    return "IT WAS NOT" in THE_DECIDING_QUESTION_IS_NOT_THE_FOLD["THE_INEQUALITY"]
