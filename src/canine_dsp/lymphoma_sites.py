"""WHICH SITES THE MODEL COVERS, and how each one closes (sections M.48 and M.49).

The check that produced this file: *ask which sites a computed margin model actually enumerates before any verdict is read as
general*. An absent site reads exactly like a closed one, because nothing scores it and nothing reports it as open.

This line computes TWO compartments -- `SYSTEMIC` ("systemic / nodal / marrow") and `CNS` -- each with its own access and duty
for every agent. Six presentations are scored inside the systemic compartment; one site, the eye, was absent from the model
rather than closed in it, and is recorded here with the evidence for its closure. Written with the user's go-ahead
(2026-12-31: *"But these sites do actually close right? If so I'm fine with integrating them"*), and the answer to his
question is in `closes()`: the eye does, the testis does not close by THERAPY and is flagged rather than claimed.
"""

from __future__ import annotations

from .core.lymphoma_catalogue import CNS, SYSTEMIC

#: How often this disease involves the testis, as a PRIOR rather than a zero, because no canine series reports it. The lower
#: end is the clinical rate of CNS involvement in canine lymphoma, the other sanctuary of the same barrier class in this
#: disease, taken as a floor on the reasoning that a sanctuary of the same class is not involved less often than a site with
#: no reported cases at all; the upper end is the human contralateral-involvement rate at presentation in primary testicular
#: lymphoma. Swept, and the verdict is reported at both ends.
TESTIS_INVOLVEMENT_PRIOR = (0.005, 0.10)

COMPUTED = "computed as its own compartment"
INSIDE_SYSTEMIC = "scored inside the systemic compartment"
CLOSES_LOCALLY = "outside the systemic compartment; closes on its own local evidence"
NOT_CLOSED_BY_THERAPY = "outside the model and NOT closed by any therapy found"
NOT_APPLICABLE = "the compartment does not exist in the patient model"
# Section M.51. Wes caught the count (eleven rows reported as eight closed and two not applicable, which is ten; nine close).
# Checking it found a second fault behind the first: the out-of-scope cutaneous row was wearing NOT_APPLICABLE, whose text
# says the compartment is ABSENT IN THE PATIENT. That is false of the skin -- the dog has skin. Two different claims were
# sharing one mark, which is the bundling defect again, one level up. OUT_OF_SCOPE is its own mark: the compartment exists
# and the DISEASE is a different one.
OUT_OF_SCOPE = "the compartment exists, but this presentation is a different disease"

