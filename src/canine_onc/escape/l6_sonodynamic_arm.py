"""L6, report 139: the sonodynamic arm, modelled; the verdict turns on an unowned denominator.

Report 138 named this sub-class, left it OPEN, and said pricing it would need a mechanistic model
rather than a transferred number. This module builds the model.

Why this arm is structurally unlike every arm before it
-------------------------------------------------------
Every L6 arm refused so far had a reach that was either a *dose budget* (how many fractions normal
tissue tolerates) or a *geometry* (how far an agent travels, or how far a placed source reaches).
This arm's reach is the product of two quantities, neither of which is either:

* the sonosensitiser's accumulation, which is **pharmacological** -- in the porcine study's own
  words, "[t]umor-specificity of the treatment is achieved by the selective extravasation and
  accumulation of sonosensitizers in the tumor-bearing regions" (PMID 34235081);
* the acoustic field, which is **steerable** under image guidance, as report 136 established in
  dogs.

And the effect is not confined to the focal volume. In a mouse glioma model, 5-aminolevulinic-acid
sonodynamic therapy with high-intensity focused ultrasound "produced mainly necrosis of the tumor
tissue in the focus area and induced apoptosis of the tumor cells in the **perifocus area** around
the target of the HIFU-irradiated field", while "[n]ormal brain tissue around the ultrasonic
irradiation field ... remained intact" (PMID 29350596). The authors state the consequence directly:
the modality may treat "not only ... a tumor mass but also ... infiltrating tumor cells".

The mechanism is established by ablation, not by assertion: the effect is reactive-oxygen-species
dependent, and pretreatment with the radical scavenger edaravone "completely eliminated the
cytotoxic effects" (PMID 29350596). That is a named mechanism with its own falsification test
already performed. The same combination at 220 kHz through a transcranial MRI-guided device
suppressed proliferation, invasion and angiogenesis in rat F98 glioma in vivo "while causing
minimal damage to normal brain tissue" (PMID 30522817).

The nearest tissue there is
---------------------------
No study treats canine neurolymphomatosis. The nearest tissue in the literature is a peripheral
nerve sheath tumour, and there is a phase I clinical trial: topical aminolevulinic acid on
cutaneous neurofibromas in neurofibromatosis type 1 (PMID 33470897). It reports two quantities
this platform can use, and notably **neither is a median fold** -- the reduction report 137 showed
cannot identify a fraction:

* selectivity: protoporphyrin IX fluorescence in tumour at 304 +/- 94 U/um2, with adjacent
  paralesional normal skin and vehicle-treated tumours showing **no fluorescence** (p < 0.0001);
* response: TUNEL-positive cells at **42.5 +/- 19.9 per visual field** in treated tumours against
  **1.1 +/- 1.4** in vehicle-treated (p = 0.002), 48 hours after treatment.

The apoptotic-index *ratio*, 38.6-fold, is denominator-free: both arms were counted in fields of
the same size, so it survives without knowing how large a field is.

Where the model lands, and why that is not a closure
-----------------------------------------------------
Converting an apoptotic index into a kill rate needs the number of cells in a visual field, and
**the study does not report it**. The platform's guarded bar is 0.099/day; over a 48-hour cycle
that demands an apoptotic fraction of 0.1796. So 42.5 TUNEL-positive cells meet the bar if and
only if a field holds about **237** cells.

That number sits inside the plausible range rather than outside it, which is exactly why this arm
cannot be decided. :func:`sweep_cells_per_visual_field` returns **PARAMETER_SENSITIVE**: the arm
clears the bar at the sparse end of the range and falls short of it at the dense end, by a factor
of roughly two to four either way.

Assigning a value to that denominator would close L6. It is **deliberately not assigned**. Report
129 was retracted for precisely that move -- supplying an unowned number to complete a closure --
and report 137 for reading an estimator past the point where it carried information. The
denominator is named, bounded, swept, and left unowned.

The stratum problem has not gone away
--------------------------------------
Even were the denominator supplied, the human trial applied aminolevulinic acid **topically**,
through microneedles, to **cutaneous** neurofibromas. Topical delivery to skin does not reach a
deep nerve trunk, and under report 120's rule the least accessible sub-population sets the
requirement. The large-animal safety work is also narrower than it first appears: the porcine
study performed "a wide fronto-parietal craniotomy ... to allow transmission of ultrasonic beams"
(PMID 34235081), which is a materially different delivery problem from the transcranial opening
achieved in dogs without craniotomy (report 136, PMID 28912896).

Limitations
-----------
No canine study exists for this arm; the nearest in-species anchor is the canine 5-aminolevulinic
acid photodynamic series of report 138, which is bladder, not nerve. The porcine work establishes
safety, not efficacy: it reports no necrosis or apoptosis in sonicated healthy brain, which is the
desired null result and carries no kill rate. The glioma efficacy results are rodent. The nerve
sheath tumour trial is human, topical, cutaneous, benign tumour, and photodynamic rather than
sonodynamic -- four transfers from the compartment at issue, every one of them recorded here and
none made load-bearing. The TUNEL counts are a 48-hour snapshot after a single treatment; nothing
here establishes that the index is sustained across repeats.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "CELLS_PER_VISUAL_FIELD_SWEEP",
    "NERVE_SHEATH_APOPTOTIC_INDEX_TREATED",
    "NERVE_SHEATH_APOPTOTIC_INDEX_VEHICLE",
    "NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2",
    "NERVE_SHEATH_PPIX_FLUORESCENCE_UNITS",
    "NERVE_SHEATH_TREATED_TUMOURS",
    "NERVE_SHEATH_VEHICLE_TUMOURS",
    "PORCINE_SDT_BRAINS_PER_SENSITISER",
    "SDT_FREQUENCY_KHZ",
    "THE_DENOMINATOR_IS_NAMED_AND_LEFT_UNOWNED",
    "THE_PERIFOCUS_EFFECT_IS_THE_STRUCTURAL_DIFFERENCE",
    "THE_REACH_IS_A_PRODUCT_OF_TWO_NON_GEOMETRIES",
    "TREATMENT_CYCLE_DAYS",
    "SonodynamicEvidence",
    "apoptotic_index_ratio",
    "cells_per_field_that_would_meet_the_bar",
    "decide_sonodynamic_arm",
    "implied_rate_from_apoptotic_index",
    "required_apoptotic_fraction",
    "sonodynamic_claim",
    "sonodynamic_evidence_ladder",
    "sweep_cells_per_visual_field",
    "the_denominator_is_unowned",
    "the_stratum_problem_survives_the_model",
]


#: PMID 34235081: healthy swine brains per sonosensitiser in the large-animal safety study,
#: MRI-guided, thalamus and periventricular white matter, continuous thermal monitoring.
PORCINE_SDT_BRAINS_PER_SENSITISER: int = 4

#: Transducer frequency used in the large-animal and rodent transcranial work, kHz.
#: PMID 34235081 and PMID 30522817.
SDT_FREQUENCY_KHZ: int = 220

#: PMID 33470897, phase I trial of topical aminolevulinic acid on cutaneous neurofibromas.
#: Protoporphyrin IX fluorescence in tumour, (mean, sd) in U/um2. Adjacent paralesional normal
#: skin and vehicle-treated tumours showed NO fluorescence (p < 0.0001).
NERVE_SHEATH_PPIX_FLUORESCENCE_UNITS: tuple[float, float] = (304.0, 94.0)

#: Same trial: TUNEL-positive cells per visual field at 48 h, (mean, sd), treated and vehicle.
#: p = 0.002. The FIELD SIZE IS NOT REPORTED, which is this module's whole difficulty.
NERVE_SHEATH_APOPTOTIC_INDEX_TREATED: tuple[float, float] = (42.5, 19.9)
NERVE_SHEATH_APOPTOTIC_INDEX_VEHICLE: tuple[float, float] = (1.1, 1.4)

#: Same trial: tumours assessed by TUNEL in each arm, and the maximum tolerated fluence.
NERVE_SHEATH_TREATED_TUMOURS: int = 14
NERVE_SHEATH_VEHICLE_TUMOURS: int = 4
NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2: float = 100.0

#: Interval between treatment and the TUNEL readout, days. Not a chosen schedule: the time at
#: which the only quantified response was measured.
TREATMENT_CYCLE_DAYS: float = 2.0

#: Nucleated cells in a histological visual field. **STIPULATED AND SWEPT, NEVER ASSIGNED.**
#: The bracket spans sparse connective tissue to densely packed lymphoid tissue at the
#: magnifications such counts are reported at. The point of the sweep is that the bar is crossed
#: inside this range, so no value may be picked.
CELLS_PER_VISUAL_FIELD_SWEEP: tuple[float, float] = (150.0, 1500.0)


THE_REACH_IS_A_PRODUCT_OF_TWO_NON_GEOMETRIES: str = (
    "Every L6 arm refused before this one had a reach that was a dose budget or a geometry. This "
    "arm's reach is the product of a pharmacological accumulation and a steerable acoustic "
    "field, and neither factor is a geometry. That is the structural reason it had to be "
    "modelled rather than refused by analogy with the arms before it."
)

THE_PERIFOCUS_EFFECT_IS_THE_STRUCTURAL_DIFFERENCE: str = (
    "The effect is not confined to the focal volume: necrosis in the focus area and apoptosis in "
    "the perifocus area, with surrounding normal brain intact. A modality whose effect extends "
    "past its own focus is the first candidate in this sequence for reaching infiltrating cells "
    "rather than a mass, which is what the binding sub-compartment contains."
)

THE_DENOMINATOR_IS_NAMED_AND_LEFT_UNOWNED: str = (
    "Converting an apoptotic index into a kill rate needs the number of cells in a visual field, "
    "and the source does not report it. The bar is crossed inside the plausible range, so "
    "assigning a value would decide the route. It is not assigned. Report 129 was retracted for "
    "supplying an unowned number to complete a closure, and report 137 for reading an estimator "
    "past the point where it carried information. The denominator is named, bounded, swept and "
    "left unowned."
)


@dataclass(frozen=True)
class SonodynamicEvidence:
    """One rung of the evidence ladder, with its distance from the compartment at issue."""

    name: str
    species: str
    compartment: str
    establishes: str
    transfers_needed: int
    source: str

    def __post_init__(self) -> None:
        if not self.name.strip() or not self.source.strip():
            raise ValueError("an evidence rung needs a name and a source")
        if self.transfers_needed < 0:
            raise ValueError("transfers needed cannot be negative")
        if not self.establishes.strip():
            raise ValueError("an evidence rung must state what it establishes")

    @property
    def is_in_species(self) -> bool:
        """Whether the rung is canine. None of them is."""
        return self.species.lower() in {"canine", "dog"}


def sonodynamic_evidence_ladder() -> tuple[SonodynamicEvidence, ...]:
    """The evidence, ordered by distance from canine neurolymphomatosis."""
    treated, _ = NERVE_SHEATH_APOPTOTIC_INDEX_TREATED
    return (
        SonodynamicEvidence(
            name="nerve sheath tumour, topical aminolevulinic acid, phase I",
            species="human",
            compartment="cutaneous neurofibroma",
            establishes=(
                f"selectivity with no fluorescence in normal skin, and {treated} TUNEL-positive "
                "cells per visual field against 1.1 in vehicle at 48 h, neither of them a median "
                "fold"
            ),
            transfers_needed=4,
            source="PMID 33470897",
        ),
        SonodynamicEvidence(
            name="glioma, 5-ALA sonodynamic with high-intensity focused ultrasound",
            species="mouse",
            compartment="brain, focus and perifocus",
            establishes=(
                "necrosis in the focus area and apoptosis in the perifocus area with normal "
                "brain intact, and reactive-oxygen-species dependence proven by scavenger "
                "ablation"
            ),
            transfers_needed=3,
            source="PMID 29350596",
        ),
        SonodynamicEvidence(
            name="glioma, 220 kHz transcranial MRI-guided focused ultrasound with 5-ALA",
            species="rat",
            compartment="brain",
            establishes=(
                "suppressed proliferation, invasion and angiogenesis in vivo with minimal damage "
                "to normal brain"
            ),
            transfers_needed=3,
            source="PMID 30522817",
        ),
        SonodynamicEvidence(
            name="large-animal safety, 5-ALA and fluorescein sonodynamic",
            species="pig",
            compartment="thalamus and periventricular white matter",
            establishes=(
                f"safety in {PORCINE_SDT_BRAINS_PER_SENSITISER} brains per sensitiser: no damage "
                "on MRI at one hour, day one and day seven, and no necrosis or apoptosis on "
                "histopathology in target areas"
            ),
            transfers_needed=2,
            source="PMID 34235081",
        ),
    )


def required_apoptotic_fraction(days: float = TREATMENT_CYCLE_DAYS) -> float:
    """Apoptotic fraction per cycle needed to meet the guarded bar over ``days``."""
    if days <= 0.0:
        raise ValueError("a cycle length must be positive")
    return 1.0 - math.exp(-GUARDED_BAR_PER_DAY * days)


def apoptotic_index_ratio() -> dict[str, object]:
    """The denominator-free quantity: treated over vehicle apoptotic index."""
    treated, treated_sd = NERVE_SHEATH_APOPTOTIC_INDEX_TREATED
    vehicle, vehicle_sd = NERVE_SHEATH_APOPTOTIC_INDEX_VEHICLE
    return {
        "treated": treated,
        "treated_sd": treated_sd,
        "vehicle": vehicle,
        "vehicle_sd": vehicle_sd,
        "ratio": round(treated / vehicle, 1),
        "is_denominator_free": True,
        "why": (
            "both arms were counted in fields of the same size, so the ratio survives without "
            "knowing how large a field is"
        ),
        "treated_tumours": NERVE_SHEATH_TREATED_TUMOURS,
        "vehicle_tumours": NERVE_SHEATH_VEHICLE_TUMOURS,
        "is_a_median_fold": False,
        "why_that_matters": (
            "report 137 showed a median fold cannot identify a fraction. A count per field is a "
            "different reduction and does not carry that defect; what it lacks is a denominator"
        ),
        "source": "PMID 33470897",
    }


def implied_rate_from_apoptotic_index(
    cells_per_field: float, *, days: float = TREATMENT_CYCLE_DAYS
) -> float:
    """Net kill rate per day implied by the measured index, given a stipulated field count."""
    if cells_per_field <= 0.0:
        raise ValueError("a field must contain at least one cell")
    if days <= 0.0:
        raise ValueError("a cycle length must be positive")
    treated, _ = NERVE_SHEATH_APOPTOTIC_INDEX_TREATED
    fraction = min(treated / cells_per_field, 0.999)
    return -math.log(1.0 - fraction) / days


def cells_per_field_that_would_meet_the_bar(
    *, days: float = TREATMENT_CYCLE_DAYS
) -> float:
    """The denominator at which the measured index exactly meets the guarded bar."""
    treated, _ = NERVE_SHEATH_APOPTOTIC_INDEX_TREATED
    return treated / required_apoptotic_fraction(days)


def sweep_cells_per_visual_field() -> RobustnessResult:
    """Does the measured apoptotic index clear the bar across plausible field cell counts?

    A genuine sweep, unlike the degenerate one report 138 removed: the inner test returns both
    outcomes inside the bracket, because the bar is crossed inside it. That is the finding.
    """
    lo, hi = CELLS_PER_VISUAL_FIELD_SWEEP

    def closes(cells_per_field: float) -> bool:
        return implied_rate_from_apoptotic_index(cells_per_field) >= GUARDED_BAR_PER_DAY

    return sweep(
        "nucleated cells per histological visual field",
        lo,
        hi,
        closes,
        contingent_on=(
            (
                "the field size is not reported by the source, so this parameter is stipulated "
                "and swept rather than measured; the bar is crossed inside the bracket, which is "
                "why no value may be picked"
            ),
            (
                "the index is a 48-hour snapshot after a single topical photodynamic treatment "
                "of a benign human cutaneous nerve sheath tumour, four transfers from canine "
                "neurolymphomatosis"
            ),
        ),
    )


def the_denominator_is_unowned() -> dict[str, object]:
    """The number that would decide the route, named and deliberately not supplied."""
    threshold = cells_per_field_that_would_meet_the_bar()
    lo, hi = CELLS_PER_VISUAL_FIELD_SWEEP
    return {
        "quantity": "nucleated cells per histological visual field",
        "reported_by_the_source": False,
        "value_at_which_the_bar_is_exactly_met": round(threshold, 0),
        "plausible_bracket": (lo, hi),
        "threshold_is_inside_the_bracket": lo < threshold < hi,
        "rate_at_the_sparse_end": round(implied_rate_from_apoptotic_index(lo), 4),
        "rate_at_the_dense_end": round(implied_rate_from_apoptotic_index(hi), 4),
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "shortfall_fold_at_the_dense_end": round(
            GUARDED_BAR_PER_DAY / implied_rate_from_apoptotic_index(hi), 2
        ),
        "margin_fold_at_the_sparse_end": round(
            implied_rate_from_apoptotic_index(lo) / GUARDED_BAR_PER_DAY, 2
        ),
        "is_assigned_here": False,
        "why_not": THE_DENOMINATOR_IS_NAMED_AND_LEFT_UNOWNED,
        "what_would_supply_it": (
            "the field area and magnification at which the TUNEL counts were taken, together "
            "with a nucleated cell density for the tissue -- both reportable from the existing "
            "sections without a new experiment"
        ),
    }


def the_stratum_problem_survives_the_model() -> dict[str, object]:
    """Even with the denominator supplied, the delivery route is a stratum, not the population."""
    return {
        "delivery_in_the_source": "topical, through microneedles, to cutaneous neurofibromas",
        "reaches_a_deep_nerve_trunk": False,
        "binding_rule": (
            "report 120: eradication is a conjunction over sub-populations, so the least "
            "accessible sub-population sets the requirement"
        ),
        "large_animal_caveat": (
            "the porcine safety study performed a wide fronto-parietal craniotomy to allow "
            "transmission of ultrasonic beams, which is a materially different delivery problem "
            "from the transcranial opening achieved in dogs without craniotomy"
        ),
        "canine_evidence_for_this_arm": 0,
        "transfers_from_the_compartment_at_issue": 4,
        "transfers_enumerated": (
            "species (human to canine)",
            "lineage (benign nerve sheath tumour to lymphoma)",
            "depth (cutaneous to deep nerve trunk)",
            "modality (photodynamic to sonodynamic)",
        ),
        "so_even_a_supplied_denominator": (
            "would decide a stratum and not the population, and a stratum claim is not a "
            "population claim"
        ),
    }


def decide_sonodynamic_arm() -> dict[str, object]:
    """The decision. Closest any L6 arm has come, and still not closed."""
    result = sweep_cells_per_visual_field()
    unowned = the_denominator_is_unowned()
    return {
        "arm": "sonodynamic, 5-aminolevulinic acid with focused ultrasound",
        "reach_is_a_geometry": False,
        "reach_is_a_dose_budget": False,
        "mechanism": "reactive oxygen species, established by scavenger ablation",
        "mechanism_has_its_own_falsification_test": True,
        "effect_extends_beyond_the_focus": True,
        "sweep_verdict": result.verdict.name,
        "closed_fraction": round(result.closed_fraction, 4),
        "is_decisive": result.is_decisive,
        "closes_independently": result.closes_independently,
        "denominator_is_assigned": unowned["is_assigned_here"],
        "canine_evidence": 0,
        "route_status": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "route_moved": False,
        "how_close": (
            "the measured apoptotic index clears the guarded bar at the sparse end of the "
            "plausible field-density range and falls short at the dense end, by roughly two to "
            "four fold either way. This is the closest any L6 arm has come"
        ),
        "why_it_does_not_close": (
            "the verdict turns on a denominator the source does not report and this module "
            "refuses to assign, and the delivery route in the source is a stratum rather than "
            "the population"
        ),
        "what_would_close_it": unowned["what_would_supply_it"],
    }


def sonodynamic_claim() -> Claim:
    """The claim, graded TRANSFERRED, not load-bearing, with both unowned inputs stipulated."""
    unowned = the_denominator_is_unowned()
    ratio = apoptotic_index_ratio()
    return Claim(
        name="L6 sonodynamic arm",
        statement=(
            "The sonodynamic arm is the first L6 arm whose reach is neither a dose budget nor a "
            "geometry: it is the product of a pharmacological sonosensitiser accumulation and a "
            "steerable acoustic field, and its effect extends past its own focus, with necrosis "
            "in the focus area and apoptosis in the perifocus area while normal brain stays "
            "intact. Its mechanism is reactive-oxygen-species dependent and was established by "
            "scavenger ablation rather than by assertion. In the nearest tissue there is -- a "
            "human phase I trial of topical aminolevulinic acid on cutaneous neurofibromas -- the "
            f"apoptotic index was {ratio['ratio']}-fold over vehicle, a denominator-free ratio "
            "and not a median fold. Converting that index into a kill rate needs the number of "
            "cells in a visual field, which the source does not report. The guarded bar is met "
            f"at about {unowned['value_at_which_the_bar_is_exactly_met']:.0f} cells per field, "
            "inside the plausible range, so the sweep is parameter-sensitive and the denominator "
            "is named, bounded and left unowned. Even supplied, it would decide a stratum: the "
            "delivery in the source is topical to skin, four transfers from canine "
            "neurolymphomatosis, and under report 120's rule the least accessible sub-population "
            "sets the requirement."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 33470897 (human phase I, topical aminolevulinic acid, cutaneous "
                "neurofibromas, TUNEL and fluorescence); PMID 29350596 (mouse glioma, 5-ALA "
                "sonodynamic with HIFU, focus and perifocus, scavenger ablation); PMID 30522817 "
                "(rat glioma, 220 kHz transcranial MRI-guided focused ultrasound); PMID 34235081 "
                "(porcine large-animal safety, 4 brains per sensitiser)"
            ),
            note=THE_DENOMINATOR_IS_NAMED_AND_LEFT_UNOWNED,
            transfer_direction=(
                "human to canine, benign nerve sheath tumour to lymphoma, cutaneous to deep "
                "nerve trunk, and photodynamic to sonodynamic: four transfers, all adverse in "
                "unknown degree, none made load-bearing"
            ),
            scope="stratum",
            scope_fraction=0.25,
            scope_basis=(
                "topical delivery reaches disease a surface can reach; the three disseminated "
                "canine neurolymphomatosis reports are not served by it"
            ),
            stipulated_inputs=(
                (
                    "nucleated cells per histological visual field, unreported by the source, "
                    "swept across 150-1500 and not assigned"
                ),
                (
                    "that a 48-hour apoptotic index is sustained across repeated cycles, which "
                    "no study here establishes and which is not assumed"
                ),
            ),
        ),
        load_bearing=False,
        tags=("L6", "sonodynamic", "arm-class", "report-139"),
    )
