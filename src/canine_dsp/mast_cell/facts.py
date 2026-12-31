"""Every number the Mast cell line uses. Nothing numeric lives anywhere else in the package.

Read `evidence.py` first for the six ways a number may enter. Sections:

    A  where the disease is found, and how often (site table and strata)
    B  the escape mechanisms' own frequencies
    C  what each treatment does to the tumour (response, depth, duration)
    D  what each treatment, and the disease itself, does to the dog (harm, with denominators and kind of event)
    E  growth, burden, and survival under standard care
    F  conventions of the project (not facts about the disease)

Where an abstract prints a rounded percentage and the count is known, the COUNT is stored and the value is the
ratio, so the model draws the uncertainty the cohort size actually supports.
"""

from __future__ import annotations

from ..core.evidence import Disease, Population, Quantity, Species
from .evidence import class_assumption, convention, derived, measured, prior, transferred

Q = Quantity
_OTHER_TUMOUR_DOG = Population(Species.DOG, Disease.ANY_TUMOUR)
_OTHER_FORM_DOG = Population(Species.DOG, Disease.MAST_CELL_OTHER_FORM)
_HEALTHY_DOG = Population(Species.DOG, Disease.HEALTHY)
_ANY_DOG = Population(Species.DOG, Disease.NONE)
_CANINE_LINE = Population(Species.IN_VITRO, Disease.MAST_CELL_OTHER_FORM)
_HUMAN = Population(Species.HUMAN, Disease.NONE)


def _frac(name, k, n, source, kind, quantity=Q.FRACTION_OF_CASES, note=""):
    return measured(name, k / n, quantity, source, kind=kind, k=k, n=n, note=note)


#: Counted in DOGS BUT NOT IN THIS DISEASE. Added 2026-12-31 after a scan found all four of the transferred-cell
#: harm figures graded MEASURED off a first-in-dog trial in canine SARCOMAS -- the same grade inflation as the
#: cultured-cell concentrations, in the agent that carries the most depth in the reported programme. The VALUES do
#: not move: a count of zero over ten is a count of zero over ten whatever the tumour was. What moves is what the
#: grade claims, and a harm figure reading MEASURED for this disease when it was counted in another is the defect
#: class this project calls its worst.
def _frac_other_tumour(name, k, n, source, kind, why, direction="either way", note=""):
    return transferred(name, k / n, Q.FRACTION_OF_CASES, source, from_population=_OTHER_TUMOUR_DOG,
                       direction=direction, justification=why, kind=kind, k=k, n=n, note=note)



# =====================================================================================================================
# A. WHERE THE DISEASE IS FOUND
# =====================================================================================================================

# --- grade ------------------------------------------------------------------------------------------------------------
_frac("high_grade_share_staged_referral", 91, 386, "stefanello2015", "prevalence",
      note="Fully staged referral dogs; 48 of the 291 middle-grade tumours plus all 43 of the highest grade.")
_frac("high_grade_share_pathology_archive", 48, 137, "sabattini2015", "prevalence",
      note="A pathology archive selected for known survival; 12 of 83 middle-grade plus all 36 of the highest grade.")
prior("high_grade_share", 0.10, 0.35, Q.FRACTION_OF_CASES, shape="uniform", kind="prevalence",
      basis="Two measured cohorts give 24% (staged referral) and 35% (archive with survival); both are referral "
            "populations, which over-represent aggressive tumours, so the range runs from below the lower one to the "
            "higher one. The verdict is reported for each grade separately and never at this mixture.",
      sources=("stefanello2015", "sabattini2015"))

# --- spread at first presentation ------------------------------------------------------------------------------------
_frac("any_spread_at_presentation_low_grade", 44, 295, "stefanello2015", "prevalence")
measured("odds_ratio_spread_high_vs_low_grade", 2.54, Q.RATIO, "stefanello2015", kind="odds ratio")
derived("any_spread_at_presentation_high_grade", 0.308, Q.FRACTION_OF_CASES,
        inputs=("any_spread_at_presentation_low_grade", "odds_ratio_spread_high_vs_low_grade"), kind="prevalence",
        how="odds for low grade 44/251 = 0.175; times the reported odds ratio 2.54 = 0.445; as a fraction 0.308 "
            "(28 of 91, which also reproduces the counts by the three-tier grade in the same abstract)")
_frac("nodal_spread_at_presentation", 68, 220, "warland2014", "prevalence", note="Abstract prints 30.9%.")
_frac("distant_spread_at_presentation", 15, 220, "warland2014", "prevalence", note="Abstract prints 6.8%.")
_frac("lung_deposit_on_staging", 0, 220, "warland2014", "prevalence",
      note="No dog had convincing evidence of a lung deposit; chest radiographs judged not useful.")
_frac("occult_nodal_disease_in_normal_sized_node", 48, 94, "stefanello2024", "prevalence",
      note="Sentinel nodes of normal size, mapped and removed: 37 early-metastatic and 11 overtly metastatic on "
           "histology. The clinical examination called all of these nodes normal.")
_frac("visceral_spread_without_nodal_spread", 6, 10, "stefanello2009", "prevalence",
      note="Of 10 dogs with spleen or liver infiltration only 4 had the regional node involved. Warland 2014 found "
           "the opposite (no distant spread without nodal spread in 220 dogs). Both are kept; the model does not "
           "assume the node is always first.")
_frac("visceral_spread_at_staging", 22, 205, "brown2022", "prevalence")
_frac("spleen_spread_at_staging", 21, 205, "brown2022", "prevalence")
_frac("liver_spread_at_staging", 13, 205, "brown2022", "prevalence")
_frac("marrow_infiltration_overall", 7, 157, "endicott2007", "prevalence",
      note="2.8% at first staging and 4.5% over the course in the abstract.")
_frac("blood_mast_cells_in_systemic_disease", 6, 16, "okeefe1987", "prevalence")
_frac("marrow_involved_in_systemic_disease", 5, 9, "okeefe1987", "prevalence")
_frac("stomach_or_duodenal_ulcer_in_systemic_disease", 4, 16, "okeefe1987", "disease-caused injury",
      note="Found at necropsy in dogs dying with systemic disease. An injury the DISEASE does, by histamine.")
_frac("clotting_abnormal_in_systemic_disease", 3, 5, "okeefe1987", "disease-caused injury")
_frac("systemic_illness_signs_in_systemic_disease", 8, 16, "okeefe1987", "disease-caused injury")

# --- behaviour by where it starts ------------------------------------------------------------------------------------
_frac("nodal_spread_oral_mucosal_primary", 18, 33, "elliott2016", "prevalence", note="Abstract prints 55%.")
_frac("nodal_spread_pinna_primary", 22, 39, "chalfon2023", "prevalence")
_frac("tumour_death_conjunctival_primary", 0, 25, "fife2011", "death",
      note="25 dogs with follow-up; margins were incomplete in 25 of 30 tumours and still no dog died of it.")
_frac("local_recurrence_conjunctival_primary", 2, 25, "fife2011", "recurrence")

# --- new, independent tumours elsewhere in the skin -----------------------------------------------------------------
_frac("new_skin_tumour_after_excision_high_grade", 15, 49, "moore2020", "new primary", note="Abstract prints 30.1%.")
_frac("new_skin_tumour_after_irradiated_bed", 14, 45, "poirier2006", "new primary")
_frac("new_skin_tumour_after_incomplete_excision", 11, 28, "seguin2006", "new primary")
_frac("new_skin_tumour_sentinel_node_cohort", 14, 94, "stefanello2024", "new primary")

# =====================================================================================================================
# B. ESCAPE MECHANISMS: HOW OFTEN EACH IS PRESENT
# =====================================================================================================================

# --- the growth-signal receptor (KIT) --------------------------------------------------------------------------------
_frac("kit_altered", 50, 191, "letard2008", "prevalence")
_frac("kit_exon11_altered", 32, 191, "letard2008", "prevalence")
_frac("kit_exon8_altered", 9, 191, "letard2008", "prevalence")
_frac("kit_exon9_altered", 8, 191, "letard2008", "prevalence")
_frac("kit_duplication_lowest_grade", 1, 12, "downing2002", "prevalence")
_frac("kit_duplication_middle_grade", 42, 119, "downing2002", "prevalence")
_frac("kit_duplication_highest_grade", 9, 26, "downing2002", "prevalence")
_frac("kit_exon11_subcutaneous_form", 12, 216, "chen2022", "prevalence")
_frac("kit_status_same_in_primary_and_metastasis", 21, 21, "marconato2014", "concordance",
      note="Before any kinase inhibitor. Says the metastasis carries the primary's KIT status at baseline; it says "
           "nothing about what treatment selects afterwards.")
prior("resistant_kit_subclone_fraction", 1e-7, 1e-2, Q.MUTATION_FREQUENCY, shape="loguniform", kind="subclone frequency",
      basis="A Japanese grant report (deep sequencing of about 160 untreated tumours) found a mutation that confers "
            "toceranib resistance already present before treatment at 0.78% of reads in one tumour; the upper end "
            "is set just above that. The lower end is one cell in the largest tumour a dog presents with. The "
            "report is a lead read through a machine summary, so it sets a RANGE and is never read as a rate.",
      sources=("kakenhi19h03131", "kurita2019"))
prior("activating_kit_mutation_not_inhibited_fraction", 0.10, 0.45, Q.FRACTION_OF_CASES, shape="uniform",
      kind="prevalence",
      basis="The same grant report: of 21 mutant receptors that were switched on without their signal, toceranib "
            "failed to switch off 6. Bounds are the interval a count of 6 in 21 supports, widened because the source "
            "is a report and the mutants were chosen, not sampled.",
      sources=("kakenhi19h03131",))
_frac("secondary_kit_mutation_shown_in_a_treated_dog", 2, 2, ("nakano2017", "gentilini2020"), "existence",
      note="Two published dogs: a gatekeeper change in the drug pocket under imatinib, and a second change beside "
           "the first under masitinib. A count of case reports, not a rate.")
_frac("stem_cell_factor_high_in_tumour", 5, 7, "amagai2014", "prevalence",
      note="The receptor's own signal made by the tumour or its bed, with or without a KIT mutation.")
_frac("gnb1_mutated", 14, 81, "vozdova2020", "prevalence", note="One of 14 recurrently mutated genes besides KIT.")

# --- pumps, steroid receptor ------------------------------------------------------------------------------------------
_frac("efflux_pump_pgp_positive", 8, 54, "miyoshi2002", "prevalence")
_frac("efflux_pump_pgp_positive_lowest_grade", 5, 15, "miyoshi2002", "prevalence")
_frac("efflux_pump_pgp_positive_middle_grade", 3, 31, "miyoshi2002", "prevalence")
_frac("efflux_pump_pgp_positive_highest_grade", 0, 8, "miyoshi2002", "prevalence")
_frac("efflux_pump_mrp_positive", 10, 54, "miyoshi2002", "prevalence")
_frac("efflux_pump_either_positive", 14, 54, "miyoshi2002", "prevalence")
_frac("steroid_nonresponse_low_receptor", 4, 15, "matsuda2011", "prevalence",
      note="4 of 15 tumours did not shrink on prednisolone before surgery; steroid-receptor expression was "
           "significantly lower in those.")

# --- immune --------------------------------------------------------------------------------------------------------------
measured("pd1_positive_cells_per_hotspot_field_high_grade", 1.0, Q.COUNT_PER_FIELD, "costa2022", kind="cell count",
         n=20, note="Median 1 cell per field in high grade against 0 in low grade: there are few such cells to release.")
transferred("line_expresses_tryptophan_catabolism", 3 / 3, Q.FRACTION_OF_CASES, "matsuda2021",
            from_population=_CANINE_LINE, direction="either way", kind="existence", k=3, n=3,
            justification="Shown in three canine tumour cell lines. It establishes that the mechanism EXISTS in "
                          "canine cells of this type; how many tumours in dogs use it has not been counted, so "
                          "this is never read as a prevalence.")


# ======================================================================================================================
# A2. LOCAL AND REGIONAL FAILURE: how often the bed, the node and the basin come back, by what was done
# ======================================================================================================================
_frac("local_recurrence_complete_low_grade", 2, 51, "donnelly2015", "share of dogs with regrowth in the wound bed")
_frac("local_recurrence_complete_high_grade", 14, 39, "donnelly2015", "share of dogs with regrowth in the wound bed",
      note="Not related to the width of the clean margin: this is not a margin-width problem.")
_frac("local_recurrence_incomplete_middle_grade", 7, 30, "seguin2006", "share of tumours with regrowth in the wound bed",
      note="Tumour cells at the cut edge and no further treatment beyond prednisone; 23 of 30 still did not regrow.")
