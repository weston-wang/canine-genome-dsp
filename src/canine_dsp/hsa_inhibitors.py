"""The inhibitor classes, each with a derived or bounded rate (Spleen line, 2026-12-30).

Wes: "I think you mentioned inhibitors are left unexamined, that's not right, it's an
important class".

He is right, and the record shows exactly where it went wrong. hsa_horizon.CORNER_SCREEN
disposed of six inhibitors in one line -- "brakes: tablets, chlorambucil, thalidomide,
toceranib, propranolol, mTOR inhibitor / FAIL rate by definition / they slow growth; none
shrinks the tumour alone". "By definition" was doing work the evidence should have done.
This module replaces that line with a class-by-class pass, each with a rate derived or
bounded from retrieved sources, run through both gates.

What was ALREADY in the record, so it is not re-raised as new: the receptor-kinase pair is
IN the programme with a derived in-dog effect (growth arrest, 64% at dog exposure,
hsa_input_ledger); KDM2B inhibition is the closing agent (hsa_buildable); alpelisib was
screened and excluded on prevalence this same day (hsa_routes.AXES); lipophilic statins were
carried as a candidate WITHOUT a rate, which is what this pass fixes.

Languages searched: English, Japanese, Chinese, Korean, German.

HEADLINE CONSEQUENCE, and it is unfavourable: the BET class supplies the first real human
anchor for epigenetic-inhibitor toxicity, and it lands on platelets. That collides with the
radioligand, which is the agent the corner closure was paired with. See MARROW_COLLISION.
"""

from __future__ import annotations

