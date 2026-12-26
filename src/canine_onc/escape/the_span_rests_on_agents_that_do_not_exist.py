"""Seventeen of the eighteen-closure span rests on three agents nobody has built.

Report 396 left the cost of correcting the compartment field as a span of two to twenty closures, turning on a
per-arm pharmacology judgement nobody had supplied. THIS REPORT WENT AND LOOKED FOR THAT EVIDENCE, and the
result is two-sided: a real canine measurement was found and it CORROBORATES the repository, while the part of
the span that matters turns out to be UNMEASURABLE IN PRINCIPLE.

Decomposing the span
----------------------
Re-pricing the band while keeping different subsets high isolates what the span actually rests on:

    narrow, 7 arms kept high                                      1 of 22 closed
    narrow + the 3 UNBUILT forward molecules kept high           18 of 22 closed
    narrow + the 4 UNDETERMINED licensed arms kept high           4 of 22 closed
    broad, all 14 kept high                                      19 of 22 closed

SEVENTEEN OF THE EIGHTEEN-CLOSURE SPAN IS CARRIED BY THREE AGENTS: the forward GPX4 inhibitor, the forward
non-substrate cytotoxic and the forward triple adhesion blocker. The four licensed arms whose penetration is
merely undetermined carry three closures between them. SO THE SPAN IS NOT A LITERATURE GAP THAT READING
HARDER WOULD CLOSE -- IT IS A PROPERTY OF AGENTS THAT DO NOT EXIST, whose CSF penetration cannot be measured
because there is nothing to measure. That is the irreducible core, and naming it is the most this report can
honestly do about it.

A second canine measurement, and it goes AGAINST the sharpest form of the critique
-----------------------------------------------------------------------------------
Searching for canine CSF data returned one directly relevant result. PMID 37670479 (Zwueste 2023, J Vet
Intern Med) gave oral cytarabine ocfosfate to four healthy dogs and measured serum and CSF by LC-MS/MS:
"Cerebrospinal fluid: serum Ara-C ratios ranged from 0.54 to 1.2". THAT BRACKETS THE 0.62 THIS REPOSITORY
ALREADY HOLDS from Scott-Moncrieff 1991 (PMID 1742843) -- a second, independent, differently-dosed canine
study whose range CONTAINS the anchored value.

It also qualifies this arc's own argument. Reports 395 and 396 leaned on the claim that a value of 0.85 is
implausibly high for the CNS compartment. For a lipophilic prodrug of a small hydrophilic nucleoside IT IS
NOT: the measured upper bound here is 1.2. SO 0.85 IS NOT INHERENTLY INDEFENSIBLE FOR EVERY SMALL MOLECULE,
and the critique narrows to the arms where it still bites -- the antibody, vaccine and cellular arms, and the
surgical and inhaled arms whose own names state a different compartment.

What the literature did NOT license
-------------------------------------
Searches for canine CSF concentrations of doxorubicin, carboplatin and the vincas returned NOTHING. The only
toceranib result touching the CNS, PMID 39761570 (Tartari 2025, J Am Anim Hosp Assoc), is A SINGLE CASE
REPORT in which a dog with chronic myelomonocytic leukaemia and CNS involvement improved neurologically on
prednisolone AND toceranib together, then relapsed at six weeks. One dog, two drugs, no concentration
measured: THAT IS NOT A PENETRATION MEASUREMENT AND IS NOT TREATED AS ONE. So the band's assignment for the
conventional cytotoxics remains unevidenced in either direction -- NOT contradicted, NOT supported.

Nothing is edited, and no route closes. The measurement found corroborates a constant the repository already
owns rather than changing one, and the dominant term in the span cannot be settled by evidence at all.
"""

from __future__ import annotations

from dataclasses import dataclass, replace

from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
from canine_onc.escape.program_simulation import (
    SANCTUARY_ACCESS_WELL_PERFUSED,
    ProgramArmSet,
)
from canine_onc.escape.simulation_derived_closure import derived_route_status
from canine_onc.escape.the_question_is_settled_not_deferred import A_POORLY_PENETRATING_VALUE
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

__all__ = [
    "A_SECOND_CANINE_MEASUREMENT_BRACKETS_THE_FIRST",
    "THE_LITERATURE_LICENSES_NOTHING_FOR_THE_BAND",
    "THE_SPAN_RESTS_ON_AGENTS_THAT_DO_NOT_EXIST",
    "MeasuredCompartmentRatio",
    "the_span_rests_on_agents_that_do_not_exist",
]


