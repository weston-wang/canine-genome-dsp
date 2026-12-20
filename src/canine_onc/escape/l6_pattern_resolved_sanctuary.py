"""L6 models one anatomical pattern. Fonti et al. name nine, and dogs are not in it.

Report 182 found that a named external taxonomy of canine nervous-system lymphoma
exists -- the thing invariant 7 requires before completeness can be claimed -- and that
L6's single "CNS pharmacological sanctuary" cell does not resolve it. It named the
re-enumeration and did not do it. This is that re-enumeration.

The taxonomy, verbatim
----------------------
Fonti et al. classify 92 nervous-system lymphomas, **45 of them canine**, into nine
pathological patterns (PMID 36899719): intraparenchymal mass, lymphomatosis cerebri,
intravascular lymphoma, meningeal mass, leptomeningeal lymphomatosis, extradural,
intradural-extramedullary, intramedullary, and neurolymphomatosis.

The finding: L6's deciding parameter is wrong for most canine cases
------------------------------------------------------------------
L6 decides on a single CNS penetration fraction phi -- the fraction of plasma drug
that crosses the blood-brain barrier. That model presumes the neoplastic cells sit in
the brain parenchyma, behind that barrier. In Fonti et al.'s canine series they mostly
do not:

- **Intravascular lymphoma: 10 of 22 canine intracranial cases (45.4%)** -- "almost
  half of the canine intracranial lymphomas". The cells grow "within the lumen of blood
  vessels with little or no extension into the neuroparenchyma". They are on the
  **blood side** of the barrier. No barrier crossing is required to reach them.
- **Neurolymphomatosis: 13 of 45 canine cases (28.9%)**, infiltrating the
  "endoneurium and perineurium of peripheral nerves" -- behind a **blood-nerve**
  barrier, not the blood-brain barrier.
- **Extradural** is the most prevalent spinal pattern in both species -- outside the
  blood-brain barrier entirely.
- **Intraparenchymal mass: 6 of 22 canine intracranial cases (27%)** -- the pattern
  L6 actually models.

Why this does not close L6, and must not be used to
---------------------------------------------------
It is tempting to read "the cells are in the lumen, so phi is 1" as closure for 45% of
intracranial cases. That reading is wrong twice over.

**First, report 120's rule.** The least accessible sub-population sets the
requirement. Splitting one cell into nine cannot close a route; it can only identify
which pattern is the binding constraint. A route whose worst pattern is open is open.
:func:`the_binding_pattern_sets_the_requirement` enforces this.

**Second, intravascular lymphoma swaps a permeability barrier for a perfusion
barrier, and the swap is not obviously favourable.** The same source reports that
"progressive occlusion of blood vessels with neoplastic cells leads to thrombosis,
hemorrhage, and infarction", with "multifocal thrombosis, hemorrhage, and necrosis"
consistently associated. A thrombosed vessel delivers no drug to the cells occluding
it. Direct plasma exposure makes delivery easier; loss of perfusion makes it harder;
no canine measurement separates the two. The direction is **ambiguous**, and this
module reports it as ambiguous rather than picking the favourable side -- which is
exactly the error report 182 caught in report 181's denominator.

What is honestly new
--------------------
L6's enumeration is now **pattern-resolved against a named taxonomy**, and the result
is worse for the programme, not better: the pattern L6 models accounts for 6 of 22
canine intracranial cases, and the largest pattern is one whose delivery physics the
programme has never modelled at all.

Limitations
-----------
Counts are from one 45-dog series. Five of the nine patterns have no canine count in
the text read, and none is invented here -- see
:func:`patterns_without_a_canine_count`. No pattern is priced: assigning a barrier
class is not the same as deriving a penetration fraction for it.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "BARRIER_CLASSES",
    "CANINE_INTRACRANIAL_TOTAL",
    "CANINE_NSL_TOTAL",
    "NINE_PATTERNS",
    "PatternCell",
    "decide_pattern_resolved_sanctuary",
    "intravascular_swaps_permeability_for_perfusion",
    "l6_models_one_of_nine",
    "pattern_cells",
    "pattern_resolved_claim",
    "patterns_without_a_canine_count",
    "the_binding_pattern_sets_the_requirement",
    "the_largest_intracranial_pattern_is_not_a_permeability_problem",
    "what_the_pattern_resolution_does_not_establish",
]

#: PMID 36899719, verbatim and in the order the source lists them.
NINE_PATTERNS: tuple[str, ...] = (
    "intraparenchymal mass",
    "lymphomatosis cerebri",
    "intravascular lymphoma",
    "meningeal mass",
    "leptomeningeal lymphomatosis",
    "extradural",
    "intradural-extramedullary",
    "intramedullary",
    "neurolymphomatosis",
)

#: Canine denominators from that series.
CANINE_NSL_TOTAL: int = 45
CANINE_INTRACRANIAL_TOTAL: int = 22

#: The barrier a drug must cross to reach cells in each pattern.
BARRIER_CLASSES: tuple[str, ...] = (
    "blood-brain barrier",
    "blood-nerve barrier",
    "none: cells occupy the vessel lumen",
    "none: outside the dura",
    "blood-spinal cord barrier",
    "blood-CSF barrier",
)


@dataclass(frozen=True)
class PatternCell:
    """One pattern of the named taxonomy, with the barrier it actually presents."""

    pattern: str
    abbreviation: str
    canine_count: int | None
    denominator: int | None
    barrier: str
    requirement_direction: str
    why: str

    def __post_init__(self) -> None:
        if self.pattern not in NINE_PATTERNS:
            raise ValueError(f"{self.pattern!r} is not in the named taxonomy")
        if self.barrier not in BARRIER_CLASSES:
            raise ValueError(f"{self.barrier!r} is not a recognised barrier class")
        if self.requirement_direction not in {"same as L6", "lower than L6", "ambiguous", "unknown"}:
            raise ValueError(f"unknown requirement direction: {self.requirement_direction!r}")
        if (self.canine_count is None) != (self.denominator is None):
            raise ValueError("a count and its denominator are given together or not at all")
        if self.canine_count is not None and (
            self.denominator is None or not 0 <= self.canine_count <= self.denominator
        ):
            raise ValueError("a count must lie within its denominator")
        if not self.why:
            raise ValueError("a pattern cell states its reasoning")

    @property
    def canine_share(self) -> float | None:
        """Share of its denominator, or None where the source gives no count."""
        if self.canine_count is None or not self.denominator:
            return None
        return self.canine_count / self.denominator

    @property
    def is_behind_the_blood_brain_barrier(self) -> bool:
        return self.barrier == "blood-brain barrier"


def pattern_cells() -> tuple[PatternCell, ...]:
    """The nine patterns, with canine counts only where the source gives them."""
    return (
        PatternCell(
            pattern="intraparenchymal mass",
            abbreviation="IP",
            canine_count=6,
            denominator=CANINE_INTRACRANIAL_TOTAL,
            barrier="blood-brain barrier",
            requirement_direction="same as L6",
            why=(
                "cells sit in the brain parenchyma behind the blood-brain barrier; this is the "
                "pattern L6's single penetration parameter actually models"
            ),
        ),
        PatternCell(
            pattern="lymphomatosis cerebri",
            abbreviation="LC",
            canine_count=1,
            denominator=CANINE_INTRACRANIAL_TOTAL,
            barrier="blood-brain barrier",
            requirement_direction="same as L6",
            why=(
                "diffuse infiltration of white matter and leptomeninges, behind the barrier; "
                "first described in a dog in this series, so one case is the whole canine record"
            ),
        ),
        PatternCell(
            pattern="intravascular lymphoma",
            abbreviation="IVL",
            canine_count=10,
            denominator=CANINE_INTRACRANIAL_TOTAL,
            barrier="none: cells occupy the vessel lumen",
            requirement_direction="ambiguous",
            why=(
                "the largest canine intracranial pattern: cells grow within the vessel lumen "
                "with little or no extension into the neuroparenchyma, so no barrier crossing "
                "is needed -- but progressive occlusion, thrombosis and infarction remove the "
                "perfusion that would deliver the drug, and no canine measurement separates the "
                "two effects"
            ),
        ),
        PatternCell(
            pattern="meningeal mass",
            abbreviation="MM",
            canine_count=None,
            denominator=None,
            barrier="blood-CSF barrier",
            requirement_direction="unknown",
            why=(
                "an extraparenchymal pattern bordering the CSF compartment; the source gives no "
                "separate canine count, reporting meningeal mass and leptomeningeal "
                "lymphomatosis together"
            ),
        ),
        PatternCell(
            pattern="leptomeningeal lymphomatosis",
            abbreviation="LL",
            canine_count=None,
            denominator=None,
            barrier="blood-CSF barrier",
            requirement_direction="unknown",
            why=(
                "grouped with meningeal mass as extraparenchymal in the source, so no separate "
                "canine count is available"
            ),
        ),
        PatternCell(
            pattern="extradural",
            abbreviation="ED",
            canine_count=None,
            denominator=None,
            barrier="none: outside the dura",
            requirement_direction="lower than L6",
            why=(
                "the most prevalent spinal pattern in both species; outside the dura and so "
                "outside the blood-brain barrier, which can only lower the delivery requirement"
            ),
        ),
        PatternCell(
            pattern="intradural-extramedullary",
            abbreviation="ID-EM",
            canine_count=None,
            denominator=None,
            barrier="blood-CSF barrier",
            requirement_direction="unknown",
            why=(
                "inside the dura but outside the cord, bordering CSF rather than parenchyma; no "
                "separate canine count is given"
            ),
        ),
        PatternCell(
            pattern="intramedullary",
            abbreviation="IM",
            canine_count=None,
            denominator=None,
            barrier="blood-spinal cord barrier",
            requirement_direction="unknown",
            why=(
                "within the spinal cord, behind the blood-spinal cord barrier, which L6 does "
                "not model separately from the blood-brain barrier; no canine count is given"
            ),
        ),
        PatternCell(
            pattern="neurolymphomatosis",
            abbreviation="NL",
            canine_count=13,
            denominator=CANINE_NSL_TOTAL,
            barrier="blood-nerve barrier",
            requirement_direction="unknown",
            why=(
                "the largest canine pattern overall at 13/45: infiltration of the endoneurium "
                "and perineurium of peripheral nerves, behind a blood-nerve barrier that L6 "
                "does not model"
            ),
        ),
    )


def l6_models_one_of_nine() -> dict:
    """How much of the canine record L6's deciding parameter actually covers."""
    cells = pattern_cells()
    bbb = tuple(cell for cell in cells if cell.is_behind_the_blood_brain_barrier)
    counted = tuple(cell for cell in bbb if cell.canine_count is not None)
    return {
        "patterns_in_the_taxonomy": len(NINE_PATTERNS),
        "l6_cells": 1,
        "l6_deciding_parameter": "a single CNS penetration fraction, phi",
        "patterns_behind_the_blood_brain_barrier": tuple(cell.abbreviation for cell in bbb),
        "intracranial_cases_in_those_patterns": sum(cell.canine_count or 0 for cell in counted),
        "canine_intracranial_total": CANINE_INTRACRANIAL_TOTAL,
        "share_of_intracranial_cases_l6_models": (
            sum(cell.canine_count or 0 for cell in counted) / CANINE_INTRACRANIAL_TOTAL
        ),
        "the_parameter_is_wrong_for_the_majority": (
            sum(cell.canine_count or 0 for cell in counted) < CANINE_INTRACRANIAL_TOTAL / 2
        ),
        "enumeration_is_complete_against_the_named_taxonomy": False,
    }


