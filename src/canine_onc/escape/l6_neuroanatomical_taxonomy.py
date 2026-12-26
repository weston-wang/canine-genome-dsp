"""L6 against a named external taxonomy: the universe was short, and the residue has a name.

Report 126 proved a structural result -- spatial coverage removes ``-log10(1 - T)`` logs, so no
spatially bounded delivery arm can close an eradication bar -- and named the only object left:
an **extravascular, non-focal** deposit, served by neither a catheter (not focal) nor plasma
(not intravascular). This module asks whether that object exists in canine CNS lymphoma, and
asks it against a named external taxonomy rather than against the platform's own partition.

It does exist, it is the characteristic pattern of the platform's index subtype, and finding it
also shows the platform's L6 enumeration was incomplete.

The named external taxonomy
---------------------------
AGENTS.md invariant 7 permits a completeness claim only against a NAMED external taxonomy. For
canine nervous-system lymphoma there is one:

    Siso et al., *Vet Pathol* 54(1):53-60, 2017 (PMID 27511313), "Canine Nervous System
    Lymphoma Subtypes Display Characteristic Neuroanatomical Patterns."

It is the right instrument for this question: **37 dogs** with necropsy-confirmed neural
involvement, classified by the canine malignant lymphoma scheme that is itself based on the
**human World Health Organization classification** of lymphoid neoplasms, resolved into **12
lymphoma subtypes**, and from those "**6 different anatomically based histologically defined
patterns of lymphoma infiltration in the nervous system of dogs**".

**Honest limit on this module's completeness claim.** PMID 27511313 has no PubMed Central
record, so only its abstract is retrievable here. The abstract states the count -- six -- and
names four: **meningeal**, **perivascular**, **periventricular** and **peripheral nerve**. Two
patterns are counted but not named in what can be read. This module therefore claims
completeness over *the named four* and records that two are unenumerated. It does not guess
them.

Finding 1: the platform's L6 enumeration was short
--------------------------------------------------
Report 124 partitioned L6 into three sub-compartments -- CSF-suspended, leptomeningeal
adherent, intravascular/intraparenchymal -- each with canine evidence, and that partition has
carried every L6 decision since. Against the taxonomy it is incomplete in a specific way:
**peripheral nerve involvement does not appear anywhere in** ``canine_onc``.

That omission is not cosmetic. Peripheral nerve infiltration is "a frequent feature of" PTCL,
and PTCL is **16 of 37 dogs (43.2%)** in the cohort. The blood-nerve barrier is a sanctuary on
the same footing as the blood-brain barrier, and neurolymphomatosis is its L6. The platform has
been deciding L6 over a partition that omits a compartment occupied by the commonest T-cell
subtype in the only systematic canine series.

Finding 2: the residue report 126 predicted is the perivascular compartment
---------------------------------------------------------------------------
Mapping the named patterns onto arm classes, using this platform's own prior results:

* **Meningeal** and **periventricular** -- reached by an intraventricular or intrathecal agent
  at ``phi = 1`` by construction (report 124). CSF nucleated counts above **64 cells/uL**
  correlate with marked meningeal and periventricular infiltration, so the compartment is also
  the one CSF cytology actually samples.
* **Intravascular** -- canine cerebral IVL is defined by proliferation "within the lumina of
  small blood vessels **in the absence of a primary extravascular mass or leukemia**" (PMID
  30286705, ten dogs restricted to the CNS). A cell in a lumen sees plasma-level drug, so
  ``phi = 1`` by location and this is **not a sanctuary at all** -- report 124's own
  complication, now with a definitional citation behind it.
* **Perivascular** -- extravascular, distributed along the vasculature rather than massed, and
  "characteristic of DLBCL". **This is exactly the intersection report 126 predicted would be
  left over**: a catheter cannot cover it because it is not focal, and plasma cannot reach it at
  full concentration because it is across the blood-brain barrier.

The discriminating term is **CSF-surface contact**, not extravascularity. All four named
patterns are extravascular and non-focal, so those two properties do not separate them.
Meningeal and periventricular infiltration sit *on* a CSF surface, where an intraventricular
agent is in direct contact at ``phi = 1``. The perivascular space is behind the glia limitans
and the endoneurium is behind the blood-nerve barrier; putting an agent in CSF does not reach
either. Applying that test leaves exactly two unserved patterns -- **perivascular** and
**peripheral nerve** -- and they fail for different reasons: the first is inside the platform's
L6 universe and unserved, the second is not in that universe at all.

DLBCL is the platform's index subtype and the dominant B-cell subtype in the cohort (21 of 37
dogs are B-cell, "with predominant subtypes including ... DLBCL"). So the one pattern that no
priced arm class serves is the characteristic pattern of the disease the whole programme models.

Finding 3: there is exactly one candidate mechanism, it is canine, and it has no rate
--------------------------------------------------------------------------------------
Report 126's corollary was that L6 can only be closed by "an arm whose reach is not a
geometry". For the perivascular compartment such a reach is measured to exist in the dog:

    Dobson et al., *Clin Sci (Lond)* 131(22):2745-2752, 2017 (PMID 29021222), "The perivascular
    pathways for influx of cerebrospinal fluid are most efficient in the midbrain."

"Convective influx/glymphatic entry of the cerebrospinal fluid into the brain parenchyma occurs
along the **pial-glial basement membranes of arteries**." In the dog -- in vivo MRI and PET in
one animal, post-mortem electron microscopy in another -- the authors measured pial-glial
basement membrane thickness and "an increase in the **convective influx** of fluid from the
subarachnoid space", concluding that the results are "**highly significant for the intrathecal
drug delivery into the brain**".

Three things follow, and they matter:

1. **It breaks report 124's transport model for this compartment specifically.** Report 124
   modelled CSF-to-parenchyma transport as pure diffusion and derived 0.066-1.14 mm. Along
   perivascular basement membranes the transport is **convective**, so the ``sqrt(2 * D * t)``
   ceiling does not govern it.
2. **It is anatomically coextensive with the target.** The glymphatic influx route *is* the
   perivascular space. This is not an arm reaching toward a compartment; it is a pathway that
   runs through it. That is what "reach that is not a geometry" means.
3. **It has no rate.** The canine work reports membrane thickness and a qualitative increase in
   influx, in ``n = 1`` animal in vivo. There is no flux, no penetration depth in millimetres,
   no concentration at depth, and no canine lymphoma experiment in which an intrathecal agent
   cleared a perivascular deposit. Nothing here can be converted into a per-day kill.

So the route is **OPEN with a named mechanism and no number** -- which is a different kind of
open from reports 111-126, where the arms had numbers and the numbers were short.

What this module deliberately does not do
-----------------------------------------
It does not promote L6. A convective pathway whose existence is measured and whose magnitude is
not is a *candidate*, and ``ClosureLedger`` refuses sub-bar closure by construction. It also
does not add the peripheral-nerve compartment to report 124's partition: that is an edit to a
load-bearing enumeration and belongs in its own report, with its own canine evidence, not as a
side effect of this one. The gap is recorded so it cannot be lost.

Limitations
-----------
* **Two of six patterns are unenumerated.** The completeness claim covers the four named in the
  retrievable abstract. If either unnamed pattern is also extravascular and non-focal, the
  residue is larger than this module states, never smaller.
* **The taxonomy's cohort is necropsy-selected**, 36 of 37 secondary, so it describes the
  anatomy of neural involvement and not its incidence in living treated dogs.
* **The glymphatic measurement is n = 1 in vivo and n = 1 post mortem**, in normal dogs, and its
  own finding is regional heterogeneity -- the midbrain is best equipped, so other regions are
  worse. The perivascular DLBCL pattern is not midbrain-restricted.
* **Size selectivity is unaddressed.** Perivascular basement-membrane influx is characterised
  for solutes and tracers. Whether a 150 kDa antibody, a liposome or a cell traverses the same
  path is not established in any species here, and it is the first thing that would have to be.
* **Primary CNS involvement is rare**: 4% of canine non-Hodgkin lymphomas primary, 5-12%
  secondary. L6 is a route for a minority of dogs, which bears on its weight in the conjunction
  but not on whether it is closed.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.l6_site_resolution import L6_SUBCOMPARTMENTS

__all__ = [
    "GLYMPHATIC_CANINE_EM_ANIMALS",
    "GLYMPHATIC_CANINE_INVIVO_ANIMALS",
    "IVL_COHORT_DOGS",
    "NAMED_PATTERNS",
    "PATTERNS_IDENTIFIED",
    "PATTERNS_UNNAMED_IN_ABSTRACT",
    "PRIMARY_CNS_INVOLVEMENT_FRACTION",
    "SECONDARY_CNS_INVOLVEMENT_FRACTION",
    "SISO_B_CELL_DOGS",
    "SISO_COHORT_DOGS",
    "SISO_CSF_THRESHOLD_PER_UL",
    "SISO_PRIMARY_DOGS",
    "SISO_SECONDARY_DOGS",
    "SISO_SUBTYPES",
    "SISO_T_CELL_DOGS",
    "THE_GLYMPHATIC_ROUTE_IS_COEXTENSIVE_WITH_THE_TARGET",
    "THE_INTRAVASCULAR_PATTERN_IS_NOT_A_SANCTUARY",
    "THE_PERIVASCULAR_PATTERN_IS_THE_PREDICTED_RESIDUE",
    "THE_PLATFORM_ENUMERATION_IS_SHORT",
    "NeuroanatomicalPattern",
    "decide_perivascular_residue",
    "enumeration_gap",
    "glymphatic_candidate",
    "named_external_taxonomy",
    "pattern_arm_mapping",
    "taxonomy_claim",
    "the_perivascular_residue_does_not_close_l6",
    "the_unserved_pattern",
    "unserved_patterns",
]

#: PMID 27511313: dogs with necropsy-confirmed nervous-system lymphoma involvement.
SISO_COHORT_DOGS: int = 37
#: PMID 27511313: dogs with primary neural involvement.
SISO_PRIMARY_DOGS: int = 1
#: PMID 27511313: dogs with secondary neural involvement.
SISO_SECONDARY_DOGS: int = 36
#: PMID 27511313: T-cell cases in the cohort.
SISO_T_CELL_DOGS: int = 16
#: PMID 27511313: B-cell cases in the cohort.
SISO_B_CELL_DOGS: int = 21
#: PMID 27511313: WHO-based lymphoma subtypes represented.
SISO_SUBTYPES: int = 12
#: PMID 27511313: anatomically based histologically defined infiltration patterns identified.
PATTERNS_IDENTIFIED: int = 6
#: PMID 27511313: CSF nucleated count correlating with marked meningeal/periventricular
#: infiltration, cells/uL.
SISO_CSF_THRESHOLD_PER_UL: float = 64.0
#: PMID 27511313: fraction of canine non-Hodgkin lymphomas with PRIMARY nervous system onset.
PRIMARY_CNS_INVOLVEMENT_FRACTION: float = 0.04
#: PMID 27511313: fraction with SECONDARY nervous system involvement.
SECONDARY_CNS_INVOLVEMENT_FRACTION: tuple[float, float] = (0.05, 0.12)
#: PMID 30286705: canine cerebral intravascular lymphoma cases restricted to the CNS.
IVL_COHORT_DOGS: int = 10
#: PMID 29021222: dogs imaged in vivo (MRI and PET) for perivascular convective influx.
GLYMPHATIC_CANINE_INVIVO_ANIMALS: int = 1
#: PMID 29021222: dogs examined post mortem by electron microscopy.
GLYMPHATIC_CANINE_EM_ANIMALS: int = 1

THE_PLATFORM_ENUMERATION_IS_SHORT = (
    "Report 124 partitioned L6 into three sub-compartments and every L6 decision since has run "
    "on that partition. The named external taxonomy counts six patterns, and peripheral nerve "
    "involvement -- 'a frequent feature of' PTCL, which is 16 of 37 dogs (43.2%) in the cohort "
    "-- appears nowhere in canine_onc. The blood-nerve barrier is a sanctuary on the same "
    "footing as the blood-brain barrier. The platform has been deciding L6 over a partition "
    "that omits a compartment occupied by the commonest T-cell subtype in the only systematic "
    "canine series."
)

THE_INTRAVASCULAR_PATTERN_IS_NOT_A_SANCTUARY = (
    "Canine cerebral intravascular lymphoma is DEFINED as proliferation within the lumina of "
    "small blood vessels in the absence of a primary extravascular mass or leukemia (PMID "
    "30286705, ten dogs restricted to the CNS). A cell in a vessel lumen sees plasma-level "
    "drug, so phi = 1 by location. Report 124 raised this as a complication cutting the other "
    "way; the definition now carries it."
)

THE_PERIVASCULAR_PATTERN_IS_THE_PREDICTED_RESIDUE = (
    "Report 126 predicted the only object left would be extravascular and non-focal. The "
    "perivascular pattern is exactly that -- distributed along the vasculature rather than "
    "massed, and across the blood-brain barrier -- so a catheter cannot cover it and plasma "
    "cannot reach it at full concentration. It is also 'characteristic of DLBCL', the "
    "platform's index subtype and the predominant B-cell subtype in the cohort."
)

THE_GLYMPHATIC_ROUTE_IS_COEXTENSIVE_WITH_THE_TARGET = (
    "Convective glymphatic influx travels along the pial-glial basement membranes of arteries, "
    "which is the perivascular space itself. This is not an arm reaching toward a compartment "
    "across a distance; it is a pathway that runs through it. That is what report 126 meant by "
    "a reach that is not a geometry, and it is measured to exist in the dog (PMID 29021222) -- "
    "with no rate attached."
)


@dataclass(frozen=True)
class NeuroanatomicalPattern:
    """One pattern from the named external taxonomy, mapped to an arm class."""

    name: str
    associated_subtype: str
    extravascular: bool
    focal: bool
    csf_surface_accessible: bool
    serving_arm_class: str
    a_rate_exists: bool

    def __post_init__(self) -> None:
        for field_name in ("name", "associated_subtype", "serving_arm_class"):
            if not getattr(self, field_name).strip():
                raise ValueError(f"{field_name} must be non-empty")

    @property
    def is_the_residue(self) -> bool:
        """Served by no arm class: extravascular, non-focal, and not a CSF-contact surface.

        The third term is what discriminates. Meningeal and periventricular infiltration are
        also extravascular and non-focal, but they sit ON a CSF surface, so an intraventricular
        or intrathecal agent is in direct contact with them at ``phi = 1``. The perivascular
        space is behind the glia limitans, and the endoneurium is behind the blood-nerve
        barrier: neither is reached by putting an agent in CSF.
        """
        return self.extravascular and not self.focal and not self.csf_surface_accessible


#: The four patterns PMID 27511313's retrievable abstract names, mapped to arm classes.
NAMED_PATTERNS: tuple[NeuroanatomicalPattern, ...] = (
    NeuroanatomicalPattern(
        name="meningeal",
        associated_subtype="DLBCL",
        extravascular=True,
        focal=False,
        csf_surface_accessible=True,
        serving_arm_class="intraventricular / intrathecal, phi = 1 by construction (report 124)",
        a_rate_exists=False,
    ),
    NeuroanatomicalPattern(
        name="periventricular",
        associated_subtype="DLBCL",
        extravascular=True,
        focal=False,
        csf_surface_accessible=True,
        serving_arm_class="intraventricular / intrathecal, phi = 1 by construction (report 124)",
        a_rate_exists=False,
    ),
    NeuroanatomicalPattern(
        name="perivascular",
        associated_subtype="DLBCL",
        extravascular=True,
        focal=False,
        csf_surface_accessible=False,
        serving_arm_class="none priced -- behind the glia limitans; the residue report 126 "
        "predicted",
        a_rate_exists=False,
    ),
    NeuroanatomicalPattern(
        name="peripheral nerve",
        associated_subtype="PTCL",
        extravascular=True,
        focal=False,
        csf_surface_accessible=False,
        serving_arm_class="none -- behind the blood-nerve barrier, and absent from the "
        "platform's L6 partition entirely",
        a_rate_exists=False,
    ),
)

#: PMID 27511313 counts six patterns; the retrievable abstract names four. Not guessed.
PATTERNS_UNNAMED_IN_ABSTRACT: int = PATTERNS_IDENTIFIED - len(NAMED_PATTERNS)


def named_external_taxonomy() -> dict[str, object]:
    """The taxonomy this module claims completeness against, with its honest limit."""
    return {
        "source": "PMID 27511313 (Siso et al., Vet Pathol 54(1):53-60, 2017)",
        "is_external": True,
        "built_on": "the canine malignant lymphoma scheme based on the human WHO classification",
        "cohort_dogs": SISO_COHORT_DOGS,
        "primary_dogs": SISO_PRIMARY_DOGS,
        "secondary_dogs": SISO_SECONDARY_DOGS,
        "subtypes": SISO_SUBTYPES,
        "patterns_identified": PATTERNS_IDENTIFIED,
        "patterns_named_here": len(NAMED_PATTERNS),
        "patterns_unnamed": PATTERNS_UNNAMED_IN_ABSTRACT,
        "completeness_claim_covers": tuple(p.name for p in NAMED_PATTERNS),
        "why_incomplete": (
            "PMID 27511313 has no PubMed Central record, so only its abstract is retrievable. "
            "The abstract states the count and names four patterns. The other two are counted "
            "but not named, and are not guessed here"
        ),
        "direction_of_the_error": (
            "if either unnamed pattern is also extravascular and non-focal, the residue is "
            "LARGER than this module states, never smaller"
        ),
    }


def pattern_arm_mapping() -> tuple[dict[str, object], ...]:
    """Each named pattern, whether an arm class serves it, and whether a rate exists."""
    return tuple(
        {
            "pattern": p.name,
            "associated_subtype": p.associated_subtype,
            "extravascular": p.extravascular,
            "focal": p.focal,
            "csf_surface_accessible": p.csf_surface_accessible,
            "is_the_residue": p.is_the_residue,
            "serving_arm_class": p.serving_arm_class,
            "a_rate_exists": p.a_rate_exists,
        }
        for p in NAMED_PATTERNS
    )


def enumeration_gap() -> dict[str, object]:
    """Finding 1, and whether it still holds: is the L6 partition short against the taxonomy?

    The missing item is **derived** from the partition rather than restated, so that adding
    the compartment closes this finding automatically and no stale literal can survive the
    edit. Report 132 recorded that this gap blocked L6 closure independently of any arm;
    report 133 closed it by adding the compartment with its own canine evidence.
    """
    platform = tuple(sc.name for sc in L6_SUBCOMPARTMENTS)
    nerve_is_enumerated = any("nerve" in name.lower() for name in platform)
    missing = () if nerve_is_enumerated else ("peripheral nerve (neurolymphomatosis)",)
    return {
        "platform_subcompartments": platform,
        "n_platform": len(platform),
        "n_taxonomy_patterns": PATTERNS_IDENTIFIED,
        "missing_from_platform": missing,
        "gap_is_closed": nerve_is_enumerated,
        "missing_subtype_share_of_cohort": SISO_T_CELL_DOGS / SISO_COHORT_DOGS,
        "the_barrier": "blood-nerve barrier",
        "reading": THE_PLATFORM_ENUMERATION_IS_SHORT,
        "action_taken": (
            "closed by report 133, which added the compartment to report 124's partition with "
            "four independent canine reports plus the taxonomy's own cohort, and corrected "
            "binding_subcompartment() so that a barrier-limited compartment with no "
            "characteristic depth cannot be outranked by a merely deep one"
        )
        if nerve_is_enumerated
        else (
            "recorded, not patched. Editing report 124's load-bearing partition belongs in "
            "its own report with its own canine evidence, not as a side effect of this one"
        ),
        "closing_the_gap_did_not_close_the_route": (
            "enumerating a compartment is not serving it. The compartment is now counted, is "
            "reached by neither the intraventricular nor the systemic route, and is therefore "
            "the binding sub-compartment under report 120's rule. L6 is worse-characterised "
            "and no better served than before."
        ),
    }


def unserved_patterns() -> tuple[NeuroanatomicalPattern, ...]:
    """Finding 2: the named patterns that no arm class serves.

    Two of the four named patterns qualify, and they fail for different reasons. The
    perivascular compartment is inside the platform's L6 universe and unserved; peripheral nerve
    involvement is not in that universe at all.
    """
    return tuple(p for p in NAMED_PATTERNS if p.is_the_residue)


def the_unserved_pattern() -> NeuroanatomicalPattern:
    """The residue report 126 predicted: the one inside the platform's own L6 universe."""
    inside = [p for p in unserved_patterns() if p.name == "perivascular"]
    if len(inside) != 1:
        raise AssertionError("expected exactly one perivascular residue among the named patterns")
    return inside[0]


