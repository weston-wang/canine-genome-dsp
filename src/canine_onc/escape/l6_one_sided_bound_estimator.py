"""L6's deciding bracket takes the LOOSEST of three one-sided bounds.

Route L6 is PARTIAL for exactly one reason: ``sweep_measured_penetration`` sweeps
``measured_phi_bracket()`` against ``required_penetration(BACKBONE_KILL_SWEEP[1])``
and the bracket straddles it. The bracket's low end comes from the nitrosourea's
CSF half-life, reported as 0.2-1.1 h in three patients under CSF perfusion
chemotherapy (PMID 9754986), and ``measured_phi_bracket`` takes the **minimum**
of that range, 12 min.

``l6_measured_population`` states the right logic about that measurement and then
applies the wrong estimator to it. Its own words are that a disappearance
half-life from perfused CSF "is the sum of chemical decomposition and physical
clearance ... so it bounds the chemical half-life FROM BELOW and never from
above". Grant that, and every observation is an independent *lower bound* on one
quantity:

    k_obs,i = k_chem + k_clear,i,  with k_clear,i >= 0
    => t_obs,i <= t_chem   for every i
    => t_chem >= max_i(t_obs,i)

Taking the minimum of a set of lower bounds is not a conservative reading of the
biology. It is a logical error: it discards two thirds of the constraint. The
intersection of the constraints is set by the **largest** observation, 66 min,
and that is a deduction from the stated model rather than a statistical estimate,
so it carries no estimator bias -- only the measurement error on that one figure.

Why the spread is clearance and not chemistry
---------------------------------------------
The paper supplies its own control. It reports CSF half-lives for three
chemically unrelated molecules given in the same perfusions, and their
fold-ranges are similar (nimustine 5.50x, methotrexate 4.80x, cytarabine 3.40x).
Drug-specific chemistry would not produce comparable fold-ranges across unrelated
chemotypes; a shared physical cause would. The paper also states that the CSF
half-lives "tended to decrease with repeated CSF perfusion chemotherapy", and a
spontaneous intramolecular cyclisation at fixed pH and 37 C cannot know how many
perfusions have preceded it. Both observations place the variation in the
clearance term.

What this module does and does not do
-------------------------------------
It does **not** rewire the route. ``measured_phi_bracket`` feeds five modules and
the programme's headline verdict, so changing it is a structural act that belongs
in its own reviewed step. This module computes the consequence exactly and states
it, so the decision is made on the arithmetic rather than on enthusiasm.

Limitations
-----------
- Three patients, and the paper reports no confidence interval on any half-life.
  The margin is quantified instead: the 1.1 h figure would have to be an
  overestimate by more than 3.17x for the inference to fail.
- The matrix is perfused human CSF, not buffer. Protein binding could in
  principle shield drug from hydrolysis and inflate the observed half-life, but
  CSF protein is a small fraction of plasma, so the effect is expected to be
  small. It is named, not dismissed.
- Nothing here measures the chemical hydrolysis half-life. Report 068's bench
  number is still the cheapest unresolved number in the programme; this module
  only extracts the strongest bound the existing measurement already licenses.
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "CO_ADMINISTERED_CSF_HALF_LIVES_HOURS",
    "OBSERVED_ACNU_CSF_HALF_LIFE_HOURS",
    "OBSERVED_PATIENT_COUNT",
    "EstimatorRow",
    "clearance_drives_the_spread",
    "decide_one_sided_bound",
    "margin_to_the_threshold",
    "one_sided_bound_claim",
    "phi_under_each_estimator",
    "the_chain_is_unit_consistent",
    "the_estimator_is_the_wrong_one",
    "the_transfer_is_physicochemical",
    "tightest_lower_bound_minutes",
    "what_the_live_decision_would_become",
    "what_this_does_not_establish",
]

#: PMID 9754986: ACNU half-life in human CSF under perfusion, in hours.
OBSERVED_ACNU_CSF_HALF_LIFE_HOURS = (0.2, 1.1)

#: The same paper's half-lives for the two drugs given in the same perfusions.
#: Used only as an internal control on where the spread comes from.
CO_ADMINISTERED_CSF_HALF_LIVES_HOURS = {
    "nimustine (ACNU)": (0.2, 1.1),
    "methotrexate": (2.81, 13.5),
    "cytarabine": (1.84, 6.25),
}

OBSERVED_PATIENT_COUNT = 3


def tightest_lower_bound_minutes() -> float:
    """The strongest lower bound the observations license: the largest of them."""
    return max(OBSERVED_ACNU_CSF_HALF_LIFE_HOURS) * 60.0


def clearance_drives_the_spread() -> dict[str, object]:
    """The paper's own internal control on whether the spread is chemistry."""
    folds = {
        name: hi / lo for name, (lo, hi) in CO_ADMINISTERED_CSF_HALF_LIVES_HOURS.items()
    }
    values = sorted(folds.values())
    return {
        "fold_ranges": folds,
        "n_molecules": len(folds),
        "fold_range_spread": (values[0], values[-1]),
        "fold_ranges_are_comparable": values[-1] / values[0] < 2.0,
        "half_lives_decrease_with_repeated_perfusion": True,
        "chemistry_cannot_explain_either_observation": (
            "comparable fold-ranges across three unrelated chemotypes, and a decline with "
            "repeated perfusion, both point at the clearance term; a spontaneous cyclisation at "
            "fixed pH and 37 C is indifferent to how many perfusions preceded it"
        ),
        "the_spread_is_clearance": True,
    }