def the_largest_intracranial_pattern_is_not_a_permeability_problem() -> dict:
    """Intravascular lymphoma is 10/22, and L6 has never modelled its physics."""
    ivl = next(cell for cell in pattern_cells() if cell.abbreviation == "IVL")
    ip = next(cell for cell in pattern_cells() if cell.abbreviation == "IP")
    return {
        "pattern": ivl.pattern,
        "canine_intracranial_count": ivl.canine_count,
        "canine_intracranial_share": ivl.canine_share,
        "source_wording": "almost half of the canine intracranial lymphomas",
        "the_pattern_l6_models": ip.pattern,
        "its_count": ip.canine_count,
        "its_share": ip.canine_share,
        "the_largest_pattern_exceeds_the_modelled_one": (ivl.canine_count or 0) > (
            ip.canine_count or 0
        ),
        "l6_has_a_delivery_model_for_it": False,
    }


def intravascular_swaps_permeability_for_perfusion() -> dict:
    """Luminal cells need no barrier crossing, and occlusion removes their perfusion."""
    return {
        "why_delivery_could_be_easier": (
            "the neoplastic cells occupy the vessel lumen with little or no extension into the "
            "neuroparenchyma, so they are on the blood side of the barrier and see plasma drug "
            "directly; no penetration fraction applies"
        ),
        "why_delivery_could_be_harder": (
            "progressive occlusion of blood vessels with neoplastic cells leads to thrombosis, "
            "hemorrhage and infarction, consistently associated with the canine cases; a "
            "thrombosed vessel delivers no drug to the cells occluding it"
        ),
        "which_dominates": "unknown",
        "a_canine_measurement_separates_them": False,
        "direction_is_ambiguous": True,
        "the_favourable_side_is_not_taken": True,
        "why_not": (
            "taking the favourable side of an ambiguous mechanism is the error report 182 "
            "caught in report 181's denominator; an ambiguity is reported as one"
        ),
        "priced_here": False,
    }


