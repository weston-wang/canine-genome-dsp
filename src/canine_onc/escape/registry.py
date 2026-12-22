"""Registry mapping a cancer to its enumerated escape universe(s).

One place that knows which cancers have a worked escape universe, so the CLI and
callers can decide any enumerated cancer uniformly and report honestly that the
rest are *not yet enumerated* (never silently empty, never fabricated).

A cancer maps to one or more programs, each a
:class:`~canine_onc.escape.routes.ClosureLedger`. Adding a cancer is a data-gated
drop-in: enumerate its routes against the external taxonomy, grade each closure
to the bar, and register the ledger factory here. The method does not change.
"""

from __future__ import annotations

from collections.abc import Callable

from canine_onc.escape.ctvt_escapes import ctvt_ledger
from canine_onc.escape.hemangiosarcoma_escapes import hemangiosarcoma_ledger
from canine_onc.escape.histiocytic_sarcoma_escapes import histiocytic_sarcoma_ledger
from canine_onc.escape.lymphoma_escapes import (
    candidate_ledger,
    chop_ledger,
    rabacfosadine_ledger,
)
from canine_onc.escape.mammary_escapes import mammary_ledger
from canine_onc.escape.mct_escapes import mct_ledger
from canine_onc.escape.melanoma_escapes import melanoma_ledger
from canine_onc.escape.osteosarcoma_escapes import osteosarcoma_ledger
from canine_onc.escape.routes import ClosureLedger
from canine_onc.escape.soft_tissue_sarcoma_escapes import soft_tissue_sarcoma_ledger
from canine_onc.escape.the_derivational_closures_for_the_19 import (
    DERIVATIONAL_CLOSURES_FOR_THE_19,
    augmented_ledger,
)
from canine_onc.escape.uncommon_escapes import uncommon_ledger_factories
from canine_onc.escape.urothelial_escapes import urothelial_ledger, urothelial_sorafenib_ledger


def _wrap_19(key: str, base_factory: Callable[[], ClosureLedger]) -> Callable[[], ClosureLedger]:
    """Wrap a base-ledger factory so it returns the derivationally-augmented ledger.

    Report 284 ports lymphoma's derivational-closure pattern (CHOP L2: "not
    engaged, so CD20 loss cannot mediate escape from it") to each of the 19
    taxonomy-tier diseases. The wrapper applies
    :func:`the_derivational_closures_for_the_19.augmented_ledger` only when
    ``key`` is one of the 19; otherwise the base factory is returned
    unchanged. The hand-worked lymphoma / hemangiosarcoma / histiocytic
    sarcoma trio is untouched.
    """
    if key not in DERIVATIONAL_CLOSURES_FOR_THE_19:
        return base_factory

    def wrapped() -> ClosureLedger:
        return augmented_ledger(key, base_factory())

    wrapped.__name__ = f"augmented_{base_factory.__name__}"
    wrapped.__doc__ = (
        f"Report 284 derivational-closure augmentation of {base_factory.__name__} "
        f"for {key!r}. See canine_onc.escape.the_derivational_closures_for_the_19."
    )
    return wrapped

__all__ = ["ESCAPE_REGISTRY", "available_cancers", "ledgers_for"]

# cancer key -> ordered list of ledger factories (one per program).
ESCAPE_REGISTRY: dict[str, tuple[Callable[[], ClosureLedger], ...]] = {
    "lymphoma": (chop_ledger, candidate_ledger, rabacfosadine_ledger),
    "mct": (_wrap_19("mct", mct_ledger),),
    "urothelial": (
        _wrap_19("urothelial", urothelial_ledger),
        _wrap_19("urothelial", urothelial_sorafenib_ledger),
    ),
    "osteosarcoma": (_wrap_19("osteosarcoma", osteosarcoma_ledger),),
    "melanoma": (_wrap_19("melanoma", melanoma_ledger),),
    "hemangiosarcoma": (hemangiosarcoma_ledger,),
    "mammary": (_wrap_19("mammary", mammary_ledger),),
    "soft_tissue_sarcoma": (_wrap_19("soft_tissue_sarcoma", soft_tissue_sarcoma_ledger),),
    "histiocytic_sarcoma": (histiocytic_sarcoma_ledger,),
    "ctvt": (_wrap_19("ctvt", ctvt_ledger),),
    # uncommon tier (canine_onc.escape.uncommon_escapes): one ledger each, each wrapped
    # with report-284's derivational-closure augmentation.
    **{key: (_wrap_19(key, factory),) for key, factory in uncommon_ledger_factories().items()},
}

