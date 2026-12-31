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


# =================================================================================================
# THE COURSE OF THE DISEASE AS A RATE: the growth bar, the burden it starts from, and the burden
# that kills. Every kill figure below is expressed RELATIVE to this growth rate, so that the one
# number the line cannot measure directly cancels out of the comparisons that matter.
#
# No serial-imaging doubling time exists for this tumour in dogs. Searched on PubMed
# (2026-12-31): (doubling time OR growth rate) AND mammary AND (canine OR dog OR bitch) AND
# (tumour OR tumor OR carcinoma) returns seven papers, all of them cell lines or mouse xenografts
# (selenium and tamoxifen on REM 134 and similar), none a growth rate measured in a dog. So the
# bar is DERIVED from the survival of untreated dogs, and cross-checked against proliferation.
# =================================================================================================
LEDGER.add(
    # THE TWO HALVES OF THE POST-RELAPSE TAIL, STORED SEPARATELY (entry 32). They were a bare
    # default argument, `tail: float = 0.58`, which is an UNDECLARED FIGURE: no grade, no source,
    # no `about`, so the subject guard cannot see it and the inert-field audit walks past it. That
    # is the same fault as the `bound` field nothing read (entry 6) and the orphaned harm row
    # (entry 26), committed by me in the act of fixing a third one. Two separate figures, because
    # the whole mechanism is that the two arms differ: a tail cancels in a ratio of two survivals
    # only when both arms carry the SAME fraction, so storing one number asserts the thing in
    # question. A sibling line holds a same-dogs pair for its own disease; this one does not, so
    # the long arm is declared at the grade that honesty allows and therefore CANNOT carry a
    # closure, which is why the catalogue still holds the uncorrected COX-2 figure.
    Input("nh.post_relapse_share_short_arm", "share of a SHORT survival that falls after the "
          "cancer has already come back", NATURAL_HISTORY, DERIVED, (), "range", (0.0, 0.0),
          derivation="zero by construction, not by assumption: the comparator this bears on is a "
                     "median of 63 days from surgery to death (Lavalle 2012). A disease-free "
                     "interval plus a post-relapse course cannot both fit inside 63 days, so "
                     "there is no tail to remove from that arm. This is what makes the ratio fail "
                     "to cancel, and it is the whole of the correction in entry 30",
          note="applies to any arm short enough that the two intervals cannot both fit; the "
               "threshold used is 120 days, stated in mammary_closure, not fitted"),
    Input("nh.post_relapse_share_long_arm", "share of a LONG survival that falls after the cancer "
          "has already come back", NATURAL_HISTORY, DERIVED, (), "range", (0.5722, 0.5722),
          derivation="1 - 243/568, from a disease-free interval of 243 days inside a 568-day "
                     "survival. THE ARITHMETIC IS CHECKABLE AND ITS TWO INPUTS ARE NOT: both "
                     "reached this line through a relay from a sibling line, not from a paper "
                     "read here, which is what second_hand records. NOT graded ASSUMED, because "
                     "ASSUMED on this line means a number with NO basis at all and this one has a "
                     "basis -- a same-dogs measurement -- that is merely unread here. Grading it "
                     "ASSUMED would also have preserved this line's 'no ASSUMED inputs' property, "
                     "which is exactly why that was not the reason for choosing",
          note="A SIBLING LINE REPORTS THIS MEASURED IN THE SAME DOGS, in another disease and at "
               "another site. Because it is second-hand it may weight or orient and never carry a "
               "closure, so entry 30's correction is REPORTED as a sensitivity and is NOT applied: "
               "kill.cox2_inhibitor_adjuvant still holds 0.25-0.89. Once the source is read this "
               "becomes TRANSFERRED with a written direction and the correction can be applied. "
               "WHAT THAT TRANSFER WOULD HAVE TO ARGUE: the tail is a function of the survival's "
               "LENGTH, and 568 days is the same order as this line's 570 and 788, so length is "
               "the property that matches; disease, site and treatment all differ with no "
               "direction yet established, so it is carried two-sided. Superseded text kept: "
               "1 - 243/568 = 0.5722."
               "0.5722 measured in the SAME DOGS -- a disease-free interval of 243 days inside a "
               "568-day survival -- but in another disease, at another site, and it reached this "
               "line through a relay rather than a paper read here. An assumed figure may not "
               "carry a closure, so entry 30's correction is REPORTED as a sensitivity and is NOT "
               "applied to the catalogue, which is why kill.cox2_inhibitor_adjuvant still holds "
               "0.25-0.89. The moment the source is read it becomes TRANSFERRED with a written "
               "direction and the correction can be applied. WHAT THE TRANSFER WOULD HAVE TO "
               "ARGUE: the tail is a function of the survival's LENGTH, and 568 days is the same "
               "order as this line's 570 and 788, so length is the property that matches; what "
               "differs is disease, site and treatment, and no direction is yet established for "
               "those, so it is carried two-sided",
          second_hand=True),
    Input("nh.residual_burden_log10", "log10 of the number of tumour cells left in the dog after "
          "an operation that the pathologist calls complete", NATURAL_HISTORY, DERIVED,
          ("nguyen2018", "kim2024"), "range", (3.0, 9.0),
          derivation="Bounded from both sides by what the operation and the follow-up show. "
                     "ABOVE: a deposit of 10^9 cells is about a cubic centimetre, which the "
                     "surgeon or the staging films would have seen, so the operated dog carries "
                     "less than that. BELOW: 76 of 350 dogs recur in the operated field and 44% "
                     "progress somewhere (Nguyen 2018), so the burden is not zero in a large "
                     "minority, and a single surviving cell (10^0) would not reproduce that "
                     "frequency over two years at any growth rate inside the bar below. The "
                     "prior is uniform on the logarithm, which is the uninformative choice for a "
                     "quantity known only to within orders of magnitude.",
          note="The dominant unknown in the clearing condition, and swept as such."),
    Input("nh.lethal_burden_log10", "log10 of the tumour burden at which the dog dies of the "
          "cancer", NATURAL_HISTORY, DERIVED, (), "range", (10.5, 12.0),
          derivation="A 20 kg dog dies of this disease from lung and pleural disease, not from "
                     "total tumour mass: 55 of 64 dogs with distant spread have lung deposits "
                     "and the commonest terminal picture is respiratory. 10^11 cells is about "
                     "100 g, which fills enough lung to kill; 10^12 is about a kilogram, which "
                     "is the whole-body ceiling for a dog of this size. The range spans the two.",
          note="Enters only through ln(lethal / residual), so the width matters less than the "
               "residual burden's does."),
    Input("nh.growth_rate_per_day", "net growth rate of the untreated residual tumour, per day",
          NATURAL_HISTORY, DERIVED, ("chocteau2019", "araujo2016"), "range", (0.042, 0.113),
          inert=True,
          superseded_by="Read nh.growth_rate_stage_0 / _i / _ii / _iiia / _iiib instead, through "
                        "mammary_model.GROWTH_BY_STAGE.",
          note="ITS OWN NOTE ARGUED AGAINST WHAT ENTRY 11 DID TO IT, AND WAS NOT READ FIRST: "
               "'NOT used per stage. A low stage's long median is a cure-fraction effect, not a "
               "slower tumour, and reading it as a growth rate would make stage I look 10x more "
               "indolent than it is. One bar, swept, for every stage.' See entry 14 for which of "
               "the two is right. KEPT FOR THE RECORD, NOT FOR USE. This single rate was derived from "
               "stage IIIB's median alone and applied to all five strata, which says a stage I "
               "dog's residual grows as fast as a stage IIIB dog's and contradicts the same "
               "cohort's own medians, 1,720 days against 163. Because growth sits in the "
               "DENOMINATOR of the kill a course needs, one rate taken from the fastest stratum "
               "handed every stratum the easiest requirement it has, and this line reported that "
               "requirement as 1.330 for ten entries when the early strata need 4.642. It is left "
               "here because the record should show what was used and why it was wrong, and it is "
               "marked inert because its range -- 0.042 to 0.113 -- does not even overlap three of "
               "the five it replaced, so a future consumer reaching for the obvious name would get "
               "a figure up to twenty-five times too fast.",
          derivation="g = ln(lethal / residual) / T, with T the median cancer-specific survival "
                     "of stage IIIB dogs after surgery alone (163 days, Chocteau 2019) -- the "
                     "stratum chosen because its cure fraction is the smallest, so its median is "
                     "the least contaminated by dogs the operation cured. At the ends of the two "
                     "burden priors: ln(10^11.25/10^9)/163 = 0.032 and ln(10^11.25/10^3)/163 = "
                     "0.116; the stated range is the central 95% of the joint draw. CROSS-CHECK, "
                     "independent of survival: a Ki-67 index above 24% marks the adverse group "
                     "(Araujo 2016), and a quarter of nuclei cycling with a cell cycle of about "
                     "two days gives a potential doubling time near 1.5 days, so the derived "
                     "volume doubling time of 6 to 17 days implies 80-90% cell loss, which is "
                     "the ordinary range for a carcinoma. The two routes agree.",
          ),
)

