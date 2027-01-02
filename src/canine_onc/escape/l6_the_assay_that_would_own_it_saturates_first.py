"""L6: the experiment that would own the extraction fraction saturates below the requirement.

``l6_perfusion_owned_arrival`` (report 224) reduced L6's from-blood cellular cell to **one**
composite, ``E_extraction * tau_eff / N_target``, and named the two things it does not own:

    "the extraction fraction and the residence time remain unowned, and an attainable
    requirement is not an attained one"

``E_extraction`` is "the fraction of one pass that adheres and transmigrates". Report 224 recorded
it as *unmeasured in nerve in any species* and -- correctly, after reports 129 and 137 were
retracted for supplying unowned numbers -- refused to sweep it between invented bounds. Report 199
onwards recorded the one candidate datum, PMID 22552879's **> 3-fold** rise in mononuclear traffic
at a cytokine-activated human blood-nerve barrier, as unusable because it is "a fold on a baseline
the paper does not state as a fraction". That reading of the paper is right. This module shows the
paper states something else that is sufficient, and then shows what it implies.

What the paper states that the package had not read
----------------------------------------------------
PMID 22552879's methods state **every parameter of the flow assay's geometry**:

* mononuclear leukocytes infused at **500,000 cells/mL**;
* through a GlycoTech parallel-plate chamber with a silicone gasket **5.0 mm wide x 0.25 mm
  thick**;
* at **4.5 mL/hour**, giving "a constant linear flow velocity of **1 mm/s**, an estimated flow
  rate in capillaries";
* for **30 minutes**;
* with trafficking events counted on a frame of view of **650 um x 870 um**, in **three
  non-adjacent fields**, averaged.

Those five numbers are not independent, and they agree exactly: 1 mm/s through a 5.0 x 0.25 mm
cross-section is 1.25 mm^3/s = 1.25 uL/s = **4.5 mL/hour**, the stated pump rate, to machine
precision. :func:`the_assay_parameters_are_consistent` performs that check. An assay whose stated
velocity, cross-section and pump rate cohere is one whose geometry can be used quantitatively.

The conversion the package lacked
----------------------------------
A count of adherent/migrated cells per high-power field becomes a per-pass extraction fraction as
soon as the denominator is known, and the geometry supplies it. Over 30 minutes the chamber
delivers 500,000/mL x 2.25 mL = **1.125 x 10^6** cells. Every cell traverses the channel's whole
length, so the cells that pass over one field are those in the lateral strip of the field's width:
1.125 x 10^6 x (870 um / 5.0 mm) = **195,750** cells. The per-pass extraction over one field's
650 um of path is therefore the counted cells divided by 195,750. That is
:func:`cells_delivered_over_one_field`, and it needs no parameter the paper does not state.

The absolute counts are in Figure 14D and are not in the retrievable text, so this module does
**not** assert a value for ``E_extraction``. What it can do without them is bound it.

The bound, and why it binds
----------------------------
A field of 650 x 870 um holds 565,500 um^2 of endothelial surface. A monolayer of cells of
footprint ``a`` saturates it at ``565500 * 0.9069 / a`` cells, where 0.9069 is the densest packing of equal
circles in a plane. Report 224 uses the three-dimensional sphere bound (0.74048) for cells per
gram; a monolayer is a two-dimensional packing, so this module defines its own constant rather
than reusing a number that is right in the wrong dimension. **No adhesion assay can display an extraction
fraction whose cell count exceeds its own monolayer.** At the measured canine lymphoma cell
footprint that ceiling is 6,387 cells per field, so the largest per-pass extraction the assay as
run could express is **3.263%**. The published images and videos show countable, sparse,
focally-aggregating cells and the authors count three fields by eye, so the assay was not near
saturation and the true figure is below that ceiling.

The diameter was swept where it is measured
--------------------------------------------
Report 224 computes the target density from ``LYMPHOBLAST_DIAMETER_SWEEP_UM = (6.0, 20.0)``, and
density scales as ``d^-3``, so that sweep moves the required extraction **37-fold**. The diameter
is measured in dogs. PMID 25044888 (Papakonstantinou and O'Brien, *Cytometry B Clin Cytom* 86(6),
2014) imaged lymph-node lymphocytes from **6 lymphoma-free and 5 lymphomatous dogs** by high
content imaging and reports **cell area 80.3 um^2** (median 75.5, SD 8.7) in lymphoma against
**55.5 um^2** in controls, with nuclear areas of 40.2 and 33.4 um^2. As equivalent circular
diameters that is **10.11 um** for the lymphoma cell and **7.15 um** for its nucleus.

So the measured canine bracket is **7.15 to 10.11 um**, wholly inside the swept (6.0, 20.0) and
about seven times narrower. Both ends of the sweep are excluded by canine measurement: **6.0 um is
below the nucleus of any canine lymphocyte in that cohort**, and 20.0 um is twice the measured
lymphoma cell. The required per-pass extraction at the sphere-packing density ceiling falls from
**54.29%** at the swept adverse end to **11.34%** at the measured upper end -- a 4.79-fold
reduction obtained by reading a measurement instead of a sweep.

Where that leaves the route
----------------------------
The requirement at the measured diameter and the adverse density corner is **11.34%**. The assay's
ceiling at the same diameter is **3.263%**. The experiment that would own the quantity therefore
saturates **3.48-fold below** the value closure needs at that corner. The two bounds cross at a
target density of **28.76%** of the packing ceiling: above it the requirement is outside what the
assay can display, below it the assay could display it.

**So the deciding unknown moves.** It is no longer the extraction fraction, which a published
assay's own geometry bounds at about 3%; it is the **endoneurial target density**, which report 140
refused to estimate and which report 224 bounds only by sphere packing. That is a different
quantity, in a different paper, with a different experiment behind it.

**This closes nothing.** ``binding_stratum_served.met`` is computed from ``SubCompartment``'s
clearance booleans (report 225), not from any comparison of an engagement fraction against a
requirement, so no figure here can move it. L6 stays PARTIAL and the programme stays NOT DURABLE.
What changes is that one of report 224's two unowned inputs now has a derived upper bound from a
published experiment rather than no bound at all, and that the density -- not the fraction -- is
the thing to go and get.

Limitations
-----------
The flow assay is **human** primary endoneurial endothelium with **Guillain-Barre** patient
leukocytes, not canine and not lymphoma; it enters as a transfer, direction human -> dog, and only
as an upper bound, which is the direction that cannot manufacture a closure. Its cytokine
activation is a condition the disease does not supply (report 215). The morphometry is of
**seeded, adherent** lymphocytes, so the projected area is an upper bound on the equivalent sphere
and the diameter derived from it is generous -- which lowers the density and therefore the
requirement, so the cell-area figure is used as the *favourable* end and the nuclear area as the
adverse one. Neither paper measures nerve. The monolayer ceiling assumes cells do not stack, which
the published aggregation foci partly violate; that would raise the ceiling and is recorded rather
than modelled.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_effector_rate_factorisation import (
    BNB_ALPHA_M_BLOCKADE_REDUCTION,
    BNB_ICAM1_BLOCKADE_REDUCTION,
    BNB_TRAFFICKING_FOLD_ON_ACTIVATION,
)
from canine_onc.escape.l6_perfusion_owned_arrival import (
    LYMPHOBLAST_DIAMETER_SWEEP_UM,
    requirement_at_density,
)

__all__ = [
    "BNB_ASSAY_DURATION_MINUTES",
    "BNB_ASSAY_FIELDS_COUNTED",
    "BNB_ASSAY_FIELD_UM",
    "BNB_ASSAY_GASKET_THICKNESS_MM",
    "BNB_ASSAY_GASKET_WIDTH_MM",
    "BNB_ASSAY_INFUSED_CONCENTRATION_PER_ML",
    "BNB_ASSAY_LINEAR_VELOCITY_MM_PER_S",
    "BNB_ASSAY_PUMP_FLOW_ML_PER_HOUR",
    "CANINE_CONTROL_LYMPHOCYTE_AREA_UM2",
    "CANINE_CONTROL_NUCLEAR_AREA_UM2",
    "CANINE_LYMPHOMA_CELL_AREA_MEDIAN_UM2",
    "CANINE_LYMPHOMA_CELL_AREA_SD_UM2",
    "CANINE_LYMPHOMA_CELL_AREA_UM2",
    "CANINE_LYMPHOMA_NUCLEAR_AREA_UM2",
    "CANINE_MORPHOMETRY_COHORT",
    "HEXAGONAL_MONOLAYER_PACKING_FRACTION",
    "MEASURED_CANINE_TARGET_DIAMETER_BRACKET_UM",
    "THE_ASSAY_PARAMETERS_ARE_INTERNALLY_CONSISTENT",
    "THE_ASSAY_THAT_WOULD_OWN_IT_SATURATES_FIRST",
    "THE_DECIDING_UNKNOWN_MOVES_TO_THE_TARGET_DENSITY",
    "THE_PROJECTED_AREA_IS_AN_UPPER_BOUND_ON_THE_SPHERE",
    "THE_SWEEPS_ADVERSE_END_IS_UNPHYSICAL",
    "AssaySaturation",
    "assay_saturation_claim",
    "cells_delivered_over_one_field",
    "decide_assay_saturation",
    "equivalent_diameter_um",
    "maximum_expressible_extraction",
    "monolayer_ceiling_cells_per_field",
    "monte_carlo_the_measured_bracket",
    "required_extraction_at_measured_diameter",
    "sweep_the_density_fraction",
    "the_assay_parameters_are_consistent",
    "the_assay_saturates_before_the_requirement",
    "the_basal_bound_is_the_disease_relevant_one",
    "the_blockade_figures_are_owned_elsewhere",
    "the_crossover_density_fraction",
    "the_measured_canine_target_diameter",
    "the_sweeps_adverse_end_is_unphysical",
    "what_the_saturation_bound_does_not_establish",
]

# ---------------------------------------------------------------------------
# The assay geometry. Every value below is stated in PMID 22552879's methods.
# ---------------------------------------------------------------------------

#: Mononuclear leukocyte concentration infused into the flow chamber, cells/mL. **MEASURED**
#: (stated protocol parameter), PMID 22552879.
BNB_ASSAY_INFUSED_CONCENTRATION_PER_ML: float = 5.0e5

#: Infusion pump rate, mL/hour. **MEASURED** (stated protocol parameter), PMID 22552879.
BNB_ASSAY_PUMP_FLOW_ML_PER_HOUR: float = 4.5

#: Linear flow velocity, mm/s. The paper states this is "an estimated flow rate in capillaries",
#: which is why the assay is read here as a per-pass model at all. **MEASURED**, PMID 22552879.
BNB_ASSAY_LINEAR_VELOCITY_MM_PER_S: float = 1.0

#: Silicone gasket width, mm -- the channel's width. **MEASURED**, PMID 22552879.
BNB_ASSAY_GASKET_WIDTH_MM: float = 5.0

#: Silicone gasket thickness, mm -- the channel's height. **MEASURED**, PMID 22552879.
BNB_ASSAY_GASKET_THICKNESS_MM: float = 0.25

#: Duration of flow, minutes. **MEASURED**, PMID 22552879.
BNB_ASSAY_DURATION_MINUTES: float = 30.0

#: Frame of view, (width, height) in um, as the paper states it. **MEASURED**, PMID 22552879.
BNB_ASSAY_FIELD_UM: tuple[float, float] = (870.0, 650.0)

#: Non-adjacent fields counted and averaged per experiment. **MEASURED**, PMID 22552879. That the
#: authors count fields by eye is itself the evidence the monolayer was not saturated.
BNB_ASSAY_FIELDS_COUNTED: int = 3

# ---------------------------------------------------------------------------
# The canine target diameter. Every value below is stated in PMID 25044888.
# ---------------------------------------------------------------------------

#: Mean cell area of lymph-node lymphocytes from LYMPHOMATOUS dogs, um^2. **MEASURED** in dog,
#: PMID 25044888, high content imaging.
CANINE_LYMPHOMA_CELL_AREA_UM2: float = 80.3

#: Median of the same. **MEASURED** in dog, PMID 25044888.
CANINE_LYMPHOMA_CELL_AREA_MEDIAN_UM2: float = 75.5

#: Standard deviation of the same. **MEASURED** in dog, PMID 25044888.
CANINE_LYMPHOMA_CELL_AREA_SD_UM2: float = 8.7

#: Mean NUCLEAR area in the same lymphomatous dogs, um^2. **MEASURED** in dog, PMID 25044888.
#: Used as the adverse end of the diameter bracket: a nucleus cannot exceed its cell.
CANINE_LYMPHOMA_NUCLEAR_AREA_UM2: float = 40.2

#: Mean cell area in the LYMPHOMA-FREE control dogs, um^2. **MEASURED** in dog, PMID 25044888.
CANINE_CONTROL_LYMPHOCYTE_AREA_UM2: float = 55.5

#: Mean nuclear area in the control dogs, um^2. **MEASURED** in dog, PMID 25044888.
CANINE_CONTROL_NUCLEAR_AREA_UM2: float = 33.4

#: (lymphoma-free dogs, lymphomatous dogs) in the morphometry cohort. **MEASURED**, PMID 25044888.
CANINE_MORPHOMETRY_COHORT: tuple[int, int] = (6, 5)

#: The canine target-diameter bracket this module derives from the two measured areas: the mean
#: NUCLEAR area as the adverse (small) end, because a cell cannot be smaller than its own nucleus,
#: and the mean CELL area as the favourable (large) end. **DERIVED** from PMID 25044888, in um.
MEASURED_CANINE_TARGET_DIAMETER_BRACKET_UM: tuple[float, float] = (
    2.0 * math.sqrt(CANINE_LYMPHOMA_NUCLEAR_AREA_UM2 / math.pi),
    2.0 * math.sqrt(CANINE_LYMPHOMA_CELL_AREA_UM2 / math.pi),
)

#: Densest packing fraction of equal CIRCLES in a PLANE, ``pi / (2 * sqrt(3))``. A monolayer on an
#: endothelial surface is a two-dimensional packing, so the three-dimensional sphere bound report
#: 224 uses for cells per gram (``KEPLER_PACKING_FRACTION``, 0.74048) is the wrong constant here:
#: it is the right number in the wrong dimension, and using it understates the field's capacity by
#: 22.5%. This is the error class report 178 named and left without a detector -- a unit that is
#: correct within its dimension and wrong across dimensions.
HEXAGONAL_MONOLAYER_PACKING_FRACTION: float = math.pi / (2.0 * math.sqrt(3.0))

THE_ASSAY_PARAMETERS_ARE_INTERNALLY_CONSISTENT: str = (
    "PMID 22552879 states a linear velocity (1 mm/s), a channel cross-section (5.0 x 0.25 mm) and "
    "a pump rate (4.5 mL/hour) independently, and they agree to machine precision: 1 mm/s through "
    "1.25 mm^2 is 1.25 uL/s, which is 4.5 mL/hour exactly. Three stated numbers that did not have "
    "to cohere do cohere, which is what licenses using the geometry quantitatively rather than "
    "treating the assay as a qualitative demonstration."
)

THE_ASSAY_THAT_WOULD_OWN_IT_SATURATES_FIRST: str = (
    "The per-pass extraction fraction L6's closure requires at the measured canine lymphoma cell "
    "diameter and the sphere-packing density ceiling is 11.34%. The largest per-pass extraction "
    "the only published mononuclear-trafficking assay at a blood-nerve barrier could express, from "
    "its own stated geometry, is 3.26%: a monolayer of cells of that footprint saturates a "
    "650 x 870 um field at 6,387 cells, against 195,750 cells passing over it. The experiment "
    "that would own the quantity saturates 3.48-fold below the value that would close the route. "
    "This is a limit on the MEASUREMENT, not a refutation of the mechanism."
)

THE_DECIDING_UNKNOWN_MOVES_TO_THE_TARGET_DENSITY: str = (
    "With the extraction fraction bounded above at about 3% by a published assay's geometry and "
    "the target diameter measured in dogs, the quantity that decides this cell is the ENDONEURIAL "
    "TARGET DENSITY. Report 140 refused to estimate it and report 224 bounds it only by sphere "
    "packing. The requirement and the assay ceiling cross at 28.76% of that packing ceiling, so a "
    "density measurement -- cells per unit mass of infiltrated endoneurium, from the necropsy "
    "material that already exists -- decides which side the route falls on. That is a different "
    "experiment on different tissue, and naming it is what this module does."
)

THE_PROJECTED_AREA_IS_AN_UPPER_BOUND_ON_THE_SPHERE: str = (
    "PMID 25044888 imaged lymphocytes seeded and adherent in 96-well plates, so the reported cell "
    "area is the projected footprint of a settled cell and is an UPPER bound on the equivalent "
    "sphere's cross-section. A larger diameter gives a lower target density and therefore a lower "
    "requirement, so the cell-area figure favours the route. It is used as the favourable end of "
    "the bracket for that reason, and the nuclear area -- which cannot exceed its own cell -- as "
    "the adverse end. The direction is stated because an unflagged generous input is how report "
    "129 was retracted."
)

THE_SWEEPS_ADVERSE_END_IS_UNPHYSICAL: str = (
    "Report 224 prices the target density from a swept diameter of (6.0, 20.0) um. Density scales "
    "as the inverse cube of diameter, so that sweep moves the required extraction fraction "
    "37-fold and its adverse end does the deciding. 6.0 um is smaller than the NUCLEUS of the "
    "mean canine lymphoma lymphocyte (7.15 um) and smaller than the nucleus of the mean canine "
    "control lymphocyte (6.52 um). The sweep's deciding end describes no cell in either canine "
    "cohort, and the measurement that excludes it was published in 2014."
)


def equivalent_diameter_um(area_um2: float) -> float:
    """Diameter of the circle of this area, in um. ``d = 2 * sqrt(A / pi)``."""
    if area_um2 <= 0.0:
        raise ValueError("an area is positive")
    return 2.0 * math.sqrt(area_um2 / math.pi)


def the_measured_canine_target_diameter() -> dict[str, object]:
    """The diameter bracket PMID 25044888 measures, against the bracket report 224 sweeps."""
    lo = equivalent_diameter_um(CANINE_LYMPHOMA_NUCLEAR_AREA_UM2)
    hi = equivalent_diameter_um(CANINE_LYMPHOMA_CELL_AREA_UM2)
    swept_lo, swept_hi = LYMPHOBLAST_DIAMETER_SWEEP_UM
    return {
        "measured_bracket_um": (lo, hi),
        "swept_bracket_um": (swept_lo, swept_hi),
        "measured_lies_inside_the_swept": bool(swept_lo <= lo and hi <= swept_hi),
        "narrowing_fold": (swept_hi - swept_lo) / (hi - lo),
        "lymphoma_cell_diameter_um": hi,
        "lymphoma_nuclear_diameter_um": lo,
        "control_cell_diameter_um": equivalent_diameter_um(CANINE_CONTROL_LYMPHOCYTE_AREA_UM2),
        "control_nuclear_diameter_um": equivalent_diameter_um(CANINE_CONTROL_NUCLEAR_AREA_UM2),
        "cohort": CANINE_MORPHOMETRY_COHORT,
        "source": "PMID 25044888, high content imaging of canine lymph-node lymphocytes",
        "grade": "MEASURED in dog",
    }


def the_sweeps_adverse_end_is_unphysical() -> dict[str, object]:
    """A negative result: the swept diameter's deciding end is below every canine measurement."""
    measured = the_measured_canine_target_diameter()
    swept_lo = float(LYMPHOBLAST_DIAMETER_SWEEP_UM[0])
    control_nuclear = float(measured["control_nuclear_diameter_um"])
    lymphoma_nuclear = float(measured["lymphoma_nuclear_diameter_um"])
    adverse = requirement_at_density(swept_lo, 1.0)["required_e_if_tau_is_the_cycle"]
    at_measured = requirement_at_density(
        float(measured["lymphoma_cell_diameter_um"]), 1.0
    )["required_e_if_tau_is_the_cycle"]
    return {
        "swept_adverse_end_um": swept_lo,
        "smallest_measured_canine_nucleus_um": control_nuclear,
        "lymphoma_nucleus_um": lymphoma_nuclear,
        "the_swept_end_is_below_every_canine_nucleus": bool(
            swept_lo < control_nuclear and swept_lo < lymphoma_nuclear
        ),
        "required_extraction_at_the_swept_end": adverse,
        "required_extraction_at_the_measured_cell": at_measured,
        "fold_the_sweep_inflates_the_requirement": adverse / at_measured,
        "why_it_decides": (
            "target density goes as d^-3, so the small end of a diameter sweep sets the "
            "requirement. Report 224's sweep spans 6.0 to 20.0 um, a 37-fold density range"
        ),
        "statement": THE_SWEEPS_ADVERSE_END_IS_UNPHYSICAL,
    }


