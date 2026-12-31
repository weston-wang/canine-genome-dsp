"""The candidate universe: every class of treatment that could plausibly matter, and where each one stands.

A search is only as complete as the list it searched (the lymph node line reported a closing combination from a
catalogue that held no vaccine and no transplant). So the classes are listed here from the literature, each with
its TIER and its STATUS, and a claim of closure has to be stated "within this catalogue". A class is never dropped
for lacking canine data; it is dropped only because its kill is contradicted, a named escape defeats it, or its
harm cannot be afforded, and the reason is written in the entry.

TIER      exists today   licensed for dogs, or a licensed human drug with published dosing in dogs
          near future    shown in dogs or in people at clinical stage, with a stated way to get it into a dog
          theoretical    no clinical evidence of the mechanism anywhere. Never counts toward a closure.

STATUS    evidence in hand     counted results in dogs with this disease are in the fact registry
          lead only            a report exists but nothing countable has been read yet
          not found            searched for in this disease and nothing located
          not yet searched     named here so that its absence is visible; the closing work must return to it
          supportive           closes a harm the disease does, not the tumour

This file also records WHAT WAS SEARCHED, because the project requires the languages and the axes to be stated.
"""

from __future__ import annotations

from dataclasses import dataclass

from .sources import SOURCES

TIERS = ("exists today", "near future", "theoretical")
STATUSES = ("evidence in hand", "evaluated and excluded", "lead only", "not found", "not yet searched",
            "supportive")
# "evaluated and excluded" was added on 2026-12-31, after the metabolic class and three local routes were given
# it. check() rejects an unknown status and IS wired (tests/test_mast_cell_enumeration.py), so the suite would
# have failed on the metabolic row; it had simply not been re-run between writing that row and writing these.
# Worth keeping only as the reason the vocabulary is a closed tuple: a free-text status would have passed.


@dataclass(frozen=True)
class Candidate:
    key: str
    modality: str
    what: str
    tier: str
    status: str
    sources: tuple = ()
    note: str = ""


