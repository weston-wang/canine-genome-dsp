"""Canine (visceral) hemangiosarcoma (HSA): escape universe, graded honestly.

HSA is the bleakest common canine cancer: a malignant endothelial tumour that has
usually disseminated haematogenously by diagnosis. Splenectomy + doxorubicin
extends median survival only modestly (to ~4-6 months); the systemic escape
routes are essentially all open. The verdict is OPEN.

Credit: a hemangiosarcoma durable-response analysis exists on
``origin/claude/codex-branch-audit-clfeiz``; this universe is enumerated here in
the ``canine_onc`` escape framework rather than rebuilt from that branch, and is
graded against the same bar. Where that branch has quantitative potency/exposure
work, it is cited there, not reproduced here.

Grounded posture: doxorubicin-based chemotherapy is an established but only
modestly life-extending standard (ACVIM consensus); no obtainable targeted agent
reliably closes an HSA escape route. Anti-angiogenic strategies (HSA is a vascular
tumour) have been tried but are not a standard-effective closure.

Latest-research check (PubMed-verified) -- the frontier attempts on the metastatic
reservoir either failed on intensification or are preclinical, so L3/L6 stay OPEN:

* eBAT (EGF/uPAR bispecific angiotoxin, simultaneously targeting tumour EGFR and
  neovascular uPAR) gave a genuinely promising single-cycle phase I-II result:
  23 dogs with stage I-II splenic HSA (splenectomy + one eBAT cycle + adjuvant
  doxorubicin) had 6-month survival rise from <40% (comparison population) to ~70%
  at the biologically active dose, with 6 long-term survivors >450 d (Borgatti et al.
  2017, Mol Cancer Ther, PMID 28193671). BUT the prospective SRCBST-2 follow-up
  intensifying it to three cycles showed NO significant survival benefit vs
  contemporary standard-of-care and "led to greater toxicity and reduced efficacy"
  than the single cycle (Borgatti et al. 2020, Vet Comp Oncol, PMID 32187827). So
  this is a NON-REPLICATED phase II signal, not an established benefit: the
  confirmatory trial failed (invariant 6, beat-a-baseline), so the targeted-toxin
  route against the disseminated reservoir is NOT upgraded and stays OPEN.
* Parthenolide (NF-kB inhibitor) is apoptotic and SoC-synergistic in canine HSA
  cell lines and a mouse model only -- preclinical, no dog-patient efficacy (Schlein
  et al. 2024, J Pharmacol Exp Ther, PMID 38135509). A candidate, not a closure.
* VOC/odour biodetection of HSA from serum reached ~70% sensitivity/specificity
  (Wilson et al. 2026, Vet J, PMID 41319895): an early-detection feasibility signal,
  not therapeutic, and not accurate enough to act as a screen -- it does not close
  the reservoir route.

Combination re-examination (treat each OPEN route as a wrong-combination problem).
The standard program engages no tumour-directed immune effector, so the immune route
(L9) was OPEN. A *different* obtainable combination adds one with MEASURED benefit:

* Extracellular-vimentin (eVim) iBoost conjugate vaccine ADDED to doxorubicin,
  post-splenectomy, in 23 dogs with visceral HSA vs historical doxorubicin-alone
  controls: median OS 136 -> 235 d (NOT significant), but the restricted mean
  survival at one year rose by 81 d (p=0.02) and the 1-year survival rate was 44%
  vs 14% (p=0.034), with no systemic vaccine toxicity (Engbersen et al. 2025, Int
  J Mol Sci, PMID 41009669). Anti-eVim antibodies are a named tumour/endothelial-
  directed immune mechanism, and here the vaccine beat the chemotherapy standard on
  a significant endpoint -- so L9 moves OPEN -> PARTIAL. It is NOT closed: median OS
  did not significantly improve and >50% of dogs are dead by one year. (Contrast OSA,
  where the same eVim platform beat only surgery-alone and L9 stayed OPEN.)
* A multimodal angiogenesis-directed combination (toceranib + propranolol + piroxicam)
  produced sustained remission of an unresectable *presumptive* HSA in one dog
  (Park 2026, Vet Med Sci, PMID 42319213) -- single, histologically unconfirmed case;
  noted on L3/L8, not a closure.
* Creative re-examination of the drug-efflux route (L1), tested to the clinical bar and
  FAILED: HSA shares with human angiosarcoma a doxorubicin-resistant subpopulation that
  sequesters doxorubicin in lysosomes. Propranolol -- a weak base that also accumulates in
  lysosomes -- reduces that sequestration and cellular efflux in canine HSA cells in vitro,
  and the effect is b-AR-INDEPENDENT (the receptor-inactive R-(+) enantiomer works equally),
  so it is a genuine mechanistic fix for the efflux route rather than a signalling effect
  (Saha et al. 2021, Front Oncol, PMID 33598432). But when propranolol + doxorubicin was
  taken into a 20-dog phase I clinical trial (PRO-DOX), propranolol did NOT improve outcomes;
  the long-term survivors were young dogs whose benefit tracked age-related tumour biology
  (immune-high signatures) and drug metabolism, not propranolol (Borgatti et al. 2025, Res Sq,
  PMID 40386412). Mechanism engaged in vitro, no clinical benefit -> L1 stays OPEN on a
  measured negative, not an untested gap.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = ["ESCAPE_UNIVERSE", "HSA_PROGRAM", "hemangiosarcoma_ledger"]

HSA_PROGRAM = "splenectomy + doxorubicin-based chemotherapy (standard of care)"

_ACVIM = "consensus:ACVIM-hemangiosarcoma"
_BRANCH = "branch:codex-branch-audit-clfeiz (HSA durable-response analysis; cited, not reproduced)"
_EBAT1 = "PMID:28193671"  # Borgatti 2017, Mol Cancer Ther, eBAT single-cycle phase I-II: 6-mo survival 40->70%
_EBAT = "PMID:32187827"   # Borgatti 2020, Vet Comp Oncol, eBAT intensification: no benefit, more toxicity (not replicated)
_PTL = "PMID:38135509"    # Schlein 2024, J Pharmacol Exp Ther, parthenolide (NF-kB): preclinical only
_EVIM = "PMID:41009669"   # Engbersen 2025, Int J Mol Sci, eVim vaccine + DOX: 1-yr survival 44% vs 14% (p=0.034)
_TPP = "PMID:42319213"    # Park 2026, Vet Med Sci, toceranib+propranolol+piroxicam: single presumptive-HSA case
_PROPIV = "PMID:33598432" # Saha 2021, Front Oncol, propranolol (R-(+), b-AR-independent) cuts lysosomal DOX sequestration/efflux in vitro
_PRODOX = "PMID:40386412" # Borgatti 2025, PRO-DOX phase I, 20 dogs: propranolol+DOX did NOT improve outcomes (age-related effect only)

ESCAPE_UNIVERSE: tuple[EscapeRoute, ...] = (
    EscapeRoute("L1", "P-glycoprotein / ABCB1 drug efflux",
                "Doxorubicin is a P-gp substrate; MDR limits the cytotoxic arm.",
                "pharmacokinetic", _ACVIM),
    EscapeRoute("L2", "No recurrent druggable driver in standard care",
                "PIK3CA/TP53 lesions occur but no obtainable targeted agent reliably closes them in "
                "routine practice.",
                "target", _ACVIM),
    EscapeRoute("L3", "Angiogenic / VEGF bypass signalling",
                "As a vascular tumour, HSA sustains angiogenic survival signalling; anti-angiogenics "
                "are not a standard-effective closure.",
                "bypass", _ACVIM),
    EscapeRoute("L4", "Apoptosis resistance",
                "Chemoresistant clones survive doxorubicin-induced apoptosis.",
                "apoptosis", _ACVIM),
    EscapeRoute("L5", "Drug-tolerant persister / dormancy",
                "Dormant disseminated cells survive division-gated cytotoxics.",
                "phenotypic", _ACVIM),
    EscapeRoute("L6", "Early haematogenous metastatic reservoir",
                "HSA has usually metastasised widely (liver, lungs, omentum) by diagnosis; the "
                "program does not clear the disseminated reservoir.",
                "sanctuary", _ACVIM),
    EscapeRoute("L7", "Clonal heterogeneity",
                "Resistant subclones escape cytotoxic pressure.",
                "heterogeneity", _ACVIM),
    EscapeRoute("L8", "Angiogenic microenvironment",
                "The vascular/angiogenic niche supports tumour growth and is not closed by standard care.",
                "microenvironment", _ACVIM),
    EscapeRoute("L9", "Immune evasion",
                "The standard program engages no tumour-directed immune effector, but an added "
                "anti-extracellular-vimentin vaccine beats chemo-alone on 1-year survival.",
                "immune", _EVIM),
    EscapeRoute("L10", "Metabolic dependency escape",
                "No metabolic dependency is targeted by this program.",
                "metabolic", _ACVIM),
)
_U = {r.tag: r for r in ESCAPE_UNIVERSE}


def hemangiosarcoma_ledger() -> ClosureLedger:
    """Escape closure of canine visceral HSA under standard of care. OPEN."""
    c = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN,
                     "none at the clinical bar (doxorubicin is a P-gp substrate; MDR not addressed). The "
                     "creative repurposing probe failed: propranolol disrupts lysosomal doxorubicin "
                     "sequestration and efflux in canine HSA cells in vitro (b-AR-independent, R-(+) "
                     f"enantiomer; PMID {_PROPIV.split(':')[1]}), but the 20-dog PRO-DOX phase I trial of "
                     "propranolol + doxorubicin showed NO outcome benefit (the apparent long-term survival "
                     f"was age-related tumour biology, not drug effect; PMID {_PRODOX.split(':')[1]})",
                     None),
        RouteClosure(_U["L2"], ClosureStatus.OPEN,
                     "none (no obtainable targeted agent reliably closes an HSA driver)", None),
        RouteClosure(_U["L3"], ClosureStatus.OPEN,
                     "none (anti-angiogenic strategies are not a standard-effective closure; the "
                     "eBAT EGF/uPAR angiotoxin gave a promising single-cycle phase I-II signal "
                     "[6-mo survival 40->70%, PMID 28193671] that the prospective intensification "
                     "follow-up FAILED to replicate, PMID 32187827 -- a non-confirmed signal, not a "
                     "closure. A multimodal angiogenesis-directed combination (toceranib + propranolol "
                     f"+ piroxicam) produced sustained remission in ONE unresectable presumptive-HSA dog "
                     f"(PMID {_TPP.split(':')[1]}) -- a single, histologically-unconfirmed case, a named "
                     "candidate combination well below the closure bar)", None),
        # Apoptosis: PARTIAL -- doxorubicin extends survival only modestly.
        RouteClosure(_U["L4"], ClosureStatus.OPEN,
                     "none meeting the bar (measured engagement, no site where it is met) -- doxorubicin clears some chemo-sensitive disease; benefit is modest and non-durable",
                     Claim("hsa-doxorubicin",
                           "Splenectomy + doxorubicin extends median survival only modestly (to ~4-6 "
                           "months); the large majority relapse and die of metastatic disease.",
                           Provenance(Grade.MEASURED, source=_ACVIM,
                                      note="established but only modestly life-extending standard of care"),
                           tags=("often_misreported",)),
                     sites_open=("chemoresistant-and-disseminated-disease",)),
        RouteClosure(_U["L5"], ClosureStatus.OPEN,
                     "none (dormant disseminated cells survive division-gated agents)", None),
        RouteClosure(_U["L6"], ClosureStatus.OPEN,
                     "none (widespread haematogenous metastasis at diagnosis is not cleared; the "
                     f"promising single-cycle eBAT signal [PMID {_EBAT1.split(':')[1]}] was not "
                     "replicated on intensification, PMID 32187827; parthenolide is preclinical only, "
                     "PMID 38135509)", None),
        RouteClosure(_U["L7"], ClosureStatus.OPEN,
                     "none (resistant subclones unaddressed)", None),
        RouteClosure(_U["L8"], ClosureStatus.OPEN,
                     "none (angiogenic microenvironment not closed by standard care)", None),
        # Immune: MEASURED PARTIAL -- eVim vaccine added to doxorubicin beats chemo-alone on
        # 1-year survival (44% vs 14%, p=0.034) though median OS gain was NS.
        RouteClosure(_U["L9"], ClosureStatus.OPEN,
                     "none meeting the bar (measured engagement, no site where it is met) -- anti-eVim vaccine added to doxorubicin engages a tumour/endothelial-directed "
                     "immune effector and raises 1-year survival to 44% (vs 14% chemo-alone); median "
                     "OS gain was not significant and most dogs still die within a year",
                     Claim("hsa-evim-doxorubicin",
                           "Adding an extracellular-vimentin iBoost vaccine to doxorubicin in 23 dogs "
                           "with visceral HSA raised 1-year survival to 44% vs 14% for doxorubicin "
                           "alone (p=0.034) and RMST at 1 year by 81 d (p=0.02), without added "
                           "toxicity -- a real but partial, non-durable immune benefit (median OS "
                           "136->235 d was not significant).",
                           Provenance(Grade.MEASURED, source=_EVIM,
                                      note="prospective 23-dog cohort vs historical doxorubicin-alone "
                                      "controls; beats the chemo standard on a significant endpoint, "
                                      "unlike the same platform in OSA which beat only surgery-alone"),
                           tags=("often_misreported",)),
                     sites_open=("durable-metastatic-control", "median-OS")),
        RouteClosure(_U["L10"], ClosureStatus.OPEN,
                     "none (no metabolic dependency targeted)", None),
    ]
    return ClosureLedger("canine visceral hemangiosarcoma", HSA_PROGRAM, tuple(c))
