"""Canine primary pulmonary carcinoma: report 318's inversion, a second time.

Report 325. Report 318 observed that for a primary CNS tumour the ``cns_access`` axis inverts --
the sanctuary compartment is not somewhere the disease escaped to but where it started, so a
local beam aimed into it has high access rather than zero.

Primary pulmonary carcinoma is the second instance, and it matters because the pulmonary
compartment is precisely the one osteosarcoma (report 311), melanoma (312), hemangiosarcoma (315)
and thyroid (317) metastasise TO. For those diseases the lung is the distant compartment; for
this disease it is the primary site, and lobectomy is a trait-indifferent arm that reaches it
completely.

The inversion is therefore not a special case for the brain. It is a general property: "sanctuary"
is a relation between a disease and a compartment, not a property of the compartment. Two
instances make that a rule rather than an exception.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "PULMONARY_CARCINOMA_ARMS",
    "pulmonary_carcinoma_arm_set",
]

PULMONARY_CARCINOMA_ARMS: tuple[Arm, ...] = (
    Arm(
        "lung lobectomy",
        0.210,
        "canine primary pulmonary carcinoma surgical series; MODELLED per-day rate. Trait- "
        "indifferent, and it reaches the PRIMARY compartment -- report 318's inversion",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=1.0,
        adherent_retention=1.0,
        cns_access=0.9,
        momp_dependent=False,
    ),
    Arm(
        "carboplatin or vinorelbine",
        0.150,
        "platinum/vinca class pricing; MODELLED per-day rate",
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


def pulmonary_carcinoma_arm_set() -> ProgramArmSet:
    """The canine pulmonary carcinoma program as specified above."""
    return ProgramArmSet(
        "canine pulmonary carcinoma",
        PULMONARY_CARCINOMA_ARMS,
    )
