"""Every number the Mammary line uses, declared once.

Nothing here is inherited from another line's model. A number is either read from a paper about
dogs with this disease (MEASURED), carried from somewhere else with the direction written down
(MEASURED_OTHER_DOGS, TRANSFERRED), computed from other entries by a formula written beside it
(DERIVED), or the drug class at its maximum tolerated dose (CLASS_ASSUMPTION).

The entries are grouped by what they are for: the natural history after surgery alone, the scope
decision, where the disease goes, what happens in the operated field, the hormone and spay facts,
and how often each escape mechanism is present. Agents, doses and harms are added by the closing
work in their own section, so that the escape and site enumerations can be read, and were
reported, before any treatment was chosen.
"""

from __future__ import annotations

from canine_dsp.mammary_evidence import (
    ACCESS, ANY_GRADE, BENIGN, CLASS_ASSUMPTION, DEATH, DERIVED, EFFICACY, HARM, INFLAMMATORY,
    LEDGER, MEASURED, MEASURED_OTHER_DOGS, METASTATIC, NATURAL_HISTORY, OCCUPANCY, PREVALENCE,
    SERIOUS, THIS_DISEASE, TRANSFERRED, Input,
)

STAGES = ("stage 0", "stage I", "stage II", "stage IIIA", "stage IIIB")

# -------------------------------------------------------------------------------------------------
# NATURAL HISTORY AFTER SURGERY ALONE, by histological stage.
# 433 bitches, no adjuvant treatment by exclusion criterion, at least two years of follow-up
# (Chocteau 2019). The stage is the paper's own:
#   0     carcinoma in situ (continuous myoepithelial layer), no vascular invasion
#   I     invasive, 20 mm or smaller, no vascular invasion, node negative OR NOT SAMPLED
#   II    invasive, larger than 20 mm, no vascular invasion, node negative OR NOT SAMPLED
#   IIIA  invasive, 20 mm or smaller, WITH vascular invasion and/or a positive node
#   IIIB  invasive, larger than 20 mm, WITH vascular invasion and/or a positive node
# -------------------------------------------------------------------------------------------------
_N = {"stage 0": 89, "stage I": 81, "stage II": 79, "stage IIIA": 79, "stage IIIB": 105}
_CANCER_DEATH_1Y = {"stage 0": 0.03, "stage I": 0.14, "stage II": 0.24, "stage IIIA": 0.55,
                    "stage IIIB": 0.68}
_PROGRESSION_1Y = {"stage 0": 0.05, "stage I": 0.15, "stage II": 0.18, "stage IIIA": 0.47,
                   "stage IIIB": 0.55}
_ALIVE_2Y = {"stage 0": 0.78, "stage I": 0.57, "stage II": 0.37, "stage IIIA": 0.19,
             "stage IIIB": 0.08}
_MEDIAN_OS = {"stage 0": 1241, "stage I": 813, "stage II": 464, "stage IIIA": 213,
              "stage IIIB": 123}
# Median cancer-specific survival; "not reached" for stage 0, so it has no entry.
_MEDIAN_CSS = {"stage I": 1720, "stage II": 1181, "stage IIIA": 348, "stage IIIB": 163}


def _k(stage: str) -> str:
    return stage.replace("stage ", "")


for _st in STAGES:
    LEDGER.add(
        Input(f"nh.cancer_death_1y.{_k(_st)}",
              f"probability of dying of the cancer within one year of surgery alone, {_st}",
              NATURAL_HISTORY, MEASURED, ("chocteau2019",), "km",
              (_CANCER_DEATH_1Y[_st], _N[_st]), applies_to=(_st,)),
        Input(f"nh.progression_1y.{_k(_st)}",
              f"probability of local recurrence and/or distant spread within one year, {_st} "
              f"(the paper reports the two together, not separately)",
              NATURAL_HISTORY, MEASURED, ("chocteau2019",), "km",
              (_PROGRESSION_1Y[_st], _N[_st]), applies_to=(_st,)),
        Input(f"nh.alive_2y_any_cause.{_k(_st)}",
              f"share alive two years after surgery alone, death from any cause, {_st}",
              NATURAL_HISTORY, MEASURED, ("chocteau2019",), "km",
              (_ALIVE_2Y[_st], _N[_st]), applies_to=(_st,)),
        Input(f"nh.median_os_days.{_k(_st)}",
              f"median survival after surgery alone, death from any cause, {_st}",
              NATURAL_HISTORY, MEASURED, ("chocteau2019",), "median_days",
              (_MEDIAN_OS[_st], round(_N[_st] * (1 - _ALIVE_2Y[_st]))), applies_to=(_st,),
              note="events taken as deaths by two years, so the spread is slightly too wide"),
    )
