"""Canine oral malignant melanoma: escape universe, graded honestly.

Oral melanoma is the canine melanoma that kills: locally aggressive and highly
metastatic. Surgery/radiotherapy achieve good LOCAL control, but the systemic
escape routes decide durability, and they are open. The verdict is OPEN.

A deliberately honest grade sits at the immune route. The xenogeneic tyrosinase
DNA vaccine (Oncept) is USDA-licensed for stage II-III canine oral melanoma and
engages anti-tyrosinase immunity -- a real, registered mechanism -- but the
published survival benefit is **mixed and contested** in the veterinary oncology
community (Pellin 2022, Vet Sci, review, PMID 36356074). The method therefore
grades the immune route PARTIAL with the durable-benefit question named as the
open site; it does not promote a registered-but-contested product to CLOSED.

Note also the canine-specific biology already recorded in CANCER_CATALOG: BRAF
mutation is *rare* in canine (oral) melanoma, unlike human cutaneous melanoma, so
there is no BRAF target route to close here -- the target axis is open for lack
of a recurrent druggable driver, not for lack of a drug.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = ["ESCAPE_UNIVERSE", "MELANOMA_PROGRAM", "melanoma_ledger"]

MELANOMA_PROGRAM = "surgery/radiotherapy + Oncept (xenogeneic tyrosinase DNA vaccine)"

_ACVIM = "consensus:ACVIM-oral-melanoma"
_ONCEPT = "PMID:36356074"  # Pellin 2022, Vet Sci, Oncept review: survival benefit contested

ESCAPE_UNIVERSE: tuple[EscapeRoute, ...] = (
    EscapeRoute("L1", "P-glycoprotein / ABCB1 drug efflux",
                "Efflux/MDR limits systemic cytotoxic exposure (melanoma is chemo-resistant).",
                "pharmacokinetic", _ACVIM),
    EscapeRoute("L2", "No recurrent druggable driver (BRAF rare in canine melanoma)",
                "Unlike human cutaneous melanoma, BRAF is rare in canine oral melanoma; no recurrent "
                "druggable driver anchors a targeted program.",
                "target", _ACVIM),
    EscapeRoute("L3", "MAPK/PI3K bypass signalling",
                "Redundant MAPK/PI3K signalling sustains proliferation.",
                "bypass", _ACVIM),
    EscapeRoute("L4", "Apoptosis resistance",
                "Intrinsic chemo/radio-resistance blunts induced apoptosis in resistant clones.",
                "apoptosis", _ACVIM),
    EscapeRoute("L5", "Drug-tolerant persister / dormancy",
                "Dormant disseminated cells survive cytotoxic pressure.",
                "phenotypic", _ACVIM),
    EscapeRoute("L6", "Distant metastatic reservoir (lung / nodes)",
                "Early lymphatic/haematogenous metastasis seeds lethal distant disease that local "
                "therapy and the vaccine do not reliably prevent.",
                "sanctuary", _ACVIM),
    EscapeRoute("L7", "Clonal heterogeneity",
                "Antigen-loss and resistant subclones escape a single-antigen immune pressure.",
                "heterogeneity", _ACVIM),
    EscapeRoute("L8", "Immunosuppressive microenvironment",
                "The melanoma microenvironment suppresses effector function.",
                "microenvironment", _ACVIM),
    EscapeRoute("L9", "Immune evasion",
                "Tumour escapes immune control; the vaccine targets a single lineage antigen (tyrosinase).",
                "immune", _ONCEPT),
    EscapeRoute("L10", "Metabolic dependency escape",
                "No metabolic dependency is targeted by this program.",
                "metabolic", _ACVIM),
)
_U = {r.tag: r for r in ESCAPE_UNIVERSE}


def melanoma_ledger() -> ClosureLedger:
    """Escape closure of canine oral melanoma under surgery/RT + vaccine. OPEN."""
    c = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN,
                     "none (melanoma is chemo-resistant; MDR not addressed)", None),
        RouteClosure(_U["L2"], ClosureStatus.OPEN,
                     "none (no recurrent druggable driver; BRAF is rare in canine oral melanoma)", None),
        RouteClosure(_U["L3"], ClosureStatus.OPEN,
                     "none (MAPK/PI3K bypass not targeted)", None),
        RouteClosure(_U["L4"], ClosureStatus.OPEN,
                     "none (resistant clones survive; no durable apoptotic closure)", None),
        RouteClosure(_U["L5"], ClosureStatus.OPEN,
                     "none (dormant disseminated cells unaddressed)", None),
        RouteClosure(_U["L6"], ClosureStatus.OPEN,
                     "none (distant metastasis not reliably prevented; local control != systemic cure)", None),
        RouteClosure(_U["L7"], ClosureStatus.OPEN,
                     "none (single-antigen immune pressure invites antigen-loss escape)", None),
        RouteClosure(_U["L8"], ClosureStatus.OPEN,
                     "none (immunosuppressive microenvironment not addressed)", None),
        # Immune: PARTIAL -- Oncept engages anti-tyrosinase immunity (registered), but the
        # survival benefit is contested; do NOT promote to CLOSED.
        RouteClosure(_U["L9"], ClosureStatus.PARTIAL,
                     "Oncept engages anti-tyrosinase immunity (USDA-licensed); durable survival benefit contested",
                     Claim("melanoma-oncept",
                           "The xenogeneic tyrosinase DNA vaccine is USDA-approved for stage II-III "
                           "canine oral melanoma and engages anti-tyrosinase immunity, but published "
                           "survival benefit is mixed/contested.",
                           Provenance(Grade.MEASURED, source=_ONCEPT,
                                      note="registered mechanism; efficacy for durable survival contested"),
                           tags=("often_misreported",)),
                     sites_open=("durable-survival-benefit-contested", "non-tyrosinase/antigen-loss-clones")),
        RouteClosure(_U["L10"], ClosureStatus.OPEN,
                     "none (no metabolic dependency targeted)", None),
    ]
    return ClosureLedger("canine oral malignant melanoma", MELANOMA_PROGRAM, tuple(c))