_C = (
    # ---- operations ------------------------------------------------------------------------------------------------
    Candidate("wide_excision", "Surgery", "Removal of the primary with a margin", "exists today", "evidence in hand",
              ("donnelly2015", "seguin2006", "moore2020")),
    Candidate("node_removal", "Surgery", "Removal of the mapped draining node", "exists today", "evidence in hand",
              ("stefanello2024", "marconato2018", "chalfon2022", "ciammaichella2025")),
    Candidate("spleen_removal", "Surgery", "Removal of an involved spleen", "exists today", "lead only", ("mu2021",),
              note="One Chinese case report; no series in this disease."),
    # ---- radiation -------------------------------------------------------------------------------------------------
    Candidate("bed_radiation", "Radiation", "A full course to the wound bed", "exists today", "evidence in hand",
              ("poirier2006", "mason2021", "ladue1998", "hahn2004")),
    Candidate("node_radiation", "Radiation", "Preventive irradiation of the draining nodes", "exists today",
              "evidence in hand", ("mendez2020", "thamm2006", "poirier2006"),
              note="Helped in high grade (6 dogs), no survival difference in middle grade (24 dogs)."),
    Candidate("coarse_radiation", "Radiation", "A few large fractions for measurable tumour", "exists today",
              "evidence in hand", ("carlsten2012", "martin2026")),
    Candidate("surface_radiation", "Radiation", "Contact or strontium plaque for a thin surface tumour", "exists today",
              "evaluated and excluded",
              note="EXCLUDED 2026-12-31 ON A COMPUTED REACH ARGUMENT, not for want of data. Every kill-test cell still open on this line is in the BLOOD-BORNE compartment (spleen, liver, marrow, distant nodes). Not one local agent in this catalogue declares reach into that compartment, and in closure.score the kill is dose x log_kill x REACH_FRACTION x credit x weight, so reach MULTIPLIES: a compartment an agent does not declare contributes exactly zero at any depth, any dose and any schedule. Independently confirmed from the other side by the escape table, where viscera_marrow_and_blood defeats every local agent by construction. So no figure for this class could change a verdict, and searching for one would be searching for a number the model cannot consume. This is an exclusion for a stated structural reason under rule 13, NOT a dismissal for absent canine data."),
    Candidate("radionuclide", "Radiation", "A radioactive drug that seeks the tumour", "theoretical", "not found",
              note="No target-seeking radionuclide has been reported for this disease in any species searched."),
    # ---- protein handling ------------------------------------------------------------------------------------------
    Candidate("proteasome_inhibitor", "Protein handling", "Blocking the machine that clears a cell's spent proteins",
              "near future", "lead only", ("peter2014",),
              note="A GAP IN THIS ENUMERATION, found when another line in this repository corrected its own "
                   "proteasome figure and asked whether this catalogue carried one. It does not, and it should "
                   "have: the paper behind this line's BH3 lead also reports synergy between a pan-Bcl-2 blocker "
                   "and BORTEZOMIB in canine mastocytoma cells, so the class has in-vitro evidence in this disease "
                   "and was simply never enumerated. CARRIED WITH ITS CORRECTION ATTACHED BEFORE ANY NUMBER IS "
                   "USED: proteasome activity recovers from a one-hour pulse almost at once and plateaus by eight "
                   "hours, a half-life of two to four hours, because the cell BUILDS NEW PROTEASOME rather than "
                   "releasing the drug (doi 10.7554/eLife.91678). On the other line an unsourced sweep of half a "
                   "day to three days had been standing in for that, wrong by three to thirty-seven times in the "
                   "flattering direction, and correcting it cut the agent's kill fivefold and withdrew a closure. "
                   "Recovery was blocked completely by a translation inhibitor, so protein-synthesis or mTOR "
                   "blockade is the lever if this class is ever wanted. No kill rate is derivable in this disease "
                   "from an IC50 in a cell line, so nothing enters the scored catalogue."),
    # ---- local agents ------------------------------------------------------------------------------------------------
    Candidate("tigilanol", "Local agent", "Tigilanol tiglate injected into the tumour", "exists today",
              "evidence in hand", ("deridder2021", "jones2021", "reddell2021", "musser2024")),
    Candidate("electrochemotherapy", "Local agent", "Chemotherapy driven into cells by electric pulses",
              "exists today", "evidence in hand", ("ojeda2026", "lowe2017")),
    Candidate("electro_interleukin12", "Local agent", "Electric-pulse chemotherapy with interleukin-12 gene transfer",
              "near future", "evidence in hand", ("salvadori2017", "lamprehttratar2026")),
    Candidate("steroid_injection", "Local agent", "Steroid injected into the tumour", "exists today",
              "evaluated and excluded",
              note="EXCLUDED 2026-12-31 ON A COMPUTED REACH ARGUMENT, not for want of data. Every kill-test cell still open on this line is in the BLOOD-BORNE compartment (spleen, liver, marrow, distant nodes). Not one local agent in this catalogue declares reach into that compartment, and in closure.score the kill is dose x log_kill x REACH_FRACTION x credit x weight, so reach MULTIPLIES: a compartment an agent does not declare contributes exactly zero at any depth, any dose and any schedule. Independently confirmed from the other side by the escape table, where viscera_marrow_and_blood defeats every local agent by construction. So no figure for this class could change a verdict, and searching for one would be searching for a number the model cannot consume. This is an exclusion for a stated structural reason under rule 13, NOT a dismissal for absent canine data."),
    Candidate("freezing", "Local agent", "Cryosurgery of a small tumour", "exists today",
              "evaluated and excluded",
              note="EXCLUDED 2026-12-31 ON A COMPUTED REACH ARGUMENT, not for want of data. Every kill-test cell still open on this line is in the BLOOD-BORNE compartment (spleen, liver, marrow, distant nodes). Not one local agent in this catalogue declares reach into that compartment, and in closure.score the kill is dose x log_kill x REACH_FRACTION x credit x weight, so reach MULTIPLIES: a compartment an agent does not declare contributes exactly zero at any depth, any dose and any schedule. Independently confirmed from the other side by the escape table, where viscera_marrow_and_blood defeats every local agent by construction. So no figure for this class could change a verdict, and searching for one would be searching for a number the model cannot consume. This is an exclusion for a stated structural reason under rule 13, NOT a dismissal for absent canine data."),
    # ---- cell-killing drugs --------------------------------------------------------------------------------------------
    Candidate("vinblastine", "Cell-killing drug", "Vinblastine with prednisolone", "exists today", "evidence in hand",
              ("thamm1999", "thamm2006", "vickery2008", "weishaar2018")),
    Candidate("lomustine", "Cell-killing drug", "Lomustine", "exists today", "evidence in hand",
              ("rassnick1999", "vail2012", "kristal2004", "rassnick2010"),
              note="Two trials disagree fourfold on response and fivefold on liver harm; both are stored."),
    Candidate("chlorambucil", "Cell-killing drug", "Chlorambucil with prednisolone", "exists today",
              "evidence in hand", ("taylor2009",)),
    Candidate("paclitaxel", "Cell-killing drug", "Micellar paclitaxel", "near future", "evidence in hand", ("vail2012",),
              note="Randomised canine trial; the veterinary product is no longer marketed, so it would have to be made."),
    Candidate("other_cytotoxics", "Cell-killing drug",
              "Cyclophosphamide, hydroxyurea, vinorelbine, and the purine analogues", "exists today",
              "evidence in hand", ("kluinnelemans2003", "helbig2020"),
              note="SEARCHED 2026-12-31 by trial signature rather than by drug name, which is what found "
                   "CLADRIBINE: a purine analogue, genuinely cell-killing rather than arresting, with measured "
                   "activity in a mast cell neoplasm of the open compartment. Two series in systemic "
                   "mastocytosis. Nine of ten completing six courses all responded on signs, symptoms, tryptase "
                   "and urinary histamine metabolites; a second series of nine gave 66% overall response with a "
                   "median response duration of 1.98 years. THE CEILING IS ITS OWN RESULT AND IT IS NOT "
                   "CLEARANCE: the first series states that NONE achieved a complete remission, and the second "
                   "reports partial responses and clinical improvements only. Under this line's calibration an "
                   "agent that never reaches a complete response is worth about the partial-response figure, "
                   "roughly 0.07 logs, against a 0.417-log shortfall on the blood-borne cell. So it is a real "
                   "cell-killing agent in the right compartment that does not close it. Its harm is marrow "
                   "suppression, this programme's cheapest organ at 0.007 of 0.33."),
    Candidate("prednisolone", "Steroid", "Prednisolone alone", "exists today", "evidence in hand", ("matsuda2011",)),
    # ---- targeted drugs ------------------------------------------------------------------------------------------------
    Candidate("toceranib", "Kinase inhibitor", "Toceranib, licensed for dogs", "exists today", "evidence in hand",
              ("london2009", "weishaar2018", "bernabe2013")),
    Candidate("masitinib", "Kinase inhibitor", "Masitinib, licensed for dogs", "exists today", "evidence in hand",
              ("hahn2008", "hahn2010", "grant2016", "smrkovski2015")),
    Candidate("imatinib", "Kinase inhibitor", "Imatinib, a human drug used in dogs", "exists today",
              "evidence in hand", ("isotani2008", "macedo2022")),
    Candidate("next_kit_inhibitor", "Kinase inhibitor",
              "Human KIT inhibitors built for the resistance mutations (activation-loop and switch-pocket)",
              "near future", "evidence in hand", ("deangelo2021", "gotlib2022"),
              note="ALREADY IN HAND, AND MY SEARCH REDISCOVERED IT. Marked not-yet-searched; when the search ran "
                   "on 2026-12-31 the new source key COLLIDED with one already in the registry. The avapritinib "
                   "trial has been in this catalogue all along, as the fact "
                   "molecular_remission_on_a_matched_kit_inhibitor, with its rule-15 comparison already written "
                   "out -- and it is the fact that produced the kinase-stratum work. The status field said "
                   "not-yet-searched because nothing checks a candidate's status against the sources the line "
                   "already holds. universe.classes_whose_evidence_is_already_held() now does, and a test fails "
                   "on any such row. WHAT THE EVIDENCE IS: avapritinib is licensed (2021, 2022) for advanced "
                   "systemic mastocytosis, a mast cell neoplasm occupying MARROW, VISCERA AND BLOOD -- exactly "
                   "the compartment open here. In 53 evaluable patients, overall response 75%, COMPLETE "
                   "REMISSION 36%, marrow mast cells at least halved in 92%, and MOLECULAR remission of the "
                   "driver. A clearance readout, which nothing else in this catalogue has. THE CATCH IS THE "
                   "TARGET, NOT THE DATA: it is selective for the human activation-loop lesion D816V, while "
                   "canine tumours carry a juxtamembrane exon 11 duplication that the two licensed canine drugs "
                   "already bind, so its POTENCY does not transfer and no number is taken from it. The review "
                   "adds the licensure dates and nothing else. WHAT THE SEARCH DID ADD, and it is not a number: "
                   "the 0.36 is read by NO code path. It motivated the stratum split, which IS wired and does "
                   "move cells, but the figure itself is an inert placeholder under rule 11 -- not a gap, and "
                   "not a closure either. Its harm is conditional in a way that matters: intracranial bleeding "
                   "13% overall but 1% in patients WITHOUT severe thrombocytopenia, so it tracks a platelet "
                   "count rather than the drug alone."),
    Candidate("pathway_below_kit", "Kinase inhibitor", "Inhibitors of the pathway below KIT", "near future",
              "evidence in hand", ("keller2018",),
              note="SEARCHED 2026-12-31. The route where signalling is switched on below KIT defeats BOTH of this "
                   "programme's KIT agents, and this class acts at that node, so it is not defeated by it. Target "
                   "confirmed in the dog: phosphorylated STAT5 in neoplastic cells of 9 of 9 canine tumours by "
                   "immunohistochemistry, at every grade, plus phosphorylated JAK2 in two canine lines and growth "
                   "inhibition in primary cells from three dogs. SIX AGENTS TESTED, AND ONLY THREE CAN REACH THEIR "
                   "CANINE IC50 AT A CLINICAL DOSE -- see pathway_below_kit.can_it_reach_its_own_concentration(). THAT IC50 IS CYTOSTATIC (tritiated thymidine uptake), so the margin is reach to a concentration that STOPS GROWTH, not one that clears; apoptosis was a separate experiment reporting only the interval 0.1-7.5 uM, which the lead reaches into. See endpoints.py. "
                   "Lead is fedratinib; the two LICENSED agents cannot reach, which inverts the paper's own "
                   "rank-order of potency, and the reported synergy all involves one of them."),
    Candidate("chaperone_inhibitor", "Targeted drug", "HSP90 inhibitor", "near future", "evidence in hand",
              ("london2011", "lehmen2026", "takeuchi2011"),
              note="Responses in dogs with this disease in a phase one trial; target present in 27 of 27 tumours."),
    Candidate("deacetylase_inhibitor", "Targeted drug", "HDAC inhibitor", "near future", "evidence in hand",
              ("kisseberth2008", "lin2010", "collier2021", "welling2021"),
              note="SEARCHED 2026-12-31, and the best-placed class found so far. FOUR of the eighteen routes that "
                   "defeat a KIT agent do not defeat this one, because it removes KIT by blocking its "
                   "TRANSCRIPTION rather than by binding the kinase, so a second mutation, an uninhibited "
                   "activating mutation and overproduction all leave it working; it also lowers TOTAL STAT3/5 and "
                   "Akt, which is the node below KIT, and separates KIT from HSP90, which is a separate agent's "
                   "mechanism. Measured in canine lines carrying various KIT mutations, in normal canine mast "
                   "cells and in PRIMARY canine malignant mast cells. Reaches 1.48 fold over the canine working "
                   "concentration on PLASMA ALONE at the recommended human dose, crediting none of the 1.59-to-"
                   "53.4-fold accumulation measured in tumour tissue cut out of patients. NO DOG HAS TAKEN IT, "
                   "the licensed member of the class is five times weaker, and part of its harm lands on the one "
                   "organ this programme has overspent. THE IC50 IS A VIABILITY READOUT, so that margin is reach to a concentration that stops growth; apoptosis with caspase 3/7 is measured in primary canine malignant mast cells at NO STATED CONCENTRATION, so the mechanism is shown and its potency is not. See deacetylase.py and endpoints.py."),
    Candidate("metabolic_dependency", "Targeted drug", "Depriving the cell of a nutrient it cannot make",
              "near future", "evaluated and excluded", ("griffin2018", "nishimura2020", "acostaandrade2016"),
              note="SEARCHED 2026-12-31, and EXCLUDED FOR A STATED SCIENTIFIC REASON RATHER THAN FOR ABSENT CANINE "
                   "DATA, which rule 13 forbids. Two things were found and they are different in kind. (a) A "
                   "GLYCOLYTIC PHENOTYPE IS MEASURED IN THIS DISEASE IN DOGS -- FDG uptake in 9 dogs, SUVmax "
                   "correlating with grade at p=0.073 against the authors' own threshold of 0.1 -- but AVIDITY IS "
                   "NOT DEPENDENCY: every cell performs glycolysis, so taking up glucose is not the same as dying "
                   "without it, and this is the distinction the histiocyte line drew when it called a dependency a "
                   "building block the cell CANNOT MAKE. (b) A GENUINE MAST-CELL-SPECIFIC DEPENDENCY DOES EXIST, "
                   "with a LICENSED agent: polyamines are required to build the secretory granule, which is this "
                   "cell's defining structure, and inhibiting ornithine decarboxylase with eflornithine cut cell "
                   "number and produced ABNORMAL SECRETORY GRANULES, with a second laboratory finding reduced "
                   "growth where the polyamine regulator was knocked down. WHY IT IS STILL EXCLUDED: the endpoint "
                   "is cell NUMBER and granule morphology in NORMAL MOUSE mast cells, and eflornithine is "
                   "cytostatic by its own pharmacology -- in people it is a maintenance drug given to prevent "
                   "relapse, not to induce remission. An arrest multiplies a growth rate and cannot drive it below "
                   "zero, so it cannot reach a goal read off clearance (see endpoints.py and arrest.py). It would "
                   "bear on the escape table and on HOLDING, since granule biogenesis is independent of KIT "
                   "entirely, and it is recorded that way rather than as a closure."),
    # ---- antibodies and cells --------------------------------------------------------------------------------------------
    Candidate("checkpoint_antibody", "Antibody", "Anti-PD-1 antibody, conditionally licensed for dogs",
              "exists today", "evidence in hand", ("chon2026", "martin2026")),
    Candidate("kit_antibody", "Antibody", "Anti-KIT antibody", "near future", "evidence in hand", ("london2017",),
              note="Phase one in dogs with this disease; not marketed."),
    Candidate("antibody_drug_conjugate", "Antibody", "An antibody carrying a toxin", "theoretical", "not found"),
    Candidate("t_cell_engager", "Antibody", "A bispecific antibody that brings T cells to the tumour", "theoretical",
              "not found"),
    Candidate("cell_therapy", "Cell therapy", "Engineered T cells", "theoretical", "not found",
              note="The obvious target, KIT, is also on blood stem cells."),
    Candidate("marrow_transplant", "Transplant", "Stem-cell rescue after marrow-clearing treatment", "near future",
              "not found", note="Done in dogs for other tumours; no report in this disease."),
    # ---- active immunotherapy ---------------------------------------------------------------------------------------------
    Candidate("vaccine", "Immunotherapy", "A tumour vaccine", "theoretical", "not found"),
    Candidate("cytokine", "Immunotherapy", "Interleukin-2 or interleukin-12 given into the tumour", "near future",
              "lead only", ("salvadori2017",)),
    Candidate("virus_sendai", "Immunotherapy", "Sendai virus injected into the tumour", "near future",
              "evidence in hand", ("ilyinskaya2018",), note="Six dogs, uncontrolled."),
    Candidate("virus_reovirus", "Immunotherapy", "Reovirus", "near future", "lead only", ("hwang2013",),
              note="Kills canine tumour lines and also normal mast cells."),
    # ---- delivery behind a barrier -----------------------------------------------------------------------------------------
    Candidate("into_the_spinal_fluid", "Delivery", "Drug given into the spinal fluid", "exists today", "not found",
              note="Routine in dogs for other tumours; no report in this disease."),
    Candidate("into_the_eye", "Delivery", "Drug given into the eye, or radiation to the eye", "exists today",
              "not found", note="No report in this disease. Removing the eye is barred."),
    # ---- what closes the disease's own harm ---------------------------------------------------------------------------------
    Candidate("histamine_blockers", "Supportive", "H1 and H2 blockers and acid suppression", "exists today",
              "supportive", ("deridder2021", "carlsten2012", "fox1990")),
    Candidate("anaesthetic_choice", "Supportive", "Pain and anaesthetic drugs that do not degranulate mast cells",
              "exists today", "supportive", ("schmidtrondon2018",)),
)