for _st, _d in _MEDIAN_CSS.items():
    LEDGER.add(
        Input(f"nh.median_css_days.{_k(_st)}",
              f"median survival counting only deaths from the cancer, surgery alone, {_st}",
              NATURAL_HISTORY, MEASURED, ("chocteau2019",), "median_days",
              (_d, max(1, round(_N[_st] * _CANCER_DEATH_1Y[_st]))), applies_to=(_st,),
              note="events taken as cancer deaths by one year, so the spread is too wide rather "
                   "than too narrow"))

LEDGER.add(
    Input("nh.cause_of_death_cancer", "of the dogs that died, share that died of the cancer",
          NATURAL_HISTORY, MEASURED, ("chocteau2019",), "count", (192, 352)),
    Input("nh.cause_of_death_unrelated", "of the dogs that died, share that died of something else",
          NATURAL_HISTORY, MEASURED, ("chocteau2019",), "count", (73, 352)),
    Input("nh.cause_of_death_unknown", "of the dogs that died, share with no known cause",
          NATURAL_HISTORY, MEASURED, ("chocteau2019",), "count", (87, 352),
          note="a quarter of deaths are unassigned, so every cancer-death figure from this cohort "
               "is a FLOOR on the true cancer death rate"),
    Input("nh.small_but_already_spreading",
          "of invasive carcinomas 20 mm or smaller, share that already show tumour cells in "
          "vessels and/or a positive node (stage IIIA among stage I plus IIIA)",
          NATURAL_HISTORY, DERIVED, ("chocteau2019",), "count", (79, 160),
          derivation="79 stage IIIA / (81 stage I + 79 stage IIIA); both are 20 mm or smaller "
                     "and differ only by vascular invasion or node status",
          note="a pathology-referral cohort, not a screened population; it says that catching "
               "the tumour small does not by itself put the dog in the low-risk stratum"),
)

# -------------------------------------------------------------------------------------------------
# THE INVASIVE COHORT in detail: 350 bitches, surgery alone (Nguyen 2018).
# -------------------------------------------------------------------------------------------------
LEDGER.add(
    Input("scope.distant_spread_at_diagnosis", "share already metastatic to a distant site when "
          "first operated", PREVALENCE, MEASURED, ("nguyen2018",), "count", (6, 350)),
    Input("local.recurrence_at_the_operated_site", "share with a recurrence where the tumour was "
          "removed, within the two-year follow-up", NATURAL_HISTORY, MEASURED, ("nguyen2018",),
          "count", (76, 350)),
    Input("local.new_primary_tumour", "share that grew a new, separate mammary tumour within the "
          "two-year follow-up", NATURAL_HISTORY, MEASURED, ("nguyen2018",), "count", (56, 350)),
    Input("local.new_tumour_in_the_same_chain_after_partial_removal",
          "share that grew a new tumour in the remaining glands of the same side after only "
          "part of the chain was removed", NATURAL_HISTORY, MEASURED, ("stratmann2008",),
          "count", (57, 99)),
    Input("node.not_sampled", "share of operated dogs whose draining node was never examined",
          PREVALENCE, MEASURED, ("nguyen2018",), "count", (236, 350)),
    Input("node.positive_when_examined", "of dogs whose node WAS examined, share positive",
          PREVALENCE, DERIVED, ("nguyen2018",), "count", (75, 114),
          derivation="75 node-positive / (75 node-positive + 39 node-negative); the 236 unsampled "
                     "dogs are left out of the denominator",
          note="nodes are examined more often when they look abnormal, so this is a CEILING on "
               "the share of unsampled dogs with a positive node"),
    Input("node.positive_with_fine_sectioning", "share with tumour cells in the regional node "
          "when it is removed and examined with immunostains, including isolated cells",
          PREVALENCE, MEASURED, ("dearaujo2015",), "count", (57, 90)),
    Input("esc.vascular_invasion", "share with tumour cells inside lymph or blood vessels",
          PREVALENCE, MEASURED, ("nguyen2018",), "count", (171, 350)),
    Input("esc.high_grade", "share of invasive carcinomas that are grade III",
          PREVALENCE, MEASURED, ("nguyen2018",), "count", (225, 350)),
    Input("esc.hormone_receptor_negative", "share with neither oestrogen nor progesterone "
          "receptor", PREVALENCE, MEASURED, ("nguyen2018",), "count", (267, 350)),
    Input("esc.oestrogen_receptor_positive", "share oestrogen-receptor positive",
          PREVALENCE, MEASURED, ("nguyen2018",), "count", (57, 350)),
    Input("esc.her2_strongly_positive", "share with strong (3+) HER2 staining",
          PREVALENCE, MEASURED, ("nguyen2018",), "count", (0, 350),
          note="a Korean series scored 6 of 10 advanced cases as 2+ or 3+, so the method and the "
               "cut-off matter; carried as disputed, both ends swept"),
)