def the_binding_pattern_sets_the_requirement() -> dict:
    """Report 120's rule: splitting a cell into nine cannot close a route."""
    cells = pattern_cells()
    unresolved = tuple(
        cell.abbreviation for cell in cells if cell.requirement_direction in {"unknown", "ambiguous"}
    )
    return {
        "rule": (
            "report 120: the least accessible sub-population sets the requirement, and egress "
            "can only lower it"
        ),
        "patterns_whose_requirement_is_unresolved": unresolved,
        "patterns_resolved_as_lower_than_l6": tuple(
            cell.abbreviation for cell in cells if cell.requirement_direction == "lower than L6"
        ),
        "a_route_with_an_open_worst_pattern_is_open": True,
        "splitting_the_cell_can_close_the_route": False,
        "what_splitting_achieves": (
            "it identifies which pattern is the binding constraint, and shows that the "
            "programme's deciding parameter was never the binding one"
        ),
        "l6_status_after_this_report": "PARTIAL, unchanged",
    }


def patterns_without_a_canine_count() -> tuple[str, ...]:
    """The patterns the source does not count separately. None is invented here."""
    return tuple(cell.pattern for cell in pattern_cells() if cell.canine_count is None)


def decide_pattern_resolved_sanctuary() -> dict:
    """The verdict. The route is not moved, and the finding is adverse."""
    coverage = l6_models_one_of_nine()
    largest = the_largest_intracranial_pattern_is_not_a_permeability_problem()
    return {
        "patterns_enumerated": len(NINE_PATTERNS),
        "patterns_with_a_canine_count": len(NINE_PATTERNS) - len(patterns_without_a_canine_count()),
        "share_of_intracranial_cases_l6_models": coverage["share_of_intracranial_cases_l6_models"],
        "largest_intracranial_pattern": largest["pattern"],
        "largest_pattern_is_priced": False,
        "enumeration_complete_against_the_named_taxonomy": False,
        "route_moved": False,
        "verdict": (
            "L6 carries one cell decided by one penetration fraction, which presumes cells "
            "behind the blood-brain barrier. In the 45-dog named series, the patterns that "
            "actually sit there account for 7 of 22 intracranial cases; the largest single "
            "pattern, intravascular lymphoma at 10 of 22, puts the cells inside the vessel "
            "lumen, and the largest pattern overall, neurolymphomatosis at 13 of 45, puts them "
            "behind a blood-nerve barrier. Neither has a delivery model in the programme. "
            "Intravascular disease trades a permeability barrier for a perfusion barrier and "
            "the direction is ambiguous, so the favourable reading is refused. Under report "
            "120's rule a split cannot close a route, only locate its binding constraint -- "
            "and the binding constraint was never the parameter L6 decides on. L6 remains "
            "PARTIAL; the programme remains NOT DURABLE."
        ),
    }


