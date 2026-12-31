"""WHAT THIS MODEL ENUMERATES, against where the disease actually presents.

Run 2026-12-31 after the same defect was found on another line, where the model held exactly two
compartments, both inside the skull, so every "closes at every site" it had ever published was a
brain-only statement. The seven other sites were not open. They were ABSENT, and an absent site
reads as closed.

THE ANSWER FOR THIS LINE. The enumeration lived in exactly one place, the Site enum in
hsa_deterministic_closure, and it held SIX compartments. Two sites this disease is documented to
occupy were not among them: SKELETAL MUSCLE / SUBCUTIS and BONE / MARROW. Neither was ever
assessed and rejected. Both were invisible, and both therefore read as closed in every headline
this line has published, including "15 routes x 6 sites, no cell open".

Both are now in the enum, declared per mechanism, and scored. The headline is now 16 routes x 8
sites. Nothing is OPEN; the PARTIAL count goes from 2 to 4.

A NOTE ON WHAT THE COMPUTED MARGIN MODEL ENUMERATES, which is a sharper version of the question:
NOTHING. hsa_optimize and hsa_conditions compute a single scalar margin with no site dimension at
all. The site structure exists only in the route ledger, which is declared a STALE LAYER by
hsa_routes.STALE_LAYER because it predates the toxicity gate. So the honest statement is that the
site-by-site verdict and the quantitative margin are two different artefacts and the margin has
never been computed per site. That is recorded here and deliberately NOT papered over.
"""

from __future__ import annotations

from canine_dsp import hsa_deterministic_closure as dc

ENUMERATED_BEFORE = ("spleen (resected)", "peritoneum / omentum", "liver", "lung",
                     "heart / pericardium", "central nervous system")

ENUMERATED_NOW = tuple(s.value for s in dc.Site)


# =================================================================================================
# WHERE THE DISEASE ACTUALLY PRESENTS. From the literature, not from memory, per rule 9. Each
# entry says whether the site was in the model, and if not, whether it was rejected or absent.
# =================================================================================================

WHERE_THE_DISEASE_PRESENTS = (
    {"site": "spleen", "status_before": "ENUMERATED",
     "evidence": "the primary. 66 dogs with histologically confirmed splenic disease: 5% stage I, "
                 "53% stage II, 42% stage III at diagnosis (PMID 41742582, "
                 "doi 10.1093/jvimsj/aalag027)."},
    {"site": "liver", "status_before": "ENUMERATED",
     "evidence": "hepatic metastasis is the site with a measured independent prognostic effect: "
                 "significantly decreased survival, p<0.001, and within that group anthracycline "
                 "chemotherapy gave 255 days against 65 for metronomic therapy, p=0.02 "
                 "(PMID 41742582)."},
    {"site": "lung", "status_before": "ENUMERATED",
     "evidence": "pulmonary metastasis did NOT correlate with worse outcome in the same 66-dog "
                 "series (PMID 41742582), which is a result about prognosis, not about absence."},
    {"site": "peritoneum / omentum", "status_before": "ENUMERATED",
     "evidence": "carcinomatosis / abdominal seeding; already carried in this line with its own "
                 "intracavitary evidence (PMIDs 18196746, 22077409, 19754772, 34647420)."},
    {"site": "heart / pericardium", "status_before": "ENUMERATED",
     "evidence": "a concurrent right atrial mass in 8.7% of dogs presenting with splenic disease "
                 "(PMID 21852509). Has its own stratum in hsa_net_survival.tamponade_stratum()."},
    {"site": "central nervous system", "status_before": "ENUMERATED",
     "evidence": "the largest single source of secondary brain tumours in dogs, 51 of 177; "
                 "invariably multifocal (PMID 33302811)."},
    # ---- the two that were not there ----
    {"site": "skeletal muscle / subcutis", "status_before": "ABSENT, NOT REJECTED",
     "evidence": "named as its own metastatic category in the 66-dog series -- 'muscular and "
                 "pulmonary metastases did not correlate with worse outcomes' (PMID 41742582) -- "
                 "and documented twice at the level of the individual dog: a primary SPLENIC "
                 "tumour of this type presenting as a haemorrhagic temporalis muscle mass "
                 "(PMID 39649752), and multiple intramuscular deposits in the thoracic and "
                 "abdominal wall confirmed at necropsy (PMID 27699974, "
                 "doi 10.1111/vru.12432). The first report's own clinical message is that a "
                 "blood-filled muscular mass is misdiagnosed as a primary tumour, which is the "
                 "same mistake in the clinic that the enumeration was making in the model."},
    {"site": "bone and marrow", "status_before": "ABSENT, NOT REJECTED",
     "evidence": "50 dogs with bone metastasis from a solid cancer: SPLEEN was the third commonest "
                 "primary location (n=5) and THIS TUMOUR TYPE the second commonest histotype "
                 "(10 of 50). 19 dogs had multiple bones involved, humeri and vertebrae most "
                 "often. Median survival after the bone metastasis was diagnosed: 30 days. And "
                 "83% died of a SKELETAL-RELATED EVENT rather than of tumour burden "
                 "(PMID 37186237, doi 10.1111/jsap.13621)."},
    {"site": "kidney / adrenal", "status_before": "SEARCHED, THIN",
     "evidence": "a PubMed search for this tumour with adrenal and kidney metastasis returns a "
                 "single record (PMID 15124889), not enough to carry a site. Recorded as "
                 "searched-and-thin, not as absent and not as enumerated. If a frequency appears, "
                 "it goes in the enum, and the guard below makes that a decision rather than a "
                 "dict comprehension."},
)