def the_assay_parameters_are_consistent() -> dict[str, object]:
    """The internal consistency check that licenses using the assay geometry quantitatively."""
    xsec_mm2 = BNB_ASSAY_GASKET_WIDTH_MM * BNB_ASSAY_GASKET_THICKNESS_MM
    ul_per_s = BNB_ASSAY_LINEAR_VELOCITY_MM_PER_S * xsec_mm2
    ml_per_hour = ul_per_s * 3600.0 / 1000.0
    return {
        "cross_section_mm2": xsec_mm2,
        "volumetric_from_velocity_ul_per_s": ul_per_s,
        "implied_ml_per_hour": ml_per_hour,
        "stated_ml_per_hour": BNB_ASSAY_PUMP_FLOW_ML_PER_HOUR,
        "they_agree": bool(
            math.isclose(ml_per_hour, BNB_ASSAY_PUMP_FLOW_ML_PER_HOUR, rel_tol=1e-12)
        ),
        "statement": THE_ASSAY_PARAMETERS_ARE_INTERNALLY_CONSISTENT,
    }


def cells_delivered_over_one_field() -> dict[str, float]:
    """Cells that pass over one high-power field during the assay. The missing denominator."""
    volume_ml = BNB_ASSAY_PUMP_FLOW_ML_PER_HOUR * BNB_ASSAY_DURATION_MINUTES / 60.0
    total = BNB_ASSAY_INFUSED_CONCENTRATION_PER_ML * volume_ml
    field_width_mm = BNB_ASSAY_FIELD_UM[0] / 1000.0
    over_field = total * field_width_mm / BNB_ASSAY_GASKET_WIDTH_MM
    return {
        "volume_perfused_ml": volume_ml,
        "cells_delivered_total": total,
        "lateral_fraction_of_the_channel": field_width_mm / BNB_ASSAY_GASKET_WIDTH_MM,
        "cells_over_one_field": over_field,
    }


