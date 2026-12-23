"""Canine mast cell tumour's arms, specified mechanistically for the simulation.

Report 314. Disease 5 of 22 (reports 310-313: lymphoma, osteosarcoma, melanoma, urothelial).

MCT is the one disease in this programme where the pivotal canine trial is **on-target rather
than transferred**, and that changes what the arm may claim.

London 2009 (PMID 19470739) is a multi-centre, placebo-controlled, double-blind, randomized
study **in canine mast cell tumour** -- 86 dogs on toceranib against 63 on placebo in the blinded
phase, blinded-phase ORR 37.2% versus 7.9% (P = 0.0004), 42.8% across all 145 dogs receiving it.
Elsewhere in this programme that trial is cited as *class activity* and the receiving arm carries
``rests_on_a_ceiling``, because transferring an MCT result to osteosarcoma or melanoma bounds the
canine value from above. Here there is nothing to transfer: this IS the licensed indication, in
the species and the disease. So the toceranib arm is the only one in the programme so far that
does **not** rest on a ceiling.

The mechanistic consequence is specific. Toceranib inhibits KIT, and roughly a third of canine
MCTs carry an activating KIT internal tandem duplication -- an oncogenic driver the drug is
directly aimed at. But a driver-directed arm fails on the driver's terms: a KIT-independent
bypass defeats it, which is what ``defeated_by_chemo_resistance`` models in this lattice (the
cross-resistant tail is the set of states that survive node-directed and cytotoxic pressure
alike). So MCT's strongest arm is also its most mechanism-specific, which is the opposite of
urothelial's radiation.

The metronomic arm is the interesting one for the persister pool. Low-dose continuous
cyclophosphamide with piroxicam acts largely through antiangiogenic and regulatory-T-cell
depleting effects rather than direct mitotic kill, so unlike pulse-dose alkylation it retains
some activity against non-dividing cells.

Kill rates are CLASS-PRICED MODELLED per-day requirements, not measured per-day rates; every
``source`` says so. London 2009 establishes response rate and duration, not a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "MCT_ARMS",
    "mct_arm_set",
]

#: Visceral/metastatic MCT burden is splenic, hepatic and nodal -- all well perfused.
_DISTANT_ACCESS_SYSTEMIC: float = 0.85

MCT_ARMS: tuple[Arm, ...] = (
    Arm(
        "toceranib (KIT-directed)",
        0.140,
        "PMID:19470739 London 2009 PIVOTAL randomized placebo-controlled trial IN canine MCT; "
        "ORR 37.2% vs 7.9% placebo; per-day rate is MODELLED, the indication is not transferred",
        # A driver-directed arm fails on the driver's terms: a KIT-independent bypass defeats it.
        defeated_by_chemo_resistance=True,
        defeated_by_antigen_loss=False,
        # KIT withdrawal acts on a survival signal, which does not require division to remove,
        # but the proliferative component does.
        quiescent_retention=0.30,
        adherent_retention=0.60,
        cns_access=_DISTANT_ACCESS_SYSTEMIC,
        # KIT inhibition kills through BIM induction and BAX/BAK activation -- the same reasoning
        # report 086 applied to prednisolone -- so an anti-apoptotic buffer blocks it.
        momp_dependent=True,
        # NOT a ceiling: this is the licensed indication, in this species and this disease. It is
        # the only arm in the programme so far entitled to say that.
        rests_on_a_ceiling=False,
    ),
    Arm(
        "vinblastine",
        0.150,
        "vinca class pricing (modelled per-day, not measured); standard canine MCT cytotoxic",
        defeated_by_chemo_resistance=True,
        # Microtubule poisons require mitosis absolutely; a non-dividing cell is spared outright.
        quiescent_retention=0.0,
        adherent_retention=0.50,
        cns_access=_DISTANT_ACCESS_SYSTEMIC,
        momp_dependent=True,
    ),
    # The metronomic regimen is SPLIT into its two components rather than bundled. The first
    # draft of this module priced "metronomic cyclophosphamide + piroxicam" as one arm and marked
    # the bundle defeated_by_chemo_resistance, while report 313 priced piroxicam in urothelial as
    # a separate arm that is NOT chemo-cross-resistant. Pricing the same agent two ways in two
    # diseases, with no reason but which file it sits in, is indefensible, so the bundle is split
    # here to match. Cyclophosphamide is an alkylator and belongs in the cross-resistant tail;
    # piroxicam is a COX-2 inhibitor and does not.
    #
    # Honest consequence: the split moves the untouched-state count from 16 to 0 and changes NO
    # route verdict. The 16 holes were distant-compartment states where unbundled piroxicam
    # contributes only 0.035/day, far below what that compartment requires, so the hole was partly
    # an artefact of the bundling while the real failure is quantitative insufficiency. A metric
    # that moves with a bookkeeping choice and a verdict that does not is worth recording as such.
    Arm(
        "metronomic cyclophosphamide",
        0.045,
        "alkylator share of the oral regimen (modelled per-day, not measured)",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.40,
        adherent_retention=0.70,
        cns_access=_DISTANT_ACCESS_SYSTEMIC,
        momp_dependent=True,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "piroxicam",
        0.035,
        "COX-2 share, priced as in urothelial (PMID:12576466); per-day rate is MODELLED",
        # Not an efflux-substrate cytotoxic, so not in the cross-resistant tail -- the same call
        # report 313 made for this agent in urothelial carcinoma.
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        # Antiangiogenic and Treg-depleting activity does not require the tumour cell to divide,
        # which is why the metronomic schedule and not the pulse schedule covers the persisters.
        quiescent_retention=0.60,
        adherent_retention=0.70,
        cns_access=_DISTANT_ACCESS_SYSTEMIC,
        momp_dependent=True,
        # The COX-2 share of a combined oral regimen is not separately measured in dogs.
        rests_on_a_ceiling=True,
    ),
    Arm(
        "definitive radiation to the primary",
        0.200,
        "linear-quadratic class pricing over a definitive course; per-day rate is MODELLED",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.50,
        adherent_retention=1.00,
        # Local, as in urothelial: the field is the limit.
        cns_access=0.0,
        momp_dependent=False,
    ),
)


def mct_arm_set() -> ProgramArmSet:
    """The canine MCT program as specified above."""
    return ProgramArmSet(
        "canine MCT: toceranib + vinblastine + metronomic cyclophosphamide + piroxicam "
        "+ definitive radiation",
        MCT_ARMS,
    )
