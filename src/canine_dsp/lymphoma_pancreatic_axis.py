"""M.186. THE PANCREATIC AXIS DERIVED, AND A CONSTRUCT THAT ADDRESSES BOTH BLOCKERS -- ONE OF THEM ONLY
APPARENTLY. According to PubMed; sources and DOIs below.

NOTHING SCORED. B CNS row open at M.147, open now. The axis is DERIVED here and NOT YET ADDED to the enum.
"""

#: THE CANINE RATE DOES NOT EXIST, AND THE ONE SOURCE SAYS SO IN ITS OWN ABSTRACT.
THE_CANINE_EVIDENCE_IS_ONE_CASE_REPORT = {
    "source": "Schleis et al., Can Vet J 2011;52(9):1009-12, PMID 22379203 / PMC3157059. ONE dog, diagnosed "
              "on canine pancreatic lipase immunoreactivity 48 h after L-asparaginase.",
    "the_authors_own_words": "'This is an acknowledged toxicity; however, its pathophysiology and INCIDENCE "
                             "RATE IN VETERINARY PATIENTS ARE UNKNOWN AND SPARSELY DOCUMENTED.'",
    "consequence": "There is no canine incidence to read, so per the standing rule the rate is DERIVED from the "
                   "human measured rate at full dose and labelled a species transfer -- never swept flat, "
                   "because a flat prior on a harm rate is generous rather than neutral.",
}

#: THE HUMAN ANCHOR. Incidence from one cohort; severity CONDITIONAL on the event from the largest series there is.
THE_HUMAN_ANCHOR = {
    "incidence": "7.3% L-asparaginase-associated acute pancreatitis (8.3% all-cause AP) in 192 paediatric ALL "
                 "patients, Ramathibodi Hospital 2000-2006 (PMID 19801948, doi 10.1097/MPH.0b013e3181b87035). "
                 "Median 5.5 doses before onset, median 4 days from last dose.",
    "severity_conditional_on_the_event": (
        "Ponte di Legno Toxicity Working Group, 465 patients WITH asparaginase-associated pancreatitis pooled "
        "across 26 trials and 18 trial groups (PMID 28736188, doi 10.1016/S1470-2045(17)30424-2): 2% DIED, 21% "
        "needed insulin, 26% developed pseudocysts, 8% needed mechanical ventilation. At one year 11% still "
        "needed insulin or had recurrent abdominal pain; at eight years abdominal symptoms fell to 0% but the "
        "insulin need stayed at 9%. On RE-EXPOSURE 46% had a second episode."),
    "WHY_THE_MORTALITY_IS_NOT_TAKEN_FROM_THE_INCIDENCE_PAPER": (
        "PMID 19801948 reports 43.8% mortality in its AP group against 19.3% without, BUT its own analysis "
        "attributes that to 'concurrent systemic infection and complications of underlying diseases'. Charging "
        "43.8% to pancreatitis would charge the leukaemia's deaths to the drug. The 2% from the 465-patient "
        "series is the figure that is actually about the event."),
    "THE_DERIVATION": {
        "pancreatic_budget_load_native_enzyme": 0.219,
        "how": "incidence 0.073 divided by the line's one-in-three serious-event budget (0.0730 / 0.3333).",
        "treatment_mortality_term": 0.00146,
        "persisting_harm_insulin_at_one_year": 0.00803,
        "grade": "TRANSFERRED (human paediatric ALL -> canine lymphoma), depth FULL_TEXT for severity and "
                 "ABSTRACT_ONLY for incidence, so per rule 21(b) the derived load inherits ABSTRACT_ONLY.",
    },
}