CLASSES = (
    {
        "class": "receptor tyrosine kinase and angiogenesis inhibitors",
        "agents": "toceranib, masitinib, VEGFR2 inhibitors, PI3K/Akt/mTOR inhibitors",
        "rate": "DERIVED, IN DOGS, and it was already in the record: the kinase pair's measured "
                "effect is carried as growth ARREST, proportional, 64% at dog exposure "
                "(hsa_input_ledger). Arrest below 100% means the tumour still grows, so the "
                "kill is below the growth rate.",
        "in_vitro": "masitinib IC50 at 72 h of 8.56, 9.41 and 10.65 uM across three canine "
                    "cell lines from this tumour, with caspase-3/7 activation (Lyles 2012, "
                    "PMID 22594682, 10.1111/j.1476-5829.2012.00335.x). In canine splenic AND "
                    "hepatic lines, VEGFR2 and PI3K/Akt/mTOR inhibitors significantly reduced "
                    "viability and induced apoptosis while MAPK-pathway inhibitors did NOT "
                    "(Adachi 2016, PMID 27408334, no DOI; Hokkaido). The MAPK result is a "
                    "measured negative for that branch, worth keeping.",
        "corner_gate": "FAILS the rate, on a DERIVED in-dog number rather than by definition.",
        "toxicity_gate": "passes as given; the pair is in the programme.",
        "honest_gap": "no canine plasma concentration for masitinib was retrieved on this pass "
                      "-- the only pharmacokinetic paper found is in CATS (60% bioavailability, "
                      "10-15 mg/kg, PMID 19533403, 10.1007/s11259-009-9231-6), so whether free "
                      "drug in a dog reaches ~9 uM is not settled from retrieved sources. It "
                      "does not change the verdict, because the in-dog outcome for the class is "
                      "the binding evidence and it is arrest, not shrinkage.",
    },
    {
        "class": "PI3K-alpha inhibitors",
        "agents": "alpelisib (licensed)",
        "rate": "BOUNDED: significant antitumour effect against PIK3CA-mutated canine lines "
                "from this tumour, with no effect on canine mammary lines carrying the same "
                "mutation -- a specificity control, not a null (Maeda 2022, PMID 35234262, "
                "10.3892/or.2022.8295).",
        "corner_gate": "FAILS on PREVALENCE, not on absent canine data: the corner needs the "
                       "target in 87% of dogs; PIK3CA is in 15%, 26% with AKT1 (Wong 2022, "
                       "PMID 35867969). Second independent reason: branched intratumoural "
                       "heterogeneity means even a mutant dog is not uniformly mutant.",
        "toxicity_gate": "not reached.",
    },
    {
        "class": "histone deacetylase inhibitors",
        "agents": "vorinostat (SAHA), valproic acid",
        "rate": "BOUNDED BY AN IN-VIVO NEGATIVE IN THIS TUMOUR: both induced apoptosis in canine "
                "cell lines and upregulated inflammatory genes, and NEITHER affected tumour "
                "growth in vivo (Suzuki 2022, PMID 35568976, 10.1111/vco.12840; Hokkaido).",
        "corner_gate": "FAILS on evidence. This is a measurement, not an absence.",
        "toxicity_gate": "not reached.",
    },
    {
        "class": "BET bromodomain inhibitors",
        "agents": "JQ1, OTX015, ODM-207",
        "rate": "THE BEST NEW CANDIDATE, AND IT STILL FAILS, for two measured reasons. In this "
                "tumour JQ1 induced apoptosis, stimulated autophagy, inhibited the cell cycle "
                "and SUPPRESSED TUMOUR CELL PROLIFERATION IN VIVO (Suzuki 2022, PMID 35568976) "
                "-- suppression of proliferation, not regression. In humans the class has been "
                "taken to its maximum tolerated dose twice: OTX015 in 45 patients, where "
                "dose-limiting grade 4 thrombocytopenia appeared in 5 of 6 at 40 mg twice "
                "daily and grade 3-4 thrombocytopenia in 26 of 45 overall (Amorim 2016, "
                "PMID 27063978, 10.1016/S2352-3026(16)00021-1); and ODM-207 in 35 patients, "
                "where platelet count fell in proportion to exposure, the window was called "
                "narrow, and there were NO partial or complete responses in solid tumours "
                "(Ameratunga 2020, PMID 32989226, 10.1038/s41416-020-01077-z).",
        "corner_gate": "FAILS the rate: proliferation suppressed rather than tumour shrunk in "
                       "the dog work, and no objective response in human solid tumours bounds "
                       "the single-agent effect downward.",
        "toxicity_gate": "FAILS when stacked: the limiting organ is platelets, which is the "
                         "marrow axis, already at 0.172 and 0.203 once the radioligand is "
                         "added. See MARROW_COLLISION.",
    },
    {
        "class": "PARP and DNA-repair inhibitors",
        "agents": "olaparib, with temozolomide",
        "rate": "BOUNDED, and the bound is a COMBINATION effect, not a single-agent one: in "
                "human angiosarcoma, PARP1 was expressed in 46 of 47 ultraviolet-associated "
                "samples and SLFN11 in 80%, and olaparib with temozolomide was synergistic in "
                "both cell lines with increased apoptosis and increased DNA-damage marker "
                "(Weidema 2021, PMID 34085099, 10.1007/s00432-021-03678-4).",
        "corner_gate": "FAILS the requirement as written, which asks for an agent that shrinks "
                       "the tumour ALONE on both clones. The measured effect is a synergy with "
                       "a partner drug.",
        "mechanistic_note": "it is nonetheless the closest class in mechanism to the agent that "
                            "does close the corner, which kills through a DNA-repair block, so "
                            "it belongs in the record as a partner rather than a replacement.",
        # CORRECTED 2027-01-02 after the paper was READ IN FULL (PMC8310857 existed all along).
        # The first warning was wrong for HALF of what it covered, and a third leg was missing.
        # See hsa_proofs.the_paper_moves_the_entry_both_ways (P93), which is where the figures
        # are computed; this field must not be read as the derivation.
        "three_warnings": "FIRST, AND IT IS NOW ONLY HALF TRUE: the CELL-LINE work is the "
                          "ULTRAVIOLET subtype, not the visceral one this case is (rule 10, "
                          "indirect) -- but TABLE 1 OF THE SAME PAPER CARRIES A VISCERAL ARM, "
                          "PARP1 positive in 24 of 27 evaluable samples and SLFN11 in 19 of 28, "
                          "on a >50%-of-cells scoring definition the authors call a likely "
                          "underestimate. So TARGET PRESENCE is measured in the right subtype as "
                          "a FLOOR; only the KILL is confined to the wrong one, and the authors "
                          "state why ('a lack of models'). SECOND: the partner drug is exactly "
                          "the one the flagged Chinese-language report of MGMT-driven "
                          "temozolomide resistance in canine lines from this tumour would "
                          "undercut -- which refuses THE PARTNER, not this agent. THIRD, AND IT "
                          "IS NEW AND UNFAVOURABLE: the combination's own clinical record is "
                          "mostly negative (modest responses in three phase II settings, median "
                          "PFS 3.6 months in melanoma and no different from temozolomide alone, "
                          "NO antitumour activity in 15 Ewing sarcoma patients, effective in 5 "
                          "of 10 Ewing models), and 'there was no clear correlation between PARP "
                          "levels and responsiveness to treatment' -- which undercuts the "
                          "prevalence argument this class rests on here.",
        "corner_gate_note_2027_01_02": "the gate above refuses this entry for NOT SHRINKING THE "
                          "TUMOUR ALONE, which P90 made representable and P91 therefore retired "
                          "as a reason. The entry is UNSCORED rather than refused; it is the "
                          "second and third warnings, not the sole-closer requirement, that keep "
                          "it from being credited. NOTHING IS CREDITED TO IT.",
    },
    {
        "class": "HMG-CoA reductase inhibitors (lipophilic statins)",
        "agents": "atorvastatin, fluvastatin, simvastatin",
        "rate": "NO IN-VIVO RATE EXISTS IN ANY SPECIES FOR THIS TUMOUR, and that is now stated "
                "rather than left as 'no usable rate'. What IS measured: the target enzyme's "
                "messenger RNA was detected in tumour tissue and cell lines and NOT in normal "
                "cephalic vein or spleen, which is a selectivity measurement; the three "
                "lipophilic statins inhibited viability concentration-dependently; and all "
                "three reduced TISSUE FACTOR at both messenger RNA and protein level "
                "(Kobayashi 2024, PMID 39319370, 10.1111/vco.13012; Japanese).",
        "corner_gate": "CANNOT MEET IT: an in-vitro viability curve is not a rate, and nothing "
                       "in vivo exists to bound one.",
        "where_it_belongs_instead": "CONDITION C8, bleeding. Tissue factor is the driver of this "
                                    "tumour's coagulopathy, and reducing it is measured in cells "
                                    "from this tumour. That is the only agent found anywhere on "
                                    "this line that acts on the bleeding routes rather than on "
                                    "the cancer, and C8 is one of the two partial conditions.",
    },
    {
        "class": "proteasome inhibitors",
        "agents": "bortezomib, carfilzomib, marizomib",
        "rate": "CANNOT BE BOUNDED. Searched, and nothing exists to bound it with.",
        "what_was_searched": "PubMed for proteasome inhibitors or bortezomib with canine "
                            "hemangiosarcoma (0 results), and with human angiosarcoma and "
                            "endothelial apoptosis (0 results); and the Japanese literature "
                            "(犬 血管肉腫 プロテアソーム 阻害剤), which returned the Hokkaido "
                            "epigenetics work and nothing on this class. The histiocyte line "
                            "uses marizomib, but that rests on brain penetration in a different "
                            "tumour and carries no rate for this one.",
        "corner_gate": "NOT ASSESSABLE. Recorded as such rather than failed, so it is not "
                       "mistaken for a screened-and-excluded class.",
    },
)