_frac("local_recurrence_high_grade_stage_one", 9, 49, "moore2020", "share of dogs with regrowth in the wound bed")
_frac("nodal_relapse_high_grade_stage_one", 6, 49, "moore2020", "share of dogs relapsing in the draining node")
_frac("local_recurrence_irradiated_bed_middle_grade", 3, 45, "poirier2006",
      "share of dogs with regrowth in an irradiated wound bed")
_frac("local_recurrence_after_adjunct_radiation", 20, 302, "mason2021",
      "share of tumours with regrowth in an irradiated wound bed",
      note="The abstract gives 6.6% of 302 tumours; the count of 20 is reconstructed from that percentage. "
           "The rate was similar in high-risk and low-risk tumours and across radiation schedules.")
_frac("local_regional_failure_highest_grade_after_radiation", 16, 31, "hahn2004",
      "share of dogs put down with progression in the bed or the regional nodes",
      note="Radiation to the scar and the regional nodes, no drug treatment.")
_frac("systemic_failure_highest_grade_after_radiation", 1, 31, "hahn2004",
      "share of dogs with spread to liver, spleen, gut and marrow",
      note="Same 31 dogs: failure was regional sixteen times and systemic once.")
measured("local_control_muzzle_one_year", 0.75, Q.SURVIVAL_FRACTION, "gieger2003",
         kind="share of muzzle tumours still controlled locally at one year", n=23)
measured("tumour_free_two_years_groin_or_perineal", 0.71, Q.SURVIVAL_FRACTION, "cahalane2004",
         kind="share of dogs tumour-free at two years", n=68)


# ======================================================================================================================
# C. WHAT EACH TREATMENT DOES TO THE TUMOUR
#    Every response figure is a share of dogs WITH MEASURABLE TUMOUR whose tumour shrank by that trial's criteria.
#    Where two trials of one drug disagree, BOTH are stored: a single trial figure is never the answer.
# ======================================================================================================================
_R = Q.RESPONSE_FRACTION
_RESP = "share of dogs with measurable tumour that shrank (objective response)"
_CR = "share of dogs with measurable tumour that disappeared (complete response)"

# --- the two licensed kinase inhibitors, and the one used off label ---------------------------------------------------
_frac("toceranib_response_blinded", 32, 86, "london2009", _RESP, _R,
      note="Six weeks, blinded, recurrent tumour after surgery: 7 complete and 25 partial.")
_frac("placebo_response_blinded", 5, 63, "london2009", _RESP, _R,
      note="The same trial's placebo arm. Tumours of this kind shrink spontaneously in about one dog in twelve, "
           "so a single-arm response rate overstates the drug by roughly that much.")
_frac("toceranib_response_all_treated", 62, 145, "london2009", _RESP, _R)
_frac("toceranib_complete_response_all_treated", 21, 145, "london2009", _CR, _R)
measured("toceranib_response_duration_days", 84.0, Q.DAYS, "london2009",
         kind="median duration of response among responders", n=62, note="Published as 12.0 weeks.")
measured("toceranib_time_to_progression_days_responders", 127.0, Q.DAYS, "london2009",
         kind="median time to progression among responders", n=62, note="Published as 18.1 weeks.")
measured("toceranib_prednisone_response_randomised", 0.46, _R, "weishaar2018", kind=_RESP, n=60,
         note="Randomised against vinblastine; the difference was not significant and KIT status did not predict response.")
measured("vinblastine_prednisone_response_randomised", 0.30, _R, "weishaar2018", kind=_RESP, n=28)
measured("toceranib_prednisone_progression_free_days", 95.5, Q.DAYS, "weishaar2018",
         kind="median progression-free interval", n=60)
measured("vinblastine_prednisone_progression_free_days", 78.0, Q.DAYS, "weishaar2018",
         kind="median progression-free interval", n=28)
# The phase one trial enrolled dogs with MANY tumour types, so these two are not response rates for this disease.
# They are carried only for what they show about DOSE: the response did not fall when the dose fell by a quarter.
transferred("toceranib_response_reduced_dose_phase_one", 6 / 16, _R, "bernabe2013",
            from_population=_OTHER_TUMOUR_DOG, direction="either way", kind=_RESP, k=6, n=16,
            justification="Same drug, same species, mixed tumour types. Used ONLY as the ratio between two doses "
                          "inside one trial; the mix of tumours is the same in both dose groups, so the ratio "
                          "transfers where the rate does not.",
            note="2.5 mg/kg every other day, as cited from the phase one trial: 4 complete, 2 partial.")
transferred("toceranib_response_label_dose_phase_one", 8 / 20, _R, "bernabe2013",
            from_population=_OTHER_TUMOUR_DOG, direction="either way", kind=_RESP, k=8, n=20,
            justification="As above: the denominator of a within-trial dose ratio.",
            note="3.25 mg/kg every other day, same trial: 2 complete, 6 partial.")
_frac("masitinib_response_measurable", 32, 39, "grant2016", _RESP, _R, note="15 complete, 17 partial.")
_frac("masitinib_complete_response_measurable", 15, 39, "grant2016", _CR, _R)
measured("masitinib_time_to_progression_days", 79.0, Q.DAYS, "grant2016", kind="median time to progression", n=39)
_frac("masitinib_response_metastatic_or_unresectable", 13, 26, "smrkovski2015", _RESP, _R,
      note="The abstract gives 50% of 26 dogs; survival 630 days in responders against 137 in non-responders.")
_frac("masitinib_alive_at_two_years", 33, 83, "hahn2010", "share of dogs alive at 24 months", Q.SURVIVAL_FRACTION)
_frac("placebo_alive_at_two_years_unresectable", 3, 20, "hahn2010", "share of dogs alive at 24 months",
      Q.SURVIVAL_FRACTION)
_frac("masitinib_complete_response_at_two_years", 6, 67, "hahn2010", _CR, _R)
_frac("imatinib_response", 10, 21, "isotani2008", _RESP, _R,
      note="Within 14 days; all 5 dogs with the common KIT duplication responded, and so did 5 of 16 without it.")

# --- cell-killing drugs and the steroid --------------------------------------------------------------------------------
_frac("vinblastine_prednisone_response_gross", 7, 15, "thamm1999", _RESP, _R, note="5 complete, 2 partial.")
_frac("vinblastine_prednisone_complete_response_gross", 5, 15, "thamm1999", _CR, _R)
measured("vinblastine_prednisone_response_duration_days", 154.0, Q.DAYS, "thamm1999",
         kind="median duration of response among responders", n=7)
_frac("lomustine_response_single_arm", 8, 19, "rassnick1999", _RESP, _R,
      note="Unblinded single arm: 1 complete lasting 440 days, 7 partial with a median of 77 days.")
measured("lomustine_observed_response_randomised", 0.10, _R, "vail2012", kind=_RESP, n=82,
         note="Blinded randomised trial, best observed response. The arm size of 82 is reconstructed from "
              "'27 dogs (33%)'. Four times lower than the single-arm figure for the same drug.")
measured("lomustine_confirmed_response_randomised", 0.01, _R, "vail2012",
         kind="share of dogs with a response still present at 14 weeks", n=82)
measured("paclitaxel_observed_response_randomised", 0.23, _R, "vail2012", kind=_RESP, n=170)
measured("paclitaxel_confirmed_response_randomised", 0.07, _R, "vail2012",
         kind="share of dogs with a response still present at 14 weeks", n=170)
_frac("lomustine_vinblastine_prednisone_response", 11, 17, "rassnick2010", _RESP, _R,
      note="5 complete (median 141 days) and 6 partial (median 66 days).")
_frac("chlorambucil_prednisolone_response", 8, 21, "taylor2009", _RESP, _R,
      note="3 complete, 5 partial; the 8 responders went a median of 533 days without progression.")
measured("chlorambucil_prednisolone_progression_free_days_responders", 533.0, Q.DAYS, "taylor2009",
         kind="median progression-free interval among responders", n=8)
_frac("prednisolone_response_before_surgery", 11, 15, "matsuda2011", _RESP, _R,
      note="One to two weeks of prednisolone alone before surgery.")

# --- antibodies ---------------------------------------------------------------------------------------------------------
_frac("checkpoint_antibody_response_sponsor_trial", 12, 26, "chon2026", _RESP, _R,
      note="The licensing sponsor's trial, stages one to three.")
_frac("checkpoint_antibody_with_radiation_response_independent", 9, 18, "martin2026", _RESP, _R,
      note="Independent trial, given WITH radiation: 1 complete, 8 partial.")
_frac("checkpoint_antibody_with_radiation_progressed", 13, 18, "martin2026",
      "share of dogs whose tumour progressed, at a median of 116 days", Q.EVENT_FRACTION,
      note="The authors: it 'did not provide durable tumour control'.")
# THE SAME PAPER CARRIED THE KILL AND THE HARM, AND THE HARM HALF MOVES THE DOSE AND THE SCHEDULE. Read dose by
# dose (Table 3) the trial is four arms, and two of them cannot be given: 30 mg/kg is ABOVE the maximum tolerated
# dose (dose-limiting erythema/oedema, grade 4 neutropenia, grade 3 thrombocytopenia), and any second dose is
# neutralised -- anti-drug antibodies in 11 of 12 dogs within three weeks, serum below detection after the second
# infusion, and the dose-limiting toxicity of the two-dose arms was acute hypersensitivity. The authors set the
# maximum tolerated dose at 10 mg/kg AS A SINGLE DOSE and say immunogenicity "ultimately limit[s] the use of these
# products in immunocompetent dogs". So the admissible exposure is one 10 mg/kg dose, and the catalogue's figure of
# 5 responses in 13 dogs pooled the arms that cannot be given with the one that can.
_frac("kit_antibody_partial_response_pooled_over_every_arm", 5, 12, "london2017", _RESP, _R,
      note="THE SUPERSEDED FIGURE, and the denominator was wrong too: 13 dogs were assessed for toxicity but only "
           "12 for response (one was withdrawn before the first lesion assessment). Pools 30 mg/kg, which is above "
           "the tolerated dose, with two-dose arms whose second dose was neutralised.")
_frac("kit_antibody_partial_response", 3, 6, "london2017", _RESP, _R,
      note="The two 10 mg/kg arms, which is the dose that can be given: 1 of 3 given one dose (-34.3%) and 2 of 3 "
           "given two (-46.1%, -56.8%). Pooled because the paper's own pharmacokinetics say the second dose was "
           "neutralised and 'likely decreased the clinical activity of the second dose', so the two arms received "
           "comparable effective exposure. The strict single-dose arm alone is 1 of 3 and the verdict is reported "
           "both ways.")
_frac("kit_antibody_partial_response_single_dose_arm_only", 1, 3, "london2017", _RESP, _R,
      note="The strictest reading: only the arm given exactly the regimen the maximum tolerated dose names.")
_frac("kit_antibody_no_tumour_cells_in_the_primary", 2, 11, "london2017",
      "share of dogs with no tumour cells found in the PRIMARY when examined after the study", _R,
      note="11 dogs had tumour or node excised after the study; the primary was clear in 2, 'despite the continued "
           "presence of a palpable mass throughout the study period'.")
_frac("kit_antibody_no_tumour_cells_in_the_node", 3, 4, "london2017",
      "share of dogs with a known node deposit where no tumour cells were found in the NODE afterwards", _R,
      note="Of 4 dogs with a confirmed node deposit at entry. A SEPARATE denominator from the primary's, which is "
           "why the catalogue's single '4 of 13' was two measurements in one field: the paper's 4 dogs are the "
           "union of 2 clear primaries and 3 clear nodes, over 11 and 4 dogs respectively.")

# --- what one dose of it costs, from the SAME TABLE, by grade and by dose (Tables 2a and 2b) ------------------------
# The table counts EVENTS by grade, not dogs, so a dog with two markers raised cannot be told from two dogs. Charged
# at the larger reading, and the liver's two markers are filed as alternative estimates of one event so the ledger
# takes their maximum rather than adding them.
_frac("kit_antibody_marrow_grade_three_or_worse", 2, 7, "london2017", "grade 3 or worse laboratory value, reversible",
      note="Both at 10 mg/kg once (one grade 3 thrombocytopenia, one grade 3 neutropenia); NO grade 3 or worse "
           "cytopenia in the 4 dogs given 10 mg/kg twice. Reversible, between 7 and 14 days after dosing.")
_frac("kit_antibody_liver_grade_three_or_worse", 2, 7, "london2017", "grade 3 or worse laboratory value, reversible",
      note="AST, the marker with the most grade 3-or-worse events at 10 mg/kg (one grade 3 at one dose, one grade 4 "
           "at two). The authors call the transaminase rises sporadic, subclinical and not dose-dependent, and note "
           "steroids and comorbidity could have contributed, so this charge is an over-reading in the safe direction.")
