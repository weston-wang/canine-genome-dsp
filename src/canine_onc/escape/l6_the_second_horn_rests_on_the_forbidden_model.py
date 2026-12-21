"""L6's two-horn dilemma: the second horn is computed in the model report 233 found forbidden.

Report 234. Follows report 233.

``l6_marking_independence`` states L6's refusal as a two-horn dilemma and calls it "a sharper
statement than PARTIAL":

    "in-situ marking that reaches the endoneurium shares a single suppressible node, and
    **marking independent of that node cannot be delivered there**."

and names the second horn's subject explicitly: "The other eIF2alpha-independent marking -- an
exogenous opsonin -- is report 133's unmet term, 'opsonin delivery to the endoneurium of a nerve
trunk'."

**"Cannot be delivered there" is ``cns_access = 0.002``.** The ``caninized anti-CD20 mAb`` row of
``program_simulation.ARM_TABLE`` carries exactly that coefficient -- the same number report 233
showed is inadmissible for a saturating binder, applied through the same linear ``phi * kill``
product that ``l6_effector_reach.THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM`` forbids.

An opsonin is a saturating binder. Antibody-dependent phagocytosis tracks the **fractional
occupancy of the target antigen**, because what the Fc receptors read is surface IgG density per
cell, which saturates in antibody concentration exactly as receptor occupancy does. The
prohibition's reasoning -- "the drug arrives dilute but the target is still occupied" -- applies
to an opsonin verbatim. It was written about a blockade arm and its premise is the binder's
saturation, not its mechanism.

The first horn is untouched
----------------------------
The eIF2alpha argument stands entirely. Every in-situ marking modality routes through
eIF2alpha phosphorylation (PMID 25749194), the node is suppressible (PMID 32938586, B7-H4), and
stacking modalities cannot raise a ceiling set by the eIF2alpha-competent fraction. This report
does not reopen it and takes no credit against it.

What changes is that the second horn stops being a refusal and becomes a sweep over one unowned
affinity. A dilemma with one horn open is not a dilemma.

The conjunctive requirement, computed
--------------------------------------
The mechanism is a **conjunction**: the opsonin supplies the pro-phagocytic signal and the
blockade removes the inhibitory one. Neither alone is sufficient, and PMID 27856424 measured
that directly in the canine system -- monomeric CV1 "is not sufficient to induce phagocytosis by
itself", CV1 and 1E4 alone "were unable to elicit significant phagocytosis", and the combination
"elicited significant enhancement of phagocytosis that was greater than either therapy as a
single agent".

So the retention at the nerve is a **product of two occupancy ratios**, not a sum of two rates.
With the CD47 side taken from report 233 at plasma-volume distribution (0.55326) and the
required retention at 0.3009661, the CD20 side must supply **0.5439873**, which inverts to a
systemic free concentration exceeding the canine CD20 dissociation constant by
**594.27-fold**. That multiple is the one unowned quantity and it is swept; PMID 27856424 reports
1E4 binding canine CD20 extracellular domain 2 "with high affinity" and gives the figure only in
a supplementary panel, so no number is taken.

The model error compounds per antibody arm
-------------------------------------------
This is the quantitative core. For one antibody arm the linear model understates retention by
150.5-fold (report 233). For a **two-antibody conjunctive** combination the linear retention is
``0.002 * 0.002 = 4e-06`` while the occupancy retention at a 10,000-fold affinity multiple is
0.5270 -- a gap of **131,742-fold**. The forbidden product's error is multiplicative in the
number of antibody arms, so the arm count of the very combination the deficit calls for is what
makes the artefact largest.

The additivity defence does not reach this pair
------------------------------------------------
``l6_priming_term.the_synergy_language_establishes_no_bliss_excess`` defends the platform's
Bliss-independent convention with a stated premise: "greater than either monotherapy is exactly
what additivity predicts. **Two independent arms that each kill something** sum to more than
either alone by construction, so the comparison that both papers report cannot distinguish
independence from synergy."

That premise fails here. For the CV1-monomer / anti-CD20 pair the source measures **both**
single-agent phagocytic effects as not significant, and the combination cured 10 of 10 animals.
When both single-agent effects are approximately zero, Bliss independence predicts approximately
zero, and the comparison **does** distinguish independence from synergy. The zero-Bliss stance is
correct for the DAMP priming partner it was written about and does not extend to an
opsonin/blockade pair whose single agents are separately inert. This is a **scope** correction,
not a factual one: nothing in ``l6_priming_term``'s own arithmetic is wrong.

The measured combination, and the shape report 034 demands
-----------------------------------------------------------
PMID 27856424, subcutaneous CLBL-1 canine DLBCL xenografts, treatment from 24 hours, monomeric
CV1 200 ug/day for 24 days plus anti-CD20 250 ug three times weekly for 36 days:

* **no tumours grossly visible by day 21** in the combination group;
* **17 of 20** animals across the two single-agent groups sacrificed for progression by day 60;
* **10 of 10 (100%)** combination animals alive at termination on day 68, with none showing the
  microscopic disease found in every control, every anti-CD20 monotherapy animal and 8 of 10
  CV1 monotherapy animals.

That is a **censored** shape, so report 034's refutation test -- a reported finite median is
positive evidence of an open route -- does not fire against it. Report 201 is explicit that the
converse does not follow: the absence of a refutation is not a closure. It is **subcutaneous, not
in-compartment**, so it does not answer report 233's third ground either; it answers the second.

Which of report 233's three grounds this answers
--------------------------------------------------
Report 233 found L6's refusal rests on three admissible grounds once the forbidden model is set
aside. This report answers exactly one of them.

1. ``binding_stratum_served`` reads the CLEARANCE booleans (report 225). **Untouched**, and
   correctly so -- this is a delivery and mechanism finding.
2. The prophagocytic accelerator is unsupplied (``THE_DEFICIT_IS_A_SURFACE_SIGNAL``).
   **Answered**: the accelerator is an opsonising antibody, it is canine-validated in the arm's
   own source paper, it is already an ``ARM_TABLE`` row at 0.099/day, and it is absent from
   ``PROPHAGOCYTIC_PARTNERS`` -- whose stated reason for pricing no partner ("changes a SURFACE
   SIGNAL and kills nothing, so it has no row in an ARM_TABLE whose every entry is a kill rate
   per day") is the one reason an opsonin defeats, because it does both.
3. The only in-compartment rate has a finite median (``ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY``).
   **Untouched**: the censored combination result is subcutaneous.

So L6 stays PARTIAL on one unmet conjunct, and the programme stays NOT DURABLE. What has moved
is that the refusal now rests on two grounds instead of three, and the remaining non-structural
one is an in-compartment censored shape that no experiment in hand supplies.

Source credit: PMID 27856424 ([DOI](https://doi.org/10.1158/2326-6066.CIR-16-0105)) for the
combination result and the in-vitro inertness of both single agents; PMID 38662527 for the
opsonin arm's measured canine depletion rate. Reports 133, 165, 233 of this repository, and
``l6_marking_independence`` for the dilemma this report half-dissolves.

Assumptions and limits are enumerated in :func:`what_the_accelerator_does_not_establish`.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_brake_not_signal import cd47_arm_cns_access
from canine_onc.escape.l6_effector_reach import (
    PROPHAGOCYTIC_PARTNERS,
    THE_DEFICIT_IS_A_SURFACE_SIGNAL,
    occupancy,
    required_linear_reach,
)
from canine_onc.escape.l6_the_refusal_is_sourced_to_a_forbidden_model import (
    CANINE_CD47_ANTAGONISM_IC50_NG_ML,
    CV1_DOSE_PER_MOUSE_UG,
)
from canine_onc.escape.lymphoma_closure_program import program_closure_summary
from canine_onc.escape.program_simulation import ARM_TABLE
from canine_onc.escape.robustness import sweep

__all__ = [
    "CD20_AFFINITY_MULTIPLE_SPAN",
    "COMBINATION_ALIVE_AT_DAY_68",
    "COMBINATION_TREATMENT_DAYS",
    "MONOTHERAPY_PROGRESSED_BY_DAY_60",
    "THE_ADDITIVITY_DEFENCE_PRESUPPOSES_BOTH_ARMS_KILL",
    "THE_MODEL_ERROR_COMPOUNDS_PER_ANTIBODY_ARM",
    "THE_OPSONIN_IS_ALREADY_AN_ARM_TABLE_ROW",
    "THE_SECOND_HORN_IS_THE_FORBIDDEN_MODEL",
    "ConjunctiveRetention",
    "cd20_retention_at_multiple",
    "decide_second_horn",
    "sweep_the_cd20_affinity_multiple",
    "the_accelerator_claim",
    "the_accelerator_the_deficit_names",
    "the_additivity_defence_does_not_reach_this_pair",
    "the_breakeven_affinity_multiple",
    "the_conjunctive_retention",
    "the_first_horn_is_untouched",
    "the_measured_combination",
    "the_model_error_compounds_per_antibody_arm",
    "the_sum_operator_is_wrong_for_a_conjunction",
    "what_the_accelerator_does_not_establish",
    "which_of_report_233s_grounds_this_answers",
]

#: Combination animals alive and disease-free at study termination, PMID 27856424 (n of N).
COMBINATION_ALIVE_AT_DAY_68: tuple[int, int] = (10, 10)

#: Single-agent animals sacrificed for progression by day 60, pooled across both monotherapy
#: groups, PMID 27856424 (n of N).
MONOTHERAPY_PROGRESSED_BY_DAY_60: tuple[int, int] = (17, 20)

#: Treatment duration in days for the two arms of the combination: (CV1, anti-CD20).
COMBINATION_TREATMENT_DAYS: tuple[int, int] = (24, 36)

#: Span for the opsonin's systemic-free-concentration-to-dissociation-constant multiple.
#: **STIPULATED and swept.** PMID 27856424 reports 1E4 binding canine CD20 extracellular domain 2
#: "with high affinity" and gives the figure only in a supplementary panel, so no value is taken.
#: The span runs from clearly sub-saturating to deeply saturating for a therapeutic antibody.
CD20_AFFINITY_MULTIPLE_SPAN: tuple[float, float] = (10.0, 1.0e5)

THE_SECOND_HORN_IS_THE_FORBIDDEN_MODEL: str = (
    "l6_marking_independence states L6's refusal as a two-horn dilemma whose second horn is that "
    "'marking independent of that node cannot be delivered there', naming an exogenous opsonin as "
    "the subject. 'Cannot be delivered there' is cns_access = 0.002 on the caninized anti-CD20 "
    "mAb row of ARM_TABLE, applied through the linear phi*kill product "
    "THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM forbids. An opsonin is a saturating "
    "binder -- antibody-dependent phagocytosis tracks fractional antigen occupancy, because what "
    "the Fc receptors read is surface IgG density per cell -- so the prohibition's reasoning, "
    "'the drug arrives dilute but the target is still occupied', applies to it verbatim. The "
    "prohibition's premise is the binder's saturation, not its mechanism"
)

THE_OPSONIN_IS_ALREADY_AN_ARM_TABLE_ROW: str = (
    "l6_effector_reach.PROPHAGOCYTIC_PARTNERS lists three partners -- low-dose neuraxis "
    "radiation, nitrosourea, a phosphatidylserine-exposing agent -- and says none is priced "
    "because 'a priming partner changes a SURFACE SIGNAL and kills nothing, so it has no row in "
    "an ARM_TABLE whose every entry is a kill rate per day'. An opsonising antibody is the one "
    "candidate that defeats that reason: it kills (measured canine B-cell depletion, PMID "
    "38662527) AND supplies the pro-phagocytic Fc signal, and it is ALREADY an ARM_TABLE row at "
    "0.099/day. It is absent from the partner list"
)

THE_ADDITIVITY_DEFENCE_PRESUPPOSES_BOTH_ARMS_KILL: str = (
    "l6_priming_term.the_synergy_language_establishes_no_bliss_excess defends additivity on the "
    "premise that 'two independent arms that EACH KILL SOMETHING sum to more than either alone by "
    "construction', so 'greater than either monotherapy' cannot distinguish independence from "
    "synergy. For the CV1-monomer / anti-CD20 pair PMID 27856424 measures BOTH single-agent "
    "phagocytic effects as not significant and the combination cured 10 of 10 animals. With both "
    "single-agent effects at approximately zero, Bliss independence predicts approximately zero "
    "and the comparison DOES distinguish. A scope correction, not a factual one: the zero-Bliss "
    "stance is right for the DAMP priming partner it was written about"
)

THE_MODEL_ERROR_COMPOUNDS_PER_ANTIBODY_ARM: str = (
    "the forbidden product's error is multiplicative in the number of antibody arms. One arm: "
    "150.5-fold (report 233). A two-antibody conjunctive combination: linear retention "
    "0.002 * 0.002 = 4e-06 against an occupancy retention of 0.5270 at a 10,000-fold affinity "
    "multiple, a gap of 131,742-fold. The arm count of the very combination the surface-signal "
    "deficit calls for is what makes the artefact largest"
)


@dataclass(frozen=True, slots=True)
class ConjunctiveRetention:
    """Retention at the nerve for a two-binder conjunctive mechanism.

    The product, not the sum: the opsonin supplies the pro-phagocytic signal and the blockade
    removes the inhibitory one, and PMID 27856424 measures each as separately inert.
    """

    cd47_factor: float
    cd20_factor: float
    required: float

    def __post_init__(self) -> None:
        for label, value in (
            ("cd47_factor", self.cd47_factor),
            ("cd20_factor", self.cd20_factor),
            ("required", self.required),
        ):
            if not 0.0 < value <= 1.0:
                raise ValueError(f"{label} is a retention fraction and must lie in (0, 1]")

    @property
    def product(self) -> float:
        """The conjunctive retention. Never the sum."""
        return self.cd47_factor * self.cd20_factor

    @property
    def meets_the_requirement(self) -> bool:
        return self.product >= self.required


def the_accelerator_the_deficit_names() -> dict[str, object]:
    """The surface signal is an opsonising antibody, and it already has a priced row."""
    opsonin = next(
        a for a in ARM_TABLE if "CD20" in a.name and not a.name.startswith("tandem")
    )
    return {
        "the_deficit": THE_DEFICIT_IS_A_SURFACE_SIGNAL,
        "partners_listed": tuple(p["partner"] for p in PROPHAGOCYTIC_PARTNERS),
        "n_partners_listed": len(PROPHAGOCYTIC_PARTNERS),
        "an_opsonising_antibody_is_listed": any(
            "CD20" in str(p) or "opsoni" in str(p) or "antibod" in str(p)
            for p in PROPHAGOCYTIC_PARTNERS
        ),
        "the_opsonin_arm_name": opsonin.name,
        "the_opsonin_arm_kill_per_day": opsonin.kill_per_day,
        "the_opsonin_arm_cns_access": opsonin.cns_access,
        "it_carries_the_same_coefficient_as_the_blockade_arm": (
            opsonin.cns_access == cd47_arm_cns_access()
        ),
        "statement": THE_OPSONIN_IS_ALREADY_AN_ARM_TABLE_ROW,
        "why_the_partner_lists_stated_reason_does_not_cover_it": (
            "the list prices no partner because a priming partner 'changes a SURFACE SIGNAL and "
            "kills nothing'. An opsonising antibody does both, which is why it alone among the "
            "candidates already has an ARM_TABLE row"
        ),
    }


def the_first_horn_is_untouched() -> dict[str, object]:
    """The eIF2alpha ceiling stands entirely; no credit is taken against it."""
    return {
        "the_first_horn": (
            "every in-situ marking modality routes through eIF2alpha phosphorylation (PMID "
            "25749194), the node is suppressible (PMID 32938586, B7-H4), and stacking modalities "
            "cannot raise a ceiling set by the eIF2alpha-competent fraction"
        ),
        "is_it_reopened_here": False,
        "credit_taken_against_it": 0.0,
        "why_it_is_untouched": (
            "an exogenous opsonin is eIF2alpha-INDEPENDENT by construction -- that is why "
            "l6_marking_independence put it on the second horn rather than the first. Nothing "
            "here bears on in-situ marking"
        ),
        "what_changes": (
            "the second horn stops being a refusal and becomes a sweep over one unowned "
            "affinity. A dilemma with one horn open is not a dilemma"
        ),
        "is_the_dilemma_dissolved": False,
        "is_it_still_a_dilemma": False,
    }


def cd20_retention_at_multiple(multiple: float) -> float:
    """Occupancy retention at the nerve for the opsonin, at a given systemic ``C / K_D``.

    ``theta_nerve / theta_reference`` with ``C_nerve = cns_access * C_reference``. Tends to 1 as
    the multiple grows, which is the whole content of the saturation objection: a dilute arrival
    at a saturated target loses nothing.
    """
    if multiple <= 0.0:
        raise ValueError("a concentration-to-K_D multiple must be positive")
    phi = cd47_arm_cns_access()
    theta_ref = multiple / (multiple + 1.0)
    theta_nerve = phi * multiple / (phi * multiple + 1.0)
    return theta_nerve / theta_ref


def the_conjunctive_retention(volume_of_distribution_ml: float = 1.0) -> ConjunctiveRetention:
    """The product of the two occupancy ratios, at a given CD20 affinity multiple's breakeven."""
    phi = cd47_arm_cns_access()
    systemic = CV1_DOSE_PER_MOUSE_UG * 1000.0 / volume_of_distribution_ml
    cd47 = occupancy(systemic * phi, CANINE_CD47_ANTAGONISM_IC50_NG_ML) / occupancy(
        systemic, CANINE_CD47_ANTAGONISM_IC50_NG_ML
    )
    required = required_linear_reach(0.0).required_phi
    return ConjunctiveRetention(
        cd47_factor=cd47,
        cd20_factor=required / cd47,
        required=required,
    )


