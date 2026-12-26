"""The marked fraction is not unmeasured. It is measured in four cell lines, and it caps too low.

Reports 188 and 189 both treated the achievable scrambled fraction as a quantity with no
measurement, and swept it log-uniformly across its whole physical range. That was wrong.
The source that establishes the mechanism -- Singh et al. 2021, PMID 34589605 -- reports the
achieved Annexin V-positive fraction for every condition it tested, in two tumour cell lines
plus knockdown and transfection controls. The quantity this arm turns on has been measured.

Sweeping a measured quantity is report 150's defect in a third form. The first two forms were
a bracket that could not refuse (report 150) and a bracket that could not admit (report 189).
This is a bracket placed over a number that was already on the page.

What the measurement says
-------------------------
The highest marked fraction reported for this mechanism, under the most favourable
manipulation in the paper, is **0.52** -- and that corner required transfection with
constitutively active RhoA, a genetic manipulation with no delivery route to a nerve trunk,
which is report 142's second horn returning. The highest fraction reached by any
*pharmacological* combination is **0.24** (a microtubule depolymeriser at 50 nM plus
ultrasound, in melanoma).

Report 189's corrected requirement is **0.8558** at the binding floor rate and **0.7093** at
the ceiling rate. The measured maximum is short of the easier of the two by 1.36-fold, and of
the binding one by 1.65-fold. On pharmacological agents alone the shortfall is 2.96- and
3.57-fold. **The arm is refuted on measured data, not open for want of it.**

The fluence question is resolved, and in the other direction
------------------------------------------------------------
Report 188 enforced ``NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2 = 100.0`` on this arm as a
refusal condition, and this author recorded that as a defect *fixed*. It was a defect
*introduced*. That constant is the maximum tolerated **light** fluence from a topical
aminolevulinic acid photodynamic trial (PMID 33470897). Mechanoptosis is a mechanical,
non-sensitised acoustic modality. An optical energy density cannot bound an acoustic exposure:
the comparison is a category error, and the verdict it produced was arbitrary. This is exactly
the blind spot ``l6_one_sided_bound_estimator`` named at report 178 and nobody built a detector
for -- ``kind_agreement_audit``'s vocabulary is dimensional, so ``MJ_CM2`` against an acoustic
intensity reads as kind-agreeing.

Priced in the right unit class, against a measured in-vivo nerve exposure envelope
(PMID 27102358: rat sciatic nerve autograft, 1 MHz, 20% duty, 250 / 500 / 750 mW/cm2 SATA,
5 min per session every other day for 12 weeks, with needle thermometry beside the nerve
showing **no temperature change at any intensity**), the mechanoptotic exposure of 7.7 mW/cm2
at 33 kHz sits at a **mechanical index essentially equal to the lowest beneficial nerve dose**
and about 1.8-fold below the highest one that was tolerated. Mechanical index is the right
metric for a mechanism the source itself establishes as non-thermal and cavitation-mediated.

So the fluence feasibility is not UNDETERMINED. It is plausible on the mechanical index and
untested on duration -- the nerve study delivered 5 minutes per session and the mechanoptosis
protocol runs 2 hours, a 24-fold difference in cumulative exposure time that no nerve study
retrieved here tests.

What this module does not do
----------------------------
It does not close L6, and it does not open a new arm. It converts one of report 189's two
unmeasured numbers into a measurement that refutes, and the other into a dosimetric statement
with a named remaining gap. A refuted arm is a first-class negative result, not a failure.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_marking_window_correction import (
    _resident_rate_bracket,
    best_interval,
)
from canine_onc.escape.l6_mechanoptotic_marking_arm import MECHANOPTOSIS_FREQUENCY_KHZ
from canine_onc.escape.l6_sonodynamic_arm import NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2

__all__ = [
    "MECHANOPTOSIS_DUTY_CYCLE",
    "MECHANOPTOSIS_EXPOSURE_HOURS",
    "MECHANOPTOSIS_INTENSITY_MW_CM2",
    "MECHANOPTOSIS_READOUT_DELAY_HOURS",
    "NERVE_LIPUS_DUTY_CYCLE",
    "NERVE_LIPUS_FREQUENCY_MHZ",
    "NERVE_LIPUS_INTENSITY_SWEEP_MW_CM2",
    "NERVE_LIPUS_SESSION_MINUTES",
    "NERVE_LIPUS_WEEKS",
    "MarkingMeasurement",
    "acoustic_energy_density_j_cm2",
    "decide_measured_marking_fraction",
    "measured_marking_claim",
    "measured_marking_fractions",
    "mechanical_index_ratio",
    "the_acoustic_dose_is_inside_the_nerve_envelope",
    "the_ceiling_was_in_the_wrong_unit_class",
    "the_fraction_was_measured_all_along",
    "what_the_measurement_does_not_establish",
]


#: PMID 34589605, Singh et al. 2021. The complete exposure specification for mechanoptosis:
#: 33 kHz (held in ``l6_mechanoptotic_marking_arm``), 7.7 mW/cm2, 50% duty, 2 h, 37 C.
MECHANOPTOSIS_INTENSITY_MW_CM2: float = 7.7
MECHANOPTOSIS_DUTY_CYCLE: float = 0.50
MECHANOPTOSIS_EXPOSURE_HOURS: float = 2.0

#: Same source: the Annexin V assay was run 12 h AFTER insonation. The reported fractions are
#: therefore an endpoint apoptotic fraction, not a transient surface-exposure duty.
MECHANOPTOSIS_READOUT_DELAY_HOURS: float = 12.0

#: PMID 27102358, Jiang et al. 2016. Rat sciatic nerve reversed autograft, transcutaneous LIPUS.
#: Spatial-average temporal-average acoustic intensity, the three doses tested. 250 improved
#: axonal regeneration; 750 was indistinguishable from untreated control on gait index, CMAP
#: recovery, muscle wet weight and fibre density. Needle thermometry beside the nerve showed no
#: temperature change at any of the three, so the whole envelope is non-thermal.
NERVE_LIPUS_INTENSITY_SWEEP_MW_CM2: tuple[float, float, float] = (250.0, 500.0, 750.0)
NERVE_LIPUS_FREQUENCY_MHZ: float = 1.0
NERVE_LIPUS_DUTY_CYCLE: float = 0.20
NERVE_LIPUS_SESSION_MINUTES: float = 5.0
NERVE_LIPUS_WEEKS: float = 12.0


@dataclass(frozen=True)
class MarkingMeasurement:
    """One reported Annexin V-positive fraction, with what it took to get there.

    ``requires_genetic_manipulation`` is the field that matters: a fraction reached only by
    transfection has no in-situ route to a nerve trunk, which is report 142's second horn.
    """

    cell_line: str
    species: str
    condition: str
    marked_fraction: float
    control_fraction: float
    requires_genetic_manipulation: bool
    pmid: str

    def __post_init__(self) -> None:
        if not 0.0 <= self.marked_fraction <= 1.0:
            raise ValueError("marked_fraction must be a fraction in [0, 1]")
        if not 0.0 <= self.control_fraction <= 1.0:
            raise ValueError("control_fraction must be a fraction in [0, 1]")
        if not self.pmid.isdigit():
            raise ValueError("pmid must be a bare numeric identifier")
        if not self.cell_line or not self.species or not self.condition:
            raise ValueError("cell_line, species and condition must all be named")

    @property
    def is_deliverable_in_situ(self) -> bool:
        """A fraction is usable by this arm only if no transfection was needed to reach it."""
        return not self.requires_genetic_manipulation


def measured_marking_fractions() -> tuple[MarkingMeasurement, ...]:
    """Every Annexin V-positive fraction PMID 34589605 reports, transcribed, not interpolated."""
    return (
        MarkingMeasurement(
            cell_line="MDA-MB-231",
            species="human",
            condition="33 kHz ultrasound alone",
            marked_fraction=0.13,
            control_fraction=0.06,
            requires_genetic_manipulation=False,
            pmid="34589605",
        ),
        MarkingMeasurement(
            cell_line="MDA-MB-231",
            species="human",
            condition="nocodazole 50 nM + ultrasound",
            marked_fraction=0.20,
            control_fraction=0.10,
            requires_genetic_manipulation=False,
            pmid="34589605",
        ),
        MarkingMeasurement(
            cell_line="MDA-MB-231",
            species="human",
            condition="paclitaxel 10 nM + ultrasound",
            marked_fraction=0.17,
            control_fraction=0.13,
            requires_genetic_manipulation=False,
            pmid="34589605",
        ),
        MarkingMeasurement(
            cell_line="A375p",
            species="human",
            condition="33 kHz ultrasound alone",
            marked_fraction=0.14,
            control_fraction=0.06,
            requires_genetic_manipulation=False,
            pmid="34589605",
        ),
        MarkingMeasurement(
            cell_line="A375p",
            species="human",
            condition="nocodazole 50 nM + ultrasound",
            marked_fraction=0.24,
            control_fraction=0.12,
            requires_genetic_manipulation=False,
            pmid="34589605",
        ),
        MarkingMeasurement(
            cell_line="MDA-MB-231",
            species="human",
            condition="constitutively active RhoA V14 transfection + ultrasound",
            marked_fraction=0.52,
            control_fraction=0.18,
            requires_genetic_manipulation=True,
            pmid="34589605",
        ),
        MarkingMeasurement(
            cell_line="MDA-MB-231",
            species="human",
            condition="Piezo1 knockdown + ultrasound (mechanism control)",
            marked_fraction=0.10,
            control_fraction=0.10,
            requires_genetic_manipulation=True,
            pmid="34589605",
        ),
    )


def _requirements() -> tuple[float, float]:
    """Report 189's corrected requirement at sustained marking: (floor rate, ceiling rate)."""
    floor_rate, ceiling_rate = _resident_rate_bracket()
    return (
        best_interval(floor_rate, 1.0).required_scrambled_fraction,
        best_interval(ceiling_rate, 1.0).required_scrambled_fraction,
    )


