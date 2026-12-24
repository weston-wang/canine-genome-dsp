"""Canine histiocytic sarcoma: lineage-specific chemosensitivity, which is not the same as a target.

Report 324. Histiocytic sarcoma is unusual among these diseases for being genuinely
chemosensitive to one agent: lomustine produces response rates in canine HS well above what a
soft-tissue sarcoma or a carcinoma gives, and the activity tracks the histiocytic lineage.

The modelling point is that lineage chemosensitivity is NOT a delivery target. Report 317's I-131
and report 322's MIBG are target-DEPENDENT in delivery and trait-indifferent in kill. Lomustine
in HS is the reverse arrangement from streptozotocin in report 320: there the transporter made
delivery selective; here nothing makes delivery selective, the cells are simply more easily
killed by alkylation. So the arm stays fully inside the cross-resistant tail -- a cell that
acquires alkylator resistance loses the whole advantage, because the advantage was sensitivity
rather than selectivity.

Canine precedent is inventoried in docs/CANINE_ONC_ESCAPE_STATUS.md from the HS branch port
(report 281).

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "HISTIOCYTIC_SARCOMA_ARMS",
    "histiocytic_sarcoma_arm_set",
]

HISTIOCYTIC_SARCOMA_ARMS: tuple[Arm, ...] = (
    Arm(
        "lomustine (CCNU)",
        0.170,
        "canine histiocytic sarcoma's most active single agent; the advantage is lineage "
        "SENSITIVITY, not selective delivery, so it remains inside the cross-resistant tail; "
        "MODELLED rate",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.1,
        adherent_retention=0.55,
        cns_access=0.85,
        momp_dependent=True,
    ),
    Arm(
        "doxorubicin",
        0.150,
        "anthracycline class pricing; MODELLED per-day rate",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.0,
        adherent_retention=0.5,
        cns_access=0.85,
        momp_dependent=True,
    ),
    Arm(
        "liposomal clodronate (macrophage-directed)",
        0.100,
        "BUILDABLE; liposome phagocytosis by histiocytic cells makes DELIVERY lineage-directed, "
        "the archetype of report 317 applied to a non-radionuclide payload; MODELLED rate",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=True,
        quiescent_retention=0.7,
        adherent_retention=0.75,
        cns_access=0.85,
        momp_dependent=True,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "radiation to a localised lesion",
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


def histiocytic_sarcoma_arm_set() -> ProgramArmSet:
    """The canine histiocytic sarcoma program as specified above.

    Report 341 adds the MEK-inhibitor arm defined in ``the_two_diseases_at_the_margin``. Canine
    histiocytic sarcoma carries a MAPK driver in nearly two thirds of cases, enriched in the
    visceral disseminated subtype, and the lesion was characterised in DOGS before being sought in
    people -- the strongest driver evidence in this package. The arm is added for that reason and
    NOT because it repairs anything: it leaves six of this disease's seven half-rate routes open,
    because it kills through caspase 3/7 like three of the four arms it joins, and report 341's
    probe shows the obstruction is MOMP-independence rather than potency.

    Report 342 then adds the arm the diagnosis called for: alpha-emitter radioimmunotherapy, whose
    kill is MOMP-independent and whose delivery is systemic. Three of the four original arms kill
    through the intrinsic apoptotic pathway and the only MOMP-independent one was LOCAL radiation;
    this supplies both halves at once, and closes the margin under the pessimistic grading of its
    delivery.
    """
    from canine_onc.escape.the_two_diseases_at_the_margin import (
        HISTIOCYTIC_SARCOMA_DRIVER_ARM,
        HISTIOCYTIC_SARCOMA_MOMP_INDEPENDENT_ARM,
    )

    return ProgramArmSet(
        "canine histiocytic sarcoma + MAPK-directed arm + alpha-emitter RIT",
        HISTIOCYTIC_SARCOMA_ARMS
        + (HISTIOCYTIC_SARCOMA_DRIVER_ARM, HISTIOCYTIC_SARCOMA_MOMP_INDEPENDENT_ARM),
    )