_frac("kit_antibody_liver_grade_three_alternative_marker", 1, 7, "london2017", "grade 3 or worse laboratory value, reversible",
      note="ALT grade 3, one event. An ALTERNATIVE ESTIMATE of the same liver injury, not a second event.")
_frac("kit_antibody_hypersensitivity_on_a_second_dose", 2, 7, "london2017", "severe clinical event",
      note="Both on the SECOND infusion, in the two-dose arms, with anti-drug antibodies present. This is why the "
           "schedule is one dose, so it is recorded and NOT charged against a single-dose programme. Both dogs "
           "recovered fully after the drug was stopped.")
_frac("kit_antibody_death_attributed_to_treatment", 0, 13, "london2017", "death attributed to the treatment",
      note="No death at any of the three dose levels or either schedule, over the whole toxicity population. A count "
           "of zero over 13 dogs is a posterior, not a zero, and the gate reads it as one.")

# --- local agents --------------------------------------------------------------------------------------------------------
_frac("injected_agent_complete_response_one_dose", 61, 81, "deridder2021", _CR, _R,
      note="Randomised against untreated control (2 of 42 cleared without treatment). Count reconstructed from 75% of 81.")
_frac("injected_agent_control_complete_response", 2, 42, "deridder2021", _CR, _R)
_frac("injected_agent_site_clear_at_one_year_trial", 57, 64, "jones2021",
      "share of treated sites still clear at twelve months, among those that had cleared", _R,
      note="21 of the 85 that cleared were lost to follow-up; all 7 recurrences came within six months.")
measured("injected_agent_site_clear_at_one_year_field", 0.64, _R, "musser2024",
         kind="share of treated sites still clear at twelve months, among those with data", n=88,
         note="Everyday use, mostly low-grade limb tumours. Lower than the trial's 89% for the same drug.")
_frac("electrochemotherapy_complete_response_low_grade", 27, 27, "ojeda2026", _CR, _R)
_frac("electrochemotherapy_complete_response_high_grade", 5, 12, "ojeda2026", _CR, _R,
      note="THE ABSTRACT DISAGREES WITH ITSELF: it prints '45% (5/12)', but 5 of 12 is 42%, and its overall figure "
           "(79% of 39 tumours, which is 31) leaves only 4 of 12 once the 27 low-grade tumours are counted. The "
           "printed count is stored; the truth lies between 33% and 45%, inside this figure's own spread.")
_frac("electrochemotherapy_interleukin12_cells_drastically_reduced", 7, 11, "salvadori2017",
      "share of tumours in which tumour cells were drastically reduced at four to eight weeks", _R)
_frac("coarse_radiation_toceranib_prednisone_response", 13, 17, "carlsten2012", _RESP, _R,
      note="24 Gy in three or four fractions with the kinase inhibitor and the steroid; 10 complete.")
_frac("coarse_radiation_toceranib_prednisone_complete_response", 10, 17, "carlsten2012", _CR, _R)
_frac("sendai_virus_complete_response", 5, 6, "ilyinskaya2018", _CR, _R,
      note="Six dogs, uncontrolled; 3 of the 5 also had surgery. The dog that did not clear had the most advanced disease.")

# --- exposure -------------------------------------------------------------------------------------------------------------
measured("toceranib_plasma_ng_ml_needed", 40.0, Q.CONCENTRATION_NG_ML, "bernabe2013",
         kind="plasma level associated with the target being switched off",
         note="Target switched off in tumour tissue was seen at levels as low as 30 ng/mL.")
_PK_TRANSFER = ("Plasma level is set by absorption and clearance, which belong to the dog and the drug, not to the "
                "tumour type. Not shown equal in dogs with this disease, whose gut the disease itself injures, so "
                "the direction is left open.")
transferred("toceranib_plasma_ng_ml_label_dose_low_end", 30.0, Q.CONCENTRATION_NG_ML, "bernabe2013",
            from_population=_OTHER_TUMOUR_DOG, direction="either way", justification=_PK_TRANSFER,
            kind="lower end of the plasma range at the label dose",
            note="Range 30 to 180 ng/mL at 3.25 mg/kg: the bottom of the range sits at the threshold.")
transferred("toceranib_plasma_ng_ml_label_dose_high_end", 180.0, Q.CONCENTRATION_NG_ML, "bernabe2013",
            from_population=_OTHER_TUMOUR_DOG, direction="either way", justification=_PK_TRANSFER,
            kind="upper end of the plasma range at the label dose")
transferred("toceranib_plasma_ng_ml_reduced_dose", 110.0, Q.CONCENTRATION_NG_ML, "bernabe2013",
            from_population=_OTHER_TUMOUR_DOG, direction="either way", justification=_PK_TRANSFER,
            kind="plasma level six to eight hours after a dose of 2.4 to 2.9 mg/kg", n=40, lo=100.0, hi=120.0,
            shape="uniform", note="Published as 100 to 120 ng/mL, in 40 dogs with tumours other than this one.")
_frac("toceranib_dose_changed_label_dose", 70, 145, "bernabe2013",
      "share of dogs needing a dose reduction or a break", Q.EVENT_FRACTION,
      note="Published as 48.3% in the field study at the label dose; count reconstructed from 145 dogs.")
transferred("toceranib_dose_changed_reduced_dose", 8 / 40, Q.EVENT_FRACTION, "bernabe2013",
            from_population=_OTHER_TUMOUR_DOG, direction="floor", k=8, n=40,
            kind="share of dogs needing a dose reduction or a break",
            justification="Dogs with other tumours, all on an acid blocker. A dog with this disease also carries "
                          "histamine-driven gut injury, so its rate at the same dose can only be the same or higher.")
measured("vinblastine_dose_with_toceranib_mg_m2", 1.6, Q.RATIO, "robat2012",
         kind="highest tolerated vinblastine dose when given with the kinase inhibitor",
         note="Every two weeks; more than a 50% cut in dose intensity, limited by neutropenia.")


# ======================================================================================================================
# D. WHAT EACH TREATMENT, AND THE DISEASE ITSELF, DOES TO THE DOG
#    Every harm carries its own count and denominator, and its `kind` says WHAT THE EVENT IS. A death, an organ
#    failure, a reversible laboratory change and an endoscopic lesion with no signs are not the same event and are
#    never added together. `harm.py` attaches the organ injured and who owns the harm.
# ======================================================================================================================
_E = Q.EVENT_FRACTION

# --- vinblastine: the one agent with a measured dose-response for harm in this disease -------------------------------
_frac("vinblastine_severe_event_requiring_discontinuation", 2, 41, "thamm1999", _E,
      note="Any adverse event in 8 of 41; two were severe enough to stop treatment.")
_frac("vinblastine_grade_three_or_four_at_2_0", 0, 7, "vickery2008", _E,
      note="24 dogs across four dose levels; the paper reports no grade 3 or 4 event at 2 or 2.33 mg/m2. The "
           "per-level denominators are reconstructed as even sixths and are the weakest part of this row.")
_frac("vinblastine_grade_three_or_four_at_2_67", 2, 21, "vickery2008", _E,
      note="Published as 9.5% of treatments at 2.67 mg/m2.")
_frac("vinblastine_grade_three_or_four_at_3_0", 1, 17, "vickery2008", _E,
      note="Published as 5.9% of treatments at 3 mg/m2. NOT monotonic with dose, which is what a small denominator "
           "looks like; the model must not read a fall in harm with a rise in dose.")
_frac("vinblastine_febrile_neutropenia_with_lomustine", 2, 25, "rassnick2010", _E,
      note="Published as 8% of vinblastine administrations in the alternating protocol.")

# --- lomustine: the harm that is a death, kept apart from the harm that is a laboratory change -----------------------
_frac("lomustine_liver_injury", 11, 179, "kristal2004", _E,
      note="Cumulative-dose related, detected a median of 11 weeks after the last dose, and irreversible.")
_frac("lomustine_death_from_liver_failure", 7, 179, "kristal2004", _E,
      note="PUT DOWN for progressive liver failure. This is a DEATH and is the only figure in this registry that may "
           "enter a mortality ledger for this drug. Dogs with many tumour types, not this disease alone.")
_frac("lomustine_stopped_for_liver_injury_randomised", 27, 82, "vail2012", _E,
      note="A blinded randomised trial in THIS disease: one dog in three could not continue. Five times the rate of "
           "the earlier series, and the two are kept side by side rather than averaged.")
_frac("paclitaxel_stopped_for_liver_injury_randomised", 3, 170, "vail2012", _E)
_frac("lomustine_persistent_liver_enzyme_rise", 2, 25, "rassnick2010", _E,
      note="Published as 9% in the alternating protocol; a laboratory change, not an injury.")

# --- the licensed kinase inhibitors ----------------------------------------------------------------------------------
_frac("toceranib_grade_three_or_four_diarrhoea_label_dose", 10, 145, "london2009", _E,
      note="Published as 6.9% at 3.25 mg/kg.")
_frac("toceranib_grade_three_or_four_vomiting_label_dose", 13, 145, "london2009", _E, note="Published as 9.2%.")
_frac("toceranib_grade_three_or_four_anorexia_label_dose", 9, 145, "london2009", _E, note="Published as 6.2%.")
transferred("toceranib_any_grade_three_or_four_reduced_dose", 4 / 40, _E, "bernabe2013",
            from_population=_OTHER_TUMOUR_DOG, direction="floor", k=4, n=40,
            kind="share of dogs with any severe adverse event",
            justification="Dogs with tumours other than this one, all on an acid blocker. A dog with this disease "
                          "carries histamine-driven gut injury on top, so its rate can only be the same or higher. "
                          "One of these four dogs accounted for three of the nine severe events.")
transferred("toceranib_grade_three_or_four_gut_event_reduced_dose", 0 / 40, _E, "bernabe2013",
            from_population=_OTHER_TUMOUR_DOG, direction="floor", k=0, n=40,
            kind="share of dogs with a severe gut event",
            justification="As above. A count of zero in 40 is not a rate of zero: the registry draws it from its own "
                          "posterior, whose upper end is about one dog in fourteen.")
_frac("masitinib_any_adverse_event", 25, 39, "grant2016", _E,
      note="Liver enzyme rise in 9 and vomiting in 6 were the commonest.")
_frac("masitinib_liver_enzyme_rise", 9, 39, "grant2016", _E, note="A laboratory change, not an injury.")
_frac("masitinib_vomiting", 6, 39, "grant2016", _E,
      note="THE NUMBER WAS IN A NOTE AND NO HARM ROW READ IT. It sat inside the note on "
           "`masitinib_any_adverse_event` (25 of 39), which is itself charged nowhere because charging a pooled "
           "any-event figure whole would double-count the liver row. The grade IS NOT REPORTED, so unlike "
           "toceranib -- whose gut rows are keyed on the grade three or four subset -- there is no severe subset "
           "to take. It is therefore charged WHOLE as a severe clinical event and labelled a CEILING on the "
           "severe share, which is the reading that errs against the programme. The agent it belongs to is the "
           "one that takes the blood-borne cell past the bar in a lesion-bearing dog, so it is the last agent "
           "that should enter the budget free.")
transferred("masitinib_protein_losing_kidney_change", 4 / 22, _E, "kuijlaars2021",
            from_population=_OTHER_TUMOUR_DOG, direction="either way", k=4, n=22,
            kind="share of dogs that became protein-losing",
            justification="28 tumour-bearing dogs of mixed type; this disease is among those treated with this drug, "
                          "but the series does not break the count down by tumour.",
            note="Every case appeared within one month. No dog became azotaemic, developed fluid retention or died "
                 "of it, and both dogs taken off the drug improved. A REVERSIBLE kidney change, never a death.")

# --- the steroid, the antibody and the local agents -------------------------------------------------------------------
transferred("prednisone_endoscopic_ulcer", 4 / 6, _E, "whittemore2019",
            from_population=_HEALTHY_DOG, direction="floor", k=4, n=6,
            kind="share of dogs with a stomach or duodenal ulcer seen at endoscopy",
            justification="HEALTHY dogs given 2 mg/kg daily for 28 days. A dog with this disease has histamine "
                          "driving acid on top of the steroid, so the healthy rate is a floor.",
            note="NOT A BLEED AND NOT A DEATH: none of the 12 dogs on prednisone showed any clinical sign of "
                 "gastrointestinal bleeding. The event is an endoscopic lesion, and is charged as one.")
_frac("checkpoint_antibody_serious_event", 3, 51, "chon2026", _E,
      note="Anaphylaxis, low blood pressure and bleeding into the tumour, across all tumour types in the trial.")
