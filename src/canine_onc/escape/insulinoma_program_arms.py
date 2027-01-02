"""Canine insulinoma: a lineage-specific cytotoxic, and arms that treat the hormone not the tumour.

Report 320. Insulinoma is the first functional tumour in this programme, and it forces a
distinction the other diseases did not. Diazoxide and octreotide control hypoglycaemia by
suppressing insulin secretion or its effect; they relieve the clinical emergency and kill
nothing. Pricing symptom control as log-kill would be exactly the inflation this programme
exists to avoid, so they are NOT arms here -- the same call report 318 made for corticosteroid
in CNS tumours.

What IS unusual is streptozotocin. It is a nitrosourea taken up by the GLUT2 transporter, which
beta cells express heavily, so its cytotoxicity is LINEAGE-DIRECTED rather than broadly
antiproliferative. That makes it a third delivery archetype beside the two already seen:
report 317's I-131 is trait-indifferent in kill and target-dependent in delivery; streptozotocin
is a conventional alkylator in kill (so it joins the cross-resistant tail) but target-dependent
in delivery, through a transporter that can be downregulated.

Canine precedent: PMID 32558184 (Cleland 2021) and PMID 9265710 for surgical and medical
management of canine insulinoma.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "INSULINOMA_ARMS",
    "insulinoma_arm_set",
]

INSULINOMA_ARMS: tuple[Arm, ...] = (
    Arm(
        "surgical partial pancreatectomy",
        0.210,
        "PMID:32558184 canine insulinoma surgical series; MODELLED per-day rate. Excision of "
        "the primary is not defeated by any molecular trait, but reaches only resected tissue",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=1.0,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
    ),
    Arm(
        "streptozotocin",
        0.130,
        "GLUT2-mediated beta-cell uptake makes the DELIVERY lineage-directed; the kill is "
        "conventional alkylation, so it joins the cross-resistant tail; MODELLED rate",
        defeated_by_chemo_resistance=True,
        defeated_by_antigen_loss=True,
        quiescent_retention=0.1,
        adherent_retention=0.55,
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


def insulinoma_arm_set() -> ProgramArmSet:
    """The canine insulinoma program as specified above."""
    return ProgramArmSet(
        "canine insulinoma",
        INSULINOMA_ARMS,
    )
