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
_frac("kit_antibody_partial_response", 5, 13, "london2017", _RESP, _R, note="No complete responses; 7 further dogs stable.")
_frac("kit_antibody_no_tumour_cells_at_histology", 4, 13, "london2017",
      "share of dogs with no tumour cells found in the primary or the node when examined after the study", _R)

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