def the_fraction_was_measured_all_along() -> dict[str, object]:
    """Reports 188 and 189 swept a quantity the mechanism's own source reports."""
    measurements = measured_marking_fractions()
    deliverable = tuple(m for m in measurements if m.is_deliverable_in_situ)
    best_any = max(m.marked_fraction for m in measurements)
    best_deliverable = max(m.marked_fraction for m in deliverable)
    binding, easiest = _requirements()
    return {
        "conditions_reported": len(measurements),
        "cell_lines": len({m.cell_line for m in measurements}),
        "highest_fraction_any_condition": best_any,
        "highest_fraction_reached_without_transfection": best_deliverable,
        "requirement_at_the_binding_floor_rate": binding,
        "requirement_at_the_ceiling_rate": easiest,
        "shortfall_fold_against_the_binding_requirement": round(binding / best_any, 3),
        "shortfall_fold_against_the_easiest_requirement": round(easiest / best_any, 3),
        "shortfall_fold_without_transfection_binding": round(binding / best_deliverable, 3),
        "shortfall_fold_without_transfection_easiest": round(easiest / best_deliverable, 3),
        "the_best_corner_needs_a_transfection": max(
            measurements, key=lambda m: m.marked_fraction
        ).requires_genetic_manipulation,
        "sweeping_a_measured_quantity": (
            "report 150's defect in a third form: the first was a bracket that could not "
            "refuse, the second a bracket that could not admit, and this is a bracket laid "
            "over a number that was already on the page"
        ),
        "reports_that_swept_it": ("188", "189"),
        "the_readout_is_an_endpoint_not_a_duty": (
            "the Annexin V assay ran 12 h after insonation, so these fractions are cells that "
            "went on to apoptose, which also makes report 189's duty-cycle framing the wrong "
            "shape for this readout"
        ),
    }


