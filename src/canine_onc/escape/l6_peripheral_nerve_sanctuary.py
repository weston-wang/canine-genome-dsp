"""The L6 compartment the platform had never enumerated, and where its deficit actually is.

Report 132 found that L6 could not be closed by any arm while the partition was short against
the named external taxonomy: peripheral nerve involvement, "a frequent feature of" PTCL at 16
of 37 dogs, appeared nowhere in ``canine_onc``. This module closes that enumeration gap with
canine evidence, and then decides the compartment.

Closing the gap makes L6 worse, not better
------------------------------------------
``l6_site_resolution`` now carries a fourth sub-compartment. It is reached by **neither** the
intraventricular nor the systemic route, so under report 120's rule it is the binding
sub-compartment -- it displaced the intraparenchymal one, which is merely deep. Enumerating a
compartment is not serving it. L6 is now better characterised and no better served.

Correcting ``binding_subcompartment`` was part of the same work: it ranked unreached
compartments by ``characteristic_depth_mm`` alone, which scores a barrier-limited compartment
0.0 and would have let a 10 mm parenchymal compartment outrank a compartment nothing reaches
at all. Accessibility now dominates depth, and depth only breaks ties inside an accessibility
class.

The evidence that the compartment exists in dogs
------------------------------------------------
The named taxonomy's own 37-dog necropsy cohort (PMID 27511313), plus four independent
canine reports spanning both lineages: PMID 40702997 (CD3+, thickened spinal nerve roots and
ganglia, intraneural and intra-ganglionic infiltration), PMID 24419974 (T-cell, radial nerves
and caudal brachial plexus, C8 spinal nerve biopsy), PMID 30129396 (CD3+/CD20+ PTCL,
peripheral nerve bundles infiltrated in various organs with normal-sized peripheral lymph
nodes) and PMID 21900543 (B-cell, femoral nerve, CD79a+/Pax5+, complete limb paralysis, bone
marrow spared). It is dominated by PTCL but is not confined to T-cell lineage.

The refusal rests on experiments that were run
----------------------------------------------
Two of those canine cases record therapy given and the compartment not cleared. PMID 40702997:
chemotherapy with "no improvement of clinical signs" and CSF reanalysis still showing
pleocytosis. PMID 24419974: lomustine -- a CNS-penetrant nitrosourea -- with irradiation,
"however, this therapy was ineffective". Report 034's rule applies unchanged: a finite outcome
refutes and only censored survival closes. This is a measurement inside the compartment.

Where the deficit is, and where it is not
-----------------------------------------
This compartment is the first in L6 whose **effector problem is solved by a measured
biological process rather than argued from anatomy**, and the arithmetic says the effector is
not the constraint.

* **The effector is resident and renewable.** Peripheral nerve carries two spatially separated
  resident macrophage subsets, Relma+Mgl1+ in the epineurium and Relma-Mgl1- in the
  endoneurium (PMID 32284604, fate-mapping plus single-cell transcriptomics; reviewed in
  PMID 32322888).
* **It is sufficient for antibody-directed phagocytosis inside the nerve.** With circulating
  mononuclear cells depleted by at least 95% and infiltrating endoneurial macrophages halved,
  "phagocytic macrophages originating from the resident endoneurial population may be
  sufficient to engage in demyelination initiated by anti-myelin antibodies" (PMID 29153611).
  That is the ADCP effector requirement, measured in this compartment.
* **The pool has no boundary to cross.** Unlike the CNS, "monocyte-derived macrophages that
  develop during injury can engraft efficiently in the pool of resident peripheral nervous
  system macrophages", and resident cells "become replaced by bone-marrow-derived macrophages
  over time" (PMID 32284604). An effector modified in the circulation, where it is freely
  accessible, carries the modification across the barrier itself. This is literally report
  126's requirement -- a reach that is not a geometry, carried by a process without a front --
  met by cell trafficking rather than by diffusion or convection.
* **And the rate already clears the bar without any modifier.** Under report 132's measured
  cycle bound, the worst corner of the resident bracket is 0.3304/day against a guarded bar of
  0.099/day. The multiplier required is 0.2996, i.e. below one. The effector-modifying term
  report 131 built is not needed here, and the monocyte-replacement route is therefore
  reported as structure rather than used as a load-bearing step.

**The deficit is the target surface signal.** ``l6_effector_reach`` already established that
CD47 blockade "is only effective in combination with the presence of prophagocytic signals
such as calreticulin and phosphatidylserine" -- it releases a brake and supplies no
accelerator. In this compartment that requirement bites twice over:

1. An opsonin must reach the endoneurium. The blood-nerve barrier is not uniform -- ganglionic
   endoneurial vessels are more permeable than those of nerve trunks, with fenestrations and
   open intercellular junctions (PMID 1960538) -- and the canine case with intra-ganglionic
   disease (PMID 40702997) sits at exactly that window. But nerve **trunks** and nerve bundles
   "in various organs" (PMID 30129396) have no such window, and under report 120's rule the
   sealed part sets the requirement.
2. The target must carry something to opsonise. The subtype this compartment is associated
   with is PTCL, and the platform's only priced opsonin is a caninized anti-CD20 mAb. One
   canine case was CD3+/**CD20+** (PMID 30129396) and one was frankly B-cell (PMID 21900543),
   so the target exists in part of the compartment -- but a pan-T opsonin for the rest is not
   in this platform at any rate, and a phosphatidylserine-exposing partner would itself have to
   cross the same barrier.

This is the fourth instance of the structural defect ``l6_effector_reach`` named: the ARM_TABLE
prices kill rates, and what this compartment needs is an agent that changes a **target**
surface and kills nothing. Report 131 supplied the effector-modifying term; the target-marking
term is still missing, and this module does not invent one.

What this module does not do
----------------------------
It registers no route, derives no canine rate for this compartment, and promotes nothing.
**L6 stays PARTIAL and the lymphoma programme stays NOT DURABLE**, now over a four-part
partition whose binding member is the one added here.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.effector_modifier_term import measured_repolarisation_multiplier
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_effector_reach import effector_to_target_bracket
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_perivascular_effector_composition import (
    measured_cycle_bound_days,
    phagocytic_index_increments,
)
from canine_onc.escape.l6_site_resolution import (
    L6_SUBCOMPARTMENTS,
    SYSTEMIC_THERAPY_FAILED_IN_THE_NERVE_COMPARTMENT,
    THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART,
    binding_subcompartment,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "CIRCULATING_DEPLETION_FRACTION",
    "ENDONEURIAL_EFFECTOR_IS_SUFFICIENT",
    "NERVE_MACROPHAGE_SUBSETS",
    "REPLACEMENT_RATE_SWEEP_PER_DAY",
    "THE_BARRIER_IS_NOT_UNIFORM",
    "THE_DEFICIT_IS_THE_TARGET_SURFACE_SIGNAL",
    "THE_POOL_HAS_NO_BOUNDARY_TO_CROSS",
    "TREATMENT_WINDOW_DAYS",
    "NerveArmRequirement",
    "closing_the_gap_made_l6_worse",
    "decide_peripheral_nerve_compartment",
    "modified_fraction_after",
    "nerve_claim",
    "replacement_rate_for_fraction",
    "resident_nerve_rate_bracket",
    "sweep_replacement_rate",
    "the_compartment_is_enumerated_not_served",
    "the_effector_is_not_the_constraint",
]

#: The two resident peripheral-nerve macrophage subsets (PMID 32284604).
NERVE_MACROPHAGE_SUBSETS: tuple[str, ...] = (
    "Relma+ Mgl1+ epineurial",
    "Relma- Mgl1- endoneurial",
)

#: Depletion of circulating mononuclear cells under which the resident endoneurial population
#: was still sufficient for antibody-initiated demyelination (PMID 29153611).
CIRCULATING_DEPLETION_FRACTION: float = 0.95

#: Monocyte-to-resident replacement rate in peripheral nerve, per day. **ASSUMED and swept.**
#: PMID 32284604 establishes that replacement and engraftment happen and does not give a rate;
#: no canine value exists. It carries no closure weight here and nothing in the decision rests
#: on it, because the resident rate already clears the bar unmodified.
REPLACEMENT_RATE_SWEEP_PER_DAY: tuple[float, float] = (0.005, 0.5)

#: Window over which replacement is evaluated, days. A conventional canine lymphoma induction
#: block; used only to express the replacement requirement, never as a measured duration.
TREATMENT_WINDOW_DAYS: float = 21.0

ENDONEURIAL_EFFECTOR_IS_SUFFICIENT: str = (
    "PMID 29153611 depleted circulating mononuclear cells by at least 95% and halved "
    "infiltrating endoneurial macrophages, and antibody-initiated demyelination still "
    "proceeded: 'phagocytic macrophages originating from the resident endoneurial population "
    "may be sufficient to engage in demyelination initiated by anti-myelin antibodies'. The "
    "readout is myelin rather than tumour, so it evidences the EFFECTOR's competence for "
    "antibody-directed phagocytosis inside the nerve and not a tumour kill rate. That is the "
    "term it is used for here, and no rate is taken from it."
)

THE_POOL_HAS_NO_BOUNDARY_TO_CROSS: str = (
    "PMID 32284604: 'unlike in the CNS, monocyte-derived macrophages that develop during "
    "injury can engraft efficiently in the pool of resident peripheral nervous system "
    "macrophages', with resident cells 'replaced by bone-marrow-derived macrophages over "
    "time'. An effector modified in the circulation carries the modification across the "
    "blood-nerve barrier itself: the agent never crosses, the cell does. This is report 126's "
    "requirement -- a reach that is not a geometry -- satisfied by cell trafficking rather "
    "than argued from anatomy. Two honest limits: the engraftment result is reported in the "
    "context of nerve INJURY, not of an intact nerve infiltrated by lymphoma, and no "
    "replacement rate is given in any species. It is reported as structure and is not a "
    "load-bearing step in the decision."
)

THE_BARRIER_IS_NOT_UNIFORM: str = (
    "PMID 1960538 correlates 'the greater permeability of ganglionic endoneurial vessels, "
    "compared to those of nerve trunks, with the presence of fenestrations and open "
    "intercellular junctions'. The canine case with intra-ganglionic infiltration "
    "(PMID 40702997) sits at exactly that window, so part of this compartment is systemically "
    "accessible. Nerve trunks are not, and nerve bundles 'in various organs' (PMID 30129396) "
    "are not. Under report 120's rule the sealed part sets the requirement, and crediting the "
    "fenestrated part would be the spatial averaging report 129 was retracted for."
)

THE_DEFICIT_IS_THE_TARGET_SURFACE_SIGNAL: str = (
    "Not the effector, which is resident, renewable and measured sufficient for "
    "antibody-directed phagocytosis in this compartment; and not the rate, which clears the "
    "guarded bar at its worst corner under report 132's measured cycle bound with no modifier "
    "applied. What is missing is something on the TARGET to engage: an opsonin that reaches "
    "the endoneurium of a nerve trunk, on a subtype that carries it. The platform's only "
    "priced opsonin is a caninized anti-CD20 mAb; the subtype this compartment is associated "
    "with is PTCL. One canine case was CD3+/CD20+ and one was frankly B-cell, so the target "
    "exists in part of the compartment and not in the rest. This is the fourth instance of the "
    "defect l6_effector_reach named: the ARM_TABLE prices kill rates, and the agent needed "
    "here changes a target surface and kills nothing. Report 131 supplied the "
    "effector-modifying term; the target-marking term does not exist in this platform and is "
    "not invented here."
)


@dataclass(frozen=True)
class NerveArmRequirement:
    """What an arm must supply for this compartment, term by term."""

    term: str
    is_supplied: bool
    evidence_or_gap: str

    def __post_init__(self) -> None:
        if not self.term.strip():
            raise ValueError("term must not be blank")
        if not self.evidence_or_gap.strip():
            raise ValueError("every term must carry its evidence or name its gap")


def the_compartment_is_enumerated_not_served() -> dict[str, object]:
    """The enumeration gap is closed; the compartment is still reached by neither route."""
    names = tuple(sc.name for sc in L6_SUBCOMPARTMENTS)
    nerve = next(sc for sc in L6_SUBCOMPARTMENTS if "nerve" in sc.name.lower())
    return {
        "n_subcompartments": len(names),
        "subcompartments": names,
        "nerve_compartment": nerve.name,
        "reached_intraventricularly": nerve.reached_intraventricularly,
        "reached_systemically": nerve.reached_systemically,
        "characteristic_depth_mm": nerve.characteristic_depth_mm,
        "why_no_depth": (
            "this compartment is barrier-limited rather than depth-limited, so no "
            "characteristic depth is asserted; inventing one would be a fabricated "
            "measurement and would also mis-rank it against the parenchymal compartment"
        ),
        "is_now_binding": binding_subcompartment().name == nerve.name,
        "canine_evidence": nerve.canine_evidence,
        "csf_facing_versus_sealed": THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART,
    }


def closing_the_gap_made_l6_worse() -> str:
    """Said plainly, so the enumeration cannot be mistaken for progress."""
    return (
        "L6 now has four sub-compartments instead of three, and the new one is reached by "
        "neither the intraventricular nor the systemic route, so it displaced the merely-deep "
        "intraparenchymal compartment as the binding member under report 120's rule. The "
        "route is better characterised and no better served. Report 132's blocker is removed "
        "in the sense that a completeness claim is no longer forbidden by this gap, and the "
        "route is no closer to closing."
    )


def resident_nerve_rate_bracket() -> dict[str, object]:
    """The resident effector rate in this compartment, under report 132's cycle bound."""
    et_lo, et_hi = effector_to_target_bracket()
    df_lo, df_hi = phagocytic_index_increments()
    tau = measured_cycle_bound_days().conservative_days
    floor = et_lo * df_lo / tau
    ceiling = et_hi * df_hi / tau
    return {
        "bracket_per_day": (round(floor, 4), round(ceiling, 4)),
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "floor_clears_the_bar": floor >= GUARDED_BAR_PER_DAY,
        "multiplier_required_at_the_worst_corner": round(GUARDED_BAR_PER_DAY / floor, 4),
        "modifier_is_needed": GUARDED_BAR_PER_DAY / floor > 1.0,
        "transferred_from": (
            "the increments and E:T are the CNS values l6_effector_reach owns; no "
            "nerve-specific phagocytic index exists in any species, so this bracket is "
            "transferred into the compartment and is reported as such"
        ),
    }


