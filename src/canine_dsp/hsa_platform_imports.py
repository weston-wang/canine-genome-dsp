"""The four findings taken from the platform branch, verified at source, plus the route gap.

Wes (2026-12-31) asked for a read-only comparison against `platform/spleen` and then for the
four candidates it turned up to be taken in order, with their limits carried and the transfer
direction written down. The comparison itself is
`docs/platform_view/WHAT_THE_PLATFORM_HAS_THAT_THIS_LINE_DOES_NOT.md`.

NOTHING WAS COPIED FROM THAT BRANCH. Every figure below was re-fetched from the primary source
on this pass, because the dossier is a secondary summary and summaries drift. Three of them had
drifted, each in the direction that flattered the finding, and the corrections are recorded with
the imports rather than quietly applied:

  1. the spinal-fluid ratio rests on FOUR dogs, not ten, and the bolus arm reaches a HIGHER
     peak concentration than the infusion steady state the dossier recommends;
  2. the autophagy trial's own authors report a progression-free interval COMPARABLE to the
     partner drug alone, which the dossier omitted and which is close to decisive against the
     agent for a DURABILITY question;
  3. the third checkpoint study turns out to contain a dog with THIS tumour, which the dossier
     did not say, and its grade 4 event lands on the one organ axis that binds here. PRECISION
     CORRECTION, made after the generator was fixed: the grade 4 event ITSELF was in the dossier
     all along, inside a collapsed per-arm block, and arm sources were never truncated. What was
     absent was the identification of the in-disease dog, the cohort being described only as
     "assorted advanced tumours". The reply that reported this conflated the two; the finding
     that the antibody belongs on the marrow axis stands, and it was absent from THIS LINE rather
     than from the dossier.

The third is the only one that changes a number in this programme.
"""

from __future__ import annotations

from . import hsa_optimize as opt

# ---------------------------------------------------------------------------
# IMPORT 1. The spinal-fluid access figure. An ACCESS number, not an agent.
# ---------------------------------------------------------------------------

CYTARABINE_CNS_ACCESS = {
    "what_was_imported": "a measured canine cerebrospinal-fluid partition for an obtainable "
                         "cytotoxic, to bound route 8's brain leg.",
    "verified_at_source": "ten healthy male dogs given 600 mg/m2. Bolus arm (6 dogs): peak "
                          "cerebrospinal-fluid concentration 29 +/- 11 uM at 57 +/- 13 min, "
                          "fluid elimination half-life 113 +/- 26 min. Infusion arm (4 dogs, 50 "
                          "mg/m2/h over 12 h): plasma steady state 14.1 +/- 4.2 uM, fluid "
                          "steady state 8.3 +/- 1.1 uM, RATIO 0.62 +/- 0.14, fluid elimination "
                          "half-life 165 +/- 28 min. No clinically significant toxicity over 21 "
                          "days in either arm (Scott-Moncrieff 1991, PMID 1742843, "
                          "10.1007/BF00686329).",
    "correction_to_the_secondary_summary": "the ratio comes from the FOUR dogs in the infusion "
                                           "arm, not from all ten, and the bolus arm reaches a "
                                           "peak of 29 uM against the infusion's 8.3 uM steady "
                                           "state. A summary that recommends the infusion on "
                                           "the strength of this paper is reading a schedule "
                                           "preference into a pharmacokinetic result. The "
                                           "preference is defensible on other grounds -- the "
                                           "drug is S-phase specific, so time above threshold "
                                           "is what a cytotoxic of this kind needs, and that "
                                           "favours the infusion -- but that is an inference, "
                                           "and the measured peak favours the bolus.",
    "the_schedule_result_and_what_it_is_evidence_FOR": "80 dogs with meningoencephalitis of "
        "unknown origin, all on adjunctive prednisolone: 3-month survival 22 of 39 on "
        "intermittent subcutaneous dosing against 37 of 41 on a 24 h constant-rate infusion, "
        "with no dose-limiting toxicity in either group (Lowrie 2016, PMID 27240905, "
        "10.1016/j.tvjl.2016.03.026). The comparator is HISTORICAL and the disease is "
        "INFLAMMATORY, so this evidences DELIVERY AND SCHEDULE in the canine central nervous "
        "system and says nothing about killing a tumour.",
    "rule_15_transfer_direction": "the ratio transfers as a CEILING for tumour-bearing brain, "
                                  "and the direction is not the obvious one. These were HEALTHY "
                                  "dogs with an intact barrier, and the paper's own framing is "
                                  "that it is unclear whether such distribution occurs where the "
                                  "barrier has not been compromised by disease. An intact "
                                  "barrier is the HARDER case, so for a lesion that enhances "
                                  "the real figure is higher, while for the non-enhancing "
                                  "margin 0.62 is the right order. What does NOT transfer is "
                                  "anything about this tumour's sensitivity.",
    "tier_and_why_it_is_not_a_closing_agent": "EXISTS-TODAY as a drug and as a route, but "
        "searched for a kill in this tumour and there is NONE: a search for this agent against "
        "haemangiosarcoma or angiosarcoma returns a single unrelated 1984 record. So it is "
        "imported as an ACCESS CALIBRATION and explicitly not as an agent. Taking a measured "
        "delivery number as if it were a closure would be the same error as stopping at a proxy, "
        "in the opposite direction: having found the proxy, it still has to be joined to a kill.",
    "what_it_actually_buys_this_line": "route 8's brain leg currently rests on lomustine under "
                                       "an unresolved flag about methylguanine-transferase "
                                       "resistance. This figure says that a small hydrophilic "
                                       "cytotoxic reaches about 0.62 of plasma in canine spinal "
                                       "fluid with an intact barrier, which bounds what CNS "
                                       "access is achievable for that drug class in this species "
                                       "WITHOUT any barrier-opening measure. That is a bound on "
                                       "the leg, not a closure of it.",
}

