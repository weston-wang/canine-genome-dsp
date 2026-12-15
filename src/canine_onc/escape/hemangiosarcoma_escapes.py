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

* eBAT (EGF/uPAR bispecific angiotoxin) looked promising in a single cycle, but the
  SRCBST-2 follow-up trial intensifying it to three cycles showed NO significant
  survival benefit vs contemporary standard-of-care and "led to greater toxicity
  and reduced efficacy" than the single cycle (Borgatti et al. 2020, Vet Comp
  Oncol, PMID 32187827). The targeted-toxin route against the disseminated reservoir
  is not closed.
* Parthenolide (NF-kB inhibitor) is apoptotic and SoC-synergistic in canine HSA
  cell lines and a mouse model only -- preclinical, no dog-patient efficacy (Schlein
  et al. 2024, J Pharmacol Exp Ther, PMID 38135509). A candidate, not a closure.
* VOC/odour biodetection of HSA from serum reached ~70% sensitivity/specificity
  (Wilson et al. 2026, Vet J, PMID 41319895): an early-detection feasibility signal,
  not therapeutic, and not accurate enough to act as a screen -- it does not close
  the reservoir route.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = ["ESCAPE_UNIVERSE", "HSA_PROGRAM", "hemangiosarcoma_ledger"]

HSA_PROGRAM = "splenectomy + doxorubicin-based chemotherapy (standard of care)"

_ACVIM = "consensus:ACVIM-hemangiosarcoma"
_BRANCH = "branch:codex-branch-audit-clfeiz (HSA durable-response analysis; cited, not reproduced)"
_EBAT = "PMID:32187827"   # Borgatti 2020, Vet Comp Oncol, eBAT intensification: no benefit, more toxicity
_PTL = "PMID:38135509"    # Schlein 2024, J Pharmacol Exp Ther, parthenolide (NF-kB): preclinical only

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
                "No tumour-directed immune effector is engaged by the standard program.",
                "immune", _ACVIM),
    EscapeRoute("L10", "Metabolic dependency escape",
                "No metabolic dependency is targeted by this program.",
                "metabolic", _ACVIM),
)
_U = {r.tag: r for r in ESCAPE_UNIVERSE}


def hemangiosarcoma_ledger() -> ClosureLedger:
    """Escape closure of canine visceral HSA under standard of care. OPEN."""
    c = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN,
                     "none (doxorubicin is a P-gp substrate; MDR not addressed)", None),
        RouteClosure(_U["L2"], ClosureStatus.OPEN,
                     "none (no obtainable targeted agent reliably closes an HSA driver)", None),
        RouteClosure(_U["L3"], ClosureStatus.OPEN,
                     "none (anti-angiogenic strategies are not a standard-effective closure; the "
                     "eBAT EGF/uPAR angiotoxin failed to improve survival on intensification, "
                     "PMID 32187827)", None),
        # Apoptosis: PARTIAL -- doxorubicin extends survival only modestly.
        RouteClosure(_U["L4"], ClosureStatus.PARTIAL,
                     "doxorubicin clears some chemo-sensitive disease; benefit is modest and non-durable",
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
                     "none (widespread haematogenous metastasis at diagnosis is not cleared; "
                     "eBAT intensification failed, PMID 32187827; parthenolide is preclinical only, "
                     "PMID 38135509)", None),
        RouteClosure(_U["L7"], ClosureStatus.OPEN,
                     "none (resistant subclones unaddressed)", None),
        RouteClosure(_U["L8"], ClosureStatus.OPEN,
                     "none (angiogenic microenvironment not closed by standard care)", None),
        RouteClosure(_U["L9"], ClosureStatus.OPEN,
                     "none (no tumour-directed immune effector engaged in standard care)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN,
                     "none (no metabolic dependency targeted)", None),
    ]
    return ClosureLedger("canine visceral hemangiosarcoma", HSA_PROGRAM, tuple(c))
