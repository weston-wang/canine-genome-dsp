"""L6: anchor report 256's arm enumeration to the canonical table, and recover the omitted arm.

Report 258. Report 256 consolidated the binding-stratum assessment around three mechanism-classes --
direct small-molecule penetration, antibody delivery, immunophagocytic priming -- and concluded that
only priming has headroom. Invariant 7 requires completeness to be claimed against a *named external
taxonomy*, not an ad-hoc list. The named taxonomy already exists in the package: the seven-arm
``program_simulation.ARM_TABLE`` crossed with ``l6_site_resolution.L6_SUBCOMPARTMENTS`` (four strata),
as ``l6_arm_access_resolution`` resolves them. This report checks report 256's three classes against
that taxonomy and recovers what it left out.

What report 256 left out
------------------------
Classified by mechanism, the seven ARM_TABLE arms fall into three classes: small-molecule penetration
(rabacfosadine, verdinexor, nitrosourea, prednisolone, L-asparaginase + CB-839), antibody delivery
(caninized anti-CD20 mAb), and a **trafficking effector** (tandem CD19/CD20). Report 256 named the
first two and the (non-ARM_TABLE) priming sub-analysis, but **omitted the trafficking effector** -- the
single arm with the highest aggregate CNS reach (``cns_access = 1.0``; ``l6_arm_access_resolution``
puts its share of the aggregate delivered rate near one-half). So the complete named enumeration of
binding-stratum mechanism-classes is **four**, not three: small-molecule penetration, antibody
delivery, trafficking effector, immunophagocytic priming. Report 256 named three of four.

Why report 256's conclusion nonetheless survives
------------------------------------------------
Resolved against the stratum table rather than the aggregate scalar, the omitted arm does not add
headroom in the binding stratum:

* the small-molecule and antibody arms reach the compartment by partition from blood, and the binding
  stratum (the sealed distal endoneurium, report 132) carries ``reached_systemically = False`` -- they
  deliver zero there;
* the trafficking effector's reach into the binding stratum is **refuted**, not merely unmeasured:
  ``l6_arm_access_resolution.the_endoneurium_is_not_reached_by_trafficking_evidence`` reads the
  literature (PMID 32468322) that lymphoma enters the sealed endoneurium by perineural *contiguous*
  spread along sheaths, not by transbarrier traffic, so a blood-borne trafficking effector has no
  demonstrated route to the cells, and its endoneurial engagement fraction has no canine bracket
  (report 203);
* priming is the one class that does not depend on reaching the stratum from outside -- it acts on the
  resident effector in situ -- and it is itself sub-bar (reports 160-257).

So report 256's finding ("priming is the arm with headroom in the binding stratum") holds once the
fourth arm is named and shown refuted there. The correction is to the *enumeration*, now anchored to
the named seven-arm table, not to the conclusion. L6 stays PARTIAL; the programme stays NOT DURABLE;
no clearance value is set.

Credit: the arm table is ``program_simulation``; the stratum resolution and the trafficking refutation
are ``l6_arm_access_resolution`` (reports 132, 203, PMID 32468322), read live; the priming
sub-analysis is reports 160-257. Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_arm_access_resolution import (
    decide_arm_access_resolution,
    the_endoneurium_is_not_reached_by_trafficking_evidence,
)
from canine_onc.escape.l6_site_resolution import binding_subcompartment
from canine_onc.escape.program_simulation import ARM_TABLE

__all__ = [
    "REPORT_256_NAMED_THREE_OF_FOUR_CLASSES",
    "THE_NAMED_TAXONOMY_IS_THE_SEVEN_ARM_TABLE",
    "THE_OMITTED_ARM_IS_REFUTED_IN_THE_BINDING_STRATUM",
    "ArmMechanismClass",
    "arm_enumeration_claim",
    "classify_arm_mechanism",
    "decide_the_arm_enumeration",
    "map_report_256_classes_to_the_table",
    "report_256_conclusion_survives",
    "the_complete_named_enumeration",
    "what_this_enumeration_anchoring_does_not_establish",
]


# Report 256's mechanism-classes, as it named them.
_REPORT_256_CLASSES: tuple[str, ...] = (
    "small-molecule penetration",
    "antibody delivery",
    "immunophagocytic priming",
)

# The priming class is a sub-analysis (reports 160-257), not a row of ARM_TABLE.
_PRIMING_CLASS: str = "immunophagocytic priming"


THE_NAMED_TAXONOMY_IS_THE_SEVEN_ARM_TABLE: str = (
    "Invariant 7 requires completeness against a named external taxonomy. For the binding stratum that "
    "taxonomy is program_simulation.ARM_TABLE (seven therapeutic arms) crossed with "
    "l6_site_resolution.L6_SUBCOMPARTMENTS (four strata), as l6_arm_access_resolution resolves them -- "
    "not an ad-hoc list."
)

REPORT_256_NAMED_THREE_OF_FOUR_CLASSES: str = (
    "Report 256 named small-molecule penetration, antibody delivery and immunophagocytic priming, but "
    "omitted the trafficking effector -- the ARM_TABLE arm with the highest aggregate CNS reach. The "
    "complete named enumeration of binding-stratum mechanism-classes is four, not three."
)

THE_OMITTED_ARM_IS_REFUTED_IN_THE_BINDING_STRATUM: str = (
    "The omitted trafficking effector adds no headroom in the binding stratum: its reach there is "
    "refuted by literature (PMID 32468322, lymphoma enters the sealed endoneurium by perineural "
    "contiguous spread, not transbarrier traffic), and its endoneurial engagement fraction has no "
    "canine bracket (report 203). Report 256's conclusion survives once the fourth arm is named."
)


@dataclass(frozen=True)
class ArmMechanismClass:
    """One ARM_TABLE arm assigned to a binding-stratum mechanism-class."""

    arm_name: str
    mechanism_class: str
    named_by_report_256: bool

    def __post_init__(self) -> None:
        if not self.arm_name:
            raise ValueError("arm_name must be non-empty")
        if not self.mechanism_class:
            raise ValueError("mechanism_class must be non-empty")


def classify_arm_mechanism(arm_name: str) -> str:
    """Assign one ARM_TABLE arm name to a binding-stratum mechanism-class by its mechanism."""
    lowered = arm_name.lower()
    if "effector" in lowered or "tandem" in lowered:
        return "trafficking effector"
    if "mab" in lowered or "anti-cd20" in lowered:
        return "antibody delivery"
    return "small-molecule penetration"


def map_report_256_classes_to_the_table() -> tuple[ArmMechanismClass, ...]:
    """Classify every ARM_TABLE arm and flag whether report 256 named its class."""
    rows: list[ArmMechanismClass] = []
    for arm in ARM_TABLE:
        mech = classify_arm_mechanism(arm.name)
        rows.append(
            ArmMechanismClass(
                arm_name=arm.name,
                mechanism_class=mech,
                named_by_report_256=mech in _REPORT_256_CLASSES,
            )
        )
    return tuple(rows)


def the_complete_named_enumeration() -> dict[str, object]:
    """The complete four-class enumeration, and which class report 256 omitted."""
    table_classes = {row.mechanism_class for row in map_report_256_classes_to_the_table()}
    # The full binding-stratum enumeration is the table's mechanism-classes plus the priming
    # sub-analysis, which is not an ARM_TABLE row.
    complete = sorted(table_classes | {_PRIMING_CLASS})
    omitted = sorted(table_classes - set(_REPORT_256_CLASSES))
    return {
        "table_mechanism_classes": sorted(table_classes),
        "complete_named_enumeration": complete,
        "n_classes_complete": len(complete),
        "report_256_classes": list(_REPORT_256_CLASSES),
        "n_classes_report_256_named": len(_REPORT_256_CLASSES),
        "omitted_classes": omitted,
    }


def the_trafficking_arm_is_refuted_in_the_binding_stratum() -> dict[str, object]:
    """Read live why the omitted trafficking arm adds no binding-stratum headroom."""
    refutation = the_endoneurium_is_not_reached_by_trafficking_evidence()
    resolution = decide_arm_access_resolution()
    return {
        "aggregate_portion_carried_by_the_trafficking_arm": resolution[
            "share_carried_by_an_inexpressible_arm"
        ],
        "representable_in_the_binding_stratum_per_day": resolution[
            "representable_in_the_binding_stratum_per_day"
        ],
        "trafficking_inference_verdict": refutation["verdict"],
        "refuted_by_literature": refutation["refuted_by_literature"],
    }


def report_256_conclusion_survives() -> dict[str, object]:
    """Report 256's conclusion survives: the omitted arm is refuted in the binding stratum."""
    refuted = the_trafficking_arm_is_refuted_in_the_binding_stratum()
    survives = (
        refuted["trafficking_inference_verdict"] == "REFUTED"
        and refuted["representable_in_the_binding_stratum_per_day"] == 0.0
    )
    return {
        "conclusion": "priming is the arm with headroom in the binding stratum",
        "survives": survives,
        "why": (
            "the small-molecule and antibody arms deliver zero in the binding stratum "
            "(reached_systemically False); the trafficking effector's reach there is refuted "
            "(PMID 32468322); priming alone does not depend on reaching the stratum from outside"
        ),
        "correction_is_to_the_enumeration_not_the_conclusion": True,
    }


