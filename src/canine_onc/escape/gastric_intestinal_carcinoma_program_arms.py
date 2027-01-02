"""Canine gastric and intestinal carcinoma: a surgical disease with a thin systemic program.

Report 331. Canine gastrointestinal carcinoma is resected when resectable and has little else.
Reported chemotherapy activity is limited, and the honest consequence is a thin arm table: one
trait-indifferent local arm, one weakly priced cytotoxic and one transferred kinase inhibitor.

A thin program should produce an unfavourable verdict wherever the disease is not confined to the
resected segment, and reporting that plainly is the point. The temptation in a disease with few
options is to price the few arms generously; the counter-discipline is to price them by what is
actually demonstrated and let the dynamics report the shortfall.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "GASTRIC_INTESTINAL_CARCINOMA_ARMS",
    "gastric_intestinal_carcinoma_arm_set",
]

GASTRIC_INTESTINAL_CARCINOMA_ARMS: tuple[Arm, ...] = (
    Arm(
        "segmental resection with anastomosis",
        0.210,
        "canine GI carcinoma surgical series; MODELLED per-day rate. Trait-indifferent, reaches "
        "only the resected segment",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=1.0,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
    ),
    Arm(
        "carboplatin or 5-fluorouracil-class",
        0.100,
        "priced LOW: demonstrated activity in canine GI carcinoma is limited and a full class "
        "rate would overstate it; MODELLED per-day rate",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.0,
        adherent_retention=0.5,
        cns_access=0.85,
        momp_dependent=True,
        rests_on_a_ceiling=True,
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
)


def gastric_intestinal_carcinoma_arm_set() -> ProgramArmSet:
    """The canine gastric intestinal carcinoma program as specified above."""
    return ProgramArmSet(
        "canine gastric intestinal carcinoma",
        GASTRIC_INTESTINAL_CARCINOMA_ARMS,
    )
