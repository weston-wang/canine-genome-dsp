"""Canine mammary carcinoma: escape universe, graded honestly.

Mammary carcinoma is included to complete the common-cancer tier, but it is
candidly a weaker fit for the escape-closure frame: it is predominantly a
surgical-local-control disease. Complete surgical excision is curative for small,
low-grade, completely-excised tumours; the escape universe here concerns the
malignant/high-grade cases that recur or metastasise, where no obtainable
systemic program reliably closes the routes. The verdict is OPEN.

Grounded posture (ACVIM consensus): surgery is the mainstay; ovariohysterectomy
and early intervention reduce risk; adjuvant chemotherapy has NOT shown a proven
survival benefit in dogs, and there is no established canine endocrine/HER2-targeted
therapy (tamoxifen carries unacceptable toxicity in dogs). These are deliberately
labelled consensus, not experimental, and no route is graded on fabricated data.

Latest-research check (2026, PubMed-verified):

* Lapatinib (HER2/EGFR dual TKI), off-label in metastatic canine mammary carcinoma:
  a retrospective multicentre case series (15 dogs, stage IV-V) reported median
  tumour-specific survival 100 d, clinical benefit in 7/9 non-inflammatory dogs
  with macroscopic disease (median duration 93 d), and longer survival for
  HER2-positive tumours (237 vs 119.5 d) -- though that HER2 association was NOT
  statistically significant (P=.094) and inflammatory mammary carcinoma did poorly
  (Kim et al. 2026, JVIM, PMID 43118148). This is a first MEASURED HER2-targeted
  signal, so the endocrine/HER2 route (L2) moves from open to a cautious PARTIAL --
  but it is retrospective, uncontrolled, small, short-lived and unregistered, so it
  is NOT a closure and the verdict stays OPEN.
* SET oncoprotein is highly expressed in canine mammary carcinoma by IHC and is
  proposed as a future target (Ribeiro et al. 2026, J Comp Pathol, PMID 42308593):
  a biomarker observation only, with no therapy -- not a route closure.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = ["ESCAPE_UNIVERSE", "MAMMARY_PROGRAM", "mammary_ledger"]

MAMMARY_PROGRAM = "mastectomy +/- ovariohysterectomy (surgical standard; chemo benefit unproven)"

_ACVIM = "consensus:ACVIM-mammary"
_LAPAT = "PMID:43118148"  # Kim 2026, JVIM, lapatinib in metastatic canine mammary carcinoma (retrospective)

ESCAPE_UNIVERSE: tuple[EscapeRoute, ...] = (
    EscapeRoute("L1", "P-glycoprotein / ABCB1 drug efflux", "Efflux limits any cytotoxic arm.",
                "pharmacokinetic", _ACVIM),
    EscapeRoute("L2", "Endocrine/HER2 target escape",
                "ER/HER2 biology with no ESTABLISHED, safe canine targeted/endocrine therapy; "
                "off-label lapatinib shows a measured but weak HER2-directed signal.",
                "target", _LAPAT),
    EscapeRoute("L3", "Parallel survival-pathway bypass", "Redundant proliferation/survival signalling.",
                "bypass", _ACVIM),
    EscapeRoute("L4", "Apoptosis resistance", "Chemoresistance in malignant disease (chemo benefit unproven).",
                "apoptosis", _ACVIM),
    EscapeRoute("L5", "Drug-tolerant persister / dormancy", "Dormant disseminated cells.",
                "phenotypic", _ACVIM),
    EscapeRoute("L6", "Distant metastatic reservoir (lung/nodes)",
                "High-grade mammary carcinoma metastasises; surgery controls the primary, not spread.",
                "sanctuary", _ACVIM),
    EscapeRoute("L7", "Clonal heterogeneity", "Resistant subclones in high-grade disease.",
                "heterogeneity", _ACVIM),
    EscapeRoute("L8", "Hormonal / microenvironment axis",
                "Ovarian-hormone-driven promotion; ovariohysterectomy/early excision reduce risk.",
                "microenvironment", _ACVIM),
    EscapeRoute("L9", "Immune evasion", "No tumour-directed immune effector engaged.",
                "immune", _ACVIM),
    EscapeRoute("L10", "Metabolic dependency escape", "No metabolic dependency targeted.",
                "metabolic", _ACVIM),
)
_U = {r.tag: r for r in ESCAPE_UNIVERSE}


def mammary_ledger() -> ClosureLedger:
    """Escape closure of malignant canine mammary carcinoma. OPEN (a surgical-local-control disease)."""
    c = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN, "none (no effective systemic cytotoxic standard)", None),
        # Endocrine/HER2: PARTIAL (2026) -- off-label lapatinib gives a measured but weak,
        # retrospective, uncontrolled HER2-directed signal in metastatic disease; not a closure.
        RouteClosure(_U["L2"], ClosureStatus.PARTIAL,
                     "off-label lapatinib (HER2/EGFR TKI) gives measured clinical benefit in a subset "
                     "(7/9 non-IMC macroscopic; median TSS 100 d); retrospective, small, unregistered",
                     Claim("mammary-lapatinib",
                           "Lapatinib produced clinical benefit in 7/9 non-inflammatory dogs with "
                           "macroscopic metastatic mammary carcinoma (median duration 93 d; median TSS "
                           "100 d, longer for HER2+ but P=.094, NS) in a 15-dog retrospective series.",
                           Provenance(Grade.MEASURED, source=_LAPAT,
                                      note="retrospective, uncontrolled, small, short-lived, off-label; "
                                           "HER2 survival association not significant -- weak PARTIAL")),
                     sites_open=("inflammatory-mammary-carcinoma", "HER2-negative-tumours",
                                 "durable-survival-not-shown")),
        RouteClosure(_U["L3"], ClosureStatus.OPEN, "none (bypass signalling not targeted)", None),
        RouteClosure(_U["L4"], ClosureStatus.OPEN,
                     "none (adjuvant chemo has no proven survival benefit in dogs)", None),
        RouteClosure(_U["L5"], ClosureStatus.OPEN, "none (dormant disseminated cells unaddressed)", None),
        RouteClosure(_U["L6"], ClosureStatus.OPEN,
                     "none (surgery controls the primary; high-grade metastasis is not closed)", None),
        RouteClosure(_U["L7"], ClosureStatus.OPEN, "none (resistant subclones unaddressed)", None),
        # Hormonal axis: PARTIAL -- OHE/early excision reduce risk (consensus); not a systemic cure.
        RouteClosure(_U["L8"], ClosureStatus.PARTIAL,
                     "ovariohysterectomy / early excision reduce hormone-driven risk",
                     Claim("mammary-ohe",
                           "Ovariohysterectomy and early intervention reduce the ovarian-hormone-driven "
                           "risk of canine mammary carcinoma (consensus); not a systemic closure of "
                           "established malignant disease.",
                           Provenance(Grade.DERIVED, source=_ACVIM,
                                      note="risk reduction, not eradication of established disease")),
                     sites_open=("established-high-grade-and-metastatic-disease",)),
        RouteClosure(_U["L9"], ClosureStatus.OPEN, "none (no tumour-directed immune effector engaged)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN, "none (no metabolic dependency targeted)", None),
    ]
    return ClosureLedger("canine mammary carcinoma (malignant)", MAMMARY_PROGRAM, tuple(c))
