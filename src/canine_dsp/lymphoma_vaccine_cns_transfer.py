"""M.194. CAN A VACCINE REACH THE CNS? THE PROXY IS MEASURED, AND IT DOES NOT TRANSFER TO THIS ROW.

NOTHING SCORED. B CNS row open at M.147, open now.
"""

#: RULE 14 APPLIED: the concept "does a vaccine reach the CNS" has an operational proxy that somebody has
#: assayed -- "is the target antigen SELECTIVELY LOST in recurrent intracranial tumour after PERIPHERAL
#: vaccination", because antigen loss under selective pressure is only possible if the response acted there.
#: Searching the concept returned nothing; searching the proxy found a phase II trial.
THE_PROXY_AND_WHY_IT_IS_THE_RIGHT_ONE = {
    "source": "Sampson et al., J Clin Oncol 2010, PMID 20921459 / PMC3020702, "
              "doi 10.1200/JCO.2010.28.6963. EGFRvIII peptide vaccine, INTRADERMAL, newly diagnosed GBM.",
    "depth": "Abstract via PubMed; BODY read from the PMC article page (PMC serves no full text as XML for "
             "this article, so the XML route returned empty). Graded FULL_TEXT for the items quoted below, "
             "with the retrieval route recorded because it is not the usual one.",
    "the_headline": "'At recurrence, 82% (95% CI, 48% to 97%) of patients had lost EGFRvIII expression "
                    "(P < .001)'. A peripherally given vaccine, an antigen selectively lost inside the skull.",
}

#: FOUR INDEPENDENT REASONS IT DOES NOT REACH THIS ROW. Each would be enough on its own.
WHY_IT_DOES_NOT_TRANSFER = {
    "1_THE_TISSUE_IS_THE_SITE_RULE_14_DEPRECATES": (
        "Eligibility required a GROSS TOTAL RESECTION (>95%) -- three patients were excluded for less -- and "
        "progression was defined by MacDonald criteria or A NEW ENHANCING LESION >1 cm. So the recurrent tumour "
        "that was stained is ENHANCING tissue in a resection bed that had also been irradiated. Enhancement IS "
        "what a broken barrier means (M.157's converse, and the standing rule prefers a measurement in the "
        "compartment at issue over one from a site where the barrier is already open). THIS ROW'S COMPARTMENT "
        "IS THE INTACT-BARRIER SANCTUARY. The proxy is measured in the wrong compartment."),
    "2_THE_AUTHORS_THEMSELVES_REFUSE_THE_STRONG_READING": (
        "They write that 'it is difficult to differentiate between elimination of a specific population of "
        "tumor cells' and downregulation of the mutant kinase, and note the recurrences 'continue to express "
        "the wild-type EGFR protein'. SO THE 82% EVIDENCES IMMUNE PRESSURE, NOT IMMUNE KILLING. This model "
        "needs a kill RATE; pressure is not one, and reading an antigen-loss fraction as a kill would be the "
        "substitution the standing rules forbid."),
    "3_THE_DENOMINATOR_IS_11_NOT_18": (
        "'Of 11 recurrent tumors with available material, 9 (82%)'. The abstract's '82% of patients' is 9 of "
        "the 11 that had tissue, not 82% of the 18 enrolled, and one of the two positives had <1% staining "
        "cells. Rule 18(b): which denominator, read in the body, not the abstract."),
    "4_DOSING_NEVER_STOPPED_SO_ROUTE_2_IS_NOT_DEMONSTRATED_HERE_EITHER": (
        "First three vaccinations fortnightly from four weeks after radiation, then MONTHLY 'until radiographic "
        "evidence of tumor progression or death'. A trial in which dosing continues until progression or death "
        "CANNOT evidence killing that continues AFTER DOSING STOPS, because dosing never stops. The endpoint "
        "measured is time on treatment."),
}