# =================================================================================================
# KILL. Carried as kappa = k/g, the kill rate as a multiple of the growth rate, because that is
# what the data in this disease can support: for a cohort whose survival after surgery is T
# against T0 for surgery alone, burden ln N(t) = ln N0 + (g - k)t gives
#
#       kappa = k/g = 1 - T0/T .
#
# Growth cancels, so a survival ratio measured in dogs becomes a kill figure without needing the
# growth rate. kappa below 1 means the treatment SLOWS the tumour and the dog still dies of it;
# kappa above 1 means the burden falls, and only a measured shrinkage can show that.
# =================================================================================================
LEDGER.add(
    Input("kill.cytotoxic_adjuvant", "kappa for cytotoxic chemotherapy given after surgery for "
          "microscopic disease", EFFICACY, DERIVED,
          ("simon2006", "marconato2008", "kim2024", "arenas2016", "tran2016"),
          "range", (0.0, 0.17),
          derivation="Five controlled comparisons in this disease in dogs show no survival "
                     "difference: doxorubicin or docetaxel in 31 dogs (recurrence-free interval "
                     "p=0.17, time to metastasis p=0.71, overall survival p=0.12; Simon 2006); "
                     "gemcitabine in 19 stage IV-V dogs (no difference in any endpoint; "
                     "Marconato 2008); carboplatin or doxorubicin (no benefit; Kim 2024); "
                     "mitoxantrone in 8 dogs against 13 untreated (not significant; Arenas "
                     "2016); and in advanced disease 228 days with chemotherapy against 194 "
                     "without (not significant; Tran 2016). The upper end is Tran's own point "
                     "estimate read through the identity, 1 - 194/228 = 0.15, rounded to 0.17; "
                     "the lower end is what five negatives support. So: slows the tumour by at "
                     "most a sixth of its growth, and does not shrink it.",
          note="This is the measured reading in THIS disease, not a general claim about "
               "cytotoxics. It is consistent with the mechanism on the escape list: an efflux "
               "pump is already expressed in 37 of 50 tumours before any drug is given."),
    Input("kill.cox2_inhibitor_adjuvant", "kappa for a COX-2 inhibitor given after surgery",
          EFFICACY, DERIVED, ("lavalle2012", "arenas2016"), "range", (0.25, 0.89),
          bound="ceiling",
          derivation="Lavalle 2012, 29 dogs with advanced-stage disease: surgery alone 63 days "
                     "(7 dogs), carboplatin with firocoxib for six months 570 days (9 dogs), "
                     "with piroxicam 390 days (5 dogs). Through the identity, 1 - 63/570 = 0.89 "
                     "and 1 - 63/390 = 0.84. Arenas 2016 is the independent sign of the same "
                     "effect with no median published: firocoxib raised disease-free survival "
                     "(p=0.015) and overall survival (p=0.048) against untreated dogs while "
                     "mitoxantrone did not. The lower end of the range is set well below both "
                     "measurements for the reason in the direction field.",
          direction="A CEILING, not an estimate. In both trials the control dogs are the ones "
                    "whose owners DECLINED treatment, which selects dogs that are older, sicker "
                    "or have worse local disease, so the ratio of survivals overstates what the "
                    "drug did. Both cohorts also contain carcinosarcomas, which are out of this "
                    "line's scope. The firocoxib arms were not randomised.",
          note="Mechanism is in the record independently: COX-2 is expressed in 46 of 46 "
               "carcinomas, and a high score halves median survival (Lavalle 2009, Araujo 2016)."),
    Input("kill.vaccine_in_the_bed_adjuvant", "kappa for suicide-gene and interferon-beta "
          "lipoplexes put into the tumour bed at operation, followed by a cytokine-gene "
          "adjuvanted autologous vaccine", EFFICACY, DERIVED,
          ("finocchiaro2018", "bird2019"), "range", (0.27, 0.71),
          derivation="Finocchiaro 2018, 36 dogs: median overall survival 788 days at stage II "
                     "and 876 at stage III against the same group's historical controls of 579 "
                     "and 252 days, giving 1 - 579/788 = 0.27 and 1 - 252/876 = 0.71. Bird 2019 "
                     "is an independent cohort of the same idea in the same disease (a dendritic "
                     "cell / tumour cell fusion vaccine with CpG and gemcitabine): 611 days "
                     "against 184 in unvaccinated controls, 1 - 184/611 = 0.70. The range spans "
                     "the three.",
          note="Single arm against a historical control in both. The stage II figure is the "
               "conservative end and is the one that matters for the early stages this line is "
               "built around. Local control was also measured directly: 2 local relapses in 26 "
               "dogs with complete surgery, and no distant metastasis in the 29 stage II-III "
               "dogs over the follow-up."),
    Input("kill.local_gene_transfer_shrinks", "dogs whose measurable local disease shrank under "
          "lipoplex gene transfer into the lesion", EFFICACY, MEASURED, ("finocchiaro2018",),
          "count", (4, 5),
          note="1 complete and 3 partial responses in the 5 dogs that had measurable local "
               "disease. This is the only SHRINKAGE measurement on this line in this disease, so "
               "it is the only basis for a kappa above 1, and it is local, not systemic."),
    Input("kill.checkpoint_antibody", "kappa for a caninised checkpoint antibody",
          EFFICACY, TRANSFERRED, ("maekawa2021",), "range", (0.40, 0.62),
          direction="DOWNWARD into this disease. The measurement is 143 days against a historical "
                    "54 in 29 dogs with lung-metastatic oral melanoma (1 - 54/143 = 0.62). "
                    "Melanoma carries a higher mutational burden and is the more immunogenic "
                    "tumour, so the same antibody should do less here; the ledger shrinks a "
                    "transferred efficacy again on top of this range. PD-L1 is however present "
                    "in canine mammary carcinoma (Nam 2022), so the target exists.",
          note="What is transferred is the SIZE of the effect, not the target's presence, which "
               "is measured in this disease separately."),
    Input("kill.bone_agent_bone_recurrence", "hazard ratio for recurrence in bone under an "
          "adjuvant bisphosphonate", EFFICACY, TRANSFERRED, ("ebctcg2015bis",),
          "ratio_ci", (0.72, 0.60, 0.86),
          direction="The SUBGROUP MATCHES and the species does not. In 18,766 women the effect "
                    "is confined to those who were postmenopausal when treatment began: bone "
                    "recurrence 0.72 (0.60-0.86) and breast cancer mortality 0.82 (0.73-0.93), "
                    "against no apparent effect at any endpoint in premenopausal women. The "
                    "patient here is spayed years before diagnosis, so she is in the "
                    "low-oestrogen state where the benefit exists rather than the state where it "
                    "is absent -- the one place in this line where the neutered assumption runs "
                    "FOR the dog. Against that, the species and the tumour differ, so the "
                    "transferred log-ratio is shrunk toward 1.",
          note="The meta-analysis found the benefit did not vary by bisphosphonate class, "
               "schedule, oestrogen-receptor status, nodes, grade or concomitant chemotherapy -- "
               "only by menopausal status. That is why the transfer keys on the patient's "
               "hormonal state and not on her tumour's receptors. Fractures fell too (0.85, "
               "0.75-0.97), which bears on this line's bone route, where 83% of deaths with bone "
               "disease follow a skeletal event."),
    Input("kill.radiation_node_positive", "hazard ratio for any recurrence under chest-wall and "
          "regional radiation after mastectomy, node-positive disease", EFFICACY, TRANSFERRED,
          ("ebctcg2014pmrt",), "ratio_ci", (0.68, 0.57, 0.82), applies_to=("stage IIIA",
          "stage IIIB"),
          direction="Transferred from 1,314 women with one to three positive nodes after "
                    "mastectomy and axillary dissection. The anatomy of the field is comparable "
                    "(chest wall plus the draining nodes) and the dog's chain drains the same "
                    "way; the species and the fractionation differ, so the ratio is shrunk "
                    "toward 1. Carried only for the node-positive strata, because the "
                    "node-negative figure in the same trials is the next entry.",
          note="In the same meta-analysis systemic therapy in both arms did not remove the "
               "benefit (0.67, 0.55-0.82), which is why radiation is not treated as redundant "
               "once a systemic programme is running."),
    Input("kill.radiation_node_negative", "hazard ratio for any recurrence under the same "
          "radiation in node-negative disease", EFFICACY, TRANSFERRED, ("ebctcg2014pmrt",),
          "ratio_ci", (1.06, 0.76, 1.48), applies_to=("stage 0", "stage I", "stage II"),
          direction="The same trials, the 700 women with a dissected axilla and no positive "
                    "node: no significant effect on locoregional recurrence, overall recurrence "
                    "1.06 (0.76-1.48) or breast cancer mortality 1.18 (0.89-1.55). The point "
                    "estimate is ADVERSE. Transferred with the same species caveat, and it is "
                    "the input that stops the programme irradiating a stage I dog.",
          note="A treatment whose transferred effect straddles 1 cannot pay for its own harm. "
               "This entry is live: the net-survival gate reads it."),
    Input("kill.proportional_benefit_is_flat_across_strata", "whether the proportional benefit of "
          "adjuvant chemotherapy varies by stage, size, grade or receptor status",
          EFFICACY, TRANSFERRED, ("ebctcg2012chemo",), "direction", "0",
          direction="Transferred as a SHAPE, not a size. Across about 100,000 women in 123 "
                    "trials the proportional reductions in breast cancer mortality were 'little "
                    "affected by age, nodal status, tumour diameter or differentiation, "
                    "oestrogen receptor status, or tamoxifen use'. The consequence, in the "
                    "trialists' own words, is that 'low absolute risk implies low absolute "
                    "benefit'. Harm carries no such scaling: it is paid per dog treated.",
          note="This is the measured basis for the per-stage net-survival gate. The asymmetry is "
               "not an assumption of this line; it is what the largest adjuvant dataset in the "
               "equivalent human disease reports."),
)