def the_effector_is_not_the_constraint() -> tuple[NerveArmRequirement, ...]:
    """Term-by-term: what this compartment has, and the one thing it lacks."""
    bracket = resident_nerve_rate_bracket()
    return (
        NerveArmRequirement(
            term="effector presence",
            is_supplied=True,
            evidence_or_gap=(
                f"two resident subsets, {', '.join(NERVE_MACROPHAGE_SUBSETS)} "
                "(PMID 32284604, PMID 32322888)"
            ),
        ),
        NerveArmRequirement(
            term="effector competence for antibody-directed phagocytosis",
            is_supplied=True,
            evidence_or_gap=ENDONEURIAL_EFFECTOR_IS_SUFFICIENT,
        ),
        NerveArmRequirement(
            term="effector renewal across the barrier",
            is_supplied=True,
            evidence_or_gap=THE_POOL_HAS_NO_BOUNDARY_TO_CROSS,
        ),
        NerveArmRequirement(
            term="clearance rate against the guarded bar",
            is_supplied=bool(bracket["floor_clears_the_bar"]),
            evidence_or_gap=(
                f"worst corner {bracket['bracket_per_day'][0]}/day against "
                f"{GUARDED_BAR_PER_DAY}/day, so the multiplier required is "
                f"{bracket['multiplier_required_at_the_worst_corner']} -- below one. "
                f"{bracket['transferred_from']}"
            ),
        ),
        NerveArmRequirement(
            term="target surface signal to engage",
            is_supplied=False,
            evidence_or_gap=THE_DEFICIT_IS_THE_TARGET_SURFACE_SIGNAL,
        ),
        NerveArmRequirement(
            term="opsonin delivery to the endoneurium of a nerve trunk",
            is_supplied=False,
            evidence_or_gap=THE_BARRIER_IS_NOT_UNIFORM,
        ),
    )


