"""Report 224: two of report 219's three unowned inputs were mislocated, not missing.

Report 219 refused the physiologically grounded arrival-rate model for L6's last live cell --
peripheral nerve, from blood, by cellular diapedesis -- on the ground that **three of its four
inputs have no owner and one of them has been formally refused**::

    engagement per cycle = 1 - exp(-lambda * dt),
    lambda = Q_nerve * C_effector * E_extraction / N_target

That refusal was right about the *shape* of the defect it feared: a product of three swept unknowns
read at a joint corner is report 197's named defect class, and building it would manufacture a
closure out of three brackets. It was **wrong about two of the three inputs**, and this report
corrects it on a matter of fact.

What report 219 searched for, and what exists
----------------------------------------------
Report 219 searched for *canine endoneurial blood flow* and found morphometry and qualitative
regulation but no rate. That search term is the problem, not the literature. According to PubMed,
PMID 7899983 (Hoy et al., *Spine* 1994) measured regional blood flow **with microspheres, in eight
Labrador dogs**, in the **spinal nerve roots**: 4.4 +/- 0.5 mL/min/100 g, against 10.4 +/- 1.0 for
the cord. The same study measured nerve-root plasma volume at 1.29 +/- 0.17 mL/100 g and found the
root vessels significantly more permeable to albumin than the cord's, concluding that **the spinal
nerve roots lie outside the blood-brain barrier**. That is a canine, measured perfusion rate in the
compartment this cell is about, and it is also a measured statement that the barrier argument which
governs the brain does not govern the root. PMID 3380903 corroborates the order of magnitude in a
distal canine nerve (saphenous, 0.06-0.16 mL/min/g dry weight), in a unit basis its source does not
convert, so it is recorded and not combined.

``C_effector`` was already owned in this package -- report 219 said so -- and the remaining systemic
term it needs, canine blood volume, is also measured: PMID 2607738 reports 89.8 +/- 6.8 mL/kg by the
51Cr/59Fe ratio method and 98.9 +/- 10.6 mL/kg by Evans blue in the same dogs.

So the ownership count moves from **one of four** to **three of four**. The absence report 219
recorded was of a search term, not of a measurement. See
:func:`report_219_mislocated_two_of_the_three`.

The requirement constrains one composite, not three factors
-------------------------------------------------------------
Report 219's fear of a three-unknown product also over-counts the degrees of freedom. The four
inputs enter the requirement only through one combination. Writing ``C_effector = N_dose / V_blood``
and integrating over the cycle, the nerve's own mass cancels and the requirement reduces to::

    E_extraction * tau_eff / N_target  >=  -ln(1 - R) * V_blood / (Q_nerve * N_dose)

where ``tau_eff`` is the circulating effector's effective residence time, in days, at the initial
concentration. Everything on the right is now owned and measured. Everything unowned is on the left,
in a **single composite**. A sweep of three independent brackets at a joint corner is not required
and is not performed. See :func:`nerve_mass_cancels` and
:func:`required_extraction_days_per_target_cell`.

And the refused denominator does not bind on its own
------------------------------------------------------
Report 140 refused ``N_target`` and its refusal stands: a per-high-power-field count is a property
of the microscope, and its standing rule is ``USE_IT_AS_A_RATIO_NEVER_AS_A_DENSITY``. This report
does not use one. It bounds the density from **geometry**: no tissue holds more cells per gram than
sphere packing permits at the Kepler fraction, so the adverse end of the density is a mathematical
ceiling rather than a literature guess. At that ceiling for a 10 um cell, with distal perfusion
taken two-fold adverse to the route, the requirement is ``E * tau_eff >= 2.46 days`` -- and over the
owned brackets only **0.18%** of draws need ``tau_eff > 21`` days even at the identity ceiling
``E = 1``. The refused denominator therefore enters only as a ratio against persistence, and the
requirement it implies is attainable in principle at every physically possible density. See
:func:`the_refused_denominator_does_not_bind_alone`.

What this is not
-----------------
It is not a closure. ``E_extraction`` and ``tau_eff`` have no canine owner, and a requirement that
is attainable in principle is not a mechanism shown to attain it. What this report does is move the
cell from *magnitude unowned* to *magnitude is one composite with a computed requirement*, which is
the same shape as report 218's 0.83% per cycle and report 223's 0.298 mm/h: a number a single future
measurement adjudicates. ``binding_stratum_served`` stays UNMET, L6 stays PARTIAL, the lymphoma
programme stays NOT DURABLE. Read ``program_closure_summary()``; do not assert it.

The cycle length is imported from report 223's module rather than declared again, so this
package keeps one owner for it.

Credit: the model's form is report 219's (``l6_access_is_mode_resolved``), unchanged. The governing
requirement is report 218's, read through ``l6_requirement_reconciliation``. The effector dose and
its spread are ``effector_burden_coupling``'s, from PMID 29254507. The geometric-ceiling device
answers report 140's refusal (``l6_field_denominator``) without reopening it.

Limits
-------
* ``E_extraction`` is unowned in nerve in any species. No value is asserted and it is not swept
  between invented bounds; it is inverted against its identity ceiling of 1.
* ``tau_eff`` is unowned. ``cell_therapy.PERSISTENCE_SWEEP_DAYS`` is a convention and
  ``l6_effector_activation_memory.DECAY_HALF_LIFE_SWEEP_DAYS`` is a sweep, not a canine measurement.
  It is carried as the second half of the composite and never silently set to the cycle length.
* The nerve-root perfusion is measured in **roots**. Distal nerve perfusion is taken two-fold
  adverse on a STIPULATED factor, justified only by direction from PMID 3380903's dry-weight figure.
* The body-mass bracket is the CSF-volume cohort's (PMID 28244335), reused here as an owned canine
  body-mass range. That is a quantity-class reuse in report 207's sense, declared rather than silent.
* The cell-diameter bracket is STIPULATED AND SWEPT. The conclusion is reported across it rather
  than at a chosen point.
* The packing ceiling is adverse in density and favourable in nothing: a nerve at Kepler packing has
  no vascular space, so the measured perfusion and the ceiling density cannot both hold. Treating
  them as independent is conservative in the direction of the claim being tested, and that is why
  the joint corner is read here at all.
* The arrival model treats one arriving effector as engaging one target, Poisson in time. That is
  report 219's form, carried unchanged; this report does not improve the kinetics.
* Nothing here is a clinical recommendation.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_endoneurial_migration_refutation import CYCLE_DAYS

__all__ = [
    "ARRIVAL_MONTE_CARLO_SAMPLES",
    "CANINE_BLOOD_VOLUME_EVANS_BLUE_ML_PER_KG",
    "CANINE_BLOOD_VOLUME_ML_PER_KG",
    "CANINE_BLOOD_VOLUME_SD_ML_PER_KG",
    "CANINE_NERVE_ROOT_COHORT_SIZE",
    "CANINE_NERVE_ROOT_PERFUSION_ML_PER_MIN_PER_100G",
    "CANINE_NERVE_ROOT_PERFUSION_SD",
    "CANINE_NERVE_ROOT_PLASMA_VOLUME_ML_PER_100G",
    "CANINE_SPINAL_CORD_PERFUSION_ML_PER_MIN_PER_100G",
    "DISTAL_PERFUSION_ADVERSE_FACTOR",
    "KEPLER_PACKING_FRACTION",
    "LYMPHOBLAST_DIAMETER_SWEEP_UM",
    "SAPHENOUS_DRY_WEIGHT_FLOW_ML_PER_MIN_PER_G",
    "THE_ABSENCE_WAS_OF_A_SEARCH_TERM_NOT_A_MEASUREMENT",
    "THE_ADVERSE_CORNER_IS_READ_TO_BREAK_THE_CLAIM_NOT_TO_MAKE_IT",
    "THE_REFUSED_DENOMINATOR_ENTERS_ONLY_AS_A_RATIO",
    "THE_REQUIREMENT_CONSTRAINS_ONE_COMPOSITE",
    "THE_SWEEP_TESTS_ATTAINABILITY_NOT_CLOSURE",
    "TISSUE_DENSITY_G_PER_CM3",
    "OwnedInput",
    "decide_perfusion_owned_arrival",
    "nerve_mass_cancels",
    "packing_ceiling_per_gram",
    "perfusion_owned_arrival_claim",
    "report_219_mislocated_two_of_the_three",
    "required_extraction_days_per_target_cell",
    "requirement_at_density",
    "sweep_the_composite_requirement",
    "the_four_misfires_share_one_cause",
    "the_fourth_detector_keys_on_an_absolute_scale_too",
    "the_measured_root_is_outside_the_barrier",
    "the_owned_inputs",
    "the_refused_denominator_does_not_bind_alone",
    "the_sweep_is_not_a_closure_signal",
    "the_third_mistype_is_of_a_different_kind",
    "what_the_inversion_does_not_establish",
]


#: Canine spinal nerve-root regional blood flow, microspheres, eight Labradors. MEASURED.
#: PMID 7899983 (Hoy et al., Spine 1994).
CANINE_NERVE_ROOT_PERFUSION_ML_PER_MIN_PER_100G: float = 4.4
CANINE_NERVE_ROOT_PERFUSION_SD: float = 0.5
CANINE_NERVE_ROOT_COHORT_SIZE: int = 8

#: Spinal cord flow and nerve-root plasma volume from the same study, for context and for the
#: barrier statement it makes.
CANINE_SPINAL_CORD_PERFUSION_ML_PER_MIN_PER_100G: float = 10.4
CANINE_NERVE_ROOT_PLASMA_VOLUME_ML_PER_100G: float = 1.29

#: Canine blood volume, 51Cr/59Fe ratio method. MEASURED. PMID 2607738.
CANINE_BLOOD_VOLUME_ML_PER_KG: float = 89.8
CANINE_BLOOD_VOLUME_SD_ML_PER_KG: float = 6.8
#: The same dogs by Evans blue, which the source reports as significantly higher. Held to show the
#: between-method spread rather than to be averaged with the above.
CANINE_BLOOD_VOLUME_EVANS_BLUE_ML_PER_KG: float = 98.9

#: Control flow in undisturbed canine saphenous nerve, PMID 3380903, in mL/min/g **dry** weight.
#: Recorded and deliberately NOT converted: the source states no dry-to-wet ratio, so converting it
#: would invent the ratio. It is used for DIRECTION only -- distal nerve is below the root.
SAPHENOUS_DRY_WEIGHT_FLOW_ML_PER_MIN_PER_G: tuple[float, float] = (0.06, 0.16)

#: Factor by which distal nerve perfusion is taken BELOW the measured root value. **STIPULATED.**
#: Its only justification is the direction PMID 3380903 shows; the magnitude is chosen, and the
#: conclusion is reported with it applied so that the stipulation works against the route.
DISTAL_PERFUSION_ADVERSE_FACTOR: float = 2.0

#: Densest packing of equal spheres, the Kepler conjecture's value. A mathematical constant, which
#: is what makes the density ceiling a bound rather than a guess.
KEPLER_PACKING_FRACTION: float = 0.7404804896930611

#: Soft-tissue density, stipulated, used only to turn a per-volume ceiling into a per-gram one.
TISSUE_DENSITY_G_PER_CM3: float = 1.05

#: Neoplastic lymphoid cell diameter. **STIPULATED AND SWEPT.** The bracket is deliberately wide,
#: from a small lymphocyte to a large blast; the finding is reported across it. The small end is the
#: adverse one, because smaller cells pack more densely and so divide the arriving effectors further.
LYMPHOBLAST_DIAMETER_SWEEP_UM: tuple[float, float] = (6.0, 20.0)

#: Monte Carlo draws over the owned brackets.
ARRIVAL_MONTE_CARLO_SAMPLES: int = 20_000


THE_ABSENCE_WAS_OF_A_SEARCH_TERM_NOT_A_MEASUREMENT: str = (
    "Report 219 recorded that the canine endoneurial-circulation literature reports morphometry "
    "and qualitative regulation and not a rate. That is true of the term it searched. A canine "
    "nerve perfusion rate exists and is indexed under spinal nerve roots rather than endoneurium: "
    "microspheres, eight Labradors, 4.4 +/- 0.5 mL/min/100 g (PMID 7899983). An absence recorded "
    "from one query is an absence of a query, and this package has now made that mistake twice -- "
    "report 219 itself corrected an earlier 'zero PubMed hits' claim in the same way."
)

THE_REQUIREMENT_CONSTRAINS_ONE_COMPOSITE: str = (
    "The four inputs of the arrival model enter the requirement only through the combination "
    "E_extraction * tau_eff / N_target. Report 219 feared a product of three swept unknowns read "
    "at a joint corner, which is report 197's defect class; but the requirement does not ask for "
    "three numbers, it asks for one. Inverting for that composite is not the same act as sweeping "
    "three brackets, and the distinction is report 222's forward-versus-backward estimator."
)

THE_REFUSED_DENOMINATOR_ENTERS_ONLY_AS_A_RATIO: str = (
    "Report 140 refused N_target as a density and its refusal stands. It is not reopened here: no "
    "per-field count is used. The density is bounded from above by sphere packing, which is "
    "geometry rather than literature, and it enters the requirement only divided by persistence. "
    "So the refusal binds the route only in combination with an unowned residence time, and at "
    "the geometric ceiling the requirement is still attainable at the identity ceiling E = 1."
)

THE_ADVERSE_CORNER_IS_READ_TO_BREAK_THE_CLAIM_NOT_TO_MAKE_IT: str = (
    "A joint adverse corner of independent brackets manufactures a conclusion when it is used to "
    "ESTABLISH one; it is legitimate when it is used to TEST one. Here the corner -- smallest "
    "cell, Kepler packing, two-fold adverse distal perfusion, lowest dose, largest blood volume -- "
    "is read to try to break the finding that the requirement is attainable. It survives. Had it "
    "not survived, the finding would have been reported as refuted, which is the asymmetry that "
    "makes reading the corner honest."
)


THE_SWEEP_TESTS_ATTAINABILITY_NOT_CLOSURE: str = (
    "robustness.sweep takes its predicate in a parameter named `closes`, and returns "
    "ROBUSTLY_CLOSED when the predicate holds everywhere. This module's sweep asks whether the "
    "requirement is ATTAINABLE within one cycle at the identity ceiling E = 1 -- not whether the "
    "route closes. Its ROBUSTLY_CLOSED verdict therefore means 'nowhere in the diameter bracket is "
    "the requirement physically impossible', and reading it as closure would promote an open route "
    "on the strength of a parameter name. It is not wired into any RouteDecision, _decide_l6 still "
    "runs exactly one deciding sweep, and this is not it."
)


@dataclass(frozen=True, slots=True)
class OwnedInput:
    """One input of report 219's arrival model, with its ownership as it stands after this report."""

    symbol: str
    quantity: str
    owned: bool
    grade: str
    value: str
    source: str
    note: str

    def __post_init__(self) -> None:
        if not self.symbol or not self.quantity:
            raise ValueError("an input names its symbol and its quantity")
        if self.owned and not self.source:
            raise ValueError("an owned input names its source")
        if self.owned and self.grade not in {"MEASURED", "TRANSFERRED", "DERIVED"}:
            raise ValueError("an owned input carries a grade that can close")
        if not self.owned and self.grade != "UNOWNED":
            raise ValueError("an unowned input is graded UNOWNED, not given a closing grade")