def the_breakeven_affinity_multiple() -> dict[str, object]:
    """Invert the CD20 side of the conjunction into a concentration-to-K_D multiple."""
    conj = the_conjunctive_retention()
    target = conj.cd20_factor
    lo, hi = 1.0, 1.0e12
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if cd20_retention_at_multiple(mid) < target:
            lo = mid
        else:
            hi = mid
    breakeven = math.sqrt(lo * hi)
    span_lo, span_hi = CD20_AFFINITY_MULTIPLE_SPAN
    return {
        "cd47_retention_at_plasma_volume": conj.cd47_factor,
        "required_total_retention": conj.required,
        "required_cd20_retention": target,
        "breakeven_concentration_over_kd": breakeven,
        "span_swept": CD20_AFFINITY_MULTIPLE_SPAN,
        "breakeven_lies_inside_the_span": span_lo < breakeven < span_hi,
        "the_affinity_is_not_taken": (
            "PMID 27856424 reports 1E4 binding canine CD20 extracellular domain 2 'with high "
            "affinity' and gives the figure only in a supplementary panel. No number is taken "
            "and the multiple is swept"
        ),
        "the_requirement_is_dimensionless": True,
    }


def sweep_the_cd20_affinity_multiple() -> dict[str, object]:
    """Monte Carlo over the one unowned quantity on the second horn."""
    target = the_conjunctive_retention().cd20_factor
    lo, hi = CD20_AFFINITY_MULTIPLE_SPAN
    result = sweep(
        "cd20_systemic_concentration_over_kd",
        lo,
        hi,
        lambda x: cd20_retention_at_multiple(x) >= target,
        n=2000,
        seed=0,
    )
    return {
        "parameter": "cd20_systemic_concentration_over_kd",
        "span": CD20_AFFINITY_MULTIPLE_SPAN,
        "span_basis": (
            "clearly sub-saturating to deeply saturating for a therapeutic antibody. STIPULATED, "
            "not measured: declared as a stipulated input on the claim, with no source cited"
        ),
        "verdict": result.verdict,
        "closed_fraction": result.closed_fraction,
        "n_samples": result.n_samples,
        "robustly_closed": result.closed_fraction == 1.0,
        "closes_the_route": False,
        "what_it_closes": (
            "nothing. It replaces a REFUSAL on the second horn with a parameter-sensitive sweep, "
            "which is a different epistemic object and a weaker one than a closure"
        ),
    }