# =================================================================================================
# HARM. One row per agent per organ, each with the kind of event it counts, because a death and a
# gradable side effect cannot share a budget line. Where no anchor exists in any species the row
# is the drug class at its maximum tolerated dose, labelled CLASS_ASSUMPTION, never a flat sweep.
# =================================================================================================
LEDGER.add(
    # A CANINE RADIATION FRACTION IS AN ANAESTHETIC. A dog cannot be asked to lie still, so every
    # fraction is a separate general anaesthetic, and the course's anaesthetic risk is paid once
    # per fraction rather than once per course. Charging one episode for a whole course, which is
    # what this line did until it was checked, undercounts the course's mortality by the number of
    # fractions minus one.
    Input("procedure.radiation_fractions", "general anaesthetics needed to deliver the "
          "hypofractionated course, which is one per fraction", OCCUPANCY, CLASS_ASSUMPTION,
          (), "range", (4.0, 6.0),
          direction="The cited canine cohort (Rossi 2018) does not state its fractionation in the "
                    "abstract, so this is the CANINE HYPOFRACTIONATED CONVENTION rather than that "
                    "protocol's own number: weekly fractions over four to six weeks. It is "
                    "labelled a class assumption for that reason. It is NOT the human "
                    "twenty-five-fraction schedule the effect size is transferred from, which "
                    "would be far worse here; the direction of that mismatch is recorded against "
                    "the effect size, not against this count. SCOPE NOTE, found while checking "
                    "this: those four dogs had INFLAMMATORY mammary carcinoma, a presentation "
                    "this line puts outside its case. The agent's effect size does not come from "
                    "them -- it is transferred from 1,314 women -- so nothing load-bearing rests "
                    "on the wrong presentation, but the technique is described from a cohort the "
                    "line does not cover and the record should say so.",
          ),
    # CONDITIONED BY STAGE, NOT AVERAGED. The cited cohort stratifies 98,036 anaesthetised dogs
    # by physical status and the two bands differ 27-fold: 0.05% in healthy dogs (ASA 1-2, 95% CI
    # 0.04-0.07) against 1.33% in sick ones (ASA 3-5, 95% CI 1.07-1.60). One figure for every
    # stratum hides both ends, and it hides them in the direction that matters here: the whole
    # stage-0 finding is that added harm lands on dogs the operation already cured, so the harm
    # has to be the harm THAT STAGE's dog actually runs. The band the all-dog figure sits in
    # (0.17%) is three times the healthy figure and an eighth of the sick one, so it overcharges
    # the early strata and undercharges the late one.
    # THE STAGE DISTRIBUTION, so that a mixed-cohort anchor can be met by a mixed prediction
    # instead of by a single stratum's. Without it, comparing a stage-0 prediction with an
    # all-stage recurrence proportion passes or fails on a coincidence. Counts out of the same
    # 433 bitches whose per-stage outcomes this line already uses, so the weights and the
    # outcomes come from one cohort rather than two.
    Input("prevalence.stage_0", "share of operable invasive mammary carcinomas presenting at "
          "stage 0 (in situ)", OCCUPANCY, MEASURED, ("chocteau2019",), "count", (89, 433),
          about="mammary carcinoma",
          direction="Counted in the cohort this line takes its per-stage outcomes from: "
                    "89 of 433.",
          ),
    Input("prevalence.stage_i", "share of operable invasive mammary carcinomas presenting at "
          "stage I", OCCUPANCY, MEASURED, ("chocteau2019",), "count", (81, 433),
          about="mammary carcinoma",
          direction="Counted in the cohort this line takes its per-stage outcomes from: "
                    "81 of 433.",
          ),
    Input("prevalence.stage_ii", "share of operable invasive mammary carcinomas presenting at "
          "stage II", OCCUPANCY, MEASURED, ("chocteau2019",), "count", (79, 433),
          about="mammary carcinoma",
          direction="Counted in the cohort this line takes its per-stage outcomes from: "
                    "79 of 433.",
          ),
    Input("prevalence.stage_iiia", "share of operable invasive mammary carcinomas presenting at "
          "stage IIIA", OCCUPANCY, MEASURED, ("chocteau2019",), "count", (79, 433),
          about="mammary carcinoma",
          direction="Counted in the cohort this line takes its per-stage outcomes from: "
                    "79 of 433.",
          ),
    Input("prevalence.stage_iiib", "share of operable invasive mammary carcinomas presenting at "
          "stage IIIB", OCCUPANCY, MEASURED, ("chocteau2019",), "count", (105, 433),
          about="mammary carcinoma",
          direction="Counted in the cohort this line takes its per-stage outcomes from: "
                    "105 of 433.",
          ),
    # A GROWTH RATE PER STRATUM. The single rate below it was derived from stage IIIB's median
    # alone -- the stratum chosen because its plateau is smallest, so its median is least
    # contaminated by cured dogs -- and then applied to all five. That says a stage I dog's
    # residual grows as fast as a stage IIIB dog's, which contradicts the SAME COHORT's own
    # medians: 1,720 days against 163. It also flatters the whole line, because the kill a course
    # needs goes DOWN as growth goes up (g sits in the denominator of the requirement), so one
    # rate taken from the fastest stratum gives every stratum the easiest requirement it has.
    #
    # Derived identically for each, from that stratum's own fitted exponential component rather
    # than its raw median, which for stage 0 is contaminated by its 78% plateau: T = ln2 / lambda,
    # then g = ln(lethal / residual) / T. Same cohort, same formula, five numbers instead of one.
    Input("nh.growth_rate_stage_0", "net growth rate of the untreated residual tumour in "
          "stage 0, per day", OCCUPANCY, DERIVED, ("chocteau2019",), "range",
          (0.00331, 0.01214), about="mammary carcinoma",
          derivation="g = ln(lethal / residual) / T, with T = ln2 / lambda = 1565 days, the "
                     "median survival of the dogs this stratum's own fitted curve says the "
                     "operation did NOT cure (lambda = 0.000443 per day). The ends are the two "
                     "burden priors: residual 10^9 gives 0.00331 and residual 10^3 gives 0.01214",
          ),
    Input("nh.growth_rate_stage_i", "net growth rate of the untreated residual tumour in "
          "stage I, per day", OCCUPANCY, DERIVED, ("chocteau2019",), "range",
          (0.00331, 0.01214), about="mammary carcinoma",
          derivation="g = ln(lethal / residual) / T, with T = ln2 / lambda = 1565 days, the "
                     "median survival of the dogs this stratum's own fitted curve says the "
                     "operation did NOT cure (lambda = 0.000443 per day). The ends are the two "
                     "burden priors: residual 10^9 gives 0.00331 and residual 10^3 gives 0.01214",
          ),
    Input("nh.growth_rate_stage_ii", "net growth rate of the untreated residual tumour in "
          "stage II, per day", OCCUPANCY, DERIVED, ("chocteau2019",), "range",
          (0.00963, 0.03533), about="mammary carcinoma",
          derivation="g = ln(lethal / residual) / T, with T = ln2 / lambda = 538 days, the "
                     "median survival of the dogs this stratum's own fitted curve says the "
                     "operation did NOT cure (lambda = 0.001289 per day). The ends are the two "
                     "burden priors: residual 10^9 gives 0.00963 and residual 10^3 gives 0.03533",
          ),
    Input("nh.growth_rate_stage_iiia", "net growth rate of the untreated residual tumour in "
          "stage IIIA, per day", OCCUPANCY, DERIVED, ("chocteau2019",), "range",
          (0.01489, 0.05459), about="mammary carcinoma",
          derivation="g = ln(lethal / residual) / T, with T = ln2 / lambda = 348 days, the "
                     "median survival of the dogs this stratum's own fitted curve says the "
                     "operation did NOT cure (lambda = 0.001992 per day). The ends are the two "
                     "burden priors: residual 10^9 gives 0.01489 and residual 10^3 gives 0.05459",
          ),
    Input("nh.growth_rate_stage_iiib", "net growth rate of the untreated residual tumour in "
          "stage IIIB, per day", OCCUPANCY, DERIVED, ("chocteau2019",), "range",
          (0.05176, 0.18979), about="mammary carcinoma",
          derivation="g = ln(lethal / residual) / T, with T = ln2 / lambda = 100 days, the "
                     "median survival of the dogs this stratum's own fitted curve says the "
                     "operation did NOT cure (lambda = 0.006925 per day). The ends are the two "
                     "burden priors: residual 10^9 gives 0.05176 and residual 10^3 gives 0.18979",
          ),
    Input("harm.anaesthetic_death_early_stage", "share of anaesthetic episodes followed by an "
          "anaesthetic-related death within 48 hours, in a dog well enough to be ASA 1-2",
          HARM, MEASURED_OTHER_DOGS, ("brodbelt2008",), "range", (0.0004, 0.0007), period_days=1,
          event_kind=DEATH, about="any surgical procedure",
          direction="The published healthy-dog band, 0.05% (95% CI 0.04-0.07). A dog with an "
                    "operable mammary mass, no distant disease and no other illness is ASA 1-2 on "
                    "the cohort's own definition, so this is the band and not a transfer. Carried "
                    "for stages 0, I and II.",
          ),
    Input("harm.anaesthetic_death_late_stage", "share of anaesthetic episodes followed by an "
          "anaesthetic-related death within 48 hours, in a dog sick enough to be ASA 3-5",
          HARM, MEASURED_OTHER_DOGS, ("brodbelt2008",), "range", (0.0107, 0.0160), period_days=1,
          event_kind=DEATH, about="any surgical procedure",
          direction="The published sick-dog band, 1.33% (95% CI 1.07-1.60). Carried for stage "
                    "IIIB, whose dogs have extensive, often ulcerated local disease and 68% "
                    "cancer death within the first year -- not a well dog having a lump removed. "
                    "Stage IIIA draws between the two bands, because regional node involvement "
                    "does not by itself make a dog systemically unwell.",
          ),
    Input("harm.anaesthetic_death_per_episode", "share of anaesthetic episodes followed by an "
          "anaesthetic-related death within 48 hours, for this patient",
          HARM, DERIVED, ("brodbelt2008", "brodbelt2008b"), "range", (0.0005, 0.0017), period_days=1,
          event_kind=DEATH,
          derivation="CEPSAF, 98,036 anaesthetised dogs: 0.05% in healthy dogs of physical "
                     "status 1-2 (1 in 1,849; 0.04-0.07%) and 0.17% over all dogs (1 in 601; "
                     "0.14-0.19%). This patient IS physical status 1-2 -- she is otherwise "
                     "healthy and the tumour is operable and has not spread -- so the healthy "
                     "figure is the floor. The case-control arm of the same enquiry found the "
                     "odds rise with age, with intended duration and for a major rather than a "
                     "minor procedure; she is ten or eleven and a bilateral chain mastectomy is "
                     "long and major, so the all-dog figure is taken as the ceiling. The prior "
                     "spans the two measured values rather than extrapolating past either.",
          note="This line's patient genuinely sits in the healthy band, which a line whose "
               "patient arrives with an intracranial mass or a bleeding spleen does not. The "
               "figure is per EPISODE, so a programme with four operations pays it four times."),
    Input("harm.operative_death", "share of mammary operations followed by a death around the "
          "time of surgery", HARM, MEASURED, ("kim2024",), "count", (0, 95), period_days=1, event_kind=DEATH,
          note="Zero of 95. The Jeffreys posterior still charges about 0.5%, which is the right "
               "treatment of a zero numerator over a small denominator."),
    Input("harm.wound_complication", "share of mammary operations followed by a wound infection",
          HARM, MEASURED, ("kim2024",), "count", (12, 95), period_days=1, event_kind=SERIOUS),
    Input("harm.cytotoxic_marrow_per_cycle", "share of dogs with a dose-limiting marrow event per "
          "cycle of a cytotoxic at its maximum tolerated dose", HARM, CLASS_ASSUMPTION, (),
          "count", (1, 6), period_days=28, event_kind=SERIOUS,
          direction="The class at its maximum tolerated dose. A 3+3 design declares the dose "
                    "tolerated when one of six dogs has a dose-limiting event, so one of six is "
                    "what 'tolerated' means, and the Jeffreys posterior over it is the honest "
                    "spread. Carboplatin with toceranib in dogs puts the limit on NEUTROPENIA "
                    "specifically and forces carboplatin down from 300 to 200 mg/m2 when the two "
                    "run together (Wouda 2018), so the marrow is the organ this row belongs to.",
          note="Labelled a class assumption and not a measurement. It is the only way to charge "
               "an agent whose own event rate in this disease is not published."),
    Input("harm.cytotoxic_gut_per_cycle", "share of dogs with a dose-limiting gut event per cycle "
          "of a cytotoxic at its maximum tolerated dose", HARM, CLASS_ASSUMPTION,
          ("wouda2018",), "count", (1, 6), period_days=28, event_kind=SERIOUS,
          direction="As above; gastrointestinal events were the other dose-limiting category in "
                    "the canine phase I design, so the class charge is carried on both organs "
                    "rather than concentrated on one."),
    Input("harm.anthracycline_platinum_hospitalisation", "share of dogs hospitalised for toxicity "
          "on an accelerated doxorubicin and carboplatin protocol", HARM, MEASURED_OTHER_DOGS,
          ("frimberger2016",), "count", (2, 38), period_days=140, event_kind=SERIOUS,
          direction="Measured in 38 dogs with osteosarcoma, not with this disease. The protocol "
                    "is more intense than an adjuvant mammary protocol would be, so as a charge "
                    "for a mammary programme it errs high; the ledger inflates a transferred "
                    "harm again on top of that. No treatment-related death occurred in the "
                    "cohort, so the death row for this pair rests on the zero numerator.",
          note="5.2% in the paper's own words."),
    Input("harm.firocoxib_gut_withdrawal", "share of dogs withdrawn for gastrointestinal side "
          "effects on firocoxib 5 mg/kg daily for a year", HARM, MEASURED_OTHER_DOGS,
          ("autefage2011",), "count", (2, 39), event_kind=SERIOUS, period_days=364,
          direction="A WHOLE-YEAR RATE, which is why period_days is set: two of 39 dogs were "
                    "withdrawn over 52 weeks, not two of 39 per 28-day cycle, and compounding it "
                    "over thirteen cycles of itself would be counting the same year thirteen "
                    "times. Measured over 52 weeks in 39 dogs with osteoarthritis, which is the "
                    "right "
                    "DURATION for an adjuvant course and the wrong disease. Direction unclear "
                    "and therefore treated as unfavourable: a dog on chemotherapy has a gut "
                    "already under insult, so the rate here is more likely a floor than a "
                    "ceiling, and the ledger inflates it."),
    Input("harm.piroxicam_death", "treatment deaths among dogs given piroxicam after surgery for "
          "this disease", HARM, MEASURED, ("lavalle2012",), "count", (1, 5), period_days=180, event_kind=DEATH,
          note="One of five, acute haemorrhagic gastroenteritis, attributed by the authors to the "
               "drug. THIS NUMBER MAY NOT BE MOVED TO FIROCOXIB. Piroxicam inhibits COX-1 as "
               "well as COX-2 and COX-1 inhibition is the mechanism of gastrointestinal "
               "ulceration; firocoxib is COX-1 sparing at this dose. In the same trial the nine "
               "dogs on firocoxib for six months had no side effects at all. The comparison is "
               "the reason the catalogue carries firocoxib and not piroxicam."),
    Input("harm.toceranib_serious", "share of dogs with a grade 3 or 4 adverse event on adjuvant "
          "toceranib", HARM, MEASURED_OTHER_DOGS, ("yamazaki2020",), "count", (5, 42), period_days=180,
          event_kind=SERIOUS,
          direction="Measured in a randomised adjuvant trial in dogs with solid tumours that "
                    "included no mammary cases; the dose and schedule are the ones a mammary "
                    "programme would use, so the transfer is of the same exposure to a different "
                    "tumour, and the direction is neutral to unfavourable. 18 of 42 dogs had an "
                    "event of any grade and none was grade 5."),
    Input("harm.lapatinib_serious", "share of dogs with a grade 3 adverse event on lapatinib",
          HARM, MEASURED, ("kim2026lapatinib",), "count", (1, 15), period_days=365, event_kind=SERIOUS,
          about=METASTATIC,
          note="One raised ALT of 15 dogs; 9 of 15 had an event of any grade, predominantly "
               "grade 1-2. The cohort is stage IV-V, i.e. sicker than this line's patient."),
    Input("harm.zoledronate_kidney_serious", "share of dogs that stopped zoledronate for "
          "azotaemia", HARM, MEASURED_OTHER_DOGS, ("vidal2021",), "count", (2, 44), period_days=180,
          event_kind=SERIOUS,
          direction="Measured in 44 dogs given zoledronate for bone disease of other kinds. "
                    "Acute kidney injury of any grade occurred in 6 of 44 and was mostly mild to "
                    "moderate. The transfer is to the same drug at the same dose in a dog with "
                    "better kidneys, so this errs high."),
    Input("harm.checkpoint_any_grade", "share of dogs with a treatment-related adverse event of "
          "any grade on a caninised checkpoint antibody", HARM, MEASURED_OTHER_DOGS,
          ("maekawa2021",), "count", (15, 29), period_days=90, event_kind=ANY_GRADE,
          direction="Measured in 29 dogs with metastatic melanoma. Immune-related toxicity "
                    "depends on the host and the dose rather than on which tumour is being "
                    "treated, so the transfer to another tumour in the same species is close; "
                    "the ledger still inflates it."),
    Input("harm.vaccine_in_the_bed_serious", "share of dogs with a grade 2 or worse event under "
          "lipoplex gene transfer into the tumour bed and the vaccine that follows it",
          HARM, MEASURED, ("finocchiaro2018",), "count", (0, 36), period_days=540, event_kind=SERIOUS,
          note="Every adverse event in the trial was grade 1 or less: induration at the vaccine "
               "site in 2 of 36 and reduced activity in 5 of 36, no treatment death. The zero "
               "numerator over 36 dogs still carries a Jeffreys charge of about 1.4%, which is "
               "what keeps this from reading as a free treatment."),
    Input("harm.radiation_field_serious", "share of dogs with a grade 3 or worse event in the "
          "irradiated field", HARM, CLASS_ASSUMPTION, ("rossi2018",), "count", (1, 6), period_days=21,
          event_kind=SERIOUS,
          direction="No per-dog rate for chest-wall radiation in this disease was found, so the "
                    "class at its tolerated dose is charged, on the skin and the lung of the "
                    "field. The one canine series that irradiated this region (4 dogs, "
                    "hypofractionated, alongside three drugs; Rossi 2018) reports only mild skin "
                    "and gut events, which would put the true figure below the class charge; the "
                    "class charge is kept because four dogs cannot support a rate."),
)


