"""Every way a blast can survive treatment, enumerated before any treatment is chosen.

An escape here is a property of the DISEASE (or of the patient), stated in terms of what it
defeats. It does not mention a programme, because the list has to exist before the search for one
and must not be shaped by it. Three things keep it honest:

*   The list is audited against an independent taxonomy of thirteen classes (`Taxon`). A class
    with no escape and no pointer to where the model handles it fails the suite, so a class cannot
    be empty by omission.
*   Each escape states how close its evidence comes to a dog with this disease (`DogEvidence`).
    Most are human transfers and say so. Under the owner's bar a mechanism shown in people with
    this disease is a sound basis; what is not allowed is for it to read as canine.
*   An escape is either CERTAIN (a state any blast can enter, or a trait present at diagnosis in a
    meaningful share of patients, so it must be closed outright), or PER DIVISION (a mutation,
    whose presence depends on how many divisions the clone has been through), or HOST (the
    patient's own response to the treatment). Only the second kind has a rate, and the rate is
    derived from ledger entries rather than typed.

A clone is a ROUTE: a set of escapes in one cell. The certain and host escapes are taken to be
available together in the same cell, which is the unflattering assumption; mutational escapes
join a route only if enough divisions have happened for a cell carrying all of them to exist.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from itertools import combinations

from .blood_ledger import LEDGER
from .core.blood_regimen import (  # noqa: F401
    Scope,
    ALL_STRATA, PrevalenceSense, Reach, Axis, DogEvidence, Escape, Layer, Presence, RateModel,
                                 Stratum, Tag, Taxon)

B, T, M, U = Stratum.B_ALL, Stratum.T_ALL, Stratum.AML, Stratum.AUL

B_LINEAGE_ANTIGENS = frozenset({"CD19", "CD20", "CD22", "CD79A"})
T_LINEAGE_ANTIGENS = frozenset({"CD3", "CD5", "CD7"})
MYELOID_ANTIGENS = frozenset({"CD33", "CD123"})
PAN_LEUKOCYTE = frozenset({"CD45"})

CERTAIN, PER_DIVISION, HOST = Presence.CERTAIN, Presence.PER_DIVISION, Presence.HOST
E = DogEvidence

ESCAPES = (
    # ---- getting the drug in and keeping it there --------------------------------------------
    Escape("B01", "efflux pump switched on", Taxon.TRANSPORT, Axis.CYTOTOXIC, CERTAIN,
           E.DOG_THIS_DISEASE_CELLS,
           "P-glycoprotein pumps anthracyclines and vinca alkaloids out of the cell. A canine "
           "leukaemia cell line selected with doxorubicin raised the pump and resisted doxorubicin "
           "and vincristine, but not prednisolone, and a pump blocker reversed it. In people the "
           "pump is already on at diagnosis in 35% of younger and 71% of elderly myeloid cases.",
           sources=("PMID 24975508", "PMID 10419902", "PMID 9129038"),
           prevalence_keys=("efflux_pump_at_diagnosis_dogs",),
           related_figures=("efflux_pump_at_diagnosis_younger", "efflux_pump_at_diagnosis_elderly"),
           prevalence_sense=PrevalenceSense.AS_GIVEN,
           confers=frozenset({Tag.EFFLUX_PUMP})),
    Escape("B02", "nucleoside transporter absent", Taxon.TRANSPORT, Axis.CYTOTOXIC, CERTAIN,
           E.HUMAN_THIS_DISEASE,
           "Cytarabine at ordinary doses enters the cell on a nucleoside transporter. It was "
           "absent at diagnosis in 17% of 123 patients, and its absence went with earlier relapse.",
           sources=("PMID 12060121", "PMID 12008078"),
           prevalence_keys=("nucleoside_transporter_present_at_diagnosis",),
           prevalence_sense=PrevalenceSense.COMPLEMENT,
           confers=frozenset({Tag.NUCLEOSIDE_UPTAKE})),
    # ---- activating the drug, or inactivating it ---------------------------------------------
    Escape("B03", "activating kinase spliced out", Taxon.ACTIVATION, Axis.CYTOTOXIC, CERTAIN,
           E.HUMAN_THIS_DISEASE,
           "Cytarabine and its relatives are inert until deoxycytidine kinase adds a phosphate. "
           "Resistant patients carry inactive, alternatively spliced forms of the kinase; "
           "mutations of it are rare. A splicing change is a state, not a mutation, so it is "
           "charged as certain.",
           sources=("PMID 10942400", "PMID 11830489", "PMID 12406011"),
           confers=frozenset({Tag.NUCLEOSIDE_ACTIVATION})),
    Escape("B04", "active triphosphate broken down", Taxon.ACTIVATION, Axis.CYTOTOXIC, CERTAIN,
           E.HUMAN_THIS_DISEASE,
           "An enzyme inside the blast (SAMHD1) hydrolyses the active triphosphate of cytarabine. "
           "Its level varies between patients at diagnosis and sets the response.",
           sources=("PMID 27991919",),
           confers=frozenset({Tag.NUCLEOTIDE_HYDROLYSIS})),
    Escape("B05", "inactivating nucleotidase high", Taxon.ACTIVATION, Axis.CYTOTOXIC, CERTAIN,
           E.HUMAN_THIS_DISEASE,
           "A nucleotidase strips the first phosphate back off cytarabine. It was expressed at "
           "diagnosis in 37% of 123 patients and went with shorter survival.",
           sources=("PMID 12060121", "PMID 12823345"),
           prevalence_keys=("nucleotidase_high_at_diagnosis",),
           prevalence_sense=PrevalenceSense.AS_GIVEN,
           confers=frozenset({Tag.NUCLEOTIDASE})),
    Escape("B06", "nucleotidase gain-of-function mutation", Taxon.ACTIVATION, Axis.CYTOTOXIC,
           PER_DIVISION, E.HUMAN_THIS_DISEASE,
           "Activating mutations of the same nucleotidase clear thiopurine nucleotides. Found in "
           "20 of 103 relapsed T-lineage cases and 1 of 35 B-lineage.",
           sources=("PMID 23377281", "PMID 23377183"),
           rate_model=RateModel.ACTIVATING_CHANGE,
           prevalence_keys=("nucleotidase_mutated_at_relapse_T", "nucleotidase_mutated_at_relapse_B"),
           confers=frozenset({Tag.THIOPURINE_METABOLISM})),
    Escape("B07", "purine-synthesis feedback mutation", Taxon.ACTIVATION, Axis.CYTOTOXIC,
           PER_DIVISION, E.HUMAN_THIS_DISEASE,
           "Mutations that remove feedback control of purine synthesis out-compete thiopurines. "
           "Found in 24 of 358 relapsed B-lineage cases.",
           sources=("PMID 25962120",),
           rate_model=RateModel.ACTIVATING_CHANGE,
           prevalence_keys=("purine_synthesis_mutated_at_relapse",),
           confers=frozenset({Tag.THIOPURINE_METABOLISM})),
    Escape("B08", "antifolate no longer retained", Taxon.ACTIVATION, Axis.CYTOTOXIC,
           PER_DIVISION, E.HUMAN_THIS_DISEASE,
           "Methotrexate is held in the cell by an enzyme that adds glutamates to it. That enzyme "
           "is one of twelve genes enriched for mutation at relapse.",
           sources=("PMID 31697823",),
           rate_model=RateModel.BOTH_COPIES_LOSS,
           prevalence_keys=("relapse_genes_in_early_relapse",),
           confers=frozenset({Tag.FOLATE_PATHWAY})),
    Escape("B13", "activated alkylator detoxified", Taxon.ACTIVATION, Axis.CYTOTOXIC, CERTAIN,
           E.ANIMAL_MODEL,
           "Aldehyde dehydrogenase destroys the active form of cyclophosphamide before it reaches "
           "DNA. Resistant mouse and rat leukaemias carry very high levels of it. Normal and "
           "leukaemic stem cells are rich in the enzyme, so it is charged as certain. It protects "
           "against cyclophosphamide and its relatives only, not other alkylators or radiation.",
           sources=("PMID 6488175", "PMID 2400809", "PMID 1741771"),
           confers=frozenset({Tag.ALKYLATOR_DETOXIFICATION})),
    Escape("B19", "hypomethylating drug not activated", Taxon.ACTIVATION, Axis.EPIGENETIC,
           CERTAIN, E.CLASS,
           "Azacitidine and decitabine need the same kind of kinase activation as cytarabine and "
           "are destroyed by the same deaminase. Charged as certain, as a class, because no paper "
           "on it was fetched for this line.",
           confers=frozenset({Tag.HYPOMETHYLATOR_METABOLISM})),
    # ---- the target is altered ---------------------------------------------------------------
    Escape("B09", "steroid receptor or its co-factor lost", Taxon.TARGET, Axis.GLUCOCORTICOID,
           PER_DIVISION, E.HUMAN_THIS_DISEASE,
           "Steroids kill lymphoid blasts through their receptor. Loss of one copy of the "
           "receptor, or a mutation of the acetylase it works through (18.3% of relapses), "
           "blunts the kill.",
           sources=("PMID 21390130", "PMID 31697823"),
           rate_model=RateModel.ONE_COPY_LOSS,
           prevalence_keys=("receptor_acetylase_mutated_at_relapse",),
           confers=frozenset({Tag.STEROID_RECEPTOR})),
    Escape("B10", "blast makes its own asparagine", Taxon.TARGET, Axis.METABOLIC, CERTAIN,
           E.DOG_OTHER_DISEASE,
           "The asparagine-depleting enzyme works only on cells that cannot make asparagine. In "
           "canine lymphoid cell lines the synthetase gene decided the response in culture. It is "
           "switched by methylation, a state and not a mutation. The same paper found that "
           "5-azacytidine INCREASED resistance, and that the gene did not predict survival in "
           "treated dogs.",
           sources=("PMID 24033105",),
           confers=frozenset({Tag.ASPARAGINE_SELF_SUPPLY})),
    Escape("B14", "topoisomerase II reduced", Taxon.TARGET, Axis.CYTOTOXIC, CERTAIN, E.CLASS,
           "Anthracyclines and etoposide kill by trapping topoisomerase II, so a cell with less of "
           "it is harder to kill. The enzyme was expressed in only 37% of 123 patients at "
           "diagnosis; the link to resistance is drug-class knowledge.",
           sources=("PMID 12060121",),
           confers=frozenset({Tag.TOPOISOMERASE_ALTERED})),
    Escape("B15", "tubulin altered", Taxon.TARGET, Axis.CYTOTOXIC, PER_DIVISION, E.CLASS,
           "Vinca alkaloids bind tubulin; changes in tubulin weaken the binding. Drug-class "
           "knowledge; no paper on it was fetched for this line.",
           rate_model=RateModel.ACTIVATING_CHANGE,
           confers=frozenset({Tag.TUBULIN_ALTERED})),
    Escape("B16", "kinase drug-site mutation", Taxon.TARGET, Axis.KINASE_SIGNAL, PER_DIVISION,
           E.HUMAN_THIS_DISEASE,
           "A single change in the kinase stops its inhibitor binding. Shown at relapse on a "
           "selective FLT3 inhibitor in people. The driving duplication itself is measured in "
           "dogs with this disease (3 of 36, and 2 of 7 in a second series).",
           sources=("PMID 22504184", "PMID 18977066", "PMID 21272320"),
           rate_model=RateModel.ACTIVATING_CHANGE,
           prevalence_keys=("flt3_duplication",),
           layer=Layer.RECEPTOR),
    # ---- damage is repaired, tolerated, or no longer kills -----------------------------------
    Escape("B20", "p53 lost", Taxon.DAMAGE_RESPONSE, Axis.CYTOTOXIC, PER_DIVISION,
           E.HUMAN_THIS_DISEASE,
           "DNA damage kills largely through p53. Altered in 27 of 218 relapsed B-lineage and 3 "
           "of 47 T-lineage cases, more than half gained at relapse. One mutant copy interferes "
           "with the normal one, so a single hit is charged as enough.",
           sources=("PMID 21747090",),
           rate_model=RateModel.ONE_COPY_LOSS,
           prevalence_keys=("tp53_altered_at_relapse_B", "tp53_altered_at_relapse_T"),
           confers=frozenset({Tag.P53_BLOCK})),
    Escape("B22", "resistance to sparsely ionising radiation", Taxon.DAMAGE_RESPONSE,
           Axis.RADIATION, CERTAIN, E.CLASS,
           "X-rays and gamma rays kill less well where oxygen is low, as it is beside the bone "
           "surface where stem cells sit, and where breaks are repaired efficiently. Densely "
           "ionising alpha particles do not depend on either. Radiobiology of the class; to be "
           "given a sourced size when radiation enters the catalogue.",
           confers=frozenset({Tag.LOW_LET_RESISTANCE})),
    # ---- another pathway carries the survival signal -----------------------------------------
    Escape("B17", "RAS pathway switched on", Taxon.SURVIVAL_SIGNALLING, Axis.KINASE_SIGNAL,
           CERTAIN, E.DOG_THIS_DISEASE,
           "An activating RAS mutation signals from below the receptor, so a receptor-kinase "
           "inhibitor no longer matters. MEASURED IN DOGS WITH THIS DISEASE: N-RAS in 14 of 36 "
           "acute cases at diagnosis. Being present at diagnosis in over a third of dogs, it is "
           "charged as certain rather than as a mutation still to happen.",
           sources=("PMID 18977066", "PMID 31088841"),
           prevalence_keys=("nras_mutated", "kras_mutated", "any_kinase_pathway_mutation"),
           prevalence_sense=PrevalenceSense.AS_GIVEN,
           layer=Layer.RAS),
    Escape("B18", "survival no longer depends on BCL2", Taxon.SURVIVAL_SIGNALLING, Axis.APOPTOSIS,
           CERTAIN, E.DOG_OTHER_DISEASE,
           "Blasts that lean on other survival proteins shrug off a BCL2 blocker. In people this "
           "goes with monocytic differentiation and with kinase-pathway mutations. In canine "
           "cells tested outside the body, malignant B cells were essentially insensitive to "
           "venetoclax while malignant T cells were highly sensitive.",
           sources=("PMID 36433867", "PMID 31974170", "PMID 31932844"),
           confers=frozenset({Tag.BCL2_INDEPENDENCE})),
    # ---- the state of the cell ---------------------------------------------------------------
    Escape("B23", "quiescent stem cell", Taxon.CELL_STATE, Axis.CELL_STATE, CERTAIN,
           E.HUMAN_THIS_DISEASE,
           "A small fraction of blasts sit out of cycle against the bone surface. Drugs that act "
           "on dividing cells do not touch them, and they regrow the disease. Shown for human "
           "myeloid stem cells and human lymphoid blasts in mice; the state is reversible, so "
           "every patient has it.",
           sources=("PMID 17952057", "PMID 27916615"),
           reach=Reach.SUBPOPULATION,    # a quiescent cell is a minority state within the tumour, not the tumour
           requires_division=False),
    Escape("B25", "lineage switch", Taxon.CELL_STATE, Axis.IMMUNE_EFFECTOR, CERTAIN,
           E.HUMAN_THIS_DISEASE,
           "Under pressure on a lineage antigen the clone can re-emerge as the other lineage, "
           "shedding every lymphoid marker at once: 12 of 166 relapses after CD19-directed cell "
           "therapy. A third to nearly a half of typed canine cases have no assignable lineage to "
           "begin with, so it is charged as certain here.",
           sources=("PMID 35482927", "PMID 26907630", "PMID 27460500"),
           prevalence_keys=("lineage_switch_among_relapses",),
           related_figures=("typed_undifferentiated_bennett", "meets_neither_criterion_harris"),
           prevalence_sense=PrevalenceSense.AS_GIVEN,
           removes_antigens=B_LINEAGE_ANTIGENS | T_LINEAGE_ANTIGENS),
    # ---- protection supplied by the tissue ---------------------------------------------------
    Escape("B11", "marrow support cells supply asparagine", Taxon.MICROENVIRONMENT, Axis.METABOLIC,
           CERTAIN, E.HUMAN_THIS_DISEASE,
           "Marrow stromal cells make about twenty times more of the synthetase than the blasts "
           "do and feed asparagine to blasts lying against them, undoing the enzyme treatment "
           "inside the marrow.",
           sources=("PMID 17380207",),
           reach=Reach.SUBPOPULATION,    # only the blasts in contact with marrow stroma are supplied
           confers=frozenset({Tag.ASPARAGINE_FROM_STROMA})),
    Escape("B26", "anchored to marrow support cells", Taxon.MICROENVIRONMENT, Axis.CYTOTOXIC,
           CERTAIN, E.HUMAN_THIS_DISEASE,
           "Blasts bound to the marrow's fibronectin through an adhesion receptor resist "
           "drug-induced death; blocking the receptor restored the kill in mice, and patients "
           "whose blasts carried it did far worse (15 of 25). A second adhesion receptor, CD44, "
           "is raised on the blasts of dogs with this disease.",
           sources=("PMID 12897778", "PMID 24629892"),
           reach=Reach.SUBPOPULATION,    # only the blasts actually anchored are sheltered
           prevalence_keys=("adhesion_receptor_positive",),
           prevalence_sense=PrevalenceSense.AS_GIVEN,
           confers=frozenset({Tag.STROMAL_ADHESION})),
    # ---- hiding from or disarming immune killing ---------------------------------------------
    Escape("B27", "CD19 lost", Taxon.IMMUNE_EVASION, Axis.IMMUNE_EFFECTOR, CERTAIN,
           E.HUMAN_THIS_DISEASE,
           "68 of 166 relapses after CD19-directed cell therapy had lost the antigen, by "
           "mutation or by an alternative splice that exists before treatment. Because the "
           "variant pre-exists, it is charged as certain.",
           sources=("PMID 35482927", "PMID 30275569", "PMID 26516065"),
           prevalence_keys=("antigen_negative_among_relapses",
                            "relapsed_after_single_antigen_cell_therapy"),
           prevalence_sense=PrevalenceSense.AS_GIVEN,
           removes_antigens=frozenset({"CD19"}), strata=frozenset({B})),
    Escape("B28", "CD20 lost", Taxon.IMMUNE_EVASION, Axis.IMMUNE_EFFECTOR, CERTAIN,
           E.DOG_OTHER_DISEASE,
           "Dogs with nodal B-cell disease given CD20-directed cell therapy relapsed with "
           "CD20-negative disease. Measured in dogs, but not in this disease.",
           sources=("PMID 32002286",),
           removes_antigens=frozenset({"CD20"}), strata=frozenset({B})),
    Escape("B29", "CD22 thinned out", Taxon.IMMUNE_EVASION, Axis.IMMUNE_EFFECTOR, CERTAIN,
           E.HUMAN_THIS_DISEASE,
           "Relapse after CD22-directed cell therapy came with fewer CD22 molecules per cell "
           "rather than none.",
           sources=("PMID 29155426",),
           removes_antigens=frozenset({"CD22"}), strata=frozenset({B})),
    Escape("B30", "CD45 absent", Taxon.IMMUNE_EVASION, Axis.IMMUNE_EFFECTOR, CERTAIN,
           E.HUMAN_THIS_DISEASE,
           "The pan-leukocyte antigen is missing at diagnosis in 68 of 529 B-precursor and 4 of "
           "109 T-lineage cases in children. The blasts of the canine cases read for this line "
           "carried it, but nobody has counted how often a dog's do not.",
           sources=("PMID 9797079",),
           prevalence_keys=("cd45_negative_B_precursor", "cd45_negative_T_lineage"),
           prevalence_sense=PrevalenceSense.AS_GIVEN,
           removes_antigens=PAN_LEUKOCYTE),
    Escape("B31", "T-lineage antigens lost", Taxon.IMMUNE_EVASION, Axis.IMMUNE_EFFECTOR, CERTAIN,
           E.CLASS,
           "Any treatment aimed at one surface antigen selects for cells without it. Charged for "
           "the T-lineage antigens as a class; no paper on it was fetched for this line.",
           removes_antigens=frozenset({"CD5", "CD7"}), strata=frozenset({T})),
    Escape("B32", "myeloid antigens lost", Taxon.IMMUNE_EVASION, Axis.IMMUNE_EFFECTOR, CERTAIN,
           E.CLASS,
           "The same, for the myeloid antigens. Charged as a class.",
           removes_antigens=MYELOID_ANTIGENS, strata=frozenset({M})),
    Escape("B33", "class II tissue-type molecules switched down", Taxon.IMMUNE_EVASION,
           Axis.IMMUNE_EFFECTOR, CERTAIN, E.HUMAN_THIS_DISEASE,
           "Donor helper T cells recognise the blast through its class II tissue-type molecules. "
           "After matched grafts the blasts had switched them down in 17 of 34 relapses, with no "
           "mutation: a state, so charged as certain. Class I is left intact, so the cell still "
           "holds natural killer cells off.",
           sources=("PMID 30380364", "PMID 30911134"),
           prevalence_keys=("class_two_down_after_graft",),
           prevalence_sense=PrevalenceSense.AS_GIVEN,
           confers=frozenset({Tag.CLASS_TWO_DOWN})),
    Escape("B39", "unshared tissue-type set deleted", Taxon.IMMUNE_EVASION, Axis.IMMUNE_EFFECTOR,
           PER_DIVISION, E.HUMAN_THIS_DISEASE,
           "After a HALF-matched graft the donor's T cells are aimed mainly at the tissue-type "
           "set the donor does not share. In 5 of 17 relapses the blasts had deleted exactly that "
           "set, by replacing the chromosome arm with a copy of its partner. One event, so it is "
           "rated as one. It matters only to a half-matched graft.",
           sources=("PMID 19641204",),
           rate_model=RateModel.SECOND_COPY_EVENT,
           prevalence_keys=("tissue_type_lost_after_half_matched_graft",),
           confers=frozenset({Tag.MISMATCHED_SET_DELETED})),
    Escape("B40", "class I tissue-type molecules lost", Taxon.IMMUNE_EVASION, Axis.IMMUNE_EFFECTOR,
           PER_DIVISION, E.CLASS,
           "Losing class I altogether hides the blast from killer T cells. It also removes the "
           "signal that holds natural killer cells off, so it cannot co-exist with that escape. "
           "Class knowledge; rarely the route taken after a graft in people.",
           rate_model=RateModel.BOTH_COPIES_LOSS,
           confers=frozenset({Tag.CLASS_ONE_LOST})),
    Escape("B34", "ligands that switch T cells off", Taxon.IMMUNE_EVASION, Axis.IMMUNE_EFFECTOR,
           CERTAIN, E.HUMAN_THIS_DISEASE,
           "Blasts relapsing after a graft had re-set the ligands that regulate T cells (PD-L1, "
           "B7-H3, CD80, PVRL2), with matching exhaustion of the donor T cells. One of those "
           "ligands, CD80, is on the blasts of 72% of 39 dogs with the myeloid form, though "
           "what it does there has not been tested.",
           sources=("PMID 30911134", "PMID 39224452"),
           prevalence_keys=("cd80_on_myeloid_blasts",),
           prevalence_sense=PrevalenceSense.AS_GIVEN,
           confers=frozenset({Tag.T_CELL_INHIBITION})),
    Escape("B35", "natural killer cells held off by self", Taxon.IMMUNE_EVASION,
           Axis.IMMUNE_EFFECTOR, CERTAIN, E.HUMAN_THIS_DISEASE,
           "A natural killer cell is inhibited by the tissue type it shares with its target. "
           "Donor natural killer cells protected against relapse only where donor and patient "
           "were mismatched for that signal.",
           sources=("PMID 11896281",),
           confers=frozenset({Tag.NK_INHIBITION})),
    # ---- the immune treatment itself fails in the patient ------------------------------------
    Escape("B36", "infused cells do not last", Taxon.EFFECTOR_FAILURE, Axis.IMMUNE_EFFECTOR,
           CERTAIN, E.DOG_OTHER_DISEASE,
           "Engineered T cells given to dogs have failed by disappearing, and dogs made "
           "antibodies against the mouse-derived part of the receptor. Measured in dogs with "
           "nodal disease. Charged as certain because it is what has actually happened in dogs.",
           scope=Scope.DOG_WIDE,
           scope_reason=(
               "Whether an infused product persists is a fact about THIS DOG and this product -- its milieu, and in the canine case antibodies it made against the mouse-derived part of the receptor, which circulate. A product that disappears does not disappear from the blood and persist in the spinal fluid. So the per-compartment search may not decline it at one site having charged it at another."),
           sources=("PMID 32002286", "PMID 41376156"),
           confers=frozenset({Tag.EFFECTOR_NOT_PERSISTING})),
    Escape("B37", "graft not sustained", Taxon.EFFECTOR_FAILURE, Axis.HOST, HOST,
           E.DOG_OTHER_DISEASE,
           "If the donor's blood system is rejected or the dog's own returns, the graft's effect "
           "against the disease goes with it. One of eight healthy dogs did not keep the graft "
           "long term after radio-antibody conditioning.",
           scope=Scope.DOG_WIDE,
           scope_reason=(
               "Rejection or return of the dog's own blood system is a whole-animal event. There is no reading on which a graft is lost in one compartment and sustained in another."),
           sources=("PMID 22134165", "PMID 35789057"),
           prevalence_keys=("graft_not_sustained",),
           prevalence_sense=PrevalenceSense.AS_GIVEN,
           rate_model=RateModel.HOST_PROBABILITY, host_probability_key="graft_not_sustained",
           confers=frozenset({Tag.DONOR_IMMUNITY_LOST})),
    # ---- the EFFECTOR is blunted although the blast still carries the antigen -----------------
    # These three were found by auditing the escape list against the list of KILLING MECHANISMS
    # rather than against the literature the ledger was built from. That literature is the
    # drug-resistance literature, so the enumeration covered every drug axis well and covered the
    # effector cells only where an antigen is lost. An agent can fail with its antigen fully
    # displayed, because the thing doing the killing -- complement, a natural killer cell, a
    # phagocyte -- is held off by a separate mechanism. Two other lines on this project found the
    # same shape of hole independently, which says it follows from how an escape ledger gets built.
    Escape("B41", "the complement brake is turned up", Taxon.IMMUNE_EVASION, Axis.IMMUNE_EFFECTOR,
           CERTAIN, E.HUMAN_OTHER_DISEASE,
           "A naked antibody kills partly by fixing complement. The regulators CD55 and CD59 stop "
           "the membrane attack complex forming, and cells overexpressing CD59 were directly "
           "responsible for resistance to antibody-plus-complement killing. The rise in those "
           "regulators in resistant cells came from SELECTION OF PRE-EXISTING CLONES rather than "
           "from induction by the treatment, which is why this is charged as standing rather than "
           "acquired: the subclone is there before the antibody is given.",
           sources=("PMID 21252115", "PMID 12710585"),
           confers=frozenset({Tag.COMPLEMENT_BRAKE})),
    Escape("B42", "activating ligands shed as decoys", Taxon.IMMUNE_EVASION, Axis.IMMUNE_EFFECTOR,
           CERTAIN, E.HUMAN_THIS_DISEASE,
           "The blast displays stress ligands that switch a natural killer cell or a T cell ON "
           "through the NKG2D receptor. Shedding them into the blood as soluble decoys blunts that "
           "killing without losing any lineage antigen, and the soluble ligand also pulls the "
           "receptor off the effector. Reported in the T-lineage acute disease and, with the "
           "shedding machinery worked out, in the chronic form at about three times the healthy "
           "level with the receptor down-modulated on the patient's own killer T cells. This is "
           "the mirror image of the inhibitory brake already in this list: one holds the effector "
           "off, the other fails to switch it on.",
           sources=("PMID 37928520", "PMID 22215138"),
           confers=frozenset({Tag.ACTIVATING_LIGAND_SHED})),
    Escape("B43", "the do-not-eat-me signal", Taxon.IMMUNE_EVASION, Axis.IMMUNE_EFFECTOR,
           CERTAIN, E.DOG_OTHER_DISEASE,
           "CD47 on the blast engages SIRP-alpha on a macrophage and tells it not to eat the cell. "
           "That blocks the phagocytic arm that a naked antibody and a radio-antibody both depend "
           "on. THE DOG EVIDENCE IS DIRECT ON THE MECHANISM: the canine CD47/SIRP-alpha axis is "
           "conserved biochemically and functionally, and blocking it stimulates phagocytosis of "
           "canine cancer cells. Measured in canine nodal B-cell disease rather than in this "
           "disease, so the mechanism is canine and the presentation is not.",
           sources=("PMID 27856424",),
           confers=frozenset({Tag.DO_NOT_EAT_ME})),
    # ---- the patient neutralises the drug ----------------------------------------------------
    Escape("B12", "antibodies neutralise the enzyme", Taxon.HOST_PHARMACOLOGY, Axis.HOST, HOST,
           E.DOG_OTHER_DISEASE,
           "The asparagine-depleting enzyme is a bacterial protein. Three of ten dogs had "
           "antibodies to it after a single dose and four of seven after repeated doses; the "
           "coated form is bound less.",
           scope=Scope.DOG_WIDE,
           scope_reason=(
               "An anti-drug antibody response is made by the dog and circulates, and it acts by clearing the enzyme from the blood -- which is upstream of every compartment the enzyme would otherwise reach. A dog that has neutralised it has neutralised it everywhere."),
           sources=("PMID 23253146", "PMID 35781075"),
           rate_model=RateModel.HOST_PROBABILITY,
           host_probability_key="enzyme_antibody_after_one_dose",
           prevalence_keys=("anti_enzyme_antibodies_after_repeat_dosing",),
           prevalence_sense=PrevalenceSense.AS_GIVEN,
           confers=frozenset({Tag.ENZYME_NEUTRALISED})),
    Escape("B38", "graft held down by its own protective drugs", Taxon.HOST_PHARMACOLOGY,
           Axis.HOST, CERTAIN, E.CLASS,
           "The drug given to stop the graft attacking the dog also restrains it from attacking "
           "the disease, for as long as it is given (about thirty days in the canine protocol). "
           "Class knowledge of the drug; the schedule is from the canine series.",
           scope=Scope.PROGRAMME_WIDE,
           scope_reason=(
               "A fact about the PROGRAMME, not about any clone: the drug restraining the graft is given to the whole dog. It cannot hold the graft down in the blood and leave it free in the spinal fluid, and declining it at one site is declining part of the programme being scored."),
           sources=("PMID 35789057",),
           confers=frozenset({Tag.IMMUNOSUPPRESSED_EFFECTOR})),
    # ---- mutation supply rises ---------------------------------------------------------------
    Escape("B21", "mismatch repair lost", Taxon.CLONAL_EVOLUTION, Axis.CYTOTOXIC, PER_DIVISION,
           E.HUMAN_THIS_DISEASE,
           "Three mismatch-repair genes are among those enriched at relapse. Losing the pathway "
           "does two things: thiopurine damage is no longer read as lethal, and the mutation "
           "rate rises 50-fold to 750-fold, so every other mutational escape arises faster in "
           "that clone. A route that contains this escape is scored at the raised rate.",
           sources=("PMID 31697823", "PMID 9054582", "PMID 9560383"),
           rate_model=RateModel.BOTH_COPIES_LOSS,
           prevalence_keys=("relapse_genes_in_early_relapse",),
           confers=frozenset({Tag.MISMATCH_TOLERANCE})),
    # ---- a clone that is not this leukaemia --------------------------------------------------
    Escape("B24", "pre-leukaemic clone", Taxon.SECOND_DISEASE, Axis.CELL_STATE, CERTAIN,
           E.HUMAN_THIS_DISEASE,
           "In people the founding mutation sits in normal-looking stem cells that survive "
           "chemotherapy and persist in remission. They carry none of the blast's dependencies, "
           "so nothing aimed at the blast touches them; only replacing the blood system does. "
           "Shown for the human myeloid form; not looked for in dogs, and charged as present.",
           sources=("PMID 24522528",),
           reach=Reach.SUBPOPULATION,    # the ancestral clone is a small reservoir beneath the blast population
           requires_division=False,
           confers=frozenset({Tag.NOT_YET_MALIGNANT})),
)

BY_KEY = {e.key: e for e in ESCAPES}
if len(BY_KEY) != len(ESCAPES):
    raise AssertionError("two escapes share a key")

#: The escape whose presence in a route raises the mutation rate of the rest of that route.
HYPERMUTATOR = BY_KEY["B21"]


@dataclass(frozen=True)
class Elsewhere:
    """A member of the taxonomy that the model handles somewhere other than this list. Stated so
    that its absence here cannot be read as its absence from the line."""
    name: str
    taxon: Taxon
    handled_by: str
    built: bool
    sources: tuple = ()


HANDLED_ELSEWHERE = (
    Elsewhere("sanctuary sites behind a barrier", Taxon.SANCTUARY,
              "the site table (`blood_sites`), where each is a row with its own mark", True),
    Elsewhere("regrowth in the gaps a damaged marrow forces between cycles", Taxon.HOST_PHARMACOLOGY,
              "the time-course of the programme, stage 2", False),
    Elsewhere("death before the disease is cleared (high counts, tumour lysis, sepsis, bleeding)",
              Taxon.HOST_PHARMACOLOGY, "the mortality ledger and net-survival gate, stage 2", False,
              ("PMID 27402031", "PMID 39701557")),
    Elsewhere("mutations caused by the treatment itself", Taxon.CLONAL_EVOLUTION,
              "a rate multiplier while mutagenic drugs or radiation are being given, stage 2", False,
              ("PMID 31697823",)),
    Elsewhere("a new cancer caused by the treatment, or arising in donor cells", Taxon.SECOND_DISEASE,
              "the mortality ledger at late horizons, stage 2", False, ("PMID 6355021",)),
    Elsewhere("kinase drivers present at diagnosis that speed growth", Taxon.SURVIVAL_SIGNALLING,
              "the growth bar, stage 2", False, ("PMID 18977066",)),
)


@dataclass(frozen=True)
class Exclusive:
    """Two escapes that cannot sit in the same cell, with the mechanism that forbids it. Without
    this the unflattering assumption (every standing escape together) would include states that
    contradict each other, and a route no cell can occupy would be scored as real."""
    a: str
    b: str
    why: str


EXCLUSIVE = (
    Exclusive("B40", "B35",
              "A cell that has lost class I has nothing left to hold a natural killer cell off with."),
)

#: Escapes that describe a SEPARATE cell population rather than a trait a blast can add, with the
#: traits that population does carry. It is scored as its own route and kept out of the blast
#: routes, because it has none of the blast's lesions and the blast has none of its normality.
OWN_POPULATION = {
    "B24": (("B23", "B13", "B22"),
            "The pre-leukaemic clone is a normal-looking blood stem cell: out of cycle, rich in "
            "aldehyde dehydrogenase, and sitting in the low-oxygen niche by the bone surface. It "
            "has lost no antigen and no tissue-type molecule and carries no resistance mutation."),
}


# ---- which escapes apply where ---------------------------------------------------------------
def in_stratum(stratum: Stratum) -> tuple:
    return tuple(e for e in ESCAPES if stratum in e.strata)


def standing(stratum: Stratum) -> tuple:
    """Escapes taken to be available to every blast: certain states and host responses."""
    return tuple(e for e in in_stratum(stratum)
                 if e.presence is not PER_DIVISION and e.key not in OWN_POPULATION)


def second_population_routes(stratum: Stratum) -> tuple:
    """One route per separate population: the population itself plus the traits it carries."""
    out = []
    for key, (traits, _why) in OWN_POPULATION.items():
        members = [BY_KEY[key]] + [BY_KEY[t] for t in traits]
        if all(stratum in e.strata for e in members):
            out.append(frozenset(members))
    return tuple(out)


def _apply_exclusions(route: frozenset) -> tuple:
    """Split a route that holds a forbidden pair into the routes that hold one member each."""
    for x in EXCLUSIVE:
        a, b = BY_KEY[x.a], BY_KEY[x.b]
        if a in route and b in route:
            return _apply_exclusions(route - {a}) + _apply_exclusions(route - {b})
    return (route,)


def mutational(stratum: Stratum) -> tuple:
    return tuple(e for e in in_stratum(stratum) if e.presence is PER_DIVISION)


# ---- how often a mutational escape is present ------------------------------------------------
def _get(mode: str):
    return lambda key: LEDGER.value(key, mode=mode)


def divisions_along_a_lineage(burden: float, get) -> float:
    """Divisions separating a cell in a clone of `burden` cells from the founder."""
    return math.log2(burden) * get("divisions_per_net_doubling")


def per_division(escape: Escape, get, fold: float = 1.0) -> float:
    """Chance per division of the first (or only) step of a mutational escape."""
    if escape.presence is not PER_DIVISION:
        raise ValueError(f"{escape.key} is not a mutation and has no per-division rate")
    if escape.rate_model is RateModel.SECOND_COPY_EVENT:
        return get("second_copy_loss_per_division")
    mu = get("mutations_per_base_per_division") * fold
    if escape.rate_model is RateModel.ACTIVATING_CHANGE:
        return mu * get("activating_changes_per_gene") / get("substitutions_per_base")
    return mu * get("inactivating_positions_per_gene")


def cell_frequency(escape: Escape, burden: float, get, fold: float = 1.0) -> float:
    """Chance that a given cell carries the escape when the clone has reached `burden` cells.
    Certain and host escapes return 1: they are charged as present. A two-step loss is scored as
    the product of two independent steps, which over-counts by about a factor of two against the
    exact ordered calculation and so errs toward the escape being present."""
    if escape.presence is not PER_DIVISION:
        return 1.0
    g = divisions_along_a_lineage(burden, get)
    f = -math.expm1(-per_division(escape, get, fold) * g)
    if escape.rate_model is RateModel.BOTH_COPIES_LOSS:
        f *= -math.expm1(-get("second_copy_loss_per_division") * g)
    return f


def expected_carriers(route, burden: float, get) -> float:
    """Expected number of cells carrying every escape in `route`. If the route includes loss of
    mismatch repair, the other mutations in it arise at the raised rate."""
    fold = get("mismatch_repair_loss_fold") if HYPERMUTATOR in route else 1.0
    n = burden
    for e in route:
        n *= cell_frequency(e, burden, get, 1.0 if e is HYPERMUTATOR else fold)
    return n


def reachable(route, burden: float, get) -> bool:
    return expected_carriers(route, burden, get) >= get("reachable_at_expected_cells")


def reachable_mutation_sets(stratum: Stratum, burden: float, mode: str = "conservative") -> tuple:
    """Every set of mutational escapes that can co-exist in one cell at this burden. Enumerated
    exhaustively, because adding the mismatch-repair escape can make a larger set MORE reachable,
    so reachability is not monotone and pruning would be wrong."""
    get = _get(mode)
    pool = mutational(stratum)
    out = []
    for size in range(len(pool) + 1):
        for combo in combinations(pool, size):
            if reachable(combo, burden, get):
                out.append(frozenset(combo))
    return tuple(out)


# ---- the dog level, which is not the cell level ----------------------------------------------
# A STANDING escape is a fact about the dog: its disease either carries the mechanism or it does
# not, and the measured prevalence is a share of DOGS. A PER-DIVISION escape is a fact about a cell
# within one dog, and its frequency comes from a mutation rate and a number of divisions. Charging
# every dog with every standing mechanism at once confuses the two, and it produces a combination
# that occurs in about one dog in twenty-five thousand -- the flat worst-case corner this project
# has twice recorded as not being a state anything occupies. The first route table built that way
# returned every site OPEN in every lineage for every programme, which is the signature of a corner
# rather than of a disease.

# Taxa that describe THE AGENT OR THE HOST'S HANDLING OF IT, not a trait of the dog's disease.
# "Infused cells do not last", "the graft is not sustained" and "the drug given to protect the graft
# holds the effector down" are properties the programme brings with it; they are charged in every
# dog, correctly, and they are not dimensions of a dog type. Mixing them into the dog's own traits
# inflated the type: the escape list bundles properties of the dog with properties of the agent,
# which is the same shape as the effector audit's finding one level down.
AGENT_PROPERTY_TAXA = (Taxon.EFFECTOR_FAILURE, Taxon.HOST_PHARMACOLOGY)


def measured_prevalence(escape: Escape, get) -> Optional[float]:
    """Share of DOGS whose disease carries this mechanism, from keys whose SENSE is declared, read
    at the unflattering end. None where nothing has been measured."""
    if escape.presence is PER_DIVISION or not escape.prevalence_keys:
        return None
    if escape.prevalence_sense is PrevalenceSense.AS_GIVEN:
        return max(get(k) for k in escape.prevalence_keys)
    if escape.prevalence_sense is PrevalenceSense.COMPLEMENT:
        return 1.0 - min(get(k) for k in escape.prevalence_keys)
    return None


def class_prevalence(taxon: Taxon, get) -> float:
    """The prevalence charged to a mechanism of this kind that nobody has counted, derived from the
    measured prevalences of the SAME KIND of mechanism, at the highest of them.

    This is the project's standing rule on unmeasured rates applied to the escape dimension: an
    unmeasured prevalence swept to one is not neutral, it is maximal, and twenty of this line's
    thirty-three standing escapes have no count behind them. Charging all twenty as present in
    every dog is what made the first route table read every site open in every lineage for every
    programme. Where the kind has no measurement either, the highest prevalence measured anywhere
    in this disease is used, which is still the unflattering end of everything counted. Labelled a
    class assumption, never a measurement."""
    same = [p for e in ESCAPES
            if e.taxon is taxon and (p := measured_prevalence(e, get)) is not None]
    if same:
        return max(same)
    return max(p for e in ESCAPES if (p := measured_prevalence(e, get)) is not None)


def dog_level_prevalence(escape: Escape, get) -> Optional[float]:
    """Share of dogs whose disease carries this standing mechanism. None means CHARGED IN EVERY
    DOG, which is now reserved for the mechanisms that are properties of the agent rather than of
    the dog; every trait of the dog's own disease carries either a measurement or a class
    assumption derived from measurements of its own kind."""
    if escape.presence is PER_DIVISION:
        return None
    p = measured_prevalence(escape, get)
    if p is not None:
        return p                      # a measurement in dogs beats a rule about its taxon
    if escape.taxon in AGENT_PROPERTY_TAXA:
        return None
    return class_prevalence(escape.taxon, get)


def escape_costs(stratum: Stratum, burden: float, mode: str = "conservative",
                 acquired: bool = True) -> dict:
    """What it COSTS a route to contain each escape, in minus-log share of dogs, so that the cost
    of a route is additive and the commonest route is the cheapest one.

    Three kinds of cost, and they are kept apart because they are three different quantities:
      * a trait of the dog's disease pays -log(share of dogs carrying it), measured or class-assumed;
      * a mechanism the TREATMENT brings with it (the infused cells not lasting, the graft not
        holding, the drug given to protect the graft) pays nothing, because the programme brings it
        to every dog;
      * a mutation acquired during growth pays nothing if the clone is big enough to contain it and
        is unavailable if it is not -- that is a share of CELLS inside one dog, a different
        denominator from a share of dogs, so it is never multiplied into the same product.

    `acquired=False` withholds both the mutations and the mechanisms held by only PART of a tumour,
    leaving the bulk: the right population for a RESPONSE, since a complete remission is the bulk
    driven out of sight and a resistant reservoir of a few thousand cells does not prevent it. With
    them in, the question becomes whether every clone is cleared, which is what a cure means and
    what this line's ten-year goal requires. Calibrating a clearance model against measured response
    rates is the confusion another line reported this morning -- a response is not a cleared site --
    so the two are computed separately and the calibration uses the bulk.
    """
    get = _get(mode)
    out = {}
    for e in ESCAPES:
        if stratum not in e.strata:
            continue
        if e.presence is PER_DIVISION:
            out[e.key] = (0.0 if acquired and reachable((e,), burden, get) else math.inf)
            continue
        if e.reach is Reach.SUBPOPULATION and not acquired:
            out[e.key] = math.inf          # in every tumour, but not in the bulk of it
            continue
        p = dog_level_prevalence(e, get)
        out[e.key] = 0.0 if p is None else (-math.log(p) if p > 0 else math.inf)
    return out


def dog_types(stratum: Stratum, mode: str = "conservative") -> tuple:
    """Kept for the shape reports: the single commonest standing-escape set, which is every
    mechanism charged to every dog plus nothing optional. The ROUTE SEARCH does not enumerate dog
    types -- see `blood_routes.worst_occupiable_route`. Enumerating them was tried and abandoned
    twice: charging every mechanism to every dog gave a corner that occurs in about one dog in six
    hundred to fourteen hundred and made every site read open, and enumerating the sets above a
    floor is 2^26 sets in this disease, which does not finish. The question a verdict needs is not
    which sets occur but WHICH IS THE COMMONEST DOG IN WHICH A GIVEN PROGRAMME FAILS, and that is a
    minimum-cost cover, solved exactly in the routes module."""
    get = _get(mode)
    always = tuple(e for e in standing(stratum) if dog_level_prevalence(e, get) is None)
    return ((frozenset(always), 1.0),)


def the_corner_that_is_excluded(stratum: Stratum, mode: str = "conservative") -> dict:
    """The dog carrying every measured mechanism at once: reported, with how often it occurs, and
    excluded. Reported rather than dropped silently, because the first route table on this line was
    built on exactly this corner and returned every site open in every lineage."""
    get = _get(mode)
    optional = [(e, dog_level_prevalence(e, get)) for e in standing(stratum)]
    optional = [(e, p) for e, p in optional if p is not None]
    share = 1.0
    for _e, p in optional:
        share *= p
    kept = dog_types(stratum, mode)
    return {"mechanisms carrying a prevalence": len(optional),
            "share of dogs carrying all of them": share,
            "one dog in": (1.0 / share) if share else math.inf,
            "floor": get("dog_type_floor"),
            "excluded": share < get("dog_type_floor"),
            "largest set kept": max(len(c) for c, _ in kept),
            "its share of dogs": max(s for _, s in kept),
            "charged unconditionally": len(standing(stratum)) - len(optional)}


def maximal_routes(stratum: Stratum, burden: float, mode: str = "conservative") -> tuple:
    """The routes a programme has to close: each occupiable dog type together with each maximal
    reachable set of mutations inside it. A smaller route is defeated by fewer agents, so if the
    maximal ones close, every route inside them closes."""
    routes = set()
    for base, _share in dog_types(stratum, mode):
        for s in reachable_mutation_sets(stratum, burden, mode):
            routes.update(_apply_exclusions(base | s))
    blast = [r for r in routes if not any(r < other for other in routes)]
    blast.sort(key=lambda r: sorted(e.key for e in r))
    return tuple(blast) + second_population_routes(stratum)


def routes_with_their_share(stratum: Stratum, burden: float, mode: str = "conservative") -> dict:
    """Each route with the share of dogs its dog type represents, so an open route can be reported
    with a weight of dogs rather than as a probability."""
    out = {}
    for base, share in dog_types(stratum, mode):
        for s in reachable_mutation_sets(stratum, burden, mode):
            for r in _apply_exclusions(base | s):
                key = tuple(sorted(e.key for e in r))
                out[key] = max(out.get(key, 0.0), share)
    return out


# ---- audits ----------------------------------------------------------------------------------
def taxonomy() -> dict:
    """Each class of the independent taxonomy with what the line holds under it."""
    return {t: (tuple(e for e in ESCAPES if e.taxon is t),
                tuple(x for x in HANDLED_ELSEWHERE if x.taxon is t)) for t in Taxon}


def empty_classes() -> tuple:
    """Classes with no escape and no pointer. Must be empty."""
    return tuple(t for t, (escapes, elsewhere) in taxonomy().items() if not escapes and not elsewhere)


def unbuilt() -> tuple:
    """Members of the taxonomy that are named but not yet implemented. They are NOT covered, and
    the line may not report closure while this is non-empty."""
    return tuple(x for x in HANDLED_ELSEWHERE if not x.built)


def exclusions_are_real() -> tuple:
    """Every declared exclusion must name two escapes that exist. Returns the broken ones."""
    return tuple(x for x in EXCLUSIVE if x.a not in BY_KEY or x.b not in BY_KEY) + tuple(
        k for k, (traits, _w) in OWN_POPULATION.items()
        if k not in BY_KEY or any(t not in BY_KEY for t in traits))


def unused_tags() -> tuple:
    """Tags no escape confers. A tag nothing confers cannot defeat anything, so it is dead
    vocabulary and is removed rather than left to look like coverage."""
    conferred = frozenset().union(*(e.confers for e in ESCAPES))
    return tuple(t for t in Tag if t not in conferred)


def census() -> dict:
    return {
        "escapes": len(ESCAPES),
        "by presence": {p.name: sum(e.presence is p for e in ESCAPES) for p in Presence},
        "by evidence": {g.name: sum(e.dog_evidence is g for e in ESCAPES) for g in DogEvidence},
        "by class": {t.name: sum(e.taxon is t for e in ESCAPES) for t in Taxon},
        "handled elsewhere": len(HANDLED_ELSEWHERE),
        "of which not yet built": len(unbuilt()),
    }