# ---------------------------------------------------------------------------
# IMPORT 2. The autophagy blocker. Imported, and the import argues against itself.
# ---------------------------------------------------------------------------

AUTOPHAGY_BLOCKER = {
    "what_was_imported": "hydroxychloroquine as an autophagy blocker alongside the "
                         "anthracycline this programme already uses.",
    "verified_at_source": "phase I, single-arm, dose escalation in 30 pet dogs with spontaneous "
                          "non-Hodgkin lymphoma. Hydroxychloroquine daily by mouth from 72 h "
                          "before doxorubicin, which was given intravenously on a 21-day cycle. "
                          "Overall response rate 93.3%, median progression-free interval 5 "
                          "months, and pharmacokinetics showing a 100-FOLD HIGHER drug "
                          "concentration in tumour than in plasma. The drug alone was well "
                          "tolerated with mild lethargy and gastrointestinal events (Barnard "
                          "2014, PMID 24991836, 10.4161/auto.29165).",
    "the_omission_that_matters": "the authors' own conclusion is a SUPERIOR RESPONSE RATE AND A "
        "COMPARABLE PROGRESSION-FREE INTERVAL against single-agent doxorubicin. The secondary "
        "summary quoted the 93.3% and not the comparability. For a line whose entire question is "
        "DURABILITY, an agent that raises the response rate and leaves the time to progression "
        "where it was is close to a negative, because the response rate is not the endpoint "
        "here. It is imported on that basis: a real canine result, correctly read, that does "
        "not support the thing this programme needs.",
    "rule_15_transfer_direction": "lymphoma to this tumour, so the KILL does not transfer at "
                                  "all and is not taken. What transfers is the EXPOSURE: a "
                                  "100-fold tumour-to-plasma ratio is a property of a lysosomo"
                                  "tropic weak base accumulating in acidic compartments, which "
                                  "is mechanism-level and not lineage-level, so it carries "
                                  "across tumours as an order of magnitude. Direction: it is a "
                                  "ratio measured in a lymphoid mass, and a vascular tumour's "
                                  "perfusion differs, so it transfers as an ORDER rather than a "
                                  "figure.",
    "tier": "EXISTS-TODAY: licensed, oral, cheap, and the partner drug is already in this "
            "programme. The mechanism is independent of whether cells are cycling, which is the "
            "property this line's brake problem keeps colliding with, and that is the one "
            "argument for keeping it in view despite the durability reading.",
    "status_on_this_line": "RECORDED, NOT ADDED TO THE PROGRAMME. It cannot be given a kill rate "
                           "in this tumour, and its only durability readout in dogs is flat. "
                           "Adding it would be adding an agent whose own trial says it does not "
                           "do the thing being asked of it.",
}