def monolayer_ceiling_cells_per_field(area_um2: float) -> float:
    """Most cells of this footprint a 650 x 870 um field can hold as a monolayer."""
    if area_um2 <= 0.0:
        raise ValueError("a footprint is positive")
    field_um2 = BNB_ASSAY_FIELD_UM[0] * BNB_ASSAY_FIELD_UM[1]
    return field_um2 * HEXAGONAL_MONOLAYER_PACKING_FRACTION / area_um2


def maximum_expressible_extraction(area_um2: float) -> float:
    """Largest per-pass extraction fraction the assay as run could display, for this footprint."""
    ceiling = monolayer_ceiling_cells_per_field(area_um2)
    return ceiling / cells_delivered_over_one_field()["cells_over_one_field"]


def required_extraction_at_measured_diameter(density_fraction: float = 1.0) -> dict[str, float]:
    """Required per-pass extraction at the measured canine diameters, at a stated density."""
    measured = the_measured_canine_target_diameter()
    out: dict[str, float] = {}
    for key, diameter in (
        ("at_the_lymphoma_cell_diameter", float(measured["lymphoma_cell_diameter_um"])),
        ("at_the_lymphoma_nuclear_diameter", float(measured["lymphoma_nuclear_diameter_um"])),
    ):
        out[key] = requirement_at_density(diameter, density_fraction)[
            "required_e_if_tau_is_the_cycle"
        ]
    out["density_fraction"] = density_fraction
    return out


