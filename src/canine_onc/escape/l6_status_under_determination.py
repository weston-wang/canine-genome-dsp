"""L6's status is set by one sweep; its stated requirement has two further halves.

Report 178 found that ``measured_phi_bracket()`` applies the wrong estimator to a
set of one-sided bounds and computed that correcting it would take the barrier
sweep from PARAMETER_SENSITIVE to ROBUSTLY_CLOSED. It then asserted that closing
the barrier side would not close the route, because "report 034's
censored-survival requirement and the 0.0203/day compartment deficit are separate
conjuncts". **That sentence is wrong about this code, and this module corrects
it.**

``_decide_l6`` sets ``status=_status_from_sweep(sweep_measured_penetration())``.
``RouteDecision.__post_init__`` then *enforces* agreement between that sweep and
the status: a closure sweep whose verdict disagrees with the status raises. There
is no second predicate. The censored-survival shape and the 0.0203/day deficit
appear in the ``requirement`` string -- prose carried alongside the decision --
and nothing in the status computation tests either. So correcting the estimator
would flip L6 from PARTIAL to CLOSED, and the programme verdict from NOT DURABLE
to DURABLE, through a single swept parameter.

That is a **status under-determination**: the route states more than its status
machinery enforces. Naming it is the point of this module. It is a defect in the
decision wiring, not in the biology, and it is the reason report 178's correction
must not be wired first.

Why the two paths cannot adjudicate each other
----------------------------------------------
L6 carries two independent estimates of the CNS compartment's kill rate.

*Path A, model.* The systemic backbone attenuated by penetration: ``k = backbone
* phi``, with ``phi`` from two-compartment equilibration and ``t_half`` a one-sided
bound from three human patients (PMID 9754986).

*Path B, empirical.* An 18-dog, seven-institution canine CNS lymphoma cohort
(PMID 30022475), median survival inverted on the pinned lethal-burden depth.

At the live (defective) estimator the two nearly concur -- 0.060460/day against
0.069737/day. At report 178's corrected estimator Path A reads 0.165631/day,
**2.38x** Path B.

It is tempting to read the first as corroboration and the second as refutation.
Neither reading is available, and the reason is report 150's rule. The cohort's
dogs did not receive the modelled regimen: 15 of 18 were treated beyond
prednisone across surgery, chemotherapy and radiotherapy, and the cohort's own
authors decline to attribute outcome to modality. Path B therefore measures what
*some mixture of therapies* achieved, and Path A predicts what *the modelled
nitrosourea backbone at its swept top* would achieve. A comparison between two
different regimens cannot test ``phi`` in either direction. The apparent
agreement at the live estimator is a coincidence of two unlike quantities, and
the disagreement at the corrected estimator is what one would expect if the
modelled backbone is simply stronger than what those dogs received.

What the correction would therefore rest on
-------------------------------------------
At the corrected estimator the model predicts the backbone delivers **1.84x the
bar** inside the CNS compartment -- strictly better CNS control than the only
canine cohort achieved -- with **no canine dog anywhere in the programme on the
closing regimen**. The repository's bar permits closure on "real data OR a
rigorous model", so a model may close a route; but a model that extrapolates past
every canine observation in the compartment, on a bracket whose low end is the
single largest of three human measurements, should not do so through a predicate
that silently drops two thirds of the route's own stated requirement.

What this module does and does not do
-------------------------------------
It records the under-determination, corrects report 178's sentence, and states
what enforcement would require. It does **not** rewire the status, does not wire
report 178's estimator correction, and does not move L6, which remains PARTIAL.
Building the enforcement is a change to the decision core and is left as its own
reviewed act.

Two routes close with no sweep at all -- L1 and L2 -- and that is *not* an
instance of this defect. Both are "closed by irrelevance": the escape route does
not apply to the arm, so there is no parameter to sweep. A structural argument
needs no robustness analysis, and treating its absence as a gap would be the
mirror of the error this module describes.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.cns_kinetics import BACKBONE_KILL_SWEEP
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_measured_population import (
    CNS_COHORT_INSTITUTIONS,
    CNS_COHORT_SIZE,
    CNS_COHORT_TREATED_BEYOND_PREDNISONE,
    cns_cohort_inversion,
)
from canine_onc.escape.l6_one_sided_bound_estimator import phi_under_each_estimator
from canine_onc.escape.lymphoma_closure_program import LYMPHOMA_BAR_PER_DAY

__all__ = [
    "CompartmentRateEstimate",
    "both_paths_to_the_compartment_rate",
    "decide_status_under_determination",
    "report_178_overstated_the_conjunction",
    "routes_closing_without_a_sweep",
    "status_under_determination_claim",
    "the_paths_cannot_adjudicate",
    "the_status_rests_on_one_sweep",
    "what_enforcement_would_require",
    "what_the_correction_would_rest_on",
    "what_the_under_determination_does_not_establish",
]


@dataclass(frozen=True)
class CompartmentRateEstimate:
    """One route to the CNS compartment's kill rate, with its evidence class."""

    path: str
    kill_per_day: float
    basis: str
    evidence_class: str
    regimen: str

    def __post_init__(self) -> None:
        if self.kill_per_day <= 0.0:
            raise ValueError("a compartment kill rate is positive")
        if not self.path or not self.basis or not self.regimen:
            raise ValueError("an estimate names its path, basis and regimen")
        if self.evidence_class not in {"MEASURED canine", "TRANSFERRED human + model"}:
            raise ValueError(f"unknown evidence class: {self.evidence_class}")

    @property
    def fraction_of_bar(self) -> float:
        """The estimate as a fraction of the lymphoma growth bar."""
        return self.kill_per_day / LYMPHOMA_BAR_PER_DAY


