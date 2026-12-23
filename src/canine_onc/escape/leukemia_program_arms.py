"""Canine leukemia: the one disease whose growth bar is its defining problem.

Report 319. Disease 10 of 22 (reports 310-318).

Leukemia carries the highest growth bar in ``per_disease_bars_19`` by a wide margin -- 0.12/day
against 0.02-0.05 for every other disease in that table, and 0.09 for the three with no entry.
Report 316 established that the simulation had been applying a single 0.090/day bar to all 22
diseases; leukemia is the disease that bar most UNDERSTATED, so its verdict is the one most
likely to move in the pessimistic direction once the correct bar is wired in.

That is not a modelling artefact. A per-day growth bar of 0.12 is a doubling time near 5.8 days,
and it is why report 307 found leukemia's burden at 11.80-12.95 logs with maximum tolerated
total-body irradiation reaching only 7.54 logs -- ``any_schedule_closes`` False, smallest
shortfall 4.26 logs. Leukemia was closed in that report by a REPLACEMENT mechanism, not by
out-killing the disease: allogeneic haematopoietic transplant does not merely add log-kill, it
substitutes the marrow compartment, and the graft-versus-leukemia effect that follows is an
allogeneic immune arm rather than a cytotoxic one.

That makes leukemia structurally closer to CTVT (report 316) than to any solid tumour here. In
both, the decisive arm is ALLOGENEIC: an immune response against cells that are genetically
foreign to the effector population. CTVT's tumour is the allograft and the host rejects it; in
leukemia the GRAFT is foreign and it attacks the host's residual disease. Either way the arm is
not defeated by antigen loss in the way a self-antigen vaccine is, because the disparity is
genome-wide rather than one gene product -- the argument report 312 made in reverse.

Canine precedent, verified against PubMed:
  * Georges 2003 (PMID 12774055) and the Seattle canine transplant programme established dog
    leukocyte antigen-matched allogeneic marrow transplantation with sustained engraftment, the
    model on which human practice was built.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "LEUKEMIA_ARMS",
    "LEUKEMIA_IS_CLOSED_BY_REPLACEMENT_NOT_BY_LOG_KILL",
    "leukemia_arm_set",
]

#: Report 307's finding, carried forward: no irradiation schedule out-kills this disease, so the
#: closure rests on substituting the marrow compartment rather than on added log-kill.
LEUKEMIA_IS_CLOSED_BY_REPLACEMENT_NOT_BY_LOG_KILL: bool = True

#: Leukemia is a disseminated disease: every compartment is seeded from the outset.
_ACCESS_SYSTEMIC: float = 0.90

LEUKEMIA_ARMS: tuple[Arm, ...] = (
    Arm(
        "total-body irradiation (conditioning)",
        0.200,
        "PMID:12774055 conditioning for canine allogeneic transplant; MODELLED per-day rate. "
        "Report 307: maximum tolerated TBI reaches 7.54 logs against an 11.80-12.95 log burden, "
        "so this arm CANNOT close the disease alone",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.50,
        adherent_retention=1.00,
        cns_access=_ACCESS_SYSTEMIC,
        momp_dependent=False,
        # Dose is capped by normal-tissue tolerance, which is exactly a ceiling.
        rests_on_a_ceiling=True,
    ),
    Arm(
        "graft-versus-leukemia (allogeneic effector)",
        0.150,
        "PMID:12774055 DLA-matched canine allogeneic marrow transplant with sustained "
        "engraftment; per-day rate is MODELLED. The disparity is GENOME-WIDE, not one gene "
        "product, which is why antigen loss does not defeat it -- report 312's argument inverted",
        # As in CTVT (report 316): an allogeneic disparity cannot be switched off the way a
        # self-antigen can. Minor histocompatibility antigens span the proteome.
        defeated_by_antigen_loss=False,
        defeated_by_chemo_resistance=False,
        # Adaptive effectors do not require the target to divide.
        quiescent_retention=1.00,
        adherent_retention=0.85,
        cns_access=_ACCESS_SYSTEMIC,
        momp_dependent=False,
    ),
    Arm(
        "cytarabine + cyclophosphamide induction",
        0.160,
        "antimetabolite/alkylator induction class pricing; per-day rate is MODELLED",
        defeated_by_chemo_resistance=True,
        # S-phase dependent: a non-dividing blast is spared.
        quiescent_retention=0.0,
        adherent_retention=0.60,
        cns_access=_ACCESS_SYSTEMIC,
        momp_dependent=True,
    ),
)


def leukemia_arm_set() -> ProgramArmSet:
    """The canine leukemia program as specified above."""
    return ProgramArmSet(
        "canine leukemia: TBI conditioning + graft-versus-leukemia + induction",
        LEUKEMIA_ARMS,
    )