@dataclass(frozen=True, slots=True)
class AssaySaturation:
    """The comparison between what closure requires and what the assay can display."""

    footprint_um2: float
    required_extraction: float
    expressible_ceiling: float
    cells_over_one_field: float
    monolayer_ceiling_cells: float

    def __post_init__(self) -> None:
        if self.footprint_um2 <= 0.0:
            raise ValueError("a footprint is positive")
        if not 0.0 < self.required_extraction <= 1.0:
            raise ValueError("an extraction fraction lies in (0, 1]")
        if not 0.0 < self.expressible_ceiling <= 1.0:
            raise ValueError("the expressible ceiling is a fraction in (0, 1]")

    @property
    def the_assay_saturates_first(self) -> bool:
        """Whether the requirement exceeds what the assay as run could display."""
        return self.required_extraction > self.expressible_ceiling

    @property
    def shortfall_fold(self) -> float:
        """How many times the requirement exceeds the assay's ceiling."""
        return self.required_extraction / self.expressible_ceiling

    @property
    def cells_the_requirement_would_need_per_field(self) -> float:
        """Cells per field an extraction at the requirement would put down."""
        return self.required_extraction * self.cells_over_one_field


def the_assay_saturates_before_the_requirement(
    *, density_fraction: float = 1.0
) -> AssaySaturation:
    """Build the comparison at the measured canine lymphoma cell footprint."""
    required = required_extraction_at_measured_diameter(density_fraction)[
        "at_the_lymphoma_cell_diameter"
    ]
    footprint = CANINE_LYMPHOMA_CELL_AREA_UM2
    return AssaySaturation(
        footprint_um2=footprint,
        required_extraction=required,
        expressible_ceiling=maximum_expressible_extraction(footprint),
        cells_over_one_field=cells_delivered_over_one_field()["cells_over_one_field"],
        monolayer_ceiling_cells=monolayer_ceiling_cells_per_field(footprint),
    )