def modified_fraction_after(rate_per_day: float, days: float = TREATMENT_WINDOW_DAYS) -> float:
    """Fraction of the resident pool replaced after ``days`` at ``rate_per_day``."""
    if rate_per_day <= 0.0:
        raise ValueError("rate_per_day must be positive")
    if days <= 0.0:
        raise ValueError("days must be positive")
    return 1.0 - math.exp(-rate_per_day * days)


def replacement_rate_for_fraction(fraction: float, days: float = TREATMENT_WINDOW_DAYS) -> float:
    """Replacement rate needed to reach ``fraction`` of the pool within ``days``."""
    if not 0.0 < fraction < 1.0:
        raise ValueError("fraction must lie strictly between 0 and 1")
    if days <= 0.0:
        raise ValueError("days must be positive")
    return -math.log(1.0 - fraction) / days


def sweep_replacement_rate() -> RobustnessResult:
    """Sweep the unmeasured replacement rate, for the hypothetical where a modifier is needed.

    Reported for completeness. It is **not** load-bearing: the resident rate clears the bar
    unmodified, so the decision does not consult this sweep.
    """
    et_lo, _ = effector_to_target_bracket()
    df_lo, _ = phagocytic_index_increments()
    tau = measured_cycle_bound_days().conservative_days
    multiplier = measured_repolarisation_multiplier()["multiplier"]

    def closes(rate_per_day: float) -> bool:
        modified = modified_fraction_after(rate_per_day)
        effective = 1.0 + (multiplier - 1.0) * modified
        return et_lo * df_lo / tau * effective >= GUARDED_BAR_PER_DAY

    return sweep(
        "monocyte-to-resident replacement rate in peripheral nerve, per day",
        REPLACEMENT_RATE_SWEEP_PER_DAY[0],
        REPLACEMENT_RATE_SWEEP_PER_DAY[1],
        closes,
        contingent_on=(
            "no replacement rate is measured in any species",
            "not load-bearing: the resident rate clears the bar unmodified",
        ),
    )


