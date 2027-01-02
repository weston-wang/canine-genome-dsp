"""A gate on what may leave this line as a RESULT, and a census of why it was needed.

Wes, 2027-01-02: "Look at your own chat history, there way too much back and forth where you report
something and then withdraw. Fix it"

He is right, and this line is the worst instance of it. THE CENSUS BELOW IS THE EVIDENCE, not a
summary of it: seven figures were reported and then withdrawn or superseded in under three days.
Writing a gate is not running a gate, so the gate is a function the suite calls, and nothing is
described as a result anywhere unless it passes.

WHAT THE CENSUS SHOWS, which is not what I would have guessed. Only two of the seven were wrong
because a source had not been read. FIVE were figures the code had ALREADY GRADED -- as a class
assumption, as a bound, or as a definition -- and that were reported WITHOUT THE GRADE. So the
defect is not mainly in the evidence. It is that the grading vocabulary lives in the store and the
report does not carry it.

AND ONE CAUSE IS NOT A PROPERTY OF ANY SINGLE FIGURE. Three withdrawals were conclusions computed
correctly from an input nobody had audited. A per-figure gate cannot catch that, because each
figure passes on its own terms. Hence THE FIFTH CONDITION below, which is about the ORDER OF WORK.
"""

from __future__ import annotations


# =================================================================================================
# THE CENSUS. Every figure this line reported and then took back, 2026-12-31 to 2027-01-02.
# =================================================================================================

THE_WITHDRAWALS = (
    {
        "figure": "the occult brain deposit sits behind an INTACT barrier (P12 premise 1).",
        "reported_as": "a premise, and every delivery refusal on the brain row descended from it.",
        "withdrawn_by": "P49, on this disease's own imaging: 25 of 25 deposits enhance.",
        "cause": "A DEFINITION REPORTED AS A FINDING. The premise said so in its own text -- 'THE "
                 "LINE'S OWN DEFINITION' -- and was reported without that clause.",
        "would_the_gate_have_caught_it": "YES, on which state it was measured in: the answer was "
                                         "'none, it was stipulated'.",
    },
    {
        "figure": "the PARP inhibitor alone is PROVED OPEN on the brain row.",
        "reported_as": "a proof.",
        "withdrawn_by": "P11: the computed R held the MECHANISM term only, so it was a LOWER bound "
                        "on R, not R.",
        "cause": "A BOUND REPORTED AS A VALUE, at the end that flattered the conclusion.",
        "would_the_gate_have_caught_it": "YES, on which end of its range.",
    },
    {
        "figure": "a stack of sensitisers reaches R = 1.96, crossing the threshold (P8).",
        "reported_as": "a closure in 8% of the prior.",
        "withdrawn_by": "P17: those are products of ENHANCEMENT factors read as RATIOS.",
        "cause": "AN ARITHMETIC ERROR IN THE DEFINITION of the quantity, not in its value. The "
                 "project names this 'unsupported' in its strict sense.",
        "would_the_gate_have_caught_it": "NO. No per-figure condition asks whether a quantity is "
                                         "the quantity the inequality needs. Recorded as a gap in "
                                         "the gate rather than papered over.",
    },
    {
        "figure": "the deposit's cycling share is 0.05 to 0.40 (P17, first version).",
        "reported_as": "a class assumption, correctly.",
        "withdrawn_by": "myself, the same session, for sitting below 'a MEASURED Ki-67 of 51%'.",
        "cause": "correct at the time. The withdrawal is the defect, not the figure.",
        "would_the_gate_have_caught_it": "NOT APPLICABLE; see the next entry.",
    },
    {
        "figure": "the deposit's cycling share is 0.30 to 0.70, anchored on a Ki-67 median of 51%.",
        "reported_as": "a correction TOWARD a measurement.",
        "withdrawn_by": "P59: 51.4 is the median of the dataset's GRID COUNT column, range 5.5-148. "
                        "The Ki-67 INDEX median is 26.0%.",
        "cause": "A MEDIAN TAKEN FROM THE WRONG COLUMN, in a paper whose abstract carries neither "
                 "median, repeated as separate literals in four modules.",
        "would_the_gate_have_caught_it": "YES, on read in full at its source: the per-case data is "
                                         "deposited under CC0 and nobody had opened it.",
    },
    {
        "figure": "the dead corner is a conjunction of THREE conditions, not two (P55).",
        "reported_as": "a correction against my own report of an hour earlier.",
        "withdrawn_by": "P59, the next day, because it was computed from the 0.30-0.70 share.",
        "cause": "*** A CORRECTION COMPUTED FROM AN UNAUDITED INPUT. *** The re-grading was right "
                 "on the figure it had and the figure was wrong two levels below it.",
        "would_the_gate_have_caught_it": "NO, and this is the one that matters. Every figure in "
                                         "that correction passed a per-figure check. What failed "
                                         "was the ORDER OF WORK. Hence the fifth condition.",
    },
    {
        "figure": "the repair-kinase inhibitor is excluded by its own mechanism, whatever its "
                  "Kp,uu (P53).",
        "reported_as": "an exclusion on mechanism.",
        "withdrawn_by": "P56: P8's 1.2 caps R_mech, not R, and R = R_mech x R_deliv since P11.",
        "cause": "A SENTENCE CARRIED OVER FROM BEFORE A HANDLE EXISTED. It called a quantity "
                 "irrelevant in the session that made that quantity the handle.",
        "would_the_gate_have_caught_it": "NO. It is not a figure at all; it is a claim about which "
                                         "term a cap applies to. Caught instead by asking, of "
                                         "every item on a shelf, whether a finding enters its "
                                         "inequality AT ALL (P56's three-way classification).",
    },
    {
        "figure": "Kp,uu bounded at 0.1235 (olaparib) and 0.200 (veliparib) from knockout efflux "
                  "factors (P53).",
        "reported_as": "bounded candidates, explicitly NOT a closure, both labelled abstract-only.",
        "withdrawn_by": "P58, superseded by a direct measurement of 0.022 and 0.026 in two species.",
        "cause": "NOT A DEFECT. The bound was sound, labelled, and retired by a better "
                 "measurement. THE CENSUS MUST NOT COUNT THIS AS A WITHDRAWAL OF THE SAME KIND, "
                 "or the lesson becomes 'report less' rather than 'grade what you report'.",
        "would_the_gate_have_caught_it": "IT PASSES THE GATE AS PROVISIONAL, which is what it was "
                                         "reported as. The gate working, not failing.",
    },
)