def the_blockade_figures_are_owned_elsewhere() -> dict[str, object]:
    """PMID 22552879's receptor-blockade fractions, read from their owner rather than redeclared.

    ``l6_effector_rate_factorisation`` (report 199) already owns the alpha-M and ICAM-1 blockade
    reductions and the activation fold from this same paper. This module needs the fold and
    reports the reductions for provenance, so it imports all three rather than restating them --
    the duplicate-ownership defect class report 213's detector exists to catch, which flagged two
    restatements here before they were removed.
    """
    return {
        "anti_alpha_m_integrin_reduction": BNB_ALPHA_M_BLOCKADE_REDUCTION,
        "anti_icam1_reduction": BNB_ICAM1_BLOCKADE_REDUCTION,
        "activation_fold_floor": BNB_TRAFFICKING_FOLD_ON_ACTIVATION,
        "owner": "canine_onc.escape.l6_effector_rate_factorisation (report 199)",
        "why_they_are_not_redeclared_here": (
            "one quantity has one owner. This module derives nothing from the reductions -- a "
            "fraction of an unstated baseline is still unstated -- and uses only the fold, which "
            "converts the activated ceiling into the basal one"
        ),
    }


def the_basal_bound_is_the_disease_relevant_one() -> dict[str, object]:
    """The cytokine-activated ceiling divided by the measured activation fold.

    Every count in PMID 22552879's flow assay that this module's ceiling is built from was
    obtained on a **cytokine-activated** barrier (10 U/mL TNF-alpha, 20 U/mL IFN-gamma, 24 h).
    Report 215 established that the disease does not supply that activation. The paper measures
    the activation's effect as a **> 3-fold** rise in total traffic, so dividing the activated
    ceiling by that floor gives the largest per-pass extraction the assay could display on a
    BASAL barrier -- the condition the disease actually presents. Because the fold is reported as
    a floor and not an equality, the quotient is itself an upper bound, which is the direction
    that cannot manufacture a closure.
    """
    activated = maximum_expressible_extraction(CANINE_LYMPHOMA_CELL_AREA_UM2)
    basal = activated / BNB_TRAFFICKING_FOLD_ON_ACTIVATION
    required = required_extraction_at_measured_diameter(1.0)["at_the_lymphoma_cell_diameter"]
    return {
        "activated_ceiling": activated,
        "cytokine_fold_floor": BNB_TRAFFICKING_FOLD_ON_ACTIVATION,
        "basal_ceiling": basal,
        "required_at_the_adverse_density_corner": required,
        "shortfall_fold_on_a_basal_barrier": required / basal,
        "shortfall_fold_on_an_activated_barrier": required / activated,
        "the_fold_is_a_floor_so_the_quotient_is_an_upper_bound": True,
        "why_basal_is_the_disease_relevant_condition": (
            "report 215 established that canine neurolymphomatosis does not supply the cytokine "
            "activation the assay's traffic depends on, and report 216 found the only "
            "canine-measured barrier opening is a nerve lesion. An arm that needs the activated "
            "condition needs an arm that supplies it, which the package does not own"
        ),
        "statement": (
            f"On the cytokine-activated barrier the assay can display at most "
            f"{activated:.4%} per-pass extraction; on the basal barrier the disease actually "
            f"presents, at most {basal:.4%}. Closure at the measured canine diameter and the "
            f"sphere-packing density ceiling requires {required:.4%}, so the shortfall widens "
            f"from {required / activated:.2f}-fold to {required / basal:.2f}-fold once the "
            f"activation report 215 refused is taken out."
        ),
    }