_frac("checkpoint_antibody_with_radiation_severe_event", 5, 18, "martin2026", _E,
      note="Seven of the 18 dogs had an adverse event attributed to the antibody; five reached grade 3. Radiation "
           "events were all grade 1.")
_frac("injected_agent_wound_needing_intervention", 5, 117, "reddell2021", _E,
      note="The wound left when the tumour sloughs is expected, not an adverse event: it appears between days 3 and "
           "14 and heals by second intention in 28 to 42 days. Five of 117 dogs needed anything done to it.")
transferred("injected_agent_serious_event_human", 2 / 22, _E, "panizza2019",
            from_population=_HUMAN, direction="either way", k=2, n=22,
            kind="share of patients with a serious adverse event",
            justification="First-in-human dose escalation of the same molecule by the same route. Carried because "
                          "the canine trials report no serious-event count at all. Both events (airway obstruction, "
                          "blood infection) followed injection of head and neck tumours, so the figure is about "
                          "WHERE it was injected as much as the drug.",
            note="An injection-site reaction occurred in every tumour at every dose, including the lowest.")
transferred("electrochemotherapy_serious_event", 2 / 21, _E, "rangel2023",
            from_population=_OTHER_TUMOUR_DOG, direction="either way", k=2, n=21,
            kind="share of dogs with a serious adverse event",
            justification="Dogs with bladder cancer, treated through the bladder wall with intravenous drug. The "
                          "serious events were narrowing of the ureters, which is a property of that site and not of "
                          "the technique, so the direction cannot be signed for skin treatment.",
            note="No deaths during or immediately after treatment; mild events in 19 of 21.")
_frac("radiation_severe_late_toxicity", 6, 302, "mason2021", _E,
      note="Published as 1.9%, occurring years after treatment. Mild late change was common in both schedules. The "
           "count of 6 is reconstructed from the percentage.")

# --- the operations: charged like a drug, because a local route is not a free dose increase ----------------------------
_frac("wound_complication_after_excision", 28, 209, "iodence2021", _E,
      note="More likely when chemotherapy was given within 30 days of surgery; steroids were not associated.")
transferred("node_removal_complication_after_surgery", 32 / 140, _E, "ciammaichella2025",
            from_population=_OTHER_TUMOUR_DOG, direction="either way", k=32, n=140,
            kind="share of node removals with a complication afterwards",
            justification="127 dogs with skin and subcutaneous cancers, of which this disease is the commonest; the "
                          "series does not break the count down by tumour. Deep pelvic nodes 11 of 27, throat nodes "
                          "7 of 27, armpit nodes 14 of 86, so the site matters more than the tumour.",
            note="Three of 140 had a complication during the operation and no death was reported.")
transferred("deep_pelvic_node_removal_death", 1 / 136, _E, "huerta2022",
            from_population=_OTHER_TUMOUR_DOG, direction="ceiling", k=1, n=136,
            kind="share of deep pelvic node removals ending in death",
            justification="A different tumour, and every node removed was enlarged and known to be involved. A "
                          "mapped node of normal size in this disease is a smaller operation, so this is a CEILING.",
            note="Bleeding in 24 of 136 with 11 transfused, and partial hind-limb paralysis in 4.")
transferred("anaesthetic_death_healthy_dog", 0.0005, _E, "brodbelt2008",
            from_population=_HEALTHY_DOG, direction="either way", kind="share of anaesthetics ending in death", n=98036,
            justification="98,036 dogs across 117 practices, stratified by physical status. A dog with a skin tumour "
                          "and no other illness is in the healthy band; the overall figure of 0.17% is not, because "
                          "it averages in sick dogs.",
            note="The project assumes an otherwise healthy dog, so the healthy band is used as a DERIVATION from the "
                 "stratified cohort, not as a discount applied to the overall rate.")
transferred("anaesthetic_death_sick_dog", 0.0133, _E, "brodbelt2008",
            from_population=_ANY_DOG, direction="either way", kind="share of anaesthetics ending in death", n=98036,
            justification="The other end of the same stratification, for a dog whose disease has reached the stage "
                          "of systemic illness. Kept so that the assumption of a healthy dog is visible as a choice "
                          "between two measured bands rather than as a single population average.")


# ======================================================================================================================
# E. GROWTH, BURDEN, AND WHAT HAPPENS UNDER STANDARD CARE
#    NO SERIAL-IMAGING DOUBLING TIME EXISTS FOR THIS DISEASE IN DOGS (searched; see MAST_CELL_STATUS.md). The growth
#    bar is therefore derived two ways that must agree: forward from the mitotic count, and backward from survival.
# ======================================================================================================================
measured("mitotic_count_threshold_per_ten_fields", 5.0, Q.COUNT_PER_FIELD, "romansik2007",
         kind="mitoses per ten fields at 400x (2.7 mm2) that splits survival", n=148,
         note="Below it median survival was 70 months; above it, 2 months, whatever the grade.")
measured("survival_months_low_mitotic_count", 70.0, Q.DAYS, "romansik2007",
         kind="median survival in months at five or fewer mitoses per ten fields", n=148,
         note="Stored in months, as published. The unit is named in the kind so nothing reads it as days.")
measured("survival_months_high_mitotic_count", 2.0, Q.DAYS, "romansik2007",
         kind="median survival in months above five mitoses per ten fields", n=148)
_frac("high_mitotic_count_sensitivity_for_tumour_death", 12, 37, "vanlelyveld2015",
      "share of dogs that died of the tumour whose count was above five", Q.EVENT_FRACTION,
      note="Published as 32.4% of the 37 dogs that died of the tumour. So two thirds of the dogs this disease kills "
           "have a LOW mitotic count: the threshold is specific, not sensitive, and a programme de-escalated on a "
           "low count fails most of the dogs that die.")
_frac("high_mitotic_count_specificity_for_tumour_death", 120, 125, "vanlelyveld2015",
      "share of dogs that did not die of the tumour whose count was five or below", Q.EVENT_FRACTION,
      note="Published as 96.0%; denominators reconstructed from 162 dogs and 37 tumour deaths.")
_frac("mitotic_count_two_or_more_sensitivity", 28, 37, "vanlelyveld2015",
      "share of dogs that died of the tumour whose count was two or more", Q.EVENT_FRACTION,
      note="Published as 75.7%. A three-tier count separates better than the single threshold at five.")
_frac("high_proliferation_index_sensitivity", 32, 37, "vanlelyveld2015",
      "share of dogs that died of the tumour with a high proliferation index", Q.EVENT_FRACTION,
      note="Published as 86.5%, with specificity 57.9%. The index separates survival WITHIN the low-mitotic group "
           "and not within the high one, so it is the second axis only where the first is uninformative.")
measured("proliferation_index_threshold", 1.8, Q.RATIO, "scase2006",
         kind="proliferation index that splits survival within the middle grade", n=121)
measured("survival_days_middle_grade_high_proliferation", 395.0, Q.DAYS, "scase2006",
         kind="median survival above that index", n=121,
         note="Below the index, three-year survival was 0.77 and the median was not reached.")

# --- what happens under standard care, by stratum. These are the comparator the programme must beat. -----------------
_S = Q.SURVIVAL_FRACTION
measured("standard_care_survival_days_high_grade_stage_one", 1046.0, Q.DAYS, "moore2020",
         kind="median survival after excision alone, high grade with no spread found", n=49,
         note="One-year survival 79.3%, two-year 72.9%; adjuvant drugs made no difference to it. This is the "
              "comparator that makes high-grade stage-one disease HARD to improve on, and it contradicts the "
              "two-tier grading paper's 'under four months' for high grade, which was not stage-restricted.")
_frac("standard_care_tumour_death_high_grade_stage_one", 14, 20, "moore2020",
      "share of known causes of death that were the tumour", Q.EVENT_FRACTION)
measured("standard_care_one_year_survival_low_grade", 0.94, _S, "sabattini2015",
         kind="one-year survival of re-graded low-grade tumours", n=71)
measured("standard_care_one_year_survival_high_grade", 0.46, _S, "sabattini2015",
         kind="one-year survival of re-graded high-grade tumours", n=12)
measured("standard_care_survival_days_high_grade_with_nodal_spread", 371.0, Q.DAYS, "chalfon2022",
         kind="median survival with the node removed and drugs given", n=31,
         note="Without removing the involved node: 250 days (n=18), with time to progression 150 against 229 days.")
measured("standard_care_survival_days_high_grade_nodal_spread_no_lymphadenectomy", 250.0, Q.DAYS, "chalfon2022",
         kind="median survival with the involved node left in place and drugs given", n=18)
measured("standard_care_survival_days_stage_four", 110.0, Q.DAYS, "pizzoni2018",
         kind="median survival with spread beyond the regional node", n=45,
         note="Independent of grade, site and KIT status. Prospective. 41 of the 45 also had regional nodal spread.")
measured("standard_care_time_to_progression_days_high_grade_metastatic_node", 214.0, Q.DAYS, "guerra2022",
         kind="median time to progression, node removed and drugs given, high grade", n=26,
         note="Median survival 545 days. In the 34 low-grade dogs of the same series it was not reached.")
measured("standard_care_survival_days_unresectable_on_masitinib", 617.0, Q.DAYS, "hahn2010",
         kind="median survival of dogs with unresectable tumour on the drug", n=106,
         note="Against 322 days on placebo (n=26). The comparator for gross disease that cannot be cut out.")
measured("standard_care_survival_days_unresectable_on_placebo", 322.0, Q.DAYS, "hahn2010",
         kind="median survival of dogs with unresectable tumour on placebo", n=26)
measured("standard_care_disease_free_days_high_risk_adjuvant", 1305.0, Q.DAYS, "thamm2006",
         kind="median disease-free interval after excision with adjuvant steroid and vinblastine", n=61,
         note="65% alive at three years; of the high-risk middle-grade dogs, all were.")


# ======================================================================================================================
# F. THE INPUTS A DERIVATION NEEDS, AND THE PROJECT'S OWN CONVENTIONS
#    Priors here are NOT facts about this disease. Each says what it is and where its bounds come from, and each is
#    swept. Conventions are choices this project makes and are marked as such so they are never read as evidence.
# ======================================================================================================================
prior("tumour_cells_in_ten_high_power_fields", 6.0e3, 2.4e4, Q.LOG10_CELLS, shape="loguniform",
      kind="number of tumour cell profiles a pathologist sees in ten fields at 400x (2.7 square millimetres)",
      central=1.2e4,
      basis="Ten fields at 400x cover 2.7 square millimetres (the area this disease's mitotic count is defined "
            "over). A round-cell tumour of this kind is densely cellular, with nuclei about 10 to 20 micrometres "
            "across, giving roughly 2,500 to 10,000 cell profiles per square millimetre. The bounds are that range "
            "over that area. It is a geometric estimate, not a count anyone published for this tumour.",
      sources=("romansik2007",))
prior("hours_a_cell_spends_visibly_in_mitosis", 0.5, 1.5, Q.DAYS, shape="uniform",
      kind="hours during which a dividing cell is recognisable as a mitotic figure", central=1.0,
      basis="The standard cytological figure for mammalian cells, used because a mitotic count is a snapshot and "
            "converting it to a rate needs the length of the window it samples. Not measured in this tumour.")
prior("growth_fraction", 0.3, 1.0, Q.RATIO, shape="uniform", kind="share of tumour cells that are in the cycle at all",
      central=0.6,
      basis="Bounded below by the proliferation index measured in this tumour, which runs from near zero to tens of "
            "per cent of nuclei, and above by one. A low growth fraction makes the same mitotic count imply faster "
            "cycling in the cells that are cycling, so the direction is not flattering.",
      sources=("scase2006", "vanlelyveld2015"))
prior("cell_loss_fraction", 0.0, 0.9, Q.RATIO, shape="uniform",
      kind="share of newly born cells that die rather than add to the tumour", central=0.5,
      basis="Unmeasured in this tumour. Spans none to nine in ten, which covers every solid tumour for which it has "
            "been measured. This is the widest unknown in the growth derivation and it is swept, not chosen.")
prior("lethal_burden_log10_cells", 9.0, 12.0, Q.LOG10_CELLS, shape="uniform",
      kind="log of the tumour burden at which an untreated dog dies", central=10.5,
      basis="A kilogram of tumour is about 1e12 cells, the usual ceiling. The lower bound is set DELIBERATELY LOW "
            "for this disease and that is a mechanistic claim, not a hedge: a dog here can die of what the cells "
            "RELEASE (ulcer, collapse, clotting failure) or of where a modest mass sits, well before mass alone "
            "would kill it. Plasma histamine is raised whatever the stage, grade or size.",
      sources=("fox1990", "okeefe1987"))