def acoustic_energy_density_j_cm2(
    intensity_mw_cm2: float, seconds: float, duty_cycle: float
) -> float:
    """Time-integrated acoustic energy density, J/cm2. Not interchangeable with optical fluence."""
    if intensity_mw_cm2 <= 0.0:
        raise ValueError("intensity must be positive")
    if seconds <= 0.0:
        raise ValueError("exposure time must be positive")
    if not 0.0 < duty_cycle <= 1.0:
        raise ValueError("duty cycle must lie in (0, 1]")
    return (intensity_mw_cm2 / 1000.0) * seconds * duty_cycle


def mechanical_index_ratio(
    intensity_a_mw_cm2: float,
    frequency_a_mhz: float,
    intensity_b_mw_cm2: float,
    frequency_b_mhz: float,
) -> float:
    """MI ratio of exposure A to exposure B.

    For a plane wave intensity goes as the square of the peak negative pressure, and the
    mechanical index is that pressure divided by the square root of the frequency, so the
    ratio is ``sqrt(I_a / I_b) * sqrt(f_b / f_a)``. This is the right comparison for a
    mechanism its own source establishes as non-thermal and cavitation-mediated.
    """
    for value in (intensity_a_mw_cm2, intensity_b_mw_cm2, frequency_a_mhz, frequency_b_mhz):
        if value <= 0.0:
            raise ValueError("intensities and frequencies must be positive")
    return math.sqrt(intensity_a_mw_cm2 / intensity_b_mw_cm2) * math.sqrt(
        frequency_b_mhz / frequency_a_mhz
    )