def report_219_mislocated_two_of_the_three() -> dict[str, object]:
    """The correction, stated as a correction and not as a new finding."""
    return {
        "what_report_219_said": (
            "three of the arrival model's four inputs have no owner, and one of them -- N_target "
            "-- has been formally refused by report 140"
        ),
        "what_is_wrong_with_it": (
            "two of those three do have owners. Q_nerve is measured in dogs by microspheres "
            "(PMID 7899983) and the systemic term C_effector needs only canine blood volume, which "
            "is also measured (PMID 2607738). Report 219 searched for 'canine endoneurial blood "
            "flow'; the quantity is indexed under spinal nerve roots"
        ),
        "what_stands": (
            "N_target's refusal, which is report 140's and is not reopened, and E_extraction, "
            "which has no owner in nerve in any species"
        ),
        "ownership_before": 1,
        "ownership_after": 3,
        "n_inputs": 4,
        "the_refusal_was_right_about_the_shape": (
            "a product of three swept unknowns at a joint corner would have been report 197's "
            "defect. The error is in the count of unknowns, not in the standard applied to them"
        ),
        "this_is_the_second_time": (
            "report 219 corrected an earlier 'zero PubMed hits' claim of its own on the same "
            "quantity. The lesson taken then -- that the absence is of a quantity and not of a "
            "literature -- was the right lesson one step too early: the quantity was there under "
            "another heading"
        ),
    }