# -------------------------------------------------------------------------------------------------
# WHERE IT GOES. Necropsy series, Santa Maria, Brazil (Oliveira Filho 2010, read in Portuguese):
# 132 necropsied dogs, about 120 with a malignant tumour, 64 with distant spread.
# -------------------------------------------------------------------------------------------------
LEDGER.add(
    Input("occ.any_distant_site_at_necropsy", "of dogs with a malignant tumour that came to "
          "necropsy, share with spread to a distant organ", OCCUPANCY, MEASURED,
          ("oliveirafilho2010",), "count", (64, 120),
          note="necropsy cohorts over-represent dogs that died of the tumour"),
    Input("occ.died_of_the_tumour_at_necropsy", "share of the necropsied dogs that died or were "
          "put down because of the mammary tumour", OCCUPANCY, MEASURED, ("oliveirafilho2010",),
          "count", (95, 132)),
    Input("occ.lung", "of dogs with distant spread, share with lung deposits", OCCUPANCY,
          MEASURED, ("oliveirafilho2010",), "count", (55, 64)),
    Input("occ.liver", "of dogs with distant spread, share with liver deposits", OCCUPANCY,
          MEASURED, ("oliveirafilho2010",), "count", (15, 64)),
    Input("occ.heart", "of dogs with distant spread, share with heart deposits", OCCUPANCY,
          MEASURED, ("oliveirafilho2010",), "count", (14, 64)),
    Input("occ.kidney", "of dogs with distant spread, share with kidney deposits", OCCUPANCY,
          MEASURED, ("oliveirafilho2010",), "count", (13, 64)),
    Input("occ.adrenal", "of dogs with distant spread, share with adrenal deposits", OCCUPANCY,
          MEASURED, ("oliveirafilho2010",), "count", (10, 64)),
    Input("occ.bone_by_routine_necropsy", "of dogs with distant spread, share with bone deposits "
          "found WITHOUT a systematic look at the skeleton", OCCUPANCY, MEASURED,
          ("oliveirafilho2010",), "count", (4, 64), bound="floor",
          note="routine necropsy does not open the skeleton; see occ.bone_when_looked_for"),
    Input("occ.node_any_at_necropsy", "share of necropsied dogs with a node deposit", OCCUPANCY,
          MEASURED, ("oliveirafilho2010",), "count", (39, 132)),
    Input("occ.node_superficial_inguinal", "of dogs with a node deposit, share in the "
          "superficial inguinal node", OCCUPANCY, MEASURED, ("oliveirafilho2010",), "count",
          (14, 39)),
    Input("occ.node_inside_the_chest", "of dogs with a node deposit, share in nodes inside the "
          "chest (the paper does not separate sternal, mediastinal and tracheobronchial)",
          OCCUPANCY, MEASURED, ("oliveirafilho2010",), "count", (14, 39)),
    Input("occ.node_axillary", "of dogs with a node deposit, share in the axillary node",
          OCCUPANCY, MEASURED, ("oliveirafilho2010",), "count", (12, 39)),
    Input("occ.bone_when_looked_for", "share of dogs with any malignant tumour that have bone "
          "deposits when the whole skeleton is examined", OCCUPANCY, MEASURED_OTHER_DOGS,
          ("trost2014",), "count", (21, 110),
          direction="all tumour types pooled, mammary carcinoma the commonest source of the bone "
                    "lesions, so the figure for this disease is not below the pooled one; "
                    "carried two-sided"),
    Input("occ.death_by_skeletal_event_once_bone_is_involved", "of dogs with a bone deposit from "
          "a solid cancer, share that die of a fracture, pain or paralysis rather than of tumour "
          "burden", OCCUPANCY, MEASURED_OTHER_DOGS, ("agnoli2023",), "km", (0.83, 50),
          direction="all solid cancers pooled, mammary gland the commonest primary location; the "
                    "event is a property of bone destruction, not of the tumour type"),
    Input("occ.brain_fidler", "share of necropsied dogs with malignant mammary tumours that had "
          "a brain deposit", OCCUPANCY, MEASURED, ("fidler1967", "kim2011"), "range",
          (6 / 54, 7 / 54), second_hand=True,
          note="quoted as 12% of 54 dogs, which is 6 or 7 dogs; both are carried"),
    Input("occ.brain_noninflammatory_clemente", "share of necropsied dogs with a non-inflammatory "
          "malignant mammary tumour that had a brain deposit", OCCUPANCY, MEASURED,
          ("clemente2010", "kim2011"), "count", (3, 33), second_hand=True,
          note="the count is quoted in kim2011's discussion; clemente2010's abstract gives the "
               "pattern but not this number"),
    Input("occ.eye_any_metastatic_tumour", "share of dogs with metastatic disease of any origin "
          "that have a deposit in the eye at necropsy", OCCUPANCY, MEASURED_OTHER_DOGS,
          ("bandinelli2020",), "count", (27, 233),
          direction="all tumour types pooled; mammary carcinoma was the second commonest source "
                    "in bitches, so carried two-sided"),
    Input("occ.marrow_cells_in_metastatic_dogs", "share of dogs with tumour cells in the bone "
          "marrow", OCCUPANCY, MEASURED, ("marconato2019",), "count", (11, 14), about=METASTATIC),
    Input("occ.blood_cells_in_metastatic_dogs", "share of dogs with tumour cells circulating in "
          "the blood", OCCUPANCY, MEASURED, ("marconato2019",), "count", (12, 27),
          about=METASTATIC),
)