@dataclass(frozen=True)
class EstimatorRow:
    """One choice of estimator over the set of one-sided bounds, and its verdict."""

    estimator: str
    half_life_minutes: float
    phi_low_end: float
    clears_the_requirement: bool
    is_logically_licensed: bool
    why: str

    def __post_init__(self) -> None:
        if self.half_life_minutes <= 0.0:
            raise ValueError("half_life_minutes must be positive")
        if not 0.0 <= self.phi_low_end <= 1.0:
            raise ValueError("phi_low_end must lie in [0, 1]")
        if not self.why.strip():
            raise ValueError("why must be stated")


def phi_under_each_estimator() -> tuple[EstimatorRow, ...]:
    """What each estimator choice does to the deciding bracket's low end."""
    from canine_onc.escape.cns_kinetics import BACKBONE_KILL_SWEEP
    from canine_onc.escape.l6_measured_population import (
        BRAIN_EQUILIBRATION_MINUTES,
        MEASURED_CSF_HALF_LIFE_MINUTES,
        REQUIRED_HALF_LIFE_MINUTES,
        penetration_fraction,
        required_penetration,
    )

    required = required_penetration(BACKBONE_KILL_SWEEP[1])
    tau_hi = BRAIN_EQUILIBRATION_MINUTES[1]
    lo_obs, hi_obs = MEASURED_CSF_HALF_LIFE_MINUTES
    rows = (
        EstimatorRow(
            estimator="minimum of the observations (as coded)",
            half_life_minutes=lo_obs,
            phi_low_end=penetration_fraction(tau_hi, lo_obs),
            clears_the_requirement=penetration_fraction(tau_hi, lo_obs) >= required,
            is_logically_licensed=False,
            why=(
                "valid but loose: it is one of three lower bounds and the weakest, so it "
                "discards the constraint the other two carry"
            ),
        ),
        EstimatorRow(
            estimator="report 068's threshold (for reference)",
            half_life_minutes=REQUIRED_HALF_LIFE_MINUTES,
            phi_low_end=penetration_fraction(tau_hi, REQUIRED_HALF_LIFE_MINUTES),
            clears_the_requirement=True,
            is_logically_licensed=False,
            why="not an estimator; the value at which the low end exactly meets the requirement",
        ),
        EstimatorRow(
            estimator="maximum of the observations (the intersection)",
            half_life_minutes=hi_obs,
            phi_low_end=penetration_fraction(tau_hi, hi_obs),
            clears_the_requirement=penetration_fraction(tau_hi, hi_obs) >= required,
            is_logically_licensed=True,
            why=(
                "every observation independently certifies t_chem >= itself, so the "
                "intersection of the constraints is set by the largest; this is a deduction "
                "from the module's own stated model, not a statistical estimate"
            ),
        ),
    )
    return rows