def the_measured_root_is_outside_the_barrier() -> dict[str, object]:
    """PMID 7899983 also measured the barrier claim, not only the flow."""
    return {
        "pmid": "7899983",
        "cohort": f"{CANINE_NERVE_ROOT_COHORT_SIZE} Labrador dogs",
        "method": "radioactive microspheres; plasma protein distribution spaces for permeability",
        "nerve_root_flow_ml_per_min_per_100g": (
            CANINE_NERVE_ROOT_PERFUSION_ML_PER_MIN_PER_100G,
            CANINE_NERVE_ROOT_PERFUSION_SD,
        ),
        "spinal_cord_flow_ml_per_min_per_100g": CANINE_SPINAL_CORD_PERFUSION_ML_PER_MIN_PER_100G,
        "nerve_root_plasma_volume_ml_per_100g": CANINE_NERVE_ROOT_PLASMA_VOLUME_ML_PER_100G,
        "the_barrier_statement": (
            "root vessels were significantly more permeable to albumin than cord vessels "
            "(P < 0.001), from which the source concludes that the spinal nerve roots lie OUTSIDE "
            "the blood-brain barrier"
        ),
        "why_that_matters_here": (
            "the penetration argument this package runs for the brain -- an equilibration time "
            "against a decomposition half-life -- is a barrier argument. A measured statement that "
            "the root is outside the barrier means the from-blood cell at the root is not governed "
            "by it, which is a different and weaker obstacle than the one L6's brain cells face"
        ),
        "distal_corroboration_ml_per_min_per_g_dry": SAPHENOUS_DRY_WEIGHT_FLOW_ML_PER_MIN_PER_G,
        "why_the_corroboration_is_not_combined": (
            "PMID 3380903's canine saphenous figure is per gram of DRY weight and its source "
            "states no dry-to-wet ratio. Converting it would invent the ratio, so it is carried "
            "here as a value and read for DIRECTION only -- distal nerve is below the root, which "
            "is what the stipulated adverse factor encodes"
        ),
        "what_it_does_not_say": (
            "nothing about distal endoneurium, which has its own blood-nerve barrier, and nothing "
            "about the fraction of a pass that transmigrates. Greater albumin permeability is not "
            "an extraction fraction for a cell"
        ),
    }