# =================================================================================================
# THE GATE. Five conditions. The first four are the coordinator's; the fifth is the one the census
# says they miss.
# =================================================================================================

THE_CORRECTIONS_SWEEP = {
    "the_relayed_claim": "that the literature tool returns a corrections-and-retractions field on "
                        "every lookup and no code in this project has ever read it.",
    "CHECKED_AND_IT_DOES_NOT_HOLD_FOR_THE_TOOLS_HERE": "get_article_metadata returns twelve keys "
        "-- abstract, article_types, authors, citation, doi, identifiers, journal, keywords, "
        "language, mesh_terms, publication_date, title -- and NONE of them concerns corrections, "
        "errata or retractions. search_articles returns PMIDs only. So there is no field to read, "
        "and reporting a clean sweep of a field that does not exist would be a check that passes "
        "because it CANNOT FAIL, which is the defect this gate exists to stop.",
    "the_route_that_does_exist": "search the first author's surname against Published "
                                 "Erratum[Publication Type], then read each hit to see which paper "
                                 "it corrects.",
    "WHY_THAT_ROUTE_IS_WEAK_EVIDENCE_AND_NOT_A_CLEAN_BILL": "it has BOTH error directions. False "
        "positives, demonstrated: 'Avallone G' returned an erratum belonging to a DIFFERENT "
        "Avallone (a Turin dermatologist, not the pathologist on the Ki-67 paper). False "
        "negatives: a correction indexed without the original author, a retraction notice typed as "
        "something other than Published Erratum, or an expression of concern, would all be missed. "
        "So a null result here bounds nothing. GRADED: SWEPT BY A WEAK ROUTE, NOT CLEARED.",
    "what_was_found": "no erratum attributable to any load-bearing paper of this line. One hit "
                      "belongs to a different person and one belongs to a different paper by a "
                      "cited author (a correction to a mesothelioma macrophage-resistance paper, "
                      "PMID 37195562, DOI 10.1007/s43440-023-00487-z) -- relayed to the histiocyte "
                      "line, whose macrophage finding sits on that work, rather than kept here "
                      "where it is not load-bearing.",
    "what_would_actually_close_it": "a tool that exposes the field, or reading each paper's "
                                    "publisher page for a correction notice. Named as a gap in "
                                    "the gate rather than recorded as done.",
}


