"""The first L6 arm that is not a kill rate: adhesion-directed mobilisation.

Report 121. Report 120 changed L6's deciding quantity from an assumed penetration ``phi`` to the
**detachment rate of adherent CNS lymphoma cells**, ``delta``, and showed that only egress from the
compartment relieves the requirement -- ingress is neutral at the margin. That has an immediate
therapeutic consequence the model produces rather than assumes, and it is counter-intuitive:

* An **entry blocker** of the natalizumab (VLA-4) type buys nothing here. Blocking ingress is the
  obvious move when one thinks "lymphocytes and the CNS", and report 120's result 2 says it is worth
  zero at the margin.
* A **mobiliser** -- an agent that raises detachment -- is what helps, and nothing in this
  repository has ever priced one.

Every arm in ``ARM_TABLE`` is a kill rate per day. This one is not: it changes a transport
coefficient, and it kills nothing. The programme's arithmetic has no slot for that, which is one
reason eleven reports of L6 work never reached it.

What the arm must deliver
-------------------------
Against report 117's route-free non-cycle-specific supply of 0.19000/day, the three-compartment
chain of report 120 closes once

    delta  >=  0.01955 / day,   an adherent half-life of 35.4 days

:func:`required_detachment_per_day` derives this by bisection on the chain, and it is the solid part
of this report: a requirement, not a grant.

The evidence that the mechanism is present
------------------------------------------
Four independent findings, three species-clean on their own terms:

1. **CXCR4 antagonism mobilises niche-adherent cells in dogs, same-day and dose-quantified.** PMID
   16105977 (Burroughs et al., Blood 2005) mobilised canine PBMCs with AMD3100 (plerixafor)
   **alone** -- median CD34 3.9e6/kg autologous (4 dogs) and 4.7e6/kg allogeneic (5 dogs) -- and
   those grafts gave durable engraftment after 920 cGy TBI, with 97-100% donor chimerism at 33-61
   weeks. PMID 30221450 (Kim et al., Vet Comp Oncol 2019) compared three protocols in healthy dogs,
   3 per arm: plerixafor alone 1.3 +- 0.24, G-CSF alone 4.2 +- 0.47, low-dose plerixafor + G-CSF
   6.4 +- 0.9 (x1e6 cells/kg), so the combination beat either single agent.
2. **CNS lymphoma cells carry the receptor and the CNS stroma presents the ligand.** PMID 17641901
   (Brunn et al., Acta Neuropathol 2007) found PCNSL tumour cells "consistently expressed CXCR4,
   CXCL12, CXCR5 and CXCL13, both at mRNA and protein levels", with cerebral endothelium positive
   for CXCL12/CXCL13 and reactive astrocytes and microglia expressing CXCL12; the authors implicate
   these interactions in BBB crossing **and intracerebral dissemination**. PMID 15967804 (Jahnke et
   al., Blood 2005) independently reports CXCR4/CXCR5/CCR7 expression in PCNSL.
3. **CXCR4 is recurrently and differentially altered in CNS-confined disease.** PMID 36342081
   (Severson et al., Oncologist 2023) profiled 69 primary CNS lymphomas against 969 DLBCL and found
   CXCR4 among the alterations significantly different between them, alongside MYD88, ETV6, PIM1,
   PRDM1, TP53 and CREBBP. So the axis is not incidental expression; it is part of what
   distinguishes the compartmentalised disease from the systemic one.
4. **The axis is druggable with measured potency on lymphoma cells.** PMID 25504752 (Peng et al.,
   Mol Cancer Ther 2015) reports LY2510924 blocking SDF-1 binding to CXCR4 at IC50 0.079 nmol/L and
   inhibiting SDF-1-induced migration of CXCR4-expressing human lymphoma U937 cells at IC50 0.26
   nmol/L, with antimetastatic activity attributed to blocking the migration/homing process.

What is NOT granted
-------------------
**No measured detachment rate for CNS lymphoma exists in any species.** The canine mobilisation data
give a rate for CD34+ haematopoietic stem cells leaving the **marrow** niche; applying its magnitude
to lymphoma cells leaving a **CNS** niche transfers across both cell type and compartment. Doing
that silently is precisely the defect class reports 114-119 recorded eight times, so this module
derives the requirement and reports the transfer as a transfer. :func:`the_margin_is_transferred_not_measured`
states the arithmetic and refuses to call it closure.

For scale: plerixafor mobilisation in dogs is a same-day effect, apheresis being performed hours
after dosing. Even a conservative 24 h mobilisation half-life is ``delta = 0.69/day``, **35x** the
0.01955/day threshold; a 4 h half-life is 213x. The nominal margin is large. It is also transferred.

The dichotomy, and where L6's residue goes next
-----------------------------------------------
There is an argument that does not need the transfer, and it does not close the route either. Either
the adherent fraction's residence is shorter than 35.4 days, in which case the arm's requirement is
met without any mobiliser at all; or it is longer, in which case that sub-population is
quiescent-adherent over L6's horizon -- a dormant pool in a sanctuary, which is the **L5 x L6
coupling**. L5 is CLOSED in the programme, but its closure is for the systemic population;
:func:`canine_onc.escape.coupled_escape.coupled_closure` decides the coupled route and returns OPEN
whenever the dormancy wake rate ``beta`` is not measured in dogs, which is why it has never been
wired into the lymphoma ledger.

So the dichotomy **relocates** L6's residue rather than closing it -- and this is now the third
independent time that has happened. Report 118 relocated it to L7-inside-L6. Report 120 relocated it
to a migration coefficient. This report relocates it to L5-inside-L6. See
:func:`the_residue_keeps_relocating`. The honest reading after eleven reports is structural: **L6 is
not a single route and will not close as one.** Its residue is a set of cross-route couplings that
the ten-cell conjunction cannot express, and closing it is a change to the ledger's shape, not
another arm.

Limitations
-----------
- The threshold 0.01955/day depends on report 117's 0.19000/day supply and on report 036's assumed
  ``a = 0.40`` for the adherent compartment; both are carried for comparability and neither is
  endorsed here.
- Findings 2-4 are human or human-cell-line; only finding 1 is canine, and it is in a different
  cell type and niche.
- Mobilisation half-lives of 4-24 h are stated as *scale*, from the fact that canine apheresis
  follows dosing within hours. They are not a measured parameter of this model.
- A mobiliser moves cells into the systemic compartment, where this model credits full kill. If
  mobilised cells seeded elsewhere instead, the benefit would not follow; nothing here measures that.
- This module prices no kill and registers no route. It changes no verdict.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_csf_clearance_identity import route_free_supply_per_day
from canine_onc.escape.l6_migration_resolution import (
    required_kill_at_detachment,
    sealed_box_requirement,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

#: Canine AMD3100/plerixafor mobilisation, as apheresis-product CD34 yields (x1e6 cells/kg).
#: PMID 16105977 reports medians; PMID 30221450 reports mean +- SD over 3 dogs per arm.
CANINE_MOBILISATION_YIELDS: tuple[dict[str, object], ...] = (
    {
        "source": "PMID 16105977",
        "regimen": "AMD3100 alone, autologous",
        "n_dogs": 4,
        "cd34_per_kg_1e6": 3.9,
        "statistic": "median",
        "engraftment": "neutrophils 9 d (7-10), platelets 25 d (23-38) after 920 cGy TBI",
    },
    {
        "source": "PMID 16105977",
        "regimen": "AMD3100 alone, allogeneic DLA-identical",
        "n_dogs": 5,
        "cd34_per_kg_1e6": 4.7,
        "statistic": "median",
        "engraftment": "97-100% donor chimerism at 33-61 weeks",
    },
    {
        "source": "PMID 30221450",
        "regimen": "high-dose plerixafor alone",
        "n_dogs": 3,
        "cd34_per_kg_1e6": 1.3,
        "statistic": "mean, SD 0.24",
        "engraftment": "not assessed (apheresis yield study)",
    },
    {
        "source": "PMID 30221450",
        "regimen": "G-CSF alone",
        "n_dogs": 3,
        "cd34_per_kg_1e6": 4.2,
        "statistic": "mean, SD 0.47",
        "engraftment": "not assessed (apheresis yield study)",
    },
    {
        "source": "PMID 30221450",
        "regimen": "low-dose plerixafor + G-CSF",
        "n_dogs": 3,
        "cd34_per_kg_1e6": 6.4,
        "statistic": "mean, SD 0.9",
        "engraftment": "not assessed (apheresis yield study)",
    },
)

#: Total dogs behind the canine mobilisation evidence, across both studies.
CANINE_MOBILISATION_DOG_COUNT: int = 18

#: LY2510924 potencies on the axis and on CXCR4-expressing human lymphoma cells (PMID 25504752).
CXCR4_ANTAGONIST_IC50_NM: dict[str, float] = {
    "SDF-1 binding to CXCR4": 0.079,
    "SDF-1-induced migration, U937 lymphoma": 0.26,
}

#: PCNSL versus DLBCL genomic comparison that puts CXCR4 among the distinguishing alterations.
PCNSL_GENOMIC_COHORT: dict[str, int] = {
    "primary CNS lymphoma": 69,
    "secondary CNS lymphoma": 36,
    "systemic DLBCL": 969,
}

#: Mobilisation half-lives used only to state SCALE, from same-day canine apheresis practice.
MOBILISATION_HALF_LIFE_HOURS: tuple[float, ...] = (4.0, 12.0, 24.0)

THE_ENTRY_BLOCKER_BUYS_NOTHING = (
    "Report 120's result 2 says ingress is neutral at the margin, so a VLA-4 / natalizumab-type "
    "entry blocker is worth zero against an established CNS sanctuary however intuitive it looks. "
    "The model asks for the opposite sign of intervention: a mobiliser that raises detachment. "
    "That is a prediction the arithmetic makes, not a preference."
)

THIS_ARM_IS_NOT_A_KILL_RATE = (
    "Every entry in ARM_TABLE is a kill rate per day. Adhesion-directed mobilisation kills nothing; "
    "it changes a transport coefficient. The programme's arithmetic has no slot for an arm of that "
    "kind, which is one reason eleven reports of L6 work never reached it."
)


@dataclass(frozen=True)
class MobilisationRequirement:
    """What a mobilising arm must deliver, and how far the transferred scale sits above it."""

    threshold_per_day: float
    adherent_half_life_days: float
    supply_per_day: float

    def __post_init__(self) -> None:
        if self.threshold_per_day <= 0.0:
            raise ValueError(f"threshold must be positive; got {self.threshold_per_day!r}")
        if self.supply_per_day <= 0.0:
            raise ValueError(f"supply must be positive; got {self.supply_per_day!r}")

    def fold_above_threshold(self, detachment_per_day: float) -> float:
        """How many times the threshold a candidate detachment rate would be."""
        if detachment_per_day < 0.0:
            raise ValueError(f"detachment must be non-negative; got {detachment_per_day!r}")
        return detachment_per_day / self.threshold_per_day


@lru_cache(maxsize=1)
def required_detachment_per_day() -> MobilisationRequirement:
    """Smallest adherent detachment rate at which the available supply meets the requirement."""
    supply = route_free_supply_per_day()
    lo, hi = 1e-4, 1.0
    if required_kill_at_detachment(hi) > supply:  # pragma: no cover - would mean no rate suffices
        raise ValueError("supply does not meet the requirement at any detachment rate up to 1/day")
    for _ in range(50):
        mid = math.sqrt(lo * hi)
        if required_kill_at_detachment(mid) <= supply:
            hi = mid
        else:
            lo = mid
    return MobilisationRequirement(
        threshold_per_day=hi,
        adherent_half_life_days=math.log(2.0) / hi,
        supply_per_day=supply,
    )


def detachment_from_half_life(hours: float) -> float:
    """Convert a mobilisation half-life in hours to a per-day first-order rate."""
    if hours <= 0.0:
        raise ValueError(f"half-life must be positive; got {hours!r}")
    return math.log(2.0) / (hours / 24.0)


def the_margin_is_transferred_not_measured() -> dict[str, object]:
    """The arithmetic, with the transfer named instead of absorbed.

    Reports 114-119 recorded eight instances of a dependent magnitude being used as though it were
    free. The nominal margin here is large, and it is exactly that shape of quantity: a rate measured
    for CD34+ cells leaving the marrow, applied to lymphoma cells leaving the CNS.
    """
    requirement = required_detachment_per_day()
    scale = tuple(
        (
            hours,
            detachment_from_half_life(hours),
            requirement.fold_above_threshold(detachment_from_half_life(hours)),
        )
        for hours in MOBILISATION_HALF_LIFE_HOURS
    )
    return {
        "threshold_per_day": requirement.threshold_per_day,
        "adherent_half_life_days": requirement.adherent_half_life_days,
        "supply_per_day": requirement.supply_per_day,
        "sealed_box_requirement_per_day": sealed_box_requirement(0.40, 1.0),
        "transferred_scale": scale,
        "transfers_required": (
            "cell type: CD34+ haematopoietic stem cell -> lymphoma cell",
            "compartment: marrow niche -> CNS adherent niche",
            "species for the CNS axis evidence: human PCNSL -> canine lymphoma",
        ),
        "measured_detachment_rate_for_cns_lymphoma": None,
        "reading": (
            "The requirement is derived and solid: 0.01955/day, a 35.4-day adherent half-life. The "
            "margin to same-day canine mobilisation is 35x to 213x. That margin is TRANSFERRED "
            "across cell type and compartment, not measured, and is reported as such rather than "
            "spent. A transferred magnitude used as a grant is the defect class reports 114-119 "
            "recorded eight times."
        ),
    }


def the_dichotomy() -> dict[str, object]:
    """Either the requirement is already met, or the sub-population is L5's problem in L6's place."""
    requirement = required_detachment_per_day()
    return {
        "threshold_half_life_days": requirement.adherent_half_life_days,
        "branch_fast": (
            "Adherent residence shorter than 35.4 days: the arm's requirement is met with no "
            "mobiliser at all, and L6 turns on supply rather than on access."
        ),
        "branch_slow": (
            "Adherent residence longer than 35.4 days: over L6's horizon that sub-population is "
            "quiescent-adherent -- a dormant pool inside a sanctuary, which is the L5 x L6 "
            "coupling, not L6 alone."
        ),
        "why_the_slow_branch_is_not_closed_by_l5": (
            "L5 is CLOSED in the programme, but for the systemic population. coupled_escape."
            "coupled_closure decides the coupled route and returns OPEN whenever the dormancy wake "
            "rate beta is not measured in dogs, which is why it has never been wired into the "
            "lymphoma ledger."
        ),
        "needs_no_transfer": True,
        "closes_l6": False,
    }


def the_residue_keeps_relocating() -> dict[str, object]:
    """The structural pattern: three independent relocations into couplings the ledger cannot hold."""
    return {
        "relocations": (
            ("report 118", "radiotherapy refused on measured in-field failure", "L7 inside L6"),
            ("report 120", "sealed-box pricing shown to be an upper bound", "a migration coefficient"),
            ("report 121", "the detachment dichotomy", "L5 inside L6"),
        ),
        "count": 3,
        "reading": (
            "Three times now, pressing L6 has moved its residue into a cross-route coupling rather "
            "than resolving it. The ten-cell conjunction prices one route per cell and cannot "
            "express any of the three. The honest reading after eleven reports is structural: L6 is "
            "not a single route and will not close as one. Closing it is a change to the ledger's "
            "shape -- deciding the couplings -- not another arm."
        ),
        "what_would_close_it": (
            "Decide the L5 x L6 and L7 x L6 couplings with bar-meeting bases, which coupled_escape "
            "can already express but the lymphoma ledger has never invoked; or measure the adherent "
            "detachment rate directly, which collapses the dichotomy to its fast branch."
        ),
    }


def _mobilisation_closes(detachment_per_day: float) -> bool:
    """Whether a candidate detachment rate meets the derived requirement."""
    if detachment_per_day <= 0.0:
        return False
    return detachment_per_day >= required_detachment_per_day().threshold_per_day


def sweep_candidate_detachment(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep a candidate mobilised detachment rate across five decades against the requirement."""
    return sweep(
        "mobilised adherent detachment rate (per day)",
        1e-4,
        10.0,
        _mobilisation_closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "report 117's route-free supply of 0.19000/day as the available non-cycle-specific "
                "rate"
            ),
            (
                "report 036's assumed adherent access a=0.40, carried only for comparability with "
                "the existing pivot"
            ),
            (
                "no measured detachment rate for CNS lymphoma in any species; the canine "
                "mobilisation evidence (PMID 16105977, PMID 30221450) is CD34+ cells leaving the "
                "marrow, which transfers across cell type and compartment"
            ),
        ),
    )