#: THE CLASS-LEVEL STATEMENT, WHICH IS WORTH MORE THAN THE AGENT AND IS THE REAL OUTPUT OF M.193-M.194.
WHAT_THE_CLASS_AS_TRIALLED_CANNOT_SHOW = {
    "the_pattern": (
        "Reason 4 is now the SECOND independent vaccine trial, in a different species, a different tumour and a "
        "different modality, where dosing runs until progression or death. Tel-eVax's authors state the vaccine "
        "without chemotherapy does not work; this trial never stops dosing. THERAPEUTIC CANCER VACCINES ARE "
        "TRIALLED AS CONTINUED THERAPY, so the class AS TRIALLED cannot evidence route 2 -- the very route that "
        "is the whole reason to want the class."),
    "WHY_THIS_IS_NOT_A_REFUSAL_OF_THE_CLASS_AND_MUST_NOT_BE_READ_AS_ONE": (
        "Rule 13 forbids excluding a class because the data are absent. This is a statement about TRIAL DESIGN, "
        "not about the biology: immune memory plainly outlives its antigen exposure, and the project "
        "instruction admits route 2 where persistence beyond the dosing window is EVIDENCED rather than "
        "assumed. The finding is that the evidence these trials produce is the wrong SHAPE, not that the "
        "mechanism is refuted. What would change it is a finite vaccine course with burden measured AFTER it "
        "ends -- which is exactly what the Marconato molecular remissions might be, and is why that body is "
        "still the thing to read."),
    "and_it_reframes_the_search": (
        "Do not look for a stronger vaccine. Look for a vaccine trial with A DEFINED END AND A BURDEN READOUT "
        "AFTER IT. That is a different query and it is the one that has not been run."),
}

#: One adverse item for this row specifically, recorded because it lands on the spent axis.
THE_ONE_ITEM_THAT_LANDS_ON_A_SPENT_AXIS = {
    "what": "One patient had asymptomatic T2 hyperintensity that enhanced on later MRI, graded GRADE 1 "
            "LEUKOENCEPHALOPATHY, resolved without treatment. Another was withdrawn for a presumed severe "
            "allergic reaction (perioral numbness and tingling) which recurred during an unrelated procedure, "
            "so its attribution to the vaccine is doubtful on the authors' own account.",
    "why_it_matters_here": "Leukoencephalopathy is a CNS_LOCAL event, and M.157 measured this row's CNS_LOCAL "
                           "budget as ~97% consumed by the intraventricular construct's own on-target "
                           "mechanism. So even a grade 1 CNS signal is not free on this row. 1 of 18 bounds it "
                           "loosely; no load is derived, because nothing is being scored.",
    "direction": "Unfavourable. Recorded at once per the standing rule, rather than held as a caveat.",
}


def the_proxy_is_measured_and_is_refused_on_compartment_not_on_absence() -> bool:
    """Guard: the four refusal grounds must stay present and stay distinct, the class must NOT be recorded as
    refused (rule 13), and the adverse CNS item must stay. A later pass reaching for the 82% as a CNS access
    figure is what this forbids -- it is measured in enhancing, resected, irradiated tissue."""
    w = WHY_IT_DOES_NOT_TRANSFER
    if len(w) != 4:
        return False
    if "ENHANCING" not in w["1_THE_TISSUE_IS_THE_SITE_RULE_14_DEPRECATES"]:
        return False
    if "NOT IMMUNE KILLING" not in w["2_THE_AUTHORS_THEMSELVES_REFUSE_THE_STRONG_READING"]:
        return False
    if "9 of" not in w["3_THE_DENOMINATOR_IS_11_NOT_18"]:
        return False
    if "never stops" not in w["4_DOSING_NEVER_STOPPED_SO_ROUTE_2_IS_NOT_DEMONSTRATED_HERE_EITHER"]:
        return False
    c = WHAT_THE_CLASS_AS_TRIALLED_CANNOT_SHOW
    # the class-level finding must stay a statement about trial design, never a refusal of the class
    if "not about the biology" not in c["WHY_THIS_IS_NOT_A_REFUSAL_OF_THE_CLASS_AND_MUST_NOT_BE_READ_AS_ONE"]:
        return False
    if "trial design" not in c["WHY_THIS_IS_NOT_A_REFUSAL_OF_THE_CLASS_AND_MUST_NOT_BE_READ_AS_ONE"].lower():
        return False
    return "Unfavourable" in THE_ONE_ITEM_THAT_LANDS_ON_A_SPENT_AXIS["direction"]