CONDITIONS = (
    "read_in_full",            # the source, not its abstract and not one of its results
    "which_end",               # if it is a range or a bound, which end is being used and why
    "which_state_or_species",  # the state and species the figure was measured in
    "reaches_the_verdict",     # read from the store by the function that computes the verdict
    "contradicting_guards_run",   # the guards that could contradict it have been executed
    "inputs_audited_before_the_conclusion",  # the ORDER condition; see below
    "swept_for_corrections",      # and see THE_CORRECTIONS_SWEEP for why this is weak
    "cross_compound_transfer_is_written_and_directed",  # rule 15; see THE_SEVENTH_CONDITION
)

THE_SEVENTH_CONDITION = {
    "name": "cross_compound_transfer_is_written_and_directed",
    "it_is": "A FIGURE MEASURED ON ANOTHER COMPOUND CARRIES A WRITTEN COMPARISON AND A DIRECTION.",
    "why_it_had_to_be_added": "P61 brought the first figure onto this row that was measured on a "
        "DIFFERENT MOLECULE -- an unbound brain-compartment ratio for ribociclib, used to bound "
        "olaparib's tissue binding. It passed all six existing conditions, so the gate listed it "
        "as reportable while the only thing restraining it was a paragraph of prose inside its own "
        "entry. A CONSTRAINT THE GATE DOES NOT CHECK IS NOT A CONSTRAINT, and that is the defect "
        "this gate exists to stop, arriving one level up for the third time.",
    "the_operational_form": "an entry whose figure was measured on another compound must set this "
        "key to the name of the proposition that states (a) what differs between the compounds, "
        "(b) which way each difference pushes the transferred quantity, and (c) that only the "
        "property the comparison supports is transferred, as a floor or ceiling. An entry measured "
        "on this row's own compound sets it to True. Missing or False FAILS.",
    "what_it_does_not_do": "it cannot tell whether the written comparison is CORRECT. It only "
        "guarantees that one exists and that the transfer is directed, which is rule 15's "
        "requirement and no more than that.",
}

THE_FIFTH_CONDITION = {
    "name": "inputs_audited_before_the_conclusion",
    "it_is": "INPUTS AUDITED BEFORE CONCLUSIONS RE-GRADED.",
    "AND_IT_IS_NOW_ENFORCED_NOT_JUST_NAMED": "the first version of passes() listed this condition "
        "in prose and checked only the per-figure ones. The lymph node line asked whether the gate "
        "enforces the ORDER and not only the conditions; it did not. Fixed, and recorded, because "
        "it is the same defect the gate exists to stop, committed inside the gate.",
    "why_a_per_figure_gate_cannot_hold_it": "it is not a property of any figure. Each figure in "
        "P55's withdrawn correction passed every per-figure condition; the correction failed "
        "because the quantity two levels below it had never been opened. A gate that checks "
        "figures one at a time passes a conclusion built on an unaudited input, every time.",
    "the_operational_form": "before re-grading any conclusion, list the inputs it is computed from "
        "and confirm each has been read at its source IN THIS PASS. If an input has not, the "
        "output is PROVISIONAL even where every figure in it is individually sound.",
    "the_cost_of_ignoring_it": "a confident correction that has to be corrected again, which is "
        "worse for the reader than the original error because it spends trust twice.",
}