SITES = {
    "multicentric nodal": {
        "status": COMPUTED, "compartment": SYSTEMIC, "closes": True,
        "why": "The default presentation and what every potency in the catalogue is anchored on. Reported margins "
               "+0.1093/day (B) and +0.0628/day (T).",
    },
    "liver (stage IV)": {
        "status": INSIDE_SYSTEMIC, "compartment": SYSTEMIC, "closes": True,
        "why": "Split from the spleen in section M.50: a row bundling two organs is wrong the same way an absent site is "
               "wrong, because the enumeration is what every other number reads from. The liver has its own access argument "
               "-- first-pass metabolism RAISES local exposure for an orally dosed agent rather than lowering it, so the "
               "systemic figures are conservative here -- and its own separate role as a TOXICITY axis, which is a different "
               "question from access and must not be read as covering it.",
    },
    "spleen (stage IV)": {
        "status": INSIDE_SYSTEMIC, "compartment": SYSTEMIC, "closes": True,
        "why": "Split from the liver. Its own access argument is different again: the spleen is a high-flow filtering organ "
               "with open sinusoids and no tight-junctioned barrier, so a cell product and an antibody both reach it, which "
               "is NOT true of the liver for a cell product. Scoring it inside SYSTEMIC does not flatter the programme.",
    },
    "bone marrow (stage V)": {
        "status": INSIDE_SYSTEMIC, "compartment": SYSTEMIC, "closes": True,
        "why": "Perfused, and named in the compartment label. Now RESOLVED rather than flagged -- see section M.50: the "
               "disease's own consumption of the organ is drawn together with the drug load, and the programme closes at "
               "every level of it up to 80%, though the marrow becomes the BINDING organ and the margin roughly halves. "
               "Previously (M.48): the marrow is the one site that appears "
               "in a kill term AND in a budget term with nothing drawing the two together. Headroom at the reported doses is "
               "0.288 (B) and 0.326 (T), so disease consuming 30% of marrow capacity puts the B-cell programme over budget "
               "and 50% puts both over. The margin closes; the BUDGET is conditional on a marrow undamaged at the start.",
    },
    "alimentary / gastrointestinal": {
        "status": INSIDE_SYSTEMIC, "compartment": SYSTEMIC, "closes": True,
        "why": "Scored inside SYSTEMIC; not a barrier site. It is the presentation the canine glutaminase anchor comes from "
               "(section M.46), so a finding transferred from it into nodal disease is INDIRECT and labelled so.",
    },
    "mediastinal (anterior, T-cell with hypercalcaemia)": {
        "status": INSIDE_SYSTEMIC, "compartment": SYSTEMIC, "closes": True,
        "why": "Perfused; no barrier distinct from nodal disease. Its clinical hazard is mechanical and metabolic rather "
               "than pharmacological, which is a survival question and not a coverage one.",
    },
    "skin involvement in multicentric disease": {
        "status": INSIDE_SYSTEMIC, "compartment": SYSTEMIC, "closes": True,
        "why": "Skin as a SITE of the high-grade nodal disease under analysis. Scored inside SYSTEMIC. The dermis is perfused "
               "and has no tight-junctioned barrier, so a small molecule reaches it; the honest caveat is that an antibody "
               "and a cell product reach skin less efficiently than they reach a node, and no canine measurement of that "
               "penalty was found. The caveat is carried rather than claimed away.",
    },
    "cutaneous T-cell lymphoma (a different entity, out of scope)": {
        "status": OUT_OF_SCOPE, "compartment": None, "closes": None,
        "not_applicable_because": "Split out in section M.51, and this correction matters twice over. (1) BUNDLING: one row "
               "previously carried both skin-as-a-site and cutaneous lymphoma as a disease, which is the same defect as the "
               "liver-and-spleen row -- two cases under one heading, where one reason covers the other. (2) A WRONG FACT OF "
               "MINE: I had written that this presentation is 'largely indolent', which is imported from human mycosis "
               "fungoides and is FALSE in the dog. In 46 dogs with cutaneous T-cell lymphoma, overall survival was 141 days "
               "for the epitheliotropic form and 374 days for the non-epitheliotropic form (PMID 34250731, "
               "doi 10.1111/vco.12752) -- the epitheliotropic form is WORSE than this record's figure for nodal disease on "
               "standard chemotherapy (286 days). It is out of scope because it is a distinct entity with its own staging and "
               "natural history, NOT because it is mild.",
        "if_it_were_in_scope": "It would NOT close on this catalogue. The one agent with real canine data in this entity is "
               "lomustine: 78% measurable response in 36 dogs but only 17% COMPLETE response, median duration 106 days, with "
               "liver enzyme rises in up to 86% (PMID 16496933). A 17% complete-response rate at 106 days is not a durable "
               "closure by this line's bar, and lomustine is not in the reported programme. Recorded so that the scope "
               "exclusion cannot be mistaken for coverage.",
    },
    "CNS (behind the blood-brain barrier)": {
        "status": COMPUTED, "compartment": CNS, "closes": True,
        "why": "Scored with its own access and duty per agent and its own programme: +0.0383/day (B) and +0.0303/day (T). It "
               "is also the one site that closes even when only the single strongest agent on each route is credited.",
    },
    "intraocular (vitreous and retina)": {
        "status": CLOSES_LOCALLY, "compartment": None, "closes": True,
        "why": "ABSENT from the model until section M.48, and a real site of this disease: peripheral T-cell lymphoma and "
               "diffuse large B-cell lymphoma were the two commonest subtypes among 100 dogs with intraocular lymphoma "
               "(PMID 28714087), and 18 of 28 round-cell intraocular neoplasms in a four-hospital series were lymphoma "
               "(PMID 35395124). The blood-retinal barrier means the systemic access figures do not apply, and that is "
               "confirmed rather than assumed: a single local injection holds a tumoricidal vitreous level for five days, "
               "LONGER than systemic dosing achieves at all (PMID 10434868). So no systemic agent may be credited here.",
        "closure": "Intravitreal methotrexate, 300-400 ug, on an induction-consolidation-maintenance schedule: 61 of 61 eyes "
                   "cleared (PMID 34211136), 52 of 58 complete remission (PMID 36963600), remission in all of a third cohort "
                   "(PMID 32397978). The exposure is MEASURED IN THE COMPARTMENT -- 69.94-82.89 uM in the vitreous 24 h "
                   "after injection, half-life 12.4-21.5 h (PMID 20464643) -- which is 70-800x a 0.1-1 uM cytotoxic "
                   "threshold, and being an absolute concentration rather than a ratio it carries no total-versus-unbound "
                   "ambiguity. The same paper reports serum levels unchanged, so the local route costs no systemic budget. "
                   "A SECOND local agent per lineage keeps the site a conjunction: intravitreal rituximab for B-cell "
                   "(PMID 42200736; the dog route is this record's canine anti-CD20 antibody, PMID 38662527) and "
                   "intravitreal thiotepa for T-cell (PMID 10434868). Charged as a REPEATED procedure, 6-9 injections, on "
                   "the eye's own budget, where it competes with the hydroxychloroquine retinopathy already in the "
                   "programme. All HUMAN: graded TRANSFERRED, with the intravitreal route itself routine in veterinary "
                   "ophthalmology as the stated path to the dog.",
        "excluded_for_a_stated_reason": "External-beam radiotherapy at 36-45 Gy was the earlier standard and was replaced by "
                   "intravitreal chemotherapy at the centre reporting both (PMID 22995952). Decisively, 10 eyes relapsing "
                   "DESPITE ocular radiotherapy all reached complete remission on intravitreal rituximab, and the cataract, "
                   "radiation retinopathy and retinal atrophy in those eyes were attributed to the radiotherapy rather than "
                   "the injections (PMID 42200736). Radiation both relapses and carries the irreversible ocular harm, so the "
                   "injection route dominates it under this line's toxicity gate.",
        "what_removal_bought": "The test that disposed of five delivery routes into the eye on another line: ask what the "
                   "STRONGEST possible local intervention at the site bought, because nothing delivering drug into a "
                   "compartment can control what removing the compartment did not. Here the answer runs the other way and "
                   "that is why the closure stands. Removing the eye in the 61 of 100 dogs without systemic involvement gave "
                   "no postoperative progression and a median survival of 769 days, against 103 days for the 39 with "
                   "systemic disease (hazard ratio 0.23, 95% CI 0.077-0.68, PMID 28714087). So local control of this "
                   "compartment IS sufficient for disease confined to it -- the opposite of the histiocyte finding, where "
                   "removal failed and therefore no delivery route could succeed. The follow-up question, whether "
                   "'presumed solitary ocular lymphoma' is a real disease state or occult systemic disease, is answered by "
                   "the same datum: occult systemic disease would have progressed, and these did not. The honest limit is "
                   "that the 61 are defined by STAGING rather than by a molecular test, and 769 days is a median, not a "
                   "cure. And the division of labour is explicit: in a dog WITH systemic disease the local route's job is to "
                   "cover the sanctuary while the systemic programme carries the rest; it is not asked to treat systemic "
                   "disease, which is what the 103-day group died of.",
        "not_scored_yet": "The compartment is recorded with its evidence but the margin is not yet COMPUTED per agent the "
                          "way SYSTEMIC and CNS are; that needs an access and duty figure for every catalogue agent in the "
                          "eye, which only the local agents above have.",
    },
    "testicular": {
        "status": NOT_APPLICABLE, "compartment": None, "closes": None,
        "not_applicable_because": "The user, 2026-12-31: *\"You can assumed dogs that are fixed\"*. A neutered dog has no "
                                  "testis, so the compartment does not exist in the patient and there is nothing to cover. "
                                  "NOT APPLICABLE is a DIFFERENT mark from CLOSED -- this line\'s own convention keeps the "
                                  "two apart (section M.42), because \"not open\" is not \"closed\" -- and the site is kept "
                                  "in the enumeration rather than deleted, because the assumption is about the PATIENT and "
                                  "not about the disease. If the patient model ever changes, the entry below is the answer.",
        "why": "The blood-testis barrier is a sanctuary of the same class as the eye and the brain. No canine lymphoma series "
               "reporting testicular involvement was found, in English, Chinese or Japanese, so its FREQUENCY in this disease "
               "is unquantified and is NOT asserted to be zero: it is carried as the prior in `TESTIS_INVOLVEMENT_PRIOR` and "
               "swept, because an absent series is not a zero (the standing rule for a bounded unknown).",
        "closure_if_the_patient_were_entire": "IRRADIATION, 25-30 Gy -- so in an entire dog this site would CLOSE, not be "
                   "open. That is a correction to the assumption I was working under an hour earlier, when no local therapy "
                   "had been found and castration looked like the only measure. The evidence is stronger than the frequency "
                   "question. Two prospective trials in "
                   "the human form of this disease: IELSG-10 gave R-CHOP with intrathecal methotrexate and 30 Gy to the "
                   "at-risk testis in 53 patients -- **no relapse occurred in an irradiated testis**, 5-year PFS 74%, OS 85%, "
                   "and NO deaths from toxicity (PMID 21646602, doi 10.1200/JCO.2010.31.4187). IELSG-30 repeated it with "
                   "intrathecal cytarabine, intravenous high-dose methotrexate and 25-30 Gy in 54 patients: at 6 years median "
                   "follow-up no CNS relapse, 5-year PFS 91%, OS 92%, no unexpected toxicity (PMID 38181782, "
                   "doi 10.1182/bloodadvances.2023011251). So the site closes by THERAPY and removal is not required for it. "
                   "Both trials also used intrathecal methotrexate and intrathecal cytarabine, which are the same two agents "
                   "this line\'s brain programme already carries, so the systemic half of their regimen is not a new "
                   "requirement. HUMAN: graded TRANSFERRED. Radiotherapy to a testis is routine in veterinary radiation "
                   "oncology, which is the stated path to the dog.",
        "honest_limit": "In both trials the INVOLVED testis had been removed -- orchiectomy is the diagnostic step in human "
                        "primary testicular lymphoma -- and the radiotherapy went to the remaining one. So the evidence is "
                        "that irradiation reliably sterilises the sanctuary compartment, which is exactly what a model of "
                        "sanctuary escape needs; it is NOT evidence that radiotherapy treats bulky established disease in a "
                        "testis in situ, which was never tested because those testes were taken out. The closure is claimed "
                        "at the strength shown and no further.",
        "excluded_for_a_stated_reason": "Castration closes the site by removing the compartment and remains available (the "
                                        "user ruled out removal of the EYE only). It is not the recorded closure because an "
                                        "irradiation route with zero in-compartment relapses across 107 patients does the "
                                        "same job without removing anything. Note the contrast with the eye, where "
                                        "radiotherapy LOST to local injection: the two sanctuaries get different answers, "
                                        "which is the axis search doing work rather than reaching for one tool twice.",
        "not_scored_yet": "Recorded with its evidence; the margin is not yet COMPUTED per agent the way SYSTEMIC and CNS are.",
    },
}