# =================================================================================================
# WAS IT CLOSED OR WAS IT ABSENT? The distinction the whole audit turns on.
# =================================================================================================

WAS_IT_CLOSED_OR_ABSENT = {
    "the_mechanism_of_the_defect": "REACH is a dict of dicts, and most rows are written "
        "`{s: True for s in Site}`. Adding a site to the enum therefore grants reach to that site "
        "for every such mechanism, with nobody deciding anything. That is how an absent site "
        "becomes a closed one: not by an argument, by a comprehension.",
    "demonstrated_on_this_line_tonight": "adding MUSCLE and BONE to the enum and changing nothing "
        "else produced 'no cell open' immediately, with 17 route-site cells granted reach that no "
        "one had argued. The guard dc.validate_reach_is_explicit() was then written and it names "
        "all 17.",
    "the_guard": "validate_reach_is_explicit() raises SiteNotDeclared unless (a) every mechanism "
        "declares every site and (b) any claim of reach into a site added after the original six "
        "is argued in REACH_BASIS by name. It is the same shape as the event-kind validator in "
        "hsa_horizon: the defect class is prevented structurally rather than by remembering.",
    "what_it_does_NOT_fix": "the guard forces an argument; it cannot tell a good argument from a "
        "bad one. For MUSCLE the argument is perfusion, which is strong. For BONE the argument is "
        "that marrow is the dose-limiting organ, which is strong about access and says nothing "
        "about the event that actually kills -- see below.",
}


# =================================================================================================
# THE FINDING. Adding bone exposed a failure mode with NO TERM anywhere in the model.
# =================================================================================================

