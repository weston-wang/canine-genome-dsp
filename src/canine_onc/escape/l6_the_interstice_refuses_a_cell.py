"""L6, report 244: what fibre loss must reach before a cell-sized channel exists.

Report 238 (``l6_the_target_density_is_a_fibre_count``) established two numbers and left
them unjoined:

* the largest circle that fits between hexagonally close-packed canine myelinated fibres
  -- ``largest_interstitial_circle_um`` -- which is 0.999 um in the peroneal nerve and
  1.044 um in the tibial, against a canine lymphoma cell of 10.11 um and a nucleus of
  7.15 um; and
* report 237's crossover, re-read there as the endoneurial fibre areal fraction tumour
  must have displaced before a cellular arm's requirement falls within reach: 28.76%.

Report 238 evaluated the interstice **only at intact packing** (displaced fraction zero).
It never asked the question those two numbers together pose: *at the crossover, is there a
channel a cell could move along?* This module answers that, and the answer is not the one
the route needed.

THE GEOMETRY
------------
Fibres are modelled as parallel circular cylinders on a hexagonal lattice. When the fibre
areal fraction falls by ``phi``, the lattice dilates by ``1/sqrt(1 - phi)``: centre spacing
goes from ``d`` to ``s = d / sqrt(1 - phi)``. The inscribed circle of the curvilinear
triangle between three mutually adjacent fibres then has diameter

    pore(phi) = 2 * s / sqrt(3) - d = d * (2 / (sqrt(3) * sqrt(1 - phi)) - 1)

At ``phi = 0`` this is ``d * (2 / sqrt(3) - 1)``, which is **exactly** report 238's
``HEXAGONAL_INTERSTICE_FACTOR`` times ``d``. The reduction is *algebraically* exact;
:func:`the_pore_function_is_continuous_with_report_238` checks it numerically and finds a
residual of 8.9e-16 um, one unit in the last place, because report 238 evaluates
``d * (2 / sqrt(3) - 1)`` while this module evaluates ``2 * s / sqrt(3) - d``. That residual
is ten orders of magnitude below the 0.01 um precision the morphometry is reported to, and
:data:`PORE_CONTINUITY_TOLERANCE_UM` is the tolerance the check uses. That is what licenses
this module: the pore function is not a new assumption, it is the continuous generalisation
of a figure the package already owns, evaluated away from ``phi = 0``.

Inverting it, an object of diameter ``D`` needs

    phi >= 1 - 4 / (3 * (1 + D / d) ** 2)

WHAT THAT GIVES
---------------
Against the measured canine inputs -- fibre diameters 6.46 um (peroneal) and 6.75 um
(tibial) from PMID 26254046 (Varsegova et al., *Morfologiia* / morphometry series, 2015,
5 dogs), and a canine lymphoma cell of 80.3 um^2 and nucleus of 40.2 um^2 from
PMID 25044888 -- intra-endoneurial transit demands that the nerve have lost

* **78.6% to 79.7%** of its fibre areal fraction to admit the whole cell, and
* **68.6% to 70.0%** to admit the bare nucleus, which is the most generous reading
  available, since a migrating cell deforms its cytoplasm but not its nucleus.

At report 237's 28.76% crossover the pore is 2.38 um (peroneal) to 2.48 um (tibial). The
nucleus is short by 2.88x to 3.01x; the whole cell by 4.07x to 4.25x. The largest object
that transits at the crossover is 0.368 fibre diameters -- sub-cellular, smaller than the
nucleus of a lymphocyte -- smaller than the measured canine lymphoma nucleus by a factor of
2.88 to 3.01.

The finding is invariant under the measured spread: :func:`monte_carlo_the_transit_threshold`
draws fibre diameters across the measured SD bracket (0.07, 0.28) and finds no draw in which
the crossover admits even the nucleus.

WHAT THIS DOES **NOT** SHOW -- AND THE DEPENDENCY IT NAMES INSTEAD
------------------------------------------------------------------
Two limits are load-bearing and are stated here rather than buried in the limits list.

1. **Arrival is not migration.** This bounds transit *along* the endoneurium, not entry
   *into* it. An infused effector extravasating across an endoneurial capillary arrives in
   the endoneurium regardless of what the interfibre geometry does; the bound says it
   cannot then migrate to a target deeper than its own diameter. Report 224's
   perfusion-owned arrival is untouched by this module.

2. **Uniform rarefaction is an assumption, and the opposite assumption weakens the
   finding.** The thresholds above hold if fibre loss is spatially uniform. If loss is
   focal, then at the same *mean* displaced fraction some patches are far above it: at
   maximal focality a mean of 28.76% means 28.76% of the cross-section is wholly cleared
   and trivially transitable. The package does not own the spatial statistics of endoneurial
   fibre loss in canine neurolymphomatosis, so this module does **not** refute the infused
   cellular-effector sub-route outright. What it does is convert a mystery into a named
   quantity: the thing that decides intra-endoneurial transit is the **patch structure of
   fibre loss**, and nothing in forty-four reports owns it.

   There is a partial self-consistency argument, recorded in
   :data:`THE_DISPLACED_AREA_IS_OCCUPIED_NOT_VOID` and :func:`focal_loss_is_the_unowned_dependency`,
   and it is not decisive: cleared area is cleared *because tumour occupies it*, so focality
   relocates the barrier from fibre geometry to tumour packing rather than abolishing it --
   which is precisely report 240's suspension-versus-packed-sheet mechanism. But a deformable
   cell migrates through packed cells more readily than through myelinated fibre bundles, so
   the relocated barrier is a lower one. The direction is honest; the magnitude is unowned.

WHAT IT DOES TO REPORT 223
--------------------------
Report 223 (``l6_endoneurial_migration_refutation``) refuted the from-CSF axial route to distal
endoneurium on random-walk displacement and chemokine gradient length scale, and named exactly
one unowned quantity as "what stands between this cell and a closed refutation": proximo-distal
endoneurial bulk flow, pivoting at 0.298 mm/h over 150 mm. A steric bound acts on convection and
crawling alike -- fluid at any velocity cannot carry a body through an aperture smaller than the
body. At the crossover the aperture is 2.38-2.48 um and the nucleus is 7.15 um, so bulk flow
velocity is no longer sufficient on its own. Report 223's pivot becomes a conjunction of two
terms, and :func:`the_convective_pivot_is_narrowed` bounds the second. This does not withdraw
report 223 and does not close its cell; it removes the rescue that was available to it, subject
to the same uniformity condition as everything else here.

WHAT IT DOES FOR THE PROGRAMME
------------------------------
It closes nothing. :func:`decide_transit_geometry` reports the programme verdict unchanged:
NOT DURABLE, L6 PARTIAL, nine routes closed, none open. It makes L6 harder, for the fourth
consecutive report, and it gives reports 203 and 207 a mechanistic reason for their failure
to own an engagement fraction and an expansion duration: both price a mechanism whose
feasibility turns on a geometric quantity neither of them measured.

Credit: the fibre morphometry, the interstice factor, the cell and nuclear areas and the
crossover are all report 237's and report 238's, ported here unchanged; see
``docs/CANINE_ONC_ESCAPE_STATUS.md``.

Assumptions and limits: :func:`what_the_transit_geometry_does_not_establish`.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_endoneurial_migration_refutation import (
    PATH_LENGTH_MM,
    the_convective_pivot,
)
from canine_onc.escape.l6_the_assay_that_would_own_it_saturates_first import (
    CANINE_LYMPHOMA_CELL_AREA_UM2,
    CANINE_LYMPHOMA_NUCLEAR_AREA_UM2,
    HEXAGONAL_MONOLAYER_PACKING_FRACTION,
    equivalent_diameter_um,
    the_crossover_density_fraction,
)
from canine_onc.escape.l6_the_target_density_is_a_fibre_count import (
    CANINE_FIBRE_DIAMETER_SD_UM,
    CANINE_PERONEAL_FIBRE_DIAMETER_UM,
    CANINE_TIBIAL_FIBRE_DIAMETER_UM,
    HEXAGONAL_INTERSTICE_FACTOR,
    INTACT_DEGENERATED_FIBRE_FRACTION,
    largest_interstitial_circle_um,
)
from canine_onc.escape.lymphoma_closure_program import program_closure_summary

__all__ = [
    "ARRIVAL_IS_NOT_MIGRATION",
    "FOCAL_LOSS_IS_THE_UNOWNED_DEPENDENCY",
    "GROWTH_MAKES_ITS_OWN_ROOM_AND_MIGRATION_DOES_NOT",
    "PORE_CONTINUITY_TOLERANCE_UM",
    "THE_CROSSOVER_DOES_NOT_OPEN_A_CELL_SIZED_CHANNEL",
    "THE_DISPLACED_AREA_IS_OCCUPIED_NOT_VOID",
    "THE_GEOMETRY_REFUTES_NOTHING_IT_NAMES_A_QUANTITY",
    "THE_LIMITING_DIMENSION_IS_THE_NUCLEUS",
    "THE_PIVOT_REPORT_223_NAMED_IS_NOW_A_CONJUNCTION",
    "THE_PORE_IS_THE_INTERSTICE_AT_A_DILATED_LATTICE",
    "TransitThreshold",
    "arrival_is_not_migration",
    "decide_transit_geometry",
    "displaced_fraction_required",
    "focal_loss_is_the_unowned_dependency",
    "interstice_claim",
    "interstitial_pore_um",
    "monte_carlo_the_transit_threshold",
    "the_convective_pivot_is_narrowed",
    "the_crossover_does_not_open_a_cell_sized_channel",
    "the_largest_object_that_transits_at_the_crossover",
    "the_pore_function_is_continuous_with_report_238",
    "transit_threshold",
    "what_the_transit_geometry_does_not_establish",
    "which_cellular_routes_survive_the_geometry",
    "why_a_tumour_is_there_and_an_effector_cannot_follow",
]

# ---------------------------------------------------------------------------
# Prose anchors. None of these names matches ``kind_agreement_audit.KIND_PATTERNS``;
# report 239's prose-typing defect class is not extended here.
# ---------------------------------------------------------------------------

#: Tolerance for the report-238 continuity check, in um. The two expressions are algebraically
#: identical and differ only in floating-point evaluation order; the observed residual is
#: 8.9e-16 um against morphometry reported to 0.01 um.
PORE_CONTINUITY_TOLERANCE_UM: float = 1e-12

#: Why the pore function is a generalisation and not a new assumption.
THE_PORE_IS_THE_INTERSTICE_AT_A_DILATED_LATTICE: str = (
    "pore(phi) = d * (2 / (sqrt(3) * sqrt(1 - phi)) - 1) is report 238's interstitial circle "
    "evaluated on a lattice dilated by 1/sqrt(1 - phi). At phi = 0 it reduces algebraically to "
    "report 238's HEXAGONAL_INTERSTICE_FACTOR * d; the two are evaluated differently, so the "
    "numerical residual is one unit in the last place, 8.9e-16 um, which is checked rather than "
    "assumed."
)

#: The central negative finding.
THE_CROSSOVER_DOES_NOT_OPEN_A_CELL_SIZED_CHANNEL: str = (
    "At report 237's 28.76% displaced fibre areal fraction the interfibre pore is 2.38-2.48 um. "
    "A canine lymphoma nucleus is 7.15 um and the whole cell 10.11 um, so the crossover is "
    "short of admitting even the nucleus by 2.88-3.01x. Uniform fibre loss would have to reach "
    "68.6-70.0% to admit a nucleus and 78.6-79.7% to admit a cell."
)

#: The scope limit that keeps this away from report 224.
ARRIVAL_IS_NOT_MIGRATION: str = (
    "This bounds transit ALONG the endoneurium, not entry INTO it. An infused effector still "
    "extravasates across the endoneurial capillary wall at whatever rate report 224's perfusion "
    "model gives; the bound is on how far it can then move. Nothing here revises arrival."
)

#: Why the tumour is there and an infused effector cannot follow it in.
GROWTH_MAKES_ITS_OWN_ROOM_AND_MIGRATION_DOES_NOT: str = (
    "A proliferating infiltrate makes its own room: each division displaces fibre over days to "
    "weeks, and the displaced fraction IS the tumour's own occupancy. An infused effector has to "
    "traverse pre-existing space within its circulating lifetime. The asymmetry is kinetic, not "
    "geometric, and it is why the presence of tumour in the endoneurium is not evidence that an "
    "effector can reach it."
)

#: The most generous dimension available, and why it is the right one to use.
THE_LIMITING_DIMENSION_IS_THE_NUCLEUS: str = (
    "A migrating leukocyte deforms its cytoplasm far more readily than its nucleus, and nuclear "
    "deformation is the established rate-limiting step for transit through constrictions. This "
    "module does not survey that literature and does not claim it is without exception. Taking "
    "the 7.15 um nucleus rather than the "
    "10.11 um cell is therefore the assumption most favourable to the route, and the finding is "
    "reported at that assumption."
)

#: The partial self-consistency argument against focality, stated as partial.
THE_DISPLACED_AREA_IS_OCCUPIED_NOT_VOID: str = (
    "Displaced fibre area is displaced BY something. A patch at high local phi is a patch full of "
    "tumour, not a void, so focal loss relocates the barrier from fibre geometry to tumour packing "
    "-- report 240's suspension-versus-packed-sheet mechanism -- rather than abolishing it. This "
    "is a direction, not a magnitude: a deformable cell transits packed cells more readily than "
    "myelinated fibre bundles, so the relocated barrier is lower, by an amount nothing owns."
)

#: What this module actually delivers, said plainly.
THE_GEOMETRY_REFUTES_NOTHING_IT_NAMES_A_QUANTITY: str = (
    "Under uniform rarefaction the infused cellular-effector sub-route is geometrically excluded "
    "at report 237's crossover. Under focal loss it is not. The package owns neither the higher "
    "mean displacement nor the patch structure, so this module refutes no sub-route and closes no "
    "route. It names the quantity that decides the matter: the spatial patch structure of "
    "endoneurial fibre loss in canine neurolymphomatosis."
)

#: The named dependency, kept beside the finding it limits.
FOCAL_LOSS_IS_THE_UNOWNED_DEPENDENCY: str = (
    "At maximal focality a mean displaced fraction of 28.76% means 28.76% of the cross-section is "
    "wholly cleared and trivially transitable. At zero focality nothing above 2.48 um transits. "
    "The true answer lies between, at a position set by a spatial statistic the package has never "
    "measured and this module does not invent."
)

#: What this does to report 223's one unowned term.
THE_PIVOT_REPORT_223_NAMED_IS_NOW_A_CONJUNCTION: str = (
    "Report 223 refuted axial migration from CSF to distal endoneurium and named ONE unowned "
    "quantity as the sole thing standing between that cell and a closed refutation: proximo-distal "
    "endoneurial bulk flow, pivoting at 0.298 mm/h over 150 mm. Convection carries a cell only "
    "through a channel the cell fits. At report 237's crossover the channel is 2.38-2.48 um and "
    "the nucleus is 7.15 um, so under uniform rarefaction no bulk flow velocity whatever rescues "
    "the route. The pivot is therefore no longer one quantity but a conjunction of two, and this "
    "module bounds the second."
)


# ---------------------------------------------------------------------------
# The geometry.
# ---------------------------------------------------------------------------


def interstitial_pore_um(displaced_fraction: float, fibre_diameter_um: float) -> float:
    """Diameter of the largest circle fitting between fibres whose areal fraction fell by phi.

    The continuous generalisation of report 238's ``largest_interstitial_circle_um``, which is
    this function at ``displaced_fraction == 0.0``.
    """
    if fibre_diameter_um <= 0.0:
        raise ValueError("a diameter is positive")
    if not 0.0 <= displaced_fraction < 1.0:
        raise ValueError(
            "a displaced areal fraction lies in [0, 1); at 1.0 no fibre remains and the pore is "
            f"unbounded: {displaced_fraction!r}"
        )
    spacing = fibre_diameter_um / math.sqrt(1.0 - displaced_fraction)
    return 2.0 * spacing / math.sqrt(3.0) - fibre_diameter_um


def displaced_fraction_required(object_um: float, fibre_diameter_um: float) -> float:
    """Fibre areal fraction that must be displaced before an object of this diameter transits.

    Clamped at zero. An object no larger than the intact interstice --
    ``HEXAGONAL_INTERSTICE_FACTOR * fibre_diameter_um``, which is 0.999 um in the peroneal nerve
    and 1.044 um in the tibial -- already fits and requires no displacement at all; the unclamped
    expression goes negative there, which is not a fraction. Antibodies, virions and liposomes all
    sit in that regime, which is why the molecular-penetration modules and not this one bound them.
    Because of the clamp the function inverts :func:`interstitial_pore_um` only for objects strictly
    larger than the intact interstice.
    """
    if object_um <= 0.0 or fibre_diameter_um <= 0.0:
        raise ValueError("diameters are positive")
    return max(0.0, 1.0 - 4.0 / (3.0 * (1.0 + object_um / fibre_diameter_um) ** 2))


def the_pore_function_is_continuous_with_report_238() -> dict[str, object]:
    """Assert that the pore function reduces to report 238's interstice at zero displacement."""
    rows: list[dict[str, object]] = []
    for nerve, diameter in (
        ("peroneal", CANINE_PERONEAL_FIBRE_DIAMETER_UM),
        ("tibial", CANINE_TIBIAL_FIBRE_DIAMETER_UM),
    ):
        here = interstitial_pore_um(0.0, diameter)
        report_238 = largest_interstitial_circle_um(diameter)
        rows.append(
            {
                "nerve": nerve,
                "fibre_diameter_um": diameter,
                "pore_at_zero_displacement_um": here,
                "report_238_interstice_um": report_238,
                "residual_um": abs(here - report_238),
                "agrees_within_tolerance": abs(here - report_238) <= PORE_CONTINUITY_TOLERANCE_UM,
                "identical_to_the_bit": here == report_238,
            }
        )
    return {
        "rows": tuple(rows),
        "n_rows": len(rows),
        "every_row_agrees": all(bool(r["agrees_within_tolerance"]) for r in rows),
        "every_row_is_identical_to_the_bit": all(bool(r["identical_to_the_bit"]) for r in rows),
        "largest_residual_um": max(float(r["residual_um"]) for r in rows),
        "tolerance_um": PORE_CONTINUITY_TOLERANCE_UM,
        "report_238_factor": HEXAGONAL_INTERSTICE_FACTOR,
        "the_generalisation": THE_PORE_IS_THE_INTERSTICE_AT_A_DILATED_LATTICE,
        "statement": (
            "The pore function is report 238's own interstice, evaluated away from zero. The "
            "reduction is algebraically exact and numerically agrees in both measured nerves to "
            "one unit in the last place -- ten orders of magnitude below the 0.01 um precision the "
            "morphometry is reported to -- so using it off zero adds no assumption beyond lattice "
            "dilation."
        ),
    }