#: THE CONSTRUCT THAT ADDRESSES BOTH BLOCKERS. One advantage is real and the other is an artefact of cohort size.
THE_ENCAPSULATED_CONSTRUCT = {
    "what_it_is": "L-asparaginase encapsulated within the patient's own ERYTHROCYTES (GRASPA / eryaspase). "
                  "GRASPALL/GRAALL-SA2-2008, phase 2, 30 patients aged >=55 with Ph-negative ALL (PMID "
                  "26094614, doi 10.1002/ajh.24093). Clinical-stage, so NEAR-FUTURE under rule 13, not "
                  "theoretical. Elderly and therefore frail, which strengthens a safety signal rather than "
                  "weakening it.",
    "it_depletes": "asparagine below 2 umol/L for at least 7 days in 85% at 100 IU/kg and 71% at 150 IU/kg "
                   "(and NOT at 50 IU/kg, so there is a threshold).",
    "ADVANTAGE_ONE_IS_MEASURED_AND_IT_IS_THE_M183_CEILING": (
        "'Anti-asparaginase antibodies were detected in 50% of patients and related to a reduction in the "
        "duration of asparagine depletion during induction Phase 2 WITHOUT DECREASE OF ENCAPSULATED "
        "L-ASPARAGINASE ACTIVITY.' THE ANTIBODIES FORM AND THE ENZYME KEEPS WORKING, because it sits inside a "
        "red cell where antibody cannot reach it. That is a MEASURED PRESENCE -- antibodies present, activity "
        "retained -- and it is exactly the durability ceiling M.183 identified, addressed by construct rather "
        "than by dose. It is the histiocyte line's 'one mechanism, two constructs, and the difference is "
        "antibody response rather than potency', with the better construct measured."),
    "ADVANTAGE_TWO_LOOKS_BETTER_AND_CANNOT_BE_SHOWN": (
        "'No allergic reaction or clinical pancreatitis was observed' -- zero events in 30 patients. By the "
        "rule of three that bounds the rate at 3/30 = 10%, which divided by the one-in-three budget is a "
        "PANCREATIC LOAD OF 0.300 -- WORSE THAN THE NATIVE ENZYME'S MEASURED 0.219. So the small trial CANNOT "
        "show this construct safer on pancreatitis than the large cohort shows the native one. This is M.177's "
        "level-or-bound form catching a trap in the FAVOURABLE direction: a zero-event absence in 30 patients "
        "is a BOUND, and a bound can only be pushed the way it points."),
    "AND_THE_INJURY_DID_OCCUR": (
        "The same sentence continues 'DESPITE 17% OF GRADE 3/4 LIPASE ELEVATION'. So pancreatic injury happened "
        "in about one in six; only the clinical syndrome was absent. THE FORK, AND BOTH READINGS ARE STATED "
        "BECAUSE THE CONVENTION DECIDES IT: the ledger's field is `dose_limiting_event`, which is the clinical "
        "syndrome and gives 0.300 at the bound; but the standing rule says HARM IS CHARGED TO THE ORGAN "
        "INJURED, and on that reading the charge is 0.17 / 0.3333 = 0.510, more than twice the native figure. "
        "THE UNFAVOURABLE READING IS THE ONE THE STANDING RULE REQUIRES, so 0.510 is the number to carry unless "
        "the ledger's convention is argued in writing."),
}

WHERE_THIS_LEAVES_THE_CANDIDATE = (
    "THE PANCREATIC LOAD IS NOW DERIVED AND IT IS LARGE: 0.219 for the native enzyme, 0.300 to 0.510 for the "
    "encapsulated one depending on whether the charge is the syndrome or the injury. M.181 measured this row's "
    "phase-1 MARROW at 0.990 and phase-2 IMMUNE_MEDIATED at 0.956 at the conservative quantile, so a new axis "
    "carrying 0.219-0.510 is affordable ONLY BECAUSE IT IS A FRESH AXIS -- axes combine freely, and nothing in "
    "this programme loads the pancreas. THAT IS THE WHOLE REASON THIS CANDIDATE IS STILL ALIVE after M.181 "
    "showed every normal lymphoma axis is spent. WHAT IS STILL NOT DERIVED: the secondary IMMUNE_MEDIATED "
    "fraction, which lands on 0.044 of headroom and is the thing most likely to refuse this; a canine kill rate "
    "for the PAIR; and the canine TP53 rate for M.184's stratum. NOTHING IS SCORED."
)


def the_bound_is_not_read_as_a_level_and_the_unfavourable_fork_is_carried() -> bool:
    """Guard: the encapsulated construct's zero-event pancreatitis must stay a BOUND that is WORSE than the
    native measured rate, and the organ-injured reading (0.510) must stay named as the one the standing rule
    requires. Both are places a later pass would be tempted to read the flattering half."""
    c = THE_ENCAPSULATED_CONSTRUCT
    if "WORSE THAN THE NATIVE" not in c["ADVANTAGE_TWO_LOOKS_BETTER_AND_CANNOT_BE_SHOWN"]:
        return False
    if "0.510" not in c["AND_THE_INJURY_DID_OCCUR"] or "UNFAVOURABLE READING IS THE ONE" not in c["AND_THE_INJURY_DID_OCCUR"]:
        return False
    # The two advantages must stay distinguished: one measured presence, one unmeasurable absence.
    if "MEASURED PRESENCE" not in c["ADVANTAGE_ONE_IS_MEASURED_AND_IT_IS_THE_M183_CEILING"]:
        return False
    # The mortality must not be taken from the cohort that attributes it elsewhere.
    if "charge the leukaemia's deaths" not in THE_HUMAN_ANCHOR["WHY_THE_MORTALITY_IS_NOT_TAKEN_FROM_THE_INCIDENCE_PAPER"]:
        return False
    return "NOTHING IS SCORED" in WHERE_THIS_LEAVES_THE_CANDIDATE
