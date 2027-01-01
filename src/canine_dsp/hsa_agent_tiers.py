"""Rule 13 ledger for the hemangiosarcoma program: agent tiers and class dispositions.

CLAUDE.md rule 13 requires two things this branch had never recorded in one place:

  1. every agent tiered as exists-today (licensed, off-label, or in dog trials) or to-build, with
     the program searched from exists-today agents first and any to-build dependency reported
     separately and as such;
  2. every modality class dispositioned, and excluded ONLY because its kill is contradicted, it is
     defeated by a named escape, or its toxicity cannot be afforded -- never because canine data
     are absent.

The rule exists because of failure 8: on the lymphoma branch the closing programs rested on a
CAR-T for dogs, a spinal-fluid CAR-T and a spinal pump, all to-build, while vaccines, engagers,
inhibitors and transplant were set aside for having no canine kill rate. This module is the audit
that shows whether the HSA program has the same defect. It does not: every component exists today.

Two classes were genuinely unexamined before this audit (T-cell engagers, marrow transplant) and
one was examined only as a toxicity note (radiation). They are dispositioned here for the first
time, on stated scientific reasons.

See docs/SPLEEN_DURABLE_RESPONSE.md section 6c.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

# -------------------------------------------------------------------------------------------------
# TIERS. Rule 13's own vocabulary.
# -------------------------------------------------------------------------------------------------

LICENSED = "exists today -- licensed or standard of care in this species"
OFF_LABEL = "exists today -- given to dogs off-label"
DOG_TRIALS = "exists today -- administered in a published canine trial"
NEAR_FUTURE = ("near-future -- clinical-stage evidence of the modality in humans or dogs, a stated "
               "path to the dog, and a derived or transferred dose/kill")
TO_BUILD = "theoretical -- no clinical evidence of the mechanism anywhere, or the construct does not exist"

EXISTS_TODAY = (LICENSED, OFF_LABEL, DOG_TRIALS)
# Rule 13 admits the first two groups for closure; a theoretical agent never counts. The user
# (2026-10-02): "I don't mean you can only use therapies that exist today, I meant to include near
# future ones that are scientifically sound. Just nothing that's pure theoretical." This program
# happens to use none of the near-future tier -- its mix is 13 / 0 / 0 -- so the allowance is
# recorded and unused rather than absent. Do not retreat to "only what exists today".
USABLE_FOR_CLOSURE = EXISTS_TODAY + (NEAR_FUTURE,)


@dataclass(frozen=True)
class Agent:
    name: str
    tier: str
    role_in_program: str
    existence_evidence: str


# -------------------------------------------------------------------------------------------------
# THE PROGRAM, AGENT BY AGENT.
# -------------------------------------------------------------------------------------------------

PROGRAM_AGENTS: tuple[Agent, ...] = (
    Agent("splenectomy", LICENSED,
          "removes the primary and with it the splenic rupture hazard (route 5 at the spleen)",
          "the standard of care in canine splenic hemangiosarcoma; every trial in this record "
          "enrols post-splenectomy dogs"),
    Agent("ERstrePs vaccine", DOG_TRIALS,
          "the load-bearing floor-holder: the only permanently present mechanism in the program",
          "Marconato et al. 2023, Cancers 15(17):4209, PMID 37686485 -- 28 vaccinated vs 32 "
          "control dogs with this disease, 35.7% vs 6.3% at the reported landmark"),
    Agent("doxorubicin", LICENSED,
          "finite-course log-remover; the comparator every canine HSA trial is measured against",
          "standard of care; disease-free interval 126 d (overall survival 133 d) in Lana et al. 2007, PMID 17708397"),
    Agent("eBAT", DOG_TRIALS,
          "stromal lever (uPAR+ myeloid depletion) and a finite-course log-remover",
          "Borgatti et al. 2017 -- 23 dogs with this exact disease in this exact setting, "
          "positive at a tolerated dose; and the informative negative SRCBST-2, Borgatti et al. "
          "2020, Vet Comp Oncol 18(4):664-674, PMID 32187827, 25 dogs, where repeat cycles at a "
          "reduced interval from doxorubicin gave greater toxicity and reduced efficacy"),
    Agent("losartan", OFF_LABEL,
          "blocks the CCL2-CCR2 axis that recruits the suppressive macrophages capping vaccine "
          "height",
          "an angiotensin receptor blocker dogs already take indefinitely; canine exposure "
          "settled by dose-escalation to a measured pharmacodynamic endpoint in 28 dogs"),
    Agent("caninized anti-PD-1 / anti-PD-L1", DOG_TRIALS,
          "disarms PD-L1+ M2 macrophages that measurably exclude T cells",
          "dosed in 51 dogs on a booster-like schedule; and a commercially available veterinary "
          "checkpoint inhibitor now exists (Chon, Greene & Stock 2026, JAVMA)"),
    Agent("trametinib (MEK)", OFF_LABEL,
          "one half of the parallel-pathway pair that clears the exposure criterion",
          "target engagement demonstrated in canine tumour tissue at the tolerated canine dose "
          "(~16 nM against an ~11 nM combination requirement)"),
    Agent("dual TORC1/2 inhibitor", DOG_TRIALS,
          "the other half of the pair; reduced to a one-year induction once the vaccine is raised",
          "sapanisertib was given to laboratory dogs alone and with trametinib (12 dogs in three equal cohorts, so about four received the pair; Front Vet Sci 9:1056408, PMID "
          "36590793), and tolerability data in healthy beagles run to 17 days -- the duration "
          "shortfall this analysis treats as the component's binding weakness, not its existence. "
          "RE-TIERED 2026-12-30 from off-label to published-canine-trial: sapanisertib is an "
          "investigational compound with no marketing approval in any species, so there is no "
          "label for it to be off. It is real and has been dosed in dogs; it is not a pharmacy "
          "item, and supply is a sourcing step the other off-label agents do not have"),
    Agent("lomustine", LICENSED,
          "CNS-penetrant finite-course log-remover for routes 8 and 12b in the brain",
          "Moore, Rassnick & Frimberger 2017, JAVMA 251(5):559-565, PMID 28828962 -- 30 dogs with "
          "stage II splenic hemangiosarcoma, splenectomy plus an anthracycline alternated with "
          "lomustine"),
    Agent("temozolomide", OFF_LABEL,
          "the second CNS-penetrant alkylator; covers lomustine's cross-species weakness",
          "given to dogs off-label; angiosarcoma-specific CNS response evidence is human "
          "(PMID 37811120, PMID 42125685) with a target rationale in angiosarcoma tissue "
          "(PARP1 46/47, SLFN11 80%, PMID 34085099)"),
    Agent("brain stereotactic radiosurgery", LICENSED,
          "treats an IMAGED intracranial deposit; deliberately not credited against occult seeding",
          "CyberKnife SRS was delivered to a dog with intracranial hemangiosarcoma on day 310 "
          "after resection (Biundo, Marino & Roynard 2026, Front Vet Sci 13:1778366, "
          "PMID 42038052) -- the indication is documented, the benefit is not"),
    Agent("craniotomy and resection of a solitary intracranial deposit", LICENSED,
          "the CNS analogue of splenectomy: removes a vascular mass before it bleeds",
          "Biundo, Marino & Roynard 2026, PMID 42038052 -- two dogs, ante-mortem MRI diagnosis, "
          "resection performed, histopathology confirmed hemangiosarcoma, 'surgical resection of "
          "this solitary mass is doable'"),
    Agent("meloxicam", LICENSED,
          "the COX-2 arm of the Treg lever, and the cheapest component in the program",
          "a licensed canine NSAID given to dogs indefinitely, so its duration criterion is met by "
          "ordinary veterinary practice rather than by a transfer"),
)


def to_build_dependencies() -> list[Agent]:
    """Rule 13: a program needing a theoretical agent is reported separately and as such."""
    return [a for a in PROGRAM_AGENTS if a.tier == TO_BUILD]


def near_future_agents() -> list[Agent]:
    """Rule 13 admits these for closure. Empty for this program, which is a fact worth reporting:
    the allowance exists and this program did not need it."""
    return [a for a in PROGRAM_AGENTS if a.tier == NEAR_FUTURE]


def tier_mix() -> dict[str, int]:
    """The three-way mix rule 13 asks a program to be reported with."""
    return {
        "exists_today": sum(1 for a in PROGRAM_AGENTS if a.tier in EXISTS_TODAY),
        "near_future": len(near_future_agents()),
        "theoretical": len(to_build_dependencies()),
    }


def program_is_built_from_existing_agents() -> bool:
    return not to_build_dependencies()


def tier_counts() -> dict[str, int]:
    counts: dict[str, int] = {}
    for a in PROGRAM_AGENTS:
        counts[a.tier] = counts.get(a.tier, 0) + 1
    return counts


# The distinction that must not be collapsed: no new molecule is required, but one combination
# effect is unmeasured. Those are different kinds of gap and failure 4 was committed by merging them.
NO_NEW_MOLECULE_BUT_ONE_UNMEASURED_COMBINATION = {
    "what_the_program_needs_that_no_single_agent_delivers": "a vaccine ~1.40x taller than the "
        "ERstrePs trial measured (0.030 -> 0.042/day).",
    "is_that_a_to_build_agent": "No. It is produced by adding exists-today levers to an "
        "exists-today vaccine: anti-PD-1, losartan, eBAT and recurrent immunisation, each of which "
        "is tiered above. No molecule has to be invented.",
    "what_it_is_instead": "a QUANTIFICATION gap -- nobody has measured what those levers add to "
        "vaccine height in combination. The required transfer fractions are 7.3-22.3% (losartan), "
        "17.8-23.4% (eBAT) and 22.6-45.2% (anti-PD-L1); see hsa_route_effect_sizes.",
    "why_the_distinction_matters": "failure 4 in CLAUDE.md was overstating closure by merging "
        "'the model contains an agent that covers it' with 'real data supports this'. A missing "
        "molecule would be a coverage gap and fatal to a program built from existing agents. An "
        "unmeasured combination is a quantification gap, and it is the one this program carries.",
}


# -------------------------------------------------------------------------------------------------
# THE CLASS LEDGER. Rule 9 fixes the candidate universe; rule 13 fixes the admissible reasons.
# -------------------------------------------------------------------------------------------------

IN_PROGRAM = "IN THE PROGRAM"
EXCLUDED = "EXCLUDED on a stated scientific reason"
NOT_YET_ASSESSED = "NOT YET ASSESSED -- named path to assessment recorded"

# The only three reasons rule 13 admits for excluding a class.
KILL_CONTRADICTED = "its kill is contradicted"
DEFEATED_BY_ESCAPE = "it is defeated by a named escape"
TOXICITY_UNAFFORDABLE = "its toxicity cannot be afforded"
ADMISSIBLE_REASONS = (KILL_CONTRADICTED, DEFEATED_BY_ESCAPE, TOXICITY_UNAFFORDABLE)

# The reason rule 13 forbids. Present so the compliance test can assert it is never used.
FORBIDDEN_REASON = "canine data are absent"


@dataclass(frozen=True)
class ClassDisposition:
    modality_class: str
    status: str
    tier_of_the_best_available_agent: str
    reason: str
    reason_kind: str
    the_evidence: str


CLASS_LEDGER: tuple[ClassDisposition, ...] = (
    ClassDisposition(
        "cytotoxics", IN_PROGRAM, LICENSED,
        "three are carried: doxorubicin systemically, lomustine and temozolomide for the CNS",
        "", "Lana 2007 PMID 17708397; Moore 2017 PMID 28828962"),
    ClassDisposition(
        "targeted small molecules / inhibitors", IN_PROGRAM, OFF_LABEL,
        "trametinib plus a dual TORC1/2 inhibitor clear the exposure criterion; losartan carries "
        "the stromal arm",
        "", "canine target engagement for trametinib; 28-dog dose escalation for losartan. "
            "Toceranib MAINTENANCE was separately tried in this disease and failed -- that is a "
            "contradicted kill for one agent on one schedule, not an excluded class"),
    ClassDisposition(
        "antibodies (checkpoint)", IN_PROGRAM, DOG_TRIALS,
        "caninized anti-PD-1/PD-L1 is one of four independent ways to raise vaccine height",
        "", "51 dogs on a booster-like schedule; a veterinary checkpoint inhibitor is now "
            "commercially available"),
    ClassDisposition(
        "antibody-drug conjugates", EXCLUDED, TO_BUILD,
        "the ADC bystander effect INCREASES with the antigen-positive fraction and dissipates as "
        "that fraction falls, so it is weakest exactly where route 8 needs it -- against rare "
        "antigen-null cells. The mechanism runs backwards for this geometry",
        KILL_CONTRADICTED,
        "the bystander literature's own finding, recorded in "
        "hsa_route8_alternatives.BYSTANDER_KILLING_FAILS_FOR_A_REASON_WORTH_RECORDING"),
    ClassDisposition(
        "bispecifics -- angiotoxin", IN_PROGRAM, DOG_TRIALS,
        "eBAT is in the program. It survives route 8 because it is not antigen-directed: it "
        "targets uPAR and EGFR on host stroma as well as tumour",
        "", "Borgatti 2017 (23 dogs, positive) and PMID 32187827 (25 dogs, negative on repeat "
            "dosing)"),
    ClassDisposition(
        "bispecifics -- T-cell engagers", EXCLUDED, TO_BUILD,
        "an engager is antigen-directed, so it is void against the antigen-null fraction that "
        "route 8 names, and against the antigen-positive fraction it duplicates the vaccine's "
        "T-cell arm, which is already present permanently. It adds nothing against the escape "
        "that decides the question",
        DEFEATED_BY_ESCAPE,
        "NO canine T-cell-engager trial exists -- a PubMed search for one returns only a human "
        "cardio-oncology review (PMID 33934609). That absence is recorded and is explicitly NOT "
        "the reason for exclusion; the reason is the antigen dependence"),
    ClassDisposition(
        "cell therapy -- NK", EXCLUDED, DOG_TRIALS,
        "NK augmentation was administered to dogs and the outcome was WORSE, with a measured "
        "mechanism for why",
        KILL_CONTRADICTED,
        "hsa_route8_alternatives.AUGMENTING_NK_WAS_TRIED_IN_DOGS_AND_MADE_THINGS_WORSE and "
        "WHY_IT_FAILED_IS_MEASURED_AND_IT_MATTERS -- a contradicted kill in the right species"),
    ClassDisposition(
        "cell therapy -- CAR-T", EXCLUDED, TO_BUILD,
        "a single-antigen receptor is void against the antigen-null fraction, the same defect as "
        "the engager. The canine platform exists but an HSA-directed construct does not, so "
        "relying on it would repeat failure 8 exactly: building the answer on an agent to build",
        DEFEATED_BY_ESCAPE,
        "the canine platform is real -- Panjwani et al. 2016, Mol Ther 24(9):1602-14, "
        "PMID 27401141: autologous CD20 CAR T cells given to a dog with relapsed B-cell lymphoma, "
        "well tolerated, 'modest, but transient' antitumour activity, the authors concluding "
        "stable expression is needed for durable remission. Platform exists today; an HSA "
        "construct is to-build"),
    ClassDisposition(
        "stem-cell and marrow transplant", EXCLUDED, DOG_TRIALS,
        "transplant acts only on the log-removal term, and section 3h established that log "
        "removal alone cannot close route 8 -- only a permanently present negative-growth floor "
        "can. It is the most toxic possible finite-course log-remover added to a stack that "
        "already has three, in a dog with minimal residual disease rather than refractory bulk; "
        "and its dose-intensification rationale is void here because the binding toxicities are "
        "cardiac, hepatic and renal, not marrow",
        TOXICITY_UNAFFORDABLE,
        "the class exists in dogs and is not hypothetical -- nonmyeloablative DLA-identical "
        "marrow allografts give stable mixed chimerism in dogs (Zaucha et al. 2001, Biol Blood "
        "Marrow Transplant 7(1):14-24, PMID 11215693). So the exclusion is NOT for absent canine "
        "data: it is the wrong shape for the escape and the wrong toxicity for the setting. "
        "SUPERSEDED 2026-12-31: both stated reasons belonged to the holding bar and to a "
        "toxicity ranking that has since changed. Scored properly in hsa_marrow_graft, where it "
        "fails on computed depth against computed mortality, not on shape"),
    ClassDisposition(
        "vaccines and active immunotherapy", IN_PROGRAM, DOG_TRIALS,
        "ERstrePs is the load-bearing component and the only permanent mechanism",
        "", "PMID 37686485. eVim is excluded as the PLATFORM CHOICE, not as a class, because it "
            "lacks the T-cell arm route 9 requires"),
    ClassDisposition(
        "radiation -- EXTERNAL BEAM to the body", EXCLUDED, LICENSED,
        "the modality is a field-limited log-remover, which is the term the stack is already "
        "strongest in. Route 7 is disseminated micrometastatic disease, which no radiation field "
        "can cover. The exclusion rests on that geometry ALONE -- a canine dataset now exists. "
        "SCOPE NARROWED 2026-11-01: this entry covers BEAM radiation only and must never be read "
        "as a disposition of radiation as a field, because the geometry argument is an argument "
        "about beams and does not apply to a systemically injected radionuclide -- see the "
        "separate systemic-radionuclide entry",
        DEFEATED_BY_ESCAPE,
        "CORRECTED 2026-10-31. This entry previously read 'no transferable canine dataset exists "
        "for this disease' and 'a PubMed search for canine hemangiosarcoma radiotherapy outcome "
        "returns only the eBAT trial'. BOTH CLAUSES WERE FALSIFIED by Rebelo et al. 2026, Front "
        "Vet Sci 13:1925779, PMID 42903052, doi 10.3389/fvets.2026.1925779: 53 dogs with "
        "subcutaneous or intramuscular hemangiosarcoma given hypofractionated radiotherapy "
        "(24 Gy/3 fx or 30 Gy/5 fx), 89% also receiving chemotherapy; objective response 93% in "
        "30 evaluable dogs, overall median survival 306 days, and in the subgroup operated BEFORE "
        "radiotherapy a median survival of 2,059 days against 287 days without surgery "
        "(p = 0.007). That 2,059-day figure is the longest median survival for any radiotherapy "
        "cohort in this literature and it is NOT credited here, for two reasons stated under rule "
        "10: the disease is SUBCUTANEOUS/INTRAMUSCULAR, not primary splenic, so it is indirect "
        "evidence for this case; and the benefit is LOCAL CONTROL of a treatable field, which is "
        "precisely what route 7 does not offer. The earlier canine negative also still stands "
        "(Gagnon et al. 2020, JAVMA 256(1):102-110, PMID 31841095, whose curative-intent SBRT "
        "series explicitly excluded hemangiosarcoma from enrolment). So the class stays EXCLUDED, "
        "but on the escape and not on an absence -- which is what rule 13 requires"),
    ClassDisposition(
        "radiation -- boron neutron capture therapy (BNCT)", EXCLUDED, NEAR_FUTURE,
        "the same field geometry that excludes external-beam radiation, and worse: the dog must be "
        "positioned at an epithermal neutron source. Canine hemangiosarcoma kill data now exist, "
        "so this exclusion is NOT for absent canine data",
        DEFEATED_BY_ESCAPE,
        "Iwasaki et al. 2026, Front Vet Sci 13:1763965, PMID 42205798, doi "
        "10.3389/fvets.2026.1763965: three canine hemangiosarcoma lines (JuB2, Ud6, Re21) take up "
        "boronophenylalanine by LAT1 transport (abolished by the LAT1 inhibitor BCH), and "
        "clonogenic survival after neutron irradiation gives compound biological effectiveness of "
        "2.60, 2.31 and 1.25 -- a measured, canine, disease-matched radiobiological kill. The "
        "modality is clinical-stage in humans, which under rule 13 makes the tier NEAR-FUTURE "
        "rather than theoretical. It is excluded anyway because BNCT irradiates one positioned "
        "field, and routes 7, 8 and 12b are occult disseminated seeding with no field to aim at"),
    ClassDisposition(
        "radiation -- SYSTEMIC radionuclide therapy (radiopharmaceutical, radioimmunotherapy, "
        "radiotheranostic)", NOT_YET_ASSESSED, DOG_TRIALS,
        "never assessed. The ledger carried three radiation entries and all three were BEAMS, so "
        "the field-geometry argument was silently generalised to a delivery mode it does not "
        "describe: an injected radionuclide circulates and is NOT geometry-limited, which is "
        "precisely the ground the beam entry was excluded on. This class therefore cannot inherit "
        "that exclusion and is opened as unassessed",
        "",
        "the named path to assessment, and why it is a path rather than a closure. "
        "(1) THE MODALITY IS DELIVERABLE IN DOGS TODAY: Selting et al. 2023, Vet Radiol Ultrasound "
        "64(5):982-991, PMID 37431065, doi 10.1111/vru.13274 -- CycloSam (Sm-153-DOTMP) "
        "dose-escalated in 20 dogs with spontaneous appendicular osteosarcoma, recommended canine "
        "dose 1.75 mCi/kg, dose-limiting neutropenia and thrombocytopenia at 2 mCi/kg, no "
        "dose-limiting non-haematologic toxicity, and SAFELY COMBINED with carboplatin. So a "
        "canine dose and a canine toxicity profile for systemic radionuclide therapy both exist. "
        "(2) THE PROGRAM'S OWN TARGET ALREADY HAS RADIOLIGANDS: uPAR is what eBAT binds. "
        "[64Cu]DOTA-AE105 is in human Phase 2; a cyclic-peptide uPA radiotheranostic suppressed "
        "tumour growth and prolonged survival in mice after a SINGLE dose (Wang et al. 2025, "
        "Chemistry 31(28):e202500479, PMID 40100321); and Lu-177-labelled uPAR peptides with an "
        "albumin binder reach 6.0-16% IA/g in xenograft, 7-18x DOTA-AE105, with uPAR Kd 31-42 nM "
        "(Vaccarin et al. 2025, Eur J Nucl Med Mol Imaging 53(4):2502-2517, PMID 41143984). "
        "(3) IT WOULD ACT ON THE HARDEST ROUTE: a radionuclide kills by DNA damage, so it is "
        "antigen-independent, pathway-independent and NOT growth-dependent -- the profile route 8 "
        "(antigen-null AND drug-resistant) and route 13 (dormancy) need. "
        "WHY IT IS NOT CREDITED YET, and none of these is 'canine data are absent': "
        "(a) ISOTOPE-CLASS MISMATCH, which is a physics argument, not a data gap. Beta emitters "
        "like Sm-153 and Lu-177 have mm-range crossfire and are 'more appropriate for solid "
        "tumours and large tumour burdens (> 0.5 cm)', whereas alpha and Auger emitters are more "
        "efficient at killing SINGLE cells and are the class suggested for micrometastases and "
        "minimal residual disease (Karagiannis 2007, Hell J Nucl Med 10(2):82-8, PMID 17684582). "
        "This case IS minimal residual disease, so the right isotope class is alpha/Auger -- and "
        "that is the class with the least canine support, so the canine dose above does not "
        "transfer to it. (b) No dosimetry exists for hemangiosarcoma micrometastatic deposits, so "
        "no log-kill can be derived without inventing one. (c) MARROW-LIMITED, therefore FINITE: "
        "it can only ever be a clearing agent alongside doxorubicin and eBAT, never the permanent "
        "floor, so it does not substitute for the vaccine. To close it: an alpha-emitter "
        "uPAR-ligand dosimetry estimate for a micrometastatic deposit, graded TRANSFERRED, tested "
        "against the same exposure and duration criteria as every other lever"),
    ClassDisposition(
        "radiation -- brain, to an imaged deposit", IN_PROGRAM, LICENSED,
        "credited only against an imaged intracranial deposit, and deliberately NOT credited "
        "against routes 8 and 12b, which describe occult seeding a beam cannot be aimed at",
        "", "SRS was delivered to a dog with intracranial hemangiosarcoma (PMID 42038052)"),
    ClassDisposition(
        "surgery", IN_PROGRAM, LICENSED,
        "splenectomy for the primary; craniotomy and resection for a solitary imaged "
        "intracranial deposit",
        "", "standard of care, and PMID 42038052 for the intracranial case"),
    ClassDisposition(
        "sanctuary-site delivery", IN_PROGRAM, LICENSED,
        "solved pharmacologically by two lipophilic alkylators, so no intrathecal catheter or "
        "pump is required -- which is what keeps this program free of to-build hardware",
        "", "lomustine and temozolomide, tiered above"),
    ClassDisposition(
        "oncolytic virus", NOT_YET_ASSESSED, TO_BUILD,
        "the only canine hemangiosarcoma datum is a single case in a DIFFERENT primary site "
        "(bone), which cannot yield a gradable kill rate. Under rule 11 a number with no basis "
        "stays ASSUMED and does not count as closure -- so this class is unassessed, NOT excluded",
        "",
        "the named path to assessment: human angiosarcoma intratumoural oncolytic data would give "
        "a transfer of the same kind already accepted for temozolomide (same tumour type, "
        "different species). Until that transfer is written the class stays unassessed. Recorded "
        "in hsa_route8_alternatives.ONCOLYTIC_VIRUS_IS_AN_ANECDOTE_NOT_EVIDENCE"),
    ClassDisposition(
        "cytokine agents", NOT_YET_ASSESSED, OFF_LABEL,
        "never assessed on their own. The one canine datum adjacent to them is the NK "
        "augmentation trial that made outcomes worse, which does not settle the class",
        "",
        "the named path: an IL-15 or IL-2 exposure-response transfer would have to clear the same "
        "two criteria every other lever here clears -- achievable exposure above effect "
        "concentration, and documented tolerability across the horizon"),
    ClassDisposition(
        "innate immune activators -- macrophage activation (L-MTP-PE / mifamurtide)",
        NOT_YET_ASSESSED, DOG_TRIALS,
        "absent from the ledger until 2026-12-30, although it is the one class with a randomised, "
        "placebo-controlled, POSITIVE trial in this exact disease and setting. Found by the "
        "independent coverage verification, not by any sweep. It is not folded into the program "
        "because its mechanism runs against two components already in it: L-MTP-PE works by "
        "ACTIVATING monocytes and macrophages to a tumoricidal state, while losartan blocks the "
        "CCL2-CCR2 recruitment of monocytes and eBAT depletes uPAR+ myeloid cells. Whether they "
        "add, overlap or cancel is unexamined, so the class is unassessed rather than credited",
        "",
        "the named path to assessment. EXISTENCE: Vail et al. 1995, Clin Cancer Res 1(10):1165-70, "
        "PMID 9815908 -- 32 dogs with splenic hemangiosarcoma and no gross metastasis, "
        "splenectomy, stratified by stage, randomised to doxorubicin/cyclophosphamide plus "
        "L-MTP-PE or placebo liposomes; disease-free survival P = 0.037 and overall survival "
        "P = 0.029 in favour of L-MTP-PE, with raised serum TNF-alpha and IL-6. Progress review: "
        "MacEwen et al. 1994, PMID 7704483, doi 10.3109/10611869408996814. WHY IT MATTERS HERE: "
        "the kill is antigen-independent and not pathway-directed, which is the profile route 8 "
        "needs and currently gets only from finite-course cytotoxics. WHAT THE ASSESSMENT NEEDS: "
        "(1) a kill-rate calibration from the trial's survival curves on the same method used for "
        "the two vaccines; (2) a written direction for the interaction with CCR2 blockade and "
        "uPAR+ myeloid depletion, since the agent needs the very cells those two remove; "
        "(3) sourcing -- mifamurtide is licensed for human osteosarcoma in Europe, not for dogs"),
)


def classes_excluded_for_absent_canine_data() -> list[ClassDisposition]:
    """Rule 13 compliance. MUST return an empty list."""
    return [c for c in CLASS_LEDGER
            if c.status == EXCLUDED and FORBIDDEN_REASON in c.reason.lower()]


def exclusions_with_inadmissible_reasons() -> list[ClassDisposition]:
    """Rule 13 compliance. Every exclusion must cite one of the three admissible reasons."""
    return [c for c in CLASS_LEDGER
            if c.status == EXCLUDED and c.reason_kind not in ADMISSIBLE_REASONS]


# -------------------------------------------------------------------------------------------------
# ASSESSED SINCE THIS LEDGER WAS WRITTEN.
#
# Found 2027-01-01 by a sweep for GUARDS THAT DEFEND A GAP, relayed from the histiocyte line: the
# suite asserted that four classes were unassessed and a second guard asserted that the verdict
# prose said "two". Both were defending an ABSENCE, and the absence was already stale -- three of
# the four had been worked on this branch, one of them by the module that says in so many words
# that the ledger entry was OVERTURNED. The two guards also disagreed with each other about the
# size of the gap, which is what a hard-coded count buys.
#
# So the status is no longer a literal anybody has to remember to change. A class named here drops
# out of unassessed_classes() automatically, and a test fails if a name here is not in the ledger.
# -------------------------------------------------------------------------------------------------
ASSESSED_SINCE: dict[str, str] = {
    "radiation -- SYSTEMIC radionuclide therapy (radiopharmaceutical, radioimmunotherapy, "
    "radiotheranostic)":
        "hsa_reapproach.alpha_radioligand, derived as a DOSE with the dose swept 3-12 Gy and no "
        "rate entering any catalogue: median 2.8 logs over 4 cycles. That module's own record says "
        "the ledger's 'NOT DERIVABLE, no dosimetry' was OVERTURNED.",
    "oncolytic virus":
        "hsa_horizon.oncolytic_virus_bound, bounded from the canine osteosarcoma trial as a "
        "CEILING on the fraction moved to long-term survival (median 0.123, upper 0.377) against "
        "the 0.9 the corner needs: FAILS on evidence, not for want of canine data.",
    "cytokine agents":
        "hsa_proofs.p28_cytokine_class, derived 2027-01-01. A cytokine has no kill term; it "
        "multiplies effectors, so where it cannot be delivered into the compartment it INHERITS the "
        "arrival bound of P20/P24 and is ZERO at the brain row with a reason. At the lung it has a "
        "local route with a MEASURED coverage of about 1, and is a PARTNER on a free organ axis "
        "(airway, not marrow, not brain). Closer nowhere: its depth evidence is a radiographic "
        "response in another tumour from an abstract, and its own source measures the effector "
        "activity decaying by day 30.",
    "innate immune activators -- macrophage activation (L-MTP-PE / mifamurtide)":
        "it is the programme's own macrophage activator and carries the corner; its course length "
        "is the single divisor every verdict moves with, swept in hsa_horizon and hsa_reapproach.",
}


def unassessed_classes() -> list[ClassDisposition]:
    """Classes with no assessment ANYWHERE on this branch, computed rather than stored."""
    return [c for c in CLASS_LEDGER
            if c.status == NOT_YET_ASSESSED and c.modality_class not in ASSESSED_SINCE]


def assessed_since_the_ledger() -> dict[str, str]:
    """Named in the ledger as unassessed, and since worked on THIS branch. Raises on a stray name."""
    known = {c.modality_class for c in CLASS_LEDGER}
    for name in ASSESSED_SINCE:
        if name not in known:
            raise KeyError("not a class in the ledger: %r" % name)
    return dict(ASSESSED_SINCE)


def classes_in_program() -> list[ClassDisposition]:
    return [c for c in CLASS_LEDGER if c.status == IN_PROGRAM]


# -------------------------------------------------------------------------------------------------
# THE FINDING THIS AUDIT TURNED UP: canine intracranial hemangiosarcoma is now documented.
# -------------------------------------------------------------------------------------------------

INTRACRANIAL_HSA_IS_NOW_DOCUMENTED_IN_DOGS = {
    "citation": "Biundo N, Marino DJ, Roynard P. 2026. Surgical treatment and outcome of "
                "intracranial hemangiosarcoma in two dogs: case series. Front Vet Sci "
                "13:1778366. PMID 42038052, doi 10.3389/fvets.2026.1778366",
    "why_it_matters_here": "the conjunction's one remaining open cell is route 5 in its CNS form: "
                           "haemorrhage from a vascular brain deposit, with no treating component. "
                           "This is the first canine series of ante-mortem diagnosed, surgically "
                           "treated intracranial hemangiosarcoma -- the same species, the same "
                           "tumour, the same compartment.",
    "what_it_establishes": (
        "MRI gave an ante-mortem diagnosis of an intracranial mass in both dogs",
        "resection was performed and histopathology confirmed hemangiosarcoma in both",
        "the authors' conclusion: 'surgical resection of this solitary mass is doable and may be "
        "associated with good quality of life in the short to intermediate term'",
        "stereotactic radiosurgery (CyberKnife) was deliverable to a canine intracranial "
        "hemangiosarcoma -- one dog received it on day 310 after MRI-confirmed regrowth on day 280",
    ),
    "what_it_does_not_establish": (
        "no survival benefit: the dogs were euthanased at 87 and 314 days post-operatively",
        "no reduction in haemorrhage risk is measured -- neither death was attributed to "
        "haemorrhage, but n=2 and neither had a necropsy",
        "primary intracranial status was suspected, not confirmed, for want of necropsy",
        "both were SOLITARY imaged masses. Resection cannot treat a deposit imaging has not "
        "found, which is the same objection that keeps brain radiotherapy uncredited against "
        "routes 8 and 12b",
    ),
    "the_grading_it_supports": "route 5 at the CNS moves OPEN -> PARTIALLY CLOSED. The mechanism "
                               "that closes route 5 at the spleen is 'image the vascular mass and "
                               "remove it before it bleeds', and that mechanism is now documented "
                               "in the canine brain. It closes for a solitary IMAGED deposit and "
                               "stays open for occult or multifocal ones.",
    "the_new_condition_it_exposes": "the project assumes early detection, but the surveillance it "
                                    "assumes is abdominal and thoracic. For the detection "
                                    "assumption to reach the CNS at all, surveillance imaging has "
                                    "to include the brain. No canine HSA surveillance protocol in "
                                    "this record does. That is a NEW open condition, and it is the "
                                    "honest cost of the regrade.",
}


# -------------------------------------------------------------------------------------------------
# RULE 14. Before calling a quantity unmeasured, name its measurable proxy and search for THAT.
#
# The quantity this ledger called unmeasured was "how much alkylator reaches the antigen-null cells
# behind the blood-brain barrier". The proxy is a drug concentration measured in brain interstitium
# BEHIND AN INTACT BARRIER -- which for a microdialysis study means a catheter in peritumoral brain
# rather than in the enhancing core, where the barrier is already broken. Searching the concept
# ("CNS reach") found nothing gradable. Searching the proxy found a human trial.
# -------------------------------------------------------------------------------------------------

TEMOZOLOMIDE_MW_G_PER_MOL = 194.15

# Portnow et al. 2009, intracerebral microdialysis, catheter in PERITUMORAL brain tissue, single
# oral 150 mg/m2, 7 of 9 patients yielding paired dialysate and plasma.
TMZ_BRAIN_PEAK_UG_PER_ML = 0.6
TMZ_BRAIN_PEAK_SD_UG_PER_ML = 0.3
TMZ_BRAIN_AUC_UG_H_PER_ML = 2.7
TMZ_PLASMA_AUC_UG_H_PER_ML = 17.1
TMZ_BRAIN_TMAX_HOURS = 2.0
# The paper reports 17.8% as the mean of the per-patient brain:plasma AUC ratios. Dividing the two
# reported MEAN AUCs gives 15.8%. Both are kept: a mean of ratios is not the ratio of means, and
# quoting one while computing the other would be an inconsistency hiding in a rounding.
TMZ_REPORTED_MEAN_OF_RATIOS = 0.178


def ug_per_ml_to_micromolar(ug_per_ml: float,
                            mw_g_per_mol: float = TEMOZOLOMIDE_MW_G_PER_MOL) -> float:
    """1 ug/mL = 1 mg/L; divide by g/mol to get mmol/L, then x1000 for umol/L."""
    return float(ug_per_ml / mw_g_per_mol * 1000.0)


def tmz_brain_interstitium_exposure() -> dict:
    """The measured half of the exposure criterion, in the compartment at issue."""
    peak = TMZ_BRAIN_PEAK_UG_PER_ML
    lo = peak - TMZ_BRAIN_PEAK_SD_UG_PER_ML
    hi = peak + TMZ_BRAIN_PEAK_SD_UG_PER_ML
    return {
        "peak_uM": ug_per_ml_to_micromolar(peak),
        "peak_uM_range_1sd": (ug_per_ml_to_micromolar(lo), ug_per_ml_to_micromolar(hi)),
        "brain_AUC_uM_h": ug_per_ml_to_micromolar(TMZ_BRAIN_AUC_UG_H_PER_ML),
        "ratio_of_mean_AUCs": TMZ_BRAIN_AUC_UG_H_PER_ML / TMZ_PLASMA_AUC_UG_H_PER_ML,
        "reported_mean_of_per_patient_ratios": TMZ_REPORTED_MEAN_OF_RATIOS,
        "tmax_hours": TMZ_BRAIN_TMAX_HOURS,
    }


RULE_14_PROXY_SEARCH = {
    "the_quantity_called_unmeasured": "how much alkylator reaches antigen-null hemangiosarcoma "
                                      "cells seeded behind the blood-brain barrier -- recorded in "
                                      "the conjunction as 'reach TRANSFERRED, logs UNMEASURED'.",
    "the_proxy_written_down_first": "a drug concentration measured in brain interstitium behind an "
                                    "INTACT barrier. Operationally that is intracerebral "
                                    "microdialysis with the catheter in PERITUMORAL brain, not in "
                                    "the enhancing core where the barrier is already broken, and "
                                    "not a rodent brain:plasma ratio.",
    "what_the_proxy_search_found_for_temozolomide": {
        "citation": "Portnow J, Badie B, Chen M, Liu A, Blanchard S, Synold TW. 2009. The "
                    "neuropharmacokinetics of temozolomide in patients with resectable brain "
                    "tumors. Clin Cancer Res 15(22):7092-8. PMID 19861433, "
                    "doi 10.1158/1078-0432.CCR-09-1349",
        "design": "intracerebral microdialysis catheter placed in PERITUMORAL brain tissue at "
                  "debulking, CT-confirmed position, single oral temozolomide 150 mg/m2 on "
                  "postoperative day 1, serial paired plasma and dialysate over 24 h by tandem "
                  "mass spectrometry. 9 enrolled, 7 yielding paired samples.",
        "the_numbers": "brain interstitial AUC 2.7 vs plasma 17.1 ug/mL*h; mean peak brain "
                       "concentration 0.6 +/- 0.3 ug/mL; brain Tmax 2.0 +/- 0.8 h. The paper's "
                       "headline brain:plasma AUC ratio is 17.8%, which is the mean of the "
                       "per-patient ratios; dividing the two mean AUCs gives 15.8%. Both are "
                       "carried, because a mean of ratios is not the ratio of means.",
        "why_it_is_the_right_compartment": "the catheter is in brain parenchyma adjacent to the "
                                           "tumour, which is what 'behind an intact barrier' means "
                                           "operationally. The authors also note the values agree "
                                           "with preclinical microdialysis and with clinical CSF "
                                           "studies, so three independent routes to the same "
                                           "compartment concur.",
        "grade": "MEASURED, in humans. The transfer to the dog is the species step and nothing "
                 "more -- it is not an inference INTO the compartment.",
    },
    "what_this_settles_and_what_it_does_not": "it settles the EXPOSURE half of the criterion: the "
        "achievable concentration in the compartment at issue is ~3.1 uM at peak (1.5-4.6 uM at "
        "+/-1 SD) with 16-18% of plasma AUC, and that number is measured rather than inferred. It "
        "does NOT complete the criterion, because the matching EFFECT concentration for "
        "angiosarcoma is not published: a search for a temozolomide concentration-response in "
        "angiosarcoma cell lines returns nothing, including in the paper that reports "
        "olaparib + temozolomide synergy in those lines (PMID 34085099).",
    "and_an_in_vitro_comparison_would_be_the_wrong_test_anyway": "temozolomide's in-vitro IC50s "
        "are high and strongly schedule-dependent, because a short assay cannot reproduce a "
        "multi-day alkylation schedule and the response is MGMT- and mismatch-repair-dependent. So "
        "the stronger evidence for this agent stays what it already was: documented CNS responses "
        "in angiosarcoma, in the right tumour type and the right compartment (PMID 37811120, "
        "PMID 42125685). The exposure figure is now a floor under that, not a replacement for it.",
    "where_the_proxy_search_FAILED": "lomustine. A search for a measured brain-tissue or CSF "
        "lomustine concentration returns nothing in PubMed. Its CNS credit therefore still rests "
        "on clinical use in canine intracranial disease plus the same-species, same-disease "
        "deliverability trial (PMID 28828962) -- reach, not exposure. Rule 14 is a method, not a "
        "guarantee, and reporting the half that failed is the point of running it.",
    "the_net_effect_on_the_ledger": "temozolomide moves from 'reach only' to 'reach plus a MEASURED "
        "right-compartment exposure, effect concentration still unpublished'. Lomustine does not "
        "move. The CNS closure for routes 8 and 12b is unchanged in status and better anchored on "
        "one of its two agents.",
}


# -------------------------------------------------------------------------------------------------
# VERDICT.
# -------------------------------------------------------------------------------------------------

VERDICT = {
    "headline": "The hemangiosarcoma program is built entirely from agents that exist today. "
                "Thirteen components, zero to-build: six licensed or standard of care, three "
                "off-label in dogs, and four administered in published canine trials. No molecule "
                "has to be invented, no construct engineered and no hardware implanted.",
    "the_contrast_that_prompted_the_audit": "this is the opposite of failure 8. The lymphoma "
                                            "closing programs rested on a CAR-T for dogs, a "
                                            "spinal-fluid CAR-T and a spinal pump -- all to-build "
                                            "-- while real classes were set aside for lacking "
                                            "canine kill rates. Rule 13 was written from that, and "
                                            "the HSA program passes it.",
    "what_the_program_does_carry": "one unmeasured combination effect, not a missing agent: the "
                                   "~1.40x vaccine height is assembled from existing levers whose "
                                   "joint contribution nobody has measured. A quantification gap, "
                                   "graded as one.",
    "classes_excluded_and_why": "six, each on an admissible reason. ADCs and NK augmentation on a "
                                "CONTRADICTED KILL (the ADC bystander mechanism runs backwards at "
                                "low antigen-positive fraction; NK augmentation made canine "
                                "outcomes worse). T-cell engagers, CAR-T and body radiation on a "
                                "NAMED ESCAPE (antigen dependence for the first two, "
                                "micrometastatic dissemination for the third). Marrow transplant "
                                "on UNAFFORDABLE TOXICITY plus wrong shape -- it is a "
                                "finite-course log-remover, and route 8 needs a permanent floor.",
    "classes_left_unassessed_and_named_as_such":
        "NONE as of 2027-01-01: the last class, cytokine agents, was derived that day. The "
        "prose used to read two and the suite "
        "asserted four; both were hard-coded, they disagreed with each other, and three of "
        "the four had since been worked on this branch (see ASSESSED_SINCE). The count is "
        "now computed by unassessed_classes(). It is not excluded; it has "
        "a named transfer that would make it assessable. Saying unassessed rather than "
        "closed is rule 9, and saying it rather than excluded for want of canine data is "
        "rule 13.",
    "the_net_change_to_the_conjunction": "one cell improves and one condition appears. Route 5 at "
                                         "the CNS moves OPEN -> PARTIALLY CLOSED on a same-species "
                                         "same-compartment feasibility series (PMID 42038052), and "
                                         "that regrade exposes a new open condition: surveillance "
                                         "imaging has to include the brain, which no protocol in "
                                         "this record does. The ledger did not simply get better.",
}