# friendly aliases so a caller can use a catalogue id or common name.
_ALIASES = {
    "lymphoma_multicentric": "lymphoma",
    "multicentric_lymphoma": "lymphoma",
    "mast_cell_tumor": "mct",
    "mast_cell_tumour": "mct",
    "mastcelltumour": "mct",
    "urothelial_carcinoma": "urothelial",
    "transitional_cell_carcinoma": "urothelial",
    "tcc": "urothelial",
    "osteosarcoma_appendicular": "osteosarcoma",
    "appendicular_osteosarcoma": "osteosarcoma",
    "osa": "osteosarcoma",
    "melanoma_oral": "melanoma",
    "oral_melanoma": "melanoma",
    "hemangiosarcoma": "hemangiosarcoma",
    "haemangiosarcoma": "hemangiosarcoma",
    "hsa": "hemangiosarcoma",
    "mammary_carcinoma": "mammary",
    "mammary_tumour": "mammary",
    "mammary_tumor": "mammary",
    "sts": "soft_tissue_sarcoma",
    "soft_tissue_sarcoma_sts": "soft_tissue_sarcoma",
    "histiocytic_sarcoma_disseminated": "histiocytic_sarcoma",
    "disseminated_histiocytic_sarcoma": "histiocytic_sarcoma",
    "hs": "histiocytic_sarcoma",
    "transmissible_venereal_tumour": "ctvt",
    "transmissible_venereal_tumor": "ctvt",
    "canine_transmissible_venereal_tumour": "ctvt",
    "tvt": "ctvt",
    # uncommon tier
    "multiple_myeloma_/_plasma_cell_tumour": "multiple_myeloma",
    "plasma_cell_tumour": "multiple_myeloma",
    "myeloma": "multiple_myeloma",
    "leukemia_(lymphoid_and_myeloid)": "leukemia",
    "leukaemia": "leukemia",
    "cll": "leukemia",
    "apocrine_gland_anal_sac_adenocarcinoma_(agasaca)": "agasaca",
    "anal_sac_adenocarcinoma": "agasaca",
    "insulinoma_(pancreatic_beta-cell_tumour)": "insulinoma",
    "thyroid_carcinoma": "thyroid_carcinoma",
    "nasal_carcinoma": "nasal_carcinoma",
    "nasosinal_carcinoma": "nasal_carcinoma",
    "primary_pulmonary_carcinoma": "pulmonary_carcinoma",
    "pulmonary_carcinoma": "pulmonary_carcinoma",
    "lung_carcinoma": "pulmonary_carcinoma",
    "hepatocellular_carcinoma": "hepatocellular_carcinoma",
    "hcc": "hepatocellular_carcinoma",
    "gastric_/_intestinal_carcinoma": "gastric_intestinal_carcinoma",
    "gastrointestinal_carcinoma": "gastric_intestinal_carcinoma",
    "intestinal_carcinoma": "gastric_intestinal_carcinoma",
    "pheochromocytoma_(adrenal_medulla)": "pheochromocytoma",
    "phaeochromocytoma": "pheochromocytoma",
    "cns_tumours:_glioma_and_meningioma": "cns_tumour",
    "cns_tumours": "cns_tumour",
    "cns_tumour": "cns_tumour",
    "glioma": "cns_tumour",
    "meningioma": "cns_tumour",
    "oral_squamous_cell_carcinoma": "oral_scc",
    "oscc": "oral_scc",
    # exact normalized CANCER_CATALOG display names for the four worked in
    # dedicated modules (punctuation the others already cover above)
    "mast_cell_tumour_(cutaneous)": "mct",
    "oral_/_mucosal_melanoma": "melanoma",
    "urothelial_(transitional_cell)_carcinoma": "urothelial",
    "canine_transmissible_venereal_tumour_(ctvt)": "ctvt",
}


def _canonical(cancer: str) -> str | None:
    key = cancer.strip().lower().replace(" ", "_")
    if key in ESCAPE_REGISTRY:
        return key
    return _ALIASES.get(key)


def available_cancers() -> list[str]:
    """Cancer keys that have an enumerated escape universe, sorted."""
    return sorted(ESCAPE_REGISTRY)


def ledgers_for(cancer: str) -> list[ClosureLedger]:
    """Build the ledgers for a cancer, or raise KeyError naming the available ones.

    Accepts a registry key, a common name, or a CANCER_CATALOG id (via aliases).
    """
    key = _canonical(cancer)
    if key is None:
        raise KeyError(
            f"no escape universe is enumerated for {cancer!r}; "
            f"available: {', '.join(available_cancers())}"
        )
    return [factory() for factory in ESCAPE_REGISTRY[key]]