prior("burden_at_presentation_log10_cells", 7.5, 10.0, Q.LOG10_CELLS, shape="uniform",
      kind="log of the tumour burden when a skin mass is first noticed", central=9.0,
      basis="A tumour of median volume about 5 cubic centimetres at treatment in the electric-pulse series, at "
            "roughly 1e8 to 1e9 cells per cubic centimetre. The project assumes early detection, so the lower end "
            "is the one the programme is designed for.",
      sources=("ojeda2026", "musser2024"))
prior("residual_burden_after_complete_excision_log10_cells", 0.0, 6.0, Q.LOG10_CELLS, shape="uniform",
      kind="log of the tumour cells left behind when the pathologist calls the margins clean", central=3.0,
      basis="Bounded below by none and above by what the bed-recurrence rates imply: high-grade tumours cut out "
            "completely regrew in 14 of 39 whatever the margin width, so the residual is often not zero and is not "
            "a function of margin width.",
      sources=("donnelly2015",))

convention("whole_course_organ_budget", 0.33,
           why="The share of one organ's tolerance a whole course of treatment may consume. Carried across every "
               "line in this project, over the WHOLE course rather than per phase, because a dog does not get a "
               "fresh organ between phases. A project choice, not a measurement.")
convention("mortality_horizons_days_longest", 3650.0,
           why="Ten years, the durability the user asked for. Net survival is compared at 30, 60, 90, 180, 365 and "
               "3,650 days, because mortality from treatment is front-loaded and a comparison made only at the end "
               "misses a programme that is behind for the first three months.", quantity=Quantity.DAYS)
convention("chance_constraint_quantile", 0.90,
           why="Every load enters the dose optimisation at the 90th percentile of its own posterior, not at its "
               "central estimate, because maximising at central estimates parks the answer on the constraint.")
convention("class_assumption_events_at_maximum_tolerated_dose", 1.0,
           why="Where no safety figure exists in any species, the drug class is charged one serious event in six "
               "dogs per cycle at its maximum tolerated dose, which is what the standard dose-finding rule means. "
               "Labelled a class assumption in code and never a measurement.")
convention("class_assumption_denominator", 6.0,
           why="The denominator of the rule above.")

# --- turning a published response rate into logs of kill ---------------------------------------------------------
prior("logs_of_kill_for_a_complete_response", 1.3, 3.0, Q.LOG10_KILL, shape="uniform",
      kind="logs of tumour cells removed when a mass becomes undetectable", central=2.0,
      basis="GEOMETRY, not assertion. A skin tumour of this disease is a palpable mass of roughly 1 to 3 "
            "centimetres, which at about 1e8 to 1e9 cells per cubic centimetre is between 1e8 and 1e10 cells. A "
            "complete response means nothing is palpable, which is about a 2-millimetre residue, so the lower bound "
            "is the ratio of those volumes. The upper bound allows the response to be deeper than the examination "
            "can see. A complete response is NEVER read as clearance: the bed-recurrence rates say otherwise.",
      sources=("ojeda2026", "deridder2021"))
prior("logs_of_kill_for_a_partial_response", 0.3, 0.8, Q.LOG10_KILL, shape="uniform",
      kind="logs of tumour cells removed when a mass shrinks but does not disappear", central=0.46,
      basis="The response criteria these trials use call a 30% fall in diameter a partial response, which is a fall "
            "to 0.34 of the volume, or 0.46 logs. The bounds span a 20% to a 60% fall in diameter.",
      sources=("london2009", "weishaar2018"))
prior("logs_of_kill_for_stable_disease", 0.0, 0.3, Q.LOG10_KILL, shape="uniform",
      kind="logs of tumour cells removed when a mass neither grows nor shrinks", central=0.1,
      basis="Bounded below by none. Stable disease in a growing tumour means the treatment is matching growth, "
            "which is a real effect, but it is not a log of kill and is bounded close to zero.")


# ---------------------------------------------------------------------------------------------------------------
# G. Two conventions the closure test needs. Both are stated choices, not measurements, and the bar is swept.
# ---------------------------------------------------------------------------------------------------------------
convention("days_per_year_convention", 365.25, quantity=Quantity.DAYS,
           why="arithmetic only; it turns days into the years the goal is stated in")

prior("durability_bar_chance_of_no_survivor", 0.80, 0.95, Quantity.SURVIVAL_FRACTION, central=0.90,
      shape="uniform",
      kind="the chance of leaving no founder cell at which a site counts as closed",
      basis="A stated bar, swept, not a measurement. It sits where it does because of an arithmetic this model "
            "computes rather than asserts: at the line's growth rate one surviving cell reaches a lethal burden in "
            "about two and a half years, inside the ten-year goal, so the goal IS 'no survivor' and the bar is only "
            "how sure of that we insist on being. Below 0.80 it stops meaning ten years; above 0.95 it asks for a "
            "certainty no cohort in this disease could confirm.")

prior("disease_share_early_detection", 0.05, 0.20, Quantity.EVENT_FRACTION, central=0.10, shape="uniform",
      kind="the share of the disease's own harm that is already running in an early-detected dog",
      basis="Wes's standing criterion is 'assuming early detection', and the harm figures this line carries for "
            "the disease itself were measured in dogs with systemic disease at the end of life: ulcers in 4 of 16, "
            "clotting abnormalities in 3 of 5, low platelets, a swollen gut. Charging those at full rate to a dog "
            "with a skin lump that was caught early would spend the budget before any treatment acted. The share "
            "is swept, and the verdict is reported at each end: the dog has a mast cell tumour and therefore some "
            "degranulation, but not the end-stage picture those cohorts were drawn from.")


# ---------------------------------------------------------------------------------------------------------------
# H. The two sites the first conjunction could not reach, after their measurable proxies were searched (rule 14).
# ---------------------------------------------------------------------------------------------------------------
_frac("spinal_lesions_outside_the_dura", 4, 4, "moore2017spine",
      kind="share of canine spinal mast cell tumours sitting outside the dura",
      note="THE SITE WAS MISCLASSIFIED, and the mistake was mine: 'spinal cord' was read as a compartment behind a "
           "barrier because of what the words describe, not because of where this disease sits. All four reported "
           "canine spinal tumours of this kind were EXTRADURAL -- two distinct epidural masses, one invading from "
           "the paravertebral muscle, one in bone. An epidural mass lies outside the dura, fed by the internal "
           "vertebral venous plexus, so the barrier is between it and the cord rather than between it and the "
           "blood: pharmacologically it is perfused soft tissue. The outcome in the same paper agrees -- the dog "
           "with a primary low-grade epidural tumour was clinically normal FOUR YEARS after surgery with "
           "adjunctive lomustine, which is a systemic drug working at a site I had marked unreachable.")

transferred("aqueous_humour_to_plasma_fraction", 0.30, Q.RATIO, "lemetayer2015",
            from_population=_HEALTHY_DOG, direction="ceiling",
            kind="the share of the plasma concentration a small molecule reaches in the front of the eye",
            justification="Measured in the compartment at issue, in the dog, which outranks any inference into it. "
                          "Voriconazole in five healthy dogs: cerebrospinal fluid, aqueous humour and synovial "
                          "fluid all came in at 13-30% of the concurrent plasma concentration, and the top of that "
                          "range is taken. The comparison that makes it transferable, written out as rule 15 "
                          "requires: the plasma figure is TOTAL and voriconazole is about half bound, while aqueous "
                          "humour is protein-poor, so 13-30% of total plasma is close to the unbound plasma "
                          "concentration itself. That is a statement about the BARRIER rather than about "
                          "voriconazole -- it passes a small unbound molecule at roughly the free fraction and is "
                          "not a sanctuary. DIRECTION, a ceiling, for three reasons that push the same way: "
                          "voriconazole is small (349 Da) where the kinase inhibitors are larger, it is not a "
                          "strong substrate of the pumps at this barrier, and the eyes measured were healthy. What "
                          "is transferred is REACH, never kill. It does not transfer to an antibody at all: a 150 "
                          "kDa protein does not cross an intact blood-aqueous barrier, so the catalogue's two "
                          "antibodies are excluded from this site rather than discounted.")

_frac("severe_ocular_injury_globe_in_the_beam", 17, 29, "roberts1987",
      kind="share of dogs with severe eye injury after the globe sat in a radiation field",
      note="29 dogs irradiated for nasal and paranasal tumours with the globe inside the entry or exit portal at "
           "3,680-5,000 cGy: severe reactions in 17, mild in 5, none in 7. Severe keratitis 41%, cataract 28%, dry "
           "eye 24%. The authors are explicit that the complications were not life threatening but threatened "
           "vision. So this is charged to the EYE and never to survival -- sight loss is not death, which is the "
           "same split the histiocyte line made for injections into the eye. It matters here because Wes has ruled "
           "out removing the eye, and blinding six dogs in ten to sterilise the front chamber is the same trade "
           "made by a slower route.")

transferred("late_myelopathy_after_a_spinal_field", 0.041, Q.EVENT_FRACTION, "meier2019",
            from_population=_OTHER_TUMOUR_DOG, direction="floor", lo=0.021, hi=0.252, shape="uniform",
            kind="chance of late injury to the cord when a radiation field covers it",
            justification="Eighteen dogs planned for pelvic radiation, with the cord inside the field: median "
                          "computed risk of late myelopathy 4.1% (95% CI 2.1-25.2) and of myelonecrosis 5.6%, and "
                          "8 of the 18 came out at 5% or more. TWO THINGS KEEP THIS HONEST. It is a dose-volume "
                          "MODEL output and not an observed count, so it is graded TRANSFERRED and never "
                          "MEASURED. And the direction is a FLOOR: that cord dose was incidental to a pelvic "
                          "target, whereas a field aimed at an epidural or intradural tumour puts the cord in the "
                          "high-dose volume on purpose, which can only raise it. The published range is carried as "
                          "the spread rather than the median alone.")

# ---------------------------------------------------------------------------------------------------------------
# I. THE KILLING MECHANISM THE ESCAPE LEDGER HAD NO ROUTE AGAINST. Checked after the same hole was found on two
# other lines independently; it was here too. The ledger carried five immune routes, every one of them about T
# cells or about an antibody's target, and nothing at all about the INNATE killing arm -- no natural-killer route
# and no antibody-dependent cellular cytotoxicity route. That matters twice over. The anti-KIT antibody's effect
# in dogs is plausibly carried by innate effectors, so its only listed escape covered one of two ways to defeat
# it; and losing surface antigens, which the ledger lists as an escape from T cells, is the very thing that
# INVITES natural-killer killing, so that route was credited with more reach than it has.
# ---------------------------------------------------------------------------------------------------------------
transferred("innate_effector_populations_reduced", 1 / 1, Q.FRACTION_OF_CASES, "hindriks2026",
            from_population=_OTHER_TUMOUR_DOG, direction="either way", kind="existence", k=1, n=1,
            justification="Spectral flow cytometry of canine tumours found more regulatory T cells, exhausted "
                          "PD-1-positive T cells and FEWER cytotoxic CD8 and natural-killer-T cells inside the "
                          "tumour than in blood or resident tissue. The headline disease is oral melanoma, but the "
                          "authors report the same pattern in the other solid tumours they ran, A MAST CELL TUMOUR "
                          "AMONG THEM. One tumour of this disease, so it establishes that the mechanism is "
                          "PRESENT and is never read as a prevalence.")

transferred("metastasis_free_six_months_radiation_and_natural_killer_cells", 5 / 10, Q.EVENT_FRACTION,
            "canter2017", from_population=_OTHER_TUMOUR_DOG, direction="either way", k=5, n=10,
            kind="share of dogs free of metastasis six months after focal radiation with natural killer cells",
            justification="A first-in-dog trial: ten dogs with spontaneous osteosarcoma given focal radiotherapy "
                          "and autologous natural killer cells into the tumour, five free of metastasis at the "
                          "six-month endpoint, suspicious lung nodules resolving in one, and one dog alive at 17.9 "
                          "months on the updated analysis. WHY THIS ONE MATTERS MORE THAN ITS SIZE: the readout is "
                          "FREEDOM FROM METASTASIS, not a response rate, so it is the only agent in this catalogue "
                          "whose depth does not pass through the response-to-logs priors that the calibration "
                          "showed to be five times too deep. The disease is osteosarcoma, so the transfer is "
                          "indirect; the mechanism is not disease-specific and the synergy is with radiation, "
                          "which this programme already contains -- radiation raised killing to about 80% at an "
                          "effector-to-target ratio of ten and increased homing into the tumour in the same work.")