def the_status_rests_on_one_sweep() -> dict:
    """``_decide_l6``'s status is a function of the barrier sweep and nothing else."""
    return {
        "status_expression": "_status_from_sweep(sweep_measured_penetration())",
        "swept_parameter": "CNS penetration phi, on the measured half-life bound",
        "predicate": "_phi_closes: phi >= required_penetration(BACKBONE_KILL_SWEEP[1])",
        "agreement_is_enforced": True,
        "enforcement_site": (
            "RouteDecision.__post_init__ raises when a closure sweep's verdict disagrees "
            "with the status, so the sweep and the status can never diverge"
        ),
        "requirements_stated_in_prose_only": (
            "0.0203/day of ADDITIONAL compartment kill",
            "a CENSORED survival distribution rather than a median",
        ),
        "requirements_tested_by_the_status": (),
        "the_status_states_more_than_it_enforces": True,
    }


def both_paths_to_the_compartment_rate() -> tuple[CompartmentRateEstimate, ...]:
    """The model path and the empirical path, at the live and corrected estimators."""
    median, _longest = cns_cohort_inversion()
    backbone_top = BACKBONE_KILL_SWEEP[1]
    rows = {row.half_life_minutes: row for row in phi_under_each_estimator()}
    live = min(rows)
    corrected = max(rows)
    mixed = (
        f"heterogeneous: {CNS_COHORT_TREATED_BEYOND_PREDNISONE} of {CNS_COHORT_SIZE} treated "
        f"beyond prednisone across surgery, chemotherapy and radiotherapy; the cohort's "
        f"authors decline to attribute outcome to modality"
    )
    modelled = "the modelled nitrosourea backbone at the top of its swept range"
    return (
        CompartmentRateEstimate(
            path="B: empirical, canine cohort",
            kill_per_day=median.kill_per_day,
            basis=(
                f"PMID 30022475, {CNS_COHORT_SIZE} dogs across {CNS_COHORT_INSTITUTIONS} "
                f"institutions, median survival inverted on the pinned lethal-burden depth"
            ),
            evidence_class="MEASURED canine",
            regimen=mixed,
        ),
        CompartmentRateEstimate(
            path="A: model, live (defective) estimator",
            kill_per_day=backbone_top * rows[live].phi_low_end,
            basis=f"backbone {backbone_top}/day attenuated by phi at t_half = {live:.0f} min",
            evidence_class="TRANSFERRED human + model",
            regimen=modelled,
        ),
        CompartmentRateEstimate(
            path="A: model, corrected estimator",
            kill_per_day=backbone_top * rows[corrected].phi_low_end,
            basis=f"backbone {backbone_top}/day attenuated by phi at t_half = {corrected:.0f} min",
            evidence_class="TRANSFERRED human + model",
            regimen=modelled,
        ),
    )