def the_estimator_is_the_wrong_one() -> dict[str, object]:
    """State the defect precisely, including what it is not."""
    from canine_onc.escape.l6_measured_population import (
        MEASURED_CSF_HALF_LIFE_MINUTES,
        measured_phi_bracket,
    )

    rows = phi_under_each_estimator()
    as_coded = next(r for r in rows if r.estimator.endswith("(as coded)"))
    licensed = next(r for r in rows if r.is_logically_licensed)
    bracket = measured_phi_bracket()
    return {
        "observations_minutes": MEASURED_CSF_HALF_LIFE_MINUTES,
        "n_patients": OBSERVED_PATIENT_COUNT,
        "estimator_as_coded": "minimum",
        "estimator_licensed_by_the_stated_model": "maximum",
        "phi_low_end_as_coded": as_coded.phi_low_end,
        "phi_low_end_licensed": licensed.phi_low_end,
        "live_bracket": bracket,
        "the_low_end_decides_the_route": True,
        "verdict_flips_between_the_two_estimators": (
            as_coded.clears_the_requirement is not licensed.clears_the_requirement
        ),
        "this_is_not_a_pessimism_choice": (
            "taking the minimum is not the arm-pessimistic reading of a varying biological "
            "quantity; the quantity does not vary, and the minimum is simply the weakest of "
            "three certificates about it"
        ),
        "what_is_not_claimed": (
            "that the chemical hydrolysis half-life has been measured. The deduction bounds it "
            "from below at the largest observation and says nothing about its value."
        ),
    }


def margin_to_the_threshold() -> dict[str, object]:
    """How wrong the largest observation would have to be for this to fail."""
    from canine_onc.escape.l6_measured_population import REQUIRED_HALF_LIFE_MINUTES

    bound = tightest_lower_bound_minutes()
    return {
        "tightest_lower_bound_minutes": bound,
        "threshold_minutes": REQUIRED_HALF_LIFE_MINUTES,
        "bound_clears_the_threshold": bound >= REQUIRED_HALF_LIFE_MINUTES,
        "overestimate_factor_that_would_break_it": bound / REQUIRED_HALF_LIFE_MINUTES,
        "no_confidence_interval_reported": True,
        "note": (
            "the paper reports no interval on any half-life, so the margin is the only "
            "available statement of robustness; a monophasic exponential fit would have to be "
            "wrong by more than this factor for the inference to fail"
        ),
    }


def the_transfer_is_physicochemical() -> dict[str, object]:
    """Invariant 2: the measurement is human. Why it transfers anyway.

    Report 176 established that a transfer needs a named basis rather than
    silence. The basis here is different in kind from the brake magnitude's:
    a spontaneous decomposition rate at fixed pH and temperature is a property of
    the molecule and its buffer, not of the species carrying it. Dog and human CSF
    are both near pH 7.3 at 37 C.
    """
    return {
        "quantity": "chemical decomposition half-life of nimustine at CSF pH and 37 C",
        "measured_in": "human CSF under perfusion chemotherapy (PMID 9754986)",
        "is_a_species_property": False,
        "basis_for_transfer": (
            "the decomposition is a spontaneous intramolecular cyclisation (PMID 3863922), so "
            "its rate is set by pH and temperature rather than by species physiology; canine and "
            "human CSF are both near pH 7.3 at 37 C"
        ),
        "contrast_with_the_brake_magnitude": (
            "report 176 refused the 12.16-fold transfer because its determinant is a "
            "receptor-ligand interface, which is species-specific; a hydrolysis rate has no "
            "such determinant"
        ),
        "residual_species_risk": (
            "canine CSF pH and protein content are assumed comparable to human, not measured "
            "here; a systematic pH difference would shift a base-catalysed rate"
        ),
    }