THE_SKELETAL_EVENT_HAS_NO_TERM = {
    "what_was_missing": "every route in this ledger is a way for a CELL to survive. Route 16 is "
        "not: it is a way for the DOG to die while the cells are being killed. 83% of dogs with "
        "bone metastasis from a solid cancer died of a skeletal-related event -- pathological "
        "fracture, cord compression, intractable bone pain -- not of tumour burden (PMID "
        "37186237). No kill term in this model restores a fractured humerus.",
    "why_no_amount_of_potency_covers_it": "the margin is a growth-rate difference. A vertebra that "
        "has already been destroyed does not regrow because the clone stopped dividing, and the "
        "30-day median after diagnosis leaves no time for a systemic programme to work. So this "
        "is not a potency question and it does not respond to the dose, which is why it could sit "
        "under a model whose every other route does.",
    "the_second_structural_error_bone_exposes": "with BONE as a disease site, the EFFICACY gate "
        "and the TOXICITY gate now read the SAME TISSUE and are scored as independent. Marrow is "
        "the dose-limiting organ of this programme -- that is the whole content of hsa_marrow_axis "
        "-- so raising the dose to kill a cell in the marrow spends the budget the marrow itself "
        "sets. The other line found the same coupling and it is recorded there as a structural "
        "error, not a number. It is NOT yet coupled here either, and saying so is the point.",
    "status": "route 16 is PARTIALLY CLOSED at bone, on dc.ROUTE_16_BONE_PARTIAL_BASIS. It is the "
        "fourth partial cell, and it is the only one whose closing evidence includes a RANDOMISED "
        "NEGATIVE: the bone-seeking agent added nothing to palliative therapy, 76 days of pain "
        "relief against 75, p=0.39, in 50 dogs (PMID 19175734, "
        "doi 10.1111/j.1939-1676.2008.0221.x). What works in that trial is the palliative field, "
        "in both arms, and it is analgesia rather than prevention of the event.",
    "what_closing_it_needs": "an endpoint, not a dose: a measure shown to reduce skeletal-related "
        "EVENTS in a metastatic deposit. The agent exists, reaches bone by chemistry, has measured "
        "canine dosing, and its limiting organ is KIDNEY rather than marrow, which is a free axis "
        "here (33 dogs at 1.0 mg/kg q28d, one with clinically relevant azotaemia, PMID 15715051).",
}


# =================================================================================================
# THE EVIDENCE FOR THE NEW SITE WAS ALREADY IN THE RECORD, FILED AS INDIRECT. Rule 1 check.
# =================================================================================================

ALREADY_IN_THE_RECORD = {
    "muscle": "hsa_agent_tiers and hsa_sweep_oct2026 both already carry Rebelo 2026 (PMID "
        "42903052, doi 10.3389/fvets.2026.1925779): 53 dogs with SUBCUTANEOUS OR INTRAMUSCULAR "
        "disease of this type given hypofractionated radiotherapy, 93% objective response in 30 "
        "evaluable dogs, and 2,059 days median survival in the subgroup operated before "
        "radiotherapy against 287 without surgery, p=0.007. It was filed as INDIRECT under rule 10 "
        "because the disease is not primary splenic. That grading was right for the question then "
        "being asked and is now partly superseded: for a deposit AT THIS SITE it is same species, "
        "same tumour type, same compartment. It stays indirect for the primary and becomes direct "
        "for the site. The evidence the enumeration needed was in the record, invisible because "
        "the site was not.",
    "bone": "nothing. A search of docs/SPLEEN_STATUS.md, docs/SPLEEN_DURABLE_RESPONSE.md and every "
        "hsa_* module for skeletal, bone metastasis, fracture, vertebra, pamidronate and "
        "bisphosphonate returns only hsa_marrow_axis's radioligand TOXICITY entries, which are "
        "about patients selected for extensive skeletal metastases of ANOTHER disease and are "
        "used as a marrow load. So bone appears in this line only as an organ to be spared, never "
        "as a place the tumour goes. Genuinely new.",
    "the_lesson": "when a site is missing from the enumeration, evidence about it does not sit in "
        "the record marked 'missing'. It sits there marked INDIRECT, because the only question the "
        "model could ask of it was whether it transferred to a site that existed.",
}


# =================================================================================================
# CHECK 2. A COMPARTMENT RATIO MUST HAVE THE SAME QUANTITY ON BOTH SIDES.
# =================================================================================================