def the_acoustic_dose_is_inside_the_nerve_envelope() -> dict[str, object]:
    """Price the arm against a measured in-vivo nerve exposure, in the right unit class."""
    mechanoptosis_mhz = MECHANOPTOSIS_FREQUENCY_KHZ / 1000.0
    lowest, _mid, highest = NERVE_LIPUS_INTENSITY_SWEEP_MW_CM2
    arm_energy = acoustic_energy_density_j_cm2(
        MECHANOPTOSIS_INTENSITY_MW_CM2,
        MECHANOPTOSIS_EXPOSURE_HOURS * 3600.0,
        MECHANOPTOSIS_DUTY_CYCLE,
    )
    nerve_session_energy = acoustic_energy_density_j_cm2(
        lowest, NERVE_LIPUS_SESSION_MINUTES * 60.0, NERVE_LIPUS_DUTY_CYCLE
    )
    mi_vs_beneficial = mechanical_index_ratio(
        MECHANOPTOSIS_INTENSITY_MW_CM2, mechanoptosis_mhz, lowest, NERVE_LIPUS_FREQUENCY_MHZ
    )
    mi_vs_tolerated = mechanical_index_ratio(
        MECHANOPTOSIS_INTENSITY_MW_CM2, mechanoptosis_mhz, highest, NERVE_LIPUS_FREQUENCY_MHZ
    )
    return {
        "arm_exposure": (
            f"{MECHANOPTOSIS_FREQUENCY_KHZ:.0f} kHz, {MECHANOPTOSIS_INTENSITY_MW_CM2} mW/cm2, "
            f"{MECHANOPTOSIS_DUTY_CYCLE:.0%} duty, {MECHANOPTOSIS_EXPOSURE_HOURS:.0f} h"
        ),
        "nerve_envelope": (
            f"{NERVE_LIPUS_FREQUENCY_MHZ:.0f} MHz, "
            f"{NERVE_LIPUS_INTENSITY_SWEEP_MW_CM2} mW/cm2 SATA, "
            f"{NERVE_LIPUS_DUTY_CYCLE:.0%} duty, {NERVE_LIPUS_SESSION_MINUTES:.0f} min per "
            f"session every other day for {NERVE_LIPUS_WEEKS:.0f} weeks"
        ),
        "nerve_envelope_is_non_thermal": True,
        "nerve_envelope_pmid": "27102358",
        "arm_energy_density_j_cm2": round(arm_energy, 3),
        "nerve_session_energy_density_j_cm2": round(nerve_session_energy, 3),
        "intensity_fold_below_the_lowest_beneficial_nerve_dose": round(
            lowest / MECHANOPTOSIS_INTENSITY_MW_CM2, 2
        ),
        "mechanical_index_ratio_to_the_lowest_beneficial_dose": round(mi_vs_beneficial, 3),
        "mechanical_index_ratio_to_the_highest_tolerated_dose": round(mi_vs_tolerated, 3),
        "cumulative_time_fold_longer_than_any_nerve_session": round(
            (MECHANOPTOSIS_EXPOSURE_HOURS * 60.0) / NERVE_LIPUS_SESSION_MINUTES, 1
        ),
        "verdict": "PLAUSIBLE ON THE MECHANICAL INDEX, UNTESTED ON DURATION",
        "why_not_feasible_outright": (
            "the mechanical index matches the lowest beneficial nerve dose to within 4%, but "
            "the arm runs 2 h against the nerve study's 5 min, a 24-fold difference in "
            "cumulative exposure that no nerve study retrieved here tests"
        ),
        "transfer_is_not_conservative": (
            "intensity-matching across frequency would understate the hazard, because at a "
            "fixed intensity the mechanical index rises as frequency falls; pricing on the "
            "index rather than the intensity is what removes that error"
        ),
    }