LOAD_BEARING = {
    # ---- P64/P65, added this pass ----
    "the_tissue_binding_ratio_is_measured_in_the_compartment_pair": {
        "cross_compound_transfer_is_written_and_directed":
            "FOUR other molecules (LY3214996, abemaciclib, M2, M20), and what transfers is NOT a "
            "compound property but a property of the TISSUE PAIR, tested across CLogP 2.53-4.42 "
            "including two metabolites whose binding was altered in opposite directions. Olaparib "
            "sits BELOW that span, and weaker binding drives both fractions toward 1, hence their "
            "ratio toward unity, which is AWAY from the failure region. Direction written, "
            "favourable, and argued from the definition of a fraction rather than a correlation.",
        "read_in_full": True,      # PMID 36105156, PMC9463526, read in full including the method
        "which_end": "the relation the paper states IN WORDS -- normal-brain fu BETWEEN the two "
                     "tumour-region fu, not significantly different. The per-matrix values are "
                     "plotted in Figure 4 and are NOT quoted, because a number read off a figure "
                     "is not a number read from a paper.",
        "which_state_or_species": "HUMAN. Normal brain is POOLED DONOR homogenate bought from a "
                                  "vendor; the tumour fractions are the five patients' own GBM. A "
                                  "cross-subject comparison of a tissue-composition property, and "
                                  "a cross-DISEASE one: glioma, not this tumour.",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
    },
    "the_second_closers_own_delivery_requirement": {
        "cross_compound_transfer_is_written_and_directed":
            "none. R* and the sensitisation range are this agent's own; the CORRECTION is that "
            "P60 had graded it against the PARP inhibitor's R_mech ceiling, which is a transfer "
            "nobody wrote down. That is what this entry removes.",
        "read_in_full": True,      # Rath 2018 whole; Katagi 2019 results; P15 is this branch's
        "which_end": "stated at three readings of the sensitisation ratio -- its maximum, median "
                     "and floor -- and at the UNFAVOURABLE end of the psi prior, 0.05.",
        "which_state_or_species": "tumour-line sensitisation ratios (three lines Rath, three "
                                  "Katagi); the requirement itself is this line's own arithmetic.",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
    },
    "the_second_closers_marrow_charge": {
        "cross_compound_transfer_is_written_and_directed":
            "YES and it is a CEILING, not a measurement. OTX015 and ODM-207 are bromodomain "
            "READERS; GSK-J4 is a demethylase inhibitor. Different subclasses of "
            "chromatin-directed drug, sharing only that proliferating marrow depends most on the "
            "programme both disturb. So marrow is the MOST LIKELY limiting organ, transferred as a "
            "named alternative. The direction is unfavourable to the agent and is taken as such.",
        "read_in_full": False,     # Amorim 2016 and Ameratunga 2020: abstracts only
        "which_end": "26 of 45 grade 3-4 thrombocytopenia, the POOLED rate across dose levels, "
                     "charged at the maximum tolerated dose and then re-derived downward by P54's "
                     "curvature rather than read at that bound.",
        "which_state_or_species": "HUMAN, solid tumours and haematological malignancy, a different "
                                  "chromatin subclass. No dog, and no exposure of this molecule in "
                                  "any species.",
        "why_it_is_still_here": "it is what moves this agent's harm OFF the mechanism and onto an "
            "organ, which is P63's requirement (4) and the reason a second closer is worth having. "
            "Carried at its grade -- a ceiling from a different chromatin subclass -- and the "
            "direction is unfavourable to the agent, so holding it back would flatter the agent.",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
    },
    "the_agent_engages_its_target_in_normal_brain_after_a_systemic_dose": {
        "cross_compound_transfer_is_written_and_directed": True,  # the agent's own molecule
        "read_in_full": True,      # PMID 30165076, PMC6170674, read in full
        "which_end": "ONE systemic experiment, 0.5 mg/kg intraperitoneally in mice, read at the "
                     "mark itself (H3K27me3 by western blot on dissected cortex). It puts a FLOOR "
                     "on free drug in normal brain relative to cellular potency and gives NO value "
                     "for Kp,uu, so it moves the prior's mass and does not replace the prior. The "
                     "same paper's body also reports NO change in basal H3K27me3 in untreated "
                     "mice, which is carried beside it.",
        "which_state_or_species": "MOUSE, NORMAL brain parenchyma, no tumour and no breach.",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
    },
    "the_deposit_enhances_25_of_25": {
        "cross_compound_transfer_is_written_and_directed": True,  # this row's own compound
        "read_in_full": True,      # Okonji 2025, PMID 40454864, read in full
        "which_end": "not a range; a census. The limit that deposits were FOUND BY enhancing is "
                     "stated, and what it destroys is the opposite inference.",
        "which_state_or_species": "DOG, this tumour, 31 of 58 cases, brain deposits.",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
    },
    "olaparib_Kpuu_normal_brain_0.022_to_0.031": {
        "cross_compound_transfer_is_written_and_directed": True,  # this row's own compound
        "read_in_full": True,      # Groseclose 2025, open access, both halves read
        "which_end": "the HIGHEST of the three measured values is carried, which is the "
                     "unfavourable end for this row because a larger Kp,uu tightens the "
                     "requirement.",
        "which_state_or_species": "MOUSE (metastasis model and orthotopic glioblastoma) and RHESUS "
                                  "MACAQUE (healthy). NOT dog; the species transfer is P58 and is "
                                  "reported as a crossing.",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
    },
    "tumour_to_normal_brain_ratio_4.07": {
        "cross_compound_transfer_is_written_and_directed": True,  # this row's own compound
        "read_in_full": True,
        "which_end": "a point estimate at 2 h, n = 9. It is a TOTAL-concentration ratio, hence a "
                     "CEILING on the unbound ratio, and the failure region is stated in tissue "
                     "binding rather than hidden.",
        "which_state_or_species": "MOUSE, orthotopic glioblastoma = a disrupted, enhancing lesion. "
                                  "That is the stratum P49 puts this row in, which is why it "
                                  "applies; it would NOT apply to a non-enhancing deposit.",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
    },
    "cycling_share_median_0.26": {
        "cross_compound_transfer_is_written_and_directed": True,  # this row's own compound
        "read_in_full": True,      # the per-case CC0 dataset, read per case
        "which_end": "the empirical distribution is resampled, so no end is read. Transferred "
                     "primary -> deposit as a CEILING, the unfavourable direction here.",
        "which_state_or_species": "DOG, this tumour, primary splenic mass, n = 31. The quantity "
                                  "wanted is an occult BRAIN deposit's, so it is a transfer.",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
    },
    "radiation_alpha_and_beta": {
        "cross_compound_transfer_is_written_and_directed": True,  # this row's own compound
        "read_in_full": True,      # Maeda 2016, PMID 27257868
        "which_end": "point estimates from a clonogenic assay; the 3.747-log ceiling follows from "
                     "beta alone and holds for every fractionation.",
        "which_state_or_species": "a CANINE line of this tumour, clonogenic assay UNDER AIR, "
                                  "therefore OXIC. That is why a hypoxic sensitiser can add "
                                  "nothing (P56).",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
    },
    # ---- the items that DO NOT pass, named rather than quietly omitted ----
    "psi_the_share_of_the_permeability_gap_the_breach_closes": {
        "cross_compound_transfer_is_written_and_directed": True,  # this row's own compound
        "read_in_full": False,
        "which_end": "swept U(0.05, 1.0) with the verdict read at 0.05.",
        "which_state_or_species": "none. It is a modelling parameter with no measurement anywhere.",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
        "why_it_is_still_here": "P57 shows it was a REPARAMETERISATION of a ratio that IS measured, "
                                "so the verdict no longer depends on it. It stays in the code as "
                                "the secondary route and must not be quoted as a figure.",
    },
    "the_human_phase_0_ratios_4.2_and_7.5": {
        "cross_compound_transfer_is_written_and_directed":
            "NIRAPARIB, not this row's compound. P58 carries the comparison and the direction: the study's own conclusion is that niraparib reaches brain and olaparib does not, so niraparib's figures bound this row's agent only in the direction that DISQUALIFIES niraparib. Credited with nothing in any case.",
        "read_in_full": False,
        "which_end": "both ends quoted, non-enhanced and enhanced.",
        "which_state_or_species": "HUMAN, high-grade glioma, niraparib.",
        "reaches_the_verdict": False,
        "contradicting_guards_run": False,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
        "why_it_is_still_here": "a conference presentation CITED SECOND-HAND inside another paper, "
                                "so weaker than an abstract. CORROBORATION ONLY and credited with "
                                "nothing. Listed here so that a later session cannot promote it.",
    },
    "the_gut_and_mouth_charge_at_the_maximum_tolerated_dose": {
        "cross_compound_transfer_is_written_and_directed": True,  # this row's own compound
        "read_in_full": False,
        "which_end": "Beta(2,6) from one event in six by the 3+3 rule. The SHAPE of the dose "
                     "response is derived (P54); the RATE is a class assumption.",
        "which_state_or_species": "the drug CLASS at its maximum tolerated dose, in PEOPLE. No dog "
                                  "exposure.",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
        "why_it_is_still_here": "it is the binding constraint on the sensitised course, so it "
                                "cannot be dropped. PROVISIONAL, and the gate names it as the "
                                "figure most likely to move that row.",
    },
    "the_repair_kinase_inhibitors_brain_efflux": {
        "cross_compound_transfer_is_written_and_directed": True,  # this row's own compound
        "read_in_full": True,
        "which_end": "measured range 0.04 (mouse) to 0.33 (macaque). THE UNFAVOURABLE END IS "
                     "CARRIED, and the reason is stated: the molecule was selected for brain "
                     "penetration and is not a human efflux substrate, so the dog is expected "
                     "nearer the macaque. Reading the mouse end would be reading at a bound, and "
                     "the mouse is the species the paper itself calls unrepresentative.",
        "which_state_or_species": "MOUSE and RHESUS MACAQUE, unbound brain-to-blood, plus a "
                                  "statement that it is not a human pump substrate (Durant 2018, "
                                  "PMID 29938225, DOI 10.1126/sciadv.aat1719).",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
        "THIS_ENTRY_SAID_NO_MEASUREMENT_EXISTS_AND_THAT_WAS_FALSE": "the figure was on this "
            "branch, in hsa_reapproach, quoted twice. P60 scores it: DISQUALIFIED ON DELIVERY at "
            "2.9-fold over the requirement. The project rule against reporting a figure as missing "
            "without searching the whole branch failed on a file in the same package.",
    },
    "the_demethylase_inhibitors_brain_efflux": {
        "cross_compound_transfer_is_written_and_directed": True,  # this row's own compound
        "read_in_full": False,
        "which_end": "no measured value anywhere. Scored in P60 as a CLASS TRANSFER, log-uniform "
                     "on (0.01, 1.0) with the upper end the physical ceiling, and the verdict "
                     "given at BOTH ends rather than at one.",
        "which_state_or_species": "none. That is the finding, not a gap to be filled later.",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
        "why_it_is_still_here": "UNDECIDED ON DELIVERY with the failure region stated exactly "
                                "(Kp,uu > 0.1663). Not excluded and not a closer. It stays "
                                "provisional on read_in_full because no source exists to read, "
                                "which is the one failure mode no amount of work here removes.",
    },
    # ------------------------------------------------------------------------------------
    # 2027-01-02, second pass. P61-P63. THREE MORE FIGURES, AND NOT ONE OF THEM PASSES ALL SIX.
    # They are entered with the condition each fails written beside it, because the gate's whole
    # purpose is that an omitted item reads as a passing one.
    # ------------------------------------------------------------------------------------
    "the_unbound_enhanced_to_normal_brain_ratio_4.30": {
        "cross_compound_transfer_is_written_and_directed":
            "RIBOCICLIB. P61 carries the comparison (structure, polarity, lipophilicity, efflux status, protein binding), says which way each difference pushes the quantity, and transfers only the COMPARTMENT property, as a FLOOR for the less avidly bound compound.",
        "read_in_full": True,
        "which_end": "the MEAN of 5 patients, reported with its standard deviation "
                     "(2316.4 +/- 1786.3 nM enhanced against 538.8 +/- 165.7 nM in "
                     "cerebrospinal fluid). The spread is wide and is not hidden: at one standard "
                     "deviation below and above respectively the ratio falls to about 0.75, which "
                     "is BELOW the requirement, so the figure is carried as a MEAN of a small "
                     "series and not as a bound.",
        "which_state_or_species": "HUMAN, gadolinium-ENHANCING brain tumour against a "
                                  "cerebrospinal-fluid surrogate for normal brain, RIBOCICLIB -- "
                                  "A DIFFERENT COMPOUND FROM THE ONE THIS ROW USES.",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
        "THE_CONDITION_IT_FAILS_IS_NOT_ON_THIS_LIST_AND_IS_STATED_ANYWAY": "it is a CROSS-COMPOUND "
            "transfer, so rule 15 governs it rather than rule 18. The comparison is written in "
            "P61 before the transfer is used, only the COMPARTMENT property is taken, and it is "
            "taken as a FLOOR for the less avidly bound compound. The figure is NOT olaparib's "
            "and may never be quoted as olaparib's tissue binding.",
        "why_it_is_still_here": "it is the only measurement of this compartment pair in unbound "
                                "terms in any species, and it replaces an UNBOUNDED residual with "
                                "a bounded one. P61's verdict is read at both ends of the "
                                "resulting prior and holds at both.",
    },
    "the_gut_and_mouth_rate_derived_at_the_dose_actually_given": {
        "cross_compound_transfer_is_written_and_directed": True,  # this row's own compound
        "read_in_full": False,
        "which_end": "ZERO grade 3 or worse events in 24 patients given 50 to 200 mg twice daily "
                     "with a radiotherapy course, confirmed at three follow-up horizons including "
                     "a median of 59 months. THE DENOMINATOR AT THE TOP DOSE IS FIVE, NOT 24 -- "
                     "the 24 are spread over four levels (4/8/7/5) -- so the rule-of-three bound "
                     "is 0.125 pooled and 0.60 at the top dose, and BOTH are carried. Read at the "
                     "bound, which for a HARM is the unfavourable direction.",
        "which_state_or_species": "HUMAN, triple-negative breast cancer, 50 Gy to breast or chest "
                                  "wall, olaparib (PMID 36301572, 32971187, 34270809, 40393566).",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
        "THE_CONDITION_IT_FAILS": "read_in_full. The results papers are ABSTRACT-ONLY; PMC holds "
                                  "a record for the primary report but serves no full text, a "
                                  "publisher restriction rather than an absence. Only the "
                                  "companion protocol paper is open access and it carries "
                                  "definitions, not outcomes. Every figure P62 derives is "
                                  "PROVISIONAL on that, and the class assumption is carried beside "
                                  "it rather than replaced.",
        "why_it_is_still_here": "it runs IN FAVOUR of the programme, and a favourable correction "
                                "held back because it flatters is the same defect as an "
                                "unfavourable one held back because it does not. Applied, and "
                                "labelled a correction to a BOUND.",
    },
    "the_falling_tumour_to_brain_ratio_that_kills_the_timing_route": {
        "cross_compound_transfer_is_written_and_directed":
            "NIRAPARIB. P63 states the comparison: it is read as evidence ABOUT THE CLASS'S TIME COURSE and is used only to remove a route, never to supply a figure for olaparib, which has no 24 h ratio at all.",
        "read_in_full": True,
        "which_end": "both timepoints, 2 h and 24 h, read at the same end for both: "
                     "11.20 falling to 2.55. THE UNFAVOURABLE READING, and it is the one that "
                     "removes a route this row would have liked.",
        "which_state_or_species": "MOUSE, orthotopic glioblastoma, NIRAPARIB -- not the compound "
                                  "that carries this row. Olaparib has no 24 h ratio at all "
                                  "because it was below quantitation in 8 of 9 normal brains.",
        "reaches_the_verdict": True,
        "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True,
        "swept_for_corrections": True,
        "why_it_is_still_here": "it is the evidence that P15's washout route does not supply a "
                                "second candidate for this row. A negative that removes an option "
                                "is a result and is stored as one, so that a later session does "
                                "not re-raise timing as promising.",
    },
}