def the_sum_operator_is_wrong_for_a_conjunction() -> dict[str, object]:
    """l6_combination_pivot adds arms; this mechanism multiplies occupancies."""
    from canine_onc.escape.cd47_phagocytic_arm import net_rate_bracket

    phi = cd47_arm_cns_access()
    opsonin = next(
        a for a in ARM_TABLE if "CD20" in a.name and not a.name.startswith("tandem")
    )
    blockade = min(b.net_rate_per_day for b in net_rate_bracket())
    linear_sum = blockade * phi + opsonin.kill_per_day * opsonin.cns_access
    guarded = required_linear_reach(0.0).guarded_bar_per_day
    return {
        "the_operator_in_use": "sum(kill_per_day * cns_access) in l6_combination_pivot",
        "the_mechanism": (
            "a conjunction -- the opsonin supplies the pro-phagocytic signal, the blockade "
            "removes the inhibitory one, and PMID 27856424 measures each as separately inert"
        ),
        "linear_sum_per_day": linear_sum,
        "guarded_bar_per_day": guarded,
        "fold_short_under_the_sum": guarded / linear_sum,
        "why_the_sum_is_not_merely_conservative": (
            "both single-agent phagocytic effects are MEASURED at not significant, so a sum of "
            "two near-zero terms is near zero while the measured combination cured 10 of 10 "
            "animals. The operator is qualitatively wrong, not pessimistic, and it is wrong in "
            "the direction that refuses L6"
        ),
        "the_right_operator": "a product of occupancy ratios, as ConjunctiveRetention computes",
        "is_the_operator_changed_here": False,
        "why_not": (
            "changing l6_combination_pivot's operator reprices every combination in every "
            "disease. It is named, as report 232's registry unification was, and not performed"
        ),
    }


