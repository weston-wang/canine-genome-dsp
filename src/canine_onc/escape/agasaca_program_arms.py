"""Canine apocrine gland anal sac adenocarcinoma: a second functional tumour, same exclusion.

Report 323. AGASACA secretes parathyroid-hormone-related protein in a substantial fraction of
cases, producing hypercalcaemia of malignancy. Fluid diuresis, bisphosphonate and calcitonin
treat the calcium; they are often what saves the dog and they kill no tumour cells. They are
therefore NOT arms -- the fourth application of the symptom-control exclusion made in reports
318 (corticosteroid), 320 (diazoxide/octreotide) and 321 (zoledronate).

What remains is a locally aggressive, reliably node-metastasising carcinoma addressed by
excision, nodal irradiation and a transferred kinase inhibitor. Note the consequence: with the
hormone arms correctly excluded, AGASACA's program is thin, and a thin program is what the
dynamics should report.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "AGASACA_ARMS",
    "agasaca_arm_set",
]

AGASACA_ARMS: tuple[Arm, ...] = (
    Arm(
        "surgical excision with sublumbar nodal resection",
        0.210,
        "canine AGASACA surgical series; MODELLED per-day rate. Trait-indifferent, reaches only "
        "resected tissue",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=1.0,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
    ),
    Arm(
        "radiation to the sublumbar nodal chain",
        0.200,
        "linear-quadratic class pricing; MODELLED per-day rate",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.5,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
    ),
    Arm(
        "toceranib",
        0.120,
        "PMID:19470739 London 2009 class activity (MCT), TRANSFERRED; MODELLED rate",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.2,
        adherent_retention=0.6,
        cns_access=0.85,
        momp_dependent=True,
        rests_on_a_ceiling=True,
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


def agasaca_arm_set() -> ProgramArmSet:
    """The canine agasaca program as specified above."""
    return ProgramArmSet(
        "canine agasaca",
        AGASACA_ARMS,
    )