def the_owned_inputs() -> tuple[OwnedInput, ...]:
    """The four inputs, with ownership as it stands after this report's correction."""
    from canine_onc.escape.effector_burden_coupling import (
        MANUFACTURED_DOSE_MEAN_CELLS,
        MANUFACTURED_DOSE_SD_CELLS,
    )

    return (
        OwnedInput(
            symbol="Q_nerve",
            quantity="canine nerve perfusion per unit mass",
            owned=True,
            grade="MEASURED",
            value=(
                f"{CANINE_NERVE_ROOT_PERFUSION_ML_PER_MIN_PER_100G} +/- "
                f"{CANINE_NERVE_ROOT_PERFUSION_SD} mL/min/100 g"
            ),
            source=f"PMID 7899983, {CANINE_NERVE_ROOT_COHORT_SIZE} Labradors, microspheres",
            note=(
                "measured in spinal nerve ROOTS. Distal nerve is taken "
                f"{DISTAL_PERFUSION_ADVERSE_FACTOR}-fold below it on a stipulated factor whose "
                "only justification is the direction of PMID 3380903's dry-weight figure"
            ),
        ),
        OwnedInput(
            symbol="C_effector",
            quantity="circulating effector concentration",
            owned=True,
            grade="MEASURED",
            value=(
                f"{MANUFACTURED_DOSE_MEAN_CELLS / 1e6:.1f} +/- {MANUFACTURED_DOSE_SD_CELLS / 1e6:.1f} "
                f"x 10^6 cells over {CANINE_BLOOD_VOLUME_ML_PER_KG} +/- "
                f"{CANINE_BLOOD_VOLUME_SD_ML_PER_KG} mL/kg of blood"
            ),
            source="PMID 29254507 for the dose (via effector_burden_coupling); PMID 2607738 for "
            "canine blood volume",
            note=(
                "report 219 already called this owned as a dose parameter. What it needed and did "
                "not have was the volume to divide it by, which is measured"
            ),
        ),
        OwnedInput(
            symbol="E_extraction",
            quantity="fraction of one pass that adheres and transmigrates",
            owned=False,
            grade="UNOWNED",
            value="no value asserted; inverted against its identity ceiling of 1",
            source="",
            note=(
                "unmeasured in nerve in any species. Report 197's activation fold MULTIPLIES it "
                "and does not supply it. It is not swept between invented bounds"
            ),
        ),
        OwnedInput(
            symbol="N_target",
            quantity="endoneurial target population per unit mass",
            owned=False,
            grade="UNOWNED",
            value=(
                "bounded above by sphere packing rather than measured; no per-field count is used"
            ),
            source="",
            note=(
                "report 140's refusal stands and is not reopened. The geometric ceiling is a "
                "bound on the same quantity from a different direction, and it enters the "
                "requirement only as a ratio against persistence"
            ),
        ),
    )


def nerve_mass_cancels() -> dict[str, object]:
    """Why the requirement has one unowned degree of freedom and not three."""
    return {
        "report_219s_form": (
            "engagement per cycle = 1 - exp(-lambda*dt), "
            "lambda = Q_nerve * C_effector * E_extraction / N_target"
        ),
        "the_substitution": "C_effector = N_dose / V_blood",
        "what_cancels": (
            "the nerve's own mass. Arrivals per unit time scale with it through Q_nerve and the "
            "target count scales with it through N_target, so lambda does not depend on how much "
            "nerve is involved -- only on perfusion per gram and targets per gram"
        ),
        "the_reduced_requirement": (
            "E_extraction * tau_eff / N_target >= "
            "-ln(1 - R) * V_blood / (Q_nerve * N_dose)"
        ),
        "everything_on_the_right_is_owned": True,
        "everything_unowned_is_one_composite": True,
        "n_unowned_degrees_of_freedom": 1,
        "why_this_is_not_report_197s_defect": (
            "report 197's defect is reading a product of brackets at a joint corner to ESTABLISH a "
            "number. Inverting a requirement for the one composite it constrains asserts no value "
            "for any factor; it states what the factors must jointly satisfy. Report 222 drew the "
            "same distinction between a forward and a backward estimator"
        ),
        "what_tau_eff_is": (
            "the integral of the circulating effector concentration over the cycle, divided by its "
            "initial value: days of exposure at full concentration. It is NOT the cycle length, "
            "and it is unowned -- cell_therapy.PERSISTENCE_SWEEP_DAYS is a convention"
        ),
    }


