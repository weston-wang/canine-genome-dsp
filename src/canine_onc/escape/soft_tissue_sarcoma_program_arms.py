"""Canine soft tissue sarcoma: local control is the whole problem.

Report 326. STS is the disease in this programme whose natural history most favours local
therapy: metastatic rate is low for low- and intermediate-grade tumours, and the dominant mode of
failure is local recurrence from an incompletely excised margin. Wide excision plus adjuvant
irradiation addresses exactly that, and both arms are trait-indifferent.

The consequence for the dynamics is the opposite of urothelial's (report 313). There, the
trait-indifferent arms were local and the disease was distant, so the geometry defeated the
program. Here the trait-indifferent arms are local and the disease is ALSO predominantly local,
so the same geometry is favourable. Identical arm properties, opposite verdicts, decided by where
the disease is -- which is the point of carrying a compartment axis at all.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "SOFT_TISSUE_SARCOMA_ARMS",
    "soft_tissue_sarcoma_arm_set",
]

SOFT_TISSUE_SARCOMA_ARMS: tuple[Arm, ...] = (
    Arm(
        "wide surgical excision",
        0.210,
        "canine STS surgical series; MODELLED per-day rate. Trait-indifferent, reaches only "
        "resected tissue -- and in STS that is where the disease predominantly is",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=1.0,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
    ),
    Arm(
        "adjuvant radiation to the tumour bed",
        0.200,
        "PMID:19429989 canine STS adjuvant radiation; linear-quadratic class pricing; MODELLED "
        "rate",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.5,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
    ),
    Arm(
        "doxorubicin",
        0.150,
        "anthracycline class pricing for high-grade STS; MODELLED per-day rate",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.0,
        adherent_retention=0.5,
        cns_access=0.85,
        momp_dependent=True,
    ),
)


def soft_tissue_sarcoma_arm_set() -> ProgramArmSet:
    """The canine soft tissue sarcoma program as specified above."""
    return ProgramArmSet(
        "canine soft tissue sarcoma",
        SOFT_TISSUE_SARCOMA_ARMS,
    )