@dataclass(frozen=True, slots=True)
class TransitThreshold:
    """What one measured canine nerve demands before a lymphoma-cell-sized object can transit."""

    nerve: str
    fibre_diameter_um: float
    cell_diameter_um: float
    nuclear_diameter_um: float
    displaced_for_cell: float
    displaced_for_nucleus: float
    crossover_displaced: float
    pore_at_crossover_um: float

    def __post_init__(self) -> None:
        if not self.nerve.strip():
            raise ValueError("a nerve is named")
        if self.fibre_diameter_um <= 0.0 or self.cell_diameter_um <= 0.0:
            raise ValueError("diameters are positive")
        if self.nuclear_diameter_um > self.cell_diameter_um:
            raise ValueError("a nucleus cannot exceed its own cell")
        if not self.displaced_for_nucleus <= self.displaced_for_cell:
            raise ValueError(
                "the nucleus is the smaller object and must require the smaller displacement; "
                f"got nucleus {self.displaced_for_nucleus!r} > cell {self.displaced_for_cell!r}"
            )

    @property
    def nucleus_short_by(self) -> float:
        """Factor by which the nucleus exceeds the pore available at the crossover."""
        return self.nuclear_diameter_um / self.pore_at_crossover_um

    @property
    def cell_short_by(self) -> float:
        """Factor by which the whole cell exceeds the pore available at the crossover."""
        return self.cell_diameter_um / self.pore_at_crossover_um

    @property
    def the_crossover_admits_a_nucleus(self) -> bool:
        """Whether report 237's crossover opens a channel the limiting dimension could use."""
        return self.nuclear_diameter_um <= self.pore_at_crossover_um

    @property
    def the_crossover_admits_a_cell(self) -> bool:
        """Whether report 237's crossover opens a channel the whole cell could use."""
        return self.cell_diameter_um <= self.pore_at_crossover_um

    @property
    def how_much_further_than_the_crossover(self) -> float:
        """Multiple of the crossover that uniform loss must reach to admit the nucleus."""
        return self.displaced_for_nucleus / self.crossover_displaced