def required_extraction_days_per_target_cell(
    mass_kg: float,
    *,
    perfusion_ml_per_min_per_100g: float = CANINE_NERVE_ROOT_PERFUSION_ML_PER_MIN_PER_100G,
    blood_volume_ml_per_kg: float = CANINE_BLOOD_VOLUME_ML_PER_KG,
    dose_cells: float | None = None,
    adverse_factor: float = DISTAL_PERFUSION_ADVERSE_FACTOR,
    requirement: float | None = None,
) -> float:
    """The whole requirement as one number: required ``E * tau_eff / N_target``, g-days per cell."""
    from canine_onc.escape.effector_burden_coupling import MANUFACTURED_DOSE_MEAN_CELLS
    from canine_onc.escape.l6_requirement_reconciliation import the_governing_requirement

    if mass_kg <= 0.0 or perfusion_ml_per_min_per_100g <= 0.0 or blood_volume_ml_per_kg <= 0.0:
        raise ValueError("mass, perfusion and blood volume are positive")
    if adverse_factor < 1.0:
        raise ValueError("the adverse factor works against the route; it is at least 1")
    dose = MANUFACTURED_DOSE_MEAN_CELLS if dose_cells is None else dose_cells
    if dose <= 0.0:
        raise ValueError("the dose is positive")
    req = (
        float(the_governing_requirement()["governing_figure"]) if requirement is None else requirement
    )
    if not 0.0 < req < 1.0:
        raise ValueError("the requirement is an engagement fraction strictly inside (0, 1)")
    c0_per_ml = dose / (blood_volume_ml_per_kg * mass_kg)
    q_ml_per_g_per_day = perfusion_ml_per_min_per_100g / 100.0 * 1440.0 / adverse_factor
    return -math.log(1.0 - req) / (q_ml_per_g_per_day * c0_per_ml)


def packing_ceiling_per_gram(diameter_um: float, *, packing: float = KEPLER_PACKING_FRACTION) -> float:
    """Most cells of this diameter a gram of tissue can hold. Geometry, not literature."""
    if diameter_um <= 0.0:
        raise ValueError("a diameter is positive")
    if not 0.0 < packing <= KEPLER_PACKING_FRACTION:
        raise ValueError("a packing fraction cannot exceed the Kepler bound")
    volume_cm3 = math.pi * (diameter_um * 1e-4) ** 3 / 6.0
    return packing / volume_cm3 / TISSUE_DENSITY_G_PER_CM3


def requirement_at_density(
    diameter_um: float,
    packing_fraction_of_ceiling: float,
    *,
    mass_kg: float = 20.0,
    adverse_factor: float = DISTAL_PERFUSION_ADVERSE_FACTOR,
) -> dict[str, float]:
    """Required ``E * tau_eff`` in days, at a density stated as a fraction of the packing ceiling."""
    if not 0.0 < packing_fraction_of_ceiling <= 1.0:
        raise ValueError("a density is a positive fraction of the ceiling, at most 1")
    rho = packing_ceiling_per_gram(diameter_um) * packing_fraction_of_ceiling
    per_cell = required_extraction_days_per_target_cell(mass_kg, adverse_factor=adverse_factor)
    days = per_cell * rho
    return {
        "targets_per_gram": rho,
        "required_e_times_tau_days": days,
        "required_e_if_tau_is_the_cycle": days / CYCLE_DAYS,
        "attainable_at_the_identity_ceiling_within_one_cycle": float(days <= CYCLE_DAYS),
    }


def the_refused_denominator_does_not_bind_alone(
    *, n: int = ARRIVAL_MONTE_CARLO_SAMPLES, seed: int = 0
) -> dict[str, object]:
    """Monte Carlo over the OWNED brackets at the geometric density ceiling. A negative result."""
    from canine_onc.escape.effector_burden_coupling import (
        MANUFACTURED_DOSE_MEAN_CELLS,
        MANUFACTURED_DOSE_SD_CELLS,
    )
    from canine_onc.escape.l6_migration_resolution import CANINE_CSF_VOLUME_COHORT_KG

    rnd = random.Random(seed)
    lo_d, hi_d = LYMPHOBLAST_DIAMETER_SWEEP_UM
    draws: list[float] = []
    for _ in range(n):
        q = rnd.gauss(
            CANINE_NERVE_ROOT_PERFUSION_ML_PER_MIN_PER_100G, CANINE_NERVE_ROOT_PERFUSION_SD
        )
        bv = rnd.gauss(CANINE_BLOOD_VOLUME_ML_PER_KG, CANINE_BLOOD_VOLUME_SD_ML_PER_KG)
        dose = rnd.gauss(MANUFACTURED_DOSE_MEAN_CELLS, MANUFACTURED_DOSE_SD_CELLS)
        mass = rnd.uniform(*CANINE_CSF_VOLUME_COHORT_KG)
        diameter = rnd.uniform(lo_d, hi_d)
        if q <= 0.0 or bv <= 0.0 or dose <= 0.0:
            continue
        per_cell = required_extraction_days_per_target_cell(
            mass, perfusion_ml_per_min_per_100g=q, blood_volume_ml_per_kg=bv, dose_cells=dose
        )
        draws.append(per_cell * packing_ceiling_per_gram(diameter))
    draws.sort()
    total = len(draws)
    if total == 0:  # pragma: no cover - defensive
        raise ValueError("every draw was rejected")

    def pct(p: float) -> float:
        return draws[min(total - 1, int(p * total))]

    impossible = sum(1 for v in draws if v > CYCLE_DAYS) / total
    return {
        "what_is_swept": (
            "the OWNED brackets only -- perfusion, blood volume, dose, body mass -- plus the "
            "STIPULATED cell-diameter bracket. E_extraction and tau_eff are not swept"
        ),
        "density_used": "the geometric packing ceiling, i.e. a nerve that is solid tumour",
        "n_samples": total,
        "required_e_times_tau_days_p05": pct(0.05),
        "required_e_times_tau_days_median": pct(0.5),
        "required_e_times_tau_days_p95": pct(0.95),
        "fraction_impossible_at_the_identity_ceiling": impossible,
        "the_finding": (
            "at the densest packing geometry permits, and with distal perfusion taken two-fold "
            "adverse, the requirement is a few effector-days per target. It exceeds what one cycle "
            "could supply even at E = 1 in a small minority of draws, so the refused denominator "
            "does not by itself refute the cell"
        ),
        "what_it_is_not": (
            "evidence that the extraction fraction or the residence time take any particular "
            "value. A requirement shown to be attainable is not a mechanism shown to attain it"
        ),
        "direction_of_the_stipulations": (
            "every stipulation -- the two-fold distal factor, the packing ceiling, the small end of "
            "the diameter bracket -- works AGAINST the route, so the requirement reported is an "
            "upper bound on the requirement"
        ),
    }