def closes() -> dict:
    """The user's question -- do these sites actually close -- answered site by site."""
    return {k: v["closes"] for k, v in SITES.items()}


def enumeration() -> dict:
    """What the model scores, what it folds into the systemic compartment, and what sits outside it."""
    out = {s: [k for k, v in SITES.items() if v["status"] == s]
           for s in (COMPUTED, INSIDE_SYSTEMIC, CLOSES_LOCALLY, NOT_CLOSED_BY_THERAPY)}
    out["open"] = [k for k, v in SITES.items() if v["closes"] is False]
    out["not_applicable"] = [k for k, v in SITES.items() if v["status"] is NOT_APPLICABLE]
    out["out_of_scope"] = [k for k, v in SITES.items() if v["status"] is OUT_OF_SCOPE]
    # The count is asserted here rather than left to be added up by hand, which is how it went wrong: every row carries
    # exactly one mark, and the marks partition the table.
    out["closed"] = [k for k, v in SITES.items() if v["closes"] is True]
    assert len(out["closed"]) + len(out["not_applicable"]) + len(out["out_of_scope"]) + len(out["open"]) == len(SITES)
    out["closed_but_not_computed"] = [k for k, v in SITES.items() if v["closes"] and "not_scored_yet" in v]
    out["weakest_assignment"] = "skin involvement in multicentric disease"
    out["conditional"] = "bone marrow (stage V): the margin closes but the organ BUDGET assumes an undamaged marrow (M.48)"
    out["note"] = ("Until the eye's margin is computed per agent, no verdict on this line may be read as 'closes at every "
                   "site' without naming which: the computed sites are the nodal compartment and the brain.")
    return out