def transit_threshold(nerve: str = "peroneal") -> TransitThreshold:
    """Build the transit threshold for one measured canine nerve."""
    diameters = {
        "peroneal": CANINE_PERONEAL_FIBRE_DIAMETER_UM,
        "tibial": CANINE_TIBIAL_FIBRE_DIAMETER_UM,
    }
    if nerve not in diameters:
        raise ValueError(f"nerve must be one of {sorted(diameters)}: {nerve!r}")
    fibre = diameters[nerve]
    cell = equivalent_diameter_um(CANINE_LYMPHOMA_CELL_AREA_UM2)
    nucleus = equivalent_diameter_um(CANINE_LYMPHOMA_NUCLEAR_AREA_UM2)
    crossover = float(
        the_crossover_density_fraction()["crossover_density_fraction_of_the_packing_ceiling"]
    )
    return TransitThreshold(
        nerve=nerve,
        fibre_diameter_um=fibre,
        cell_diameter_um=cell,
        nuclear_diameter_um=nucleus,
        displaced_for_cell=displaced_fraction_required(cell, fibre),
        displaced_for_nucleus=displaced_fraction_required(nucleus, fibre),
        crossover_displaced=crossover,
        pore_at_crossover_um=interstitial_pore_um(crossover, fibre),
    )


