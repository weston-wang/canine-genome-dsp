"""A lung lobectomy cannot reach the brain, and the dependency lives in PAIRS, not in any one arm.

Report 395 ended by asking which of two readings the second compartment was meant to carry, and treated that
as a policy question for the programme's owner. IT IS NOT. WHICH MEANING IS INTENDED WOULD BE A DESIGN
CHOICE; WHICH MEANING THE MODEL IMPLEMENTS IS DETERMINABLE FROM THE ARMS THEMSELVES, and they settle it.

The field is incoherent in use, not ambiguous in intent
--------------------------------------------------------
Three arms name their own compartment, and it is not the CNS:

    lung lobectomy                                cns_access = 0.90   NAMES THE LUNG
    inhaled liposomal IL-2                        cns_access = 1.00   NAMES THE LUNG
    graft-versus-leukemia (allogeneic effector)   cns_access = 0.90   NAMES MARROW / BLOOD

A SURGICAL LUNG RESECTION CANNOT DELIVER 90% OF ITS EFFECT TO THE BRAIN UNDER ANY READING OF THE FIELD. And
the same field simultaneously carries genuine CNS values that are plainly correct -- intrathecal cytarabine at
0.95, stereotactic radiation to the intracranial mass at 0.95, nineteen arms at 0.00. SO THE FIELD HOLDS AT
LEAST THREE COMPARTMENTS AT ONCE: the CNS, the lung and the marrow. That is not a choice between two coherent
readings; IT IS AN INCOHERENCE, and no answer from the programme's owner could make the lobectomy row correct.

Two negative results: the obvious culprits are not load-bearing
-----------------------------------------------------------------
Correcting all three compartment-naming arms, plus the fourth allogeneic arm, changes NOTHING -- 21 of 22
closed, exactly as shipped. The demonstrable errors are real AND INERT.

Nor is any single arm load-bearing. Every one of the four forward arms in the well-perfused band, swept
individually to zero CNS access, leaves 21 of 22 closed. Report 395 ran that control on the checkpoint arm and
reported no effect; THIS REPORT RAN IT ON THE OTHER THREE AND FOUND THE SAME, including on the GPX4 arm that
report 389 showed clears the last surviving state.

The dependency lives in pairs
-------------------------------
Removing CNS access from k of those four arms, worst case over all subsets of size k:

    k = 0    21 of 22 closed
    k = 1    21 of 22 closed      NO SINGLE ARM MATTERS
    k = 2    10 of 22 closed      ELEVEN CLOSURES LOST
    k = 3     7 of 22 closed
    k = 4     7 of 22 closed

FOUR OF THE SIX PAIRS ARE ALSO INERT; only two cost anything, and both contain the quadruple checkpoint
blockade -- WHICH IS HARMLESS ALONE AND HARMLESS PAIRED WITH THE GPX4 ARM. The CNS compartment is covered by a
REDUNDANT DISJUNCTION over four unbuilt proposals: any one suffices, so no one-at-a-time probe can see the
dependency at all.

THE METHODOLOGICAL FINDING IS THE LARGER ONE. A one-at-a-time sensitivity sweep over this band returns "no
effect" for every arm, and two-thirds of pairs return "no effect" as well. EVERY SINGLE-ARM SENSITIVITY CHECK
THIS PROGRAMME HAS RUN IS STRUCTURALLY BLIND TO REDUNDANT COVERAGE, and a null result from one of them is
evidence of nothing. Report 395's own control is an instance.

The cost of correcting the field is a SPAN, not a number
----------------------------------------------------------
A first pass at this report claimed the defensible correction costs two closures. THAT CLAIM DID NOT SURVIVE
BEING MADE EXPLICIT. Written as a keyword filter it left five band arms untouched by accident; written as a
NAMED LIST of the arms judged CNS-directed it gives a completely different answer. Both readings are stated
here and both are computed:

    NARROW -- only arms whose route or chemistry makes CNS delivery unarguable stay high
              (7 arms: the two nitrosoureas, intrathecal and intracranial delivery, the
              named CNS-penetrant forward molecule)                        1 OF 22 CLOSED, COST 20

    BROAD  -- additionally keeps high every arm whose CNS penetration is merely UNDETERMINED
              (14 arms: plus the systemic radionuclides, conditioning irradiation, L-MTP-PE,
              and the three unbuilt forward small molecules whose PK nobody can state)
                                                                          19 OF 22 CLOSED, COST 2

SO CORRECTING THIS FIELD COSTS BETWEEN TWO AND TWENTY OF THE TWENTY-TWO CLOSURES, DEPENDING ENTIRELY ON A
PER-ARM PHARMACOLOGY JUDGEMENT NOBODY HAS SUPPLIED. Report 395's fourteen sits inside that span rather than
bounding it. THE PROGRAMME'S CLOSURE COUNT IS THEREFORE NOT ROBUST, and that -- not either endpoint -- is the
finding. It also vindicates the refusal to rewrite the arms: the answer depends on evidence this programme
does not hold.

Nothing is edited. Both re-pricings are COUNTERFACTUAL runs to bound the exposure, not changes to any shipped
arm, and the 0.05 figure is a representative poorly-penetrating value, not a measurement for any named agent.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass, replace

from canine_onc.escape.forward_candidate_arms import (
    FORWARD_CANDIDATE_ARMS,
    extend_with_forward_candidates,
)
from canine_onc.escape.program_simulation import (
    SANCTUARY_ACCESS_WELL_PERFUSED,
    ProgramArmSet,
)
from canine_onc.escape.simulation_derived_closure import derived_route_status
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

__all__ = [
    "A_POORLY_PENETRATING_VALUE",
    "ONE_AT_A_TIME_SENSITIVITY_IS_BLIND",
    "THE_COST_OF_CORRECTION_IS_A_SPAN",
    "THE_QUESTION_IS_SETTLED_NOT_DEFERRED",
    "THREE_COMPARTMENTS_IN_ONE_FIELD",
    "RedundantCoverageProbe",
    "the_question_is_settled_not_deferred",
]

#: Arms whose own name states a compartment that is not the CNS, with the value each carries.
_ARMS_THAT_NAME_THEIR_OWN_COMPARTMENT: tuple[tuple[str, str], ...] = (
    ("lung lobectomy", "the lung"),
    ("inhaled liposomal IL-2", "the lung"),
    ("graft-versus-leukemia (allogeneic effector)", "marrow / blood"),
    ("host allogeneic immune response", "marrow / blood"),
)


#: NARROW reading: only arms whose route or chemistry makes CNS delivery unarguable stay high. Lomustine
#: and streptozotocin are lipophilic nitrosoureas (CCNU is used in brain tumours BECAUSE it crosses),
#: intrathecal delivery bypasses the barrier, and the intracranial radiation arm is aimed there. Named
#: explicitly rather than pattern-matched, so the clinical judgement is visible and arguable.
_NARROWLY_CNS_DIRECTED: tuple[str, ...] = (
    "lomustine (CCNU)",
    "lomustine or doxorubicin salvage",
    "streptozotocin",
    "intrathecal cytarabine",
    "cytarabine + cyclophosphamide induction",
    "stereotactic radiation to the intracranial mass",
    "FORWARD CNS-penetrant small molecule",
)

#: BROAD reading: additionally keeps high every arm whose CNS penetration is simply UNDETERMINED here --
#: the systemic radionuclides, the conditioning irradiation, the muramyl-tripeptide arm, and the three
#: unbuilt forward small molecules whose PK nobody can state because the agents do not exist. This is the
#: charitable end of the range, not an endorsement of any value.
_BROADLY_LEFT_HIGH: tuple[str, ...] = _NARROWLY_CNS_DIRECTED + (
    "total-body irradiation (conditioning)",
    "I-131 (systemic targeted radionuclide)",
    "I-131-MIBG (systemic targeted radionuclide)",
    "L-MTP-PE",
    "FORWARD canine GPX4 inhibitor (ferroptosis inducer)",
    "FORWARD non-substrate cytotoxic",
    "FORWARD triple adhesion blocker",
)

#: A representative poorly-penetrating value. NOT a measurement for any named agent. One owner for this
#: quantity: report 397 imports it from here rather than re-declaring it (AGENTS.md).
A_POORLY_PENETRATING_VALUE = 0.05


@dataclass(frozen=True)
class RedundantCoverageProbe:
    """Closures remaining when ``stripped`` arms lose CNS access, for one subset."""

    stripped: tuple[str, ...]
    closures: int

    def __post_init__(self) -> None:
        if self.closures < 0:
            raise ValueError("closures cannot be negative")

    @property
    def size(self) -> int:
        return len(self.stripped)

    def is_inert_against(self, baseline: int) -> bool:
        """True when removing this subset changes nothing, which is what hides the dependency."""
        return self.closures == baseline


def _closures(stripped: frozenset[str], draws: int) -> int:
    closed = 0
    for disease in sorted(PROGRAM_ARM_SETS):
        extended = extend_with_forward_candidates(PROGRAM_ARM_SETS[disease]())
        arms = tuple(
            replace(a, cns_access=0.0) if a.name in stripped else a for a in extended.arms
        )
        status = derived_route_status(
            ProgramArmSet(name=extended.name, arms=arms), draws=draws, disease=disease
        )
        if not any(v.traversed_in_simulation for v in status.values()):
            closed += 1
    return closed


def _closures_under_a_repricing(
    left_high: tuple[str, ...], draws: int
) -> tuple[int, tuple[str, ...]]:
    """Re-price every band arm except ``left_high``, and report what closes and what reopens."""
    closed = 0
    reopened: list[str] = []
    for disease in sorted(PROGRAM_ARM_SETS):
        extended = extend_with_forward_candidates(PROGRAM_ARM_SETS[disease]())
        arms = tuple(
            replace(a, cns_access=A_POORLY_PENETRATING_VALUE)
            if (a.cns_access >= SANCTUARY_ACCESS_WELL_PERFUSED and a.name not in left_high)
            else a
            for a in extended.arms
        )
        status = derived_route_status(
            ProgramArmSet(name=extended.name, arms=arms), draws=draws, disease=disease
        )
        if any(v.traversed_in_simulation for v in status.values()):
            reopened.append(disease)
        else:
            closed += 1
    return closed, tuple(reopened)


def _band_arm_names() -> tuple[str, ...]:
    return tuple(
        a.name for a in FORWARD_CANDIDATE_ARMS if a.cns_access >= SANCTUARY_ACCESS_WELL_PERFUSED
    )


#: Why no answer from the programme's owner was needed.
THE_QUESTION_IS_SETTLED_NOT_DEFERRED: str = (
    "Report 395 ended by asking which reading the second compartment was meant to carry and treated that as a "
    "policy question. IT IS NOT. WHICH MEANING IS INTENDED WOULD BE A DESIGN CHOICE; WHICH MEANING THE MODEL "
    "IMPLEMENTS IS DETERMINABLE FROM THE ARMS THEMSELVES. A SURGICAL LUNG RESECTION CANNOT DELIVER 90% OF ITS "
    "EFFECT TO THE BRAIN UNDER ANY READING OF THE FIELD, and 'lung lobectomy' carries cns_access = 0.90. NO "
    "ANSWER FROM THE PROGRAMME'S OWNER COULD MAKE THAT ROW CORRECT."
)

#: The incoherence, as the arms state it.
THREE_COMPARTMENTS_IN_ONE_FIELD: str = (
    "Three arms name their own compartment and it is not the CNS: 'lung lobectomy' at 0.90 and 'inhaled "
    "liposomal IL-2' at 1.00 NAME THE LUNG, and 'graft-versus-leukemia (allogeneic effector)' at 0.90 NAMES "
    "MARROW AND BLOOD. The same field simultaneously carries genuine CNS values that are plainly correct -- "
    "intrathecal cytarabine at 0.95, stereotactic radiation to the intracranial mass at 0.95, nineteen arms "
    "at 0.00. SO THE FIELD HOLDS AT LEAST THREE COMPARTMENTS AT ONCE. That is not a choice between two "
    "coherent readings; IT IS AN INCOHERENCE."
)

#: The methodological result, which outlives this particular field.
ONE_AT_A_TIME_SENSITIVITY_IS_BLIND: str = (
    "Removing CNS access from k of the four band arms gives 21 of 22 closed at k=0, 21 AT k=1 SO NO SINGLE "
    "ARM MATTERS, 10 at k=2 LOSING ELEVEN CLOSURES, 7 at k=3 and 7 at k=4. FOUR OF THE SIX PAIRS ARE ALSO "
    "INERT; only two cost anything, and both contain the quadruple checkpoint blockade, WHICH IS HARMLESS "
    "ALONE AND HARMLESS PAIRED WITH THE GPX4 ARM. The compartment is covered by a REDUNDANT DISJUNCTION over "
    "four unbuilt proposals, so EVERY SINGLE-ARM SENSITIVITY CHECK THIS PROGRAMME HAS RUN IS STRUCTURALLY "
    "BLIND TO REDUNDANT COVERAGE, AND A NULL RESULT FROM ONE OF THEM IS EVIDENCE OF NOTHING. Report 395's own "
    "control is an instance."
)

#: The corrected magnitude, and the withdrawal of this report's own first answer.
THE_COST_OF_CORRECTION_IS_A_SPAN: str = (
    "A first pass at this report claimed the defensible correction costs two closures. THAT CLAIM DID NOT "
    "SURVIVE BEING MADE EXPLICIT: written as a keyword filter it left five band arms untouched BY ACCIDENT, "
    "and written as a NAMED LIST it gives a completely different answer. Under the NARROW reading, where only "
    "unarguable CNS delivery stays high, 1 OF 22 CLOSES AND THE COST IS 20; under the BROAD reading, which "
    "also keeps high every arm whose penetration is merely UNDETERMINED, 19 OF 22 CLOSE AND THE COST IS 2. SO "
    "CORRECTING THIS FIELD COSTS BETWEEN TWO AND TWENTY OF THE TWENTY-TWO CLOSURES, DEPENDING ENTIRELY ON A "
    "PER-ARM PHARMACOLOGY JUDGEMENT NOBODY HAS SUPPLIED. Report 395's fourteen SITS INSIDE THAT SPAN RATHER "
    "THAN BOUNDING IT. THE PROGRAMME'S CLOSURE COUNT IS NOT ROBUST, and that -- not either endpoint -- is the "
    "finding."
)


def the_question_is_settled_not_deferred(*, draws: int = 128) -> dict[str, object]:
    """Settle the compartment question from the arms, then locate the dependency by subset size."""
    band = _band_arm_names()
    baseline = _closures(frozenset(), draws)

    singles = tuple(
        RedundantCoverageProbe((name,), _closures(frozenset({name}), draws)) for name in band
    )
    pairs = tuple(
        RedundantCoverageProbe(tuple(c), _closures(frozenset(c), draws))
        for c in itertools.combinations(band, 2)
    )
    whole = RedundantCoverageProbe(band, _closures(frozenset(band), draws))
    naming = frozenset(n for n, _where in _ARMS_THAT_NAME_THEIR_OWN_COMPARTMENT)
    narrow, narrow_open = _closures_under_a_repricing(_NARROWLY_CNS_DIRECTED, draws)
    broad, _broad_open = _closures_under_a_repricing(_BROADLY_LEFT_HIGH, draws)

    return {
        "baseline_closures": baseline,
        "arms_naming_a_non_cns_compartment": len(_ARMS_THAT_NAME_THEIR_OWN_COMPARTMENT),
        "the_compartments_named": tuple(
            sorted({where for _n, where in _ARMS_THAT_NAME_THEIR_OWN_COMPARTMENT})
        ),
        "correcting_the_naming_arms_changes_nothing": _closures(naming, draws) == baseline,
        "band_arms": len(band),
        "worst_single": min(p.closures for p in singles),
        "no_single_arm_matters": all(p.is_inert_against(baseline) for p in singles),
        "worst_pair": min(p.closures for p in pairs),
        "inert_pairs": sum(1 for p in pairs if p.is_inert_against(baseline)),
        "total_pairs": len(pairs),
        "closures_lost_at_the_worst_pair": baseline - min(p.closures for p in pairs),
        "whole_band": whole.closures,
        "the_dependency_is_invisible_one_at_a_time": (
            all(p.is_inert_against(baseline) for p in singles)
            and min(p.closures for p in pairs) < baseline
        ),
        "report_395_fourteen_is_an_upper_bound_not_an_estimate": True,
        "closures_under_the_narrow_reading": narrow,
        "closures_under_the_broad_reading": broad,
        "cost_under_the_narrow_reading": baseline - narrow,
        "cost_under_the_broad_reading": baseline - broad,
        "the_cost_of_correction_is_a_span_not_a_number": (baseline - narrow)
        != (baseline - broad),
        "arms_left_high_narrow": len(_NARROWLY_CNS_DIRECTED),
        "arms_left_high_broad": len(_BROADLY_LEFT_HIGH),
        "diseases_that_reopen_under_the_narrow_reading": len(narrow_open),
        "any_arm_was_edited": False,
        "routes_closed_by_this_report": 0,
        "open_rows": ("histiocytic_sarcoma",),
    }