def glymphatic_candidate() -> dict[str, object]:
    """Finding 3: the one mechanism that could serve the residue, canine, with no rate."""
    return {
        "mechanism": (
            "convective glymphatic influx along the pial-glial basement membranes of arteries"
        ),
        "source": "PMID 29021222 (Dobson et al., Clin Sci (Lond) 131(22):2745-2752, 2017)",
        "species": "dog",
        "in_vivo_animals": GLYMPHATIC_CANINE_INVIVO_ANIMALS,
        "post_mortem_animals": GLYMPHATIC_CANINE_EM_ANIMALS,
        "transport_is_convective_not_diffusive": True,
        "breaks_report_124_model_for_this_compartment": True,
        "coextensive_with_the_target": True,
        "authors_own_framing": (
            "highly significant for the intrathecal drug delivery into the brain"
        ),
        "regional_heterogeneity": (
            "most efficient in the midbrain, where the pial-glial basement membrane is thickest; "
            "other regions are worse, and the perivascular DLBCL pattern is not "
            "midbrain-restricted"
        ),
        "a_rate_exists": False,
        "what_is_missing": (
            "a flux, a penetration depth in millimetres, a concentration at depth, and any "
            "canine lymphoma experiment in which an intrathecal agent cleared a perivascular "
            "deposit. Nothing here converts into a per-day kill"
        ),
        "first_question_to_settle": (
            "size selectivity. Perivascular basement-membrane influx is characterised for "
            "solutes and tracers; whether a 150 kDa antibody, a liposome or a cell traverses the "
            "same path is not established in any species"
        ),
        "reading": THE_GLYMPHATIC_ROUTE_IS_COEXTENSIVE_WITH_THE_TARGET,
    }