def the_paths_cannot_adjudicate() -> dict:
    """Report 150's rule: a comparison across two regimens cannot test ``phi``."""
    estimates = {row.path: row for row in both_paths_to_the_compartment_rate()}
    empirical = estimates["B: empirical, canine cohort"]
    live = estimates["A: model, live (defective) estimator"]
    corrected = estimates["A: model, corrected estimator"]
    return {
        "empirical_per_day": empirical.kill_per_day,
        "model_live_per_day": live.kill_per_day,
        "model_corrected_per_day": corrected.kill_per_day,
        "live_ratio_to_empirical": live.kill_per_day / empirical.kill_per_day,
        "corrected_ratio_to_empirical": corrected.kill_per_day / empirical.kill_per_day,
        "the_regimens_differ": empirical.regimen != live.regimen,
        # Neither the near-agreement nor the 2.38x gap is informative, because the
        # two paths describe different therapies. Report 150's rule, applied to a
        # comparison rather than to a bracket.
        "agreement_at_the_live_estimator_is_corroboration": False,
        "disagreement_at_the_corrected_estimator_is_refutation": False,
        "why": (
            "the cohort's dogs did not receive the modelled regimen, so Path B measures what "
            "a mixture of therapies achieved while Path A predicts what the modelled backbone "
            "would achieve; a comparison between two different regimens cannot test phi in "
            "either direction, and a comparison that could not have refused measures the "
            "choice of comparison rather than the biology"
        ),
    }


def what_the_correction_would_rest_on() -> dict:
    """What closure on the corrected estimator would and would not be supported by."""
    estimates = {row.path: row for row in both_paths_to_the_compartment_rate()}
    corrected = estimates["A: model, corrected estimator"]
    empirical = estimates["B: empirical, canine cohort"]
    return {
        "predicted_multiple_of_the_bar": corrected.fraction_of_bar,
        "cohort_multiple_of_the_bar": empirical.fraction_of_bar,
        "canine_dogs_on_the_closing_regimen": 0,
        "extrapolates_past_every_canine_observation_in_the_compartment": True,
        "bracket_low_end_derives_from": (
            "the single largest of three human CSF observations, read as a one-sided bound"
        ),
        "the_bar_permits_a_rigorous_model": True,
        "but_the_predicate_drops_two_thirds_of_the_stated_requirement": True,
        "verdict": (
            "a model may close a route under this repository's bar, but not through a "
            "predicate that silently omits the censored-survival shape and the compartment "
            "deficit the route itself states; enforcement comes first, then the estimator"
        ),
    }


def routes_closing_without_a_sweep() -> dict:
    """L1 and L2 carry no closure sweep, and that is not an instance of this defect."""
    return {
        "routes": ("L1", "L2"),
        "reason": "closed by irrelevance",
        "L1": (
            "rabacfosadine's active moiety is charged and membrane-impermeant once "
            "phosphorylated intracellularly and is not a P-gp substrate, so efflux-mediated "
            "exposure loss derives to zero"
        ),
        "L2": (
            "neither arm carries an antigen-directed component, so an antigen-negative cell "
            "faces the same antigen-independent backbone at the same rate"
        ),
        "is_an_instance_of_the_defect": False,
        "why_not": (
            "a structural argument has no parameter to sweep, so the absence of a sweep is "
            "not an unenforced requirement; treating it as one would be the mirror of the "
            "error this module describes"
        ),
    }


def what_enforcement_would_require() -> dict:
    """What a status computation that enforced L6's stated requirement would need."""
    median, _longest = cns_cohort_inversion()
    return {
        "conjunct_1_barrier": (
            "the existing phi sweep -- ROBUSTLY_CLOSED on the corrected estimator, "
            "PARAMETER_SENSITIVE as wired"
        ),
        "conjunct_2_magnitude": (
            f"{median.deficit_per_day:.4f}/day of additional compartment kill, supplied by a "
            f"named arm with a canine rate; no arm in this repository currently supplies it"
        ),
        "conjunct_3_shape": (
            "a CENSORED survival distribution; by the inversion's own form "
            "k = bar - ln(10)*depth/median, no finite median can reach the bar, so a median "
            "cannot close this conjunct however long it is"
        ),
        "conjunction_is_wired": False,
        "status_would_be": (
            "PARTIAL even on the corrected estimator, because conjuncts 2 and 3 are unmet"
        ),
        "this_module_wires_none_of_it": True,
    }