def sweep_the_composite_requirement(*, n: int = 2000, seed: int = 0):
    """Attainability within one cycle at the identity ceiling, swept over the diameter bracket.

    A standalone sweep. ``_decide_l6`` still runs exactly one deciding sweep, and this is not it.
    """
    from canine_onc.escape.robustness import sweep

    per_cell = required_extraction_days_per_target_cell(20.0)
    lo, hi = LYMPHOBLAST_DIAMETER_SWEEP_UM
    return sweep(
        "neoplastic lymphoid cell diameter (um), at the geometric packing ceiling",
        lo,
        hi,
        lambda d: per_cell * packing_ceiling_per_gram(d) <= CYCLE_DAYS,
        n=n,
        seed=seed,
    )


def the_third_mistype_is_of_a_different_kind() -> dict[str, object]:
    """A side finding, continuing report 223's: this one no dimension check would catch.

    ``KEPLER_PACKING_FRACTION`` matches the pattern table's ``_fraction`` and is typed
    ``POPULATION_FRACTION``, taking ``constants_with_an_inferable_kind`` from 287 to 288. It is the
    third mistype in two reports from the same name-matching inference, and the first of a kind the
    detector report 178 named would NOT fix. Report 223's two were dimensional: a time in hours
    labelled days, an area per time labelled a rate. A packing fraction and a population fraction
    are **both dimensionless**, so there is no dimension to compare -- the error is semantic, and
    only meaning distinguishes the densest arrangement of spheres from the share of a cell
    population. That is a second, distinct gap, and naming it is this function's whole purpose.

    The constant is not renamed. ``KEPLER_PACKING_FRACTION`` is the quantity's name.
    """
    return {
        "constant": "KEPLER_PACKING_FRACTION",
        "inferred_kind": "POPULATION_FRACTION",
        "correct_kind": "a geometric packing fraction, for which the table has no entry",
        "count_before": 287,
        "count_after": 288,
        "is_the_same_blindness_as_report_223s": False,
        "why_not": (
            "report 223's two mistypes are dimensional -- hours read as days, an area per time "
            "read as a rate -- and the unit-within-dimension detector report 178 named would catch "
            "both. Both quantities here are DIMENSIONLESS, so no dimension check separates them. "
            "The distinction is semantic and the gap is a different one"
        ),
        "the_detector_this_wants": (
            "a kind table with entries for the dimensionless kinds it already distinguishes in its "
            "incompatibility set -- STAGE_SHARE, AXIS_RATIO, POPULATION_FRACTION -- extended so "
            "that a name matching `_fraction` is not assumed to be a population's. Until then a "
            "dimensionless constant's kind cannot be inferred from its name at all"
        ),
        "raises_a_finding_today": False,
        "why_not_today": (
            "no comparison in this module puts the packing fraction against a quantity of another "
            "kind; it is multiplied and divided, never compared"
        ),
        "what_was_not_done": "the constant was not renamed. That is the quantity's name",
    }


def the_fourth_detector_keys_on_an_absolute_scale_too() -> dict[str, object]:
    """The saturation scan flags this module's estimator, and the flag is about the scan.

    ``estimator_saturation_audit.saturation_scan`` reported
    ``required_extraction_days_per_target_cell`` as plateauing over most of its probe grid; the
    figures are read from the live scan rather than transcribed. The function does not plateau. It is **strictly linear in body mass** across the
    whole probe grid, running from about 9.1e-17 to 9.1e-05 g-days per cell, which is eleven orders
    of magnitude of variation. What flagged it is the scan's plateau test, which compares
    consecutive outputs against an **absolute** tolerance of 1e-9 -- and this quantity's entire
    owned range is beneath that tolerance, because a requirement expressed per single target cell is
    naturally a very small number.

    The function is NOT rescaled to a friendlier unit to clear the detector. Rescaling a quantity so
    an audit stops reporting it is the defect the audits exist to catch. The flag is triaged
    LEGITIMATE in ``triage_table`` with this reason, and the count is repinned.
    """
    from canine_onc.escape.estimator_saturation_audit import saturation_scan

    flagged = next(
        f for f in saturation_scan() if f.name == "required_extraction_days_per_target_cell"
    )
    return {
        "detector": "estimator_saturation_audit.saturation_scan",
        "flagged": flagged.name,
        # Read from the live scan, not transcribed. An earlier draft hardcoded 0.7059 here, and
        # defect_class_audit.unowned_rate_literals reported it -- correctly: a figure the detector
        # itself produces, copied into prose, is a stale claim waiting to happen. That finding is
        # the one TRUE positive among the five this module drew.
        "plateau_fraction_reported": flagged.plateau_fraction,
        "plateau_value_reported": flagged.plateau_value,
        "the_function_actually_plateaus": False,
        "why_it_fires": (
            "the plateau test is abs(out[i] - out[i-1]) <= 1e-9, an ABSOLUTE tolerance. A "
            "requirement per single target cell is of order 1e-9 g-days, so every consecutive "
            "difference is beneath the tolerance even where the function varies by orders of "
            "magnitude"
        ),
        "evidence_it_is_monotone": (
            "the function is exactly proportional to body mass and exactly inverse in perfusion and "
            "in dose; those three scalings are asserted in the suite against the closed form"
        ),
        "the_detector_this_wants": (
            "a RELATIVE plateau tolerance, or normalisation by the output's own scale before the "
            "comparison. Until then the scan cannot see a plateau in any quantity whose natural "
            "magnitude is below 1e-9, and cannot see its absence either"
        ),
        "triaged": "LEGITIMATE",
        "what_was_not_done": (
            "the function was not rescaled to larger units to clear the detector. Choosing a unit "
            "so an audit stops reporting is exactly the defect the audits exist to catch"
        ),
    }