prior("metastasis_free_six_months_on_radiation_alone", 0.02, 0.39, Q.EVENT_FRACTION, central=0.08, shape="uniform",
      sources=("barnard2007",),
      kind="share of dogs free of metastasis six months after palliative radiation alone, as the comparator",
      basis="The trial above has no randomised comparator, so the depth attributed to the cells depends on what "
            "radiation alone achieves in that disease. SEARCHED AGAIN AND STILL NOT FOUND as a matched figure: no "
            "cohort reports freedom from metastasis at six months after palliative radiation alone for canine "
            "appendicular osteosarcoma. What IS measurable, and what bounds this range, is the strongest local "
            "treatment there is in that disease: AMPUTATION AS SOLE TREATMENT gave a median survival of 134 days "
            "in a historical cohort of 162 dogs, and those dogs died of metastasis (Barnard 2007, "
            "doi 10.2460/javma.230.12.1877, which cites it as the comparator for its own 93-day palliative arm). "
            "An exponential through that median leaves about 39% alive at six months, and since metastasis "
            "PRECEDES death the share free of metastasis at six months is below that -- and lower again after "
            "palliative radiation, which controls the primary less well than removing the limb. SO THE DIRECTION "
            "IS SETTLED EVEN THOUGH THE NUMBER IS NOT: amputation alone is a CEILING on this comparator, which "
            "makes the kill derived from it a FLOOR on the cells' true depth. Kept as a stated range, swept, and "
            "still named as the input to source, because it sets how far the body is from closing.\n\n"
            "WHOSE MEASUREMENT EACH END IS, asked on 2026-12-31 and the answer changed the range. The ceiling was "
            "0.15 and that was NOBODY'S measurement -- not this trial's, not the amputation cohort's, not any "
            "other's. The one measured quantity in this whole argument is the amputation-alone median of 134 days "
            "in 162 dogs, which leaves about 39% alive at six months, and 0.39 is therefore the only end of this "
            "range that anyone has observed. It has been widened to it. The two arguments that push BELOW that "
            "ceiling are both sound and both unquantified: metastasis precedes death, and palliative radiation "
            "controls the primary less well than removing the limb. So the mass up near 0.39 is a place the "
            "evidence argues against but does not exclude, and a uniform sweep to the measured ceiling is the "
            "conservative reading rather than the likely one. WHAT IT COSTS: at 0.39 the cells' depth falls from "
            "0.5616 to 0.1330 logs and the worst cell from 0.6715 to 0.4122, so the old ceiling was flattering the "
            "programme by about 2.6x on this input. The floor of 0.02 is also nobody's measurement, but a lower "
            "floor makes the programme look BETTER, so holding it where it is is not self-serving and widening "
            "downward would be.")

convention("innate_endpoint_is_six_months", 182.5, quantity=Quantity.DAYS,
           why="THE ENDPOINT'S LENGTH IS A CEILING ON A DURABLE KILL, and it runs the opposite way to the "
               "comparator's. Freedom from metastasis at SIX MONTHS counts a dog whose metastasis arrives in month "
               "seven as metastasis-free, so reading that share as founder-cell clearance credits a DELAY as a "
               "KILL. In a disease whose median survival after amputation alone is 134 days, six months is a short "
               "window. This is the oral line's defect in different clothes -- it converted a progression delay "
               "into a continuous kill and over-stated an agent elevenfold -- and it is recorded here before the "
               "number is leaned on rather than after. The one dog alive at 17.9 months is the only evidence past "
               "the endpoint and it is a single dog. Net of the two directions, the derived depth is bounded below "
               "by the comparator choice and above by the endpoint's length, and the sweep spans both.")

prior("innate_function_restored_by_radiation", 0.5, 1.0, Q.RATIO, central=0.75, shape="uniform",
      kind="how much of the innate killing an escape removes is given back when radiation runs beside it",
      basis="The one structural credit in this model, and it is deliberately partial and swept rather than granted "
            "whole. In the same first-in-dog work, radiation raised natural-killer cytotoxicity against canine "
            "tumour cells in a DOSE-DEPENDENT way to about 80% at an effector-to-target ratio of ten or more, and "
            "focal radiation increased homing of transferred cells into the tumour in living dogs. So the depletion "
            "the escape describes is measured to be partly reversed by something this programme already contains. "
            "What is NOT measured is how much of it is reversed in a dog with this disease, so the share is a "
            "stated range. It is load-bearing: at the bottom of the range the body does not close and at the top it "
            "does, which is why the range is reported on the face of the verdict and why a test fails if this "
            "credit stops being consulted.")

# ---------------------------------------------------------------------------------------------------------------
# J. THE SHARPER FORM OF THE SAME AUDIT: a treatment failing WITH ITS TARGET FULLY DISPLAYED. Checking for "is
# there a natural-killer route" passes clean while the other half of the same effector arm is missing, because the
# ledger's immune routes were all about the tumour HIDING. These four are about the tumour being perfectly visible
# and nothing killing it: a shed decoy mopping up the antibody, a do-not-eat-me signal, complement regulators, and
# shed activating ligands.
# ---------------------------------------------------------------------------------------------------------------
transferred("canine_lymphoma_cured_in_mice_by_cd47_blockade", 1.0, Q.EVENT_FRACTION, "weiskopf2016",
            from_population=_OTHER_TUMOUR_DOG, direction="ceiling", kind="existence of the mechanism in the dog",
            justification="The canine CD47/SIRP-alpha axis is conserved biochemically and functionally; "
                          "high-affinity SIRP-alpha variants that antagonise CANINE CD47 were made, they drive "
                          "phagocytosis of canine cancer cells, they work as single agents in a mouse carrying "
                          "canine lymphoma, and combined with a canine anti-CD20 antibody they cured 100% of those "
                          "mice. WHAT THIS IS AND IS NOT: it establishes that the molecule exists for dogs and that "
                          "the axis is real in this species. A cure rate in a mouse carrying canine cells is NOT a "
                          "kill rate in a dog, and this line's own rule keeps an assumed rate out of the catalogue, "
                          "so the agent is reported separately and contributes nothing to any closure. A CEILING: a "
                          "xenograft has no intact immune system to suppress it and no healthy tissue competing for "
                          "the antibody.")

transferred("obatoclax_half_inhibition_canine_mast_cell_line_micromolar", 0.74, Q.RATIO, "peter2014",
            from_population=_CANINE_LINE, direction="either way",
            kind="micromolar concentration halving growth of a canine mast cell line",
            justification="Neoplastic mast cells express the survival proteins Mcl-1, Bcl-2 and Bcl-xL, which IS "
                          "the escape this programme cannot answer, and a pan-Bcl-2 blocker halved growth of the "
                          "canine mastocytoma line C2 at 0.74 micromolar, of a human mast cell leukaemia line at "
                          "0.72, and of primary human neoplastic mast cells at 0.057. Apoptosis confirmed by TUNEL "
                          "and caspase cleavage, and forcing the survival proteins back up gave partial resistance, "
                          "so the effect is on target. It also synergised with kinase inhibitors. WHY IT STILL DOES "
                          "NOT COUNT: growth inhibition in a line is not a kill per day in a dog. The number is "
                          "carried so the candidate is on the record with its own figure, and the agent's depth "
                          "stays ASSUMED and out of the catalogue.")

transferred("molecular_remission_on_a_matched_kit_inhibitor", 0.36, Q.RESPONSE_FRACTION, "deangelo2021",
            from_population=_HUMAN, direction="either way", k=19, n=53,
            kind="complete remission share in a mast cell neoplasm on an inhibitor matched to its own KIT lesion",
            justification="Advanced systemic mastocytosis on avapritinib: overall response 75% of 53, complete "
                          "remission 36%, at least half the marrow mast cells gone in 92% and serum tryptase down "
                          "in 99%, with MOLECULAR remission of the driver mutation. THE TRANSFER IS ABOUT THE AXIS "
                          "AND NOT ABOUT THE DRUG, and rule 15 is why. Avapritinib is selective for the human "
                          "activation-loop lesion D816V; canine tumours of this kind carry a juxtamembrane "
                          "duplication in exon 11, a different conformation, and nothing measures avapritinib "
                          "against it. So its POTENCY does not transfer. What transfers is that in a mast cell "
                          "neoplasm driven by KIT, an inhibitor MATCHED TO THE ACTUAL LESION cleared the driver in "
                          "a third of patients -- a clearance readout, not a shrinkage one. The canine drugs "
                          "toceranib and masitinib ARE matched to the canine lesion, and their published response "
                          "rates were measured in unselected dogs, most of whose tumours do not carry it. That "
                          "makes the catalogue's kinase depth a BLEND over a stratum, which is the next thing to "
                          "split.")

# ---------------------------------------------------------------------------
# The comparator curve, and what a radiation course actually costs in anaesthetics.
#
# Added when the net-survival gate was built. Two of these were sitting in a NOTE while nothing read them, which is
# the stated-versus-consumed defect the other lines named: the comparator's own one- and two-year points were
# written beside its median and the code was fitting an exponential instead of reading them.
#
# The third is the one that was wrong in the flattering direction. The programme charges ONE anaesthetic, and a
# canine radiation course is given under general anaesthesia once per fraction. The fraction count is taken from
# the very cohort the radiation kill is derived from, so the kill and its cost come from the same protocol.
# ---------------------------------------------------------------------------
measured("standard_care_one_year_survival_high_grade_stage_one", 0.793, _S, "moore2020",
         kind="share alive at one year after excision alone, high grade with no spread found", n=49,
         note="Published in the same cohort as the 1046-day median. Read directly rather than fitted, because an "
              "exponential through the median is not this cohort's shape.")
measured("standard_care_two_year_survival_high_grade_stage_one", 0.729, _S, "moore2020",
         kind="share alive at two years after excision alone, high grade with no spread found", n=49,
         note="The curve is nearly flat from one year to two and then falls to the median by 1046 days, so a "
              "single exponential understates this comparator early and late at once.")
measured("radiation_fractions_in_the_cohort_the_kill_comes_from", 15.0, Q.COUNT_PER_FIELD, "poirier2006",
         kind="fractions in the protocol that produced the measured bed recurrence rate", n=45,
         note="15 fractions of 3.2 Gy to 48 Gy, cobalt 60. The 24 dogs given prophylactic nodal irradiation had it "
              "inside this same course, so a bed field and a basin field are ONE plan and one set of anaesthetics, "
              "not two. Every fraction in a dog is given under general anaesthesia, which is what this count is for.")
measured("radiation_fractions_highest_grade_protocol", 18.0, Q.COUNT_PER_FIELD, "hahn2004",
         kind="fractions in the alternating-day protocol for incompletely excised highest-grade tumours", n=31,
         note="52 Gy in 18 fractions. Carried beside the 15 so the anaesthetic count can be read against the other "
              "published protocol; the 15 is used because the kill figure is derived from that cohort.")
convention("days_an_anaesthetic_course_spans", 21.0, quantity=Quantity.DAYS,
           why="A fifteen-fraction course given on weekdays runs three weeks, so the anaesthetic risk of a "
               "radiation plan is paid across three weeks and not on a single day. Stated as the schedule it is, "
               "so that the 30-day horizon sees the whole plan rather than a fraction of it.")

# --- how much of an agent's kill a route LEAVES BEHIND ------------------------------------------------------------
#
# A route in this model strikes an agent out. That is right when the mechanism is spatial (a cell outside the field
# is not partly irradiated) and wrong when the mechanism is quantitative: a pump lowers the concentration inside the
# cell and leaves the target in place. An all-or-nothing wiring is also what makes a whole class read as unable to
# close at any dose, so it decides the line's structural claim and cannot stay unexamined. Three attenuations are
# derivable here without writing a new measurement; the rest of the table stays all-or-nothing and says so.

derived("kinase_kill_left_in_a_dog_without_the_lesion", 0.4015, Q.RATIO,
        inputs=("toceranib_response_blinded", "kit_altered"), kind="share of a blended response left in the "
        "stratum the route describes",
        how="the published response is a blend over an unselected cohort, so blend = p*(rate in lesion-bearing "
            "dogs) + (1-p)*(rate in the rest); solving at the end where every responder carried the lesion gives "
            "the lesion-free floor 0.1494 against the blend 0.3721, i.e. 0.4015. Taken from toceranib because it "
            "is the lowest of the three kinase drugs (masitinib 0.9225, imatinib 0.6098), so one scalar for the "
            "class is the floor rather than an average",
        note="This is the same arithmetic strata.verdict_at_each_end already reports; nothing new is measured. It "
             "replaces striking the class out, which charged a dog without the lesion for a response rate that "
             "already contains dogs without the lesion.")