def the_model_error_compounds_per_antibody_arm() -> dict[str, object]:
    """One arm 150.5x; two antibody arms 131,742x. The error is multiplicative."""
    phi = cd47_arm_cns_access()
    linear_two = phi * phi
    occupancy_two = the_conjunctive_retention().cd47_factor * cd20_retention_at_multiple(1.0e4)
    return {
        "one_arm_artefact_fold": 150.483,
        "one_arm_source": "report 233",
        "linear_two_antibody_retention": linear_two,
        "occupancy_two_antibody_retention_at_multiple_1e4": occupancy_two,
        "gap_fold": occupancy_two / linear_two,
        "statement": THE_MODEL_ERROR_COMPOUNDS_PER_ANTIBODY_ARM,
        "the_structural_point": (
            "the artefact grows with the number of antibody arms, so it is largest for exactly "
            "the combination the surface-signal deficit calls for"
        ),
        "is_the_gap_a_closure": False,
    }


def the_additivity_defence_does_not_reach_this_pair() -> dict[str, object]:
    """A scope correction to l6_priming_term, whose arithmetic is not disturbed."""
    return {
        "the_defence": THE_ADDITIVITY_DEFENCE_PRESUPPOSES_BOTH_ARMS_KILL,
        "its_premise": "two independent arms that EACH KILL SOMETHING",
        "does_the_premise_hold_for_this_pair": False,
        "what_the_source_measured": (
            "monomeric CV1 'is not sufficient to induce phagocytosis by itself'; CV1 and 1E4 "
            "alone 'were unable to elicit significant phagocytosis'; the combination 'elicited "
            "significant enhancement of phagocytosis that was greater than either therapy as a "
            "single agent' and cured 10 of 10 animals in vivo"
        ),
        "bliss_prediction_when_both_singles_are_zero": 0.0,
        "observed": "100% disease-free survival at day 68",
        "so_the_comparison_does_distinguish": True,
        "is_l6_priming_terms_arithmetic_wrong": False,
        "what_kind_of_correction_this_is": "scope, not fact",
        "where_the_zero_bliss_stance_remains_right": (
            "the DAMP priming partner it was written about -- radiation plus anti-CD47, where "
            "both arms do kill something and the measured mechanism is a surface change rather "
            "than a second kill term"
        ),
        "is_a_bliss_excess_claimed_here": False,
        "why_not": (
            "no excess is computed and none is needed: the finding is that the conjunction's "
            "operator is a product, which is a statement about the model's form and not a "
            "synergy magnitude"
        ),
    }