# ---------------------------------------------------------------------------
# IMPORT 3. The non-substrate premise. The measured basis the efflux route lacked.
# ---------------------------------------------------------------------------

NON_SUBSTRATE_PREMISE = {
    "what_was_imported": "the measured basis for the claim that an agent which is not a pump "
                         "substrate keeps working once the pump is upregulated.",
    "verified_at_source": "a canine lymphoid line taken through prolonged doxorubicin exposure "
                          "became more resistant to doxorubicin AND vincristine but NOT to "
                          "prednisolone; P-glycoprotein expression and its transport capacity "
                          "for rhodamine-123 were highly increased while MRP-1 and BCRP were "
                          "UNCHANGED; and both the resistance and the transport were FULLY "
                          "REVERSED by the P-glycoprotein inhibitor PSC833 (Zandvliet 2014, "
                          "PMID 24975508, 10.1016/j.tiv.2014.06.004).",
    "what_this_line_had_before": "an escape route for multidrug efflux against the anthracycline, "
                                 "with no measurement behind the premise that a non-substrate "
                                 "escapes it. The route was enumerated and its answer was "
                                 "asserted.",
    "rule_15_transfer_direction": "canine lymphoid cells to canine vascular cells. What "
        "transfers is the TRANSPORTER BIOLOGY, not a potency: that the resistant phenotype here "
        "is single-pump, that two other pumps are not recruited, and that it is fully reversible "
        "by a specific inhibitor. Those are properties of the pump, and the pump is the same "
        "protein in both lineages. It transfers as a DIRECTION: resistance acquired against this "
        "anthracycline is likely to be P-glycoprotein-dominant and therefore escapable by a "
        "non-substrate, rather than a general resistance. LIMIT: one cell line, in vitro, one "
        "lineage, and selected by one drug.",
    "also_worth_recording": "the earlier reference check on another line found P-glycoprotein "
                            "NOT functional in four canine cell lines of a different tumour "
                            "(rhodamine retained). So pump function is not a species constant, "
                            "and this import licenses the non-substrate ARGUMENT where the pump "
                            "is shown active, not everywhere.",
    "status_on_this_line": "IMPORTED as the evidence under an existing route. It does not add an "
                           "agent and it does not change a number; it replaces an assertion with "
                           "a measurement, which is what the standard asks for.",
}

# ---------------------------------------------------------------------------
# IMPORT 4. The checkpoint harm number. THE ONE IMPORT THAT CHANGES A NUMBER.
# ---------------------------------------------------------------------------

CHECKPOINT_HARM = {
    "what_was_imported": "a harm number for the checkpoint antibody this programme runs for "
                         "three months, from a canine trial of the actual class.",
    "verified_at_source": "12 dogs with assorted advanced malignant tumours given a "
                          "canine-chimeric anti-PD-L1 antibody at 2 or 5 mg/kg every two weeks. "
                          "Treatment-related adverse events of any grade in 8 of 12 (66.7%), "
                          "including grade 3 aspartate aminotransferase elevation in one dog and "
                          "GRADE 4 THROMBOCYTOPENIA IN ANOTHER (1 of 12, 8.3%). Objective "
                          "response 2 of 8 evaluable, 25.0% (95% CI 3.2-65.1) (Maekawa 2023, "
                          "PMID 37792729, 10.1371/journal.pone.0291727).",
    "the_dossier_did_not_say_this_and_it_matters": "the cohort INCLUDES ONE DOG WITH THIS "
        "TUMOUR. So this is not a pure cross-disease transfer for the harm, and it is also the "
        "only in-disease exposure to the class on record. That dog was not one of the two "
        "responders, which were a nasal adenocarcinoma and an osteosarcoma. One dog is not a "
        "response rate, so that is recorded as an EXPOSURE and not as a negative.",
    "why_it_changes_a_number": "this programme charged the checkpoint antibody to the IMMUNE "
        "axis alone, at 0.283 for three months. A grade 4 platelet event is a MARROW event, and "
        "marrow is the single axis the optimizer finds binding. The model's axis assignment was "
        "therefore incomplete, and the correction is paid on the axis that has no room.",
    "rule_15_transfer_direction": "the harm transfers at FACE VALUE for the class and arguably "
                                  "UNDERSTATES it here: these were advanced-disease dogs given "
                                  "the antibody as a single agent, whereas this programme gives "
                                  "it beside agents that already load marrow, and overlapping "
                                  "haematological toxicity combines as more than either alone. "
                                  "The event is charged as a ONE-TIME COURSE hazard, not per "
                                  "cycle, because the trial reports it per dog over the course.",
}


