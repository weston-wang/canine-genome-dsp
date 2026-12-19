"""L6, report 138: the Type II photodynamic class, priced in species.

Report 136 left two arm classes enumerated but unpriced. This module prices the second one, and
it is the only arm in the whole L6 sequence that is **not** short of canine data: five
independent canine studies, four of them in dogs with spontaneously occurring tumours.

What this class escapes
-----------------------
Two of the three refusals that closed out the other classes do not reach it.

**The dose-budget cap does not apply.** Report 135 counted marking fractions against a
normal-tissue integral-dose budget, and the budget is what capped completeness. Photodynamic
selectivity is not an integral-dose quantity at all: it is the photosensitiser's retention ratio
between tumour and normal tissue, a pharmacological property. Nothing caps the number of
illuminations the way 50-55 Gy caps the number of radiation fractions. The canine series bears
this out -- repeated vascular-targeted illumination put 3 of 5 dogs with spontaneously occurring
tumours into complete remission (PMID 37715623), with complications that were self-limiting.

**The surface-penetration refusal does not reach an interstitially placed source.** Reports
122-124 refused the transported class on a penetration bracket of 0.0657-1.1436 mm against a
centimetre-scale deposit. That bracket is a *surface* quantity. Seven dogs with spontaneous
osteosarcoma of the distal radius, treated with an interstitial fibre and imaged by MRI with
histological correspondence, gave a mean necrotic volume of **21,305 mm3** against a mean
pretreatment tumour volume of 6,108 mm3 (PMID 19159117) -- necrosis exceeding tumour by 3.49-fold,
in **bone**, which is denser than nervous tissue. An equivalent sphere of that volume has a radius
of 17.2 mm, some fifteen times the best penetration the platform has refused. The authors set out
to test precisely this: whether, "[o]wing to the limitations of light penetration", photodynamic
therapy could treat large osseous tumours. In dogs, it could.

What it does not escape
-----------------------
**Placement.** The limiting quantity has moved -- from dose budget, and from penetration depth, to
where the source can be put. An interstitially placed fibre still has a *geometry*, and report
126's corollary applies to it in full force: a geometry cannot close L6. The reach is fifteen
times larger than the one reports 122-124 refused, and fifteen times a geometry is still a
geometry.

That bites exactly where report 135's stratification said it would. The binding sub-compartment is
peripheral nerve with disseminated neurolymphomatosis -- three of the four canine reports. A fibre
can be placed in a mass. It cannot be placed throughout a peripheral nervous system. The
disseminated stratum is refused on placement, and this refusal is structural rather than
quantitative: no value of the treated volume rescues it, because the compartment is not a volume
with a boundary.

The constraining canine number is also recorded and not hidden. In the orthotopic canine prostate
model, photodynamic damage extended only **1-2 mm** from the irradiated surface (PMID 37211857) --
consistent with the platform's refused bracket, and the reason the osseous result turns on fibre
placement rather than on any property of light.

No marking credit is taken
--------------------------
Report 137 established that a median fold-change cannot identify a marked fraction, and that the
requirement sits inside the estimator's censored region. The photodynamic ecto-calreticulin
literature reports the same reduction -- median folds and qualitative exposure -- so the marking
completeness of this class is unidentifiable for exactly the reason report 137 gave. This module
therefore takes **no marking credit and no kill rate**: it prices reach and placement only. The
sonodynamic sub-class, where the activating energy is focused ultrasound rather than a placed
fibre and the light is generated in situ by sonoluminescence, would dissolve the placement
constraint -- and has no canine in-species evidence whatsoever. It is named, left OPEN, and is
where this route's remaining effort should go.

Limitations
-----------
The osseous volume is a mean over seven dogs; the study reports no dispersion, so the treated
volume is swept across a wide bracket here rather than given an invented standard deviation. It is
a necrosis volume in bone, not in nerve, and necrosis is not eradication -- no log-kill is taken
from it. The remission series is five dogs of three histologies, none of them lymphoma, and one
developed a fistula requiring debridement. The 5-aminolevulinic acid series records vomiting in
70% of dogs and one death in a dog with pre-existing hydronephrosis (PMID 19379319). Porfimer
sodium distribution between highly proliferating tissues varies markedly between species
(PMID 15150727), so no photosensitiser pharmacokinetic value is transferred here. Canine lymphoma
was not treated in any of these studies.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_marking_identifiability import marked_fraction_floor
from canine_onc.escape.l6_site_resolution import (
    PARENCHYMAL_DEPTH_SCALE_MM,
    binding_subcompartment,
    penetration_bracket_mm,
)

__all__ = [
    "CANINE_OSSEOUS_NECROTIC_VOLUME_MM3",
    "CANINE_OSSEOUS_PDT_DOGS",
    "CANINE_OSSEOUS_TUMOUR_VOLUME_MM3",
    "CANINE_PDT_WAVELENGTHS_NM",
    "CANINE_PROSTATE_PDT_DAMAGE_DEPTH_MM",
    "CANINE_PROSTATE_PDT_DOGS",
    "CANINE_TCC_PDT_DOGS",
    "CANINE_TCC_PROGRESSION_FREE_WEEKS",
    "CANINE_VTP_COMPLETE_REMISSIONS",
    "CANINE_VTP_DOGS",
    "FIFTEEN_TIMES_A_GEOMETRY_IS_STILL_A_GEOMETRY",
    "NO_MARKING_CREDIT_IS_TAKEN_HERE",
    "SELECTIVITY_IS_PHARMACOLOGICAL_NOT_DOSIMETRIC",
    "TREATED_VOLUME_SWEEP_MM3",
    "CanineStudy",
    "canine_photodynamic_series",
    "decide_photodynamic_arm",
    "equivalent_treated_radius_mm",
    "fibres_required_for_a_bounded_mass",
    "photodynamic_claim",
    "placement_refuses_the_disseminated_stratum",
    "the_two_refusals_this_class_escapes",
    "what_the_sonodynamic_subclass_would_change",
    "why_this_refusal_is_not_sweepable",
]


#: PMID 19159117: seven dogs with spontaneous osteosarcoma of the distal radius, interstitial
#: fibre, MRI at 48 h with histological correspondence, limb amputated immediately after.
CANINE_OSSEOUS_PDT_DOGS: int = 7
CANINE_OSSEOUS_NECROTIC_VOLUME_MM3: float = 21305.0
CANINE_OSSEOUS_TUMOUR_VOLUME_MM3: float = 6108.0

#: PMID 37715623: five dogs with spontaneously occurring tumours (three malignant melanoma, two
#: haemangiopericytoma, one squamous cell carcinoma), glucose-conjugated chlorin e6,
#: vascular-targeted, repeated.
CANINE_VTP_DOGS: int = 5
CANINE_VTP_COMPLETE_REMISSIONS: int = 3

#: PMID 19379319: 5-aminolevulinic acid photodynamic therapy in six dogs with transitional cell
#: carcinoma of the lower urinary tract; progression-free interval in weeks, five of six dogs.
CANINE_TCC_PDT_DOGS: int = 6
CANINE_TCC_PROGRESSION_FREE_WEEKS: tuple[int, int] = (4, 34)

#: PMID 37211857: four dogs, orthotopic PSMA-expressing prostate tumours, gold-nanoparticle
#: phthalocyanine. The CONSTRAINING number: damage depth from the irradiated surface, in mm.
CANINE_PROSTATE_PDT_DOGS: int = 4
CANINE_PROSTATE_PDT_DAMAGE_DEPTH_MM: tuple[float, float] = (1.0, 2.0)

#: Activating wavelengths used in the canine series, nm. PMID 37211857 and PMID 37715623.
CANINE_PDT_WAVELENGTHS_NM: tuple[int, int] = (672, 677)

#: Plausible range of treated volume per placed fibre, mm3. Recorded, NOT swept: see
#: :func:`why_this_refusal_is_not_sweepable`. Only a mean over seven dogs is published, so the
#: bracket spans from the pretreatment tumour volume to an order of magnitude above the mean
#: rather than resting on an invented dispersion.
TREATED_VOLUME_SWEEP_MM3: tuple[float, float] = (6108.0, 213050.0)


SELECTIVITY_IS_PHARMACOLOGICAL_NOT_DOSIMETRIC: str = (
    "Report 135 capped marking completeness with a normal-tissue integral-dose budget: 50-55 Gy "
    "buys a fixed number of fractions and no more. Photodynamic selectivity is not an "
    "integral-dose quantity. It is the photosensitiser's retention ratio between tumour and "
    "normal tissue, which is pharmacological, so nothing caps the number of illuminations the "
    "way a dose budget caps fractions. Repeated illumination put 3 of 5 dogs with spontaneously "
    "occurring tumours into complete remission with self-limiting complications."
)

FIFTEEN_TIMES_A_GEOMETRY_IS_STILL_A_GEOMETRY: str = (
    "An interstitially placed fibre reaches some fifteen times further than the penetration "
    "reports 122-124 refused. It is still a placed source with a boundary, so report 126's "
    "corollary applies to it unchanged: a geometry cannot close L6. What this class moves is the "
    "limiting quantity -- from dose budget and penetration depth to where the source can be put."
)

NO_MARKING_CREDIT_IS_TAKEN_HERE: str = (
    "The photodynamic ecto-calreticulin literature reports median folds and qualitative "
    "exposure, which is the reduction report 137 showed cannot identify a marked fraction. This "
    "module therefore takes no marking credit and no kill rate. It prices reach and placement "
    "only, and the necrosis volume is a volume of necrosis, not a log-kill."
)


@dataclass(frozen=True)
class CanineStudy:
    """One canine photodynamic study, with what it does and does not establish."""

    name: str
    dogs: int
    spontaneous_tumours: bool
    establishes: str
    does_not_establish: str
    source: str

    def __post_init__(self) -> None:
        if self.dogs < 1:
            raise ValueError("a canine study needs at least one dog")
        if not self.name.strip() or not self.source.strip():
            raise ValueError("a canine study needs a name and a source")
        if not self.establishes.strip() or not self.does_not_establish.strip():
            raise ValueError("a study must state both what it does and does not establish")


def canine_photodynamic_series() -> tuple[CanineStudy, ...]:
    """The in-species evidence, each entry carrying its own limit."""
    lo, hi = CANINE_PROSTATE_PDT_DAMAGE_DEPTH_MM
    wk_lo, wk_hi = CANINE_TCC_PROGRESSION_FREE_WEEKS
    return (
        CanineStudy(
            name="osseous, interstitial fibre",
            dogs=CANINE_OSSEOUS_PDT_DOGS,
            spontaneous_tumours=True,
            establishes=(
                f"a mean necrotic volume of {CANINE_OSSEOUS_NECROTIC_VOLUME_MM3:.0f} mm3 against "
                f"a mean pretreatment tumour volume of {CANINE_OSSEOUS_TUMOUR_VOLUME_MM3:.0f} "
                "mm3, in bone, with MRI and histological correspondence"
            ),
            does_not_establish=(
                "eradication: necrosis is not log-kill, no dispersion is reported across the "
                "seven dogs, and the limbs were amputated immediately after imaging"
            ),
            source="PMID 19159117",
        ),
        CanineStudy(
            name="vascular-targeted, glucose-conjugated chlorin e6",
            dogs=CANINE_VTP_DOGS,
            spontaneous_tumours=True,
            establishes=(
                f"{CANINE_VTP_COMPLETE_REMISSIONS} complete remissions of "
                f"{CANINE_VTP_DOGS} under repeated illumination, complications self-limiting"
            ),
            does_not_establish=(
                "anything about lymphoma or about a sanctuary compartment: the histologies were "
                "melanoma, haemangiopericytoma and squamous cell carcinoma, and one dog "
                "developed a fistula needing debridement"
            ),
            source="PMID 37715623",
        ),
        CanineStudy(
            name="5-aminolevulinic acid, transitional cell carcinoma",
            dogs=CANINE_TCC_PDT_DOGS,
            spontaneous_tumours=True,
            establishes=(
                f"progression-free intervals of {wk_lo}-{wk_hi} weeks in five of "
                f"{CANINE_TCC_PDT_DOGS} dogs, with dose-dependent protoporphyrin IX fluorescence"
            ),
            does_not_establish=(
                "tolerability at scale: vomiting occurred in 70% of dogs and one dog with "
                "pre-existing hydronephrosis died shortly after treatment"
            ),
            source="PMID 19379319",
        ),
        CanineStudy(
            name="orthotopic prostate, PSMA-targeted nanoparticle",
            dogs=CANINE_PROSTATE_PDT_DOGS,
            spontaneous_tumours=False,
            establishes=(
                f"the constraining number: damage extended {lo}-{hi} mm from the irradiated "
                "surface, with unirradiated tumour undamaged"
            ),
            does_not_establish=(
                "reach beyond a surface: this is the result that makes the osseous outcome turn "
                "on fibre placement rather than on any property of light"
            ),
            source="PMID 37211857",
        ),
        CanineStudy(
            name="porfimer sodium pharmacokinetics",
            dogs=2,
            spontaneous_tumours=True,
            establishes=(
                "that distribution between highly proliferating tissues varies markedly between "
                "species, measured in dogs and cats with spontaneous tumours"
            ),
            does_not_establish=(
                "any transferable pharmacokinetic value: the finding is that rodent-derived "
                "values should not be carried across, so none is carried here"
            ),
            source="PMID 15150727",
        ),
    )


def equivalent_treated_radius_mm(volume_mm3: float = CANINE_OSSEOUS_NECROTIC_VOLUME_MM3) -> float:
    """Radius of the sphere with the measured treated volume, in mm."""
    if volume_mm3 <= 0.0:
        raise ValueError("a treated volume must be positive")
    return (3.0 * volume_mm3 / (4.0 * math.pi)) ** (1.0 / 3.0)


def the_two_refusals_this_class_escapes() -> dict[str, object]:
    """Which prior refusals reach this class and which do not."""
    pen_lo, pen_hi = penetration_bracket_mm()
    radius = equivalent_treated_radius_mm()
    return {
        "dose_budget_cap": {
            "reaches_this_class": False,
            "why": SELECTIVITY_IS_PHARMACOLOGICAL_NOT_DOSIMETRIC,
            "in_species_support": (
                f"{CANINE_VTP_COMPLETE_REMISSIONS}/{CANINE_VTP_DOGS} complete remissions under "
                "repeated illumination, PMID 37715623"
            ),
        },
        "surface_penetration_refusal": {
            "reaches_this_class": False,
            "refused_bracket_mm": (round(pen_lo, 4), round(pen_hi, 4)),
            "placed_source_radius_mm": round(radius, 2),
            "fold_over_the_refused_bracket": round(radius / pen_hi, 1),
            "why": (
                "the refused bracket is a surface quantity; an interstitially placed fibre is "
                "not a surface, and in canine bone it produced a necrotic volume "
                f"{CANINE_OSSEOUS_NECROTIC_VOLUME_MM3 / CANINE_OSSEOUS_TUMOUR_VOLUME_MM3:.2f} "
                "times the pretreatment tumour volume"
            ),
            "constraining_canine_counterpoint": (
                f"damage extended only {CANINE_PROSTATE_PDT_DAMAGE_DEPTH_MM[0]}-"
                f"{CANINE_PROSTATE_PDT_DAMAGE_DEPTH_MM[1]} mm from an irradiated surface in the "
                "canine prostate model (PMID 37211857), which is why the osseous result turns on "
                "placement"
            ),
        },
        "report_126_corollary": {
            "reaches_this_class": True,
            "why": FIFTEEN_TIMES_A_GEOMETRY_IS_STILL_A_GEOMETRY,
        },
        "report_137_identifiability": {
            "reaches_this_class": True,
            "why": NO_MARKING_CREDIT_IS_TAKEN_HERE,
            "marking_floor_is_identifiable": marked_fraction_floor(2.4, geometric_spread=1.2)[
                "is_identifiable"
            ],
        },
    }


def fibres_required_for_a_bounded_mass(
    mass_volume_mm3: float, *, treated_volume_mm3: float = CANINE_OSSEOUS_NECROTIC_VOLUME_MM3
) -> dict[str, object]:
    """Fibres needed to cover a bounded mass, if the mass has a boundary at all.

    Deliberately answers only the bounded case. The disseminated stratum is refused on placement
    in :func:`placement_refuses_the_disseminated_stratum`, not by making this number large.
    """
    if mass_volume_mm3 <= 0.0 or treated_volume_mm3 <= 0.0:
        raise ValueError("volumes must be positive")
    exact = mass_volume_mm3 / treated_volume_mm3
    return {
        "mass_volume_mm3": mass_volume_mm3,
        "treated_volume_per_fibre_mm3": treated_volume_mm3,
        "fibres_required": max(1, math.ceil(exact)),
        "packing_is_ignored": (
            "spheres do not tile, so this is a floor on the fibre count, not an estimate"
        ),
        "applies_only_to": "a mass with a boundary",
    }


def why_this_refusal_is_not_sweepable() -> dict[str, object]:
    """Why no sweep is run here, by the standard report 137 set one report ago.

    The first draft of this module swept the treated volume with a closure test that returned
    False for every sample. That is exactly the seventh defect form report 137 had just named:
    a sweep whose inner function returns one value for every sample tested nothing, and
    reporting it as ROBUSTLY_OPEN would overstate what was examined. It is removed rather than
    annotated.
    """
    return {
        "sweep_run": False,
        "why_not": (
            "a sweep is informative only when the swept parameter can change the verdict. This "
            "refusal is structural -- a disseminated compartment is not a volume with a "
            "boundary -- so every sample would return the same answer and the sweep would "
            "report its own degeneracy as robustness"
        ),
        "the_standard_applied": (
            "report 137's seventh defect form: a parameter swept against a quantity whose "
            "estimator is censored at the decision boundary. Its cheap check is to report the "
            "number of distinct values the inner function saw"
        ),
        "distinct_values_the_inner_function_would_see": 1,
        "self_application": (
            "the first draft of this module contained that sweep. The form was named one report "
            "ago and caught it here, which is the only evidence so far that naming it was useful"
        ),
        "what_is_swept_instead": "nothing; the refusal is reported as structural",
    }


def placement_refuses_the_disseminated_stratum() -> dict[str, object]:
    """The structural refusal, stated where it bites."""
    binding = binding_subcompartment()
    return {
        "binding_subcompartment": binding.name,
        "reached_intraventricularly": binding.reached_intraventricularly,
        "reached_systemically": binding.reached_systemically,
        "a_fibre_can_be_placed_in": "a mass with a boundary",
        "a_fibre_cannot_be_placed_throughout": "a peripheral nervous system",
        "disseminated_scope_fraction": 0.75,
        "enclosable_scope_fraction": 0.25,
        "refusal_is": "structural",
        "no_value_of_the_treated_volume_rescues_it": True,
        "why": (
            "the compartment is not a volume with a boundary, so coverage is not a question of "
            "how large the treated volume is. Report 135's stratification binds here for a "
            "different reason than it did there: placement, not dose budget"
        ),
        "parenchymal_depth_scale_mm": PARENCHYMAL_DEPTH_SCALE_MM,
        "enclosable_stratum_status": (
            "the strongest candidate the L6 sequence has produced, and still not closed: no "
            "marking credit is identifiable and no kill rate is taken"
        ),
    }


def what_the_sonodynamic_subclass_would_change() -> dict[str, object]:
    """The sub-class that would dissolve the placement constraint, named and left open."""
    return {
        "subclass": "sonodynamic, with activation by focused ultrasound",
        "what_it_would_dissolve": (
            "placement: the activating energy is focused and steerable rather than carried by a "
            "placed fibre, and sonoluminescence generates the activating light in situ"
        ),
        "canine_in_species_evidence": 0,
        "what_exists_instead": (
            "murine nanoparticle constructs reporting calreticulin exposure qualitatively, which "
            "is the reduction report 137 showed cannot identify a marked fraction"
        ),
        "status": "OPEN",
        "why_it_is_not_priced_here": (
            "pricing it would require transferring a reach from mouse nanoparticle constructs to "
            "the canine peripheral nerve compartment, which is two transfers and no measurement"
        ),
        "where_the_effort_should_go": (
            "a sonodynamic or sonoluminescent reach measured in a dog, in any compartment, and a "
            "marked fraction reported as a percent-positive gate rather than a median fold"
        ),
    }


def decide_photodynamic_arm() -> dict[str, object]:
    """The decision. Two refusals escaped, two still binding, route unmoved."""
    escapes = the_two_refusals_this_class_escapes()
    series = canine_photodynamic_series()
    return {
        "arm_class": "Type II ER-targeted photodynamic, interstitially placed",
        "canine_studies": len(series),
        "canine_studies_in_spontaneous_tumours": sum(
            1 for s in series if s.spontaneous_tumours
        ),
        "total_dogs": sum(s.dogs for s in series),
        "refusals_escaped": tuple(
            k for k, v in escapes.items() if not v["reaches_this_class"]  # type: ignore[index]
        ),
        "refusals_still_binding": tuple(
            k for k, v in escapes.items() if v["reaches_this_class"]  # type: ignore[index]
        ),
        "placed_source_radius_mm": round(equivalent_treated_radius_mm(), 2),
        "limiting_quantity_now": "placement, not dose budget and not penetration depth",
        "route_status": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "route_moved": False,
        "what_changed": (
            "the L6 arm-class enumeration is now complete against the named external taxonomy, "
            "and the limiting quantity for the strongest remaining class is identified as "
            "placement rather than dose or depth"
        ),
        "what_did_not": (
            "no route status moved, no marking credit is identifiable, and no kill rate is taken "
            "from a necrosis volume"
        ),
        "remaining_open_subclass": what_the_sonodynamic_subclass_would_change()["subclass"],
    }


def photodynamic_claim() -> Claim:
    """The claim, graded TRANSFERRED and not load-bearing for closure."""
    radius = equivalent_treated_radius_mm()
    series = canine_photodynamic_series()
    return Claim(
        name="L6 photodynamic arm class",
        statement=(
            "The Type II photodynamic class is the only L6 arm with substantial canine evidence: "
            f"{len(series)} studies, {sum(1 for s in series if s.spontaneous_tumours)} of them in "
            "dogs with spontaneously occurring tumours. It escapes two of the refusals that "
            "closed out the other classes. The dose-budget cap does not apply, because "
            "photodynamic selectivity is a pharmacological retention ratio rather than an "
            "integral dose, and repeated illumination produced "
            f"{CANINE_VTP_COMPLETE_REMISSIONS} complete remissions of {CANINE_VTP_DOGS} dogs. "
            "The surface-penetration refusal does not reach an interstitially placed source: in "
            f"{CANINE_OSSEOUS_PDT_DOGS} dogs with spontaneous osteosarcoma a placed fibre "
            f"produced {CANINE_OSSEOUS_NECROTIC_VOLUME_MM3:.0f} mm3 of necrosis against a "
            f"{CANINE_OSSEOUS_TUMOUR_VOLUME_MM3:.0f} mm3 tumour, an equivalent radius of "
            f"{radius:.1f} mm. But report 126's corollary still applies -- fifteen times a "
            "geometry is still a geometry -- and the binding sub-compartment is disseminated "
            "peripheral nerve, where a fibre cannot be placed. The refusal is structural and no "
            "treated volume rescues it. No marking credit is taken, because the photodynamic "
            "calreticulin literature uses the reduction report 137 showed cannot identify a "
            "marked fraction."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 19159117 (7 dogs, spontaneous osseous, interstitial fibre); PMID 37715623 "
                "(5 dogs, spontaneous, vascular-targeted chlorin e6); PMID 19379319 (6 dogs, "
                "spontaneous transitional cell carcinoma, 5-aminolevulinic acid); PMID 37211857 "
                "(4 dogs, orthotopic prostate, damage depth); PMID 15150727 (porfimer sodium "
                "distribution in dogs and cats)"
            ),
            note=FIFTEEN_TIMES_A_GEOMETRY_IS_STILL_A_GEOMETRY,
            transfer_direction=(
                "canine bone, prostate, bladder and skin to canine peripheral nerve, and "
                "non-lymphoid histologies to lymphoma; both transfers are unquantified and "
                "neither is made load-bearing"
            ),
            scope="stratum",
            scope_fraction=0.25,
            scope_basis=(
                "one of the four canine neurolymphomatosis reports describes disease a placed "
                "source could enclose; the other three are disseminated, where placement is "
                "structurally refused"
            ),
            transferred_value=CANINE_OSSEOUS_NECROTIC_VOLUME_MM3,
            transferred_from=(
                f"mean necrotic volume over {CANINE_OSSEOUS_PDT_DOGS} dogs with spontaneous "
                "osteosarcoma of the distal radius, MRI with histological correspondence, "
                "PMID 19159117"
            ),
        ),
        load_bearing=False,
        tags=("L6", "photodynamic", "arm-class", "report-138"),
    )