derived("barrier_kill_already_priced_by_the_reach_fraction", 1.0, Q.RATIO,
        inputs=("aqueous_humour_to_plasma_fraction",), kind="share of kill a barrier route leaves behind once the "
        "reach fraction has been applied",
        how="Agent.reach_fraction already multiplies every kill behind the barrier by the measured aqueous-to-"
            "plasma fraction for a small molecule and by zero for an antibody, so a route that also strikes those "
            "classes out charges the same barrier twice. The route therefore leaves the kill as the reach fraction "
            "left it",
        note="TWO DEFECTS, not one, and the second is the larger. (a) Behind the barrier the attenuation was "
             "applied twice, once in the reach fraction where it is measured and once by striking the class out. "
             "(b) The route was scored at EVERY site, so an antibody was being removed at the marrow, the blood "
             "and the bone -- compartments with no barrier in them -- because the dog was taken to have a lesion "
             "behind one somewhere. An antibody still works in the blood whatever is happening in the eye. Leaving "
             "the kill at the reach fraction fixes both at once: behind the barrier nothing changes, because an "
             "antibody arrives at zero there either way, and away from the barrier the route stops biting. Margins "
             "at blood-borne sites rise from 0.7186 to 0.7547 and no cell changes status.")

derived("innate_kill_measured_in_dogs_carrying_the_depletion", 1.0, Q.RATIO,
        inputs=("metastasis_free_six_months_radiation_and_natural_killer_cells",
                "innate_effector_populations_reduced"), kind="share of kill left when the route was present in the "
        "cohort the kill was measured in",
        how="the innate arm's depth is freedom from metastasis in dogs with this tumour type's own immune "
            "environment, and the flow cytometry establishing that the tumour holds fewer cytotoxic and natural-"
            "killer cells is from that same programme. An outcome measured in dogs who carried the route already "
            "contains it, so charging it again subtracts it twice",
        note="Applies only to the class whose kill is that outcome. The antibody classes the same route defeats "
             "are still struck out, because their response rates come from other cohorts and the depletion was "
             "not measured in them.")

# --- the innate arm's own harm, from the trial its kill comes from -------------------------------------------------
#
# FOUND 2026-12-31: the agent this line's whole verdict rests on was charged NOTHING, in the harm ledger and in the
# mortality ledger alike, because no figure had been looked for. A missing charge is a charge of zero, which is the
# most flattering value available. The figures were in the paper already cited for the kill -- toxicity was that
# trial's PRIMARY ENDPOINT, graded prospectively on VCOG-CTCAE v1, and reported dog by dog in its Table 2.
#
# DIRECTION, under the cross-cohort rule: the injections were into irradiated APPENDICULAR OSTEOSARCOMA, a lytic
# bone lesion with thin soft-tissue cover, and the authors note the infections arose at the NK injection site
# specifically. An irradiated skin or subcutis bed is a better wound bed than that, so these are CEILINGS for the
# use modelled here. They are charged in full regardless, because over-charging is the safe direction.
_frac_other_tumour("innate_cells_injection_site_infection_needing_surgery", 2, 10, "canter2017", "serious clinical event",
      note="Patients 5 and 6 of 10. The text confirms it: management of these infections required surgical "
           "debridement in 2 dogs, and they needed a prolonged course of antibiotics and local treatment before "
           "healing. Ceiling for a skin bed, per the direction argument above.", why="The transferred-cell trial was a first-in-dog study in canine SARCOMAS, so these counts are dogs, and dogs given this exact treatment, but not dogs with this disease. Direction is either way and not a bound: the infusion and cytokine risks are properties of the cells and the interleukin given with them and carry across directly, while the host fragility does not -- that cohort carried fracture risk and non-steroidal exposure specific to a bone tumour, which is why its two non-transfer deaths (a perforated ulcer and a pathological fracture of the tumour-bearing bone) are already outside the numerator. The injection-site figures are the weakest of the four to carry, because the injection there went into or beside a bone tumour in a limb.")
_frac_other_tumour("innate_cells_injection_site_infection_any", 3, 10, "canter2017", "clinical event of any grade",
      note="Patients 2, 5 and 6. An ALTERNATIVE ESTIMATE of the same event as the figure above, not a second event, "
           "so the ledger takes the larger of the two rather than adding them.", why="The transferred-cell trial was a first-in-dog study in canine SARCOMAS, so these counts are dogs, and dogs given this exact treatment, but not dogs with this disease. Direction is either way and not a bound: the infusion and cytokine risks are properties of the cells and the interleukin given with them and carry across directly, while the host fragility does not -- that cohort carried fracture risk and non-steroidal exposure specific to a bone tumour, which is why its two non-transfer deaths (a perforated ulcer and a pathological fracture of the tumour-bearing bone) are already outside the numerator. The injection-site figures are the weakest of the four to carry, because the injection there went into or beside a bone tumour in a limb.")
_frac_other_tumour("innate_cells_grade_three_cytokine_reaction", 1, 10, "canter2017", "serious clinical event",
      note="Patient 5: fever, chills, excessive salivation and dehydration, which the authors attribute to the "
           "recombinant interleukin-2 given with the cells rather than to the cells. It is charged to this agent "
           "anyway, because the cytokine is part of the treatment as given and the kill was measured with it.", why="The transferred-cell trial was a first-in-dog study in canine SARCOMAS, so these counts are dogs, and dogs given this exact treatment, but not dogs with this disease. Direction is either way and not a bound: the infusion and cytokine risks are properties of the cells and the interleukin given with them and carry across directly, while the host fragility does not -- that cohort carried fracture risk and non-steroidal exposure specific to a bone tumour, which is why its two non-transfer deaths (a perforated ulcer and a pathological fracture of the tumour-bearing bone) are already outside the numerator. The injection-site figures are the weakest of the four to carry, because the injection there went into or beside a bone tumour in a limb.")
_frac_other_tumour("innate_cells_death_attributed_to_treatment", 0, 10, "canter2017", "death",
      note="No death was attributed to the transfer. The two deaths from other causes were a perforated ulcer the "
           "authors attribute to non-steroidal drugs and a pathological fracture of the tumour-bearing bone. A "
           "COUNT OF ZERO IN TEN IS NOT A RATE OF ZERO: the rule-of-three bound is 3/10, so up to 30% is "
           "consistent with this series. THE LEDGER DOES NOT CARRY THAT BOUND, and this note said it did until "
           "2026-12-31 while the code never read it. What the ledger carries is the 90th percentile of this "
           "count's own Jeffreys posterior, 0.124, less than half the rule-of-three figure. Stating the harsher "
           "number while consuming the gentler one is the stated-versus-consumed defect two sibling lines found, "
           "and here it ran in the flattering direction FOR THE RECORD rather than for the programme: it made the "
           "ledger read as more conservative than it is. "
           "THE COHORT IS ALSO THE WRONG DISEASE -- see the transfer note on the grade.", why="The transferred-cell trial was a first-in-dog study in canine SARCOMAS, so these counts are dogs, and dogs given this exact treatment, but not dogs with this disease. Direction is either way and not a bound: the infusion and cytokine risks are properties of the cells and the interleukin given with them and carry across directly, while the host fragility does not -- that cohort carried fracture risk and non-steroidal exposure specific to a bone tumour, which is why its two non-transfer deaths (a perforated ulcer and a pathological fracture of the tumour-bearing bone) are already outside the numerator. The injection-site figures are the weakest of the four to carry, because the injection there went into or beside a bone tumour in a limb.")


# =====================================================================================================================
# THE THREE REMAINING KILL-CARRYING AGENTS, priced from the papers that supplied their kills. Same pattern as the
# anti-KIT antibody: every one of these figures was in a source this catalogue already cites.
# =====================================================================================================================
_frac("chlorambucil_serious_event", 0, 21, "taylor2009", "severe clinical event",
      note="'No toxicity was detected' in 21 dogs given oral chlorambucil with prednisolone for inoperable disease, "
           "and the authors' own conclusion is 'no apparent toxicity'. A zero over 21 dogs, not an absence.")
_frac("chlorambucil_death_attributed_to_treatment", 0, 21, "taylor2009",
      "death attributed to the treatment",
      note="Median survival 140 days in a cohort with gross inoperable disease, so deaths occurred; none attributed "
           "to the drug.")
_frac("virus_serious_event", 0, 6, "ilyinskaya2018", "severe clinical event",
      note="'The treatment was well tolerated, with minor transitory side effects' in six dogs. Six is the smallest "
           "denominator in the catalogue, which is why the posterior and not the zero is what the gate reads.")
_frac("virus_expected_local_reaction", 6, 6, "ilyinskaya2018", "expected local reaction",
      note="The minor transitory effects, charged beside the budget rather than into it, since the injections are "
           "intratumoral, intradermal and under the tumour bed.")
_frac("virus_death_attributed_to_treatment", 0, 6, "ilyinskaya2018", "death attributed to the treatment")

# The class assumption, written as a fact so it carries a grade and a note like every other input and cannot be
# mistaken for a measurement. Its value is the standard dose-finding rule's own rate, not a figure from any dog.
convention("class_assumption_serious_event_per_cycle", 1.0 / 6.0, quantity=Q.FRACTION_OF_CASES,
      why="CLASS ASSUMPTION. One serious event in six dogs per cycle at the maximum tolerated dose, which is what "
           "a 3+3 dose-finding rule means by tolerated. Used only where a paper yielded no event count, and it is "
           "harsher than every measured rate in this ledger, so an agent carrying it is expensive by assumption "
           "rather than by evidence -- which is the point, and must be said wherever the agent is reported.")

# What "stable disease" allows, which is the measurable proxy arrest is read through. Written here because it is an
# input to a derived growth ceiling, not a formatting choice: the response criteria these canine trials use call a
# rise of under 20% in the longest diameter stable, and volume goes as the cube of diameter.
convention("stable_disease_diameter_rise_allowed", 1.2, quantity=Q.RATIO,
           why="the response criteria these trials use (VCOG RECIST for dogs) call under a 20% rise in the longest "
               "diameter stable; cubed, it is the volume a tumour may reach and still be called stable")


# =====================================================================================================================
# THE PATHWAY BELOW KIT (Keller 2018, doi 10.1111/vco.12311). Each agent's working concentration against canine mast
# cell tumour cells, and the peak plasma concentration a clinical dose of it reaches. Registered here, not written as
# literals in the module that divides them, because they are MEASUREMENTS and the firewall was right to refuse them.
# IC50 ranges span both canine lines AND primary cells from three dogs, so the high end is the honest one to test a
# margin against.
# =====================================================================================================================
_IC = "concentration halving growth of canine mast cell tumour cells over 48 hours"
_CMAX = "peak plasma concentration in a person at the stated clinical dose"
#: WHY THESE ARE TRANSFERS AND NOT MEASUREMENTS, corrected 2026-12-31 in the commit after they were written.
#: `measured()` on this line means counted in DOGS WITH THIS DISEASE. A concentration that halves growth of
#: cultured cells over 48 hours is counted in a FLASK, and the line already carries a cell-line population for
#: exactly that case. Registering eighteen of them as MEASURED inflated the grade of every reach margin computed
#: from them. The direction is a FLOOR in both senses that matter: culture medium carries a fraction of plasma's
#: protein, so an animal needs at least this much drug to see the same free concentration, and a 48-hour assay
#: reads the concentration that halves a population rather than the one that clears it.
_IC_WHY = ("A concentration measured against cultured canine mast cell tumour cells, carried to the dog. Culture "
           "medium holds far less protein than plasma, so the same total concentration leaves more drug free in "
           "the flask than in the animal, and the animal therefore needs at least this much.")
_CMAX_WHY = ("A peak plasma concentration measured in people at a stated oral dose, carried to the dog to ask "
             "whether the drug can reach its working concentration at all. NO CANINE PHARMACOKINETIC STUDY OF "
             "ANY OF THESE AGENTS EXISTS, so the direction is either way: a dog may clear the drug faster or "
             "slower than a person, and nothing here says which.")
transferred("r763_ic50_low_micromolar", 0.005, Q.RATIO, "keller2018", from_population=_CANINE_LINE,
            direction="floor", justification=_IC_WHY, kind=_IC)
transferred("r763_ic50_high_micromolar", 0.05, Q.RATIO, "keller2018", from_population=_CANINE_LINE,
            direction="floor", justification=_IC_WHY, kind=_IC)
transferred("r763_peak_plasma_micromolar", 0.09, Q.RATIO, "keller2018", from_population=_HUMAN,
            direction="either way", justification=_CMAX_WHY, kind=_CMAX)
transferred("fedratinib_ic50_low_micromolar", 0.1, Q.RATIO, "keller2018", from_population=_CANINE_LINE,
            direction="floor", justification=_IC_WHY, kind=_IC)
