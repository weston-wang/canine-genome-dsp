"""Canine oral squamous cell carcinoma: where the subsite decides the disease.

Report 329. Oral SCC is one diagnosis covering two behaviours, and the lattice cannot hold both
at once. Rostral mandibular or maxillary SCC is a local disease cured by adequate resection;
tonsillar SCC metastasises to regional nodes and beyond early and is not a local disease at all.

Pricing one arm table for both would be the templating defect this programme was criticised for.
The table here prices the NON-tonsillar presentation, where excision and irradiation are
trait-indifferent arms reaching the site, and says so explicitly: the tonsillar variant has a
different compartment distribution and its verdict should not be read off this one.

Canine precedent: PMID 33772819 (Sharma 2021) for canine oral SCC radiation outcomes.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "ORAL_SCC_ARMS",
    "oral_scc_arm_set",
]

ORAL_SCC_ARMS: tuple[Arm, ...] = (
    Arm(
        "wide surgical excision (mandibulectomy or maxillectomy)",
        0.210,
        "canine oral SCC surgical series; MODELLED per-day rate. Prices the NON-tonsillar "
        "presentation; the tonsillar variant metastasises early and should not be read off this "
        "table",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=1.0,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
    ),
    Arm(
        "definitive radiation",
        0.200,
        "PMID:33772819 Sharma 2021 canine oral SCC radiation; linear-quadratic class pricing; "
        "MODELLED rate",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.5,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
    ),
    Arm(
        "carboplatin",
        0.150,
        "platinum class pricing; MODELLED per-day rate",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.0,
        adherent_retention=0.5,
        cns_access=0.85,
        momp_dependent=True,
    ),
)


def oral_scc_arm_set() -> ProgramArmSet:
    """The canine oral scc program as specified above."""
    return ProgramArmSet(
        "canine oral scc",
        ORAL_SCC_ARMS,
    )
