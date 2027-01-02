"""Canine hepatocellular carcinoma: the one disease where the host organ regenerates.

Report 327. Massive-form canine HCC is the clearest surgical disease in this programme: liver
lobectomy is frequently curative, reported median survival after resection exceeds four years,
and the reason is anatomical rather than oncological. The liver regenerates, so a resection
removing a large fraction of the organ is survivable in a way that an equivalent resection of
brain, lung or marrow is not.

No other disease here has that property. It means the surgical arm's ceiling is set by tumour
distribution -- massive versus nodular versus diffuse -- rather than by normal-tissue tolerance,
which is what caps the radiation arms (report 319's TBI) and the cytotoxics. Where the disease is
massive and unilobar the arm is close to complete; where it is diffuse the arm barely applies, and
that is a staging question the lattice does not carry.

Chemotherapy is priced low deliberately: canine HCC responds poorly to cytotoxics, and pricing a
conventional response rate here would overstate it.

Canine precedent: PMID 30663081 for canine hepatocellular carcinoma outcomes.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "HEPATOCELLULAR_CARCINOMA_ARMS",
    "hepatocellular_carcinoma_arm_set",
]

HEPATOCELLULAR_CARCINOMA_ARMS: tuple[Arm, ...] = (
    Arm(
        "liver lobectomy",
        0.230,
        "PMID:30663081 canine HCC resection; MODELLED per-day rate. Trait-indifferent, and "
        "uniquely among these diseases its ceiling is tumour DISTRIBUTION rather than normal- "
        "tissue tolerance, because the liver regenerates",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=1.0,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
    ),
    Arm(
        "doxorubicin or gemcitabine",
        0.080,
        "priced LOW deliberately: canine HCC responds poorly to cytotoxics and a conventional "
        "class rate would overstate it; MODELLED per-day rate",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.0,
        adherent_retention=0.5,
        cns_access=0.85,
        momp_dependent=True,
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


def hepatocellular_carcinoma_arm_set() -> ProgramArmSet:
    """The canine hepatocellular carcinoma program as specified above."""
    return ProgramArmSet(
        "canine hepatocellular carcinoma",
        HEPATOCELLULAR_CARCINOMA_ARMS,
    )
