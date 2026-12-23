"""Canine urothelial carcinoma's arms, specified mechanistically for the simulation.

Report 313. Disease 4 of 22 (reports 310-312: lymphoma, osteosarcoma, melanoma).

Urothelial carcinoma introduces a third failure profile, and it turns on a property neither of
the first three had: **an arm that is mechanism-agnostic but spatially confined.**

Radiation is indifferent to every trait in the lattice. It does not care about drug efflux (the
lesion is a double-strand break, not a substrate), about surface antigen (no receptor is
engaged), about stromal contact (CAM-DR is a drug-penetration and survival-signalling mechanism),
or about the anti-apoptotic buffer (mitotic catastrophe is the dominant death mode in solid
tumours, not MOMP-gated apoptosis). On the trait axes it is the strongest arm in this programme.

And it reaches only what is in the field. Its access to the distant compartment is zero, by
construction rather than by pharmacology. So urothelial should fail not because a trait defeats
an arm, but because the arm that defeats every trait cannot reach the cells that matter. If the
dynamics show that, the failure is GEOMETRIC, and neither potency (osteosarcoma's lever) nor a
new mechanism class (melanoma's) addresses it -- what addresses it is a systemic arm with
radiation's trait-indifference, which is a different and harder ask.

Piroxicam is the interesting systemic arm. A COX-2 inhibitor is not classically cytotoxic; its
activity in canine TCC is attributed to antiangiogenic and immune-modulatory effects, which are
not cross-resistant with chemotherapy and do not require the tumour cell to divide. That makes it
the only systemic arm here with any claim on the quiescent pool.

Canine precedent, verified against PubMed:
  * mitoxantrone + piroxicam -- Henry 2003, Clin Cancer Res (PMID 12576466): 35% objective
    response rate in canine transitional cell carcinoma.

Kill rates are CLASS-PRICED MODELLED REQUIREMENTS, not measured per-day rates; every ``source``
says so. What the trial establishes is activity, not a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "RADIATION_DISTANT_ACCESS",
    "UROTHELIAL_ARMS",
    "urothelial_arm_set",
]

#: Radiation's access to the distant compartment. Zero is not a parameter estimate -- it is what
#: "local therapy" means. A sweep over it would be a sweep over whether the beam is pointed
#: somewhere else, which is not a biological uncertainty.
RADIATION_DISTANT_ACCESS: float = 0.0

#: Urothelial's distant burden is iliac-nodal and pulmonary; systemic agents perfuse both.
_DISTANT_ACCESS_SYSTEMIC: float = 0.85

UROTHELIAL_ARMS: tuple[Arm, ...] = (
    Arm(
        "mitoxantrone",
        0.150,
        "topoisomerase-II class pricing (modelled per-day, not measured); PMID:12576466 arm",
        defeated_by_chemo_resistance=True,
        # Topoisomerase-II poisons convert enzyme-DNA adducts into lethal breaks at replication;
        # a non-dividing cell is largely spared.
        quiescent_retention=0.0,
        adherent_retention=0.50,
        cns_access=_DISTANT_ACCESS_SYSTEMIC,
        momp_dependent=True,
    ),
    Arm(
        "piroxicam",
        0.090,
        "PMID:12576466 Henry 2003, 35% ORR with mitoxantrone; per-day rate is MODELLED",
        # COX-2 inhibition is not an efflux substrate mechanism and is not cross-resistant with
        # cytotoxic chemotherapy.
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        # Antiangiogenic and immune-modulatory activity does not require the tumour cell to
        # divide, so this is the only systemic arm here with a claim on the quiescent pool.
        quiescent_retention=0.60,
        adherent_retention=0.70,
        cns_access=_DISTANT_ACCESS_SYSTEMIC,
        momp_dependent=True,
        # The 35% ORR is for the COMBINATION; attributing a share of it to piroxicam alone bounds
        # the single-agent canine value from above.
        rests_on_a_ceiling=True,
    ),
    Arm(
        "pelvic definitive radiation",
        0.200,
        "linear-quadratic class pricing over a definitive course; per-day rate is MODELLED",
        # Mechanism-agnostic on every trait axis: a double-strand break is not an efflux
        # substrate, engages no surface antigen, and is not blunted by stromal contact.
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        # Quiescent cells repair sublethal damage between fractions, and hypoxic regions are
        # radioresistant by a factor of up to three -- so retention is reduced but far from zero,
        # unlike the cycle-dependent cytotoxics.
        quiescent_retention=0.50,
        # CAM-DR does not shield against ionising radiation.
        adherent_retention=1.00,
        # THE constraint: a local modality reaches only the field.
        cns_access=RADIATION_DISTANT_ACCESS,
        # Mitotic catastrophe, not MOMP-gated apoptosis, is the dominant death mode in solid
        # tumours, so L4's anti-apoptotic buffer does not block it.
        momp_dependent=False,
    ),
)


def urothelial_arm_set() -> ProgramArmSet:
    """The canine urothelial carcinoma program as specified above."""
    return ProgramArmSet(
        "canine urothelial: mitoxantrone + piroxicam + pelvic definitive radiation",
        UROTHELIAL_ARMS,
    )