CANDIDATES: dict = {c.key: c for c in _C}


# What was searched, stated because the project requires it. (language, what it yielded)
LANGUAGES_SEARCHED = (
    ("English", "PubMed, by title and author; about 115 records read and their figures registered."),
    ("Japanese", "Two national grant reports (Nippon Veterinary and Life Science University) gave the best "
                 "resistance evidence in the whole search: a resistance mutation already present before treatment, "
                 "and six of twenty-one activating mutations the drug does not switch off. Graded as leads."),
    ("Chinese", "Two single-dog case reports (a removed spleen; an eyelid tumour removed with a skin graft, the eye kept)."),
    ("Korean", "Case reports and regulatory news; nothing that changes a row."),
    ("German", "A Munich thesis (review part only readable) and a Hannover report of a tumour of the iris."),
    ("French", "Veterinary theses located; not readable through the tools available."),
    ("Portuguese", "A Brazilian retrospective of 49 dogs (abstract) and two Brazilian case reports."),
    ("Russian, Italian, Czech, Slovenian, Chilean", "Work from these groups was found published in English."),
)

AXES_SEARCHED = (
    ("Drug class and mechanism", "Kinase inhibitors, spindle poisons, alkylators, steroid, chaperone inhibitor, "
                                 "checkpoint and KIT antibodies, viruses, cytokines."),
    ("Delivery", "Injection into the tumour, electric-pulse delivery, gene transfer at the tumour, radiation fields "
                 "that include the node. Delivery behind the cord and eye barriers: searched, nothing found yet."),
    ("Dose and schedule", "Vinblastine dose escalation, toceranib below the label dose, coarse against fine "
                          "radiation fractions, overall radiation course length, drug timing after surgery."),
    ("Engineered constructs", "Anti-KIT antibody, caninised anti-PD-1 antibody, chaperone-inhibitor prodrug, "
                              "interleukin-12 plasmid. Antibody-toxin conjugates, T-cell engagers and engineered "
                              "T cells: searched, none found for this disease."),
)