def decide_peripheral_nerve_compartment() -> dict[str, object]:
    """Decide the compartment. OPEN, with the deficit localised to the target surface."""
    requirements = the_effector_is_not_the_constraint()
    missing = tuple(r.term for r in requirements if not r.is_supplied)
    return {
        "route": "L6",
        "subcompartment": "peripheral nerve (neurolymphomatosis)",
        "status": "OPEN",
        "is_the_binding_subcompartment": True,
        "enumeration_gap_closed": True,
        "canine_cohort": "PMID 27511313, 37 dogs; PTCL 16/37 (43.2%)",
        "canine_case_reports": 4,
        "terms_supplied": tuple(r.term for r in requirements if r.is_supplied),
        "terms_missing": missing,
        "resident_rate": resident_nerve_rate_bracket(),
        "in_compartment_therapy_failure": SYSTEMIC_THERAPY_FAILED_IN_THE_NERVE_COMPARTMENT,
        "sweep_not_load_bearing": (
            f"{sweep_replacement_rate().verdict.name} "
            f"{sweep_replacement_rate().n_closed}/{sweep_replacement_rate().n_samples}"
        ),
        "why_open": (
            "the effector side of this compartment is solved and the rate side is not the "
            "constraint: resident endoneurial macrophages are present, measured sufficient "
            "for antibody-directed phagocytosis under 95% depletion of circulating cells, "
            "renewed from the circulation by a process with no front to cross, and the "
            "transferred rate bracket clears the guarded bar at its worst corner with no "
            "modifier. What is absent is a target surface signal to engage and an opsonin "
            "that reaches the endoneurium of a nerve trunk on a subtype that carries it. Two "
            "canine cases record therapy given and the compartment not cleared, which under "
            "report 034's rule refutes rather than closes."
        ),
        "what_would_change_it": (
            "a target-marking agent -- a phosphatidylserine-exposing or calreticulin-inducing "
            "partner, or a pan-T opsonin for PTCL -- with evidence it acts behind the "
            "blood-nerve barrier. The platform prices kill rates and has no term for such an "
            "agent, which is the same structural defect reports 121 and 131 each hit from a "
            "different side."
        ),
        "programme_verdict": "NOT DURABLE",
    }


