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
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = ["ESCAPE_UNIVERSE", "MAMMARY_PROGRAM", "mammary_ledger"]

MAMMARY_PROGRAM = "mastectomy +/- ovariohysterectomy (surgical standard; chemo benefit unproven)"

_ACVIM = "consensus:ACVIM-mammary"

ESCAPE_UNIVERSE: tuple[EscapeRoute, ...] = (
    EscapeRoute("L1", "P-glycoprotein / ABCB1 drug efflux", "Efflux limits any cytotoxic arm.",
                "pharmacokinetic", _ACVIM),
    EscapeRoute("L2", "Endocrine/HER2 target escape",
                "ER/HER2 biology with no established, safe canine targeted/endocrine therapy.",
                "target", _ACVIM),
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
        RouteClosure(_U["L2"], ClosureStatus.OPEN,
                     "none (no established, safe canine endocrine/HER2-targeted therapy)", None),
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