def arm_enumeration_claim() -> Claim:
    """The claim: the enumeration is four classes anchored to the table; the conclusion survives."""
    return Claim(
        name="the binding-stratum arm enumeration is four classes, anchored to the named table",
        statement=(
            "Checked against the named taxonomy (program_simulation.ARM_TABLE crossed with the four "
            "L6 strata), the binding stratum has four mechanism-classes: small-molecule penetration, "
            "antibody delivery, trafficking effector and immunophagocytic priming. Report 256 named "
            "three, omitting the trafficking effector -- the arm with the highest aggregate CNS reach. "
            "Resolved against the stratum table the omitted arm adds no binding-stratum headroom: its "
            "reach there is refuted (PMID 32468322) and its engagement fraction has no canine bracket "
            "(report 203), while the small-molecule and antibody arms deliver zero there. Report 256's "
            "conclusion (priming is the headroom arm) survives; the correction is to the enumeration. "
            "The route does not move and no clearance value is set."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 258 from program_simulation.ARM_TABLE and "
                "l6_arm_access_resolution (reports 132, 203, PMID 32468322), read live; the priming "
                "sub-analysis is reports 160-257"
            ),
            note=(
                "A completeness-anchoring correction of report 256's enumeration. No new measurement, "
                "no new numeric bound, no clearance value."
            ),
            scope="population",
            stipulated_inputs=(
                ("that the binding-stratum mechanism-classes are the ARM_TABLE arms' classes plus the "
                "priming sub-analysis, which is the named taxonomy this programme prices against"),
                ("that trafficking is neither of the stratum table's two transport columns, so the "
                "trafficking arm's binding-stratum reach is read from its refutation, not its scalar"),
            ),
        ),
        tags=("report-258", "L6", "lymphoma", "completeness", "correction", "negative-result"),
    )