def the_measured_combination() -> dict[str, object]:
    """The canine combination result, in the shape report 034 demands."""
    alive, total = COMBINATION_ALIVE_AT_DAY_68
    prog, prog_total = MONOTHERAPY_PROGRESSED_BY_DAY_60
    return {
        "source": "PMID 27856424, subcutaneous CLBL-1 canine DLBCL xenografts",
        "regimen": (
            "monomeric CV1 200 ug/day for 24 days plus anti-CD20 250 ug three times weekly for "
            "36 days, from 24 hours post-engraftment"
        ),
        "treatment_days": COMBINATION_TREATMENT_DAYS,
        "no_gross_tumour_by_day": 21,
        "combination_alive_at_day_68": COMBINATION_ALIVE_AT_DAY_68,
        "combination_survival_fraction": alive / total,
        "monotherapy_progressed_by_day_60": MONOTHERAPY_PROGRESSED_BY_DAY_60,
        "monotherapy_progression_fraction": prog / prog_total,
        "microscopic_disease_in_cv1_monotherapy": (8, 10),
        "is_the_shape_censored": True,
        "report_034_result_1": (
            "a reported finite median is positive evidence of an open route"
        ),
        "report_034_refutation_fires_against_it": False,
        "is_the_absence_of_a_refutation_a_closure": False,
        "why_not": (
            "report 201 found report 034's refutation test had been carried as its converse -- a "
            "censored shape presented as what closure REQUIRES -- and showed the converse does "
            "not follow. This report does not repeat it: what the 10-of-10 result establishes is "
            "that no finite median refutes here, which is weaker than a closure"
        ),
        "but_is_it_in_compartment": False,
        "so_which_ground_it_answers": (
            "the second (the accelerator is unsupplied), not the third (no in-compartment "
            "censored rate exists)"
        ),
    }