def the_ceiling_was_in_the_wrong_unit_class() -> dict[str, object]:
    """Report 188 enforced an optical fluence on an acoustic arm and called it a fix."""
    return {
        "constant": "l6_sonodynamic_arm.NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2",
        "value_mj_cm2": NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2,
        "what_it_actually_is": (
            "the maximum tolerated LIGHT fluence from a topical aminolevulinic acid "
            "photodynamic trial on cutaneous neurofibromas, PMID 33470897"
        ),
        "what_report_188_applied_it_to": (
            "a mechanical, non-sensitised 33 kHz acoustic exposure with no photosensitiser"
        ),
        "the_error": "an optical energy density cannot bound an acoustic exposure",
        "recorded_as": "a defect fixed, bound enforcement 1 -> 0, at report 188",
        "actually_was": "a defect introduced; the verdict the comparison produced was arbitrary",
        "the_detector_that_would_have_caught_it": (
            "none exists; l6_one_sided_bound_estimator named this blind spot at report 178 as "
            "unit-within-dimension and no detector was built for it"
        ),
        "why_the_existing_detector_cannot": (
            "kind_agreement_audit's vocabulary is dimensional, so an optical MJ_CM2 compared "
            "against an acoustic exposure reads as kind-agreeing"
        ),
        "the_constant_is_legitimate_where_it_lives": True,
        "withdrawn_here": "its application to the mechanoptotic arm, not the constant itself",
    }


def decide_measured_marking_fraction() -> dict[str, object]:
    """Decide the arm on the measurement. The route does not move."""
    measured = the_fraction_was_measured_all_along()
    acoustic = the_acoustic_dose_is_inside_the_nerve_envelope()
    best_any = measured["highest_fraction_any_condition"]
    binding = measured["requirement_at_the_binding_floor_rate"]
    easiest = measured["requirement_at_the_ceiling_rate"]
    return {
        "route": "L6",
        "subcompartment": "peripheral nerve (neurolymphomatosis), the binding one",
        "corrects": "reports 188 and 189, which swept a measured quantity",
        "arm": "mechanoptotic in-situ marking (33 kHz ultrasound, Piezo1/calpain/myosin IIA)",
        "highest_measured_marked_fraction": best_any,
        "highest_without_a_transfection": measured[
            "highest_fraction_reached_without_transfection"
        ],
        "requirement_at_the_binding_rate": binding,
        "requirement_at_the_ceiling_rate": easiest,
        "measured_maximum_clears_neither": bool(best_any < easiest < binding),
        "shortfall_fold": {
            "binding_requirement": measured["shortfall_fold_against_the_binding_requirement"],
            "easiest_requirement": measured["shortfall_fold_against_the_easiest_requirement"],
            "binding_without_transfection": measured[
                "shortfall_fold_without_transfection_binding"
            ],
            "easiest_without_transfection": measured[
                "shortfall_fold_without_transfection_easiest"
            ],
        },
        "fluence_feasibility": acoustic["verdict"],
        "fluence_was_previously": "UNDETERMINED, on a ceiling in the wrong unit class",
        "canine_evidence_for_this_arm": 0,
        "status": "REFUTED ON MEASURED DATA",
        "route_status": "PARTIAL",
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "what_moved": (
            "the arm's own status, from open-for-want-of-measurement to refuted on the "
            "measurement that existed. The achievable marked fraction is reported for seven "
            "conditions across two tumour cell lines and tops out at 0.52, and that corner "
            "needs a RhoA transfection with no in-situ route to a nerve trunk. Without a "
            "transfection the maximum is 0.24. Report 189's requirement is 0.8558 at the "
            "binding rate and 0.7093 at the easier one, so nothing measured clears either. "
            "Separately, the fluence question is resolved rather than unknown: priced on the "
            "mechanical index against a measured non-thermal in-vivo nerve envelope, the "
            "arm's exposure matches the lowest beneficial nerve dose to within 4%."
        ),
        "what_did_not_move": (
            "the route. L6 stays PARTIAL and the programme stays NOT DURABLE. Refuting one "
            "arm does not close a route, and this refutation removes an arm rather than "
            "supplying one. The marking operator's requirement is unchanged."
        ),
        "what_would_change_it": (
            "a marked fraction above 0.7093 reached by an agent deliverable to the endoneurium "
            "of a nerve trunk. Nothing in the retrieved evidence reaches it. The RhoA corner "
            "shows the mechanism's ceiling is contractility-limited rather than intrinsic, so "
            "a pharmacological contractility agonist with nerve access is the one open lead, "
            "and no such agent is priced here."
        ),
    }