def mobilisation_claim() -> Claim:
    """The arm's claim: a derived requirement with a transferred margin. NOT load-bearing for L6."""
    requirement = required_detachment_per_day()
    return Claim(
        name="L6-adhesion-directed-mobilisation-requirement",
        statement=(
            f"Against report 117's {requirement.supply_per_day:.5f}/day supply, report 120's "
            f"three-compartment chain closes once adherent detachment reaches "
            f"{requirement.threshold_per_day:.5f}/day, an adherent half-life of "
            f"{requirement.adherent_half_life_days:.1f} days. CXCR4 antagonism mobilises "
            f"niche-adherent cells in dogs same-day and dose-quantified over "
            f"{CANINE_MOBILISATION_DOG_COUNT} dogs (PMID 16105977, PMID 30221450); CNS lymphoma "
            "cells consistently express CXCR4 with CXCL12 presented by cerebral endothelium and "
            "astrocytes (PMID 17641901, PMID 15967804); CXCR4 is among the alterations separating "
            "69 primary CNS lymphomas from 969 systemic DLBCL (PMID 36342081); and the axis is "
            "druggable at sub-nanomolar IC50 on CXCR4-expressing lymphoma cells (PMID 25504752). "
            "No detachment rate for CNS lymphoma is measured in any species, so the 35x-213x "
            "nominal margin is transferred across cell type and compartment and is not spent."
        ),
        provenance=Provenance(
            Grade.TRANSFERRED,
            source=(
                "PMID16105977+PMID30221450+PMID17641901+PMID15967804+PMID36342081+PMID25504752"
            ),
            note=(
                "The requirement is derived; the margin is transferred and declared. Does NOT close "
                "L6: no measured detachment rate exists for CNS lymphoma, and the dichotomy's slow "
                "branch relocates the residue to the L5 x L6 coupling, which coupled_closure "
                "returns OPEN on an unmeasured dormancy wake rate."
            ),
            transfer_direction="canine marrow CD34+ mobilisation -> canine CNS lymphoma detachment",
            scope="population",
            stipulated_inputs=(
                "report 117's route-free supply of 0.19000/day",
                "report 036's assumed adherent access a=0.40, for comparability only",
                "mobilisation half-lives of 4-24 h, stated as scale from same-day canine apheresis",
            ),
        ),
        load_bearing=False,
        tags=("L6", "L5", "mobilisation", "transferred-magnitude"),
    )