def which_of_report_233s_grounds_this_answers() -> dict[str, object]:
    """One of three. Stated so the ledger cannot drift."""
    return {
        "ground_1_clearance_wiring": "UNTOUCHED, and correctly so -- report 225's design",
        "ground_2_accelerator_unsupplied": "ANSWERED",
        "ground_3_finite_in_compartment_median": "UNTOUCHED -- the censored result is subcutaneous",
        "grounds_remaining": 2,
        "grounds_answered": 1,
        "non_structural_grounds_remaining": 1,
        "what_the_remaining_non_structural_ground_needs": (
            "an in-compartment experiment with a censored survival shape. No such experiment "
            "exists in any species for this arm class in peripheral nerve"
        ),
        "route_status_unchanged": True,
    }


def the_accelerator_claim() -> Claim:
    """The claim this report adds. Scoped to the second horn, which is not the conjunct."""
    bk = the_breakeven_affinity_multiple()
    return Claim(
        name="l6_the_second_horn_rests_on_the_forbidden_model",
        statement=(
            "L6's two-horn dilemma refuses its second horn -- an exogenous, "
            "eIF2alpha-independent opsonin -- on cns_access = 0.002 applied linearly, the model "
            "l6_effector_reach forbids for a saturating binder. An opsonin saturates, so the "
            "prohibition reaches it. Under the occupancy model the conjunction's retention is a "
            "PRODUCT of two occupancy ratios, and the CD20 side meets its share at a systemic "
            f"free concentration exceeding the canine CD20 K_D by {bk['breakeven_concentration_over_kd']:.2f}-fold "
            "-- parameter-sensitive over the swept span, not a closure. The first horn is "
            "untouched"
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "PMID 27856424 for the combination result, the in-vitro inertness of both single "
                "agents and the canine CD47 antagonism IC50; PMID 38662527 for the opsonin arm's "
                "measured canine depletion rate; l6_marking_independence for the dilemma; swept "
                "with canine_onc.escape.robustness.sweep"
            ),
            note=(
                "DERIVED. The combination outcome and both single-agent inertness results are "
                "MEASURED in the canine system; the occupancy form is the package's own stated "
                "model; the CD20 affinity multiple is STIPULATED and swept. No Bliss excess is "
                "claimed and no kill credit is taken against the first horn"
            ),
            transfer_direction=(
                "none for the canine target and canine effector results; murine host for the "
                "xenograft, which is the arm's own reference condition"
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis="the peripheral-nerve sub-compartment, report 226's binding stratum",
            stipulated_inputs=(
                "antibody-dependent phagocytosis tracks fractional antigen occupancy",
                "the conjunction's retention is the product of the two occupancy ratios",
                "the CD20 concentration-to-K_D multiple spans 10 to 1e5",
            ),
        ),
        load_bearing=False,
        tags=("L6", "opsonin", "conjunction", "second-horn", "does-not-close-the-conjunct"),
    )