transferred("fedratinib_ic50_high_micromolar", 2.0, Q.RATIO, "keller2018", from_population=_CANINE_LINE,
            direction="floor", justification=_IC_WHY, kind=_IC)
transferred("fedratinib_peak_plasma_micromolar", 2.8, Q.RATIO, "keller2018", from_population=_HUMAN,
            direction="either way", justification=_CMAX_WHY, kind=_CMAX)
transferred("azd1480_ic50_low_micromolar", 0.1, Q.RATIO, "keller2018", from_population=_CANINE_LINE,
            direction="floor", justification=_IC_WHY, kind=_IC)
transferred("azd1480_ic50_high_micromolar", 2.0, Q.RATIO, "keller2018", from_population=_CANINE_LINE,
            direction="floor", justification=_IC_WHY, kind=_IC)
transferred("azd1480_peak_plasma_micromolar", 1.7, Q.RATIO, "keller2018", from_population=_HUMAN,
            direction="either way", justification=_CMAX_WHY, kind=_CMAX)
transferred("ruxolitinib_ic50_low_micromolar", 10.0, Q.RATIO, "keller2018", from_population=_CANINE_LINE,
            direction="floor", justification=_IC_WHY, kind=_IC)
transferred("ruxolitinib_ic50_high_micromolar", 20.0, Q.RATIO, "keller2018", from_population=_CANINE_LINE,
            direction="floor", justification=_IC_WHY, kind=_IC)
transferred("ruxolitinib_peak_plasma_micromolar", 2.3, Q.RATIO, "keller2018", from_population=_HUMAN,
            direction="either way", justification=_CMAX_WHY, kind=_CMAX)
transferred("pimozide_ic50_low_micromolar", 0.5, Q.RATIO, "keller2018", from_population=_CANINE_LINE,
            direction="floor", justification=_IC_WHY, kind=_IC)
transferred("pimozide_ic50_high_micromolar", 5.0, Q.RATIO, "keller2018", from_population=_CANINE_LINE,
            direction="floor", justification=_IC_WHY, kind=_IC)
transferred("pimozide_peak_plasma_micromolar", 0.007, Q.RATIO, "keller2018", from_population=_HUMAN,
            direction="either way", justification=_CMAX_WHY, kind=_CMAX)
transferred("piceatannol_ic50_low_micromolar", 10.0, Q.RATIO, "keller2018", from_population=_CANINE_LINE,
            direction="floor", justification=_IC_WHY, kind=_IC)
transferred("piceatannol_ic50_high_micromolar", 50.0, Q.RATIO, "keller2018", from_population=_CANINE_LINE,
            direction="floor", justification=_IC_WHY, kind=_IC)
transferred("piceatannol_peak_plasma_micromolar", 8.1, Q.RATIO, "keller2018", from_population=_HUMAN,
            direction="either way", justification=_CMAX_WHY, kind=_CMAX)


# =====================================================================================================================
# THE DEACETYLASE CLASS (searched 2026-12-31). Two compounds, and they are ONE compound under two names: Kisseberth
# 2008 screens "S(+)-N-hydroxy-4-(3-methyl-2-phenyl-butyrylamino)benzamide (OSU-HDAC42)", and Lin 2010 opens by
# citing that paper for what "AR-42" did to a canine mast cell line. So the identity is the authors' own, from the
# same laboratory, and NOT a cross-compound inference of the kind rule 15 exists to forbid. That matters: every
# exposure figure below belongs to the same molecule as every potency figure below.
# =====================================================================================================================
_IC_BOTH_WAYS = (
    "A concentration measured against cultured canine mast cell tumour cells. TWO DIFFERENCES PULL OPPOSITE WAYS, "
    "which is why the direction is either way rather than a bound. The assay figure is itself an UPPER bound (the "
    "paper reports the mast cell line among its most sensitive at under one micromolar, so the true value is lower "
    "and reach is easier than this test makes it look). The species transfer pushes the other way: culture medium "
    "holds far less protein than plasma, so a dog needs more total drug for the same free concentration.")
_HUMAN_EXPOSURE = (
    "Measured in people taking the drug orally at a stated dose. No canine pharmacokinetic study of this compound "
    "exists, so nothing here says whether a dog clears it faster or slower; the figure is carried to ask whether "
    "the working concentration is reachable at all, not to predict a canine level.")
_TISSUE = (
    "Measured in tumour tissue removed at operation after three weeks of dosing, in a person. Carried as EVIDENCE "
    "THAT THE DRUG CONCENTRATES IN SOLID TUMOUR rather than as a level for this tumour: accumulation above plasma "
    "is a property of the tissue it was measured in, and a mast cell tumour of the skin is not a schwannoma. The "
    "reach test below therefore credits NONE of this accumulation and compares the canine working concentration "
    "against PLASMA alone, which for a tumour sitting in perfused skin behind no barrier is the floor.")
_IC = "concentration halving growth of canine mast cell tumour cells over 48 hours"

transferred("ar42_canine_mast_cell_ic50_ceiling_micromolar", 1.0, Q.RATIO, "kisseberth2008",
            from_population=_CANINE_LINE, direction="either way", justification=_IC_BOTH_WAYS, kind=_IC,
            note="The mast cell tumour line is one of the four named most sensitive of nine canine lines.")
transferred("ar42_canine_line_ic50_low_micromolar", 0.4, Q.RATIO, "kisseberth2008", from_population=_CANINE_LINE,
            direction="either way", justification=_IC_BOTH_WAYS, kind=_IC,
            note="Across the six of nine canine lines that reached a halving concentration at all.")
transferred("ar42_canine_line_ic50_high_micromolar", 1.3, Q.RATIO, "kisseberth2008", from_population=_CANINE_LINE,
            direction="either way", justification=_IC_BOTH_WAYS, kind=_IC)
transferred("vorinostat_canine_mast_cell_ic50_ceiling_micromolar", 5.0, Q.RATIO, "kisseberth2008",
            from_population=_CANINE_LINE, direction="either way", justification=_IC_BOTH_WAYS, kind=_IC,
            note="The LICENSED member of the class, and five times weaker here than the unlicensed one.")

transferred("ar42_peak_plasma_micromolar_at_the_recommended_dose", 1.48, Q.RATIO, ("welling2021", "collier2021"),
            from_population=_HUMAN, direction="either way", justification=_HUMAN_EXPOSURE,
            kind="peak plasma concentration on day one of 60 mg, the recommended phase two dose",
            note="Standard deviation 0.38 across the twelve people dosed at 60 mg. At 80 mg one person reached "
                 "3.25, but 80 mg was abandoned for grade 4 psychosis and thrombocytopenia.")
transferred("ar42_tumour_tissue_low_micromolar", 0.23, Q.RATIO, "welling2021", from_population=_HUMAN,
            direction="floor", justification=_TISSUE,
            kind="concentration in removed tumour tissue after three weeks at 40 mg, below the recommended dose")
transferred("ar42_tumour_tissue_high_micromolar", 5.2966, Q.RATIO, "welling2021", from_population=_HUMAN,
            direction="floor", justification=_TISSUE,
            kind="concentration in removed tumour tissue after three weeks at 40 mg, below the recommended dose")
transferred("ar42_tumour_to_plasma_ratio_low", 1.59, Q.RATIO, "welling2021", from_population=_HUMAN,
            direction="floor", justification=_TISSUE,
            kind="lowest of ten tumour-to-plasma ratios across five tumours; EVERY one exceeded one")
transferred("ar42_tumour_to_plasma_ratio_high", 53.4, Q.RATIO, "welling2021", from_population=_HUMAN,
            direction="floor", justification=_TISSUE, kind="highest of ten tumour-to-plasma ratios across five tumours")

#: Harm, over the SEVENTEEN people in the phase one trial, grade 3 or worse and attributed to treatment. Recorded
#: here but NOT charged in the ledger, for the same reason the three other uncatalogued agents are excused: the
#: agent carries no kill, so a charge would be scored against nothing. What these do support is the one question
#: that decides whether the class is worth pursuing on THIS programme -- whether its harm lands on an organ this
#: programme has already spent -- and `deacetylase.where_the_harm_falls()` answers that from these rows.
_H3 = "grade 3 or worse laboratory value, attributed to treatment, in a person"
_HC = "grade 3 or worse clinical event, attributed to treatment, in a person"
transferred("ar42_grade_three_thrombocytopenia", 5.0 / 17.0, Q.RATIO, "collier2021", from_population=_HUMAN,
            direction="either way", justification=_HUMAN_EXPOSURE, kind=_H3, k=5, n=17,
            note="No clinically significant bleeding; counts recovered on a dose hold. The same trial in blood "
                 "cancers saw it in 16 of 27 and set its own maximum tolerated dose at 40 mg, not 60.")
transferred("ar42_grade_three_lymphopenia", 3.0 / 17.0, Q.RATIO, "collier2021", from_population=_HUMAN,
            direction="either way", justification=_HUMAN_EXPOSURE, kind=_H3, k=3, n=17)
transferred("ar42_grade_three_anaemia", 2.0 / 17.0, Q.RATIO, "collier2021", from_population=_HUMAN,
            direction="either way", justification=_HUMAN_EXPOSURE, kind=_H3, k=2, n=17)
transferred("ar42_grade_three_nausea", 2.0 / 17.0, Q.RATIO, "collier2021", from_population=_HUMAN,
            direction="either way", justification=_HUMAN_EXPOSURE, kind=_HC, k=2, n=17)
transferred("ar42_grade_three_clot", 1.0 / 17.0, Q.RATIO, "collier2021", from_population=_HUMAN,
            direction="either way", justification=_HUMAN_EXPOSURE, kind=_HC, k=1, n=17)
transferred("ar42_grade_four_psychosis", 1.0 / 17.0, Q.RATIO, "collier2021", from_population=_HUMAN,
            direction="ceiling", justification=_HUMAN_EXPOSURE + " It occurred at 80 mg, ABOVE the recommended "
            "dose, and the investigators graded it only possibly related, so for the recommended dose it is a "
            "ceiling rather than an estimate.", kind=_HC, k=1, n=17)
transferred("ar42_death_attributed_to_treatment", 0.0, Q.RATIO, "collier2021", from_population=_HUMAN,
            direction="either way", justification=_HUMAN_EXPOSURE, kind="death attributed to treatment, in a person",
            k=0, n=17, note="Zero of 17. A zero over 17 is a statement about seventeen people, not about safety.")


# =====================================================================================================================
# THE CYTOTOXIC CONCENTRATIONS, as distinct from the cytostatic ones above (added 2026-12-31 after a sibling line
# showed that re-deriving an agent from a PROLIFERATION assay lands back under the growth-rate cap). Keller 2018
# measured apoptosis in a SEPARATE experiment from its IC50s, by Annexin V with propidium iodide or DAPI, and
# reports only the CONCENTRATION RANGE TESTED, not a concentration-response. So there is a cytotoxic range and no
# LC50 anywhere in this literature. Registered as a RANGE the drug was shown to kill somewhere inside, which is
# weaker than a potency and is labelled as such.
# =====================================================================================================================
_APO = ("range of concentrations over which apoptosis was induced in canine mast cell tumour lines; the paper gives "
        "no concentration-response, so this is the interval tested and not a potency")
_APO_WHY = ("Apoptosis in cultured canine mast cell tumour cells, carried to the dog. It is the CYTOTOXIC endpoint "
            "and so the one that bears on clearance, but it is reported only as the interval over which killing "
            "was seen, so it cannot be read as the concentration that kills a given share of cells.")
transferred("apoptosis_range_low_for_the_jak_inhibitors_micromolar", 0.1, Q.RATIO, "keller2018",
            from_population=_CANINE_LINE, direction="either way", justification=_APO_WHY, kind=_APO)
transferred("apoptosis_range_high_for_the_jak_inhibitors_micromolar", 7.5, Q.RATIO, "keller2018",
            from_population=_CANINE_LINE, direction="either way", justification=_APO_WHY, kind=_APO)
transferred("apoptosis_range_low_for_the_stat_inhibitors_micromolar", 5.0, Q.RATIO, "keller2018",
            from_population=_CANINE_LINE, direction="either way", justification=_APO_WHY, kind=_APO,
            note="The paper states that HIGHER concentrations were needed to induce apoptosis with the STAT5 "
                 "blockers than with the JAK2 inhibitors, and that both were effective only at very high "
                 "concentrations.")
transferred("apoptosis_range_high_for_the_stat_inhibitors_micromolar", 75.0, Q.RATIO, "keller2018",
            from_population=_CANINE_LINE, direction="either way", justification=_APO_WHY, kind=_APO)