def check() -> dict:
    keys = [c.key for c in _C]
    if len(keys) != len(set(keys)):
        raise AssertionError("a candidate key appears twice")
    for c in _C:
        if c.tier not in TIERS:
            raise ValueError("candidate %s has unknown tier %r" % (c.key, c.tier))
        if c.status not in STATUSES:
            raise ValueError("candidate %s has unknown status %r" % (c.key, c.status))
        for s in c.sources:
            if s not in SOURCES:
                raise KeyError("candidate %s cites unknown source %s" % (c.key, s))
        if c.status == "evidence in hand" and not c.sources:
            raise AssertionError("candidate %s claims evidence and cites none" % c.key)
        if c.tier == "theoretical" and c.status == "evidence in hand":
            raise AssertionError("candidate %s is theoretical yet claims clinical evidence" % c.key)
    by_status = {s: sum(1 for c in _C if c.status == s) for s in STATUSES}
    by_tier = {t: sum(1 for c in _C if c.tier == t) for t in TIERS}
    return {"candidates": len(_C), "by_status": by_status, "by_tier": by_tier,
            "not_yet_searched": [c.key for c in _C if c.status == "not yet searched"]}


def classes_whose_evidence_is_already_held() -> dict:
    """A class marked unsearched whose evidence the line ALREADY HOLDS.

    This exists because of a real miss. `next_kit_inhibitor` sat on "not yet searched" while the avapritinib
    trial it needed was already in `sources.py`, already carried as a graded fact, and already the thing that
    produced the kinase-stratum work. The search ran, found the paper from scratch, and was caught only because
    the new source key collided with the old one. Nothing in `check()` compares a candidate's STATUS against the
    sources the line holds, so a settled finding could be re-reported as a new one -- the project's own first and
    sixth recorded failure modes.

    The check is cheap and should run before any class search: for each candidate still marked unsearched, look
    for a source in the registry whose description names the class's own subject. Anything it returns is work
    already done.
    """
    subjects = {
        "next_kit_inhibitor": ("avapritinib", "ripretinib", "d816v", "activation loop"),
        "other_cytotoxics": ("cladribine", "hydroxyurea", "vinorelbine", "cyclophosphamide"),
        "freezing": ("cryosurgery", "cryotherapy", "freezing"),
        "steroid_injection": ("intralesional", "injected into the tumour", "triamcinolone"),
        "surface_radiation": ("strontium", "contact radiation", "plaque"),
        "metabolic_dependency": ("glycolysis", "polyamine", "eflornithine", "fdg"),
        "pathway_below_kit": ("jak", "stat5"),
        "deacetylase_inhibitor": ("deacetylase", "ar-42", "osu-hdac"),
    }
    held = {}
    for c in _C:
        if c.status != "not yet searched":
            continue
        words = subjects.get(c.key, ())
        hits = sorted(k for k, s in SOURCES.items()
                      if any(w in (s.kind or "").lower() or w in (s.citation or "").lower() for w in words))
        if hits:
            held[c.key] = hits
    return {"classes_marked_unsearched_whose_evidence_is_held": held,
            "how_many": len(held),
            "why_this_check_exists": "next_kit_inhibitor was one of these and the collision of a source key is "
                                     "what caught it, not any check in this module.",
            "run_this_before_searching_a_class": True}