# -------------------------------------------------------------------------------------------------
# THE INFLAMMATORY FORM. About a different entry state; read only with about=INFLAMMATORY.
# -------------------------------------------------------------------------------------------------
LEDGER.add(
    Input("ic.share_of_dogs_with_a_malignant_tumour", "share of dogs with a malignant mammary "
          "tumour that present with the inflammatory form", PREVALENCE, MEASURED,
          ("perezalenza2001",), "count", (33, 186)),
    Input("ic.intact", "share of dogs with the inflammatory form that were not spayed",
          PREVALENCE, MEASURED, ("perezalenza2001",), "count", (32, 33), about=INFLAMMATORY),
    Input("ic.distant_spread_at_first_examination", "share already metastatic to a distant site "
          "at the first examination", PREVALENCE, MEASURED, ("marconato2009",), "count",
          (35, 43), about=INFLAMMATORY),
    Input("ic.arose_after_surgery", "share of inflammatory cases that appeared after an earlier "
          "mammary operation rather than as the first presentation", PREVALENCE, MEASURED,
          ("marconato2009",), "count", (17, 43), about=INFLAMMATORY),
    Input("ic.clotting_disorder", "share with a clotting disorder among those tested",
          PREVALENCE, MEASURED, ("marconato2009",), "count", (6, 29), about=INFLAMMATORY),
)

# -------------------------------------------------------------------------------------------------
# HORMONES AND THE SPAY.
# -------------------------------------------------------------------------------------------------
LEDGER.add(
    Input("spay.recent_spay_death_ratio", "risk of death for dogs spayed within two years before "
          "tumour surgery, against dogs left intact or spayed longer ago", NATURAL_HISTORY,
          MEASURED, ("sorenmo2000",), "ratio_ci", (0.55, 0.32, 0.93)),
    Input("spay.median_days_spayed_long_before", "median survival of dogs spayed more than two "
          "years before tumour surgery", NATURAL_HISTORY, MEASURED, ("sorenmo2000",), "point",
          301.0, note="the group Wes's neutered patient belongs to"),
    Input("spay.median_days_intact", "median survival of dogs left intact", NATURAL_HISTORY,
          MEASURED, ("sorenmo2000",), "point", 286.0),
    Input("spay.median_days_spayed_recently", "median survival of dogs spayed within two years "
          "before tumour surgery", NATURAL_HISTORY, MEASURED, ("sorenmo2000",), "point", 755.0),
    Input("spay.at_surgery_relapse_ratio_randomised", "relapse hazard with the ovaries and uterus "
          "removed at tumour surgery, against tumour surgery alone, randomised",
          NATURAL_HISTORY, MEASURED, ("kristiansen2016",), "ratio_ci", (0.64, 0.33, 1.23),
          note="the paper gives the ratio and P = 0.18; the interval is recovered from that P "
               "value on the log scale, so it is DERIVED from the published figures"),
    Input("spay.new_tumours_after_benign_ratio", "hazard of a new mammary tumour when the ovaries "
          "and uterus are removed at removal of a NON-malignant tumour, randomised",
          NATURAL_HISTORY, MEASURED, ("kristiansen2013",), "ratio_ci", (0.47, 0.25, 0.90),
          about=BENIGN,
          note="the paper gives the ratio and P = 0.022; the interval is recovered from that P "
               "value on the log scale"),
    Input("spay.high_oestrogen_metastasis_ratio", "hazard of metastasis for dogs with HIGH serum "
          "oestrogen at surgery against low, univariate", NATURAL_HISTORY, MEASURED,
          ("sorenmo2019",), "point", 0.43,
          note="every dog in this cohort was intact until the tumour; a dog spayed years earlier "
               "sits at the low-oestrogen end, but no dog in the cohort is that dog"),
    Input("spay.direction_once_cancer_is_present", "whether removing the ovaries lowers the risk "
          "of metastasis once a carcinoma is present (review)", NATURAL_HISTORY, MEASURED,
          ("rutteman1992",), "direction", "0"),
    Input("spay.direction_early_spay_on_incidence", "whether spaying before the first heats "
          "lowers the chance of ever developing the disease", NATURAL_HISTORY, MEASURED,
          ("schneider1969",), "direction", "-", second_hand=True,
          note="supports a direction only. The percentages usually quoted from this paper were "
               "not re-read and one review prints them inconsistently"),
)