def the_crossover_does_not_open_a_cell_sized_channel() -> dict[str, object]:
    """The central finding, over both measured nerves."""
    rows = tuple(transit_threshold(nerve) for nerve in ("peroneal", "tibial"))
    intact_lo = min(INTACT_DEGENERATED_FIBRE_FRACTION.values())
    intact_hi = max(INTACT_DEGENERATED_FIBRE_FRACTION.values())
    return {
        "nerves": tuple(r.nerve for r in rows),
        "crossover_displaced": rows[0].crossover_displaced,
        "displaced_for_nucleus_bracket": (
            min(r.displaced_for_nucleus for r in rows),
            max(r.displaced_for_nucleus for r in rows),
        ),
        "displaced_for_cell_bracket": (
            min(r.displaced_for_cell for r in rows),
            max(r.displaced_for_cell for r in rows),
        ),
        "pore_at_crossover_um_bracket": (
            min(r.pore_at_crossover_um for r in rows),
            max(r.pore_at_crossover_um for r in rows),
        ),
        "nucleus_short_by_bracket": (
            min(r.nucleus_short_by for r in rows),
            max(r.nucleus_short_by for r in rows),
        ),
        "cell_short_by_bracket": (
            min(r.cell_short_by for r in rows),
            max(r.cell_short_by for r in rows),
        ),
        "how_much_further_than_the_crossover_bracket": (
            min(r.how_much_further_than_the_crossover for r in rows),
            max(r.how_much_further_than_the_crossover for r in rows),
        ),
        "any_nerve_admits_a_nucleus_at_the_crossover": any(
            r.the_crossover_admits_a_nucleus for r in rows
        ),
        "any_nerve_admits_a_cell_at_the_crossover": any(r.the_crossover_admits_a_cell for r in rows),
        "intact_degenerated_fraction_bracket": (intact_lo, intact_hi),
        "the_limiting_dimension": THE_LIMITING_DIMENSION_IS_THE_NUCLEUS,
        "statement": THE_CROSSOVER_DOES_NOT_OPEN_A_CELL_SIZED_CHANNEL,
    }