def the_crossover_density_fraction() -> dict[str, float]:
    """Target density at which the requirement equals the assay's expressible ceiling.

    The requirement is linear in the density fraction, so the crossover is exact rather than
    searched: ``f* = ceiling / requirement_at_full_density``.
    """
    at_full = required_extraction_at_measured_diameter(1.0)["at_the_lymphoma_cell_diameter"]
    ceiling = maximum_expressible_extraction(CANINE_LYMPHOMA_CELL_AREA_UM2)
    crossover = ceiling / at_full
    return {
        "crossover_density_fraction_of_the_packing_ceiling": crossover,
        "requirement_at_full_density": at_full,
        "assay_expressible_ceiling": ceiling,
        "targets_per_gram_at_the_crossover": float(
            requirement_at_density(
                equivalent_diameter_um(CANINE_LYMPHOMA_CELL_AREA_UM2), crossover
            )["targets_per_gram"]
        ),
    }


def sweep_the_density_fraction(*, n: int = 2000, seed: int = 0):
    """Sweep the endoneurial target density and ask whether the assay could display the need."""
    from canine_onc.escape.robustness import sweep

    ceiling = maximum_expressible_extraction(CANINE_LYMPHOMA_CELL_AREA_UM2)

    def closes(density_fraction: float) -> bool:
        required = required_extraction_at_measured_diameter(density_fraction)[
            "at_the_lymphoma_cell_diameter"
        ]
        return required <= ceiling

    return sweep(
        "endoneurial target density as a fraction of the sphere-packing ceiling",
        1.0e-4,
        1.0,
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the extraction fraction being at the assay's monolayer ceiling, which is an "
                "upper bound and not a measurement"
            ),
            (
                "the measured canine lymphoma cell diameter (PMID 25044888), transferred from "
                "lymph node to endoneurium"
            ),
        ),
    )


