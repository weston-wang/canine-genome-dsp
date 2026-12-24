"""Osteosarcoma's therapeutic arms, specified mechanistically for the program simulation.

Report 311. The second disease wired end to end (report 310 did lymphoma).

Every arm here is a real agent with canine precedent, and every trait-interaction rule is a
mechanistic claim with its reasoning stated. The kill rates are CLASS-PRICED MODELLED
REQUIREMENTS, not measured per-day rates -- no canine study reports a per-day log-kill for any of
these agents -- and they are labelled as such in each ``source``. What the canine trials
establish is that the agent has activity in this disease; the per-day rate is the modelling step.

**The sanctuary compartment for osteosarcoma is the LUNG, not the CNS.** The simulator's
``cns_access`` parameter models access to a differentially-perfused sanctuary compartment, and
for canine OSA that compartment is the pulmonary metastatic bed. This matters for the verdict
and cuts against an easy closure: the lung is NOT a pharmacokinetic sanctuary. It is the
best-perfused organ in the body, and systemic agents reach it. Dogs with OSA die of pulmonary
metastasis despite adequate drug delivery, so the escape there is STATE-based -- quiescence,
chemoresistance, niche adhesion -- not access-based. Accordingly the systemic arms below carry
HIGH sanctuary access, which makes the simulation's remaining open routes harder to dismiss:
they cannot be blamed on a drug failing to arrive.

The one arm with genuinely compartment-specific delivery is inhaled liposomal IL-2, which is
nebulised into the compartment itself.

Canine precedents, verified against PubMed:
  * toceranib + losartan -- Regan 2022, Clin Cancer Res (PMID 34580111): 28 dogs with lung
    metastatic OSA, 50% clinical benefit rate; losartan blocks CCL2-CCR2 monocyte recruitment.
  * inhaled liposomal IL-2 -- Khanna 1997, Cancer (PMID 9083164): 2/4 dogs with metastatic
    pulmonary OSA had COMPLETE regression, stable beyond 12 and 20 months.
  * L-MTP-PE -- Kurzman 1994, Cancer Biother (PMID 7529085): MONOCYTE ACTIVATION IN NORMAL DOGS
    (3.5-fold monocyte rise with recombinant canine G-CSF, increased cytostatic activity after
    L-MTP-PE), with NO tumour outcome reported. Report 350 corrected this line, which claimed
    the paper showed an improved metastasis-free interval in canine OSA.
  * toceranib monotherapy activity -- London 2009, Clin Cancer Res (PMID 19470739): the pivotal
    randomized placebo-controlled canine trial (in MCT; transferred here as class activity, and
    flagged as a ceiling because of it).

Losartan is NOT priced as a standalone cytotoxic arm. It is not cytotoxic -- it blocks monocyte
recruitment -- and giving it a kill rate of its own would invent a mechanism. It is priced only
as part of the combination Regan 2022 actually measured.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import (
    SANCTUARY_ACCESS_DISSEMINATED,
    Arm,
    ProgramArmSet,
)

__all__ = [
    "IL2_DURABLE_FRACTION_BRACKET",
    "OSTEOSARCOMA_ARMS",
    "osteosarcoma_arm_set",
]

#: Khanna 1997 measured the immune arm LOSING potency under continued dosing: mean BAL effector
#: lytic activity was significantly above pretreatment at day 15 (P = 0.01) and NO LONGER
#: significantly above it by day 30, with canine anti-human-IL-2 antibodies detected in ALL dogs.
#: A 720-day simulation that prices this arm at its peak rate for the whole horizon is pricing a
#: potency the canine data says does not persist. The first pass of this module did exactly that
#: -- it gave both immune arms no trait vulnerability AND constant potency, and unsurprisingly
#: nothing escaped. Against that, 2/4 dogs had durable complete regression stable past 12 and 20
#: months, which is a real outcome and cannot be priced at zero either.
#:
#: Both facts are true, so the durable fraction is a BRACKET and the verdict is graded at its
#: ADVERSE end -- report 308's lesson, which cost four corrections to learn: a margin graded at
#: the favourable corner of an unmeasured parameter is not a margin.
IL2_DURABLE_FRACTION_BRACKET: tuple[float, ...] = (0.10, 0.35, 1.00)

_PULMONARY_ACCESS_INHALED: float = 1.00

OSTEOSARCOMA_ARMS: tuple[Arm, ...] = (
    Arm(
        "carboplatin",
        0.150,
        "platinum class pricing (modelled per-day, not measured); standard canine OSA adjuvant",
        defeated_by_chemo_resistance=True,
        # Platinum lethality requires replication to convert crosslinks into lethal lesions, so a
        # non-dividing cell is essentially spared. This is the mechanistic reason adjuvant
        # chemotherapy delays but does not prevent pulmonary metastasis.
        quiescent_retention=0.0,
        adherent_retention=0.50,
        cns_access=SANCTUARY_ACCESS_DISSEMINATED,
        momp_dependent=True,
    ),
    Arm(
        "toceranib + losartan",
        0.120,
        "PMID:34580111 Regan 2022, 50% clinical benefit in 28 dogs; per-day rate is MODELLED",
        # Toceranib inhibits a signalling node (KIT/VEGFR2/PDGFRbeta), so a bypass lesion in the
        # cross-resistant tail defeats it; that is what this flag models.
        defeated_by_chemo_resistance=True,
        # Partly antiangiogenic and partly monocyte-directed (losartan), neither of which
        # requires the tumour cell to divide -- hence non-zero, but the direct RTK component does.
        quiescent_retention=0.25,
        adherent_retention=0.60,
        cns_access=SANCTUARY_ACCESS_DISSEMINATED,
        # RTK withdrawal kills through BIM induction and BAX/BAK activation, so an
        # anti-apoptotic buffer blocks it -- the same reasoning report 086 applied to
        # prednisolone.
        momp_dependent=True,
        # The per-day rate transfers London 2009's MCT activity as a class rate; that bounds the
        # canine OSA value from above.
        rests_on_a_ceiling=True,
    ),
    Arm(
        "inhaled liposomal IL-2",
        0.100,
        "PMID:9083164 Khanna 1997, 2/4 complete regression of pulmonary OSA; rate is MODELLED",
        # NK/LAK effectors are not cross-resistant with chemotherapy: different lethal mechanism.
        defeated_by_chemo_resistance=False,
        # NK killing is not MHC-restricted. Antigen loss does not nullify it -- MHC-low cells are
        # PREFERRED NK targets -- so this arm is the natural counter to the L2/L9 antigen-loss
        # route rather than a victim of it.
        defeated_by_antigen_loss=False,
        # Perforin/granzyme lysis does not require the target to divide.
        quiescent_retention=1.00,
        adherent_retention=0.80,
        # Nebulised into the sanctuary compartment itself.
        cns_access=_PULMONARY_ACCESS_INHALED,
        # Perforin pore formation and granzyme-mediated death are substantially
        # caspase-independent and do not require MOMP, so L4's buffer does not block this arm.
        momp_dependent=False,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "L-MTP-PE",
        0.080,
        # REPORT 350 CORRECTED THIS SOURCE. It claimed "improved metastasis-free interval",
        # which PMID 7529085 does not report. Kurzman 1994 measured MONOCYTE ACTIVITY IN NORMAL
        # DOGS given recombinant canine G-CSF with L-MTP-PE. It carries NO tumour outcome.
        "PMID:7529085 Kurzman 1994 Cancer Biother: MONOCYTE ACTIVATION IN NORMAL DOGS -- a "
        "3.5-fold rise in monocyte counts with recombinant canine G-CSF and increased monocyte "
        "cytostatic activity after L-MTP-PE. A MECHANISM anchor with NO tumour outcome of any "
        "kind reported, so it cannot support a metastasis-free interval; rate is MODELLED",
        # Macrophage activation is antigen-non-specific and not chemo-cross-resistant.
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.90,
        # Activated macrophages reach stroma-contacted cells; CAM-DR is a drug-penetration and
        # survival-signalling mechanism, not a shield against phagocyte contact.
        adherent_retention=0.90,
        cns_access=SANCTUARY_ACCESS_DISSEMINATED,
        momp_dependent=False,
        rests_on_a_ceiling=True,
    ),
)


def osteosarcoma_arm_set(
    *, il2_durable_fraction: float = min(IL2_DURABLE_FRACTION_BRACKET)
) -> ProgramArmSet:
    """The canine OSA program, with the immune arms scaled by their DURABLE potency fraction.

    Defaults to the ADVERSE end of ``IL2_DURABLE_FRACTION_BRACKET``, because canine sinonasal
    alpha taught this programme what happens when a margin is read off the favourable corner of
    a parameter nobody has measured (report 308, four corrections). Pass a higher fraction to see
    the optimistic case; the verdict of record is the adverse one.

    The scaling applies to the two antibody-exposed immune arms. L-MTP-PE is scaled with IL-2
    because it is the same class of argument -- a durable immune effect asserted over two years
    from a trial that measured a metastasis-free interval -- and leaving it unscaled would move
    the weakness from one arm to its neighbour.
    """
    if not 0.0 < il2_durable_fraction <= 1.0:
        raise ValueError("durable fraction must lie in (0, 1]")
    scaled = tuple(
        Arm(
            a.name,
            round(a.kill_per_day * il2_durable_fraction, 6),
            f"{a.source}; durable fraction {il2_durable_fraction}",
            defeated_by_chemo_resistance=a.defeated_by_chemo_resistance,
            defeated_by_antigen_loss=a.defeated_by_antigen_loss,
            quiescent_retention=a.quiescent_retention,
            adherent_retention=a.adherent_retention,
            defeated_by_plasticity=a.defeated_by_plasticity,
            cns_access=a.cns_access,
            momp_dependent=a.momp_dependent,
            rests_on_a_ceiling=True,
        )
        if a.name in ("inhaled liposomal IL-2", "L-MTP-PE")
        else a
        for a in OSTEOSARCOMA_ARMS
    )
    return ProgramArmSet(
        "canine OSA: carboplatin + toceranib/losartan + inhaled IL-2 + L-MTP-PE "
        f"(immune durable fraction {il2_durable_fraction})",
        scaled,
    )
