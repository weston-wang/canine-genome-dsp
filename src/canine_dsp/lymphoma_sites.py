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

COMPUTED = "computed as its own compartment"
INSIDE_SYSTEMIC = "scored inside the systemic compartment"
CLOSES_LOCALLY = "outside the systemic compartment; closes on its own local evidence"
NOT_CLOSED_BY_THERAPY = "outside the model and NOT closed by any therapy found"

SITES = {
    "multicentric nodal": {
        "status": COMPUTED, "compartment": SYSTEMIC, "closes": True,
        "why": "The default presentation and what every potency in the catalogue is anchored on. Reported margins "
               "+0.1093/day (B) and +0.0628/day (T).",
    },
    "liver and spleen (stage IV)": {
        "status": INSIDE_SYSTEMIC, "compartment": SYSTEMIC, "closes": True,
        "why": "No barrier: both are perfused at or above the rate the systemic access figures assume, so scoring them "
               "inside SYSTEMIC does not flatter the programme. Liver appears separately as a TOXICITY axis, which is a "
               "different question from access.",
    },
    "bone marrow (stage V)": {
        "status": INSIDE_SYSTEMIC, "compartment": SYSTEMIC, "closes": True,
        "why": "Perfused, and named in the compartment label. BUT see section M.48: the marrow is the one site that appears "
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
    "cutaneous (epitheliotropic)": {
        "status": INSIDE_SYSTEMIC, "compartment": SYSTEMIC, "closes": True,
        "why": "The WEAKEST of the in-systemic assignments and flagged as such rather than claimed: skin carries a real "
               "access penalty for antibodies and cell products that the systemic figures do not represent. It is also a "
               "largely indolent presentation of a different entity, not the high-grade nodal disease under analysis.",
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
        "status": NOT_CLOSED_BY_THERAPY, "compartment": None, "closes": False,
        "why": "The blood-testis barrier is a sanctuary of the same kind as the other two. No canine lymphoma series "
               "reporting testicular involvement or relapse was found, in English, Chinese or Japanese, so its frequency in "
               "this disease is unquantified here and is NOT asserted to be zero.",
        "closure": None,
        "flagged": "The only measure found for this site is castration, which removes the compartment rather than treating "
                   "it. The user has ruled out removal for the EYE; whether that ruling extends to this site has not been "
                   "asked and is not assumed either way, so the site is carried as NOT CLOSED BY THERAPY rather than closed. "
                   "Unlike the eye, no local therapeutic route was found for it at all.",
    },
}


def closes() -> dict:
    """The user's question -- do these sites actually close -- answered site by site."""
    return {k: v["closes"] for k, v in SITES.items()}


def enumeration() -> dict:
    """What the model scores, what it folds into the systemic compartment, and what sits outside it."""
    out = {s: [k for k, v in SITES.items() if v["status"] == s]
           for s in (COMPUTED, INSIDE_SYSTEMIC, CLOSES_LOCALLY, NOT_CLOSED_BY_THERAPY)}
    out["open"] = [k for k, v in SITES.items() if not v["closes"]]
    out["closed_but_not_computed"] = [k for k, v in SITES.items() if v["closes"] and "not_scored_yet" in v]
    out["weakest_assignment"] = "cutaneous (epitheliotropic)"
    out["conditional"] = "bone marrow (stage V): the margin closes but the organ BUDGET assumes an undamaged marrow (M.48)"
    out["note"] = ("Until the eye's margin is computed per agent, no verdict on this line may be read as 'closes at every "
                   "site' without naming which: the computed sites are the nodal compartment and the brain.")
    return out