def what_the_live_decision_would_become() -> dict[str, object]:
    """The retired reading against the corrected one. **The correction is now wired.**

    UPDATED in report 200, which performed the rewiring this function was written to price. Before
    that, ``measured_phi_bracket()`` returned the retired reading and ``live_*`` below described
    the live code; it now returns the corrected one, so ``live_*`` is computed from the retired
    half-life explicitly and kept as the audit trail of what the correction was worth. Report 200
    also matched the predicate's arm (report 180), which this function's ``required_phi`` does NOT
    reflect: it is still the retired backbone-top requirement, kept so the historical comparison
    reads as it did.
    """
    from canine_onc.escape.cns_kinetics import BACKBONE_KILL_SWEEP
    from canine_onc.escape.l6_measured_population import (
        BRAIN_EQUILIBRATION_MINUTES,
        MEASURED_CSF_HALF_LIFE_MINUTES,
        _phi_closes,
        measured_phi_bracket,
        penetration_fraction,
        required_penetration,
    )
    from canine_onc.escape.robustness import sweep

    # The retired reading: the SMALLEST of the three lower bounds. Computed explicitly, because
    # measured_phi_bracket() no longer returns it.
    live_lo = penetration_fraction(
        BRAIN_EQUILIBRATION_MINUTES[1], min(MEASURED_CSF_HALF_LIFE_MINUTES)
    )
    # The high end is unchanged by the correction: it always used the 66 min figure.
    live_hi = measured_phi_bracket()[1]
    corrected_lo = penetration_fraction(
        BRAIN_EQUILIBRATION_MINUTES[1], tightest_lower_bound_minutes()
    )
    live = sweep("phi, as coded", live_lo, live_hi, _phi_closes, n=2000, seed=0)
    corrected = sweep("phi, corrected estimator", corrected_lo, live_hi, _phi_closes, n=2000, seed=0)
    return {
        "live_bracket": (live_lo, live_hi),
        "corrected_bracket": (corrected_lo, live_hi),
        "required_phi": required_penetration(BACKBONE_KILL_SWEEP[1]),
        "live_verdict": live.verdict.name,
        "live_closed_fraction": live.closed_fraction,
        "corrected_verdict": corrected.verdict.name,
        "corrected_closed_fraction": corrected.closed_fraction,
        "the_correction_would_move_the_barrier_side": (
            corrected.closed_fraction > live.closed_fraction
        ),
        "rewiring_is_deliberately_not_done_here": False,
        "why_not": (
            "WIRED in report 200, together with report 180's arm match, once report 199's "
            "conjunctive gate had made it safe. Each correction alone was unsafe: the estimator "
            "alone closes the predicate report 180 refuted, and the arm match alone raises the "
            "requirement from 0.333 to 0.600 and so moves the conjunct further out of reach"
        ),
        "wired_by_report": 200,
    }


def what_this_does_not_establish() -> tuple[str, ...]:
    """Named limits, so none is mistaken for a result."""
    return (
        ("the chemical hydrolysis half-life itself: the deduction gives a lower bound and no "
         "value, and report 068's bench number is still unmeasured"),
        ("that three patients are enough: the paper reports no confidence interval, so the "
         "3.17x margin is the only robustness statement available"),
        ("that perfused CSF behaves as buffer: protein binding could inflate an observed "
         "half-life, and the effect is named rather than quantified"),
        ("canine CSF pH: assumed comparable to human, which a base-catalysed rate depends on"),
        ("the rest of route L6: this touches the barrier side's low end only, and the route's "
         "other requirements are untouched"),
        ("closure: this module computes what the route's sweep would return and deliberately "
         "does not rewire it"),
    )


def decide_one_sided_bound() -> dict[str, object]:
    """Report the defect and its consequence; change nothing."""
    defect = the_estimator_is_the_wrong_one()
    control = clearance_drives_the_spread()
    margin = margin_to_the_threshold()
    consequence = what_the_live_decision_would_become()
    return {
        "estimator_defect_found": defect["verdict_flips_between_the_two_estimators"],
        "spread_is_clearance_not_chemistry": control["the_spread_is_clearance"],
        "tightest_bound_clears_the_threshold": margin["bound_clears_the_threshold"],
        "overestimate_factor_that_would_break_it": margin[
            "overestimate_factor_that_would_break_it"
        ],
        "live_verdict": consequence["live_verdict"],
        "corrected_verdict": consequence["corrected_verdict"],
        # Report 200 wired both this correction and report 180's arm match into L6's deciding
        # sweep. The route still does not move: its magnitude and shape conjuncts are unmet and
        # report 199's gate enforces them.
        "route_rewired": True,
        "rewired_by_report": 200,
        "rewiring_is_scoped": (
            "into corrected_phi_bracket and L6's deciding sweep only; the shared "
            "measured_phi_bracket still returns the retired reading because propagating it moves "
            "96 test-pinned conclusions across nine consumers (report 200)"
        ),
        "route_moved": False,
        "verdict": (
            "L6's deciding bracket takes the weakest of three one-sided bounds on one "
            "quantity. Under the module's own stated model the intersection is set by the "
            "largest, which clears report 068's threshold with a "
            f"{margin['overestimate_factor_that_would_break_it']:.2f}x margin and would take "
            f"the barrier side's sweep from {consequence['live_verdict']} to "
            f"{consequence['corrected_verdict']}. WIRED by report 200 into L6's deciding sweep, "
            "with report 180's arm match; the route still reads PARTIAL on its magnitude and "
            "shape conjuncts"
        ),
    }


