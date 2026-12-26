"""L6: the endoneurial target density is a fibre measurement, and the cell is bigger than a fibre.

Report 237 bounded the per-pass extraction fraction from a published assay's own geometry and
found that the requirement and the bound cross at **28.76%** of the sphere-packing density
ceiling. That moved L6's deciding unknown off the extraction fraction and onto the **endoneurial
target density** -- report 140's refusal, which report 224 bounds only by sphere packing.

Sphere packing bounds the density of cells in an *empty box*. The endoneurium is not an empty box.
It is packed with myelinated nerve fibres, and this module asks what that does to the bound.

The canine fibre is measured, and the measurements cohere
---------------------------------------------------------
PMID 26254046 (Varsegova, Shchudlo, Shchudlo, Saifutdinov and Stepanov, *Strategies Trauma Limb
Reconstr* 10(2), 2015) reports semithin-section morphometry of **5 intact control dogs**, about
**400 myelinated fibres per nerve site** across **25 non-overlapping endoneurial fields**:

======== ================= ================ ==================
nerve    fibre diameter    axon diameter    myelin thickness
======== ================= ================ ==================
peroneal 6.46 +/- 0.07 um  4.39 +/- 0.08    1.04 +/- 0.04
tibial   6.75 +/- 0.28 um  4.63 +/- 0.33    1.06 +/- 0.05
======== ================= ================ ==================

Those three columns are not independent: a myelinated fibre's outer diameter is its axon plus two
myelin sheaths. They agree to **0.01 um** in the peroneal nerve and to **0.000 um** in the tibial.
:func:`the_three_measurements_cohere` performs that check, the same licence report 237 took from
PMID 22552879's mutually consistent flow parameters.

The cell is larger than the fibre
----------------------------------
Report 237 established the canine lymphoma cell's equivalent diameter as **10.11 um** (PMID
25044888, cell area 80.3 um^2) and its nucleus as **7.15 um**. Against a canine myelinated fibre of
6.46 to 6.75 um:

* the **whole cell** is **1.50 to 1.57 times** the fibre's diameter;
* the **nucleus alone** is **1.06 to 1.11 times** the fibre's *whole* diameter, myelin included.

A circle of diameter ``d`` packed hexagonally leaves interstices whose largest inscribed circle is
``d * (2/sqrt(3) - 1)`` = 0.1547 ``d``, which for a canine fibre is **1.00 to 1.04 um**. A 10.11 um
cell is **ten times** too large for that gap. **A canine lymphoma cell cannot slot between canine
myelinated nerve fibres.** To be in the endoneurium it must displace them. By cross-sectional area
each cell covers **2.24 to 2.45** fibre profiles.

What that does to the density bound
------------------------------------
Space is conserved, so the volume fraction tumour occupies is the volume fraction the fibre
population has lost. And the density of cells as a fraction of their own close-packed ceiling *is*
that occupied volume fraction. So:

    **density fraction of the sphere-packing ceiling == fibre volume fraction displaced**

That identity is dimensionless on both sides and needs no fibre count, which matters because PMID
26254046 reports numerical fibre densities only as *percentage differences* from its intact group
and never in absolute terms. Report 237's crossover therefore reads directly as a **fibre
measurement**: the requirement leaves what the arm can deliver only once tumour has displaced
**28.76%** of the endoneurial fibre volume. Intact canine nerves carry **1.64% to 1.92%**
degenerated fibres, so the threshold sits about **15 to 18 times** above the undiseased baseline --
gross, countable loss in the very sections canine neurolymphomatosis is diagnosed from.

What this does NOT do is close the route. It converts an unowned density into a quantity that is
measurable on material that already exists, and the measurement has not been made.

The readout has to be an areal fraction, not a degeneration count
------------------------------------------------------------------
Neurolymphomatosis **enlarges** the nerve; enlargement is a diagnostic sign. If the endoneurium
expands, tumour can be added while fibres are preserved, so the fibre *fraction* falls without any
fibre being degenerated. A count of degenerated fibres would then **understate** the tumour
fraction, and that error runs **against** the route. The quantity to measure is therefore the
endoneurial **area fraction occupied by myelinated fibres**, infiltrated against intact, not the
percentage of fibres that look degenerate. :data:`THE_READOUT_IS_AN_AREAL_FRACTION_NOT_A_DEGENERATION_COUNT`
states that, and it is the one place this module corrects the obvious experiment.

Limitations
-----------
The morphometry is of **sciatic, peroneal and tibial** nerves in a fracture model's control arm,
not of neurolymphomatosis and not of the nerve roots report 226 partitions; the fibre diameter is
transferred within dog, across nerve and across disease state. The displacement identity assumes
space conservation and tumour at its own close-packed ceiling: tumour packing below that ceiling
makes a given density occupy *more* volume, so the real fibre-loss threshold is **higher** than
28.76%, which favours the route and is flagged for that reason. The interstitial-circle argument
treats fibres as rigid circles in a plane; a deformable cell squeezing through a deformable
endoneurium is not modelled, and the hexagonal arrangement is the densest rather than the observed
one -- a looser arrangement leaves larger gaps, which again favours the route. Nothing here
measures a tumour cell inside a canine nerve.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_the_assay_that_would_own_it_saturates_first import (
    CANINE_LYMPHOMA_CELL_AREA_SD_UM2,
    CANINE_LYMPHOMA_CELL_AREA_UM2,
    CANINE_LYMPHOMA_NUCLEAR_AREA_UM2,
    equivalent_diameter_um,
    the_crossover_density_fraction,
)

__all__ = [
    "CANINE_FIBRE_DIAMETER_SD_UM",
    "CANINE_PERONEAL_AXON_DIAMETER_UM",
    "CANINE_PERONEAL_FIBRE_DIAMETER_UM",
    "CANINE_PERONEAL_MYELIN_THICKNESS_UM",
    "CANINE_TIBIAL_AXON_DIAMETER_UM",
    "CANINE_TIBIAL_FIBRE_DIAMETER_UM",
    "CANINE_TIBIAL_MYELIN_THICKNESS_UM",
    "FIBRES_SAMPLED_PER_SITE",
    "FIELDS_PER_NERVE",
    "HEXAGONAL_INTERSTICE_FACTOR",
    "INTACT_DEGENERATED_FIBRE_FRACTION",
    "MORPHOMETRY_CONTROL_DOGS",
    "THE_CELL_CANNOT_SLOT_BETWEEN_THE_FIBRES",
    "THE_DENSITY_FRACTION_IS_THE_FIBRE_AREA_DISPLACED",
    "THE_NUCLEUS_ALONE_EXCEEDS_A_WHOLE_FIBRE",
    "THE_READOUT_IS_AN_AREAL_FRACTION_NOT_A_DEGENERATION_COUNT",
    "THE_THREE_MEASUREMENTS_COHERE",
    "FibreDisplacement",
    "decide_target_density",
    "fibre_displacement",
    "fibres_displaced_per_cell_by_area",
    "largest_interstitial_circle_um",
    "monte_carlo_the_fibre_geometry",
    "sweep_the_fibre_areal_loss",
    "target_density_claim",
    "the_cell_cannot_slot_between_the_fibres",
    "the_fibre_loss_threshold",
    "the_nucleus_alone_exceeds_a_whole_fibre",
    "the_prediction_is_a_count_on_existing_material",
    "the_three_measurements_cohere",
    "the_typed_constant_census",
    "what_the_fibre_geometry_does_not_establish",
]

# ---------------------------------------------------------------------------
# PMID 26254046, Table 3, INTACT (control) animals. All MEASURED in dog, in um.
# ---------------------------------------------------------------------------

#: Mean outer diameter of myelinated fibres in the intact canine PERONEAL nerve. **MEASURED.**
CANINE_PERONEAL_FIBRE_DIAMETER_UM: float = 6.46

#: Mean axonal diameter in the same nerve. **MEASURED**, PMID 26254046.
CANINE_PERONEAL_AXON_DIAMETER_UM: float = 4.39

#: Mean myelin sheath thickness in the same nerve. **MEASURED**, PMID 26254046.
CANINE_PERONEAL_MYELIN_THICKNESS_UM: float = 1.04

#: Mean outer diameter of myelinated fibres in the intact canine TIBIAL nerve. **MEASURED.**
CANINE_TIBIAL_FIBRE_DIAMETER_UM: float = 6.75

#: Mean axonal diameter in the same nerve. **MEASURED**, PMID 26254046.
CANINE_TIBIAL_AXON_DIAMETER_UM: float = 4.63

#: Mean myelin sheath thickness in the same nerve. **MEASURED**, PMID 26254046.
CANINE_TIBIAL_MYELIN_THICKNESS_UM: float = 1.06

#: Reported SDs of the two intact fibre diameters, (peroneal, tibial). **MEASURED**, PMID 26254046.
CANINE_FIBRE_DIAMETER_SD_UM: tuple[float, float] = (0.07, 0.28)

#: Fraction of myelinated fibres scored as degenerated in INTACT canine nerves, by site.
#: **MEASURED**, PMID 26254046 Table 2. This is the undiseased baseline the fibre-loss threshold
#: is compared against.
INTACT_DEGENERATED_FIBRE_FRACTION: dict[str, float] = {
    "sciatic": 0.0179,
    "peroneal": 0.0192,
    "tibial": 0.0164,
}

#: Intact, non-operated dogs in the control group. **MEASURED**, PMID 26254046.
MORPHOMETRY_CONTROL_DOGS: int = 5

#: Myelinated fibres measured per nerve site. **MEASURED**, PMID 26254046 ("about 400").
FIBRES_SAMPLED_PER_SITE: int = 400

#: Non-overlapping endoneurial fields counted per nerve. **MEASURED**, PMID 26254046.
FIELDS_PER_NERVE: int = 25

#: Largest circle that fits an interstice of hexagonally close-packed equal circles, as a multiple
#: of their diameter: ``2/sqrt(3) - 1``. Pure geometry, no literature. This is the densest
#: arrangement and therefore the SMALLEST interstice, so it is the adverse corner for a cell trying
#: to slot between fibres -- a looser arrangement leaves larger gaps and favours the route.
HEXAGONAL_INTERSTICE_FACTOR: float = 2.0 / math.sqrt(3.0) - 1.0

THE_THREE_MEASUREMENTS_COHERE: str = (
    "PMID 26254046 reports fibre diameter, axon diameter and myelin thickness as three independent "
    "columns, and a myelinated fibre's outer diameter is its axon plus two myelin sheaths. They "
    "agree to 0.01 um in the peroneal nerve and to 0.000 um in the tibial. Three stated numbers "
    "that did not have to cohere do cohere, which is what licenses using the geometry "
    "quantitatively -- the same check report 237 ran on PMID 22552879's flow parameters."
)

THE_CELL_CANNOT_SLOT_BETWEEN_THE_FIBRES: str = (
    "A canine lymphoma cell's equivalent diameter is 10.11 um (PMID 25044888). A canine myelinated "
    "nerve fibre's outer diameter is 6.46 to 6.75 um (PMID 26254046). Hexagonally close-packed "
    "circles of that size leave interstices whose largest inscribed circle is 1.00 to 1.04 um -- "
    "about a TENTH of the cell. The cell cannot occupy interstitial space between fibres; to be "
    "inside the endoneurium it must displace them. By cross-sectional area each cell covers 2.24 "
    "to 2.45 fibre profiles."
)

THE_NUCLEUS_ALONE_EXCEEDS_A_WHOLE_FIBRE: str = (
    "The canine lymphoma cell's NUCLEUS has an equivalent diameter of 7.15 um (nuclear area 40.2 "
    "um^2, PMID 25044888), which is 1.06 to 1.11 times the outer diameter of a whole canine "
    "myelinated fibre, myelin included. The displacement argument therefore does not rest on the "
    "cytoplasm, which a migrating cell can deform: the incompressible nuclear core alone is larger "
    "than the structure it has to get past."
)

THE_DENSITY_FRACTION_IS_THE_FIBRE_AREA_DISPLACED: str = (
    "Space is conserved, so the volume fraction tumour occupies is the volume fraction the fibre "
    "population has lost; and a cell density expressed as a fraction of its own close-packed "
    "ceiling IS that occupied volume fraction. So the density fraction report 224 bounds by sphere "
    "packing equals the fibre volume fraction displaced -- an identity that is dimensionless on "
    "both sides and needs no fibre count. That matters, because PMID 26254046 reports numerical "
    "fibre densities only as percentage differences from its intact group and never in absolute "
    "terms. Report 237's 28.76% crossover therefore reads directly as a fibre measurement."
)

THE_READOUT_IS_AN_AREAL_FRACTION_NOT_A_DEGENERATION_COUNT: str = (
    "Neurolymphomatosis ENLARGES the nerve, and enlargement is a diagnostic sign. If the "
    "endoneurium expands, tumour is added while fibres are preserved, so the fibre fraction falls "
    "without any fibre being degenerated, and a count of degenerated fibres UNDERSTATES the tumour "
    "fraction. That error runs against the route. The quantity to measure is the endoneurial AREA "
    "FRACTION occupied by myelinated fibres, infiltrated against intact -- not the percentage of "
    "fibres that look degenerate. This is the one place this module corrects the obvious "
    "experiment rather than merely naming it."
)


def the_three_measurements_cohere() -> dict[str, object]:
    """Check that fibre diameter equals axon diameter plus two myelin sheaths, per nerve."""
    rows: dict[str, dict[str, float]] = {}
    for nerve, fibre, axon, myelin in (
        (
            "peroneal",
            CANINE_PERONEAL_FIBRE_DIAMETER_UM,
            CANINE_PERONEAL_AXON_DIAMETER_UM,
            CANINE_PERONEAL_MYELIN_THICKNESS_UM,
        ),
        (
            "tibial",
            CANINE_TIBIAL_FIBRE_DIAMETER_UM,
            CANINE_TIBIAL_AXON_DIAMETER_UM,
            CANINE_TIBIAL_MYELIN_THICKNESS_UM,
        ),
    ):
        implied = axon + 2.0 * myelin
        rows[nerve] = {
            "reported_fibre_diameter_um": fibre,
            "axon_plus_two_myelin_um": implied,
            "discrepancy_um": abs(implied - fibre),
        }
    worst = max(row["discrepancy_um"] for row in rows.values())
    return {
        "rows": rows,
        "worst_discrepancy_um": worst,
        "they_cohere": bool(worst <= 0.011),
        "control_dogs": MORPHOMETRY_CONTROL_DOGS,
        "fibres_per_site": FIBRES_SAMPLED_PER_SITE,
        "fields_per_nerve": FIELDS_PER_NERVE,
        "statement": THE_THREE_MEASUREMENTS_COHERE,
    }


def largest_interstitial_circle_um(fibre_diameter_um: float) -> float:
    """Largest circle fitting between hexagonally close-packed fibres of this diameter, in um."""
    if fibre_diameter_um <= 0.0:
        raise ValueError("a diameter is positive")
    return fibre_diameter_um * HEXAGONAL_INTERSTICE_FACTOR


def fibres_displaced_per_cell_by_area(fibre_diameter_um: float) -> float:
    """Fibre cross-sections one tumour cell's cross-section covers. An AREAL ratio, not a count.

    This is a statement about a transverse section and must not be multiplied by a volumetric
    density: that would be the cross-dimensional unit error report 178 named and report 237 hit.
    The density conversion this module uses is the dimensionless identity in
    :data:`THE_DENSITY_FRACTION_IS_THE_FIBRE_AREA_DISPLACED`, which needs no count at all.
    """
    if fibre_diameter_um <= 0.0:
        raise ValueError("a diameter is positive")
    return CANINE_LYMPHOMA_CELL_AREA_UM2 / (math.pi * (fibre_diameter_um / 2.0) ** 2)


@dataclass(frozen=True, slots=True)
class FibreDisplacement:
    """The geometric relation between a canine lymphoma cell and a canine myelinated fibre."""

    nerve: str
    fibre_diameter_um: float
    cell_diameter_um: float
    nuclear_diameter_um: float
    largest_interstice_um: float
    fibres_covered_per_cell: float

    def __post_init__(self) -> None:
        if self.fibre_diameter_um <= 0.0 or self.cell_diameter_um <= 0.0:
            raise ValueError("diameters are positive")
        if self.nuclear_diameter_um > self.cell_diameter_um:
            raise ValueError("a nucleus cannot exceed its own cell")

    @property
    def cell_over_fibre(self) -> float:
        """How many fibre diameters wide the whole cell is."""
        return self.cell_diameter_um / self.fibre_diameter_um

    @property
    def nucleus_over_fibre(self) -> float:
        """How many fibre diameters wide the nucleus alone is."""
        return self.nuclear_diameter_um / self.fibre_diameter_um

    @property
    def the_cell_fits_the_interstice(self) -> bool:
        """Whether the cell could slot between fibres without displacing any."""
        return self.cell_diameter_um <= self.largest_interstice_um

    @property
    def how_many_times_too_large(self) -> float:
        """Factor by which the cell exceeds the largest interstitial gap."""
        return self.cell_diameter_um / self.largest_interstice_um


def fibre_displacement(nerve: str = "peroneal") -> FibreDisplacement:
    """Build the displacement relation for one measured canine nerve."""
    diameters = {
        "peroneal": CANINE_PERONEAL_FIBRE_DIAMETER_UM,
        "tibial": CANINE_TIBIAL_FIBRE_DIAMETER_UM,
    }
    if nerve not in diameters:
        raise ValueError(f"nerve must be one of {sorted(diameters)}: {nerve!r}")
    fibre = diameters[nerve]
    return FibreDisplacement(
        nerve=nerve,
        fibre_diameter_um=fibre,
        cell_diameter_um=equivalent_diameter_um(CANINE_LYMPHOMA_CELL_AREA_UM2),
        nuclear_diameter_um=equivalent_diameter_um(CANINE_LYMPHOMA_NUCLEAR_AREA_UM2),
        largest_interstice_um=largest_interstitial_circle_um(fibre),
        fibres_covered_per_cell=fibres_displaced_per_cell_by_area(fibre),
    )


def the_cell_cannot_slot_between_the_fibres() -> dict[str, object]:
    """The displacement finding, across both measured canine nerves."""
    rows = {nerve: fibre_displacement(nerve) for nerve in ("peroneal", "tibial")}
    return {
        "rows": {
            nerve: {
                "fibre_diameter_um": d.fibre_diameter_um,
                "largest_interstice_um": d.largest_interstice_um,
                "cell_over_fibre": d.cell_over_fibre,
                "fibres_covered_per_cell": d.fibres_covered_per_cell,
                "how_many_times_too_large": d.how_many_times_too_large,
            }
            for nerve, d in rows.items()
        },
        "the_cell_fits_no_interstice": all(
            not d.the_cell_fits_the_interstice for d in rows.values()
        ),
        "cell_over_fibre_bracket": (
            min(d.cell_over_fibre for d in rows.values()),
            max(d.cell_over_fibre for d in rows.values()),
        ),
        "the_arrangement_assumed_is_the_adverse_one": (
            "hexagonal close packing is the densest arrangement and therefore leaves the smallest "
            "interstice; a looser arrangement leaves larger gaps and favours the route"
        ),
        "statement": THE_CELL_CANNOT_SLOT_BETWEEN_THE_FIBRES,
    }


def the_nucleus_alone_exceeds_a_whole_fibre() -> dict[str, object]:
    """The displacement argument does not rest on deformable cytoplasm."""
    rows = {nerve: fibre_displacement(nerve) for nerve in ("peroneal", "tibial")}
    return {
        "nuclear_diameter_um": equivalent_diameter_um(CANINE_LYMPHOMA_NUCLEAR_AREA_UM2),
        "nucleus_over_fibre": {
            nerve: d.nucleus_over_fibre for nerve, d in rows.items()
        },
        "the_nucleus_exceeds_every_measured_fibre": all(
            d.nucleus_over_fibre > 1.0 for d in rows.values()
        ),
        "why_it_matters": (
            "a migrating cell deforms its cytoplasm freely but its nucleus is the rate-limiting "
            "structure in confined migration. An argument that needed the whole cell to be larger "
            "than the obstacle would be weaker than one that only needs the nucleus to be"
        ),
        "statement": THE_NUCLEUS_ALONE_EXCEEDS_A_WHOLE_FIBRE,
    }


def the_fibre_loss_threshold() -> dict[str, object]:
    """Report 237's crossover, read as the fibre areal fraction tumour must have displaced."""
    crossover = float(
        the_crossover_density_fraction()["crossover_density_fraction_of_the_packing_ceiling"]
    )
    baseline_lo = min(INTACT_DEGENERATED_FIBRE_FRACTION.values())
    baseline_hi = max(INTACT_DEGENERATED_FIBRE_FRACTION.values())
    return {
        "crossover_density_fraction": crossover,
        "required_fibre_areal_fraction_displaced": crossover,
        "intact_degenerated_fraction_bracket": (baseline_lo, baseline_hi),
        "multiple_of_the_intact_baseline": (crossover / baseline_hi, crossover / baseline_lo),
        "below_this_the_arm_is_within_reach": True,
        "the_identity": THE_DENSITY_FRACTION_IS_THE_FIBRE_AREA_DISPLACED,
        "the_direction_of_the_packing_stipulation": (
            "tumour packing below its own close-packed ceiling makes a given density occupy MORE "
            "volume, so the real threshold is HIGHER than this figure, which favours the route"
        ),
        "statement": (
            f"The requirement leaves what a cellular arm can deliver only once tumour has "
            f"displaced {crossover:.2%} of the endoneurial fibre area. Intact canine nerves carry "
            f"{baseline_lo:.2%} to {baseline_hi:.2%} degenerated fibres, so the threshold sits "
            f"{crossover / baseline_hi:.1f} to {crossover / baseline_lo:.1f} times above the "
            f"undiseased baseline -- gross, countable loss in the sections neurolymphomatosis is "
            f"diagnosed from."
        ),
    }