def decide_second_horn() -> dict[str, object]:
    """What this report moved. Read the programme summary; never assert it."""
    summary = program_closure_summary()
    bk = the_breakeven_affinity_multiple()
    swept = sweep_the_cd20_affinity_multiple()
    gap = the_model_error_compounds_per_antibody_arm()
    return {
        "act_performed": (
            "found L6's two-horn dilemma refuses its second horn in the model report 233 found "
            "forbidden, identified the accelerator the surface-signal deficit names as an arm "
            "already in ARM_TABLE and absent from the partner list, computed the conjunction as "
            "a product rather than a sum, and swept the one unowned affinity"
        ),
        "the_second_horn_is_the_forbidden_model": True,
        "the_first_horn_is_untouched": True,
        "is_it_still_a_dilemma": False,
        "breakeven_concentration_over_kd": bk["breakeven_concentration_over_kd"],
        "sweep_verdict": swept["verdict"],
        "sweep_closed_fraction": swept["closed_fraction"],
        "robustly_closed": swept["robustly_closed"],
        "two_antibody_model_gap_fold": gap["gap_fold"],
        "grounds_answered": 1,
        "grounds_remaining": 2,
        "the_additivity_correction_is_scope_not_fact": True,
        "operator_changed": False,
        "arm_table_repriced": False,
        "conjunct_moved": False,
        "route_moved": False,
        "l6_status": "PARTIAL" if "L6" in summary["partial"] else "see program_closure_summary",
        "conjuncts_unmet": ("binding_stratum_served",),
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "conjunction_holds": summary["conjunction_holds"],
        "status": (
            "L6'S TWO-HORN DILEMMA REFUSES ITS SECOND HORN -- AN EXOGENOUS OPSONIN -- ON THE "
            "LINEAR MODEL REPORT 233 FOUND FORBIDDEN, AND AN OPSONIN SATURATES, SO THE "
            "PROHIBITION REACHES IT. THE ACCELERATOR THE DEFICIT NAMES IS ALREADY AN ARM_TABLE "
            "ROW AT 0.099/day AND IS ABSENT FROM PROPHAGOCYTIC_PARTNERS, WHOSE STATED REASON FOR "
            "PRICING NO PARTNER IS THE ONE REASON AN OPSONIN DEFEATS. THE MECHANISM IS A "
            "CONJUNCTION AND THE OPERATOR IN USE IS A SUM; BOTH SINGLE AGENTS ARE MEASURED "
            "INERT AND THE COMBINATION CURED 10 OF 10, SO THE SUM IS QUALITATIVELY WRONG IN THE "
            "DIRECTION THAT REFUSES L6. THE TWO-ANTIBODY MODEL GAP IS 131,742-FOLD. THE SWEEP "
            "OVER THE ONE UNOWNED AFFINITY IS PARAMETER_SENSITIVE, NOT ROBUSTLY CLOSED. ONE OF "
            "REPORT 233'S THREE GROUNDS IS ANSWERED; THE FIRST HORN AND THE IN-COMPARTMENT "
            "CENSORED SHAPE ARE UNTOUCHED. L6 STAYS PARTIAL, THE PROGRAMME STAYS NOT DURABLE."
        ),
    }