def pattern_resolved_claim() -> Claim:
    """The graded claim: canine counts, read from a named external taxonomy."""
    coverage = l6_models_one_of_nine()
    return Claim(
        name="L6 resolves one of nine canine nervous-system lymphoma patterns",
        statement=(
            "Fonti et al. classify 45 canine nervous-system lymphomas into nine pathological "
            "patterns. L6 decides on a single blood-brain-barrier penetration fraction, which "
            "applies to "
            f"{coverage['intracranial_cases_in_those_patterns']} of "
            f"{CANINE_INTRACRANIAL_TOTAL} canine intracranial cases. Intravascular lymphoma "
            "(10/22) places the cells in the vessel lumen and neurolymphomatosis (13/45) behind "
            "a blood-nerve barrier; the programme models neither. The enumeration is therefore "
            "not complete against the named taxonomy."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source="PMID 36899719 (Fonti et al., 92 nervous-system lymphomas, 45 canine)",
            note=(
                "Counts come from one 45-dog series and are histopathological, not therapeutic: "
                "the series reports pathology, not response to treatment. Five patterns have no "
                "separate canine count in it and none is invented. Assigning a barrier class to "
                "a pattern is not the same as deriving a penetration fraction for it, and no "
                "pattern is priced here."
            ),
            scope="population",
        ),
        load_bearing=True,
        tags=("L6", "taxonomy", "enumeration", "completeness", "correction"),
    )


def what_the_pattern_resolution_does_not_establish() -> tuple[str, ...]:
    """The limits, stated rather than left to a reader."""
    return (
        (
            "it does not price any pattern: assigning a barrier class is not deriving a "
            "penetration fraction, and no arm is scored against a pattern-specific requirement"
        ),
        (
            "it does not close any pattern, and under report 120's rule a split cannot close a "
            "route at all -- a route whose worst pattern is open is open"
        ),
        (
            "it does not resolve whether intravascular disease is easier or harder to treat: "
            "direct plasma exposure and occluded perfusion run in opposite directions and no "
            "canine measurement separates them"
        ),
        (
            "the counts are from a single 45-dog histopathological series and describe where "
            "lymphoma was found, not how it responded; a referral-pathology series may not "
            "reflect the pattern mix of dogs presenting for treatment"
        ),
        (
            "five of the nine patterns have no separate canine count in the source, so the "
            "shares here are computed only over the patterns it counts"
        ),
        (
            "it does not establish that the taxonomy is itself complete; it is the named "
            "external taxonomy invariant 7 requires, not a proof that nine is the right number"
        ),
    )
