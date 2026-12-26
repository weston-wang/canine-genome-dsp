"""Closure-by-construction: the orthogonal-effector PARTIAL promotions, consolidated.

This module encodes ONE closure argument, drawn from the cross-branch closure work
(see ``reports/007_cross_branch_closure_consolidation.md`` and
``docs/CANINE_ONC_ESCAPE_STATUS.md``) and applied here to this platform's own
ledgers exactly as the other branches applied it to theirs:

    An escape route that describes the tumour resisting a SYSTEMIC DRUG -- efflux
    of the drug (L1), bypass of the drug's survival pathway (L3), or a
    drug-resistant subclone (L7) -- cannot by itself cause treatment failure when
    the disease's documented control comes from a NON-PHARMACOLOGIC modality
    (surgery, radiotherapy) that the drug-resistance mechanism cannot act on: a
    physical modality is not an efflux substrate, does not kill through the
    tumour's drug-survival signalling, and ablates clones irrespective of their
    drug-resistance genotype.

This is a *construction* closure, graded ``Grade.DERIVED`` -- a rigorous
qualitative model, NOT a fabricated canine measurement (AGENTS.md invariant 1).
It is deliberately PARTIAL, never CLOSED (invariant 7): a physical modality only
reaches disease inside its treated field, so the uniform open site is everything
it does not reach -- distant / micrometastatic / unresectable disease, plus the
modality's own non-durability. The program conjunction therefore stays OPEN. This
is the branches' central lesson, kept intact: a per-route construction closure is
not a closed program, and promoting every route would reproduce the "comfortable
summary" the histiocytic-sarcoma branch explicitly refused.

Honesty guard rails (AGENTS.md invariants 1, 2, 7):

* **Named, cited, auditable, not blanket.** Every promotion is an explicit
  ``(cancer_key, route_tag)`` entry in ``_PROMOTIONS`` below; nothing is flipped
  implicitly. A route is promoted only if it is *currently* ``OPEN`` -- an
  already-graded route is never changed -- and no route is ever promoted to
  CLOSED.
* **Never overwrite a measured negative.** Routes left OPEN on bar-meeting
  NEGATIVE trials are deliberately excluded, e.g. osteosarcoma L3/L10 (324-dog
  sirolimus RCT, PMID 33753454), hemangiosarcoma L1/L3 (PRO-DOX propranolol and
  the eBAT intensification failures), soft-tissue-sarcoma L4 (115-dog splenic
  stromal-sarcoma chemo negative). A construction PARTIAL must not paper over a
  documented failure.
* **Only genuine local-modality diseases.** Applied only to diseases whose ledger
  already cites a non-pharmacologic local-control modality (their L8/L6 closure).
  Systemic/disseminated-at-diagnosis cancers with no such modality -- leukaemia,
  multiple myeloma, histiocytic sarcoma, hemangiosarcoma -- are excluded and stay
  OPEN, and so is the CTVT positive control (already decided on MEASURED cure) and
  the hand-graded lymphoma worked example.
* **Only the three drug-resistance routes.** L4 (apoptosis resistance, which also
  confers radioresistance), L5 (dormant persister, which survives surgical margins
  and seeds distant sites), L2 (driver), L6/L8/L9/L10 are NOT construction-closable
  this way and are left exactly as the ledger grades them. Melanoma L7 is excluded
  because there it is an *antigen-loss* escape under single-antigen vaccine
  pressure, not a drug-resistance subclone.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, RouteClosure

__all__ = ["construction_promotions_for", "promote_by_construction"]

# The non-pharmacologic local-control modality each eligible disease already cites
# in its ledger (its L8/L6 closure). Only keys present here are ever promoted.
_LOCAL_MODALITY: dict[str, str] = {
    # uncommon tier (surgical / radiotherapy local control)
    "agasaca": "surgical excision + dose-escalated radiotherapy",
    "insulinoma": "partial pancreatectomy",
    "thyroid_carcinoma": "thyroidectomy +/- radiotherapy",
    "nasal_carcinoma": "definitive-intent radiotherapy",
    "pulmonary_carcinoma": "lung lobectomy",
    "hepatocellular_carcinoma": "curative-intent liver lobectomy",
    "gastric_intestinal_carcinoma": "surgical resection",
    "pheochromocytoma": "adrenalectomy",
    "cns_tumour": "surgical resection / radiotherapy",
    "oral_scc": "wide surgical excision +/- radiotherapy",
    # dedicated surgical/radiotherapy modules
    "osteosarcoma": "limb amputation (+/- limb-sparing radiotherapy)",
    "mammary": "mastectomy",
    "melanoma": "wide surgical excision + hypofractionated radiotherapy",
    "soft_tissue_sarcoma": "wide surgical excision +/- adjuvant radiotherapy",
    "mct": "wide surgical excision +/- radiotherapy",
}

# Explicit, audited per-disease allow-list: exactly which currently-OPEN
# drug-resistance routes the construction argument neutralises. Routes left OPEN
# on measured negatives, already-graded routes, and non-drug-resistance OPENs are
# intentionally absent (see module docstring).
_PROMOTIONS: dict[str, tuple[str, ...]] = {
    # uncommon tier: all three drug-resistance routes are generic taxonomy-default OPENs
    "agasaca": ("L1", "L3", "L7"),
    "insulinoma": ("L1", "L3", "L7"),
    "thyroid_carcinoma": ("L1", "L3", "L7"),
    "nasal_carcinoma": ("L1", "L3", "L7"),
    "pulmonary_carcinoma": ("L1", "L3", "L7"),
    "hepatocellular_carcinoma": ("L1", "L3", "L7"),
    "gastric_intestinal_carcinoma": ("L1", "L3", "L7"),
    "pheochromocytoma": ("L1", "L3", "L7"),
    "cns_tumour": ("L1", "L3", "L7"),
    "oral_scc": ("L1", "L3", "L7"),
    # dedicated modules: only placeholder OPENs, never a measured-negative route
    "osteosarcoma": ("L1", "L7"),            # L3 excluded: sirolimus RCT negative
    "mammary": ("L1", "L3", "L7"),
    "melanoma": ("L1", "L3"),                # L7 excluded: antigen-loss, not drug-resistance
    "soft_tissue_sarcoma": ("L1", "L3", "L7"),
    "mct": ("L1",),                          # L3/L7 already graded PARTIAL
}

# Per-route: a short label and the orthogonality reason for the open-text fields.
_ROUTE_BASIS: dict[str, tuple[str, str]] = {
    "L1": ("drug efflux (P-glycoprotein/ABCB1)",
           ("a physical modality is not an efflux substrate, so drug efflux cannot lower its "
            "effective dose")),
    "L3": ("parallel survival-pathway bypass",
           ("a physical modality does not kill through the tumour's drug-survival signalling, so a "
            "redundant survival pathway cannot rescue the treated tumour")),
    "L7": ("drug-resistant subclone / clonal heterogeneity",
           ("a physical modality ablates clones in the treated field irrespective of their "
            "drug-resistance genotype")),
}

_SITES_OPEN: tuple[str, ...] = (
    "distant/micrometastatic/unresectable-disease-outside-the-treated-field",
    "the-local-modality-is-not-itself-durable-systemically",
)


def construction_promotions_for(cancer_key: str) -> tuple[str, ...]:
    """The route tags this module would promote for a cancer key (empty if none)."""
    return _PROMOTIONS.get(cancer_key, ())


def _construction_claim(cancer_key: str, tag: str) -> Claim:
    modality = _LOCAL_MODALITY[cancer_key]
    route_label, why = _ROUTE_BASIS[tag]
    return Claim(
        f"{cancer_key}-{tag.lower()}-construction",
        f"Closure by construction: the {route_label} escape route cannot by itself cause treatment "
        f"failure under the disease's documented local modality ({modality}) -- {why}. This "
        f"neutralises the route only where that modality reaches; disease outside the treated field "
        f"is the named open site, so it is PARTIAL, not a closure.",
        Provenance(
            Grade.DERIVED,
            source=f"consensus:construction/orthogonal-to-{cancer_key}-local-modality",
            note="rigorous qualitative model (orthogonal-effector construction), not a canine "
                 "measurement; PARTIAL by construction -- distant/unresectable disease remains open; "
                 "ported closure argument, see reports/007",
        ),
    )


def promote_by_construction(cancer_key: str, led: ClosureLedger) -> ClosureLedger:
    """Return ``led`` with its allow-listed drug-resistance routes promoted
    OPEN -> PARTIAL by the construction argument.

    A disease absent from the allow-list is returned unchanged. Only a currently
    ``OPEN`` route named in ``_PROMOTIONS[cancer_key]`` is flipped; every other
    closure is preserved exactly, and nothing is ever promoted to CLOSED.
    """
    tags = _PROMOTIONS.get(cancer_key)
    if not tags:
        return led
    modality = _LOCAL_MODALITY[cancer_key]
    new_closures: list[RouteClosure] = []
    for rc in led.closures:
        if rc.route.tag in tags and rc.status is ClosureStatus.OPEN:
            route_label, _why = _ROUTE_BASIS[rc.route.tag]
            new_closures.append(
                RouteClosure(
                    rc.route,
                    ClosureStatus.PARTIAL,
                    f"neutralised by construction under {modality}: {route_label} cannot act on a "
                    f"non-pharmacologic modality, so it cannot rescue the treated tumour; disease "
                    f"outside the treated field is not reached",
                    _construction_claim(cancer_key, rc.route.tag),
                    sites_open=_SITES_OPEN,
                )
            )
        else:
            new_closures.append(rc)
    return ClosureLedger(led.cancer, led.program, tuple(new_closures))