def decide_perivascular_residue() -> dict[str, object]:
    """The decision: OPEN with a named mechanism and no number."""
    residue = the_unserved_pattern()
    return {
        "route": "L6",
        "object": f"{residue.name} infiltration ({residue.associated_subtype})",
        "status": "OPEN",
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "why_no_priced_arm_serves_it": (
            "extravascular, so plasma does not reach it at full concentration; non-focal, so a "
            "catheter cannot cover it. Report 126 predicted this intersection would be what was "
            "left, and the named taxonomy confirms it exists and is characteristic of DLBCL"
        ),
        "candidate_mechanism": glymphatic_candidate()["mechanism"],
        "candidate_is_canine_and_measured_to_exist": True,
        "candidate_has_a_rate": False,
        "this_open_is_a_different_kind": (
            "reports 111-126 refused arms whose numbers were short. This one names a mechanism "
            "with no number at all. The distinction matters for what to do next: the previous "
            "fifteen needed better arms, this one needs a measurement"
        ),
        "what_would_close_it": (
            "a canine perivascular influx rate for an agent of therapeutic size -- flux or "
            "penetration depth, not basement-membrane thickness -- and then a clearance of a "
            "perivascular deposit with censored survival. Size selectivity is the first step"
        ),
        "and_what_would_not": (
            "another catheter geometry or another systemic agent. Report 126's ceiling already "
            "refuses the first class, and the compartment is behind the blood-brain barrier for "
            "the second"
        ),
        "enumeration_caveat": (
            f"{PATTERNS_UNNAMED_IN_ABSTRACT} of {PATTERNS_IDENTIFIED} patterns in the taxonomy "
            "are counted but not named in the retrievable abstract; if either is also "
            "extravascular and non-focal the residue is larger"
        ),
    }