def nerve_claim() -> Claim:
    """Graded TRANSFERRED; not load-bearing, because the compartment is OPEN."""
    bracket = resident_nerve_rate_bracket()
    return Claim(
        name="L6 peripheral nerve sub-compartment",
        statement=(
            "Canine neurolymphomatosis is enumerated as the fourth L6 sub-compartment on four "
            "independent canine reports plus the named taxonomy's 37-dog cohort, and is "
            "reached by neither the intraventricular nor the systemic route, making it the "
            "binding sub-compartment. Its resident endoneurial effector is present, measured "
            "sufficient for antibody-directed phagocytosis, and renewed from the circulation; "
            f"the transferred rate bracket is {bracket['bracket_per_day'][0]}-"
            f"{bracket['bracket_per_day'][1]}/day and clears the guarded bar unmodified. The "
            "compartment is OPEN on the target surface signal and on opsonin delivery to a "
            "nerve trunk, with two canine in-compartment therapy failures on record."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 27511313 (37-dog taxonomy cohort); PMID 40702997, PMID 24419974, "
                "PMID 30129396, PMID 21900543 (canine cases, both lineages, two with therapy "
                "failure); PMID 32284604 and PMID 32322888 (resident subsets and replacement "
                "from bone marrow); PMID 29153611 (resident endoneurial sufficiency under 95% "
                "circulating depletion); PMID 1960538 (non-uniform blood-nerve barrier, "
                "fenestrated ganglionic vessels)"
            ),
            note=(
                "the rate bracket is transferred into this compartment from the CNS values "
                "l6_effector_reach owns, because no nerve-specific phagocytic index exists in "
                "any species. Effector biology is murine and rat; the compartment's existence "
                "and its therapy failures are canine."
            ),
            transfer_direction="murine and rat to canine",
            scope="population",
        ),
        load_bearing=False,
        tags=("L6", "peripheral-nerve", "neurolymphomatosis", "report-133"),
    )
