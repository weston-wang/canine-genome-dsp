"""Canine oral melanoma's therapeutic arms, specified mechanistically for the simulation.

Report 312. Disease 3 of 22 (reports 310-311 did lymphoma and osteosarcoma).

Melanoma differs STRUCTURALLY from osteosarcoma in a way the dynamics should expose, and the
difference is mechanistic rather than a matter of degree.

Osteosarcoma's program carries two antigen-INDEPENDENT immune arms: inhaled liposomal IL-2
(NK/LAK, not MHC-restricted -- MHC-low cells are preferred NK targets) and L-MTP-PE (macrophage
activation, antigen-non-specific). Those arms are the natural counter to antigen loss, and they
also retain activity against non-dividing cells.

Melanoma's program carries exactly one non-chemotherapy arm, the Oncept xenogeneic tyrosinase
DNA vaccine, and it is **antigen-DEPENDENT**: it raises a response against tyrosinase, so a
tyrosinase-low or amelanotic population is not covered. Amelanotic variants are a recognised
presentation of canine oral melanoma, not a hypothetical.

That matters because the vaccine is also the only arm with meaningful activity against quiescent
cells -- adaptive effectors do not require their target to divide, while carboplatin's lethality
requires replication. So in melanoma a single trait, antigen loss, defeats the only arm covering
a second trait, quiescence. The two escapes are not independent here, and a program whose
coverage rests on one antigen-dependent arm should fail differently from one resting on two
antigen-independent ones. Whether it does is a question for the dynamics, not for prose.

Canine precedent, verified against PubMed:
  * Oncept -- Grosenbaugh 2011, Am J Vet Res (PMID 22126691): 111 dogs with stage II/III oral
    melanoma and locoregional control achieved; survival until melanoma-attributable death
    significantly improved; median not reached for vaccinates because fewer than half died of
    melanoma within the observation period.

That trial's own design is the weakness to encode: **58 prospectively enrolled dogs against 53
HISTORICAL controls**, not a randomized concurrent arm. A survival comparison against historical
controls bounds the canine value from above, so the vaccine arm carries ``rests_on_a_ceiling``
and an efficacy bracket graded at its adverse end.

A search of PubMed for a later canine study contradicting or confirming that benefit returned
only this same paper. No contradicting result is asserted here, because none was found -- and
per AGENTS.md invariant 7, "not demonstrated in dogs" is not itself a gap. What IS encoded is the
historical-control design the paper states.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "MELANOMA_ARMS",
    "VACCINE_EFFICACY_BRACKET",
    "melanoma_arm_set",
]

#: Grosenbaugh 2011's benefit is measured against HISTORICAL controls, which bounds the canine
#: value from above. The bracket spans that uncertainty and the verdict is graded at its adverse
#: end -- report 308's lesson, and report 311's repeat of it.
VACCINE_EFFICACY_BRACKET: tuple[float, ...] = (0.25, 0.60, 1.00)

#: Oral melanoma's sanctuary burden is regional-nodal and pulmonary, both well perfused.
_SANCTUARY_ACCESS_SYSTEMIC: float = 0.85

MELANOMA_ARMS: tuple[Arm, ...] = (
    Arm(
        "carboplatin",
        0.150,
        "platinum class pricing (modelled per-day, not measured); canine melanoma chemotherapy",
        defeated_by_chemo_resistance=True,
        # Crosslink lethality requires replication; a non-dividing melanoma cell is spared.
        quiescent_retention=0.0,
        adherent_retention=0.50,
        cns_access=_SANCTUARY_ACCESS_SYSTEMIC,
        momp_dependent=True,
    ),
    Arm(
        "toceranib",
        0.120,
        "PMID:19470739 London 2009 class activity (MCT), transferred; per-day rate is MODELLED",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.20,
        adherent_retention=0.60,
        cns_access=_SANCTUARY_ACCESS_SYSTEMIC,
        momp_dependent=True,
        # The rate transfers an MCT result to melanoma, bounding the canine value from above.
        rests_on_a_ceiling=True,
    ),
    Arm(
        "Oncept xenogeneic tyrosinase DNA vaccine",
        0.110,
        "PMID:22126691 Grosenbaugh 2011, 111 dogs vs HISTORICAL controls; rate is MODELLED",
        # THE structural feature of this program: the response is raised against tyrosinase, so a
        # tyrosinase-low or amelanotic population is not covered. This is the one arm that could
        # answer antigen loss, and antigen loss is what defeats it.
        defeated_by_antigen_loss=True,
        defeated_by_chemo_resistance=False,
        # Adaptive effectors do not require the target to divide -- which is why this arm is also
        # the only cover for quiescent cells, and why the two escapes are coupled here.
        quiescent_retention=1.00,
        adherent_retention=0.75,
        cns_access=_SANCTUARY_ACCESS_SYSTEMIC,
        # CTL killing is perforin/granzyme-dominant and substantially caspase-independent.
        momp_dependent=False,
        # Historical controls, not a randomized concurrent arm.
        rests_on_a_ceiling=True,
    ),
)


def melanoma_arm_set(
    *, vaccine_efficacy: float = min(VACCINE_EFFICACY_BRACKET)
) -> ProgramArmSet:
    """The canine oral melanoma program, with the vaccine scaled by its efficacy fraction.

    Defaults to the ADVERSE end of ``VACCINE_EFFICACY_BRACKET``, because the benefit rests on a
    historical-control comparison. Pass a higher fraction for the optimistic case; the verdict of
    record is the adverse one.
    """
    if not 0.0 < vaccine_efficacy <= 1.0:
        raise ValueError("vaccine efficacy fraction must lie in (0, 1]")
    scaled = tuple(
        Arm(
            a.name,
            round(a.kill_per_day * vaccine_efficacy, 6),
            f"{a.source}; efficacy fraction {vaccine_efficacy}",
            defeated_by_chemo_resistance=a.defeated_by_chemo_resistance,
            defeated_by_antigen_loss=a.defeated_by_antigen_loss,
            quiescent_retention=a.quiescent_retention,
            adherent_retention=a.adherent_retention,
            defeated_by_plasticity=a.defeated_by_plasticity,
            cns_access=a.cns_access,
            momp_dependent=a.momp_dependent,
            rests_on_a_ceiling=True,
        )
        if "tyrosinase" in a.name
        else a
        for a in MELANOMA_ARMS
    )
    return ProgramArmSet(
        f"canine oral melanoma: carboplatin + toceranib + Oncept (efficacy {vaccine_efficacy})",
        scaled,
    )