def what_the_accelerator_does_not_establish() -> tuple[str, ...]:
    """Honest limits."""
    return (
        (
            "It does not close L6 and does not meet binding_stratum_served. The conjunct reads "
            "clearance booleans by report 225's deliberate design and this is a delivery and "
            "mechanism finding"
        ),
        (
            "It does not supply an in-compartment censored survival shape. The 10-of-10 "
            "combination result is SUBCUTANEOUS. Report 034's rule is satisfied by that "
            "experiment for the systemic claim and by nothing for the in-compartment one, which "
            "is report 233's third ground and remains untouched"
        ),
        (
            "It does not reopen or weaken the first horn. The eIF2alpha ceiling argument stands "
            "entirely and no kill credit is taken against it. What is shown is that the SECOND "
            "horn is not a refusal, which makes the pair no longer a dilemma without making "
            "either horn passable"
        ),
        (
            "The sweep is PARAMETER_SENSITIVE and the breakeven lies INSIDE the swept span. The "
            "CD20 concentration-to-K_D multiple is stipulated; PMID 27856424 gives 1E4's canine "
            "CD20 affinity only in a supplementary panel and no number is taken"
        ),
        (
            "It assumes antibody-dependent phagocytosis tracks fractional antigen occupancy and "
            "that the conjunction's retention is the PRODUCT of the two occupancy ratios. Both "
            "are model forms. A cooperative dependence on surface IgG density, or a mechanism in "
            "which one arm gates the other rather than multiplying it, would change the breakeven"
        ),
        (
            "It does not change l6_combination_pivot's operator, does not add the opsonin to "
            "PROPHAGOCYTIC_PARTNERS, and does not reprice ARM_TABLE. All three repairs are named "
            "and left undone, as report 232's registry unification was, because each reprices "
            "every combination in every disease"
        ),
        (
            "It claims no Bliss excess. The correction to l6_priming_term is one of SCOPE -- its "
            "premise that both arms kill something fails for this pair -- and none of its "
            "arithmetic is disturbed. Its zero-Bliss stance remains right for the DAMP priming "
            "partner it was written about"
        ),
        (
            "It applies the same CSF:serum ratio to the endoneurium that report 233 flagged as "
            "report 209's compartment-class transfer, now on a second arm. The detector still "
            "does not exist and the magnitude is still unowned; only the direction is argued"
        ),
    )
