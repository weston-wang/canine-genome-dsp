"""Canine CNS tumour: where the sanctuary compartment IS the primary site.

Report 318. Disease 9 of 22 (reports 310-317).

Every disease before this one treated the ``cns_access`` axis as a penalty: the fraction of an
arm's kill that survives the journey to a sanctuary the tumour has seeded. Urothelial (313), MCT
(314), CTVT (316) and thyroid (317) all carry a local radiation arm with ``cns_access=0.0``,
because a beam aimed at the pelvis, a mast cell tumour or a thyroid does not reach a distant
deposit.

**For a primary CNS tumour that reading inverts.** The sanctuary is not somewhere the disease
escaped to; it is where the disease started. Stereotactic radiation aimed at a canine
intracranial mass is aimed INTO the compartment, so its access is high rather than zero. The same
parameter, the same modality, the opposite value -- and the difference is anatomical fact, not a
tuning choice.

What is penalised here instead is **systemic** delivery. The blood-brain barrier is what the
``cns_access`` fraction prices for the cytotoxics, and it is why the two agents in canine
neuro-oncology are the ones that cross: lomustine (CCNU) is a lipophilic nitrosourea and
temozolomide is a small lipophilic triazene. Intrathecal cytarabine bypasses the barrier
entirely by being injected past it, which is why it is the arm the forward engine names for
leptomeningeal spread.

Corticosteroid is deliberately NOT an arm. Dexamethasone reduces peritumoural oedema and
improves neurological signs without killing tumour cells; pricing symptom control as kill would
be exactly the inflation this programme exists to avoid.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "CNS_ARMS",
    "THE_SANCTUARY_IS_THE_PRIMARY_SITE",
    "cns_tumour_arm_set",
]

#: Read by the tests: for a primary CNS tumour the ``cns_access`` axis inverts, because the
#: compartment other diseases reach into is the one this disease starts in.
THE_SANCTUARY_IS_THE_PRIMARY_SITE: bool = True

#: Blood-brain-barrier penetration of the lipophilic cytotoxics: reduced, not abolished.
_BBB_CROSSING_LIPOPHILIC: float = 0.45
#: Delivery past the barrier rather than through it.
_INTRATHECAL_ACCESS: float = 0.95

CNS_ARMS: tuple[Arm, ...] = (
    Arm(
        "stereotactic radiation to the intracranial mass",
        0.200,
        "linear-quadratic class pricing over an SRT course; per-day rate is MODELLED",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.50,
        adherent_retention=1.00,
        # THE inversion. Elsewhere a local beam has cns_access 0.0; here the beam is aimed into
        # the compartment, because the compartment is the primary site.
        cns_access=0.95,
        momp_dependent=False,
    ),
    Arm(
        "lomustine (CCNU)",
        0.140,
        "lipophilic nitrosourea, canine neuro-oncology standard; per-day rate is MODELLED",
        defeated_by_chemo_resistance=True,
        # Alkylation lesions require replication to become lethal.
        quiescent_retention=0.10,
        adherent_retention=0.55,
        # Crosses the barrier by lipophilicity -- which is why this class and not another.
        cns_access=_BBB_CROSSING_LIPOPHILIC,
        momp_dependent=True,
    ),
    Arm(
        "temozolomide",
        0.110,
        "small lipophilic triazene, crosses the BBB; per-day rate is MODELLED",
        # Methylation damage and the nitrosourea share overlapping repair-dependent resistance
        # (MGMT), so this does not escape the cross-resistant tail.
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.10,
        adherent_retention=0.55,
        cns_access=_BBB_CROSSING_LIPOPHILIC,
        momp_dependent=True,
        # Canine precedent for temozolomide in CNS tumours is limited; bounded from above.
        rests_on_a_ceiling=True,
    ),
    Arm(
        "intrathecal cytarabine",
        0.090,
        "delivered PAST the barrier rather than through it; canine protocol for leptomeningeal "
        "spread, buildable from human neuro-oncology practice; per-day rate is MODELLED",
        defeated_by_chemo_resistance=True,
        # Antimetabolite: S-phase dependent, so a non-dividing cell is spared.
        quiescent_retention=0.0,
        adherent_retention=0.60,
        cns_access=_INTRATHECAL_ACCESS,
        momp_dependent=True,
        rests_on_a_ceiling=True,
    ),
)


def cns_tumour_arm_set() -> ProgramArmSet:
    """The canine CNS tumour program as specified above."""
    return ProgramArmSet(
        "canine CNS: SRT + lomustine + temozolomide + intrathecal cytarabine",
        CNS_ARMS,
    )
