"""Canine sinonasal carcinoma: the disease my own dosimetry says radiation does not finish.

Report 328. Nasal carcinoma is the one disease in this programme where a rigorous in-house
radiobiological model already contradicts the clinical hope placed on the dominant modality, and
reports 305-308 are the record of that.

The arithmetic, recomputed across the full alpha bracket in report 309's correction: a definitive
course delivers 5.59 logs at the adverse radiosensitivity corner against a requirement of 10.28
logs for 2.0e9 clonogens -- about 63% of what eradication needs -- and the closing schedule
sterilises at only 2 of 5 alpha points. Report 308 then refuted the thermal-augmentation route on
canine data: raising CEM43 T90 from 4 to 49 minutes, a 12.2-fold increase, left local control
unchanged (P = 0.59) and was associated with EARLIER metastasis (HR 2.4, 95% CI 1.2-5.4).

So the radiation arm here is priced as a real but INSUFFICIENT arm, and it carries a ceiling for
the specific reason that its dose is capped by the surrounding normal tissue -- orbit, cribriform
plate, brain -- rather than by any tumour property. This is the disease where the honest verdict
is that the best available local modality is quantitatively short, and reports 305-309 say so
rather than closing it on a favourable corner.

Canine precedent: PMID 33660342 (Poirier 2021); thermal data from report 308's source.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "NASAL_CARCINOMA_ARMS",
    "nasal_carcinoma_arm_set",
]

NASAL_CARCINOMA_ARMS: tuple[Arm, ...] = (
    Arm(
        "definitive-intent radiation",
        0.200,
        "PMID:33660342; reports 305-309: 5.59 logs at the adverse alpha corner against a "
        "10.28-log requirement, about 63% of eradication, closing on only 2 of 5 alpha points. "
        "Dose is capped by orbit, cribriform plate and brain, not by the tumour; MODELLED rate",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.5,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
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


def nasal_carcinoma_arm_set() -> ProgramArmSet:
    """The canine nasal carcinoma program as specified above."""
    return ProgramArmSet(
        "canine nasal carcinoma",
        NASAL_CARCINOMA_ARMS,
    )