# -------------------------------------------------------------------------------------------------
# HOW OFTEN EACH ESCAPE MECHANISM IS PRESENT.
# -------------------------------------------------------------------------------------------------
LEDGER.add(
    Input("esc.any_efflux_pump", "share of never-treated carcinomas carrying at least one of the "
          "two drug-export pumps", PREVALENCE, MEASURED, ("levi2021",), "count", (37, 50)),
    Input("esc.p_glycoprotein", "share carrying P-glycoprotein", PREVALENCE, MEASURED,
          ("levi2021",), "count", (25, 48)),
    Input("esc.bcrp", "share carrying the breast cancer resistance protein pump", PREVALENCE,
          MEASURED, ("levi2021",), "count", (35, 47)),
    Input("esc.pik3ca_hotspot", "share carrying the PIK3CA H1047R mutation", PREVALENCE,
          MEASURED, ("lee2019",), "count", (18, 62)),
    Input("esc.regulatory_t_cells_present", "share of carcinomas infiltrated by Foxp3-positive "
          "regulatory T cells", PREVALENCE, MEASURED, ("parisi2023",), "count", (37, 39)),
    Input("esc.cox2_positive", "share of carcinomas staining for COX-2", PREVALENCE, MEASURED,
          ("lavalle2009",), "count", (46, 46)),
    Input("esc.pik3ca_any_mutation", "share of mammary tumours with any PIK3CA mutation, by "
          "exome sequencing", PREVALENCE, MEASURED, ("kim2020",), "km", (0.431, 191)),
    Input("esc.pi3k_akt_pathway_altered", "share with any alteration of the PI3K-Akt pathway",
          PREVALENCE, MEASURED, ("kim2020",), "km", (0.617, 191)),
    Input("esc.brca1_promoter_deletion", "share of malignant tumours with a one-base deletion in "
          "the BRCA1 promoter", PREVALENCE, MEASURED, ("qiu2015",), "count", (7, 15)),
    Input("esc.own_blood_channels_noninflammatory", "share of metastatic grade III "
          "non-inflammatory tumours in which tumour cells form their own blood channels",
          PREVALENCE, MEASURED, ("clemente2010b",), "count", (1, 20)),
    Input("esc.own_blood_channels_inflammatory", "share of inflammatory tumours in which tumour "
          "cells form their own blood channels", PREVALENCE, MEASURED, ("clemente2010b",),
          "count", (7, 21), about=INFLAMMATORY),
    Input("prog.second_unrelated_cancer_low_oestrogen", "share of dogs with low serum oestrogen "
          "that developed a cancer outside the mammary gland", PREVALENCE, MEASURED,
          ("sorenmo2019",), "point", 0.38,
          note="against 15% with high oestrogen; the cohort was intact until the tumour, so for "
               "a long-spayed dog this is a transfer of unfavourable direction"),
    Input("prog.wound_infection", "share of mammary operations followed by a wound infection",
          PREVALENCE, MEASURED, ("kim2024",), "count", (12, 95)),
    Input("prog.death_at_the_operation", "share of mammary operations followed by a death around "
          "the time of surgery", PREVALENCE, MEASURED, ("kim2024",), "count", (0, 95)),
)

# Imported for the closing work's section; listed so that an unused import is a decision.
_FOR_THE_CLOSING_WORK = (ACCESS, ANY_GRADE, CLASS_ASSUMPTION, DEATH, EFFICACY, HARM, SERIOUS,
                         TRANSFERRED, THIS_DISEASE)
