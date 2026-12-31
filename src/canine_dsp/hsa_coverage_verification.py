"""Independent verification of coverage and of the closing combination (2026-12-30).

THE QUESTION, IN THE USER'S WORDS

    "verify that each one really covers all mechanisms and escapes, and then finds the combo of
    treatments closes each and everyone, forward path type of treatment is acceptable so long as
    they are real and buildable, not theoretical"

WHY THIS IS A SEPARATE MODULE

The audit functions on this branch grade what the ledger already contains. Run on 2026-12-30 they
returned a clean result (`hsa_standard_audit.failing()` was empty then; since the same day's input
ledger it returns one item, the assumed residual burden), `conjunction()` has no OPEN cell,
`failing_conditions()` is empty. That is the ledger agreeing with itself, and the record shows what
that is worth: the systemic-radiation gap and the screening-figure mislabel were both found by
outside questions, not by any audit function. So this verification does not re-run the audits and
report their answer. It builds two lists WITHOUT consulting the ledger -- failure classes and
treatment classes -- searches the record for each, and then asks two questions the conjunction
cannot ask of itself:

  1. what opens if any ONE closing mechanism fails (single points of failure), and
  2. do the components interfere with each other (shared organ toxicity; one agent undoing another).

WHAT IT FOUND, IN ONE PARAGRAPH

The escape list holds up: of 29 failure classes checked, none opens a cancer-control cell. One
cell was mis-scored (bleeding at the heart), one treatment class with a positive randomised trial
in this exact disease was missing from the ledger (L-MTP-PE), one agent was mis-tiered (the
TORC1/2 inhibitor), and four conditions the conjunction never stated are stated here. Three of the
four are met by design or by redundancy. One -- that the kinase pair does not blunt the vaccine it
runs beside -- is only partly met, and is the one new item that is open under the stated bar.

Nothing here is a measurement in a dog. Every grade below is DERIVED or TRANSFERRED.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_dsp import hsa_deterministic_closure as dc

COVERED = "already in the record"
COVERED_BY_ARGUMENT = "not named in the record; closed by an argument the record already makes"
NEW_FINDING = "NOT in the record; changes a cell, a condition or the ledger"
OUT_OF_SCOPE = "not a failure mode in the case under analysis"


@dataclass(frozen=True)
class Check:
    """One independently listed class, what the record says about it, and what follows."""

    name: str
    disposition: str
    where_or_why: str


# =================================================================================================
# 1. THE ESCAPE LIST, RE-DERIVED. Listed from general tumour biology and from how dogs with this
#    disease actually die, then searched in docs/ and the hsa_* modules by keyword and synonym.
# =================================================================================================

ESCAPE_CHECKS: tuple[Check, ...] = (
    Check("pathway feedback, bypass and target-site resistance", COVERED, "routes 1, 2, 3"),
    Check("new resistance driver by clonal evolution", COVERED, "route 12a"),
    Check("clone at the intrinsic growth ceiling", COVERED, "route 12b"),
    Check("antigen loss and MHC-I loss", COVERED, "route 4"),
    Check("B2M / TAP loss", COVERED, "route 14"),
    Check("interferon-gamma pathway loss (JAK1/JAK2)", COVERED,
          "hsa_route8_alternatives; it is a route to the same antigen-invisible state as route 14"),
    Check("antigen-null and drug-resistant on day zero", COVERED, "route 8"),
    Check("drug-tolerant persisters, ferroptosis-sensitive state", COVERED,
          "hsa_persister_evidence"),
    Check("dormancy and quiescence", COVERED, "route 13"),
    Check("therapy-induced senescence", COVERED, "discussed with route 13 and the persister work"),
    Check("phenotypic plasticity / lineage switching", COVERED,
          "discussed under route 8 (genetic versus tolerant state)"),
    Check("suppressive myeloid cells and regulatory T cells", COVERED, "routes 6 and 15"),
    Check("T-cell exhaustion", COVERED, "route 6, closed by anti-PD-1"),
    Check("immune ageing of the host", COVERED, "route 10"),
    Check("disease outside the resected organ", COVERED, "route 7"),
    Check("anatomical sanctuary: brain", COVERED, "route 9"),
    Check("rupture and bleeding: spleen and brain", COVERED, "route 5"),
    Check("death from another cause", COVERED, "slot 11, deliberately not scored as an escape"),
    Check("multidrug efflux against the anthracycline", COVERED,
          "it is condition C3 (the route-8 compartment must be anthracycline-sensitive), which the "
          "ledger carries as UNEXAMINED, not contradicted, with a second closure if it fails"),
    Check("rupture and bleeding: HEART", NEW_FINDING,
          "the cell was scored NOT APPLICABLE. The pericardium is a closed space like the skull, "
          "the record's own bleeding evidence is cardiac, and 8.7% of dogs with splenic disease "
          "had a concurrent right atrial mass (PMID 21852509). Re-scored PARTIALLY CLOSED; see "
          "hsa_deterministic_closure.ROUTE_5_HEART_PARTIAL_BASIS and condition C10 below"),
    Check("one component undoing another: kinase pair against the vaccine", NEW_FINDING,
          "the record tests whether the four vaccine levers stack, and says antagonism has no "
          "data. It never asks about THIS pair: route 12b needs the MEK + TORC1/2 pair present "
          "while the vaccine clears the clone, and MEK inhibition suppresses T-cell proliferation "
          "and antigen-specific expansion. Condition C12 below"),
    Check("loss of a biologic to neutralising antibodies", NEW_FINDING,
          "recorded for eBAT (about 30% of dogs) and harmless there because eBAT is one short "
          "course. Never asked of the checkpoint antibody, which the plan gives for years and "
          "which is the ONLY closer reaching the brain for routes 6 and 15. Condition C13. NARROWED 2026-12-31 from '4, 6, 14 and 15': routes 4 and 14 should never have been on this list, because the escape they describe is loss of what a T cell reads and the checkpoint antibody reaches the brain only through T cells. They are now closed there by the brain-penetrant alkylators -- hsa_distant_credit"),
    Check("combined organ toxicity of the stack", NEW_FINDING,
          "toxicity is gated per agent (exposure and duration). No function on this branch asks "
          "whether two agents sharing a dose-limiting organ are given together. The method "
          "reference has that module (core/toxicity.py); it was never ported. Condition C11"),
    Check("a second, independent primary tumour", COVERED_BY_ARGUMENT,
          "the record names it and sets it aside as 'not an escape of this treatment'. For a goal "
          "of no disease for remaining life it still counts, so it is stated here: a new tumour "
          "of the same lineage that carries the vaccine antigen meets standing immunity while it "
          "is still microscopic, which is the route-7 argument; one that does not carry it is a "
          "new case, found by the same screening the plan already requires. Not scored as a route"),
    Check("bleeding from a liver or peritoneal deposit", COVERED_BY_ARGUMENT,
          "a deposit large enough to bleed lethally into the abdomen means a cancer-control route "
          "has already failed at that site; unlike the skull and pericardium there is no small "
          "closed space. NOT APPLICABLE stands for liver, lung and peritoneum"),
    Check("hypoxia, adenosine and metabolic immune suppression", COVERED_BY_ARGUMENT,
          "properties of an established mass. The case is microscopic residual disease after "
          "resection, where the suppressive axes that apply are the myeloid and regulatory ones "
          "in routes 6 and 15"),
    Check("consumptive coagulopathy (DIC)", OUT_OF_SCOPE,
          "a complication of bulky or ruptured disease, not of a screened stage I-II dog"),
    Check("second cancer caused by the alkylators", OUT_OF_SCOPE,
          "real in principle; the alkylator exposure is three to five cycles and the latency is "
          "years against a remaining lifespan the record puts at 4-7 years with early detection "
          "[SUPERSEDED 2026-12-31: age is not a factor in the search. See hsa_age_is_not_a_factor]. "
          "Named here so it is not rediscovered; not scored"),
    Check("gut microbiome effects on immunotherapy", OUT_OF_SCOPE,
          "a modifier of response, with no canine hemangiosarcoma datum in either direction"),
)


# =================================================================================================
# 2. THE TREATMENT CLASSES, RE-DERIVED. Rule 9's list plus what veterinary oncology has actually
#    tried in this disease. Each is searched in the record by agent name as well as class name.
# =================================================================================================

MODALITY_CHECKS: tuple[Check, ...] = (
    Check("the 18 classes already in the ledger", COVERED,
          "hsa_agent_tiers.CLASS_LEDGER: 8 in the program, 7 excluded on a stated scientific "
          "reason, 3 unassessed with a named path. classes_excluded_for_absent_canine_data() "
          "returns []"),
    Check("metronomic chemotherapy, toceranib, propranolol, rapamycin, statins", COVERED,
          "each is assessed by name in the narrative document; toceranib maintenance and "
          "propranolol are recorded as failures with the reason"),
    Check("VEGF and anti-angiogenic agents, including the VEGFR-2 vaccine", COVERED,
          "recorded, including the negative vaccine result"),
    Check("tumour-lysate, mRNA and neoantigen vaccines", COVERED,
          "covered under the vaccine class and the platform comparison"),
    Check("epigenetic agents and PARP inhibitors", COVERED,
          "recorded in the persister work and the temozolomide rationale"),
    Check("TLR and other innate agonists as vaccine adjuvants", COVERED, "recorded"),
    Check("innate immune activators as a treatment: L-MTP-PE / mifamurtide", NEW_FINDING,
          "zero mentions anywhere in the record. Randomised, placebo-controlled, positive on "
          "disease-free and overall survival in 32 dogs with this disease after splenectomy "
          "(Vail 1995, PMID 9815908). Added to the ledger as NOT YET ASSESSED with a named path, "
          "because its mechanism needs the monocytes that losartan and eBAT remove"),
    Check("TIL and TCR-engineered T cells", COVERED_BY_ARGUMENT,
          "absent by name. Both are antigen-directed, so the reason that excludes CAR-T and "
          "engagers applies unchanged: void against the antigen-null fraction of route 8, and "
          "duplicating the vaccine's T-cell arm elsewhere"),
    Check("macrophage checkpoint agents (CD47/SIRPa, CSF1R)", COVERED_BY_ARGUMENT,
          "absent by name. CORRECTED 2026-12-31 and the old reason was wrong in two ways. It read: "
          "'they act on the axis routes 6 and 15 already close with two existing agents; no canine "
          "agent exists, so they would be to-build and add no closure'. (1) A canine-antagonising "
          "high-affinity SIRP-alpha variant WAS built, stimulates phagocytosis of canine cancer "
          "cells, and with a canine anti-CD20 cured 100% of mice bearing canine lymphoma, with an "
          "animal-health company on the paper (Weiskopf 2016, PMID 27856424) -- NEAR-FUTURE under "
          "rule 13, not to-build. (2) Filing the molecule as a TREATMENT retired it from the "
          "ESCAPE list without anyone deciding to: CD47 is the veto on the phagocytosis this "
          "line's decisive agent depends on. Both are worked in hsa_effector_escapes. No cell "
          "opens, because that agent's effect size is the hazard ratio of a randomised trial in "
          "dogs whose tumours carried whatever CD47 they carried"),
    Check("locoregional therapy: embolisation, ablation, electrochemotherapy, intracavitary "
          "chemotherapy", COVERED_BY_ARGUMENT,
          "absent by name. All are field- or cavity-limited and need an imaged target, the same "
          "geometry that excludes external-beam radiation against route 7"),
    Check("protein degraders, HSP90 and proteasome inhibitors, gene and RNA therapeutics",
          COVERED_BY_ARGUMENT,
          "absent by name. Pathway-directed agents inherit routes 1-3: the plan does not rely on "
          "pathway inhibition for durability, so a new inhibitor class cannot close what the "
          "vaccine is closing. None has a canine agent"),
)


# =================================================================================================
# 3. THE FOUR CONDITIONS THE CONJUNCTION NEVER STATED.
# =================================================================================================

C10_ECHOCARDIOGRAPHY = dc.Condition(
    "staging and surveillance must include echocardiography", ("5",),
    "MET at DERIVED -- specified: an echocardiogram at staging and at the same cadence as the "
    "abdominal, thoracic and brain imaging. Forced by the same argument as the brain-imaging "
    "condition: the heart cell's treating component reaches only an IMAGED mass, and the blood "
    "screening test returns a signal without localising it",
    "nothing is pending for the condition. A canine series with a tamponade endpoint would size "
    "the component; until then it exists and its size is unknown")

C11_ORGAN_AXES = dc.Condition(
    "no two agents sharing a dose-limiting organ may run together without a canine combination "
    "datum", ("8", "12b", "6", "15"),
    "MET at DERIVED -- by a sequencing rule, not by a measured stack. MARROW: doxorubicin "
    "alternating with lomustine was given to 30 dogs with this disease (PMID 28828962); "
    "temozolomide follows that block, never joins it. LIVER: eBAT's one early cycle precedes "
    "doxorubicin as in its own 23-dog trial, and lomustine (median cumulative dose in dogs that developed liver injury 350 mg/m2; Kristal 2004, PMID 14765735) starts "
    "after it. HEART: doxorubicin is alone on the axis. GUT AND METABOLIC: trametinib with "
    "sapanisertib was given to about four of 12 laboratory dogs (three equal cohorts; PMID 36590793), and the pair starts after the "
    "chemotherapy block, which the model already prices at 0.932 / 0.928 / 0.896 for a start on "
    "day 0 / 60 / 180. KIDNEY: losartan, meloxicam and the TORC1/2 inhibitor share it with no "
    "combination datum, so it is closed by REDUNDANCY instead -- single_points_of_failure() "
    "returns nothing for losartan or the kinase pair and meloxicam closes no cell alone, so any "
    "one can be held on a rising creatinine without opening a cell; meloxicam is withheld for the "
    "induction year",
    "port core/toxicity.py from the method-reference branch and score the regimen axis by axis. "
    "This closes the condition by schedule; it does not measure the stack, and the record's own "
    "caveat stands: no dog has received the whole combination")

C12_PAIR_DOES_NOT_BLUNT_VACCINE = dc.Condition(
    "the kinase pair must not blunt the vaccine response it runs beside", ("12b", "1", "2", "3"),
    "PARTIAL -- priming is protected by design, boosting is UNEXAMINED. Trametinib suppressed "
    "T-cell proliferation, cytokine production and antigen-specific expansion in isolated human "
    "lymphocytes (Vella 2014, PMID 24764582), and MEK inhibitors were potently suppressive on T "
    "cells in vitro at their active doses (Allegrezza 2016, PMID 26980764). In mice, pulsed "
    "rather than continuous MEK inhibition kept T cells activated and proliferating (Choi 2019, "
    "PMID 30995478). So the direction of the evidence is against continuous dosing beside a "
    "vaccine. DESIGN FIX, already priced: prime the vaccine first and start the pair at day 60, "
    "which costs 0.4 points in the model. NOT fixed: boosters given during the induction year "
    "land on a suppressed compartment, and the record's own schedule result is that continuous "
    "dosing beats pulsing at matched dose -- so the schedule that is best for the clone is the "
    "one that is worst for the T cell. The mTOR-kinase half of the pair was searched and "
    "returned nothing usable in either direction",
    "one readout settles it: vaccine-specific T-cell response in dogs boosted on and off the "
    "pair. Until then this is the one place the plan assumes two components are independent "
    "with evidence pointing the other way")

C13_CHECKPOINT_STAYS_ACTIVE = dc.Condition(
    "the checkpoint antibody must stay active for as long as it is the only brain-reaching "
    "closer", ("6", "15"),
    "MET at DERIVED by redundancy, UNMEASURED -- two distinct caninized antibodies exist against "
    "the two ends of the same axis (anti-PD-1 and anti-PD-L1), so a neutralising response to one "
    "does not remove the other. The single-point-of-failure test shows why this needed stating: "
    "remove anti-PD-1 and routes 6 and 15 open in the brain, because the vaccine's antibody arm, "
    "losartan and eBAT are not credited there. NARROWED 2026-12-31 from four routes to two. "
    "Routes 4 and 14 were on this list and should not have been: both are defined by loss of what "
    "a T cell reads, and anti-PD-1's brain reach is declared on the argument that the T cells do "
    "the crossing, so it was never a sound closer for them at that site. Routes 6 and 15 ARE "
    "T-cell-brake escapes, where the same argument is exact, so the condition is real for them",
    "anti-drug-antibody monitoring on long-term dosing; no canine study has followed either "
    "antibody for years")

NEW_CONDITIONS: tuple[dc.Condition, ...] = (
    C10_ECHOCARDIOGRAPHY, C11_ORGAN_AXES, C12_PAIR_DOES_NOT_BLUNT_VACCINE,
    C13_CHECKPOINT_STAYS_ACTIVE)


def all_conditions() -> tuple[dc.Condition, ...]:
    """The nine the conjunction lists plus the four this verification adds."""
    return dc.CONDITIONS + NEW_CONDITIONS


_MET_PREFIXES = ("MET", "SELECTABLE NOW", "TRANSFERRED")


def conditions_not_yet_met() -> list[dc.Condition]:
    """Every condition whose status is not MET, SELECTABLE or TRANSFERRED.

    `failing_conditions()` returns only statuses that begin OPEN or FAILS, so it is silent about a
    condition that is UNEXAMINED, UNVERIFIED or PARTIAL. Those are not failures and are not met
    either; a reader asking 'is every condition satisfied' should see them.
    """
    return [c for c in all_conditions() if not c.status.startswith(_MET_PREFIXES)]


# =================================================================================================
# 4. SINGLE POINTS OF FAILURE.
# =================================================================================================

def brain_single_points() -> dict[str, list[str]]:
    """Mechanisms whose loss alone opens a brain cell, with the routes that open."""
    out: dict[str, list[str]] = {}
    for mech, cells in dc.single_points_of_failure().items():
        routes = [n for n, site in cells if site == dc.Site.CNS.value]
        if routes:
            out[mech] = routes
    return out


def mechanisms_with_no_single_point() -> list[str]:
    return sorted(m for m, cells in dc.single_points_of_failure().items() if not cells)


# =================================================================================================
# 5. THE COMBINATION, AS A SEQUENCE. Every component is in hsa_agent_tiers.PROGRAM_AGENTS; the
#    order is what conditions C11 and C12 add.
# =================================================================================================

THE_COMBINATION: tuple[tuple[str, str], ...] = (
    ("find and stage",
     "blood screening test; abdominal ultrasound, chest imaging, echocardiogram, brain MRI"),
    ("remove the primary", "elective splenectomy before rupture"),
    ("clear what surgery left (finite courses)",
     "one early eBAT cycle; then doxorubicin alternating with lomustine; temozolomide after that "
     "block, not inside it"),
    ("raise immunity (after the chemotherapy block, once immune function has recovered)",
     "ERstrePs vaccine, primed BEFORE the kinase pair starts; losartan; a caninized checkpoint "
     "antibody"),
    ("hold a fast clone still while immunity clears it (one year, from about day 60)",
     "trametinib with a dual TORC1/2 inhibitor; meloxicam withheld for this year"),
    ("hold for life",
     "vaccine boosters every 60-180 days; losartan; checkpoint antibody; meloxicam"),
    ("if a deposit is imaged in a closed space",
     "brain: resection or radiosurgery. Heart: hypofractionated radiotherapy"),
    ("watch", "the same imaging set as staging, on the screening cadence"),
)


VERDICT = {
    "coverage": "29 failure classes checked independently of the ledger. 19 already in the "
                "record, 3 closed by arguments the record already makes, 3 out of scope for a "
                "screened stage I-II dog, 4 new. None of the 4 opens a cancer-control cell.",
    "the_matrix": "SUPERSEDED 2026-12-31 and corrected here by the correction-propagation "
                  "check: this read '15 routes at 6 sites, no cell OPEN, TWO partially closed'. "
                  "The enumeration audit later that day found that TWO SITES WERE ABSENT RATHER "
                  "THAN CLOSED (skeletal muscle and mineralised bone), split four rows that "
                  "bundled two organs each, and added a third mark. It is now 16 routes at 12 "
                  "sites with 5 partials and 30 cells NOT SHOWN OCCUPIED. Quote "
                  "hsa_routes.CENTRAL_ESTIMATE_MATRIX, which computes those counts from the "
                  "ledger. THE VERIFICATION ITSELF STANDS for what it checked: it audited the "
                  "ROUTES against 29 independent failure classes and found no cancer-control cell "
                  "open. What it did not audit was the SITE LIST every one of those cells is read "
                  "against -- a verification is bounded by the enumeration it verifies.",
    "the_catalogue": "one class was missing: macrophage activation with L-MTP-PE, which has a "
                     "positive randomised trial in this disease. It is now in the ledger as "
                     "unassessed. 19 classes: 8 in the program, 7 excluded, 4 unassessed.",
    "real_and_buildable": "13 components, none theoretical and none to build. One was "
                          "mis-tiered: the TORC1/2 inhibitor is investigational, not off-label. "
                          "It has been dosed in dogs; it is the hardest component to source.",
    "conditions": "13 (was 9). Ten are met. Not yet met: the two route-8 conditions the ledger "
                  "already carried as unexamined and unverified, and one new one -- that the "
                  "kinase pair does not blunt the vaccine.",
    "the_one_new_open_item": "C12. It is the only place the plan assumes two components act "
                             "independently while the available evidence points the other way.",
    "what_this_does_not_claim": "that the list of failure classes is complete. It is a second "
                                "independent list, and the first one also read as complete "
                                "before it was widened three times. No dog has received this "
                                "combination; every grade here is DERIVED or TRANSFERRED.",
}