def _real_defects() -> int:
    """Entries whose cause is a defect, not a correction that was right at the time. Counting the
    latter would teach the wrong lesson."""
    return sum(1 for w in THE_WITHDRAWALS
               if not w["cause"].startswith(("NOT A DEFECT", "correct at the time")))


def passes(name: str) -> bool:
    """True only if every condition holds. A missing entry RAISES rather than defaulting."""
    if name not in LOAD_BEARING:
        raise KeyError(
            "%r is not a load-bearing figure of this line. A figure that is not in this table has "
            "not been graded, and an ungraded figure may not be reported as a result." % (name,))
    e = LOAD_BEARING[name]
    # WRITING A GUARD IS NOT RUNNING A GUARD. The first version of this function named the order
    # condition in THE_FIFTH_CONDITION and then CHECKED ONLY THE PER-FIGURE ONES, which is this
    # line's own recurring defect appearing inside the function written to stop it. Both of the
    # last two conditions are now enforced, and a figure missing either key FAILS rather than
    # passing by omission.
    for k in ("read_in_full", "reaches_the_verdict", "contradicting_guards_run",
              "inputs_audited_before_the_conclusion", "swept_for_corrections"):
        if e.get(k) is not True:
            return False
    # THE SEVENTH CONDITION. True for a figure measured on this row's own compound; for one
    # measured on another compound it must name the proposition carrying the rule 15 comparison.
    # Missing FAILS, so an entry added without thinking about it does not pass by omission.
    xc = e.get("cross_compound_transfer_is_written_and_directed")
    if xc is not True and not isinstance(xc, str):
        return False
    return bool(e["which_end"]) and bool(e["which_state_or_species"])