# =================================================================================================
# ACCESS. How much of the drug that is in the blood reaches the cells at a site, as a fraction of
# what reaches a freely perfused site. Only the barriers that an occupied site actually sits
# behind need a figure: everything fed by continuous, fenestrated or sinusoidal vessels takes 1.0
# by definition of the barrier class, and that includes this disease's eye row, because the
# tumour there is uveal and the choroid is fenestrated.
#
# Rule 14 was worked before any of these were called unmeasured: for "does the drug reach a
# deposit behind an intact blood-brain barrier" the measurable proxy is THE CONCENTRATION IN
# RESECTED TUMOUR TISSUE, and for this tumour type it has been measured.
# =================================================================================================
LEDGER.add(
    Input("access.platinum_into_csf", "fraction of the active platinum in plasma water that "
          "reaches the cerebrospinal fluid across an intact barrier", ACCESS, TRANSFERRED,
          ("jacobs2005",), "range", (0.016, 0.038),
          direction="Measured in nonhuman primates with an INTACT barrier, which is the state of "
                    "the dog this line treats: carboplatin 2.6%, cisplatin 3.7%, oxaliplatin "
                    "1.6% of the plasma-ultrafiltrate exposure, after separating active drug "
                    "from inert platinum. The direction across species is neutral, since the "
                    "barrier is built the same way. THE MORE FLATTERING FIGURE IS REJECTED ON "
                    "PURPOSE: free carboplatin in children gives a CSF-to-plasma ratio of 0.28 "
                    "(0.17-0.46), ten times higher, but every one of those five children carried "
                    "a ventricular-peritoneal shunt and four had been operated on weeks earlier, "
                    "and the authors attribute the spread to exactly those anatomical "
                    "alterations. A barrier that has been opened surgically is not the barrier "
                    "in an adjuvant dog.",
          note="Carried for the cytotoxic class. The same reasoning is why an agent chosen for "
               "the brain route has to be chosen on its own measurement, not on this one."),
    Input("access.lapatinib_in_resected_brain_tumour", "concentration of lapatinib measured in "
          "surgically resected brain metastases of this tumour type, micromolar",
          ACCESS, TRANSFERRED, ("morikawa2015",), "range", (1.0, 6.5), bound="ceiling",
          direction="A MEASUREMENT IN THE TISSUE, in human patients, but NOT in the state this "
                    "line treats, and the difference runs against the programme. Four patients "
                    "with breast cancer brain metastases took lapatinib 1250 mg and the drug was "
                    "assayed in the RESECTED deposit: median 1.0 to 6.5 micromolar, tissue-to-"
                    "serum 0.19 to 9.8. A deposit large enough to resect is one that enhances "
                    "with gadolinium, and enhancement IS the barrier already broken -- the same "
                    "objection this line raised against the shunted-children platinum figure, and "
                    "it applies to this figure too. The dog treated here carries a micrometastasis "
                    "behind an INTACT barrier, so this is a CEILING for the state at issue, not a "
                    "measurement of it. Other differences: the tumour type is the human "
                    "counterpart of this disease and the dose is the human dose, so what transfers "
                    "is the FACT of penetration and the order of magnitude; the species difference "
                    "in clearance pushes in an unknown direction and the range is kept wide for "
                    "it.",
          note="CORRECTED, against the programme. It was first written as a measurement in the "
               "compartment at issue, which overstated it: the compartment at issue is tumour "
               "behind an unbroken barrier and a resected metastasis is not that. The proxy that "
               "WOULD settle it is a concentration in gadolinium-NON-ENHANCING tumour, which is "
               "what an intact barrier looks like on a scan; this cohort does not report its "
               "assays split by enhancement, and no such split was found for lapatinib. The entry "
               "still earns its place by keeping the brain row off a rodent ratio, and it is read "
               "against the next input, never alone: a concentration means nothing without the "
               "concentration that kills. Since the brain row is OPEN either way, the correction "
               "changes the reason rather than the verdict -- which is the only reason it is safe "
               "to state so plainly."),
    Input("access.lapatinib_ic50_canine_mammary_cells", "lapatinib concentration that halves "
          "proliferation of canine mammary carcinoma cells, micromolar", EFFICACY, TRANSFERRED,
          ("leisfilho2021",), "range", (0.1, 3.0),
          direction="Cells, not dogs: measured in cultures grown from canine mammary carcinomas, "
                    "so it is the right disease and the right species but not a living tumour. "
                    "A cultured cell is easier to kill than one in a tumour, which has a "
                    "diffusion distance, a stroma and a fraction of cells not cycling, so the "
                    "concentration needed in a dog is HIGHER than this: the figure is carried as "
                    "the lower end of what is required, which makes the comparison against the "
                    "measured brain-tissue concentration harder to pass, not easier.",
          note="Four primary and two paired metastatic canine mammary carcinoma cell cultures "
               "were treated at 100, 500, 1000 and 3000 nM; proliferation fell in every culture "
               "and the cultures expressing most HER2 were the most sensitive. The potency is "
               "therefore measured in THIS disease's own cells while the exposure is measured in "
               "the human compartment -- the two halves come from different places on purpose, "
               "because that is where each is measured."),
    Input("access.antibody_into_perfused_tissue", "fraction of an antibody's plasma exposure that "
          "reaches the interstitium of a freely perfused tissue", ACCESS, CLASS_ASSUMPTION, (),
          "range", (0.1, 0.5),
          direction="A class figure, not a measurement of any antibody used here. Large proteins "
                    "cross continuous endothelium slowly and the interstitial-to-plasma ratio "
                    "for immunoglobulin sits well below one in every tissue it has been measured "
                    "in. The range errs generous at the top so that an antibody is not excluded "
                    "by an access figure chosen to exclude it.",
          note="Not used for the lymph node row, which an antibody reaches through lymph rather "
               "than across endothelium, nor for the blood row."),
    Input("access.into_a_body_cavity", "fraction of plasma exposure that reaches the fluid in a "
          "body cavity with no blood supply of its own", ACCESS, CLASS_ASSUMPTION, (), "range",
          (0.15, 0.6),
          direction="A class figure for a small molecule entering pleural fluid, which fills by "
                    "bulk filtration rather than by perfusion, so the fluid lags plasma and "
                    "equilibrates toward the unbound fraction. Stated as a wide prior and swept. "
                    "The direction is unfavourable for a protein-bound drug and favourable for a "
                    "small unbound one.",
          note="The pleural row is also reachable directly, which is why the catalogue carries a "
               "local option for it."),
    Input("access.small_molecule_into_bone_lesion", "fraction of plasma exposure that reaches a "
          "tumour deposit walled by mineralised bone", ACCESS, CLASS_ASSUMPTION, (), "range",
          (0.2, 0.6),
          direction="A class figure for an ordinary small molecule: flow through mineralised "
                    "bone is low and a lesion inside it is partly walled off. Swept. A "
                    "bone-seeking agent is the exception and takes its own figure below.",
          note="This is the figure the bone route is scored against for every agent that is not "
               "bone-seeking."),
    Input("access.bisphosphonate_into_bone", "concentration of a bisphosphonate at mineralised "
          "bone relative to a freely perfused site", ACCESS, TRANSFERRED, ("ebctcg2015bis",),
          "range", (1.0, 5.0), bound="floor",
          direction="A bisphosphonate binds hydroxyapatite, so bone is the one site where the "
                    "agent concentrates rather than equilibrates; the figure is a FLOOR at 1.0 "
                    "by the chemistry of the class. The width above 1 is not used to claim extra "
                    "kill -- the bone effect is carried as the measured hazard ratio, not as a "
                    "concentration -- so this entry only prevents the bone route from charging a "
                    "bone-seeking drug the poor access of a drug that is not.",
          note="Same reasoning the histiocyte line used for clodronate, reached independently "
               "here from the drug's own chemistry rather than carried over."),
)