def the_largest_object_that_transits_at_the_crossover() -> dict[str, object]:
    """What size of body the crossover actually admits, in absolute and relative terms."""
    rows = tuple(transit_threshold(nerve) for nerve in ("peroneal", "tibial"))
    in_fibre_diameters = tuple(r.pore_at_crossover_um / r.fibre_diameter_um for r in rows)
    return {
        "pore_um": tuple(r.pore_at_crossover_um for r in rows),
        "pore_in_fibre_diameters": in_fibre_diameters,
        "the_ratio_is_nerve_independent": (
            abs(in_fibre_diameters[0] - in_fibre_diameters[1]) < 1e-12
        ),
        "nuclear_diameter_um": rows[0].nuclear_diameter_um,
        "cell_diameter_um": rows[0].cell_diameter_um,
        "statement": (
            f"At the crossover the admissible body is {in_fibre_diameters[0]:.6f} fibre diameters, "
            f"{rows[0].pore_at_crossover_um:.4f}-{rows[1].pore_at_crossover_um:.4f} um. That is "
            "sub-cellular: below the measured canine lymphoma nucleus by 2.88-3.01x, and in the size "
            "class of a virion, a liposome or an antibody-sized molecule -- which is exactly the "
            "class of agent the package's molecular-penetration modules already price."
        ),
    }