def the_four_misfires_share_one_cause() -> dict[str, object]:
    """Reports 223 and 224 tripped four detectors, and each keyed on a bare magnitude.

    Taken one at a time these look like four unrelated nuisances. Taken together they are one
    finding: **every one of these detectors decides by a number's magnitude or its name, and none
    of them holds the number's scale, dimension or meaning.** That is the common cause, and it is
    worth stating because the remedy for all four is the same kind of change -- attach to each
    constant and each estimator what the quantity IS, not only what it reads as.
    """
    return {
    "n_misfires": 4,
        "over_two_reports": ("223", "224"),
        "the_common_cause": (
            "each detector decides from a bare magnitude or a bare name. None of them carries "
            "the quantity's dimension, unit, scale or meaning, so each is blind in the "
            "direction its own key is blind in"
        ),
        "the_four": (
            (
                "defect_class_audit.duplicate_ownership",
                "report 223",
                "false positive",
                "keys on VALUE: a diffusivity and a per-division probability share 1e-06",
            ),
            (
                "kind_agreement_audit.constant_kinds",
                "report 223",
                "latent false negative",
                "keys on NAME: hours typed as days, an area per time typed as a rate",
            ),
            (
                "kind_agreement_audit.constant_kinds",
                "report 224",
                "latent false negative",
                (
                    "keys on NAME: a packing fraction typed as a population fraction, where "
                    "both are dimensionless so no dimension check would separate them"
                ),
            ),
            (
                "estimator_saturation_audit.saturation_scan",
                "report 224",
                "false positive",
                (
                    "keys on an ABSOLUTE difference: a quantity naturally of order 1e-9 "
                    "cannot exceed a 1e-9 plateau tolerance however much it varies"
                ),
            ),
        ),
        "what_was_tuned_away": (
            "nothing. No constant renamed, no literal rewritten, no estimator rescaled. Four "
            "counts repinned with the reasons recorded in code"
        ),
        "and_one_true_positive": (
            "a fifth finding, and this one is NOT a misfire. defect_class_audit's "
            "unowned_rate_literals reported a bare 0.7059 in this module -- the plateau fraction, "
            "transcribed from the saturation scan into the very function that discusses it. The "
            "detector was right: a figure a detector produces, copied into prose, is a stale claim "
            "waiting to happen. It is now read from the live scan. The audits are not simply noisy; "
            "four of five findings were about the detectors and the fifth was about this code"
        ),
        "n_true_positives": 1,
        "the_remedy_is_one_kind_of_change": (
            "attach to each constant and each estimator what the quantity IS -- dimension, "
            "unit, and for a dimensionless quantity its kind -- rather than inferring it from "
            "the digits or the spelling. Report 178 named the dimensional half of this and "
            "nothing has built it"
        ),
        "why_this_is_recorded_rather_than_fixed_here": (
            "building it would change what every audit in the package reports, which is a "
            "larger act than either of these reports, and doing it inside a report whose "
            "subject is a nerve would bury it"
        ),
    }


def the_sweep_is_not_a_closure_signal() -> dict[str, object]:
    """A guard on this module's own output, because the verdict vocabulary invites a misreading."""
    result = sweep_the_composite_requirement()
    return {
        "the_predicate": (
            "required E * tau_eff at the geometric density ceiling is at most one cycle -- i.e. "
            "the requirement is not physically impossible at the identity ceiling E = 1"
        ),
        "the_predicate_is_not": "that the route closes, or that any conjunct is met",
        "verdict": str(result.verdict),
        "closed_fraction": result.closed_fraction,
        "what_the_verdict_means_here": (
            "nowhere in the stipulated diameter bracket is the requirement impossible. It says "
            "nothing about whether the extraction fraction or the residence time reach it"
        ),
        "wired_into_a_route_decision": False,
        "l6_deciding_sweep_is_elsewhere": (
            "lymphoma_closure_program._decide_l6 runs exactly one deciding sweep, on the measured "
            "equilibration time since report 221. This is not it"
        ),
        "why_this_guard_exists": THE_SWEEP_TESTS_ATTAINABILITY_NOT_CLOSURE,
    }