# =================================================================================================
# THE TRANSPLANT CLASS, which the first pass nearly threw away. The modality IS performed in dogs
# and its cost IS measured, so it belongs in the model and the gates decide it, rather than being
# excluded on the usual grounds.
# =================================================================================================
LEDGER.add(
    Input("harm.transplant_death", "share of dogs that died of the transplant itself",
          HARM, MEASURED_OTHER_DOGS, ("willcox2012", "warry2014"), "count", (4, 39), period_days=30,
          event_kind=DEATH,
          direction="Measured in dogs, in the two published canine autologous peripheral-blood "
                    "transplant series: 2 of 24 with B-cell lymphoma and 2 of 15 with T-cell "
                    "lymphoma died in hospital, and one further B-cell dog died at day 45 with "
                    "delayed engraftment, which this row does not count and the gate therefore "
                    "under-charges. The procedure is the same procedure; the patient here has "
                    "better marrow reserve than a dog in lymphoma remission after induction, "
                    "which pushes the figure DOWN, while she is older, which pushes it up.",
          note="About one dog in ten. This is the number that decides the class, and it decides "
               "it differently in each stratum, which is the whole point of the per-stage gate: "
               "a 10% treatment death is unarguable in a stratum whose cancer kills 68% in a "
               "year and indefensible in one whose cancer kills 3%."),
    Input("kill.high_dose_with_stem_cell_support", "recurrence hazard ratio for high-dose "
          "chemotherapy with autologous stem-cell support", EFFICACY, TRANSFERRED,
          ("pedrazzoli2015",), "ratio_ci", (0.87, 0.80, 0.95),
          direction="Transferred from individual data for 15 randomised trials in high-risk "
                    "primary breast cancer, where the European group's reading is that a "
                    "recurrence-free survival benefit 'has been clearly documented in unselected "
                    "patient populations' while overall survival was not improved except "
                    "plausibly in HER2-negative and triple-negative disease. Two things make the "
                    "transfer to this disease closer than usual: the receptor profile matches "
                    "(267 of 350 canine tumours are ER-negative and PR-negative, i.e. the "
                    "subgroup in which the human effect is most plausible), and the mechanism is "
                    "dose, which does not depend on species. Against it: the human overall-"
                    "survival result was neutral, so the ratio is carried on RECURRENCE and the "
                    "ledger shrinks it toward 1.",
          note="THE CLASS IS NOT EXCLUDED FOR WANT OF A SURVIVAL BENEFIT. It is in the model with "
               "a documented effect on recurrence and a measured canine procedural death rate, "
               "and the gates decide it. That is the opposite of how a first pass would have "
               "handled it ('no canine mammary data'), which is the mistake this line is under "
               "standing instructions not to repeat."),
)


