"""Every place this disease occupies, one row each, with exactly one mark per row.

WHY THE ENUMERATION COMES FIRST

An absent site is not open, it is invisible, and an invisible site reads as closed. Every other
number on the line is read against this list, so a row that bundles two organs hides half of
itself, and a mark that bundles two verdicts ("not applicable" standing in for "a different
disease") hides a claim. The marks here are therefore partitioned by code: `check_partition()`
raises unless every row carries exactly one, and the suite runs it.

A MARK IS NOT A VERDICT. A mark says how a row will be scored; whether it closes is computed in
stage 2 from the catalogue and the growth bar. `verdict()` raises for any row whose verdict has
not been computed, so an unscored row cannot be reported as closed.

Marks:

    COMPUTED            its own compartment, with its own access figure per agent
    INSIDE_SYSTEMIC     scored inside the systemic compartment: perfused, no barrier of its own
    CLOSES_LOCALLY      outside the systemic compartment; closes on its own local evidence
    NOT_APPLICABLE      the compartment does not exist in this patient
    OUT_OF_SCOPE        the compartment exists, but this presentation is a different disease
    NOT_YET_ASSESSED    enumerated, and no scoring assignment is yet justified. Not closed, not
                        open: unassessed. The line may not claim closure while one of these stands

Weakest assignments are named on the row rather than argued away. Where the evidence that the
disease occupies a site at all is indirect, `occupancy` says so, because scoring a site the
disease may not occupy flatters nothing but claiming it closes would.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

from .blood_ledger import LEDGER
from .core.blood_regimen import Compartment, Stratum

COMPUTED = "computed as its own compartment"
INSIDE_SYSTEMIC = "scored inside the systemic compartment"
CLOSES_LOCALLY = "outside the systemic compartment; closes on its own local evidence"
NOT_APPLICABLE = "the compartment does not exist in this patient"
OUT_OF_SCOPE = "the compartment exists, but this presentation is a different disease"
NOT_YET_ASSESSED = "enumerated; no scoring assignment justified yet"

MARKS = (COMPUTED, INSIDE_SYSTEMIC, CLOSES_LOCALLY, NOT_APPLICABLE, OUT_OF_SCOPE, NOT_YET_ASSESSED)

DIRECT = "canine, this disease"
DIRECT_SELECTED = "canine, this disease, in a series selected for this presentation"
INDIRECT_DISEASE = "canine, another haematopoietic disease"
INDIRECT_SPECIES = "people with this disease"
NOT_SHOWN = "not shown in dogs with this disease"


@dataclass(frozen=True)
class Site:
    key: str
    name: str
    mark: str
    compartment: Optional[Compartment]
    occupancy: str
    evidence: str
    why_this_mark: str
    prevalence_keys: tuple = ()
    sources: tuple = ()
    weakest: str = ""
    strata: frozenset = frozenset(Stratum)

    def __post_init__(self) -> None:
        if self.mark not in MARKS:
            raise AssertionError(f"site {self.key!r}: unknown mark {self.mark!r}")
        if (self.compartment is None) != (self.mark in (NOT_APPLICABLE, OUT_OF_SCOPE,
                                                        CLOSES_LOCALLY, NOT_YET_ASSESSED)):
            raise AssertionError(
                f"site {self.key!r}: a scored row names the compartment it is scored in, and an "
                "unscored one names none")
        for k in self.prevalence_keys:
            LEDGER.entry(k)       # raises if the row cites a figure the ledger does not hold


SYS, CSF = Compartment.SYSTEMIC, Compartment.CSF
BRAIN, EYE_A, EYE_P = (Compartment.CNS_PARENCHYMA, Compartment.EYE_ANTERIOR,
                       Compartment.EYE_POSTERIOR)

SITES = (
    # ---- the two compartments that define the disease ----------------------------------------
    Site("blood", "circulating blood", COMPUTED, SYS, DIRECT,
         "The defining compartment: excess blasts in blood or marrow is the diagnosis. Median "
         "presenting count 73,500 per microlitre in the lymphoid cohort and 35,700 in the myeloid "
         "one.",
         "Nothing stands between a drug in the plasma and a blast in the plasma, so this is the "
         "one site where access is complete by construction. Every potency in the catalogue is "
         "anchored here, which is why it is scored rather than assumed.",
         ("blasts_per_uL_lymphoid", "blasts_per_uL_myeloid"),
         ("PMID 27402031", "PMID 29239119")),
    Site("marrow", "bone marrow", COMPUTED, SYS, DIRECT,
         "Blasts in the marrow of 26 of 27 dogs sampled.",
         "Perfused, so access is the systemic figure. It is scored as its own row rather than "
         "folded into the blood because it is ALSO the organ that limits the dose: the kill term "
         "and the budget term read the same tissue. On the other lines that coupling, left "
         "undrawn, overstated what the marrow could take. Here the disease has already spent part "
         "of the reserve before treatment starts, which is the harder direction.",
         ("site_marrow", "anaemia_at_presentation", "thrombocytopenia_at_presentation",
          "neutropenia_at_presentation", "pancytopenia_myeloid"),
         ("PMID 27402031", "PMID 19171020", "PMID 29239119")),
    # ---- perfused organs, no barrier of their own ---------------------------------------------
    Site("spleen", "spleen", INSIDE_SYSTEMIC, SYS, DIRECT,
         "Abnormal spleen in 25 of 33 dogs imaged; splenomegaly is among the usual findings.",
         "A high-flow filtering organ with open sinusoids and no tight-junctioned barrier, so a "
         "small molecule, an antibody and a cell product all reach it. Split from the liver "
         "because its access argument is different, not because its prevalence is.",
         ("site_spleen",), ("PMID 27402031", "PMID 3857221")),
    Site("liver", "liver", INSIDE_SYSTEMIC, SYS, DIRECT,
         "Abnormal liver in 13 of 33 dogs imaged; infiltration of the hepatic sinusoids at "
         "autopsy.",
         "Perfused, with fenestrated sinusoids. For an orally dosed drug first-pass metabolism "
         "RAISES local exposure rather than lowering it, so the systemic figure is conservative "
         "here. Its separate role as a toxicity axis is a different question and does not cover "
         "this one -- and on this line that role is load-bearing, because the radio-antibody "
         "conditioning's dose-limiting organ is the liver.",
         ("site_liver",), ("PMID 27402031", "PMID 8567380", "PMID 22134165")),
    Site("nodes_abdominal", "abdominal and visceral lymph nodes", INSIDE_SYSTEMIC, SYS, DIRECT,
         "Enlarged abdominal nodes in 19 of 33 dogs imaged; mesenteric node infiltration at "
         "autopsy.",
         "Perfused; the same compartment as nodal disease in the lymph node line, and the "
         "compartment a marrow graft's donor cells circulate through.",
         ("site_abdominal_nodes",), ("PMID 27402031", "PMID 8567380")),
    Site("nodes_peripheral", "peripheral lymph nodes", INSIDE_SYSTEMIC, SYS, DIRECT,
         "Peripheral node enlargement in 27 of 50 dogs in the lymphoid cohort and 74% of 35 in "
         "the myeloid one. The lymphoid cohort EXCLUDED dogs with substantial node enlargement by "
         "definition, so its figure understates the site.",
         "Perfused, no barrier.",
         ("site_peripheral_nodes_lymphoid", "site_peripheral_nodes_myeloid"),
         ("PMID 27402031", "PMID 29239119")),
    Site("mediastinum", "sternal and mediastinal nodes, and mediastinal mass", INSIDE_SYSTEMIC,
         SYS, DIRECT,
         "Enlarged sternal or mediastinal nodes in 12 of 37 dogs imaged; a mediastinal mass in 9 "
         "of 20 dogs with the myeloid form, as often as in lymphoid neoplasia.",
         "Perfused, with no barrier distinct from nodal disease. A large mass presses on airway "
         "and vessels, which is a way for the dog to die rather than a way for a cell to survive, "
         "so it belongs in the survival calculation and not in a kill term.",
         ("site_sternal_mediastinal_nodes", "site_mediastinal_mass_myeloid"),
         ("PMID 27402031", "PMID 29726055")),
    Site("lung", "lung", INSIDE_SYSTEMIC, SYS, DIRECT,
         "Extensive leukaemic infiltration of the lung at autopsy in a dog that died of "
         "respiratory failure eighteen days into treatment.",
         "The best-perfused organ in the body; a drug reaches it at full plasma concentration. "
         "One case report, so the site is shown to be real and its frequency is unknown.",
         (), ("PMID 11480902",)),
    Site("kidney", "kidney", INSIDE_SYSTEMIC, SYS, DIRECT,
         "Infiltration of the renal parenchyma at autopsy in the lymphoid form; bilateral kidney "
         "enlargement in an undifferentiated case.",
         "Perfused and high-flow. Relevant twice over: it is a site, and it is the organ a "
         "radio-antibody's clearance is judged against -- where the canine series found no kidney "
         "toxicity at any tested dose.",
         (), ("PMID 8567380", "PMID 25424765", "PMID 22134165")),
    Site("heart", "heart muscle", INSIDE_SYSTEMIC, SYS, DIRECT,
         "Abnormal myocardial tissue density with biventricular hypertrophy in an undifferentiated "
         "case whose blasts had infiltrated every tissue examined; the heart is named among the "
         "organs infiltrated in a myeloid case with skin disease.",
         "Perfused. It is also the organ carrying the anthracycline's cumulative harm, so a row "
         "here and a budget line there read the same tissue, as the marrow does.",
         (), ("PMID 25424765", "PMID 39289176", "PMID 30697816")),
    Site("skin", "skin", INSIDE_SYSTEMIC, SYS, DIRECT,
         "Erosive and ulcerative skin lesions as the presenting sign of the myeloid form, with "
         "blasts in the skin on biopsy.",
         "The dermis is perfused and has no tight-junctioned barrier, so a small molecule reaches "
         "it. This is skin as a SITE of this disease, not the skin-based lymphoid tumour, which "
         "is a different disease and is out of scope on this line as on the lymph node line.",
         (), ("PMID 39289176",),
         weakest="An antibody and a cell product reach skin less efficiently than they reach a "
                 "node, and no canine measurement of that penalty was found."),
    Site("gut", "gastrointestinal tract", INSIDE_SYSTEMIC, SYS, DIRECT,
         "Blasts diffusely infiltrating all tissues examined at autopsy in an undifferentiated "
         "case.",
         "Perfused, no barrier. The evidence is an autopsy statement about every tissue rather "
         "than about the gut specifically, which is honest but weak, so the row carries the "
         "weakness rather than a stronger claim.",
         (), ("PMID 25424765",),
         weakest="No canine series reports gut involvement in this disease in its own right."),
    Site("effusions", "body-cavity effusions and third space", INSIDE_SYSTEMIC, SYS, DIRECT,
         "Body-cavity effusions are described in dogs with this disease in the German veterinary "
         "literature; a myeloid case with skin disease had fluid in two cavities on computed "
         "tomography.",
         "Scored inside the systemic compartment, and this is the WEAKEST assignment in the table.",
         (), ("PMID 7348876", "PMID 39289176"),
         weakest="A third space is not a perfused tissue. A drug enters it slowly and leaves it "
                 "slowly, so a protein-bound or short-lived drug reaches a lower concentration "
                 "there than in plasma and then persists after plasma has cleared. No canine "
                 "measurement of either direction in this disease was found, and the systemic "
                 "access figure is used for want of one."),
    Site("extradural", "extradural space of the spinal canal", INSIDE_SYSTEMIC, SYS, DIRECT,
         "A myeloid mass around the cervical spinal cord, outside the dura, found on myelography "
         "and confirmed at autopsy, and the cause of that dog's neurological signs.",
         "Outside the dura the vessels are an ordinary venous plexus with no blood-brain barrier, "
         "so this site is reached systemically even though it sits inside the spine. It is "
         "deliberately a separate row from the cord itself, which is behind the barrier: one row "
         "for 'spine' would bundle a reachable site with a sanctuary.",
         (), ("PMID 21060242",)),
    # ---- compartments with a barrier of their own ---------------------------------------------
    Site("csf", "spinal fluid and the membranes it bathes", COMPUTED, CSF, DIRECT_SELECTED,
         "Abnormal meningeal enhancement in 3 of the 4 dogs with a complete MRI study in a series "
         "of 6 presenting with neurological signs, with raised spinal-fluid protein. The clearest "
         "canine evidence that this is a LATE sanctuary is a Japanese case report: remission for "
         "about eight months on an asparaginase-containing protocol, then relapse in the "
         "olfactory bulb and the lumbar cord with a tumour-free marrow.",
         "Its own compartment with its own access figure, and the one barrier site on this line "
         "where the access figure is MEASURED IN THE DOG: spinal fluid reached 0.62 of the plasma "
         "concentration during a twelve-hour cytarabine infusion in healthy dogs. It also has a "
         "delivery route of its own, injection into the fluid, given to 112 dogs with one seizure.",
         ("site_cns_signs_lymphoid",),
         ("PMID 39091386", "PMID 1742843", "PMID 25041580",
          "Okamoto et al., 89th Azabu Veterinary Society meeting (Japanese)")),
    Site("brain", "brain tissue", COMPUTED, BRAIN, DIRECT_SELECTED,
         "Loss of grey and white matter differentiation in the brain in 2 of 4 dogs with a "
         "complete MRI study; extensive infiltration of the central nervous system at autopsy in "
         "a myeloid case; the olfactory bulb in the Japanese relapse case.",
         "Behind the blood-brain barrier, so neither the systemic nor the spinal-fluid figure "
         "applies: a drug in the fluid still has to cross into tissue. Scored as its own "
         "compartment.",
         (), ("PMID 39091386", "PMID 3457488",
              "Okamoto et al., 89th Azabu Veterinary Society meeting (Japanese)")),
    Site("cord", "spinal cord tissue", COMPUTED, BRAIN, DIRECT,
         "Blasts inside the cord itself in a myeloid case, reported as the first such canine "
         "description; abnormal cord signal in 2 of 4 dogs with a complete MRI study; one dog of "
         "50 in the lymphoid cohort needed spinal radiotherapy.",
         "The same barrier as the brain, so the same compartment, but a separate row: the cord is "
         "reached by a different local route (injection into the fluid bathes it directly, which "
         "is not true of the deep brain) and radiotherapy to the cord has a different dose limit "
         "from radiotherapy to the brain.",
         ("site_cns_signs_lymphoid",), ("PMID 35383032", "PMID 39091386", "PMID 27402031")),
    Site("eye_anterior", "front of the eye: iris, ciliary body, aqueous", COMPUTED, EYE_A, DIRECT,
         "Infiltration of the iris at autopsy in a lymphoid case; ocular lesions in 29% of dogs "
         "with the myeloid form in a nineteen-dog series.",
         "Its own compartment. The vessels of the iris and ciliary body have tight junctions, so "
         "the systemic figure does not apply, but the blood-aqueous barrier is the leakier of the "
         "two eye barriers and inflammation opens it further. Removal of the eye is not an option "
         "on any line here, so this row must close by therapy.",
         ("site_ocular_lesions_myeloid",), ("PMID 8567380", "PMID 3857221"),
         weakest="The 29% figure does not say what the lesions were, and bleeding from low "
                 "platelets would be counted alongside infiltration, so it is a ceiling on "
                 "occupancy rather than a measurement of it."),
    Site("eye_posterior", "back of the eye: retina and vitreous", COMPUTED, EYE_P, NOT_SHOWN,
         "No canine series reports blasts in the vitreous or retina in this disease in its own "
         "right. The indirect evidence is that among 233 dogs with multicentric or metastatic "
         "cancer, 27 had ocular spread, most of it lymphoid and most of it in the front of the "
         "eye.",
         "Its own compartment, kept separate from the front of the eye because the barrier is "
         "different in kind: the retinal pigment epithelium and retinal vessels are tight-junctioned "
         "and carry efflux pumps, and there is no secreted inflow, so a drug sits BELOW its free "
         "plasma concentration here -- unlike spinal fluid, which is secreted as a plasma filtrate "
         "and lands near the free fraction. Enumerated now so that it cannot later read as closed; "
         "whether this disease occupies it is the open question, not whether a drug reaches it.",
         (), ("PMID 32687655",),
         weakest="Occupancy is not shown in dogs with this disease. The row is carried rather "
                 "than dropped, and nothing may claim it closed on the strength of the front of "
                 "the eye closing."),
    # ---- the nerve, split into the three barriers that were sharing one anatomical name ------
    # This was ONE row, marked not-yet-assessed, and it blocked every closure claim on the line.
    # Three different access arguments were bundled under "nerve roots, spinal nerves and their
    # ganglia", and the fix was not to look for a measurement of the bundle: it was to split it
    # until each piece has ONE barrier argument. Two of the three then assign on evidence that was
    # already obtainable, and only the third is genuinely hard. That is the same result the other
    # lines got from splitting the testis row and the skin row.
    Site("nerve_root", "the nerve root inside the dural sac", COMPUTED, CSF, DIRECT,
         "Marked infiltration of the cranial and lumbar spinal nerves and their ganglia at autopsy "
         "in a myeloid case; changes affecting the spinal nerves in 2 of 4 dogs with a complete "
         "MRI study.",
         "The root runs inside the dural sac and is bathed by spinal fluid, so it is reached by "
         "the fluid route and by nothing else in particular: it takes the spinal-fluid "
         "compartment's access figure, which is the one barrier figure on this line measured in a "
         "dog. A tracer study puts uptake in the spinal nerve ROOTS at about the level of brain, "
         "far below the ganglion, which is the same conclusion from the blood side: what reaches "
         "the root is the fluid, not the circulation. This row therefore carries no verdict of "
         "its own; it stands or falls with the spinal-fluid compartment.",
         (), ("PMID 3457488", "PMID 39091386", "PMID 4078691")),
    Site("nerve_ganglion", "the dorsal root ganglion", INSIDE_SYSTEMIC, SYS, DIRECT,
         "The same two canine reports: infiltration of the ganglia at autopsy in a myeloid case, "
         "and spinal-nerve changes on MRI.",
         "The ganglion sits OUTSIDE an effective barrier and is reached from the blood. Its "
         "endoneurial vessels are fenestrated with open intercellular junctions and carry less "
         "surface charge than those of the nerve trunk, and an intravenous tracer accumulates more "
         "in the sensory and autonomic ganglia than in any other nervous structure measured -- "
         "higher than the sciatic nerve, far higher than brain, cord and nerve roots. That is a "
         "measurement of ACCESS in the compartment at issue rather than an inference into it, "
         "which is why this row is scored systemically and not left unassessed. The same "
         "permeability is why platinum and vinca neuropathies localise here.",
         (), ("PMID 1960538", "PMID 4078691", "PMID 23684797", "PMID 3457488"),
         weakest="Both access measurements are rodent, and neither used a drug from this "
                 "catalogue. The transfer carried is the ANATOMY of the barrier -- fenestrated "
                 "vessels, which dogs have too -- and not a number."),
    Site("nerve_trunk", "the nerve beyond the sac, behind the blood-nerve barrier", INSIDE_SYSTEMIC,
         SYS, DIRECT,
         "Infiltration of the spinal nerves themselves at autopsy in a canine myeloid case.",
         "This is the piece that looked like a sanctuary, and the measurable proxy says it is not "
         "a closed one. 'Does a drug reach the nerve behind its barrier' has an operational "
         "reading -- does a systemically given drug produce an effect IN THE NERVE -- and in the "
         "dog it does: after sixteen weekly vincristine injections a dog developed a peripheral "
         "neuropathy with denervation on electromyography, a depressed motor nerve conduction "
         "velocity, and SEVERE NERVE FIBRE DEGENERATION on biopsy of the common peroneal nerve. "
         "That is a pharmacodynamic measurement in this compartment, in this species. The barrier "
         "is described as relatively permeable or ineffective compared with the brain's, which is "
         "why cytarabine and the spindle poisons reach peripheral neurons at all and why "
         "chemotherapy neuropathy is a dose-limiting toxicity rather than a rarity.",
         (), ("PMID 1850399", "PMID 38660386", "PMID 23684797", "PMID 3457488"),
         weakest="THE WEAKEST ASSIGNMENT ON THIS LINE. What is measured is that a drug reaches "
                 "this compartment at a NEUROTOXIC concentration, which is not the same as a "
                 "cytotoxic one, and the rodent tracer ordering puts the nerve trunk BELOW the "
                 "ganglion. So the row is scored systemically on the strength of access being "
                 "demonstrated rather than quantified, and no canine concentration in nerve exists "
                 "for any agent in this catalogue. What would move it is a measured drug "
                 "concentration in canine peripheral nerve; what would NOT move it is another "
                 "argument from rodent ratios."),
    # ---- compartments absent in this patient ---------------------------------------------------
    Site("testis", "testis", NOT_APPLICABLE, None, INDIRECT_SPECIES,
         "In people the testis is a classical sanctuary for the lymphoid form. No canine series "
         "of this disease reports it, which with a median survival of 55 days is not evidence of "
         "absence.",
         "The patient model is a neutered dog, so the compartment does not exist. That is not the "
         "same as closed, and the row is kept to say so.",
         (), (),
         weakest="In an entire dog this row would be OPEN: the blood-testis barrier is "
                 "tight-junctioned, no systemic agent in this catalogue has a measured figure "
                 "across it, and the only measure that reaches it is removing the organ."),
    Site("ovary", "ovary", NOT_APPLICABLE, None, NOT_SHOWN,
         "Not reported in dogs with this disease.",
         "The patient model is a neutered dog. Listed separately from the testis rather than as "
         "one 'gonad' row, because the two have different barriers: the ovary has no "
         "tight-junctioned barrier and would be scored inside the systemic compartment in an "
         "entire bitch, where the testis would not.",
         (), (),
         weakest="Nobody has looked: no canine series of this disease reports the ovary either "
                 "way, and the human sanctuary literature is about the testis. In an entire bitch "
                 "this row would be scored systemically on an anatomical argument alone."),
    # ---- a different disease --------------------------------------------------------------------
    Site("myeloid_sarcoma", "a solid myeloid mass with no marrow or blood disease", OUT_OF_SCOPE,
         None, DIRECT,
         "Three dogs with a granulocytic tumour and no blast in blood or marrow at diagnosis.",
         "The compartment exists; this presentation is a different disease, with a surgical and "
         "radiotherapy question the systemic disease does not have. Out of scope, which is not a "
         "kind of not-applicable and not a kind of closed.",
         (), ("PMID 38842063",),
         weakest="If it were in scope it would need a day-zero operation charged on the whole "
                 "survival curve, which is the shape the spleen line found hardest to pass."),
    Site("leukaemic_nodal", "a nodal tumour that has reached the blood", OUT_OF_SCOPE, None,
         DIRECT,
         "65 of 210 dogs typed in one laboratory were a nodal tumour in a leukaemic phase, more "
         "than either acute leukaemia group.",
         "In scope of the lymph node line, with that line's growth bar, antigens and comparator. "
         "Named here because it is the commonest thing this disease is mistaken for, and because "
         "borrowing a figure from it would be exactly the defect this line was built to avoid.",
         (), ("PMID 19171020",)),
)

BY_KEY = {s.key: s for s in SITES}
if len(BY_KEY) != len(SITES):
    raise AssertionError("two sites share a key")

#: Verdicts are computed in stage 2 and stored here, keyed by (site key, stratum). Empty now.
VERDICTS: dict = {}


class NoVerdictYet(KeyError):
    """Raised when a site's verdict is read before the model has computed one."""


