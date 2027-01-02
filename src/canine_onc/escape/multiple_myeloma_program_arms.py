"""Canine multiple myeloma: the disease where the adherence axis is the biology, not a modifier.

Report 321. Every other disease in this programme treats ``adherent_retention`` as a penalty for
stromal contact. Myeloma is the disease that axis was named for. Cell-adhesion-mediated drug
resistance was characterised in myeloma: integrin engagement with marrow stroma and fibronectin
confers a survival signal and reduced drug penetration, and the malignant plasma cell lives in
that niche by definition rather than by escape. So in myeloma the adherent state is not a
subpopulation the program might miss -- it is where the disease resides.

That is why melphalan's adherent retention is priced low here and why a niche-independent arm
matters more than in any other disease. Bisphosphonate is NOT priced as an arm: zoledronate
reduces osteoclastic bone resorption and skeletal morbidity without killing plasma cells, the
same symptom-control exclusion applied in reports 318 and 320.

Canine precedent: PMID 39842084 (Jimeno Sandoval 2025) for canine multiple myeloma outcomes.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "MULTIPLE_MYELOMA_ARMS",
    "multiple_myeloma_arm_set",
]

MULTIPLE_MYELOMA_ARMS: tuple[Arm, ...] = (
    Arm(
        "melphalan + prednisolone",
        0.150,
        "PMID:39842084 canine multiple myeloma standard; MODELLED per-day rate",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.1,
        adherent_retention=0.35,
        cns_access=0.85,
        momp_dependent=True,
    ),
    Arm(
        "bortezomib-class proteasome inhibition",
        0.110,
        "BUILDABLE for canine myeloma, not licensed; proteasome inhibition kills through "
        "terminal unfolded-protein-response signalling, which plasma cells are uniquely "
        "vulnerable to because of their secretory load; MODELLED rate",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.7,
        adherent_retention=0.8,
        cns_access=0.85,
        momp_dependent=True,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "radiation to a symptomatic osseous lesion",
        0.200,
        "linear-quadratic class pricing; MODELLED rate",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.5,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
    ),
)


def multiple_myeloma_arm_set() -> ProgramArmSet:
    """The canine multiple myeloma program as specified above."""
    return ProgramArmSet(
        "canine multiple myeloma",
        MULTIPLE_MYELOMA_ARMS,
    )