def sweep_the_fibre_areal_loss(*, n: int = 2000, seed: int = 0):
    """Sweep the displaced fibre areal fraction and ask whether the arm stays within reach."""
    from canine_onc.escape.robustness import sweep

    threshold = float(the_fibre_loss_threshold()["required_fibre_areal_fraction_displaced"])

    def closes(displaced_fraction: float) -> bool:
        return displaced_fraction <= threshold

    return sweep(
        "endoneurial fibre areal fraction displaced by tumour",
        1.0e-3,
        1.0,
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "report 237's extraction-fraction upper bound, which is a bound from an assay's "
                "geometry and not a measurement"
            ),
            (
                "the space-conservation identity between occupied volume fraction and displaced "
                "fibre volume fraction, stipulated and not measured"
            ),
        ),
    )


def monte_carlo_the_fibre_geometry(*, n: int = 20000, seed: int = 0) -> dict[str, object]:
    """Monte Carlo the displacement over the MEASURED cell-area and fibre-diameter spreads.

    Both distributions are the papers' own: the cell area from PMID 25044888's mean and SD,
    truncated below at its measured nuclear area, and the fibre diameter from PMID 26254046's two
    nerves and their SDs. Nothing is drawn that is not measured.
    """
    import random

    rnd = random.Random(seed)
    sds = dict(zip(("peroneal", "tibial"), CANINE_FIBRE_DIAMETER_SD_UM, strict=True))
    means = {
        "peroneal": CANINE_PERONEAL_FIBRE_DIAMETER_UM,
        "tibial": CANINE_TIBIAL_FIBRE_DIAMETER_UM,
    }
    fits = 0
    ratios: list[float] = []
    nuclear_exceeds = 0
    for _ in range(n):
        nerve = rnd.choice(("peroneal", "tibial"))
        fibre = max(rnd.gauss(means[nerve], sds[nerve]), 1.0e-3)
        area = max(
            rnd.gauss(CANINE_LYMPHOMA_CELL_AREA_UM2, CANINE_LYMPHOMA_CELL_AREA_SD_UM2),
            CANINE_LYMPHOMA_NUCLEAR_AREA_UM2,
        )
        cell = equivalent_diameter_um(area)
        ratios.append(cell / fibre)
        if cell <= largest_interstitial_circle_um(fibre):
            fits += 1
        if equivalent_diameter_um(CANINE_LYMPHOMA_NUCLEAR_AREA_UM2) > fibre:
            nuclear_exceeds += 1
    ratios.sort()
    return {
        "n": n,
        "fraction_where_the_cell_fits_an_interstice": fits / n,
        "fraction_where_the_nucleus_exceeds_the_whole_fibre": nuclear_exceeds / n,
        "cell_over_fibre_median": ratios[n // 2],
        "cell_over_fibre_p05": ratios[int(0.05 * n)],
        "cell_over_fibre_p95": ratios[int(0.95 * n)],
        "every_draw_is_from_a_measured_distribution": True,
    }


def the_prediction_is_a_count_on_existing_material() -> dict[str, object]:
    """What experiment this report names, and why it needs no new animals."""
    threshold = the_fibre_loss_threshold()
    return {
        "the_measurement": (
            "the endoneurial AREA FRACTION occupied by myelinated fibres in infiltrated canine "
            "nerve, against the intact value, on transverse semithin or paraffin sections"
        ),
        "the_threshold": threshold["required_fibre_areal_fraction_displaced"],
        "the_material_already_exists": (
            "PMID 27511313's 37-dog necropsy cohort, of which 16 had endoneurial involvement, plus "
            "the five canine neurolymphomatosis case reports the package already cites. All are "
            "necropsy-confirmed, so sections exist"
        ),
        "no_new_animals_are_needed": True,
        "what_each_answer_would_mean": {
            "below_the_threshold": (
                "the required per-pass extraction falls inside what report 237's assay can "
                "express, and the cellular arm is not excluded by this cell's arithmetic"
            ),
            "above_the_threshold": (
                "the requirement exceeds the assay's ceiling and the from-blood cellular route is "
                "refused on magnitude, which would be the first magnitude refusal of this cell"
            ),
        },
        "the_readout_correction": THE_READOUT_IS_AN_AREAL_FRACTION_NOT_A_DEGENERATION_COUNT,
    }


def the_typed_constant_census(*, kinds: dict[str, str] | None = None) -> dict[str, object]:
    """A negative result this module's own constants provoked: what the kind inference types.

    Three of this module's constants acquired an inferred kind on registration. One,
    ``INTACT_DEGENERATED_FIBRE_FRACTION``, is typed ``POPULATION_FRACTION`` and IS a fraction of a
    fibre population -- but it holds a **dict**, not a scalar. The other two,
    ``THE_DENSITY_FRACTION_IS_THE_FIBRE_AREA_DISPLACED`` and
    ``THE_READOUT_IS_AN_AREAL_FRACTION_NOT_A_DEGENERATION_COUNT``, hold **prose** and were typed
    ``POPULATION_FRACTION`` because their names contain "fraction". That is not an unchecked shape;
    it is a category error, and it prompted the question this function answers: across the whole
    package, how many typed constants hold a number at all?

    Reports 227, 228, 234, 235 and 236 each recorded a single new instance of the unchecked-shape
    gap and each called it latent on the grounds that the kind was right anyway. Report 237 found
    the first instance where the kind was simply wrong. This census shows the gap is **not** latent:
    it covers a large minority of every constant the inference types, and twenty of them hold prose.
    That is the argument for building the check rather than deferring it a sixth time.
    """
    import numbers

    from canine_onc import escape
    from canine_onc.escape.kind_agreement_audit import constant_kinds

    table = constant_kinds() if kinds is None else kinds
    buckets = {"scalar": 0, "tuple_or_list": 0, "dict": 0, "prose_string": 0, "other": 0}
    prose: list[str] = []
    unresolved = 0
    for name in sorted(table):
        if not hasattr(escape, name):
            unresolved += 1
            continue
        value = getattr(escape, name)
        if isinstance(value, bool | numbers.Number):
            buckets["scalar"] += 1
        elif isinstance(value, str):
            buckets["prose_string"] += 1
            prose.append(name)
        elif isinstance(value, dict):
            buckets["dict"] += 1
        elif isinstance(value, tuple | list):
            buckets["tuple_or_list"] += 1
        else:
            buckets["other"] += 1
    resolvable = sum(buckets.values())
    non_numeric = resolvable - buckets["scalar"]
    return {
        "typed_constants": len(table),
        "unresolvable_from_the_package_namespace": unresolved,
        "resolvable": resolvable,
        "buckets": buckets,
        "non_numeric": non_numeric,
        "non_numeric_fraction_of_resolvable": non_numeric / resolvable if resolvable else 0.0,
        "prose_constants": tuple(prose),
        "the_gap_is_not_latent": bool(non_numeric > 0.25 * resolvable),
        "what_five_reports_called_latent": (
            "reports 227, 228, 234, 235 and 236 each recorded ONE new instance of a tuple typed "
            "with a scalar kind and each judged the gap latent because the kind was right anyway. "
            "The judgement was made one instance at a time and never counted"
        ),
        "what_the_count_shows": (
            "the inference assigns a numeric kind to a large minority of constants that hold no "
            "number, prose constants included. The per-instance judgement was defensible and the "
            "aggregate is not: a kind is a claim about a quantity, and a prose constant has none"
        ),
        "this_is_not_the_detector": (
            "counting the blast radius is not building the check. The check report 227 named -- "
            "that kind inference verify a constant holds a scalar -- is still unbuilt, and this "
            "census is the case for building it, not a substitute"
        ),
    }


def target_density_claim() -> Claim:
    """The graded claim: the density bound is a fibre measurement, and the cell displaces fibres."""
    threshold = the_fibre_loss_threshold()
    displacement = the_cell_cannot_slot_between_the_fibres()
    lo, hi = displacement["cell_over_fibre_bracket"]
    return Claim(
        name="l6_endoneurial_target_density_reduces_to_a_fibre_areal_fraction",
        statement=(
            f"A canine lymphoma cell ({equivalent_diameter_um(CANINE_LYMPHOMA_CELL_AREA_UM2):.2f} "
            f"um, PMID 25044888) is {lo:.2f} to {hi:.2f} times the outer diameter of a canine "
            f"myelinated nerve fibre (6.46 to 6.75 um, PMID 26254046, whose three morphometric "
            f"columns cohere to 0.01 um), and its nucleus alone exceeds a whole fibre. Hexagonally "
            f"close-packed fibres leave interstices of 1.00 to 1.04 um, so the cell cannot occupy "
            f"interstitial space and must displace fibres. Because space is conserved, the density "
            f"fraction report 224 bounds by sphere packing equals the fibre volume fraction "
            f"displaced, so report 237's crossover reads as a fibre measurement: the arm stays "
            f"within reach while tumour has displaced under "
            f"{float(threshold['required_fibre_areal_fraction_displaced']):.2%} of endoneurial "
            f"fibre area, against an intact baseline of 1.64 to 1.92% degenerated fibres. This "
            f"converts an unowned density into a measurement on necropsy material that already "
            f"exists; the measurement has not been made and the route is not closed."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "PMID 26254046's intact canine nerve morphometry (5 control dogs, ~400 fibres per "
                "site, 25 endoneurial fields) against PMID 25044888's canine lymphoma cell "
                "morphometry, composed with report 237's extraction-fraction bound"
            ),
            note=(
                "no new measurement. Every stipulation is flagged for direction: the hexagonal "
                "arrangement is the densest and so the adverse one for interstitial fit, while "
                "sub-ceiling tumour packing raises the real fibre-loss threshold and so favours "
                "the route"
            ),
            transfer_direction="dog -> dog (across nerve and across disease state)",
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the binding peripheral-nerve stratum, from-blood cellular cell. No other cell "
                "and no other route is touched"
            ),
            stipulated_inputs=(
                (
                    "space conservation: that tumour occupying a volume fraction has displaced the "
                    "same fibre volume fraction. Nerve enlargement weakens this, and the "
                    "correction runs against the route"
                ),
                (
                    "that tumour in situ packs at its own close-packed ceiling. Looser packing "
                    "raises the threshold and favours the route"
                ),
                (
                    "that fibres may be treated as rigid circles in a plane; a deformable cell in "
                    "a deformable endoneurium is not modelled"
                ),
            ),
        ),
        load_bearing=False,
        tags=("l6", "sanctuary", "target_density", "fibre_geometry", "named_experiment"),
    )