def verdict(site_key: str, stratum: Stratum):
    """Whether a row closes. Raises until stage 2 has computed it: a row with no computed verdict
    must not be readable as closed."""
    site = BY_KEY[site_key] if site_key in BY_KEY else None
    if site is None:
        raise KeyError(f"{site_key!r} is not a site on this line")
    if site.mark in (NOT_APPLICABLE, OUT_OF_SCOPE):
        return site.mark
    try:
        return VERDICTS[(site_key, stratum)]
    except KeyError:
        raise NoVerdictYet(
            f"no verdict has been computed for {site_key!r} in {stratum.name}. The site table is "
            "the enumeration, not the answer; the closing work has not run.") from None


def check_partition() -> None:
    """Every row carries exactly one mark, and every mark is one of the six. Raises on a breach,
    so a row with two marks or none fails the suite instead of quietly moving a headline."""
    for s in SITES:
        marks = [m for m in MARKS if m == s.mark]
        if len(marks) != 1:
            raise AssertionError(f"site {s.key!r} carries {len(marks)} marks")
    counted = sum(len([m for m in MARKS if m == s.mark]) for s in SITES)
    if counted != len(SITES):
        raise AssertionError(f"{counted} marks over {len(SITES)} rows: the marks do not partition")


def census() -> dict:
    out = {m: tuple(s.key for s in SITES if s.mark == m) for m in MARKS}
    out["rows"] = len(SITES)
    out["compartments scored"] = tuple(sorted({s.compartment.name for s in SITES
                                               if s.compartment is not None}))
    out["weakest assignments"] = tuple(s.key for s in SITES if s.weakest)
    out["occupancy not shown in dogs with this disease"] = tuple(
        s.key for s in SITES if s.occupancy is NOT_SHOWN)
    return out


def blocks_a_closure_claim(rows: tuple = None) -> tuple:
    """Rows that forbid any claim of closure while they stand. Takes the row set as an argument so
    the guard can be tested on a row built for the purpose, rather than only on whichever row
    happens to be unassessed today -- the one it was written for has since been split and
    assigned, and a guard that disappears with its example is not a guard."""
    return tuple(s.key for s in (SITES if rows is None else rows) if s.mark == NOT_YET_ASSESSED)