# =================================================================================================
# ONE-OFF LOG-KILLS. An operation and a depot do not act at a rate: they take the burden down
# once. Both entries are natural logarithms of the fold reduction, and both are bounded well
# below what the raw survival difference would suggest, for the reason written in each.
# =================================================================================================
LEDGER.add(
    Input("surgery.log_kill_complete_margin", "extra reduction in residual burden, in natural "
          "logs, from a complete rather than an incomplete margin", EFFICACY, DERIVED,
          ("tran2016", "hornfeldt2023", "kim2024"), "range", (3.0, 6.0),
          derivation="The measured difference is 872 days against 70 with an incomplete margin, "
                     "and 1,098 against 68 in stages 1-3 (Tran 2016); a dirty margin cut median "
                     "survival from 992 to 324 days in the Korean series. THE MEASURED RATIO MAY "
                     "NOT BE READ AS BURDEN. At the growth bar above, 1,030 extra days would "
                     "correspond to about 79 natural logs of burden, which is more cells than a "
                     "dog contains, so most of the measured difference cannot be the quantity of "
                     "tumour left behind: margin status is also a MARKER of how far the local "
                     "disease had spread, and the two cannot be separated in these cohorts. The "
                     "prior is therefore set at 3 to 6 natural logs -- a complete excision leaves "
                     "somewhere between a twentieth and a four-hundredth of what an incomplete "
                     "one leaves -- which is what a change in the quality of an excision can "
                     "plausibly do, and the rest of the measured gap is attributed to the marker "
                     "effect and is NOT credited to the operation.",
          note="This entry exists to stop the largest number in the dataset being spent twice. "
               "The same 872 days is the reason the programme starts from a complete margin, and "
               "it may not then also be banked as a log-kill."),
    Input("surgery.log_kill_local_gene_transfer", "reduction in burden in the operated field, in "
          "natural logs, from lipoplex gene transfer into the bed", EFFICACY, DERIVED,
          ("finocchiaro2018",), "range", (1.0, 3.0),
          derivation="Two independent readings of the same trial. SHRINKAGE: of the five dogs "
                     "with measurable local disease, three had a partial response and one a "
                     "complete response; a partial response is at least a 30% fall in diameter, "
                     "which is 1.05 natural logs of volume, and a complete response is below "
                     "detection, which is at least 2 to 3. LOCAL CONTROL: 2 local relapses in 26 "
                     "dogs with a complete margin, against 76 of 350 in the untreated series -- "
                     "a fall from 22% to 8%, which at this growth bar is of the same order. The "
                     "range spans the two readings and is capped at 3 because a complete "
                     "response is a detection limit, not a measurement of zero.",
          note="The only agent on this line with measured shrinkage, and it acts at one site."),
    Input("kill.dichloroacetate_shrinkage", "reduction in tumour volume, in natural logs, in a dog "
          "that responds to oral dichloroacetate", EFFICACY, MEASURED, ("kluthcovsky2024",),
          "range", (0.368, 2.354), bound="ceiling", about=THIS_DISEASE,
          derivation="Per-dog volumes before and after 15 days of 10 mg/kg every 12 h, restricted to "
                     "the MALIGNANT responders because this line's scope makes a benign tumour a "
                     "precursor state and not the disease: case 1 solid carcinoma 13.8->1.3, case 3 "
                     "solid carcinoma grade I 95.6->25.7, case 6 carcinoma in mixed tumour grade II "
                     "33.2->18.8, case 7 carcinoma in mixed tumour grade I 1.0->0.6, case 8 "
                     "carcinoma in mixed tumour 13.9->9.2, case 9 tubular carcinoma grade I "
                     "3.9->2.7 cm3. Falls of 90.5% down to 30.8% = 2.354 to 0.368 natural logs. THE "
                     "RANGE IS UNCHANGED BY THE RESTRICTION, because the strongest and the weakest "
                     "responders are both malignant and the three benign ones (76.0%, 64.2%, 44.9%) "
                     "sit between them; only the RATE changes, 9 of 19 to 6 of 16. A CEILING RATHER "
                     "THAN A VALUE: volume is width x length x height by CALIPER on days 0, 7 and "
                     "15, no imaging, up to three lesions summed, and the authors warn in their own "
                     "words that \"several factors contribute to the final volume of a solid tumor, "
                     "such as the estrous cycle, connective tissue edema\" -- the same sentence "
                     "naming inflammation and mastitis -- and that the variation \"should be "
                     "evaluated with caution\". They separately report erythema and swelling "
                     "falling. So an unknown part of each fall is oedema resolving rather than "
                     "tumour leaving, and the measurement bounds the truth from above. No control "
                     "arm either.",
          note="THE MOST USEFUL SHRINKAGE MEASUREMENT ON THIS LINE, for a reason that has nothing to "
               "do with its size: IT IS AN ORAL DRUG. The injected virus has the same kind of "
               "evidence but cannot be given to a deposit nobody can find, which is the whole "
               "adjuvant problem; a tablet reaches an invisible deposit by construction. Its cohort "
               "also covers the strata this line is least able to evidence -- tumours of 1.0 to "
               "107.8 cm3, no distant metastasis, 1 of 8 nodes positive -- so unlike every other "
               "kill here it is not an advanced-disease figure. As a SUSTAINED rate even the "
               "weakest responder gives kappa 4.18 in stage I against a requirement of 4.31, and "
               "the strongest 21.3. SCORED AS A ONE-OFF over the measured 15 days, which is the "
               "conservative reading, with the sustained one stated as the condition. THE CATCH IS "
               "THE RESPONSE RATE, 9 of 19, and that is a prevalence problem of the same shape that "
               "retired HER2 and IGF1R here -- except that a response is a STATE OF THE DOG rather "
               "than an unmeasurable antigen, so the verdict is reported in both states with the "
               "prior, never gated on finding out which."),
    Input("response.bed_gene_transfer", "dogs whose tumour responded to the gene-transfer depot, "
          "of those in whom a measurable lesion was left to assess", EFFICACY, MEASURED,
          ("finocchiaro2018",), "count", (4, 5), about=THIS_DISEASE,
          derivation="One complete and three partial responses in the five dogs with measurable "
                     "disease left to assess. THE DEPTH FIGURE AND THIS RATE COME FROM THE SAME "
                     "FIVE DOGS, so the log-kill is what a RESPONDER got and this is the chance of "
                     "being one. The surrounding trial holds 36 dogs, but the other 31 had no "
                     "measurable lesion to respond, which is why the denominator is 5 and not 36.",
          note="Charging the responder's depth to a non-responder is the per-dog-state-as-a-rate "
               "fault in its generous direction, and it is what this input exists to stop."),
    Input("response.in_situ_cpmv", "dogs whose injected tumour fell in volume, of those given the "
          "virus", EFFICACY, MEASURED, ("valdivia2023",), "count", (11, 11), about=THIS_DISEASE,
          derivation="All 11 dogs given the virus had a fall in the injected lesion's volume, "
                     "5.8% to 63.2%.",
          note="EVERY dog in this cohort responded, so the per-dog gate is inert for this agent BY "
               "MEASUREMENT rather than by assumption. Kept explicit so the gate is seen to have "
               "been asked of this agent too, and so that a later cohort containing a "
               "non-responder changes the model by changing this number rather than by needing "
               "the gate to be invented again."),
    Input("response.dichloroacetate", "dogs whose tumour volume fell on oral dichloroacetate, of "
          "those given it", EFFICACY, MEASURED, ("kluthcovsky2024",), "count", (6, 16),
          about=THIS_DISEASE,
          derivation="9 of 19 dogs reduced over 15 days, 9 stable, 1 progressed. Restricted to the "
                     "MALIGNANT dogs, which the paper puts at 16 of 19 (84.2%): three of the nine "
                     "responders were benign by the per-case table (complex adenoma, fibroadenoma, "
                     "benign mixed tumour), leaving 6 of 16. TWO INTERNAL INCONSISTENCIES IN THE "
                     "SOURCE, recorded rather than resolved: its Methods says 25 animals while the "
                     "rest reports 19, and its Discussion refers to FIVE benign dogs showing "
                     "reduction where its own per-case table shows THREE. The table is used because "
                     "it is per-case, and the discrepancy is why this figure is not treated as "
                     "firmer than it is.",
          note="Read as a state of the dog, not as a gate. Tumours scoring COX-2 at 3 and 4 were "
               "significantly associated with stable disease or progression, which is a direction "
               "rather than a predictor and is not used."),
    Input("harm.dichloroacetate_anaemia_any_grade", "dogs with anaemia of any grade on oral "
          "dichloroacetate, of those given it", HARM, MEASURED, ("kluthcovsky2024",), "count",
          (5, 19), period_days=15, event_kind=ANY_GRADE, about=THIS_DISEASE,
          derivation="Grade 1 anaemia in five of 19 (26.3%) over fifteen days, with haematocrit "
                     "falling from a mean 47.8% to 43.6% (p=0.02) and leukocytes from 11.7 to 9.6 "
                     "x10^3/uL (p=0.04). No neutropenia or thrombocytopenia, and no dog stopped.",
          note="CHARGED, NOT JUST NOTED. The serious-event row for this agent is a true zero and the "
               "whole-course budget reads serious events, so without this row the agent would enter "
               "the model looking free of harm, which it is not. Fifteen days is the measured "
               "exposure; a drug that moved haematocrit four points in a fortnight is the row to "
               "watch if it is ever given across the course rather than before one operation."),
    Input("harm.dichloroacetate_serious", "dogs with a serious adverse event on oral "
          "dichloroacetate, of those given it", HARM, MEASURED, ("kluthcovsky2024",), "count",
          (0, 19), period_days=15, event_kind=SERIOUS, about=THIS_DISEASE,
          derivation="No grade 2 or worse event and no dog stopped the drug. Everything reported was "
                     "grade 1: vomiting in two dogs after seven days, diarrhoea in one, anaemia in "
                     "five (26.3%).",
          note="A zero numerator, so the Jeffreys posterior over-charges. The grade 1 anaemia is "
               "real and is the row to watch if this drug is ever given for the whole course rather "
               "than a fortnight: haematocrit fell 47.8% to 43.6% (p=0.02) and leukocytes 11.7 to "
               "9.6 x10^3/uL (p=0.04) in fifteen days, with no neutropenia or thrombocytopenia. "
               "Fifteen days is the measured exposure and the whole-course gate compounds over it."),
    Input("harm.in_situ_cpmv_serious", "dogs with a serious adverse event on intratumoral cowpea "
          "mosaic virus, of those given it", HARM, MEASURED, ("valdivia2023",), "count", (0, 11),
          period_days=17, event_kind=SERIOUS, about=THIS_DISEASE,
          derivation="No adverse reaction in the four hours after either injection in any of the 11 "
                     "dogs; haematocrit and haemoglobin unchanged. One dog's quality of life "
                     "worsened, from suture-related itching after the operation rather than from "
                     "the injections.",
          note="A zero numerator, so the Jeffreys posterior over-charges rather than under-charges. "
               "The transient anaemia and the renal death in sergent2024 are NOT charged here: "
               "those dogs were also receiving anti-PD-1, and the authors do not attribute the "
               "death to treatment, so attributing it to this agent would move a harm from one "
               "agent to another on nothing but co-administration."),
    Input("surgery.log_kill_in_situ_cpmv", "reduction in burden, in natural logs, from two "
          "intratumoral injections of empty cowpea mosaic virus", EFFICACY, MEASURED,
          ("valdivia2023",), "range", (0.060, 1.000),
          about=THIS_DISEASE,
          derivation="Volume reduction of the INJECTED tumour by the day of surgery, 11 dogs, every "
                     "one of them reduced: 5.8% in the weakest responder (P2) to 63.2% in the "
                     "strongest (P11), over days 12-17. As natural logs of volume, ln(1/0.942) = "
                     "0.060 and ln(1/0.368) = 1.000. Reported as the OBSERVED reduction, which is "
                     "conservative: the reduction is net of the tumour's own growth over the same "
                     "fortnight, so the true kill is larger by g*t.",
          note="THE FIRST AGENT ON THIS LINE WHOSE EVIDENCE TYPE CAN PASS A KAPPA OF 1.0, and the "
               "reason it matters is structural rather than a matter of degree. A kill read off a "
               "survival ratio is bounded by 1 whatever the ratio; a measured shrinkage is not "
               "bounded at all. Converted through this line's identity, even the WEAKEST of the 11 "
               "responders gives kappa 1.53 in stage 0/I against a requirement of 4.31, and the "
               "strongest gives 9.93, which clears. THE ARM IS WHAT LIMITS IT: this was measured by "
               "injecting a MEASURABLE, MACROSCOPIC tumour, and the programme this line scores is "
               "adjuvant -- you cannot inject a deposit you cannot find. It is therefore credited "
               "ONLY at the operated field, and only because a bed route is mechanically available "
               "there, the same route the gene-transfer depot already uses. THE ABSCOPAL HALF DOES "
               "NOT CARRY: the paper's abstract reports reduction in non-injected tumours, but the "
               "per-lesion table shows no effect on contralateral grade I carcinomas and growth in "
               "two of P7's, with the contralateral responses falling in BENIGN masses. So the "
               "distant sites get nothing from this agent. Lung-metastasis shrinkage was measured "
               "in the companion study (sergent2024) -- in P5 two of five nodules became "
               "undetectable and two partially responded by day 94, while P6's went from stable to "
               "progressive -- which is 1 responder of 2 metastatic dogs and is far too thin to "
               "carry a distant-site kill."),
)