THE_RATIO_CHECK = {
    "the_defect_class": "on another line a 'spinal fluid is 4 to 10% of plasma' figure turned out "
        "to be very nearly just the FREE FRACTION, because plasma was TOTAL and the compound is "
        "about 95% protein bound. Protein-poor fluid against total plasma is not a barrier "
        "measurement, and it had been understating every peripheral site since that model existed.",
    "the_figure_checked_here": "CYTARABINE_CNS_ACCESS in hsa_platform_imports: cerebrospinal fluid "
        "8.3 uM against plasma 14.1 uM at steady state, ratio 0.62 +/- 0.14, four dogs "
        "(PMID 1742843).",
    "both_sides_are_from_the_same_study": "yes, and from the same four dogs in the same infusion "
        "arm, which rules out the cross-study version of the error.",
    "is_plasma_total": "assume yes -- a 1991 canine pharmacokinetic study reports plasma "
        "concentration, not unbound. So the ratio is fluid-total against plasma-TOTAL, which is "
        "the same asymmetry in form.",
    "why_it_does_not_bite_HERE_and_the_reason_is_the_molecule": "the other line's drug is ~95% "
        "bound, so its free fraction (~0.05) and its apparent ratio (0.04-0.10) coincide and the "
        "ratio carries no information about a barrier. Cytarabine is the opposite end of the "
        "physicochemical scale: ALogP -2.56, polar surface area 131 A2, four hydrogen-bond donors, "
        "molecular weight 243 (ChEMBL CHEMBL803). Albumin binding is driven by lipophilic and "
        "anionic surface, and a neutral, very hydrophilic nucleoside with no lipophilic face has "
        "almost none -- the drug is conventionally quoted as about 13-15% bound, which this "
        "session could NOT re-fetch from a primary source (three PubMed searches for the binding "
        "figure returned nothing retrievable), so the figure is carried as a CLASS PROPERTY "
        "argument from the structure and not as a measurement.",
    "the_direction_and_it_is_favourable_to_the_conservative_side": "if plasma is total and the "
        "unbound fraction is ~0.87, the fluid-to-UNBOUND-plasma ratio is 8.3 / (14.1 x 0.87) = "
        "0.68, against the 0.62 on file. Correcting the asymmetry makes access BETTER, not worse. "
        "The recorded figure is therefore conservative in the direction that matters, and the "
        "0.62 is also clearly BELOW the free fraction rather than equal to it, which is the test "
        "that distinguishes a real partition from a repackaged binding constant.",
    "verdict": "NO DEFECT. The figure is also used as a CEILING on access for its drug class with "
        "an intact barrier and is explicitly not an agent (there is no kill for this drug in this "
        "tumour), so even a wrong sign could not promote a closure. Recorded rather than silently "
        "passed, because 'checked and clean' is a result.",
    "ratio_if_corrected": round(8.3 / (14.1 * 0.87), 4),
}


def findings() -> dict:
    """Everything this audit decided, with the recomputed headline."""
    dc.validate_reach_is_explicit()
    conj = dc.conjunction()
    absent = tuple(e["site"] for e in WHERE_THE_DISEASE_PRESENTS
                   if e["status_before"].startswith("ABSENT"))
    return {
        "sites_before": len(ENUMERATED_BEFORE),
        "sites_now": len(ENUMERATED_NOW),
        "sites_that_were_ABSENT_not_closed": absent,
        "routes_now": conj["routes"],
        "open_cells": conj["open_cells"],
        "partially_closed_cells": conj["partially_closed_cells"],
        "partials_before": 2,
        "partials_now": len(conj["partially_closed_cells"]),
        "the_new_failure_mode": "a skeletal-related event, which is a way for the DOG to die "
                                "rather than a way for a CELL to survive, and the first route in "
                                "this ledger of that kind",
        "the_margin_model_enumerates_no_sites_at_all": True,
        "ratio_check": THE_RATIO_CHECK["verdict"],
    }
