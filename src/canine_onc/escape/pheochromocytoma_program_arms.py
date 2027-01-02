"""Canine pheochromocytoma: a second systemic targeted radionuclide, confirming the archetype.

Report 322. Report 317 identified an arm archetype that report 313 had said did not exist -- an
agent with radiation's trait-indifferent KILL and systemic DELIVERY, exemplified by I-131 in
thyroid carcinoma, with the caveat that delivery depends on a target that can be lost.

Pheochromocytoma carries a second instance, which is what turns one example into a class.
Meta-iodobenzylguanidine is taken up by the noradrenaline transporter, which chromaffin cells
express, and the therapeutic I-131-MIBG construct then delivers beta-particle damage. Same
structure: trait-indifferent kill, transporter-dependent delivery, and the transporter can be
absent -- MIBG-non-avid pheochromocytoma exists.

Phenoxybenzamine is NOT an arm. Alpha-blockade prevents hypertensive crisis during manipulation
of a catecholamine-secreting tumour; it is essential perioperative care and kills nothing. Same
exclusion as reports 318, 320 and 321.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "PHEOCHROMOCYTOMA_ARMS",
    "pheochromocytoma_arm_set",
]

PHEOCHROMOCYTOMA_ARMS: tuple[Arm, ...] = (
    Arm(
        "adrenalectomy",
        0.210,
        "canine pheochromocytoma surgical series; MODELLED per-day rate. Excision is trait- "
        "indifferent and reaches only resected tissue",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=1.0,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
    ),
    Arm(
        "I-131-MIBG (systemic targeted radionuclide)",
        0.160,
        "noradrenaline-transporter uptake makes DELIVERY target-dependent; beta-particle damage "
        "makes the KILL trait-indifferent; the second instance of report 317's archetype; "
        "BUILDABLE for canine use; MODELLED rate",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=True,
        quiescent_retention=0.8,
        adherent_retention=1.0,
        cns_access=0.85,
        momp_dependent=False,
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


def pheochromocytoma_arm_set() -> ProgramArmSet:
    """The canine pheochromocytoma program as specified above."""
    return ProgramArmSet(
        "canine pheochromocytoma",
        PHEOCHROMOCYTOMA_ARMS,
    )