def checkpoint_marrow_recharge() -> dict:
    """Re-solve the programme once the checkpoint antibody is also charged to marrow."""
    p = (1 + 1) / (12 + 2)          # Beta posterior on 1 event in 12 dogs
    # 2027-01-01: a bare solve() now returns the REFILED marrow budget, which already contains this
    # agent's marrow charge -- hsa_no_gates.refile_by_injured_organ says so in terms
    # ("supersedes_not_stacks ... charging both would be double counting"). So the before/after pair
    # here has to name the uncorrected budget explicitly, or it compares the correction with itself
    # and reports the charge as an IMPROVEMENT.
    before = opt.solve(budgets={"marrow": opt.BUDGET})
    room = 1.0 - (1.0 - opt.BUDGET) / (1.0 - p)
    after = opt.solve(budgets={"marrow": room})
    return {
        "hazard_charged": round(p, 4),
        "basis": "Beta posterior on 1 grade 4 thrombocytopenia in 12 dogs (Maekawa 2023). Not "
                 "an observed 8.3%: the posterior on a single event in a cohort that small is "
                 "driven by the cohort size, and it is the honest central value rather than the "
                 "raw fraction.",
        "marrow_budget_left_for_the_drugs": round(room, 4),
        "margin_before": before["worst_margin"],
        "margin_after": after["worst_margin"],
        "margin_lost": round(before["worst_margin"] - after["worst_margin"], 4),
        "epigenetic_dose_before": before["dose_fraction_epigenetic"],
        "epigenetic_dose_after": after["dose_fraction_epigenetic"],
        "superseded_by_the_refiling": (
            "this per-agent figure is CONTAINED IN hsa_optimize.MARROW_ROOM_AFTER_REFILING, which "
            "charges the whole misfiled immune axis to the organs it injured. Reported here as the "
            "single-agent reading; the programme is solved against the refiled budget, never both."
        ),
        "does_the_verdict_flip": False,
        "reading": "charging the antibody where its measured harm actually lands costs 0.107 of "
                   "margin and takes the closing agent's dose from 0.43 to 0.39 of the maximum "
                   "tolerated dose. The verdict does not flip, and it does not flip for the "
                   "reason established earlier today: the margin is not near zero, so the dose "
                   "is binding on the objective and slack on the verdict. The correction is "
                   "still worth making, because the next correction on this axis starts from "
                   "0.218 of budget rather than from 0.33.",
    }


# ---------------------------------------------------------------------------
# THE ROUTE GAP. Metabolic dependency enumerated as a class, not reached through one instance.
# ---------------------------------------------------------------------------