@dataclass(frozen=True)
class MeasuredCompartmentRatio:
    """A canine CSF:plasma (or CSF:serum) ratio actually measured in dogs, with its source."""

    agent: str
    low: float
    high: float
    dogs: int
    pmid: str
    route: str

    def __post_init__(self) -> None:
        if not 0.0 <= self.low <= self.high:
            raise ValueError(f"{self.agent}: the range must be ordered and non-negative")
        if self.dogs <= 0:
            raise ValueError(f"{self.agent}: a measurement needs at least one dog")

    def brackets(self, value: float) -> bool:
        """Whether this measured range contains ``value``."""
        return self.low <= value <= self.high


#: The value the repository already owns, and the new independent range around it.
_THE_ANCHORED_VALUE = 0.62
_THE_MEASUREMENTS: tuple[MeasuredCompartmentRatio, ...] = (
    MeasuredCompartmentRatio(
        agent="cytosine arabinoside",
        low=0.62,
        high=0.62,
        dogs=4,
        pmid="1742843",
        route="12 h IV infusion, steady state",
    ),
    MeasuredCompartmentRatio(
        agent="cytarabine ocfosfate (oral prodrug)",
        low=0.54,
        high=1.2,
        dogs=4,
        pmid="37670479",
        route="oral, 200 mg/m2 q24h x 7",
    ),
)

#: Report 396's narrow set: arms whose route or chemistry makes CNS delivery unarguable.
_NARROW: tuple[str, ...] = (
    "lomustine (CCNU)",
    "lomustine or doxorubicin salvage",
    "streptozotocin",
    "intrathecal cytarabine",
    "cytarabine + cyclophosphamide induction",
    "stereotactic radiation to the intracranial mass",
    "FORWARD CNS-penetrant small molecule",
)

#: The three agents that do not exist, whose penetration cannot be measured.
_THE_UNBUILT_THREE: tuple[str, ...] = (
    "FORWARD canine GPX4 inhibitor (ferroptosis inducer)",
    "FORWARD non-substrate cytotoxic",
    "FORWARD triple adhesion blocker",
)

#: Licensed arms in the band whose CNS penetration is simply undetermined here.
_THE_UNDETERMINED_FOUR: tuple[str, ...] = (
    "total-body irradiation (conditioning)",
    "I-131 (systemic targeted radionuclide)",
    "I-131-MIBG (systemic targeted radionuclide)",
    "L-MTP-PE",
)

def _closures_keeping_high(kept: tuple[str, ...], draws: int) -> int:
    """Re-price every band arm except ``kept``, and count diseases that still close."""
    closed = 0
    for disease in sorted(PROGRAM_ARM_SETS):
        extended = extend_with_forward_candidates(PROGRAM_ARM_SETS[disease]())
        arms = tuple(
            replace(a, cns_access=A_POORLY_PENETRATING_VALUE)
            if (a.cns_access >= SANCTUARY_ACCESS_WELL_PERFUSED and a.name not in kept)
            else a
            for a in extended.arms
        )
        status = derived_route_status(
            ProgramArmSet(name=extended.name, arms=arms), draws=draws, disease=disease
        )
        if not any(v.traversed_in_simulation for v in status.values()):
            closed += 1
    return closed

#: Where the span actually comes from.
THE_SPAN_RESTS_ON_AGENTS_THAT_DO_NOT_EXIST: str = (
    "Decomposing report 396's span gives 1 of 22 closed under the narrow reading, 18 OF 22 WHEN ONLY THE THREE "
    "UNBUILT FORWARD MOLECULES ARE KEPT HIGH, 4 of 22 when only the four undetermined licensed arms are, and "
    "19 of 22 under the broad reading. SEVENTEEN OF THE EIGHTEEN-CLOSURE SPAN IS CARRIED BY THREE AGENTS -- "
    "the forward GPX4 inhibitor, the forward non-substrate cytotoxic and the forward triple adhesion blocker. "
    "SO THE SPAN IS NOT A LITERATURE GAP THAT READING HARDER WOULD CLOSE: IT IS A PROPERTY OF AGENTS THAT DO "
    "NOT EXIST, WHOSE CSF PENETRATION CANNOT BE MEASURED BECAUSE THERE IS NOTHING TO MEASURE."
)