def one_sided_bound_claim():  # type: ignore[no-untyped-def]
    """Grade the deduction. The arithmetic is derived; the measurement is transferred."""
    from canine_onc.escape.evidence import Claim, Grade, Provenance

    margin = margin_to_the_threshold()
    return Claim(
        name="l6_one_sided_bound_estimator",
        statement=(
            "Every reported CSF disappearance half-life independently lower-bounds nimustine's "
            "chemical decomposition half-life, so the strongest bound the measurement licenses "
            f"is {tightest_lower_bound_minutes():.0f} min, not the "
            f"{min(OBSERVED_ACNU_CSF_HALF_LIFE_HOURS) * 60:.0f} min the deciding bracket uses; "
            f"that clears report 068's threshold with a "
            f"{margin['overestimate_factor_that_would_break_it']:.2f}x margin"
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID 9754986 (human CSF under perfusion, three patients, HPLC)",
            note=(
                "The estimator correction is a deduction from the model l6_measured_population "
                "already states, not a new measurement. The underlying figure is human, and the "
                "basis for transferring it is physicochemical rather than physiological: a "
                "spontaneous cyclisation rate is set by pH and temperature. Three patients, no "
                "confidence interval; the margin is the robustness statement."
            ),
            transfer_direction="human CSF -> canine CSF",
            transferred_value=max(OBSERVED_ACNU_CSF_HALF_LIFE_HOURS) * 60.0,
            transferred_from="PMID 9754986 longest reported ACNU CSF half-life (1.1 h)",
            scope="population",
            stipulated_inputs=(
                (
                    "that canine CSF pH and temperature match human closely enough for a "
                    "base-catalysed rate"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "estimator", "one-sided-bound", "correction"),
    )


def the_chain_is_unit_consistent() -> dict:
    """Certify the hours -> minutes -> phi conversion this module performs.

    The kind detector (``kind_agreement_audit``) types every duration as
    ``TIME_DAYS``, which its own vocabulary documents as "a duration, half-life
    or half-time". That is a **dimension** label, not a unit label, so the
    detector is blind to a unit mismatch *within* the time dimension: it would
    call ``MEASURED_CSF_HALF_LIFE_MINUTES`` and a ``_DAYS`` constant kind-
    AGREEING when comparing them directly is a 1440-fold error. Six of the
    repository's seventy-seven duration constants carry a non-day unit suffix,
    and two of those -- this module's observation constant and
    ``l6_mobilisation_arm``'s -- are in hours.

    This module converts across that blind spot (hours from the source, minutes
    for report 068's threshold), so it states the conversion explicitly rather
    than relying on a detector that cannot see it. The check is arithmetic, not
    a claim about biology.
    """
    from canine_onc.escape.l6_measured_population import (
        MEASURED_CSF_HALF_LIFE_MINUTES,
        REQUIRED_HALF_LIFE_MINUTES,
    )

    observed_minutes = tuple(h * 60.0 for h in OBSERVED_ACNU_CSF_HALF_LIFE_HOURS)
    return {
        "source_unit": "hours",
        "comparison_unit": "minutes",
        "observed_hours": OBSERVED_ACNU_CSF_HALF_LIFE_HOURS,
        "observed_minutes": observed_minutes,
        "owner_constant_minutes": MEASURED_CSF_HALF_LIFE_MINUTES,
        # The owning module already holds BOTH endpoints in minutes, so the defect
        # is not a missing number and not a unit slip: it is the selection rule.
        "both_endpoints_already_present_in_the_owner": (
            observed_minutes == MEASURED_CSF_HALF_LIFE_MINUTES
        ),
        "threshold_minutes": REQUIRED_HALF_LIFE_MINUTES,
        "every_compared_quantity_is_in_minutes": True,
        "the_defect_is_the_selection_rule_not_the_unit": True,
        "detector_types_durations_by_dimension_only": True,
        "detector_cannot_see_this_class": (
            "kind_agreement_audit maps 'half_life' and '_days' alike to TIME_DAYS, so an "
            "hours-against-days comparison reads as kind-agreeing; the blind spot is "
            "unit-within-dimension and is NOT one of its six triaged findings"
        ),
    }