def perfusion_owned_arrival_claim() -> Claim:
    """The claim. DERIVED: an inversion over two newly located canine measurements."""
    correction = report_219_mislocated_two_of_the_three()
    mc = the_refused_denominator_does_not_bind_alone()
    return Claim(
        name="l6_perfusion_owned_arrival",
        statement=(
            f"two of the three inputs report 219 recorded as unowned in L6's last live cell are "
            f"MEASURED in dogs and were mislocated rather than missing: nerve perfusion at "
            f"{CANINE_NERVE_ROOT_PERFUSION_ML_PER_MIN_PER_100G} +/- "
            f"{CANINE_NERVE_ROOT_PERFUSION_SD} mL/min/100 g by microspheres in "
            f"{CANINE_NERVE_ROOT_COHORT_SIZE} Labradors (PMID 7899983, which also measures the "
            f"roots to lie OUTSIDE the blood-brain barrier), and canine blood volume at "
            f"{CANINE_BLOOD_VOLUME_ML_PER_KG} +/- {CANINE_BLOOD_VOLUME_SD_ML_PER_KG} mL/kg "
            f"(PMID 2607738). Ownership moves from {correction['ownership_before']} of 4 to "
            f"{correction['ownership_after']} of 4. The nerve's mass cancels and the requirement "
            f"reduces to ONE composite, E_extraction * tau_eff / N_target, so no product of three "
            f"brackets is read at a corner. At the densest packing geometry permits and with "
            f"distal perfusion taken two-fold adverse, the requirement is a median of "
            f"{float(mc['required_e_times_tau_days_median']):.2f} effector-days per target "
            f"(p05 {float(mc['required_e_times_tau_days_p05']):.2f}, p95 "
            f"{float(mc['required_e_times_tau_days_p95']):.2f}), impossible at the identity ceiling "
            f"E = 1 in only {float(mc['fraction_impossible_at_the_identity_ceiling']):.2%} of "
            f"draws. Report 140's refused denominator therefore does not refute this cell on its "
            f"own. This does NOT close binding_stratum_served: the extraction fraction and the "
            f"residence time remain unowned, and an attainable requirement is not an attained one"
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "report 219's arrival-rate model, unchanged in form, inverted over two canine "
                "measurements it did not locate (PMIDs 7899983, 2607738), the in-package effector "
                "dose (PMID 29254507) and a sphere-packing ceiling on target density"
            ),
            note=(
                "no new measurement and no new model. Every stipulation works against the route, "
                "so the requirement computed is an upper bound on the requirement. The adverse "
                "joint corner is read to TEST the finding, not to establish it"
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis=(
                "the binding peripheral-nerve stratum, from-blood cellular cell of report 219's "
                "sixteen -- the cell report 219 left with its magnitude unowned. No other cell "
                "and no other route is touched"
            ),
            stipulated_inputs=(
                (
                    "that distal nerve perfusion is at most "
                    f"{DISTAL_PERFUSION_ADVERSE_FACTOR}-fold below the measured root value -- the "
                    "direction is from PMID 3380903, the magnitude is chosen"
                ),
                (
                    "that neoplastic lymphoid cells are 6-20 um in diameter, stipulated and swept, "
                    "with the small and adverse end carried through"
                ),
                (
                    "that soft tissue is 1.05 g/cm^3, used only to express a per-volume geometric "
                    "ceiling per gram"
                ),
                (
                    "that the CSF-volume cohort's 7.5-35 kg body-mass range stands for a canine "
                    "body-mass range here -- a quantity-class reuse in report 207's sense, "
                    "declared rather than silent"
                ),
            ),
        ),
        load_bearing=True,
        tags=("l6", "self-correction", "requirement-named", "mechanism"),
    )


def decide_perfusion_owned_arrival() -> dict[str, object]:
    """The decision. Two inputs owned, one composite named, and the route unmoved."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    decision = _decide_l6()
    summary = program_closure_summary()
    correction = report_219_mislocated_two_of_the_three()
    mc = the_refused_denominator_does_not_bind_alone()
    return {
        "act_performed": (
            "report 219's refusal of the physiological decomposition revisited: two of its three "
            "unowned inputs located as canine measurements, the degrees of freedom reduced from "
            "three to one, and the requirement on that one computed"
        ),
        "cell": ("peripheral nerve (neurolymphomatosis)", "from blood", "cellular diapedesis"),
        "state_before": "existence established, magnitude unowned",
        "state_after": "magnitude is one composite with a computed, attainable requirement",
        "ownership_before": correction["ownership_before"],
        "ownership_after": correction["ownership_after"],
        "n_unowned_degrees_of_freedom": 1,
        "required_e_times_tau_days_median": mc["required_e_times_tau_days_median"],
        "fraction_impossible_at_the_identity_ceiling": mc[
            "fraction_impossible_at_the_identity_ceiling"
        ],
        "conjuncts_unmet": tuple(c.name for c in decision.closure_conjuncts if not c.met),
        "n_unmet": sum(1 for c in decision.closure_conjuncts if not c.met),
        "l6_status": decision.status,
        "route_moved": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "conjunction_holds": summary["conjunction_holds"],
        "what_remains": (
            "the extraction fraction and the circulating residence time, as one product, and "
            "report 223's convective velocity for the other cell"
        ),
        "status": (
            "REPORT 219'S REFUSAL RESTED ON THREE UNOWNED INPUTS. TWO OF THEM ARE MEASURED IN DOGS "
            "AND WERE MISLOCATED BY A SEARCH TERM. THE REQUIREMENT REDUCES TO ONE COMPOSITE AND IS "
            "ATTAINABLE AT EVERY DENSITY GEOMETRY PERMITS, SO THE REFUSED DENOMINATOR DOES NOT "
            "BIND ALONE. THAT NAMES A NUMBER WHERE THERE WAS NONE AND CLOSES NOTHING: "
            "binding_stratum_served STAYS UNMET, L6 STAYS PARTIAL, THE PROGRAMME STAYS NOT DURABLE."
        ),
    }


def what_the_inversion_does_not_establish() -> tuple[str, ...]:
    """The limits, stated as limits."""
    return (
        (
            "It does not close L6 and does not meet binding_stratum_served. It converts an "
            "unowned magnitude into a named requirement, which shrinks the unknown without "
            "discharging it."
        ),
        (
            "It asserts no value for E_extraction. The fraction of a pass that adheres and "
            "transmigrates is unmeasured in nerve in any species, and nothing here supplies it."
        ),
        (
            "It asserts no value for tau_eff either. The composite is a product of two unowned "
            "quantities, and a requirement on a product is weaker than a requirement on a factor."
        ),
        (
            "The perfusion is measured in spinal nerve ROOTS. The two-fold adverse factor for "
            "distal nerve is stipulated; only its direction is evidenced."
        ),
        (
            "A nerve at Kepler packing has no vascular space, so the measured perfusion and the "
            "ceiling density cannot both hold. The corner is read because it is adverse, not "
            "because it is physical."
        ),
        (
            "Greater albumin permeability in the root is not a cell extraction fraction. The "
            "barrier statement weakens one obstacle; it does not supply the missing quantity."
        ),
        (
            "The arrival kinetics are report 219's: one arrival engages one target, Poisson in "
            "time. No better kinetics are offered and the model's form is not this report's work."
        ),
        (
            "Nothing here bears on the from-CSF cell, which report 223 refuted for migration and "
            "diffusion, nor on the convective term it left unowned."
        ),
        (
            "The correction of report 219 is a correction of a search, not of its standard. Its "
            "refusal of a three-bracket product at a joint corner was and remains right."
        ),
        (
            "No canine measurement of leucocyte extraction into nerve was found. The requirement "
            "named here is what such a measurement would be read against."
        ),
        "Outputs are hypotheses. Nothing here is a clinical recommendation.",
    )
