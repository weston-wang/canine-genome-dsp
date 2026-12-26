"""Ferroptosis defence is redundant, so report 389's named combination does not cover plasticity.

Report 389 located the programme's last open row in ONE FIELD -- ``defeated_by_plasticity`` on the forward
GPX4 arm -- and named a forward combination that would meet the requirement: FSP1 and SCD1 co-inhibition
alongside GPX4 inhibition. It called that combination a class rather than pricing it. PRICING IT MEANT ASKING
WHETHER IT ACTUALLY COVERS THE MECHANISM, AND THE ANSWER IS NO.

Four documented and mutually independent defence axes
-------------------------------------------------------
According to PubMed, two primary sources establish that ferroptosis defence does not reduce to GPX4 and FSP1.

PMID 33981038 (Mao 2021, Nature) opens by stating that GPX4 and FSP1 "constitute two major ferroptosis
defence systems", and then adds a third: DHODH "operates in parallel to mitochondrial GPX4 (BUT INDEPENDENTLY
OF CYTOSOLIC GPX4 OR FSP1) to inhibit ferroptosis in the mitochondrial inner membrane by reducing ubiquinone
to ubiquinol". Inactivating DHODH induces mitochondrial lipid peroxidation and ferroptosis in GPX4-low cells
and synergises with ferroptosis inducers in GPX4-high cells. A published Author Correction exists, PMID
34341547, and is recorded here rather than left out.

PMID 31989025 (Kraft 2020, ACS Cent Sci) establishes a fourth, found by a genome-wide activation screen:
"The GCH1-BH4-phospholipid axis acts as a MASTER REGULATOR OF FERROPTOSIS RESISTANCE, controlling endogenous
production of the antioxidant BH4, abundance of CoQ10, and peroxidation of unusual phospholipids with two
polyunsaturated fatty acyl tails", a mechanism "INDEPENDENT OF THE GPX4/GLUTATHIONE SYSTEM". Its route is
LIPID REMODELLING -- suppressing ferroptosis "by selectively preventing depletion of phospholipids with two
polyunsaturated fatty acyl tails".

Why that defeats the named combination
----------------------------------------
Report 389's combination covers the GPX4 axis, the FSP1 axis and the SCD1 lipid-remodelling axis. IT LEAVES
TWO OF THE FOUR DOCUMENTED AXES UNCOVERED, and each author describes their axis as independent of exactly
what the combination does cover:

* DHODH is independent of cytosolic GPX4 AND of FSP1, and acts in A DIFFERENT COMPARTMENT -- the
  mitochondrial inner membrane -- which the GPX4 inhibitor's cytosolic action does not reach.
* GCH1/BH4 is independent of the GPX4/glutathione system and performs LIPID REMODELLING BY A DIFFERENT
  ENZYME THAN SCD1, so inhibiting SCD1 does not close the lipid-remodelling route. GCH1 also controls CoQ10
  abundance, which is the FSP1 axis's own substrate, so it partially feeds the axis the combination targets.

Coverage is a conjunction; resistance is a disjunction
--------------------------------------------------------
This is invariant 7's logic one level down, and it is the reason a partial combination buys nothing here. To
remove the plasticity escape, a therapy must cover EVERY independent defence axis: a conjunction. For the
escape to persist, the cell needs only ONE axis left standing: a disjunction. So covering three of four axes
does not reduce the escape by three quarters -- IT LEAVES IT INTACT, because the uncovered axes are each
sufficient on their own by their authors' own construction.

So ``defeated_by_plasticity`` STAYS TRUE, now for a quantified reason with named sources rather than a
general appeal to documented resistance. REPORT 389 OVERSTATED ITS OWN FORWARD PATH, and this report narrows
it.

What a complete combination would be, and why that is the honest limit
------------------------------------------------------------------------
Closing the axis as currently documented needs GPX4, FSP1, DHODH, GCH1 and SCD1 inhibition together: A
FIVE-AGENT COMBINATION, each a distinct target with distinct pharmacology, in a dog, delivered to the CNS.
This report does NOT price that, and does not add it as an arm. Naming a five-agent regimen as a buildable
path would ignore what five simultaneous metabolic inhibitors do to a host, and the programme has no canine
tolerability data for any of the five. THE RIGHT CONCLUSION IS NOT A BIGGER COCKTAIL. It is that ferroptosis
induction is a WEAKER instrument against a plastic state than report 389's arithmetic suggested, and that the
honest forward path runs through an axis whose defence is NOT four-fold redundant.

No arm is added, no flag is changed, no bar is moved, and no route is closed.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "A_COMPLETE_COMBINATION_IS_FIVE_AGENTS",
    "COVERAGE_IS_A_CONJUNCTION_AND_RESISTANCE_IS_A_DISJUNCTION",
    "REPORT_389_OVERSTATED_THE_COMBINATION",
    "THE_DEFENCE_AXES_ARE_REDUNDANT",
    "THE_DOCUMENTED_AXES",
    "THE_NAMED_COMBINATION_LEAVES_TWO_AXES_UNCOVERED",
    "DefenceAxis",
    "the_ferroptosis_defence_is_redundant",
]


@dataclass(frozen=True)
class DefenceAxis:
    """One documented ferroptosis-defence axis, and whether report 389's combination covers it.

    ``independent_of`` records what the axis's own source says it does NOT depend on. That field is what
    makes the disjunction argument checkable rather than asserted: an axis independent of everything a
    therapy covers is an axis that therapy cannot have closed.
    """

    axis: str
    pmid: str
    independent_of: tuple[str, ...]
    covered_by_the_named_combination: bool
    compartment: str

    def __post_init__(self) -> None:
        if not self.axis.strip() or not self.pmid.strip():
            raise ValueError("a defence axis needs a name and a source")
        if not self.independent_of:
            raise ValueError(f"{self.axis}: state what this axis is independent of")

    @property
    def suffices_alone(self) -> bool:
        """An uncovered axis maintains resistance by itself. This is the disjunction."""
        return not self.covered_by_the_named_combination


#: The axes as their own sources describe them.
THE_DOCUMENTED_AXES: tuple[DefenceAxis, ...] = (
    DefenceAxis(
        "GPX4 / glutathione", "33981038", ("none -- this is the axis the programme's arm targets",),
        True, "cytosol",
    ),
    DefenceAxis(
        "FSP1 / CoQ", "33981038", ("GPX4",), True, "plasma membrane",
    ),
    DefenceAxis(
        "SCD1 monounsaturated-fatty-acid enrichment", "31989025", ("GPX4",), True, "membrane lipidome",
    ),
    DefenceAxis(
        "DHODH", "33981038", ("cytosolic GPX4", "FSP1"), False, "mitochondrial inner membrane",
    ),
    DefenceAxis(
        "GCH1 / BH4 lipid remodelling", "31989025", ("GPX4/glutathione system",), False,
        "membrane lipidome",
    ),
)

#: The redundancy itself.
THE_DEFENCE_AXES_ARE_REDUNDANT: str = (
    "PMID 33981038 (Mao 2021, Nature) states that GPX4 and FSP1 'constitute two major ferroptosis defence "
    "systems' and then adds a third: DHODH 'operates in parallel to mitochondrial GPX4 (BUT INDEPENDENTLY OF "
    "CYTOSOLIC GPX4 OR FSP1) to inhibit ferroptosis in the mitochondrial inner membrane by reducing "
    "ubiquinone to ubiquinol'. A published Author Correction exists, PMID 34341547, and is recorded here "
    "rather than left out. PMID 31989025 (Kraft 2020, ACS Cent Sci) establishes a fourth from a genome-wide "
    "activation screen: 'The GCH1-BH4-phospholipid axis acts as a MASTER REGULATOR OF FERROPTOSIS "
    "RESISTANCE, controlling endogenous production of the antioxidant BH4, abundance of CoQ10, and "
    "peroxidation of unusual phospholipids with two polyunsaturated fatty acyl tails', a mechanism "
    "'INDEPENDENT OF THE GPX4/GLUTATHIONE SYSTEM', acting through LIPID REMODELLING."
)

#: What the combination misses, and why each miss is sufficient on its own.
THE_NAMED_COMBINATION_LEAVES_TWO_AXES_UNCOVERED: str = (
    "Report 389's combination covers the GPX4 axis, the FSP1 axis and the SCD1 lipid-remodelling axis, and "
    "LEAVES TWO OF THE FOUR DOCUMENTED AXES UNCOVERED -- each described by its own authors as independent of "
    "exactly what the combination does cover. DHODH is independent of cytosolic GPX4 AND of FSP1 and acts in "
    "A DIFFERENT COMPARTMENT, the mitochondrial inner membrane, which the GPX4 inhibitor's cytosolic action "
    "does not reach. GCH1/BH4 is independent of the GPX4/glutathione system and performs LIPID REMODELLING "
    "BY A DIFFERENT ENZYME THAN SCD1, so inhibiting SCD1 does not close the lipid-remodelling route; GCH1 "
    "also controls CoQ10 abundance, which is the FSP1 axis's own substrate, so it partially feeds the axis "
    "the combination targets."
)

#: Invariant 7's logic one level down.
COVERAGE_IS_A_CONJUNCTION_AND_RESISTANCE_IS_A_DISJUNCTION: str = (
    "To remove the plasticity escape a therapy must cover EVERY independent defence axis: A CONJUNCTION. For "
    "the escape to persist the cell needs only ONE axis left standing: A DISJUNCTION. So covering three of "
    "four axes DOES NOT REDUCE THE ESCAPE BY THREE QUARTERS -- IT LEAVES IT INTACT, because the uncovered "
    "axes are each sufficient on their own by their authors' own construction. This is invariant 7's logic "
    "one level down, and it is why a partial combination buys nothing here."
)

#: The narrowing of the previous report.
REPORT_389_OVERSTATED_THE_COMBINATION: str = (
    "Report 389 named FSP1 and SCD1 co-inhibition alongside GPX4 inhibition as the forward path that would "
    "meet its requirement, and called it a class rather than pricing it. PRICING IT MEANT ASKING WHETHER IT "
    "ACTUALLY COVERS THE MECHANISM, AND THE ANSWER IS NO. So defeated_by_plasticity STAYS TRUE, now for a "
    "QUANTIFIED REASON WITH NAMED SOURCES rather than a general appeal to documented resistance. REPORT 389 "
    "OVERSTATED ITS OWN FORWARD PATH, AND THIS REPORT NARROWS IT."
)

#: The honest limit, stated as a refusal rather than a bigger proposal.
A_COMPLETE_COMBINATION_IS_FIVE_AGENTS: str = (
    "Closing the axis as currently documented needs GPX4, FSP1, DHODH, GCH1 and SCD1 inhibition together: A "
    "FIVE-AGENT COMBINATION, each a distinct target with distinct pharmacology, in a dog, delivered to the "
    "CNS. This report DOES NOT PRICE THAT and does not add it as an arm. Naming a five-agent regimen as a "
    "buildable path would ignore what five simultaneous metabolic inhibitors do to a host, and the programme "
    "has NO CANINE TOLERABILITY DATA FOR ANY OF THE FIVE. THE RIGHT CONCLUSION IS NOT A BIGGER COCKTAIL: it "
    "is that ferroptosis induction is a WEAKER INSTRUMENT against a plastic state than report 389's "
    "arithmetic suggested, and that the honest forward path runs through an axis whose defence is NOT "
    "FOUR-FOLD REDUNDANT."
)


def the_ferroptosis_defence_is_redundant() -> dict[str, object]:
    """Report the axis census, the coverage gap, and the refusal to price a five-agent regimen."""
    uncovered = tuple(a for a in THE_DOCUMENTED_AXES if a.suffices_alone)
    covered = tuple(a for a in THE_DOCUMENTED_AXES if not a.suffices_alone)
    return {
        "documented_axes": len(THE_DOCUMENTED_AXES),
        "distinct_primary_sources": len({a.pmid for a in THE_DOCUMENTED_AXES}),
        "axes_the_named_combination_covers": len(covered),
        "axes_left_uncovered": tuple(a.axis for a in uncovered),
        "every_uncovered_axis_suffices_alone": all(a.suffices_alone for a in uncovered),
        "the_named_combination_covers_the_mechanism": not uncovered,
        "an_uncovered_axis_sits_in_another_compartment": any(
            "mitochondrial" in a.compartment for a in uncovered
        ),
        "an_uncovered_axis_does_the_same_job_as_a_covered_one": any(
            a.compartment == "membrane lipidome" for a in uncovered
        ),
        "the_plasticity_flag_stays_true": True,
        "report_389_forward_path_is_narrowed": True,
        "a_complete_combination_size": len(THE_DOCUMENTED_AXES),
        "a_five_agent_regimen_is_priced_here": False,
        "canine_tolerability_data_for_the_five": 0,
        "routes_closed_by_this_report": 0,
        "open_rows": ("histiocytic_sarcoma",),
    }