#: The measurement found, and the concession it forces.
A_SECOND_CANINE_MEASUREMENT_BRACKETS_THE_FIRST: str = (
    "PMID 37670479 (Zwueste 2023, J Vet Intern Med) gave oral cytarabine ocfosfate to four healthy dogs and "
    "measured serum and CSF by LC-MS/MS: 'Cerebrospinal fluid: serum Ara-C ratios ranged from 0.54 to 1.2'. "
    "THAT BRACKETS THE 0.62 THIS REPOSITORY ALREADY HOLDS from PMID 1742843 -- a second, independent, "
    "differently-dosed canine study whose range CONTAINS the anchored value. It also QUALIFIES THIS ARC'S OWN "
    "ARGUMENT: reports 395 and 396 leaned on 0.85 being implausibly high for the CNS compartment, and for a "
    "lipophilic prodrug of a small hydrophilic nucleoside IT IS NOT, the measured upper bound being 1.2. SO "
    "0.85 IS NOT INHERENTLY INDEFENSIBLE FOR EVERY SMALL MOLECULE, and the critique narrows to the antibody, "
    "vaccine and cellular arms and to the surgical and inhaled arms whose own names state a different "
    "compartment."
)

#: What was looked for and not found.
THE_LITERATURE_LICENSES_NOTHING_FOR_THE_BAND: str = (
    "Searches for canine CSF concentrations of doxorubicin, carboplatin and the vincas returned NOTHING. The "
    "only toceranib result touching the CNS, PMID 39761570 (Tartari 2025, J Am Anim Hosp Assoc), is A SINGLE "
    "CASE REPORT in which a dog with chronic myelomonocytic leukaemia and CNS involvement improved "
    "neurologically on prednisolone AND toceranib together, then relapsed at six weeks. ONE DOG, TWO DRUGS, NO "
    "CONCENTRATION MEASURED: THAT IS NOT A PENETRATION MEASUREMENT AND IS NOT TREATED AS ONE. The band's "
    "assignment for the conventional cytotoxics therefore remains UNEVIDENCED IN EITHER DIRECTION -- NOT "
    "CONTRADICTED, NOT SUPPORTED."
)


def the_span_rests_on_agents_that_do_not_exist(*, draws: int = 128) -> dict[str, object]:
    """Locate the span's dominant term and report what the literature search did and did not settle.

    The decomposition is COMPUTED by re-deciding all 22 diseases under each subset, not quoted.
    """
    narrow = _closures_keeping_high(_NARROW, draws)
    unbuilt = _closures_keeping_high(_NARROW + _THE_UNBUILT_THREE, draws)
    undetermined = _closures_keeping_high(_NARROW + _THE_UNDETERMINED_FOUR, draws)
    broad = _closures_keeping_high(
        _NARROW + _THE_UNBUILT_THREE + _THE_UNDETERMINED_FOUR, draws
    )
    second = _THE_MEASUREMENTS[1]
    return {
        "span_low": narrow,
        "span_high": broad,
        "span_width": broad - narrow,
        "closures_restored_by_the_unbuilt_three": unbuilt - narrow,
        "closures_restored_by_the_undetermined_four": undetermined - narrow,
        "the_span_is_dominated_by_unbuilt_agents": (unbuilt - narrow)
        > (undetermined - narrow),
        "unbuilt_agents_carrying_the_span": 3,
        "their_penetration_is_measurable": False,
        "measurements_held": len(_THE_MEASUREMENTS),
        "the_second_measurement_pmid": second.pmid,
        "second_measurement_range": (second.low, second.high),
        "it_brackets_the_anchored_value": second.brackets(_THE_ANCHORED_VALUE),
        "a_canine_csf_ratio_can_exceed_the_band_value": second.high > 0.85,
        "so_085_is_indefensible_for_every_small_molecule": False,
        "the_toceranib_result_is_a_penetration_measurement": False,
        "cytotoxic_band_assignment_is_contradicted": False,
        "cytotoxic_band_assignment_is_supported": False,
        "any_constant_was_changed": False,
        "routes_closed_by_this_report": 0,
        "open_rows": ("histiocytic_sarcoma",),
    }