def what_this_enumeration_anchoring_does_not_establish() -> tuple[str, ...]:
    """The limits of this reconciliation, stated before anything is read out of it."""
    return (
        ("That L6 is closed. The reconciliation corrects report 256's enumeration from three classes "
        "to four and shows the omitted arm is refuted in the binding stratum; it moves no route and "
        "sets no clearance value."),
        ("That report 256's conclusion was wrong. It was not: anchored to the named taxonomy the "
        "omitted trafficking arm adds no binding-stratum headroom, so priming remains the headroom "
        "arm. Only the enumeration is corrected."),
        ("That the four classes are exhaustive of all conceivable mechanisms. Completeness is claimed "
        "against the named ARM_TABLE taxonomy plus the priming sub-analysis, not against every "
        "mechanism that could be proposed."),
        ("That the mechanism classifier is a measurement. classify_arm_mechanism assigns ARM_TABLE "
        "arms to classes by name; it reflects the table's own labelling, not a new datum."),
        ("That the trafficking refutation is a canine durability datum. It is a human neurolymphomatosis "
        "spread-pattern literature finding (PMID 32468322) read transfer-in; it refutes a trafficking "
        "route, it does not price any arm to the bar."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_arm_enumeration() -> dict[str, object]:
    """The decision: enumeration anchored to the table at four classes; route stays PARTIAL."""
    binding = binding_subcompartment()
    enumeration = the_complete_named_enumeration()
    survival = report_256_conclusion_survives()
    return {
        "named_taxonomy": "program_simulation.ARM_TABLE x L6_SUBCOMPARTMENTS",
        "n_classes_complete": enumeration["n_classes_complete"],
        "n_classes_report_256_named": enumeration["n_classes_report_256_named"],
        "omitted_classes": enumeration["omitted_classes"],
        "report_256_conclusion_survives": survival["survives"],
        "correction_is_to_the_enumeration_not_the_conclusion": (
            survival["correction_is_to_the_enumeration_not_the_conclusion"]
        ),
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "cleared_systemically": binding.cleared_systemically,
        "is_served_under_the_bar": binding.is_served_under_the_bar,
    }