def taxonomy_claim() -> Claim:
    """The gradeable claim: the residue is named, and the platform's partition was short."""
    residue = the_unserved_pattern()
    return Claim(
        name="the_l6_residue_is_the_perivascular_compartment_and_the_platform_partition_was_short",
        statement=(
            "Against a named external taxonomy of canine nervous-system lymphoma (PMID 27511313: "
            f"{SISO_COHORT_DOGS} dogs, WHO-based classification, {SISO_SUBTYPES} subtypes, "
            f"{PATTERNS_IDENTIFIED} neuroanatomical patterns), the extravascular non-focal "
            "residue report 126 predicted exists and is the **perivascular** pattern, "
            f"characteristic of {residue.associated_subtype} -- the platform's index subtype. No "
            "priced arm class serves it: a catheter cannot cover a non-focal target and plasma "
            "cannot reach an extravascular one. The taxonomy also shows the platform's own L6 "
            "partition is short, omitting peripheral nerve involvement, which is a frequent "
            f"feature of PTCL ({SISO_T_CELL_DOGS} of {SISO_COHORT_DOGS} dogs). Exactly one "
            "candidate mechanism exists for the residue -- convective glymphatic influx along "
            "pial-glial arterial basement membranes, measured to exist in the dog (PMID "
            "29021222) -- and it has no rate."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 27511313 (Siso et al., Vet Pathol 54(1), 2017: 37 dogs, necropsy, "
                "WHO-based canine lymphoma classification, 12 subtypes, 6 neuroanatomical "
                "patterns of which the abstract names meningeal, perivascular, periventricular "
                "and peripheral nerve; CSF counts >64 cells/uL correlate with marked meningeal "
                "and periventricular infiltration); PMID 30286705 (canine cerebral intravascular "
                "lymphoma, 10 dogs, defined by absence of a primary extravascular mass); PMID "
                "29021222 (canine perivascular convective CSF influx along pial-glial arterial "
                "basement membranes, in vivo MRI/PET n=1 and EM n=1, most efficient in the "
                "midbrain)"
            ),
            note=(
                "the taxonomy is external and named, but two of its six patterns are counted "
                "without being named in the retrievable abstract, so completeness is claimed "
                "only over the four named; if either unnamed pattern is extravascular and "
                "non-focal the residue is LARGER. The cohort is necropsy-selected and 36/37 "
                "secondary, so it describes the anatomy of neural involvement and not its "
                "incidence in living treated dogs. The glymphatic measurement is n=1 in vivo in "
                "a normal dog and its own finding is regional heterogeneity. Size selectivity "
                "for a therapeutic-sized agent is unestablished in any species"
            ),
            transfer_direction="human WHO classification -> canine subtype scheme",
            scope="population",
        ),
        load_bearing=False,
        tags=("L6", "sanctuary", "taxonomy", "perivascular", "enumeration-gap", "glymphatic"),
    )


def the_perivascular_residue_does_not_close_l6() -> str:
    """One paragraph: the residue has a name, the partition was short, the mechanism has no rate."""
    residue = the_unserved_pattern()
    return (
        "Report 126 proved that no spatially bounded delivery arm can close L6 and predicted "
        "that the only object left would be extravascular and non-focal. Asked against a named "
        f"external taxonomy -- {SISO_COHORT_DOGS} dogs, WHO-based, "
        f"{PATTERNS_IDENTIFIED} neuroanatomical patterns (PMID 27511313) -- that object exists "
        f"and it is the **{residue.name}** compartment, characteristic of "
        f"{residue.associated_subtype}, the platform's index subtype. The same taxonomy shows "
        "the platform's L6 partition was short: peripheral nerve involvement, a frequent feature "
        "of PTCL in 43% of the cohort, appears nowhere in canine_onc. And there is exactly one "
        "candidate mechanism for the residue -- convective glymphatic influx along pial-glial "
        "arterial basement membranes, which is coextensive with the perivascular space rather "
        "than reaching toward it, and which is measured to exist in the dog. It has no rate. L6 "
        "stays PARTIAL, and for the first time the obstacle is a missing measurement rather than "
        "a measured shortfall."
    )