METABOLIC_DEPENDENCY_AS_A_CLASS = {
    "why_it_is_being_added": "the platform enumerates metabolic dependency escape as a route of "
                             "its own. This line reached metabolic escape only through "
                             "ferroptosis sensitivity, which is ONE dependency and not the "
                             "class. Rule 9 asks for the candidate universe to be enumerated "
                             "rather than arrived at incidentally, so reaching a class through "
                             "one instance does not satisfy it even where the conclusion would "
                             "not change.",
    "searched_not_recalled": "searched for metabolism, glycolysis, glutamine and metabolomics in "
                             "this tumour in the dog. The literature is thin and ONE paper "
                             "carries it, in this disease and in this species.",
    "the_dependency_as_measured": "in canine haemangiosarcoma cells, aerobic glycolysis produces "
        "excess lactate and lysine lactylation regulates transcription. Under GLUCOSE "
        "DEPRIVATION global histone lactylation falls and the remaining lactylation "
        "redistributes to the transcription start sites of stress-response, asparagine-synthesis "
        "and immune genes regulated by ATF4; knocking out ATF4 abrogates that activation; and "
        "labelled-glutamine tracing shows the cells SYNTHESISE ASPARAGINE FROM GLUTAMINE when "
        "glucose is scarce, with asparagine supplementation modestly raising proliferation. In "
        "patient tissue the lactylation mark is heterogeneous, and M2-like macrophages "
        "preferentially infiltrate the regions where it is LOW (Suzuki 2026, Hokkaido "
        "University, PMID 41767677, 10.3389/fvets.2026.1734339).",
    "the_two_nodes_this_names": ("glutamine-to-asparagine synthesis under glucose limitation, "
                                 "i.e. asparagine synthetase",
                                 "ATF4 as the transcriptional hub that licenses the stress "
                                 "response"),
    "the_obvious_agent_and_why_it_is_the_WRONG_one": "asparaginase is licensed in veterinary "
        "oncology and depletes asparagine, so it looks like the agent for the first node. It is "
        "not. The measurement says these cells make asparagine INTRACELLULARLY FROM GLUTAMINE "
        "precisely when nutrients are scarce, which is the condition asparaginase creates. An "
        "enzyme that strips extracellular asparagine is therefore DEFEATED BY THE VERY ROUTE "
        "that was measured. The dependency is on the synthetase, not on the supply, and that is "
        "a different and undrugged target in this species.",
    "the_interaction_that_cuts_against_the_programme": "the macrophage polarisation finding runs "
        "the wrong way for this programme. Regions with LOW lactylation preferentially attract "
        "M2-like macrophages, and this programme's second agent is a MACROPHAGE ACTIVATOR whose "
        "whole purpose is to push macrophages the other way. So a metabolic intervention that "
        "lowers lactylation would be recruiting, into the regions it acts on, the cell state the "
        "activator is there to reverse. That is a named mechanistic conflict between a candidate "
        "and an agent already in the programme, and it is the reason the class is recorded as "
        "ASSESSED AND EXCLUDED rather than left as a candidate.",
    "grade": "ASSESSED, NOT IN THE MODEL. The dependency is real and measured in this tumour and "
             "this species. It is excluded for two stated scientific reasons rather than for "
             "absent canine data: the druggable node is the supply, the measured dependency is "
             "the synthesis, and the only agent that reaches the supply is defeated by the "
             "synthesis; and intervening on the mark conflicts with an agent already carrying "
             "part of the kill. Under rule 13 that is a legitimate exclusion.",
    "what_would_change_it": "an asparagine-synthetase inhibitor with any in-vivo data in any "
                            "species, or a measurement of whether lowering lactylation in vivo "
                            "actually shifts macrophage polarisation in the direction the "
                            "patient-tissue correlation suggests. Neither exists.",
}

ANTIANGIOGENIC_LINEAGE_NOTE = {
    "the_note": "in THIS disease an anti-angiogenic agent attacks the malignant LINEAGE itself "
                "rather than the surrounding stroma, because the tumour is of endothelium. In "
                "every other solid tumour an anti-angiogenic is a microenvironment agent acting "
                "on normal vessels recruited by the tumour; here the target cell and the tumour "
                "cell are the same lineage.",
    "why_it_is_recorded_although_the_class_still_fails": "this line rejected anti-angiogenics on "
        "the clinical record and that rejection stands: the single-arm thalidomide series of 15 "
        "dogs reached a median of 172 days, identical to the median of the NEGATIVE kinase-"
        "inhibitor arm, and across the class the split in outcomes runs along the PARTNER drug "
        "rather than along the anti-angiogenic. But the reason recorded here was that it is a "
        "microenvironment agent, and that reason is WRONG for this tumour. Keeping a right "
        "conclusion for a wrong reason is how a conclusion survives into a setting where it does "
        "not hold.",
    "where_it_would_matter": "it predicts that an anti-angiogenic in this disease should behave "
                             "like a cytotoxic against the tumour lineage, with a dose-response, "
                             "rather than like a modifier with a ceiling. The clinical record "
                             "does not show that, which is now evidence against the agents "
                             "rather than evidence that the mechanism was never relevant.",
}