def monte_carlo_the_transit_threshold(*, n: int = 20_000, seed: int = 0) -> dict[str, object]:
    """Draw fibre diameters across the measured SD bracket; ask whether any draw lets a cell in.

    Only the fibre diameter is drawn, because only the fibre diameter has a measured spread
    (PMID 26254046's ``CANINE_FIBRE_DIAMETER_SD_UM``). The cell and nuclear dimensions are held
    at their measured central values: the package does not own their dispersion, and inventing
    one would be fabrication. The sensitivity that matters is handled instead by the worst case
    below, which pushes the fibre diameter three SD up -- larger fibres give larger pores, so
    that is the tail favourable to the route.
    """
    if n <= 0:
        raise ValueError("n is positive")
    rng = random.Random(seed)
    sd_lo, sd_hi = CANINE_FIBRE_DIAMETER_SD_UM
    nucleus = equivalent_diameter_um(CANINE_LYMPHOMA_NUCLEAR_AREA_UM2)
    cell = equivalent_diameter_um(CANINE_LYMPHOMA_CELL_AREA_UM2)
    crossover = float(
        the_crossover_density_fraction()["crossover_density_fraction_of_the_packing_ceiling"]
    )
    means = (CANINE_PERONEAL_FIBRE_DIAMETER_UM, CANINE_TIBIAL_FIBRE_DIAMETER_UM)
    pores: list[float] = []
    admits_nucleus = 0
    admits_cell = 0
    for _ in range(n):
        mean = rng.choice(means)
        sd = rng.uniform(sd_lo, sd_hi)
        diameter = rng.gauss(mean, sd)
        if diameter <= 0.0:
            continue
        pore = interstitial_pore_um(crossover, diameter)
        pores.append(pore)
        if nucleus <= pore:
            admits_nucleus += 1
        if cell <= pore:
            admits_cell += 1
    pores.sort()
    worst_case_diameter = max(means) + 3.0 * sd_hi
    worst_case_pore = interstitial_pore_um(crossover, worst_case_diameter)
    return {
        "n_samples": len(pores),
        "fraction_admitting_a_nucleus": admits_nucleus / len(pores),
        "fraction_admitting_a_cell": admits_cell / len(pores),
        "pore_um_p05": pores[int(0.05 * len(pores))],
        "pore_um_median": pores[len(pores) // 2],
        "pore_um_p95": pores[int(0.95 * len(pores))],
        "pore_um_max": pores[-1],
        "nuclear_diameter_um": nucleus,
        "worst_case_fibre_diameter_um": worst_case_diameter,
        "worst_case_pore_um": worst_case_pore,
        "worst_case_admits_a_nucleus": nucleus <= worst_case_pore,
        "worst_case_nucleus_short_by": nucleus / worst_case_pore,
        "the_finding_is_invariant": admits_nucleus == 0 and nucleus > worst_case_pore,
        "statement": (
            "Across the measured fibre-diameter spread no draw opens a channel the nucleus could "
            "use, and pushing the diameter three SD above the larger nerve's mean -- the tail that "
            "favours the route -- still leaves the nucleus short. Under uniform rarefaction the "
            "conclusion does not depend on where in the measured spread the nerve sits."
        ),
    }


def focal_loss_is_the_unowned_dependency() -> dict[str, object]:
    """The limit that runs the other way, quantified rather than waved at.

    Uniform rarefaction is an assumption. Its opposite -- maximally focal loss -- makes the
    geometric barrier vanish over a fraction of the section equal to the mean displaced fraction.
    This function states both ends and refuses to pick between them, because the spatial statistic
    that would pick is not owned.
    """
    finding = the_crossover_does_not_open_a_cell_sized_channel()
    crossover = float(finding["crossover_displaced"])
    nucleus_lo, nucleus_hi = finding["displaced_for_nucleus_bracket"]  # type: ignore[misc]
    return {
        "mean_displaced_at_the_crossover": crossover,
        "uniform_requirement_bracket": (nucleus_lo, nucleus_hi),
        "cleared_cross_section_at_maximal_focality": crossover,
        "fraction_of_the_section_transitable_if_loss_were_maximally_focal": crossover,
        "the_two_ends_differ_by": float(nucleus_hi) / crossover,
        "the_package_owns_the_spatial_statistic": False,
        "what_would_own_it": (
            "a nearest-neighbour or pair-correlation analysis of residual myelinated fibres in "
            "canine neurolymphomatosis sections -- the archive of PMID 36899719 holds 13 graded "
            "canine cases, and PMID 27511313 holds canine endoneurial morphometry; neither has "
            "been read for spatial structure, and neither was collected for it"
        ),
        "the_partial_counter_argument": THE_DISPLACED_AREA_IS_OCCUPIED_NOT_VOID,
        "the_counter_argument_is_not_decisive": True,
        "statement": FOCAL_LOSS_IS_THE_UNOWNED_DEPENDENCY,
    }


def arrival_is_not_migration() -> dict[str, object]:
    """Keep this module off report 224's territory, explicitly."""
    return {
        "what_is_bounded": "transit along the endoneurium, after extravasation",
        "what_is_not_bounded": "extravasation across the endoneurial capillary wall",
        "report_224_is_revised": False,
        "the_depth_that_matters": (
            "the bound bites only for a target deeper than one cell diameter from the vessel the "
            "effector left; an effector that extravasates adjacent to its target is unaffected"
        ),
        "why_that_is_not_a_rescue": (
            "a contact-dependent effector must find its target, and a randomly placed "
            "extravasation site adjacent to a target is a coincidence whose frequency is report "
            "203's unowned engagement fraction -- the very quantity this geometry explains the "
            "difficulty of owning"
        ),
        "statement": ARRIVAL_IS_NOT_MIGRATION,
    }


def why_a_tumour_is_there_and_an_effector_cannot_follow() -> dict[str, object]:
    """The kinetic asymmetry that reconciles the geometry with the disease existing at all."""
    return {
        "the_apparent_contradiction": (
            "neurolymphomatosis exists, so lymphoid cells plainly do occupy the canine "
            "endoneurium; a geometry that forbids cellular transit looks refuted by the disease"
        ),
        "the_resolution": GROWTH_MAKES_ITS_OWN_ROOM_AND_MIGRATION_DOES_NOT,
        "tumour_timescale": "days to weeks of division, with displacement as the product",
        "effector_timescale": "hours of circulating lifetime, with displacement as a prerequisite",
        "the_displaced_fraction_is_the_tumour_occupancy": True,
        "the_asymmetry_is_kinetic_not_geometric": True,
        "statement": (
            "The disease does not refute the geometry; it instantiates it. The infiltrate's own "
            "occupancy IS the displaced fraction, produced over the weeks it took to divide. An "
            "infused effector inherits that geometry and must cross it within a circulating "
            "lifetime, without the option of making room."
        ),
    }


def which_cellular_routes_survive_the_geometry() -> dict[str, object]:
    """Which effector classes the uniform-rarefaction bound excludes, and which it does not."""
    rows = (
        {
            "route": "infused T cell, CAR-T or tandem CD19/CD20 effector",
            "must_migrate_intra_endoneurially": True,
            "excluded_under_uniform_rarefaction": True,
            "why": (
                "arrives by extravasation, then must reach a target at arbitrary endoneurial depth "
                "through a 2.4-2.5 um pore with a 7.15 um nucleus"
            ),
        },
        {
            "route": "infused NK cell",
            "must_migrate_intra_endoneurially": True,
            "excluded_under_uniform_rarefaction": True,
            "why": "same geometry; NK nuclei are not smaller than the modelled 7.15 um",
        },
        {
            "route": "resident endoneurial macrophage plus an opsonin",
            "must_migrate_intra_endoneurially": False,
            "excluded_under_uniform_rarefaction": False,
            "why": (
                "already resident in the endoneurium, so it does not have to cross the lattice to "
                "get there; it needs an opsonin small enough to perfuse, which is the CD47/SIRPa "
                "axis the package already prices"
            ),
        },
        {
            "route": "antibody, small molecule, virion or other sub-cellular agent",
            "must_migrate_intra_endoneurially": False,
            "excluded_under_uniform_rarefaction": False,
            "why": (
                "below the 2.4-2.5 um pore the crossover admits; bounded by the molecular "
                "penetration modules, not by this one"
            ),
        },
    )
    survivors = tuple(r["route"] for r in rows if not r["excluded_under_uniform_rarefaction"])
    return {
        "rows": rows,
        "n_routes": len(rows),
        "n_excluded_under_uniform_rarefaction": sum(
            1 for r in rows if r["excluded_under_uniform_rarefaction"]
        ),
        "survivors": survivors,
        "the_exclusion_is_conditional": True,
        "the_condition": FOCAL_LOSS_IS_THE_UNOWNED_DEPENDENCY,
        "statement": (
            "Under uniform rarefaction the geometry sorts cellular arms by whether they must "
            "cross the lattice. Infused effectors must; resident phagocytes and sub-cellular "
            "agents need not. That leaves the resident macrophage plus an opsonin as the only "
            "cellular route the bound does not touch -- and the bound is conditional, so even "
            "the excluded arms are excluded only if loss is spatially uniform."
        ),
    }


def interstice_claim() -> Claim:
    """The claim this module adds to the ledger. It is a bound, not a closure."""
    return Claim(
        name="l6_endoneurial_transit_geometry",
        statement=(
            "Under uniform rarefaction of a hexagonal fibre lattice, intra-endoneurial transit of "
            "a canine lymphoma cell requires 78.6-79.7% of the fibre areal fraction to have been "
            "displaced, or 68.6-70.0% taking the nucleus as the limiting dimension. Report 237's "
            "28.76% crossover opens a 2.38-2.48 um pore and admits neither. The bound is "
            "conditional on spatial uniformity, a statistic the package does not own."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 244 from report 238's measured canine fibre morphometry "
                "(PMID 26254046), report 238's cell and nuclear areas (PMID 25044888) and report "
                "237's crossover; the pore function reduces identically to report 238's "
                "HEXAGONAL_INTERSTICE_FACTOR at zero displacement"
            ),
            note=(
                "A bound on migration, not on arrival. It closes no route and refutes no "
                "sub-route: see THE_GEOMETRY_REFUTES_NOTHING_IT_NAMES_A_QUANTITY."
            ),
            scope="population",
            stipulated_inputs=(
                ("fibres are parallel circular cylinders on a hexagonal lattice; real endoneurial "
                "fibres vary in diameter and are not perfectly ordered"),
                ("fibre loss is uniform rarefaction preserving the lattice; focal loss opens larger "
                "local channels at the same mean displaced fraction and is the named unowned "
                "dependency"),
                ("the migrating cell is an incompressible sphere of its measured equivalent "
                "diameter, with the nucleus taken as the limiting rigid body in the generous case"),
            ),
        ),
        load_bearing=True,
        tags=("L6", "report_244", "geometry", "bound_not_closure"),
    )