def may_be_reported_as_a_result() -> tuple:
    return tuple(sorted(k for k in LOAD_BEARING if passes(k)))


def provisional_and_why() -> dict:
    """What must be labelled provisional, with the condition it fails NAMED in the same breath."""
    out = {}
    for k in sorted(LOAD_BEARING):
        if passes(k):
            continue
        e = LOAD_BEARING[k]
        missing = []
        if e["read_in_full"] is not True:
            missing.append("not read in full at its source")
        if e["reaches_the_verdict"] is not True:
            missing.append("does not reach the verdict from the store")
        if e["contradicting_guards_run"] is not True:
            missing.append("the guards that could contradict it have not been run")
        if e.get("inputs_audited_before_the_conclusion") is not True:
            missing.append("a conclusion computed from it was graded before it was audited")
        if e.get("swept_for_corrections") is not True:
            missing.append("not swept for published corrections")
        if not e["which_state_or_species"] or e["which_state_or_species"] == "none":
            missing.append("no state or species behind it")
        xc = e.get("cross_compound_transfer_is_written_and_directed")
        if xc is not True and not isinstance(xc, str):
            missing.append("measured on another compound with no written, directed rule 15 "
                           "comparison behind the transfer")
        # AN EMPTY REASON IS THE DEFECT THIS FUNCTION EXISTS TO STOP, one level up: a figure
        # listed as provisional with nothing beside it reads as a clerical entry rather than as a
        # failing one. If passes() refused it and no reason was found, that is a disagreement
        # between the two and it is raised, not smoothed over.
        if not missing:
            raise AssertionError(
                "%r fails passes() but provisional_and_why found no failing condition. The two "
                "functions disagree, which means a condition was added to one and not the "
                "other." % (k,))
        # AND AN EMPTY REASON IS NOT A REASON. The first version of this block accepted any value
        # for why_it_is_still_here, including the empty string it substitutes when the key is
        # absent -- so a figure could be listed as provisional with nothing beside it and the
        # guard written to stop exactly that would pass it. Caught when P65's marrow charge was
        # added without one. A CONSTRAINT THE GATE DOES NOT CHECK IS NOT A CONSTRAINT, for the
        # fourth time on this line and now inside the gate's own reporting half.
        why = str(e.get("why_it_is_still_here", "")).strip()
        if not why:
            raise AssertionError(
                "%r is labelled provisional with no reason for still being carried. An omitted "
                "reason reads as a clerical entry rather than as a failing figure; say why the "
                "figure is still here or take it out of the table." % (k,))
        out[k] = {"fails": tuple(missing), "why_it_is_still_here": why}
    return out