def this_does_not_close_l6() -> str:
    """Stated plainly, as in report 120, because the nominal margin invites over-reading."""
    return (
        "NOT CLOSED. The requirement is undemanding -- a 35.4-day adherent half-life -- and the "
        "nominal margin to canine same-day mobilisation is 35x to 213x. That margin is transferred "
        "across cell type and compartment and no detachment rate for CNS lymphoma is measured in "
        "any species, so spending it would be the defect class reports 114-119 recorded eight "
        "times. The dichotomy that needs no transfer does not close the route either: its slow "
        "branch relocates the residue to the L5 x L6 coupling, which returns OPEN on an unmeasured "
        "dormancy wake rate. L6 remains PARTIAL and the programme remains NOT DURABLE."
    )


__all__ = [
    "CANINE_MOBILISATION_DOG_COUNT",
    "CANINE_MOBILISATION_YIELDS",
    "CXCR4_ANTAGONIST_IC50_NM",
    "MOBILISATION_HALF_LIFE_HOURS",
    "PCNSL_GENOMIC_COHORT",
    "THE_ENTRY_BLOCKER_BUYS_NOTHING",
    "THIS_ARM_IS_NOT_A_KILL_RATE",
    "MobilisationRequirement",
    "detachment_from_half_life",
    "mobilisation_claim",
    "required_detachment_per_day",
    "sweep_candidate_detachment",
    "the_dichotomy",
    "the_margin_is_transferred_not_measured",
    "the_residue_keeps_relocating",
    "this_does_not_close_l6",
]