# =================================================================================================
# CLEARANCE, which is a different measurement from survival and from response.
#
# A kill read off a survival ratio can never exceed the growth rate by construction: if the dogs
# still died of the cancer, the tumour was never cleared, only slowed. So a model that reads every
# kill off a survival ratio can never close a site, whatever the ratio. The measurement that bears
# on clearance is the share of treated dogs who never develop the disease at a site at all, over a
# follow-up long enough to count, and for this disease it exists.
# =================================================================================================
LEDGER.add(
    Input("clear.distant_free_under_bed_and_vaccine", "dogs with stage II or III disease who "
          "developed NO distant metastasis under gene transfer into the bed and the vaccine that "
          "follows it", EFFICACY, MEASURED, ("finocchiaro2018",), "count", (0, 29),
          note="Zero of 29, with a cancer-specific median survival beyond 1,498 days in the whole "
               "cohort of 36 -- which is a plateau, not a long tail, and a plateau is the shape "
               "that clearance makes. Against it: single arm, historical controls (579 days at "
               "stage II and 252 at stage III), and 29 dogs cannot measure a small failure rate. "
               "The Jeffreys posterior over 0 of 29 puts the failure rate near 1.7%, which this "
               "line does not believe and does not use as a kill; what it uses is the comparison "
               "with the 44% of untreated dogs who progress."),
    Input("clear.local_relapse_under_bed_gene_transfer", "dogs with a complete margin who relapsed "
          "in the operated field under gene transfer into the bed", EFFICACY, MEASURED,
          ("finocchiaro2018",), "count", (2, 26),
          note="Against 76 of 350 in the untreated series, which is the comparison the local "
               "figure rests on. This is a CLEARANCE reading of one site, which is what a local "
               "agent can be asked for; the response reading of the same trial (1 complete and 3 "
               "partial responses in 5 dogs with measurable disease) is carried separately and is "
               "not allowed to close anything on its own."),
    Input("clear.share_of_sites_cleared_by_the_programme", "share of occupied sites the recorded "
          "programme clears, read from the trial's own outcomes rather than from a kill rate",
          EFFICACY, DERIVED, ("finocchiaro2018", "nguyen2018"), "range", (0.50, 0.95),
          bound="ceiling",
          derivation="A CEILING, AND THE HORIZON IS WHY. Two readings of the same trial, each "
                     "against the untreated series. "
                     "DISTANT: 0 of 29 stage II-III dogs developed distant metastasis, against "
                     "44% of 350 untreated dogs who progressed -- on the face of it a complete "
                     "clearance of the distant sites, which 29 dogs cannot establish; the top of "
                     "the range is set at 0.95 rather than 1.0 for that reason. LOCAL: 2 of 26 "
                     "relapsed in the field against 76 of 350, i.e. 7.7% against 21.7%, a "
                     "clearance of about 64% of the dogs who would otherwise have relapsed "
                     "there. The bottom of the range is set below that at 0.50 because the "
                     "comparison is with a historical cohort from another country and another "
                     "decade, and because the trial's own stage II dogs gained least.",
          note="THE ONLY INPUT ON THIS LINE THAT CAN CLOSE A SITE, and it is read as a share of "
               "dogs rather than as a kill rate. It enters the model as an outcome calibration, "
               "beside the rate-based path and never multiplied by it. "
               "THE HORIZONS DO NOT MATCH, and that is why it is flagged as a ceiling rather than "
               "left as a range. The treated trial reports survival as 22 of 36 past one year, 13 "
               "past two and 4 past three; so most of its dogs had NOT reached two years when the "
               "event counts were taken, while both comparator cohorts are two-year outcome "
               "series. Comparing events at a short horizon against events at a long one credits "
               "a delay as a prevention, which is the same error as converting a time ratio into "
               "a hazard reduction and is the error this project has recorded on another line. "
               "Flagging the bound makes the model draw a prior UNDER the range rather than "
               "across it, which roughly halves the credit. ON THE TEN-YEAR QUESTION IT IS WORSE "
               "STILL: 4 of 36 dogs passed three years and none is reported past that, so this "
               "trial says nothing at all about ten, and nothing in the record should be read as "
               "if it did."),
)