def what_the_transit_geometry_does_not_establish() -> tuple[str, ...]:
    """Honest limits. The second entry is the one that decides whether the bound means anything."""
    return (
        "It does not close L6 and does not move any route. The programme verdict is unchanged.",
        ("It assumes spatially uniform fibre loss. Under maximally focal loss a mean displaced "
        "fraction of 28.76% leaves 28.76% of the cross-section wholly cleared, and the geometric "
        "barrier vanishes there. The spatial statistic that decides between these is not owned by "
        "the package and is not invented here."),
        ("It models fibres as a perfect hexagonal lattice of identical cylinders. A real nerve is "
        "polydisperse and fascicular; polydispersity alone opens larger pores at a given mean "
        "displaced fraction than this model allows."),
        ("It takes the migrating cell as an incompressible sphere. Confined migration through "
        "sub-nuclear pores is documented in other tissues at the cost of nuclear envelope rupture; "
        "whether a canine lymphoma cell can do so, and at what cost, is not addressed."),
        ("It says nothing about extravasation. Report 224's arrival model is untouched, and an "
        "effector that extravasates adjacent to its target is outside the bound."),
        ("The cell and nuclear dimensions are held at measured central values because their "
        "dispersion is not owned; only the fibre diameter is drawn in the Monte Carlo."),
        ("It does not read the spatial structure available in PMID 36899719's or PMID 27511313's "
        "archives. That reading is the next step and is recorded on the roadmap."),
    )