def what_the_measurement_does_not_establish() -> tuple[str, ...]:
    """The limits. A refutation can be overstated as easily as a closure."""
    return (
        "No canine evidence. Every fraction is from a human tumour cell line in vitro.",
        (
            "No lymphoma cell line. The measurements are breast carcinoma and melanoma; a "
            "canine B-cell lymphoma line might scramble differently, in either direction."
        ),
        (
            "The readout is Annexin V 12 h after insonation, an endpoint apoptotic fraction, "
            "not the surface-exposure duty cycle report 189's operator asks for."
        ),
        (
            "The fractions are the percentages the source reports, not source data, so they "
            "carry whatever rounding the source applied."
        ),
        (
            "The nerve exposure envelope is rat sciatic nerve at 1 MHz, transferred to 33 kHz "
            "on the mechanical index. The index is the right metric for a non-thermal "
            "mechanism, but the transfer across a 30-fold frequency gap is not validated."
        ),
        (
            "No nerve study retrieved here tests a 2 h continuous session, so the duration arm "
            "of the dosimetry is open even though the intensity arm is settled."
        ),
        (
            "Cells were insonated on matrigel in a water tank 8 cm above the transducer. "
            "Neither the acoustic field in a nerve trunk nor the attenuation reaching it is "
            "modelled here."
        ),
        (
            "The refutation is of this arm at this requirement. It says nothing about the "
            "other two marking nodes report 188 identified, which are separately unpriced."
        ),
        (
            "l6_mechanoptotic_marking_arm still enforces the optical ceiling. The application "
            "is withdrawn here in the record; the code is left as evidence of the error."
        ),
    )


def measured_marking_claim() -> Claim:
    """The graded claim. Load-bearing: it withdraws an arm from the L6 enumeration."""
    decision = decide_measured_marking_fraction()
    return Claim(
        name="l6_mechanoptotic_marking_fraction_is_measured_and_insufficient",
        statement=(
            "The marked fraction the mechanoptotic arm achieves is reported for seven "
            "conditions in two human tumour cell lines (PMID 34589605) and tops out at "
            f"{decision['highest_measured_marked_fraction']}, or "
            f"{decision['highest_without_a_transfection']} without a transfection, against a "
            f"requirement of {decision['requirement_at_the_binding_rate']} at the binding "
            f"resident rate. The arm is refuted on the measurement rather than open for want "
            "of one. Its acoustic exposure, priced on the mechanical index against a measured "
            "non-thermal rat sciatic nerve envelope (PMID 27102358), matches the lowest "
            "beneficial nerve dose to within 4%, so dose is not what refutes it."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID 34589605; PMID 27102358; PMID 33470897",
            note=(
                "Transferred from human tumour cell lines in vitro and rat sciatic nerve in "
                "vivo to canine peripheral nerve. Refutes an arm; closes nothing."
            ),
            transfer_direction=(
                "human tumour cell lines in vitro and rat sciatic nerve in vivo to canine "
                "peripheral nerve in vivo"
            ),
            scope="population",
            stipulated_inputs=(),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "peripheral_nerve", "negative_result", "report_190"),
    )