# ---------------------------------------------------------------------------
# The consequence, and it makes the answer worse rather than better.
# ---------------------------------------------------------------------------

MARROW_COLLISION = {
    "what_changed": "C4 asked whether the closing agent's limiting organ is one already loaded, "
                    "and the answer was UNKNOWN because no agent of its kind had been dosed in "
                    "any species. The BET trials are that missing anchor: two first-in-human "
                    "studies took chromatin-directed inhibitors to their maximum tolerated dose "
                    "and in both the limiting toxicity was PLATELETS.",
    "transfer_direction": "RULE 15. GSK-J4 is a histone demethylase inhibitor and OTX015 and "
                          "ODM-207 are bromodomain readers, so these are different subclasses "
                          "of chromatin-directed drug. What they share is that the proliferating "
                          "marrow is the tissue that depends most on the programme they "
                          "disturb. So this makes marrow the MOST LIKELY limiting organ; it "
                          "does not establish it. Transferred as a named alternative, not as a "
                          "measurement for GSK-J4.",
    "why_it_matters": "the corner figure of 0.780 assumed the closing agent and the radioligand "
                      "sit on DIFFERENT organ axes, which is what let the radioligand be added "
                      "for free. If the closing agent is marrow-limited, that assumption fails: "
                      "the radioligand alone already puts 0.203 on marrow, and the two together "
                      "exceed the 0.33 limit unless the closing agent's own share is cut to "
                      "about 0.16, which cuts its dose and its kill again.",
    "the_bound": "under the shared-marrow case the corner lies between 0.675, which is the agent "
                 "on its own with the whole marrow budget and the radioligand dropped, and "
                 "0.780, the different-axes assumption. The conservative headline is the lower "
                 "end, because the pairing can no longer be assumed: corner 0.675, whole space "
                 "0.946.",
    "what_would_settle_it": "which organ a histone demethylase inhibitor limits on. Until then "
                           "C4 moves from UNKNOWN to NAMED BUT UNFAVOURABLE, which is a tighter "
                           "statement than before, not a looser one.",
}

VERDICT = (
    "Seven inhibitor classes, each with a rate derived or bounded from retrieved sources rather "
    "than dismissed. None closes the corner. Three fail on measured evidence rather than on "
    "absence: histone deacetylase inhibitors have an in-vivo negative in this tumour, BET "
    "inhibitors suppress proliferation without shrinking it and produced no objective response "
    "in human solid tumours, and the receptor-kinase class has a derived in-dog effect that is "
    "arrest rather than kill. Two fail on scope: PI3K-alpha on target prevalence, PARP because "
    "its measured effect is a combination synergy in the wrong subtype. Statins have no in-vivo "
    "rate anywhere and move to the bleeding condition, where their measured reduction of tissue "
    "factor in cells from this tumour makes them the only candidate found on this line that "
    "acts on bleeding at all. Proteasome inhibitors cannot be bounded and are recorded as not "
    "assessable, with the searches named. The net effect of the pass is NEGATIVE for the "
    "headline: the BET trials anchor the epigenetic class's limiting organ on platelets, which "
    "collides with the radioligand the corner closure was paired with, so the conservative "
    "corner figure falls from 0.780 to 0.675 and the whole space from 0.964 to 0.946."
)