def the_convective_pivot_is_narrowed() -> dict[str, object]:
    """What this bound does to report 223's single unowned quantity.

    Report 223 (``l6_endoneurial_migration_refutation``) refuted the from-CSF axial route on
    random-walk displacement and chemokine gradient length scale, and named endoneurial bulk flow
    as the one term that could reopen it. A steric bound acts on convection and crawling alike:
    fluid moving at any velocity cannot carry a body through an aperture smaller than the body.
    """
    pivot = the_convective_pivot()
    finding = the_crossover_does_not_open_a_cell_sized_channel()
    pore_lo, pore_hi = finding["pore_at_crossover_um_bracket"]  # type: ignore[misc]
    nucleus = equivalent_diameter_um(CANINE_LYMPHOMA_NUCLEAR_AREA_UM2)
    return {
        "report_223_pivot_statement": pivot["statement"],
        "report_223_quantity": pivot["the_quantity"],
        "report_223_owned_by_this_package": pivot["owned_by_this_package"],
        "path_length_mm": PATH_LENGTH_MM,
        "pore_at_crossover_um_bracket": (pore_lo, pore_hi),
        "nuclear_diameter_um": nucleus,
        "convection_requires_a_patent_channel": True,
        "the_channel_is_patent_at_the_crossover": nucleus <= float(pore_hi),
        "velocity_sufficient_alone": False,
        "the_pivot_is_now_a_conjunction": True,
        "the_second_conjunct": (
            "local channel patency, which under uniform rarefaction requires 68.6-70.0% of the "
            "fibre areal fraction to have been displaced against the crossover's 28.76%"
        ),
        "this_does_not_withdraw_report_223": True,
        "the_shared_condition": FOCAL_LOSS_IS_THE_UNOWNED_DEPENDENCY,
        "statement": THE_PIVOT_REPORT_223_NAMED_IS_NOW_A_CONJUNCTION,
    }


def decide_transit_geometry() -> dict[str, object]:
    """Report what this module changes about the programme: nothing, and say so."""
    summary = program_closure_summary()
    continuity = the_pore_function_is_continuous_with_report_238()
    finding = the_crossover_does_not_open_a_cell_sized_channel()
    focal = focal_loss_is_the_unowned_dependency()
    survivors = which_cellular_routes_survive_the_geometry()
    narrowed = the_convective_pivot_is_narrowed()
    return {
        "program_verdict": summary["verdict"],
        "closed": summary["closed"],
        "partial": summary["partial"],
        "open": summary["open"],
        "n_closed": len(summary["closed"]),  # type: ignore[arg-type]
        "n_open": len(summary["open"]),  # type: ignore[arg-type]
        "the_pore_function_is_sound": continuity["every_row_agrees"],
        "the_crossover_admits_a_nucleus": finding["any_nerve_admits_a_nucleus_at_the_crossover"],
        "uniform_requirement_bracket": finding["displaced_for_nucleus_bracket"],
        "the_bound_is_conditional": focal["the_package_owns_the_spatial_statistic"] is False,
        "cellular_routes_not_excluded": survivors["survivors"],
        "report_223_pivot_is_now_a_conjunction": narrowed["the_pivot_is_now_a_conjunction"],
        "anything_closed_here": False,
        "l6_is_harder_not_easier": True,
        "packing_ceiling_used_by_report_237": HEXAGONAL_MONOLAYER_PACKING_FRACTION,
        "what_it_delivers": THE_GEOMETRY_REFUTES_NOTHING_IT_NAMES_A_QUANTITY,
        "limits": what_the_transit_geometry_does_not_establish(),
        "statement": (
            f"Programme verdict {summary['verdict']}: {len(summary['closed'])} routes closed, "  # type: ignore[arg-type]
            f"{summary['partial']} partial, {len(summary['open'])} open. Report 244 closes "  # type: ignore[arg-type]
            "nothing. It shows that report 237's crossover does not open a channel a canine "
            "lymphoma cell could migrate along under uniform fibre loss, explains mechanistically "
            "why reports 203 and 207 could not own their quantities, and names the spatial "
            "statistic that decides whether the exclusion holds at all."
        ),
    }