LEDGER.add(Input(
    "harm.cd47_blockade_anaemia",
    "share of dogs with a serious drop in red cells per 28-day cycle of CD47 blockade",
    HARM, CLASS_ASSUMPTION, ("weiskopf2016",), "count", (1, 6), period_days=28, event_kind=SERIOUS,
    about=THIS_DISEASE,
    direction="CD47 is carried by the dog's own RED CELLS as well as by tumour cells, so blocking "
              "it costs red cells by the drug's own mechanism and not as an off-target surprise. "
              "No rate exists in any dog: the canine reagent has been given only to mice carrying "
              "canine tumour cells. Charged at the class maximum-tolerated-dose convention this "
              "line uses whenever no anchor exists in any species, which is one serious event in "
              "six per cycle on the 3+3 rule.",
    note="Charged to the MARROW axis rather than to a new red-cell axis, because the marrow is "
         "where the replacement has to come from and the marrow is already this line's binding "
         "organ for every cytotoxic. That makes the charge COMPETE with the chemotherapy instead "
         "of sitting beside it, which is the honest arrangement. Labelled a class assumption, not "
         "a measurement.",
))

LEDGER.add(
    Input("harm.cox2_kidney_serious", "share of dogs with a serious renal event on firocoxib "
          "given daily for a year", HARM, MEASURED_OTHER_DOGS, ("autefage2011",), "count",
          (0, 39), event_kind=SERIOUS, period_days=364,
          direction="A WHOLE-YEAR RATE; see period_days. Measured in 39 dogs on firocoxib 5 mg/kg daily for 52 weeks: two dogs were "
                    "withdrawn and both for gastrointestinal signs, none for the kidney. The dogs "
                    "had osteoarthritis rather than cancer and took no other nephrotoxic drug, so "
                    "this is a FLOOR for a dog also receiving a kinase inhibitor; the ledger "
                    "inflates a transferred harm, and the Jeffreys posterior over a zero "
                    "numerator still charges about 1.3%.",
          note="THIS ROW WAS WRONG TWICE, in opposite directions, and both corrections belong to "
               "the record. It first carried the BONE AGENT's measured acute-kidney-injury rate, "
               "which is another compound acting by another mechanism -- the rule against moving "
               "a number between compounds applies to a harm exactly as it does to a kill. It was "
               "then replaced by the class at its maximum tolerated dose, which was also wrong, "
               "because the standing instruction says to use the class figure only where no "
               "anchor exists IN ANY SPECIES, and here one does: the same drug, the same dose, in "
               "dogs, for longer than this programme runs. The class charge put 0.41 on the "
               "kidney and failed the gate; the measured anchor puts the row where the evidence "
               "does. A class assumption is the fallback, not the safe default."),
)

# ============================================================== what a targeted agent can aim at
# Rule 13 forbids excluding a class for having no canine data. It does NOT forbid excluding one
# for having no TARGET, and that is a different and much stronger reason. These two rows are the
# measured prevalences this line has, and they decide which targeted classes can be built at all.
LEDGER.add(
    Input("prevalence.her2_3plus_in_this_disease",
          "share of invasive canine mammary carcinomas scoring 3+ for HER2",
          OCCUPANCY, MEASURED, ("abadie2018",), "count", (0, 350),
          about=THIS_DISEASE,
          direction="Zero of 350, in the cohort this line already uses for its stage strata and "
                    "its receptor mix, immunophenotyped to the human classifications with "
                    "two-year follow-up. The Jeffreys posterior over a zero numerator still "
                    "charges about 0.14%, which is the honest treatment and is still, for "
                    "practical purposes, no target.",
          note="THIS IS WHY NO ANTI-HER2 ANTIBODY IS IN THE PROGRAMME, and the reason is a "
               "measured absence of the target rather than an absence of canine data. It matters "
               "most at the leptomeningeal row: intrathecal trastuzumab is the one agent with "
               "clinical-stage evidence in exactly that compartment -- phase II, 150 mg weekly, "
               "14 of 19 patients free of neurological progression at 8 weeks, nothing above "
               "grade 3 -- and it is useless here, because the dog has no HER2 to bind. The "
               "DELIVERY half of that result still transfers and is kept: putting an antibody "
               "into the fluid makes the barrier irrelevant for the fluid compartment, so the "
               "leptomeningeal row is not finally an access problem. What is missing is a "
               "molecule to put in."),
)
LEDGER.add(
    Input("prevalence.igf1r_3plus_in_this_disease",
          "share of canine mammary carcinomas overexpressing IGF1R at a 3+ score",
          OCCUPANCY, MEASURED, ("jaillardon2015",), "count", (62, 150),
          about=THIS_DISEASE,
          direction="41% of 150 bitches with two-year follow-up, scored by the same system used "
                    "for HER2 in breast cancer; 76% of the positive tumours were triple-negative, "
                    "which is the subgroup 76% of this disease falls into, and overexpression "
                    "predicted shorter survival. Measured in this disease, so no transfer is "
                    "needed.",
          note="THE TARGET THAT IS ACTUALLY THERE, where HER2 is not. It is recorded and NOT "
               "built on, for a stated reason rather than for want of data: 41% cannot carry a "
               "closure that has to hold in every dog, the same arithmetic that ruled out a "
               "15%-prevalence target on a sibling line. It is the strongest lead for an "
               "antibody, an engager or a conjugate in this disease and it is the first thing a "
               "later pass should cost out."),
)