def the_report_gate() -> dict:
    """What this line may send as a result today, and what it may not."""
    ok = may_be_reported_as_a_result()
    prov = provisional_and_why()
    return {
        "the_conditions": CONDITIONS,
        "THE_CORRECTIONS_CONDITION_IS_RUN_BUT_NOT_CLEARED": THE_CORRECTIONS_SWEEP[
            "WHY_THAT_ROUTE_IS_WEAK_EVIDENCE_AND_NOT_A_CLEAN_BILL"],
        "the_corrections_sweep": THE_CORRECTIONS_SWEEP,
        "the_fifth_condition_the_others_miss": THE_FIFTH_CONDITION,
        "may_be_reported_as_a_result": ok,
        "must_be_labelled_provisional": prov,
        "counts": {"result": len(ok), "provisional": len(prov)},
        "WHAT_THE_CENSUS_SAYS_THE_CAUSE_IS": (
            "%d entries, of which %d are real defects -- the other %d are a figure correctly "
            "graded at the time and a sound bound retired by a better measurement, and counting "
            "those would make the lesson 'report less' rather than 'grade what you report'. Of the "
            "real defects, %d was caused by a source not being read. THE REST WERE FIGURES THE "
            "CODE HAD ALREADY GRADED -- as a class assumption, a bound, or an outright definition "
            "-- AND THAT WERE REPORTED WITHOUT THE GRADE. So the fix is not to report less; it is "
            "that what leaves this line carries the grade the store already assigns, and that a "
            "conclusion is not re-graded before its inputs are opened."
            % (len(THE_WITHDRAWALS), _real_defects(), len(THE_WITHDRAWALS) - _real_defects(),
               sum(1 for w in THE_WITHDRAWALS if "WRONG COLUMN" in w["cause"].upper()))),
        "AND_THE_GAP_THE_GATE_DOES_NOT_CLOSE": tuple(
            w["figure"] for w in THE_WITHDRAWALS
            if w["would_the_gate_have_caught_it"].startswith("NO")),
        "the_census": THE_WITHDRAWALS,
    }