def monte_carlo_the_measured_bracket(
    *, n: int = 20000, seed: int = 0
) -> dict[str, object]:
    """Monte Carlo the requirement over the MEASURED diameter bracket and the density.

    The diameter is drawn from the measured cell-area distribution (mean and SD, PMID 25044888)
    truncated below at the measured nuclear area, because a cell cannot be smaller than its own
    nucleus. The density fraction is drawn log-uniformly across four decades, which is the honest
    statement of how little is known about it. Nothing is drawn for the extraction fraction: it is
    held at the assay's expressible ceiling, an upper bound.
    """
    import random

    rnd = random.Random(seed)
    ceiling = maximum_expressible_extraction(CANINE_LYMPHOMA_CELL_AREA_UM2)
    floor_area = CANINE_LYMPHOMA_NUCLEAR_AREA_UM2
    displayable = 0
    requirements: list[float] = []
    for _ in range(n):
        area = rnd.gauss(CANINE_LYMPHOMA_CELL_AREA_UM2, CANINE_LYMPHOMA_CELL_AREA_SD_UM2)
        area = max(area, floor_area)
        fraction = 10.0 ** rnd.uniform(-4.0, 0.0)
        required = requirement_at_density(equivalent_diameter_um(area), fraction)[
            "required_e_if_tau_is_the_cycle"
        ]
        requirements.append(required)
        if required <= ceiling:
            displayable += 1
    requirements.sort()
    return {
        "n": n,
        "fraction_the_assay_could_display": displayable / n,
        "required_extraction_median": requirements[n // 2],
        "required_extraction_p05": requirements[int(0.05 * n)],
        "required_extraction_p95": requirements[int(0.95 * n)],
        "assay_expressible_ceiling": ceiling,
        "the_extraction_fraction_is_not_drawn": (
            "it is held at the assay's monolayer ceiling, which is an upper bound derived from "
            "geometry. Drawing it would be inventing it, which report 224 refused and this "
            "module does not undo"
        ),
        "what_the_spread_is_dominated_by": (
            "the density fraction, swept over four decades, not the diameter, whose measured SD "
            "moves the requirement by well under a factor of two"
        ),
    }


def assay_saturation_claim() -> Claim:
    """The graded claim: an upper bound on the extraction fraction, from a published geometry."""
    saturation = the_assay_saturates_before_the_requirement()
    crossover = the_crossover_density_fraction()
    return Claim(
        name="l6_extraction_fraction_bounded_above_by_the_assays_own_geometry",
        statement=(
            f"The per-pass extraction fraction report 224 left unowned is bounded above at "
            f"{saturation.expressible_ceiling:.4%} by the stated geometry of PMID 22552879's flow "
            f"assay: 500,000 cells/mL at 4.5 mL/hour for 30 minutes through a 5.0 x 0.25 mm "
            f"channel delivers {saturation.cells_over_one_field:,.0f} cells over a 650 x 870 um "
            f"field, which a monolayer of cells of the measured canine lymphoma footprint "
            f"({CANINE_LYMPHOMA_CELL_AREA_UM2} um^2, PMID 25044888) saturates at "
            f"{saturation.monolayer_ceiling_cells:,.0f}. Closure at that diameter and the "
            f"sphere-packing density ceiling requires {saturation.required_extraction:.4%}, so "
            f"the assay saturates {saturation.shortfall_fold:.2f}-fold below the requirement. The "
            f"two cross at "
            f"{crossover['crossover_density_fraction_of_the_packing_ceiling']:.4%} of the packing "
            f"ceiling, which moves the deciding unknown from the extraction fraction to the "
            f"endoneurial target density. This is an upper bound on a measurement and closes "
            f"nothing."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "PMID 22552879's stated assay geometry (velocity, cross-section, pump rate, "
                "duration, concentration and frame of view, mutually consistent to machine "
                "precision) and PMID 25044888's canine lymphocyte morphometry, against report "
                "224's inversion of the arrival-rate model"
            ),
            note=(
                "no new measurement. The assay is human endoneurial endothelium with "
                "Guillain-Barre patient leukocytes and enters only as an UPPER bound, the "
                "direction that cannot manufacture a closure. The morphometry is of seeded "
                "adherent cells, so its diameter is generous and is used as the favourable end"
            ),
            transfer_direction="human -> dog",
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the binding peripheral-nerve stratum, from-blood cellular cell -- the one cell "
                "report 224 reduced to a single composite. No other cell and no other route is "
                "touched"
            ),
            stipulated_inputs=(
                (
                    "that cells adherent in the field do not stack, so a monolayer bounds the "
                    "count. The paper's own aggregation foci partly violate this, which would "
                    "raise the ceiling and weaken the bound"
                ),
                (
                    "that cells are distributed uniformly across the channel's width, so the "
                    "field's lateral fraction gives the cells passing over it"
                ),
                (
                    "report 224's governing engagement-fraction requirement and its 21-day cycle "
                    "as the residence time, both unchanged here"
                ),
            ),
        ),
        load_bearing=False,
        tags=("l6", "sanctuary", "cellular_effector", "extraction_fraction", "upper_bound"),
    )