NOTHING_GOES_THE_OTHER_WAY = (
    "Wes asked for a read-only operation and the comparison found five places where this line is "
    "ahead: the sharper reading of thalidomide, delivery as an axis at all, non-English "
    "literature, route statuses computed against a toxicity gate rather than authored, and harm "
    "priced for every agent rather than 1 of 11. None of that was pushed to the platform branch "
    "and nothing on this branch was changed to match it. The shared-citation count between the "
    "two branches is deliberately NOT recorded as a measure of anything: those modules reason "
    "across all 22 diseases at once, so most of their citations concern other diseases."
)


# ---------------------------------------------------------------------------
# RE-READ after the dossier generator was fixed. The truncation was biased by construction:
# each route's evidence was cut at 400 characters of a record that puts the favourable statement
# first and the source, note, load-bearing flag and tags last, so the cut kept the claim and
# dropped the qualification every time. Only ROUTE evidence was affected, not arm sources, so
# none of the four imports above rested on a truncated string.
# ---------------------------------------------------------------------------

WHAT_THE_DE_TRUNCATION_CHANGES = {
    "scope_of_the_re_read": "two of this disease's ten route rows gained content, L4 and L9. "
                            "Nothing that was EXCLUDED on this pass changes, and the reason is "
                            "structural rather than lucky: the metabolic class was excluded on a "
                            "paper found by searching here, not on the platform's one-line L10 "
                            "row, and the four imports came from arm sources, which were never "
                            "truncated. The route comparison rested on labels and mechanisms, "
                            "which were intact.",
    "what_does_change_is_something_this_line_already_accepted": {
        "the_row": "L9, immune evasion, whose evidence is the extracellular-vimentin vaccine "
                   "trial (PMID 41009669). This line already cites it, in two places.",
        "the_qualifications_that_were_cut": "the package's own often_misreported flag; that the "
            "claim is load-bearing there; that the control arm was HISTORICAL doxorubicin-alone "
            "rather than concurrent; that the median overall survival change, 136 to 235 days, "
            "was NOT significant while the 1-year survival and restricted mean were; and that "
            "the sites it leaves open are durable metastatic control and median survival.",
        "how_this_line_uses_it": "the one-year survival gain (44% against 14%) is converted into "
            "an implied vaccine kill of about 0.030/day, which this line then reports as FALLING "
            "SHORT of the 0.0515/day bar. So the trial is used to argue the vaccine is "
            "insufficient on its own, which is why the programme carries other agents at all.",
        "does_it_change_the_input": "NO, and the direction is why. A weaker control and a "
            "non-significant median both push the vaccine's real contribution DOWN, and this "
            "line already uses the figure to conclude the vaccine does not reach the bar. A "
            "qualification that strengthens an already-conservative conclusion does not change "
            "it. If the line had used the trial to credit the vaccine with closing something, "
            "this would have mattered a great deal.",
        "the_modelling_point_it_does_raise": "a one-year survival gain with a non-significant "
            "median shift is a TAIL effect, not a shift of the whole curve. Converting it into a "
            "constant per-day kill applied to every dog overstates it for the typical dog and "
            "understates it for the tail. This line's model happens to represent that correctly "
            "for a different reason: it splits the tumour into a clone the vaccine sees and one "
            "it does not, and gives the boost only to the first. A concentrated benefit is what "
            "that split predicts. Recorded as a point in the model's favour that was arrived at "
            "independently, not as a justification written after the fact.",
    },
    "the_other_row": "L4, apoptosis resistance, gained the standard-of-care survival claim with "
                     "the same two flags. Nothing new to this line: the 4-6 month figure is the "
                     "baseline it already works against, and its own reference check corrected "
                     "the doxorubicin disease-free interval to 126 days on this branch.",
    "a_mismatch_worth_naming_in_passing": "the evidence record attached to L4 is a claim about "
                                          "SURVIVAL ON STANDARD CARE, not about apoptosis "
                                          "resistance. Attaching a population outcome to a "
                                          "mechanism route is not wrong so much as unfalsifiable: "
                                          "any route could carry that claim. Noted for the other "
                                          "branch rather than acted on here.",
    "the_general_lesson": "a truncation that keeps the head of a record and drops the tail is not "
                          "lossy, it is BIASED, whenever the record is ordered with the assertion "
                          "first and its qualifications last -- which is how most evidence records "
                          "are written. Any summary layer that truncates should be checked for "
                          "which end it keeps before its output is trusted, and that check is "
                          "cheaper than re-verifying every figure downstream.",
}