def decide_target_density() -> dict[str, object]:
    """What this module moves and does not move. Reads the programme verdict live."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    threshold = the_fibre_loss_threshold()
    summary = program_closure_summary()
    return {
        "act_performed": (
            "located canine myelinated fibre morphometry absent from the package, verified its "
            "three columns cohere, and showed the canine lymphoma cell is larger than the fibre it "
            "must displace -- which converts report 237's density crossover into a fibre areal "
            "fraction measurable on existing necropsy material"
        ),
        "state_before": "the endoneurial target density was bounded only by sphere packing",
        "state_after": (
            "the density fraction is identified with the displaced fibre areal fraction, with a "
            "threshold of "
            f"{float(threshold['required_fibre_areal_fraction_displaced']):.4f} and a measured "
            "intact baseline to compare it against"
        ),
        "fibre_loss_threshold": threshold["required_fibre_areal_fraction_displaced"],
        "multiple_of_the_intact_baseline": threshold["multiple_of_the_intact_baseline"],
        "the_measurement_has_not_been_made": True,
        "conjuncts_unmet": ("binding_stratum_served",),
        "l6_status": "PARTIAL",
        "route_moved": False,
        "closes_l6": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "conjunction_holds": summary["conjunction_holds"],
        "why_it_cannot_close": (
            "binding_stratum_served.met reads SubCompartment's clearance booleans (report 225), "
            "not any comparison of a density against a threshold. And naming a measurable quantity "
            "is not measuring it: invariant 7 closes a route on real data or a rigorous model, and "
            "this is a reduction of what must be measured, not the measurement"
        ),
        "what_remains": (
            "measure the endoneurial fibre areal fraction in infiltrated canine nerve. Below "
            f"{float(threshold['required_fibre_areal_fraction_displaced']):.2%} the cellular arm "
            "is not excluded by this cell's arithmetic; above it, the from-blood cellular route is "
            "refused on magnitude for the first time"
        ),
    }


def what_the_fibre_geometry_does_not_establish() -> tuple[str, ...]:
    """The limits, stated as limits."""
    return (
        (
            "It does not measure the endoneurial target density. It reduces the density to a "
            "fibre areal fraction and names the threshold; the fraction has not been measured in "
            "an infiltrated canine nerve."
        ),
        (
            "It does not measure a tumour cell inside a canine nerve. The cell morphometry is of "
            "seeded lymph-node lymphocytes and the fibre morphometry is of a fracture model's "
            "control arm, so both are transferred across tissue."
        ),
        (
            "It does not establish that a lymphoma cell cannot deform through the endoneurium. "
            "The interstitial argument treats fibres as rigid circles in a plane; confined "
            "migration through deformable tissue is not modelled."
        ),
        (
            "It does not establish the space-conservation identity. Neurolymphomatosis enlarges "
            "the nerve, which breaks it, and the correction runs AGAINST the route."
        ),
        (
            "It does not supply an absolute canine fibre density. PMID 26254046 reports numerical "
            "densities only as percentage differences from its intact group, which is why the "
            "argument is built on a dimensionless identity instead."
        ),
        (
            "It does not revisit report 140's refusal of a per-field target count, and it does not "
            "reopen report 224's sphere-packing ceiling, which it uses as given."
        ),
        (
            "It does not close L6, promote any route, or change the conjunction. "
            "program_closure_summary() is read live and reports 9 closed, L6 PARTIAL, NOT "
            "DURABLE."
        ),
    )