def report_178_overstated_the_conjunction() -> dict:
    """The explicit correction to report 178's claim about the other conjuncts."""
    return {
        "report_178_said": (
            "report 034's censored-survival requirement and the 0.0203/day compartment "
            "deficit are separate conjuncts and are untouched"
        ),
        "what_is_actually_true": (
            "they are separate REQUIREMENTS, stated in the route's requirement string, but "
            "they are not conjuncts of the status: _decide_l6 derives status from the barrier "
            "sweep alone, and RouteDecision enforces that the two agree"
        ),
        "consequence_of_the_error": (
            "report 178 reported that correcting the estimator would not close the route; in "
            "the code as wired it WOULD close it, and would flip the programme verdict to "
            "DURABLE through one swept parameter"
        ),
        "the_substantive_finding_is_unaffected": True,
        "why_unaffected": (
            "the estimator defect, the max-of-lower-bounds deduction, the clearance control "
            "and the 3.17-fold margin stand as computed; only the claim about what the other "
            "requirements do to the STATUS was wrong"
        ),
        "the_correction_strengthens_the_refusal_to_wire": True,
    }


def decide_status_under_determination() -> dict:
    """L6 is unmoved. The defect is in the decision wiring, and it is recorded, not fixed."""
    one_sweep = the_status_rests_on_one_sweep()
    cannot = the_paths_cannot_adjudicate()
    rests = what_the_correction_would_rest_on()
    return {
        "status_states_more_than_it_enforces": one_sweep["the_status_states_more_than_it_enforces"],
        "unenforced_requirements": len(one_sweep["requirements_stated_in_prose_only"]),
        "paths_can_adjudicate": False,
        "corrected_ratio_to_empirical": cannot["corrected_ratio_to_empirical"],
        "canine_dogs_on_the_closing_regimen": rests["canine_dogs_on_the_closing_regimen"],
        "enforcement_wired": False,
        "estimator_correction_wired": False,
        "route_moved": False,
        "verdict": (
            "L6's status is a function of one swept parameter while the route states two "
            "further requirements that nothing tests. Report 178's correction to that "
            "parameter is sound and, wired as the code stands, would close the route and the "
            "programme on a model extrapolating 1.84x the bar in a compartment holding no "
            "canine dog on the closing regimen. The order of operations is therefore "
            "enforcement first. L6 remains PARTIAL and the programme remains NOT DURABLE."
        ),
    }


def status_under_determination_claim() -> Claim:
    """The graded claim: a wiring defect found by reading the decision path."""
    return Claim(
        name="L6 status under-determination",
        statement=(
            "_decide_l6 derives L6's status from the barrier sweep alone, while the route's "
            "requirement string states two further conditions -- 0.0203/day of additional "
            "compartment kill and a censored survival distribution -- that the status "
            "computation does not test. Correcting report 178's estimator defect would "
            "therefore close the route, and flip the programme verdict to DURABLE, through a "
            "single swept parameter whose bracket derives from three human patients."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "lymphoma_closure_program._decide_l6, _status_from_sweep and "
                "RouteDecision.__post_init__, read directly"
            ),
            note=(
                "A property of the decision wiring, established by reading the status path "
                "rather than by any new biological input. The two compartment-rate estimates "
                "are reported for context and explicitly cannot adjudicate each other, since "
                "the canine cohort's regimen is not the modelled backbone."
            ),
            scope="population",
        ),
        load_bearing=True,
        tags=("L6", "wiring", "status", "under-determination", "correction"),
    )


def what_the_under_determination_does_not_establish() -> tuple[str, ...]:
    """The limits, stated rather than left to a reader."""
    return (
        (
            "it does not establish that the corrected estimator is wrong -- report 178's "
            "deduction stands; it establishes that wiring it would close the route through a "
            "predicate that omits two thirds of the route's stated requirement"
        ),
        (
            "it does not establish that the canine cohort refutes the model: the cohort's "
            "dogs did not receive the modelled regimen, so the two cannot adjudicate"
        ),
        (
            "it does not establish that L6 is closable; conjunct 2 still needs a named arm "
            "with a canine rate, and no arm in this repository supplies one"
        ),
        (
            "it does not audit the other nine routes for the same defect. Eight close on a "
            "unanimous single-parameter sweep and two close by irrelevance; whether any of "
            "those requirement strings also state untested conditions is not examined here"
        ),
        (
            "it wires nothing: not the enforcement, not the estimator correction, and not the "
            "route's status"
        ),
    )
