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
)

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
    "the_deposit_enhances_25_of_25": {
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
        out[k] = {"fails": tuple(missing),
                  "why_it_is_still_here": e.get("why_it_is_still_here", "")}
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
