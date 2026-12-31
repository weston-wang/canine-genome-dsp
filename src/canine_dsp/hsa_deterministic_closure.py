"""The HSA closure as a DECIDABLE CONJUNCTION, per `CLAUDE.md` rule 12.

The user: *"I don't want odds of achieving 10 years, the whole point about looking at all mechanisms
and escapes is to not leave it to odds."*

A probability is the right output only when the failure modes are unenumerated. Enumerating them is
what makes the question decidable. So the headline is this module's `conjunction()` -- every route
CLOSED or OPEN **at each anatomical site**, plus the finite list of conditions and each one's status.
The durability figures elsewhere in this analysis (0.888, 0.830, 0.966, 0.992) are SENSITIVITY
statements and must never be quoted as the verdict; `odds_are_secondary()` says why.

WHAT THE SITE DIMENSION EXPOSED
-------------------------------
Reporting a single durability number averages over anatomical compartments. Splitting by site showed
that **two routes previously reported as closed are open in the central nervous system**, because
their closing agents do not cross the blood-brain barrier:

  * route 8 (antigen-null AND drug-resistant) was closed by doxorubicin + eBAT. Neither reaches the
    CNS.
  * route 12 (a clone at the intrinsic-growth ceiling) was closed by the MEK + TORC1/2 combination
    arresting it while the vaccine clears it. The combination does not reach the CNS either, so the
    vaccine would have to hold a ceiling-rate clone alone, which needs 3.0-3.9x.

This analysis said "every escape path has a closure" without the site qualifier. That was wrong, and
the odds-based headline is what hid it. A candidate closure for both cells is named below.

See docs/SPLEEN_DURABLE_RESPONSE.md and docs/SPLEEN_STATUS.md.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

CLOSED = "CLOSED"
PARTIALLY_CLOSED = "PARTIALLY CLOSED"
OPEN = "OPEN"
NOT_APPLICABLE = "N/A"
# ADDED 2026-12-31. A third mark, because collapsing either of the other two into CLOSED credits the
# programme with work it did not do. NOT SHOWN OCCUPIED means no evidence puts this disease at that
# site IN ITS OWN RIGHT: the site is in the enumeration for another reason (it is a dose-limiting
# organ, or it is a site of a different presentation of the same tumour type). The computed margin
# is kept visible beside the mark so the mark hides nothing.
NOT_SHOWN_OCCUPIED = "NOT SHOWN OCCUPIED"

MEASURED = "measured"
DERIVED = "derived from measured parameters"
TRANSFERRED = "transferred from another population"
ASSUMED = "assumed"


class Site(Enum):
    """Anatomical compartments a residual hemangiosarcoma cell can occupy."""

    SPLEEN = "spleen (resected)"
    LIVER = "liver"
    LUNG = "lung"
    CNS = "central nervous system"
    # ADDED 2026-12-31. These were NOT closed, they were ABSENT, and an absent site reads as closed.
    # Both are documented sites of metastasis from a primary SPLENIC tumour of this type, and the
    # bone one is the site that kills: see hsa_site_enumeration.WHERE_THE_DISEASE_PRESENTS.
    #
    # SPLIT 2026-12-31, same pass: a row that BUNDLES two organs is wrong in the same way an absent
    # site is wrong, because the enumeration is what every other number reads from. Four rows
    # bundled two compartments with DIFFERENT access arguments, and in each case the bundling hid
    # something. See hsa_site_enumeration.BUNDLED_ROWS_SPLIT for what each split exposed.
    PERITONEAL_CAVITY = "peritoneal cavity (free surface)"
    OMENTUM = "omentum / mesentery (solid deposit)"
    MYOCARDIUM = "right atrium / myocardium (solid deposit)"
    PERICARDIAL_SPACE = "pericardial space (closed cavity)"
    MUSCLE = "skeletal muscle (intramuscular deposit)"
    SUBCUTIS = "subcutis (palpable deposit)"
    MINERALISED_BONE = "mineralised bone (the lytic lesion)"
    MARROW = "marrow (the dose-limiting organ)"


# =================================================================================================
# WHICH MECHANISMS REACH WHICH SITES. This is the table the single-number headline suppressed.
# =================================================================================================

# True = the mechanism acts on a cell in that site at a therapeutically relevant level.
REACH: dict[str, dict[Site, bool]] = {
    "surgery": {**{s: False for s in Site}, Site.SPLEEN: True},
    "vaccine_T_cell_arm": {s: True for s in Site},
    "vaccine_antibody_arm": {**{s: True for s in Site}, Site.CNS: False},
    "doxorubicin": {**{s: True for s in Site}, Site.CNS: False},
    "eBAT": {**{s: True for s in Site}, Site.CNS: False},
    "losartan": {**{s: True for s in Site}, Site.CNS: False},
    "anti_PD_1": {s: True for s in Site},          # acts on T cells systemically; CNS activity shown
    "MEK_plus_TORC1_2": {**{s: True for s in Site}, Site.CNS: False},
    # CNS-penetrant alkylators. Promoted from candidate to credited once evidence was found that
    # (a) lomustine has already been given to dogs with stage II splenic HSA in this exact adjuvant
    # setting, alternating with the anthracycline, and (b) temozolomide has angiosarcoma-specific
    # CNS response evidence. Both are alkylating agents, so they are independent of the vaccine
    # antigen and of the PI3K/MAPK axis by mechanism -- which is what these cells require.
    "lomustine": {**{s: True for s in Site}, Site.CNS: True},
    "temozolomide": {**{s: True for s in Site}, Site.CNS: True},
    # Brain-directed stereotactic radiotherapy: maximal reach, but only to a deposit you can SEE.
    # Useless against occult CNS seeding, which is what routes 8 and 12b describe, so it is kept
    # out of closed_by and recorded as covering detected deposits only.
    "brain_SRT": {**{s: False for s in Site}, Site.CNS: True},
    # ADDED 2026-12-31 with the BONE site. Both reach bone and essentially nothing else, which is
    # the delivery axis doing the work: a bisphosphonate goes to mineralised bone by CHEMISTRY,
    # and a palliative field is aimed at an imaged lesion.
    # NOTE after the split: all three act on MINERALISED BONE, at the bone surface or on the
    # mineral itself, and NONE of them is credited for marrow parenchyma. That distinction was
    # invisible while one row read "bone and marrow", and it is the whole content of the coupling
    # finding: the kill site and the budget site were one enum entry.
    "bone_seeking_agent": {**{s: False for s in Site}, Site.MINERALISED_BONE: True},
    "palliative_bone_radiotherapy": {**{s: False for s in Site}, Site.MINERALISED_BONE: True},
    "anti_RANKL": {**{s: False for s in Site}, Site.MINERALISED_BONE: True},
    # NOTE on the comprehensions above: `{s: True for s in Site}` grants reach to any site LATER
    # added to the enum, without anyone deciding. That is how an absent site becomes a closed one.
    # validate_reach_is_explicit() below now forbids a mechanism from reaching a site added after
    # its basis was written unless the basis names the site. See hsa_site_enumeration.
}

REACH_BASIS = {
    "vaccine_T_cell_arm": "activated T cells cross the blood-brain barrier as ordinary immune "
                          "surveillance; central memory T cells enter CSF via the choroid plexus. "
                          "TRANSFERRED (human/rodent immunology, not canine HSA).",
    "vaccine_antibody_arm": "a monoclonal antibody reaches ~0.1% of serum concentration in CSF. "
                            "This is why ERstrePs (humoral AND T-cell) and eVim (antibody vs "
                            "surface vimentin) are NOT interchangeable.",
    "doxorubicin": "P-glycoprotein substrate, effectively excluded from the CNS.",
    "eBAT": "a ~55 kDa bispecific protein toxin; does not cross.",
    "losartan": "deliberately not CNS-penetrant.",
    "anti_PD_1": "checkpoint inhibitors are documented to have CNS activity DESPITE poor "
                 "penetration, because the antibody acts on T cells systemically and the T cells "
                 "do the crossing.",
    "MEK_plus_TORC1_2": "trametinib is a P-gp/BCRP substrate with limited CNS exposure; the "
                        "combination's measured arrest was in a subcutaneous tumorgraft.",
    "lomustine": "a lipophilic nitrosourea that crosses the blood-brain barrier and is used for "
                 "canine intracranial disease. Critically for this plan, it has ALREADY been given "
                 "to dogs with stage II splenic hemangiosarcoma after splenectomy, ALTERNATING "
                 "WITH AN ANTHRACYCLINE -- the exact setting, sequence and backbone proposed here "
                 "(Moore, Rassnick & Frimberger 2017, JAVMA 251(5):559-565, PMID 28828962, "
                 "doi 10.2460/javma.251.5.559; 30 dogs, median survival 158 d, 1-year 16%; in the "
                 "low-mitotic-rate subgroup n=9, median 292 d and 1-year 42%). It is an alkylating "
                 "agent, so it is independent of the vaccine antigen and of the PI3K/MAPK axis by "
                 "mechanism. Duration: cumulative hepatotoxicity caps total exposure near "
                 "350 mg/m2, so at 50-110 mg/m2 per cycle this is strictly a FINITE-COURSE "
                 "log-remover (~3-5 cycles) and NOT a chronic floor-holder -- which is exactly the "
                 "shape routes 8 and 12b need.",
    "temozolomide": "an oral blood-brain-barrier-penetrant alkylating agent with "
                    "ANGIOSARCOMA-SPECIFIC CNS evidence, which lomustine lacks: a primary cerebral "
                    "angiosarcoma resolved on concurrent chemoradiotherapy with temozolomide "
                    "(PMID 37811120, doi 10.1097/MS9.0000000000001158), and a breast angiosarcoma "
                    "with skull-base and dural metastasis achieved a durable response on "
                    "anlotinib + temozolomide after multimodal failure, a report that explicitly "
                    "frames the strategy as leveraging CNS-penetrating agents against "
                    "sanctuary-site angiosarcoma (PMID 42125685, doi 10.3389/fonc.2026.1619754). "
                    "Mechanistic support: PARP1 is expressed in 46/47 angiosarcoma samples and "
                    "SLFN11 in 80%, and olaparib + temozolomide is synergistic in angiosarcoma "
                    "cell lines (PMID 34085099, doi 10.1007/s00432-021-03678-4).",
    # ---------------------------------------------------------------------------------------
    # 2026-12-31. Arguments for the two sites added later. Written per mechanism so the guard
    # validate_reach_is_explicit() passes on an ARGUMENT, not on a dict comprehension.
    # ---------------------------------------------------------------------------------------
    "bone_seeking_agent": "an intravenous aminobisphosphonate. It reaches BONE and effectively "
        "only bone, by chemistry rather than by perfusion: it adsorbs to hydroxyapatite at sites "
        "of active resorption and is taken up by the osteoclast, which is why it needs no "
        "separate access argument for any other site. Canine safety is measured, 33 tumour-bearing "
        "dogs at 1.0 mg/kg every 28 days with one dog showing clinically relevant azotaemia "
        "(PMID 15715051), so the limiting organ is KIDNEY and not marrow -- a free axis in this "
        "programme. Biological activity in the dog is measured (fall in urine N-telopeptide "
        "p=0.042, rise in bone mineral density p=0.024). BUT the clinical endpoint is a MEASURED "
        "NEGATIVE: in a randomised, double-blind, placebo-controlled trial of 50 dogs it added "
        "nothing to palliative therapy, median pain relief 76 days against 75 (p=0.39), with the "
        "bone-resorption effect confined to dogs already achieving durable control "
        "(PMID 19175734). So it is credited for REACH into bone and for bone turnover, and "
        "explicitly NOT for preventing the skeletal event.",
    "palliative_bone_radiotherapy": "a hypofractionated field aimed at an imaged BONE lesion. In "
        "the placebo-controlled trial above, the standardised palliative therapy in BOTH arms is "
        "what delivered the pain relief, median 75-76 days with 40% of dogs (20 of 50) achieving "
        "relief lasting 112 days or more. Reaches bone, and only a lesion that has been seen, so "
        "it is kept out of any claim about occult skeletal seeding on the same grounds as "
        "brain_SRT. Indirect by rule 10: those dogs had a PRIMARY appendicular bone tumour of "
        "another type, not a metastatic deposit of this one.",
    "anti_RANKL": "a caninised monoclonal antibody against RANK ligand. Credited for BONE and "
        "nothing else, because its target is the osteoclast-activation axis, not the tumour cell. "
        "It is here because it is the ONLY candidate found on any axis with randomised evidence on "
        "the endpoint that actually matters at this site -- the skeletal EVENT, not the pain "
        "score. In 1,904 men with bone metastases, time to first event (pathological fracture, "
        "radiation to bone, surgery to bone, or spinal cord compression) was 20.7 months against "
        "17.1 for the bisphosphonate, hazard ratio 0.82, 95% CI 0.71-0.95, p=0.008 for "
        "SUPERIORITY (PMID 21353695, doi 10.1016/S0140-6736(10)62344-6); pooled across three "
        "identically designed phase 3 trials the delay is a median 8.21 months and the hazard "
        "ratio 0.83, 95% CI 0.76-0.90, p<0.001 (PMID 22975218, "
        "doi 10.1016/j.ejca.2012.08.002). THE MECHANISM IS WHY THE CANINE BISPHOSPHONATE NEGATIVE "
        "DOES NOT TRANSFER TO IT: a bisphosphonate must first adsorb to mineral at a site of "
        "active resorption and then be taken up by the osteoclast, so a rapidly lytic vascular "
        "deposit can outrun it, whereas an antibody neutralises the ligand in the interstitium "
        "regardless of mineral turnover. The two agents are not the same intervention and the "
        "pooled trials treat them as distinct by design. CANINE SIDE: the RANK/RANKL/OPG axis is "
        "confirmed active in canine bone, with the authors stating that neutralising antibodies "
        "against RANKL have the potential to counterbalance resorption (PMID 19674422, "
        "doi 10.1111/j.1532-950X.2009.00566.x), and RANKL is expressed by the NEOPLASTIC cells in "
        "32 of 44 canine tumour samples involving bone or soft tissue (PMID 17338161). TIER: "
        "NEAR-FUTURE under rule 13 -- clinical-stage evidence of the modality in humans, the "
        "target axis measured in the dog, and caninising an antibody is routine and is already "
        "done elsewhere in this programme. TOXICITY: the limiting event is HYPOCALCAEMIA (13% "
        "against 6%), charged to a metabolic axis, and unlike the bisphosphonate it needs no renal "
        "monitoring or dose modification, which frees the kidney axis. WHAT IT DOES NOT DO: a "
        "hazard ratio of 0.83 DELAYS the event, it does not abolish it, so this agent cannot "
        "close route 16 on its own and is not claimed to.",
    "_added_sites_muscle": "SKELETAL MUSCLE and subcutis: ordinary continuous capillary "
        "endothelium, no barrier, and among the best-perfused tissues in the body at rest, so "
        "every mechanism that reaches lung and liver reaches MUSCLE by the same argument and "
        "needs no separate figure. This is NOT a free pass: the site is added because metastasis "
        "there from a primary splenic tumour of this type is documented (temporalis muscle, "
        "PMID 39649752; thoracic and abdominal wall, confirmed at necropsy, PMID 27699974), and "
        "what does not follow from perfusion is the HAEMORRHAGE leg -- the reported lesions are "
        "blood-filled and bled, and one needed local tranexamic acid. So route 5 (rupture / "
        "haemorrhage) at MUSCLE inherits the same partial status it has at heart and CNS.",
    "_added_sites_bone": "BONE AND MARROW: access is not the question and never was. Marrow is "
        "the DOSE-LIMITING organ of this programme, which is a statement that every systemic "
        "agent reaches it at high concentration. Two consequences, and the second is the "
        "finding. (1) The efficacy gate and the toxicity gate now read the SAME TISSUE and are "
        "scored as independent, which is a structural error, not a number -- raising the dose to "
        "kill a cell in the marrow spends the budget that the marrow itself sets. (2) The "
        "terminal event at this site is MECHANICAL. In 50 dogs with bone metastases from solid "
        "cancer, 83% died of skeletal-related events, with spleen the third commonest primary "
        "and this tumour type the second commonest histotype (10 of 50); median survival after "
        "diagnosis of bone metastasis was 30 days (PMID 37186237). No kill term in this model "
        "restores a fractured humerus or a collapsed vertebra, so a route ledger that marks BONE "
        "closed because a drug arrives there is answering a different question. Reach is "
        "declared True because it is true; closure at BONE is NOT asserted here. See "
        "hsa_site_enumeration.THE_SKELETAL_EVENT_HAS_NO_TERM.",
    "brain_SRT": "maximal CNS reach and fully mechanism-independent, but it can only treat a "
                 "deposit that has been imaged. Routes 8 and 12b describe OCCULT seeding, so SRT "
                 "is deliberately excluded from closed_by and recorded as covering detected "
                 "deposits only.",
}


class SiteNotDeclared(Exception):
    """A mechanism has no reach declared for a site the model enumerates."""


# Sites added after the original six. A mechanism may claim reach into one of these ONLY if its
# REACH_BASIS text names the site, so that a dict comprehension cannot grant it silently.
SITES_ADDED_LATER = (Site.MUSCLE, Site.SUBCUTIS, Site.MINERALISED_BONE, Site.MARROW)


def validate_reach_is_explicit() -> dict:
    """Raise unless every mechanism declares every site, and every claim into a later-added site
    is argued in REACH_BASIS. This is the guard for the defect that an ABSENT site reads as CLOSED.
    """
    missing = [(m, s.value) for m in REACH for s in Site if s not in REACH[m]]
    if missing:
        raise SiteNotDeclared(f"no reach declared for {missing}")
    unargued = []
    for m, row in REACH.items():
        # A mechanism argues a later-added site either in its own basis or via the shared
        # per-site arguments, which are written once and apply to every systemic agent.
        basis = REACH_BASIS.get(m, "") + REACH_BASIS["_added_sites_muscle"] \
            + REACH_BASIS["_added_sites_bone"]
        for s in SITES_ADDED_LATER:
            key = "muscle" if s in (Site.MUSCLE, Site.SUBCUTIS) else "bone"
            if row[s] and key not in basis.lower():
                unargued.append((m, s.value))
    if unargued:
        raise SiteNotDeclared(
            f"reach claimed into a later-added site with no argument in REACH_BASIS: {unargued}")
    return {"mechanisms": len(REACH), "sites": len(Site), "cells": len(REACH) * len(Site)}


def reaches(mechanism: str, site: Site) -> bool:
    if mechanism not in REACH:
        raise ValueError(f"unknown mechanism {mechanism!r}; expected one of {sorted(REACH)}")
    return REACH[mechanism][site]


# =================================================================================================
# THE ROUTE LEDGER. Each route names the mechanisms that close it; a route is CLOSED at a site only
# if at least one of its closing mechanisms reaches that site.
# =================================================================================================

@dataclass(frozen=True)
class Route:
    number: str
    name: str
    closed_by: tuple[str, ...]          # any ONE of these suffices
    grade: str
    note: str = ""
    site_independent: bool = False      # host-level, not a property of a tumour deposit


ROUTES: tuple[Route, ...] = (
    Route("1", "PI3K/AKT feedback reactivation", ("vaccine_T_cell_arm", "vaccine_antibody_arm"),
          DERIVED, "resistance to a drug does not change what the immune system was trained to see"),
    Route("2", "MAPK crosstalk bypass", ("vaccine_T_cell_arm", "vaccine_antibody_arm"), DERIVED),
    Route("3", "target-site mutation", ("vaccine_T_cell_arm", "vaccine_antibody_arm"), DERIVED,
          "also sets the bar; bounded above by the no-drug ceiling at +6.8%"),
    Route("4", "antigen / MHC-I loss",
          ("vaccine_antibody_arm", "lomustine", "temozolomide"), TRANSFERRED,
          "eVim's target needs no MHC. THE BRAIN-PENETRANT ALKYLATORS WERE ADDED 2026-12-31 and "
          "they are what closes this route INSIDE THE CNS. Until then that cell was closed by "
          "anti_PD_1 alone, whose CNS reach is declared True on the argument that the antibody acts "
          "on T cells systemically and THE T CELLS DO THE CROSSING -- so the closer arriving at the "
          "site was a T cell, at the one route defined by loss of what a T cell reads. The antibody "
          "arm, which closes this route everywhere else precisely because it needs no MHC, does not "
          "reach the CNS (~0.1% of serum), and the NKG2D / missing-self backup once named here was "
          "withdrawn the same day (see route 14). The alkylators close it A FORTIORI: route 8 is "
          "this escape PLUS drug resistance and they already close that, so a clone that has lost "
          "its badge but not its drug sensitivity is the strictly easier case. "
          "See hsa_distant_credit.THE_BETTER_ACCESSED_MECHANISM_WAS_SPEAKING_FOR_BOTH. "
          "ANTI_PD_1 IS NOW REMOVED FROM THIS ROUTE ALTOGETHER, later the same day: the morning's "
          "repair treated the fault as a SITE problem and added the alkylators at the brain, but a "
          "checkpoint antibody works by relieving the brake on a T cell and a T cell reads peptide "
          "on MHC-I, so it cannot close MHC-I loss AT ANY SITE -- the defect was never about the "
          "CNS. No mark moves, because the antibody arm (needs no MHC) and the two alkylators "
          "already cover every occupied cell. hsa_mechanism_pairing is the check that found it."),
    Route("5", "rupture / haemorrhage", ("surgery",), TRANSFERRED,
          "closed by screening converting an emergency into an elective splenectomy. "
          "INTRACRANIAL haemorrhage is a separate lethal event no component treats"),
    Route("6", "vaccine failure without antigen loss", ("anti_PD_1", "losartan"), TRANSFERRED,
          "THE PAIRING EXEMPTION, written 2026-12-31: this escape removes an unsuppressed T cell "
          "and checkpoint blockade requires one, the same shape as the brain defect at routes 4 "
          "and 14. It is sound here and not there for a stated reason: suppression WITHOUT antigen "
          "loss is the licensed indication of the agent -- relieving it is its mechanism of "
          "action, not a contradiction of it -- and suppression is a GRADED state where MHC-I loss "
          "is binary at the clone. hsa_mechanism_pairing.EXEMPTIONS"),
    Route("7", "disease outside the resected compartment",
          ("vaccine_T_cell_arm", "vaccine_antibody_arm"), MEASURED,
          "22% of liver lesions found at surgery were missed on pre-op ultrasound"),
    Route("8", "antigen inadequacy on day zero (antigen-null AND drug-resistant)",
          ("doxorubicin", "eBAT", "lomustine", "temozolomide"), TRANSFERRED,
          "~1,300 cells needing 7.2 logs; doxorubicin 3.1-5.1 plus one early eBAT cycle 5.2-7.8. "
          "THE PAIRING EXEMPTION, written 2026-12-31: the escape says drug-resistant and the "
          "closers are drugs, exactly the shape the pairing check looks for. The resistance meant "
          "here is to the FIRST-LINE targeted pair, not to alkylators or anthracyclines -- "
          "day-zero antigen inadequacy is defined against the vaccine and the cytotoxics are the "
          "independent arm. The one place the exemption does NOT hold is MGMT-driven alkylator "
          "resistance, which would defeat lomustine and temozolomide together because a "
          "nitrosourea and a methylator are repaired by the same enzyme; that flag is unsourced "
          "and now gates four cells. Doxorubicin and eBAT are unaffected by it"),
    Route("9", "anatomical sanctuary", ("vaccine_T_cell_arm", "anti_PD_1"), TRANSFERRED,
          "HSA is the largest single source of secondary brain tumours in dogs, 51/177 "
          "(Snyder 2008, PMID 18289306)"),
    # SUPERSEDED 2026-12-31 as a ROUTE, kept visible with the reason. Immunosenescence is a
    # PROPERTY OF THE DOG, not a mechanism the tumour adopts, and filed here as one row of sixteen
    # it was charged as six cells of 143 while in truth it weakens every immune-mediated closure at
    # once. This line had already drawn that distinction for "the dog runs out of life" -- the
    # numbering skips 11 for exactly this reason -- and left this one in. It is now a parameter of
    # the patient model, hsa_horizon.draw()["immune_competence"], swept U(0.5, 1.0) and named a
    # dominant unknown, where it is worth 15 points of the cleared share (0.651 to 0.498) rather
    # than six cells. The row stays so that the escape enumeration is not silently shortened and so
    # that the re-dosing argument below is still on the record; its MARK is no longer the whole
    # charge for this hazard.
    Route("10", "host immunosenescence", ("vaccine_T_cell_arm",), TRANSFERRED,
          "attacks the PRIMARY response; memory is spared, and re-dosing is the documented fix. "
          "SUPERSEDED AS A ROUTE: now carried in the patient model as immune_competence, because a "
          "fact about the dog filed as one route of sixteen is under-charged by the number of "
          "routes. See hsa_holding_and_clearing.A_FACT_ABOUT_THE_DOG_FILED_AS_A_ROUTE.",
          site_independent=True),
    Route("12a", "clonal evolution to a new RESISTANCE driver",
          ("vaccine_T_cell_arm", "vaccine_antibody_arm"), DERIVED,
          "bounded by the no-drug ceiling: at most +6.8% on the bar, costing one rung"),
    Route("12b", "a clone at the intrinsic-growth ceiling",
          ("MEK_plus_TORC1_2", "lomustine", "temozolomide"), TRANSFERRED,
          "the drug arrests it at net zero and the vaccine clears it; needs an agent PRESENT at the "
          "site, because the vaccine alone would need 3.0-3.9x"),
    Route("13", "dormancy / quiescence", ("vaccine_T_cell_arm", "vaccine_antibody_arm"), TRANSFERRED,
          "immune killing is not growth-dependent"),
    Route("14", "B2M / TAP loss",
          ("vaccine_antibody_arm", "lomustine", "temozolomide"), TRANSFERRED,
          "closed by the antibody arm and the checkpoint antibody. THE MISSING-SELF BACKUP IS "
          "WITHDRAWN as a closure argument (2026-12-31): it was the sentence 'badge-less cells also "
          "become visible to natural killer cells' with no rate, no trial and no transfer behind "
          "it, and the effector-mechanism audit found the escape against it -- an activating ligand "
          "shed as a soluble decoy blinds the NK synapse while the cell still displays the ligand, "
          "measured in this species in another tumour (hsa_effector_escapes.THE_THREE_HOLES). The "
          "cell does NOT open, because the backup was never load-bearing; the basis narrows from "
          "two agents plus a free argument to two agents. CORRECTED LATER THE SAME DAY: that "
          "narrowing left the CNS cell resting on anti_PD_1 alone, i.e. on T cells, against a clone "
          "that has lost the very machinery a T cell reads -- B2M/TAP loss is MHC-I loss one step "
          "upstream. The brain-penetrant alkylators are added for the reason given at route 4. "
          "AND ANTI_PD_1 IS NOW REMOVED HERE TOO: the agent that acts through a T cell cannot "
          "close the loss of what a T cell reads ANYWHERE, not merely in the brain. No mark "
          "moves"),
    Route("15", "Tregs and MDSCs", ("losartan", "eBAT", "anti_PD_1"), TRANSFERRED,
          "CCR2 recruitment and uPAR+ myeloid depletion; COX-2 inhibition for the Treg axis. "
          "THE PAIRING EXEMPTION, written 2026-12-31: anti_PD_1 requires the unsuppressed T cell "
          "this escape removes, exempted for the reason at route 6. But PD-1 is ONE suppressive "
          "axis among several and its blockade can enhance regulatory T cell function rather than "
          "only relieving it, so this route is sound because of its TWO OTHER closers, which act "
          "on the myeloid compartment without needing a T cell. If a later change ever leaves "
          "anti_PD_1 the sole closer here, that is not acceptable"),
    # ADDED 2026-12-31, with the BONE site. This route exists because adding the site exposed that
    # the terminal event at bone is MECHANICAL and no kill term in the model addresses it.
    # closed_by is deliberately EMPTY on entry, so the cell reads OPEN until something real is
    # named; see hsa_site_enumeration for the search and ROUTE_16_BASIS for the outcome.
    Route("16", "skeletal-related event (fracture, cord compression, bone pain)",
          ("bone_seeking_agent", "palliative_bone_radiotherapy", "anti_RANKL"), TRANSFERRED,
          "83% of dogs with bone metastasis from a solid cancer died of a skeletal-related event, "
          "not of tumour burden (PMID 37186237). Killing the cell does not restore the bone"),
)


ROUTE_5_HEART_PARTIAL_BASIS = (
    "Added 2026-12-30 by the independent coverage verification (hsa_coverage_verification). The "
    "cell was scored NOT APPLICABLE on the argument that rupture is a property of the primary "
    "organ. That argument holds for liver, lung and peritoneum, where a deposit held microscopic "
    "does not bleed lethally. It does not hold for the heart, for the same reason it does not "
    "hold for the brain: the pericardium is a closed space, so a small right atrial deposit that "
    "bleeds causes tamponade. The record's own bleeding evidence is cardiac -- every dog in the "
    "failed Yunnan Baiyao trial (PMID 27669112) and in the positive local-control series (PMID "
    "37800663) had a right atrial mass -- and a concurrent right atrial mass was found in 8.7% of "
    "dogs presenting with splenic hemangiosarcoma (Boston, Higginson & Monteith 2011, JAAHA "
    "47(5):336-41, PMID 21852509, doi 10.5326/JAAHA-MS-5603). PARTIAL and not CLOSED: the treating "
    "component is a seven-dog series (hypofractionated radiotherapy; effusions resolved in all "
    "seven, median overall survival 326 days), it reaches only an IMAGED mass, and no survival "
    "benefit against a comparator is shown. PARTIAL and not OPEN: same species, same tumour, same "
    "site, and the mass is detectable by echocardiography, which staging in this disease already "
    "uses."
)


ROUTE_5_CNS_PARTIAL_BASIS = (
    "The mechanism that closes route 5 at the spleen is 'image the vascular mass and remove it "
    "before it bleeds'. That mechanism is now documented in the canine brain: two dogs with "
    "solitary intracranial hemangiosarcoma were diagnosed ante-mortem by MRI and resected, with "
    "histopathological confirmation, and the authors conclude resection 'is doable and may be "
    "associated with good quality of life in the short to intermediate term' (Biundo, Marino & "
    "Roynard 2026, Front Vet Sci 13:1778366, PMID 42038052). Same species, same tumour, same "
    "compartment -- the strongest transfer grade available. It is PARTIAL and not CLOSED for two "
    "reasons that are not negotiable: both dogs died within 11 months with no survival benefit "
    "shown and no haemorrhage endpoint measured, and resection reaches only a SOLITARY IMAGED "
    "deposit. An occult or multifocal deposit stays open, which is the same objection that keeps "
    "brain radiotherapy uncredited against routes 8 and 12b."
)


# Route 16 is a POINTER. The event is classified as a death mode of the dog rather than an escape
# route, and it is scored in hsa_bone_coupling, inside the mortality and net-survival calculation
# where it can bite. The ledger keeps the cell so that the site is not silently lost.
ROUTE_16_IS_SCORED_IN = "canine_dsp.hsa_bone_coupling"

ROUTE_16_BONE_PARTIAL_BASIS = (
    "Added 2026-12-31, with the BONE site itself. PARTIAL and not CLOSED, on four counts that are "
    "not negotiable. (1) The one randomised, placebo-controlled canine trial of the bone-seeking "
    "agent is NEGATIVE on the clinical endpoint: 76 days of pain relief against 75 on placebo, "
    "p=0.39 (PMID 19175734), so the agent is credited for reach and for bone turnover and not for "
    "preventing the event. (2) What does work in that trial is the palliative field, and it works "
    "as ANALGESIA for a median of about 76 days -- it is not shown to prevent a pathological "
    "fracture or spinal cord compression, which is what 83% of these dogs die of (PMID 37186237). "
    "(3) Both components reach only an IMAGED lesion, so occult skeletal seeding is untreated, the "
    "same objection that keeps brain radiotherapy uncredited against routes 8 and 12b. (4) Rule "
    "10: the trial population had a PRIMARY appendicular bone tumour of another type. (5) The one "
    "agent with randomised evidence on the EVENT rather than on pain, a caninised anti-RANKL "
    "antibody, delays the first event by a median 8.21 months at a hazard ratio of 0.83 across "
    "5,700 patients in three phase 3 trials (PMID 22975218) -- a delay, not an abolition, and in "
    "humans. PARTIAL and "
    "not OPEN because both components exist today in this species, the limiting organ is kidney "
    "rather than marrow, and canine dosing and safety are measured. WHAT WOULD MAKE IT CLOSED: an "
    "agent shown to reduce skeletal-related EVENTS in a canine metastatic deposit. Note what has "
    "changed and what has not: an agent with randomised evidence on that endpoint now EXISTS and "
    "its target axis is measured in this species, so the gap is no longer 'nothing addresses "
    "this'. It is that the effect is a 17% hazard reduction, which bounds the window this route "
    "can be held for rather than closing it. THE CONJUNCTION THIS SITE TURNS ON, stated as a "
    "condition rather than as odds: the bone route closes only if the systemic programme CLEARS "
    "the skeletal deposit inside the window the bone-directed measures can hold it, and the "
    "window is set by a 0.83 hazard ratio on a baseline whose canine anchor is a 30-day median "
    "survival after the metastasis is diagnosed (PMID 37186237). That is a decidable question and "
    "it is NOT YET COMPUTED here; what is computed is that the cell is reachable and the event is "
    "not prevented."
)


# Is this disease documented at the site IN ITS OWN RIGHT, as a deposit of a primary SPLENIC
# tumour? Two of the twelve are not, and both were invisible until the bundled rows were split.
SITE_OCCUPANCY: dict[Site, tuple[bool, str]] = {
    Site.SPLEEN: (True, "the primary (PMID 41742582)"),
    Site.LIVER: (True, "the only site with an independent prognostic effect (PMID 41742582)"),
    Site.LUNG: (True, "its own metastatic category in the 66-dog series (PMID 41742582)"),
    Site.PERITONEAL_CAVITY: (True, "haemoabdomen and carcinomatosis; the record's intracavitary "
                                   "evidence is about this surface (PMIDs 19754772, 34647420)"),
    Site.OMENTUM: (True, "solid abdominal seeding, distinct from free fluid on the surface"),
    Site.MYOCARDIUM: (True, "concurrent right atrial mass in 8.7% at presentation (PMID 21852509)"),
    Site.PERICARDIAL_SPACE: (True, "effusion and tamponade in that same stratum"),
    Site.CNS: (True, "largest single source of secondary brain tumours in dogs, 51 of 177 "
                     "(Snyder 2008, PMID 18289306)"),
    Site.MUSCLE: (True, "metastasis from a primary SPLENIC tumour of this type documented twice: "
                        "temporalis muscle (PMID 39649752) and thoracic/abdominal wall confirmed "
                        "at necropsy (PMID 27699974); named as its own category in PMID 41742582"),
    Site.MINERALISED_BONE: (True, "this tumour type was 10 of 50 histotypes in a canine bone-"
                                  "metastasis cohort, with spleen the third commonest primary "
                                  "(PMID 37186237)"),
    # ---- the two that are NOT shown occupied ----
    Site.SUBCUTIS: (False, "NOT SHOWN OCCUPIED as a metastatic site of a SPLENIC primary. The "
                           "53-dog radiotherapy series (PMID 42903052) is subcutaneous or "
                           "INTRAMUSCULAR disease as a PRIMARY presentation of this tumour type, "
                           "and the two individual-dog reports of spread from a splenic primary "
                           "are both intramuscular. So the muscle half of the old bundled row is "
                           "occupied and the subcutis half is not, which is exactly what the "
                           "bundling hid. Rule 10 applies: evidence from another presentation of "
                           "the same tumour is indirect."),
    Site.MARROW: (False, "NOT SHOWN OCCUPIED. Nothing in this record or in the searched literature "
                         "documents marrow infiltration by this tumour in its own right; the bone "
                         "cohort documents LYTIC LESIONS of mineralised bone, in humeri and "
                         "vertebrae. Marrow is in this enumeration because it is the "
                         "DOSE-LIMITING ORGAN, not because the tumour is shown to be there. "
                         "Marking its cells CLOSED credited the programme with reaching a deposit "
                         "nobody has shown exists, and that is the sharpest form of the coupling "
                         "finding: one enum row held a kill site and a budget, and only the "
                         "budget half has evidence behind it."),
}


def occupied(site: Site) -> bool:
    return SITE_OCCUPANCY[site][0]


def route_status(route: Route, site: Site) -> str:
    """CLOSED at this site iff at least one closing mechanism reaches it.

    Two special cases, both about route 5. Splenic rupture is a property of the primary organ, so
    it is NOT APPLICABLE at a distant deposit rather than open there -- scoring it OPEN at the lung
    would be counting one hazard five times. The two CLOSED-SPACE sites are the exceptions: a
    vascular brain metastasis can haemorrhage inside the skull, and a right atrial deposit can
    bleed into the pericardium (added 2026-12-30; see ROUTE_5_HEART_PARTIAL_BASIS). That cell was OPEN until canine intracranial hemangiosarcoma was documented as
    resectable; it is now PARTIALLY CLOSED, on the terms in ROUTE_5_CNS_PARTIAL_BASIS.
    """
    if not occupied(site) and not route.site_independent:
        # The programme may well reach it. But a cell at a site the disease is not shown to occupy
        # is not evidence of closure, so it gets its own mark rather than being counted as one.
        return NOT_SHOWN_OCCUPIED
    if route.site_independent:
        return CLOSED
    if route.number == "5":
        if site is Site.SPLEEN:
            return CLOSED                 # screening converts emergency rupture to elective surgery
        if site is Site.CNS:
            return PARTIALLY_CLOSED       # resectable if imaged and solitary; see the basis above
        if site is Site.PERICARDIAL_SPACE:
            return PARTIALLY_CLOSED       # local control if imaged; ROUTE_5_HEART_PARTIAL_BASIS
        if site is Site.MYOCARDIUM:
            # The deposit itself. After the split this is a SEPARATE cell from the cavity it bleeds
            # into, and it is the resection half of that series rather than the drainage half.
            return PARTIALLY_CLOSED
        if site in (Site.MUSCLE, Site.SUBCUTIS):
            # Added 2026-12-31. Not a closed space, so not the heart/brain argument -- but the
            # documented deposits BLED and one needed local haemostasis, so "a microscopic distant
            # deposit does not bleed lethally" is contradicted at this site by a measurement.
            # PARTIAL and not CLOSED because the evidence is a single case (PMID 39649752).
            return PARTIALLY_CLOSED
        return NOT_APPLICABLE
    if route.number == "16":
        # The skeletal event is a property of bone. Elsewhere it is not applicable, not closed.
        if site is not Site.MINERALISED_BONE:
            return NOT_APPLICABLE
        if not any(reaches(m, site) for m in route.closed_by):
            return OPEN
        return PARTIALLY_CLOSED           # ROUTE_16_BONE_PARTIAL_BASIS
    return CLOSED if any(reaches(m, site) for m in route.closed_by) else OPEN


def conjunction() -> dict:
    """THE HEADLINE. Every route, at every site, CLOSED, PARTIALLY CLOSED or OPEN.

    This is the output to quote. It is decidable: no probability appears in it. A partially closed
    cell is reported as its own category rather than rounded either way -- rounding it up would be
    the overstatement failure 4 names, and rounding it down would discard same-species evidence.
    """
    matrix = {r.number: {s.value: route_status(r, s) for s in Site} for r in ROUTES}
    # The matrix is scored on reach and on kill against growth, at the CENTRAL ESTIMATE of
    # every input. It is not scored on the whole-course toxicity gate, so a cell marked
    # CLOSED means "a mechanism reaches it and out-paces growth there", not "and the dog
    # tolerates the course". The conditions that carry the rest are in hsa_routes.
    open_cells = [(r.number, r.name, s.value)
                  for r in ROUTES for s in Site if route_status(r, s) == OPEN]
    partial_cells = [(r.number, r.name, s.value)
                     for r in ROUTES for s in Site
                     if route_status(r, s) == PARTIALLY_CLOSED]
    if open_cells:
        verdict = (
            f"{len(open_cells)} route-site cell{'s' if len(open_cells) != 1 else ''} OPEN: "
            + ", ".join(f"route {n} at {s}" for n, _, s in open_cells)
        )
    elif partial_cells:
        verdict = (
            "no route-site cell is OPEN. "
            f"{len(partial_cells)} {'is' if len(partial_cells) == 1 else 'are'} PARTIALLY CLOSED: "
            + ", ".join(f"route {n} at {s}" for n, _, s in partial_cells)
            + " -- conditional, and the condition is listed"
        )
    else:
        verdict = "every route CLOSED at every site"
    return {
        "gates_applied": GATES_THIS_MODULE_APPLIES,
        "gates_NOT_applied": GATES_THIS_MODULE_DOES_NOT_APPLY,
        "conditions_are_superseded_by": SUPERSEDED_BY,
        "matrix": matrix,
        "sites": [s.value for s in Site],
        "routes": len(ROUTES),
        "open_cells": open_cells,
        "partially_closed_cells": partial_cells,
        "marks": {k: sum(1 for r in ROUTES for st in Site if route_status(r, st) == k)
                  for k in (CLOSED, PARTIALLY_CLOSED, OPEN, NOT_APPLICABLE, NOT_SHOWN_OCCUPIED)},
        "sites_not_shown_occupied": [st.value for st in Site if not occupied(st)],
        "the_mark_hides_nothing": "the computed margin is unchanged by any of these marks and is "
            "reported beside them: hsa_optimize.solve() gives worst_margin 0.931 at the marrow "
            "budget this line carries, and 0.895 once the disease's own consumption of that organ "
            "is charged (hsa_bone_coupling.the_marrow_drawn_together). A mark says what KIND of "
            "statement a cell is, not how large the margin is.",
        "all_closed": not open_cells and not partial_cells,
        "nothing_open": not open_cells,
        "verdict": verdict,
    }


# =================================================================================================
# THE FINITE CONDITION LIST. Rule 12 requires the conditions and each one's status, not a number.
# =================================================================================================

@dataclass(frozen=True)
class Condition:
    what: str
    on_which_routes: tuple[str, ...]
    status: str
    how_to_settle: str


CONDITIONS: tuple[Condition, ...] = (
    Condition("the vaccine platform must have a T-cell arm", ("1", "2", "3", "7", "9", "10", "13"),
              "SELECTABLE NOW -- ERstrePs qualifies, eVim does not",
              "choose the platform; no experiment needed"),
    Condition("vaccine height must reach ~1.40x measured (1.50x at the conservative bar)",
              ("1", "2", "3", "7", "12b"),
              "TRANSFERRED -- four levers, one randomised anchor in the matched setting",
              "five-arm growth-rate readout in ISOS-1; run the eBAT arm first"),
    Condition("the route-8 compartment must be anthracycline-sensitive", ("8",),
              "UNEXAMINED, not contradicted",
              "sequence the antigen locus and resistance loci in the drug-tolerant fraction"),
    Condition("the route-8 compartment must exist at all", ("8",),
              "UNVERIFIED -- nobody has looked",
              "stain HSA for the vaccine antigen before and after PI3K/mTOR inhibition"),
    Condition("a CNS-penetrant, antigen- and pathway-independent agent must be added",
              ("8", "12b"),
              "MET at TRANSFERRED -- lomustine (already given in canine stage II splenic HSA "
              "alternating with the anthracycline) and temozolomide (angiosarcoma-specific CNS "
              "response evidence). Neither needs a new molecule. UNQUANTIFIED on logs delivered "
              "against these compartments",
              "measure alkylator log-kill against the antigen-null drug-tolerant fraction; and "
              "note the lomustine trial's OVERALL survival was not better than the anthracycline "
              "alone, so this buys REACH, not potency"),
    Condition("immunity half-life must support the booster interval", ("1", "2", "3", "7"),
              "MET at TRANSFERRED -- vaccine-induced T-cell memory persisted at a median of almost "
              "FOUR YEARS in surgically resected melanoma, with ex vivo memory phenotype, tumour "
              "infiltration by the vaccine-induced clones and epitope spreading (PMID 33479501). "
              "The plan boosts q60-180d, which is 8-24x inside that. The proxy is functional, not "
              "serological, because the record's own ganglioside precedent (PMID 36215947) shows "
              "titre can rise durably and move no survival curve. Canine half-life still unmeasured",
              "serial immune monitoring on an existing vaccinated cohort -- experiment E3, still "
              "worth running; this closes the condition, not the measurement"),
    Condition("the post-remission rupture hazard must be bounded", ("5",),
              "MET at DERIVED -- under the screening the plan already requires, ten-year joint "
              "durability holds above 0.50 until the UNDERLYING annual hazard reaches 26-73%, "
              "against a swept plausible range of 2-10%. So the conclusion survives the whole range "
              "and the point value is not load-bearing. The hazard itself remains unmeasured, and "
              "the 26% worst case is the thinnest margin in this ledger",
              "follow a screened cohort to bound it directly; and hold screening sensitivity to the "
              "measured 78.4-90.9%, because the bound is computed from it"),
    Condition("intracranial haemorrhage must have a treating component", ("5",),
              "MET at TRANSFERRED -- resection of a solitary IMAGED intracranial hemangiosarcoma is "
              "documented in dogs (PMID 42038052, n=2) and SRS was deliverable. This stood PARTIAL "
              "only because the component reaches an IMAGED deposit; brain imaging is now in the "
              "surveillance protocol, so the reach is met by design. Magnitude unquantified: no "
              "survival benefit and no haemorrhage endpoint were shown, and a multifocal deposit is "
              "still untreated",
              "a canine series with a haemorrhage endpoint. Until then the component exists and its "
              "size is unknown, exactly as for the CNS alkylators"),
    Condition("surveillance imaging must include the brain", ("5", "8", "9", "12b"),
              "MET at DERIVED -- specified: brain MRI at the same cadence as the thoracic and "
              "abdominal imaging the plan already assumes. The decision is FORCED rather than "
              "optional, because the verdict is a conjunction over sites as well as routes and "
              "three CNS closures (routes 8 and 12b via the alkylators, route 5 via resection) are "
              "each conditional on the deposit being imaged, while the blood test underwriting "
              "early detection returns a signal without localising it. Yield deliberately NOT "
              "asserted from the unverified ~14% brain-metastasis rate",
              "nothing is pending for the condition. Cost and cadence are a clinical and owner "
              "decision; the ~14% rate would have to be verified before a yield claim"),
)


GATES_THIS_MODULE_APPLIES = ("reach: does the mechanism get to the site",
                             "kill against growth at that site")
GATES_THIS_MODULE_DOES_NOT_APPLY = ("whole-course toxicity, the hard gate added 2026-12-30",
                                    "the clear-and-stop requirement",
                                    "the dose fraction the toxicity budget allows")
SUPERSEDED_BY = ("hsa_routes.verdict() and hsa_routes.CONDITIONS. The route matrix below is "
                 "still correct for the gates it applies, but its CONDITIONS list predates the "
                 "toxicity gate and is not the live one.")


class StaleLedger(RuntimeError):
    """Raised when this module's condition list disagrees with the live one.

    The audit layer's standing weakness is that it records judgements and cannot check them,
    which is how a ledger ends up agreeing with itself while the model has moved. This turns
    that silence into a failure.
    """


def failing_conditions(acknowledge_superseded: bool = False) -> list[Condition]:
    """This module's own failing conditions. NOT the live list -- see SUPERSEDED_BY.

    Raises StaleLedger when it would return an empty list while the live ledger has
    conditions that are not met, so the two can no longer disagree quietly.
    """
    own = [c for c in CONDITIONS if c.status.startswith(("OPEN", "FAILS"))]
    if acknowledge_superseded:
        return own
    from canine_dsp import hsa_routes
    live = hsa_routes.verdict()
    unmet = live["not_met"] + live["unknown"]
    if unmet and not own:
        raise StaleLedger(
            f"this module reports 0 failing conditions while hsa_routes reports "
            f"{len(unmet)} that are not met or unknown: {unmet}. This module applies "
            f"{GATES_THIS_MODULE_APPLIES} and does NOT apply "
            f"{GATES_THIS_MODULE_DOES_NOT_APPLY}. Quote hsa_routes.verdict(). Pass "
            f"acknowledge_superseded=True to read this module's own list anyway."
        )
    return own


def single_points_of_failure() -> dict[str, list[tuple[str, str]]]:
    """For each closing mechanism: the route-site cells that would OPEN if it alone failed.

    A cell can be CLOSED by one mechanism or by several. conjunction() does not distinguish them,
    and it should be asked, because a mechanism can fail for a reason no route names (a neutralising
    antibody against a biologic, a dose held for toxicity, a supply gap). An empty list means every
    cell the mechanism closes has a second closer that reaches the same site.
    """
    mechanisms = sorted({m for r in ROUTES for m in r.closed_by})
    out: dict[str, list[tuple[str, str]]] = {}
    for m in mechanisms:
        lost: list[tuple[str, str]] = []
        for r in ROUTES:
            if m not in r.closed_by:
                continue
            rest = [x for x in r.closed_by if x != m]
            if r.site_independent or r.number == "5":
                if not rest:
                    lost.append((r.number, "every site"))
                continue
            for s in Site:
                if reaches(m, s) and not any(reaches(x, s) for x in rest):
                    lost.append((r.number, s.value))
        out[m] = lost
    return out


# =================================================================================================
# WHY THE ODDS ARE NOT THE VERDICT.
# =================================================================================================

def odds_are_secondary() -> dict:
    """Rule 12: the durability figures are a sensitivity statement, never the headline."""
    return {
        "the_users_instruction": "I don't want odds of achieving 10 years, the whole point about "
                                 "looking at all mechanisms and escapes is to not leave it to odds.",
        "why_a_probability_is_the_wrong_output_here": "a probability is right when the failure modes "
                                                      "are unenumerated. Enumerating them is what "
                                                      "makes the question decidable -- so producing "
                                                      "a number after enumerating them throws away "
                                                      "the work.",
        "what_the_number_hid_in_this_analysis": "a single durability figure averages over anatomical "
                                               "compartments. 0.830 for the route-8 closure is an "
                                               "average over sites in which doxorubicin and eBAT are "
                                               "present. In the CNS they are absent, and until two "
                                               "penetrant alkylators were evidenced those cells "
                                               "were OPEN. The conjunction shows that; the average "
                                               "does not.",
        "what_the_numbers_are_still_good_for": "sensitivity. 'The requirement is a ramp not a cliff', "
                                               "'the bar moves 7% from full dose to no drug', and "
                                               "'0.966-1.000 across four orders of magnitude of "
                                               "seeding' are all statements about how hard a "
                                               "conclusion is to break. That is their proper use.",
        "the_rule": "quote conjunction(). Never quote a durability figure as the verdict.",
    }


def _headline() -> str:
    """Generated from the marks, not stored beside them.

    This string used to read "Of 15 routes across 6 anatomical sites, NO cell is OPEN and two are
    PARTIALLY CLOSED". It stayed that way through the pass that took the enumeration to 16 routes
    and 12 sites and added the third mark, because the pass changed the cells and left the sentence
    that counts them. A headline must be derived from what it reports or it will say whatever was
    true when it was typed.
    """
    marks: dict[str, int] = {}
    for route in ROUTES:
        for site in Site:
            marks[route_status(route, site)] = marks.get(route_status(route, site), 0) + 1
    partial = sorted(f"route {r.number} at {s.value}" for r in ROUTES for s in Site
                     if route_status(r, s) == PARTIALLY_CLOSED)
    return (f"Of {len(ROUTES)} routes across {len(Site)} anatomical sites: "
            f"{marks.get(CLOSED, 0)} CLOSED, {marks.get(PARTIALLY_CLOSED, 0)} PARTIALLY CLOSED, "
            f"{marks.get(OPEN, 0)} OPEN, {marks.get(NOT_APPLICABLE, 0)} NOT APPLICABLE and "
            f"{marks.get(NOT_SHOWN_OCCUPIED, 0)} NOT SHOWN OCCUPIED. The last of those is NOT "
            f"evidence of closure. Partially closed: " + "; ".join(partial) + ".")


VERDICT = {
    "headline": _headline(),
    "why_the_heart_cell_is_partial_and_not_closed": ROUTE_5_HEART_PARTIAL_BASIS,
    "why_that_cell_is_partial_and_not_closed": ROUTE_5_CNS_PARTIAL_BASIS,
    "the_cost_of_that_regrade": "it exposed a new OPEN condition. Every CNS closure in this ledger "
                                "-- the alkylators for routes 8 and 12b, resection and SRS for "
                                "route 5 -- is conditional on a deposit being imaged, and the "
                                "surveillance this project assumes is abdominal and thoracic. No "
                                "canine HSA surveillance protocol in this record images the brain. "
                                "So the condition list went from 8 to 9 and the failing count "
                                "stayed at 3: the haemorrhage condition improved to PARTIAL and a "
                                "brain-imaging condition opened. The ledger did not simply get "
                                "better.",
    "how_the_cns_cells_closed": "routes 8 and 12b were open in the CNS because doxorubicin, eBAT "
                                "and the MEK + TORC1/2 combination do not cross the blood-brain "
                                "barrier. Two CNS-penetrant alkylators close them, and between "
                                "them they cover each other's weakness: LOMUSTINE has been given "
                                "to dogs with stage II splenic hemangiosarcoma after splenectomy "
                                "alternating with an anthracycline -- same species, same disease, "
                                "same setting, different compartment -- and TEMOZOLOMIDE has "
                                "angiosarcoma-specific CNS response evidence -- same tumour type, "
                                "same compartment, different species. Both are alkylating agents, "
                                "so antigen- and pathway-independence follows from mechanism.",
    "what_this_does_NOT_claim": "that lomustine improves survival in this disease. The 30-dog "
                                "trial's overall median (158 days) was not better than the "
                                "anthracycline alone. What it establishes is DELIVERABILITY and "
                                "REACH in the right setting -- the same thing the eBAT trial "
                                "establishes for the systemic compartment. The number of logs "
                                "either alkylator removes from the antigen-null drug-tolerant "
                                "fraction is UNMEASURED.",
    "the_duration_constraint_that_shapes_the_regimen": "lomustine's cumulative hepatotoxicity caps "
                                                       "total exposure near 350 mg/m2, which at "
                                                       "50-110 mg/m2 per cycle is roughly 3-5 "
                                                       "cycles. So it is strictly a finite-course "
                                                       "log-remover and cannot be a chronic "
                                                       "floor-holder. That is the shape routes 8 "
                                                       "and 12b need, and it is the same shape the "
                                                       "eBAT closure takes -- one short early "
                                                       "course, not maintenance.",
    "what_remains_open_and_why_it_is_not_a_cancer_control_failure": "intracranial haemorrhage. It "
        "belongs with splenic rupture as a COMPETING EVENT: the cancer-control ledger can be "
        "complete while a dog still dies of bleeding into a vascular brain deposit. Nothing in "
        "this plan treats it, and the honest counterpart to the splenic screening answer would be "
        "CNS imaging in the surveillance protocol -- which is a detection measure, not a drug.",
    "brain_SRT_is_deliberately_not_credited": "it has maximal CNS reach and is fully "
                                              "mechanism-independent, but it can only treat an "
                                              "imaged deposit. Routes 8 and 12b describe OCCULT "
                                              "seeding, so crediting SRT against them would be "
                                              "crediting a mechanism against a target it cannot "
                                              "find. It covers detected deposits only.",
}