def decide_assay_saturation() -> dict[str, object]:
    """What this module does and does not move. Reads the programme verdict live."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    saturation = the_assay_saturates_before_the_requirement()
    crossover = the_crossover_density_fraction()
    measured = the_measured_canine_target_diameter()
    summary = program_closure_summary()
    return {
        "act_performed": (
            "read PMID 22552879's stated assay geometry, which the package had recorded only as "
            "an unusable fold, and converted it into an upper bound on report 224's unowned "
            "extraction fraction; replaced report 224's swept target diameter with a canine "
            "measurement"
        ),
        "extraction_fraction_upper_bound": saturation.expressible_ceiling,
        "extraction_fraction_upper_bound_on_a_basal_barrier": float(
            the_basal_bound_is_the_disease_relevant_one()["basal_ceiling"]
        ),
        "required_at_the_adverse_density_corner": saturation.required_extraction,
        "the_assay_saturates_first": saturation.the_assay_saturates_first,
        "shortfall_fold": saturation.shortfall_fold,
        "crossover_density_fraction": crossover[
            "crossover_density_fraction_of_the_packing_ceiling"
        ],
        "measured_diameter_bracket_um": measured["measured_bracket_um"],
        "narrowing_fold_over_the_sweep": measured["narrowing_fold"],
        "ownership_before": "neither the extraction fraction nor the target diameter",
        "ownership_after": (
            "the target diameter is MEASURED in dog and the extraction fraction has a DERIVED "
            "upper bound; the target density remains unowned and now decides"
        ),
        "conjuncts_unmet": ("binding_stratum_served",),
        "l6_status": "PARTIAL",
        "route_moved": False,
        "closes_l6": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "conjunction_holds": summary["conjunction_holds"],
        "why_it_cannot_close": (
            "binding_stratum_served.met is computed from SubCompartment's clearance booleans "
            "(report 225's deliberate wiring), not from any comparison of an engagement fraction "
            "against a requirement. No figure in this module can move it, and an upper bound on "
            "an extraction fraction is in any case the wrong sign to close anything"
        ),
        "what_remains": THE_DECIDING_UNKNOWN_MOVES_TO_THE_TARGET_DENSITY,
    }


def what_the_saturation_bound_does_not_establish() -> tuple[str, ...]:
    """The limits, stated as limits."""
    return (
        (
            "It does not measure the extraction fraction. It bounds it above by the geometry of "
            "an assay whose absolute counts are in a figure panel and not in the retrievable "
            "text, and asserts no value."
        ),
        (
            "It does not transfer a canine extraction fraction. The assay is human primary "
            "endoneurial endothelium with Guillain-Barre patient leukocytes; the transfer is "
            "human -> dog and is used only in the direction that cannot manufacture a closure."
        ),
        (
            "It does not supply the cytokine activation the assay's traffic depends on. Report "
            "215 established the disease does not supply it, and that finding is untouched."
        ),
        (
            "It does not measure the endoneurial target density, which it shows to be the "
            "deciding quantity. Report 140's refusal stands and is not reopened."
        ),
        (
            "It does not measure a canine lymphoma cell in nerve. PMID 25044888 imaged "
            "lymph-node lymphocytes seeded in plates, so both the tissue and the geometry are "
            "transfers."
        ),
        (
            "It does not establish that cells cannot stack in the field. The paper's own "
            "aggregation foci suggest they sometimes do, which would raise the ceiling and "
            "weaken this bound."
        ),
        (
            "It does not close L6, promote any route, or change the conjunction. "
            "program_closure_summary() is read live and reports 9 closed, L6 PARTIAL, NOT "
            "DURABLE."
        ),
    )
