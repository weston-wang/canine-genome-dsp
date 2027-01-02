"""**SUPERSEDED IN PART BY REPORT 137.** The inference this module draws from the median
ecto-calreticulin fold is withdrawn: the estimator is a floor censored at 0.5, not a
ceiling, so ``implied_ever_meets_requirement``, ``sweep_flow_spread`` and
``disseminated_stratum_is_refuted`` no longer carry the weight they claim. The module is
retained unchanged as an audit trail, in the manner of report 129. The canine total-body
dose arithmetic and the phosphatidylserine negative result are untouched and still stand.
See ``canine_onc.escape.l6_marking_identifiability``.

Completeness of target marking: the number report 134 called unmeasured, now bounded.

Report 134 supplied the target-marking term and left closure resting on two quantities it
declined to price: the per-fraction probability that a compartment cell exposes calreticulin,
and field enclosability of the peripheral nerve compartment. It called the first "unmeasured in
every species, because all studies report fluorescence intensity rather than per-cent positive".

That is true of the *reported* statistic and false of what the statistic implies. The reported
quantity is a **median** fluorescence intensity (PMID 31807524 states it explicitly: "The median
fluorescence intensity was calculated by FlowJo"), and a median is a rank statistic. A median
that moves 1.5-2.4x constrains how much of the population moved. This module turns that
constraint into a number, and then decides both of report 134's residues.

Three results, two of them negative
-----------------------------------
1. **The implied marked fraction never reaches the requirement.** Under a two-population mixture
   with a log-normal unmarked distribution, the observed median shift implies a marked fraction
   of at most **0.50**, reached only in the limit of an arbitrarily tight distribution, and as
   low as 0.25 for a broad one. The course requires 0.539-0.579. The gap is small, quantified,
   and in the wrong direction. See :func:`implied_marked_fraction`.
2. **The disseminated nerve stratum is REFUTED, not open.** A field enclosing disseminated
   peripheral nervous system disease approaches total body, and canine total-body tolerance is
   measured: 450 cGy is the "barely 'lethal' dose" (PMID 10360586) and 10 Gy is "a uniformly
   lethal dose in dogs" (PMID 9039935). At 2 Gy per fraction that is a budget of two fractions,
   which demands a per-fraction marking probability above **0.9999**. No endoplasmic-reticulum
   stress response delivers that. This is a refutation on canine data, not a gap.
3. **The enclosable stratum reduces to one unowned number.** At the best implied marking
   probability and the maximum tolerated canine course, the compartment contains no unmarked cell
   only if its burden is below **3.36e7** cells. The platform has no measurement of the sanctuary
   burden, and assigning one is precisely the move report 129 was retracted for. The threshold is
   stated; the quantity is left unowned and named as the next measurement.

The second marking route was refused in the direction it was wanted
-------------------------------------------------------------------
Phosphatidylserine looked like an independent eat-me signal that would lift the joint
per-fraction probability above threshold without either route reaching it alone. Irradiation does
expose it. But PS is the canonical *efferocytosis* ligand, and the published combination that
works **blocks** it rather than exploiting it: anti-PS antibody with 10 Gy whole-brain irradiation
doubled median survival and rendered 13% of rats with intracerebral F98 glioma disease free, and
the stated mechanism is that "[p]hosphatidylserine exposure, which is induced on tumor cells by
irradiation, likely suppresses tumor antigen presentation, and 2aG4 blocks this tolerogenic
effect" (PMID 19887482). The route exists and points the wrong way.

One distinction is worth keeping precise rather than discarding the finding: tolerogenic
efferocytosis still *removes the cell*, and L6 asks for clearance from a sanctuary, not for
priming -- priming is L9's route and is already closed. So PS-mediated clearance would satisfy
L6's requirement while being useless for L9. No magnitude is taken from it here, for two reasons.
The same work reports irradiation-induced PS on tumour *vasculature* rather than on lymphoma
cells, and the one canine experiment inside this compartment that combined irradiation with
systemic therapy recorded it as "ineffective" (PMID 24419974), which under report 034's rule
refutes rather than supports.

What this module does not do
----------------------------
It does not close L6 and it does not promote any route. Its effect on the programme is to replace
one unmeasured quantity and one anatomical hand-wave with three decided numbers, one of which is
a refutation. A stratum claim is not a population claim (report 040), so closure available on a
stratum covering one of four canine presentations cannot be reported as closure of L6.

Limitations
-----------
The geometric spread of the unmarked flow-cytometry distribution is a conventional instrument
parameter, not a measurement from PMID 31807524, and is swept over 1.2-2.5. The mixture model
treats the marked population as cleanly separated from the unmarked one; overlap would lower the
implied marked fraction, never raise it, so the bound is conservative in the direction that
matters. Canine total-body tolerance is quoted from marrow-transplant conditioning studies whose
endpoint is engraftment and lethality, not marking, and is used only as a dose budget.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from statistics import NormalDist

from canine_onc.escape.cd47_phagocytic_arm import LETHAL_BURDEN_SWEEP
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_target_marking_term import (
    CANINE_BRAIN_TOLERANCE_GY,
    ECTO_CRT_FOLD_BRACKET,
    MAX_TOLERATED_CANINE_FRACTION_GY,
    MAX_TOLERATED_CANINE_FRACTIONS,
    field_enclosability_of_the_canine_series,
    required_per_fraction_marking_probability,
    unmarked_fraction_after_course,
)
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "CANINE_TBI_BARELY_LETHAL_GY",
    "CANINE_TBI_CONDITIONING_GY",
    "CANINE_TBI_GRAFT_FAILURE_COHORT",
    "CANINE_TBI_UNIFORMLY_LETHAL_GY",
    "FLOW_GEOMETRIC_SPREAD_SWEEP",
    "PS_IS_THE_TOLEROGENIC_LIGAND",
    "THE_MEDIAN_IS_A_RANK_STATISTIC",
    "THE_SANCTUARY_BURDEN_IS_UNOWNED",
    "WHY_A_STRATUM_IS_NOT_THE_POPULATION",
    "MarkingStratum",
    "burden_threshold_for_completeness",
    "completeness_claim",
    "decide_marking_completeness",
    "disseminated_stratum_is_refuted",
    "fractions_required_for_completeness",
    "implied_marked_fraction",
    "implied_versus_required",
    "marking_strata",
    "sweep_flow_spread",
    "the_second_marking_route_points_the_wrong_way",
    "total_body_fraction_budget",
]


# --------------------------------------------------------------------------------------
# Canine total-body dose budget. In species, and the cap on any field approaching whole body.
# --------------------------------------------------------------------------------------

#: "the barely 'lethal' dose of 450 cGy TBI alone", at which almost 60% of DLA-identical marrow
#: grafts failed. PMID 10360586. Canine, in species.
CANINE_TBI_BARELY_LETHAL_GY: float = 4.5

#: Dose required for comparable engraftment without the anti-TCR antibody, PMID 10360586.
CANINE_TBI_CONDITIONING_GY: float = 9.2

#: "total body irradiation of a dose of 10 Gy, a uniformly lethal dose in dogs". PMID 9039935.
CANINE_TBI_UNIFORMLY_LETHAL_GY: float = 10.0

#: Dogs in the 450 cGy arm of PMID 10360586.
CANINE_TBI_GRAFT_FAILURE_COHORT: int = 39

#: Geometric standard deviation of the unmarked flow-cytometry intensity distribution. A
#: conventional instrument parameter, NOT reported by PMID 31807524, swept rather than relied on.
FLOW_GEOMETRIC_SPREAD_SWEEP: tuple[float, float] = (1.2, 2.5)


THE_MEDIAN_IS_A_RANK_STATISTIC: str = (
    "Report 134 recorded the marking completeness as unmeasured because every study reports "
    "fluorescence intensity rather than per-cent positive. That is true of the reported "
    "statistic and false of what it implies. PMID 31807524 reports a MEDIAN fluorescence "
    "intensity, and a median is a rank statistic: a population whose median moves 1.5-2.4x "
    "constrains how much of that population moved. The constraint is computable, and it is "
    "computed here instead of being called a measurement gap."
)

PS_IS_THE_TOLEROGENIC_LIGAND: str = (
    "Phosphatidylserine was the candidate second eat-me route, independent of calreticulin, "
    "that would have lifted the joint per-fraction probability above threshold without either "
    "route reaching it alone. Irradiation does expose it -- and it is the canonical "
    "efferocytosis ligand. The published combination that works BLOCKS it: anti-PS antibody "
    "with whole-brain irradiation doubled median survival in rats with intracerebral glioma "
    "because PS exposure induced by irradiation 'likely suppresses tumor antigen "
    "presentation'. The route exists and points the wrong way."
)

THE_SANCTUARY_BURDEN_IS_UNOWNED: str = (
    "The enclosable stratum closes if and only if the sanctuary burden is below a stated "
    "threshold. The platform has no measurement of the sanctuary burden. Assigning one -- "
    "taking a fraction of the systemic lethal burden and calling it the compartment's -- is "
    "precisely the move report 129 was retracted for. The threshold is stated and the quantity "
    "is left unowned."
)

WHY_A_STRATUM_IS_NOT_THE_POPULATION: str = (
    "Closure available on a stratum covering one of four canine presentations is not closure "
    "of L6. Report 040 built the scope machinery for exactly this, and reporting a stratum "
    "claim as a population claim is the error it prevents."
)


@dataclass(frozen=True)
class MarkingStratum:
    """One presentation of the compartment, with the dose budget its geometry allows.

    ``canine_reports`` counts the reports in ``l6_site_resolution``'s series that this stratum
    covers, so ``scope_fraction`` is derived from evidence rather than asserted.
    """

    name: str
    canine_reports: int
    field_approximates_total_body: bool
    dose_budget_gy: float
    budget_source: str

    def __post_init__(self) -> None:
        if not self.name.strip() or not self.budget_source.strip():
            raise ValueError("a stratum needs a name and a budget source")
        if self.canine_reports < 0:
            raise ValueError("a stratum cannot cover a negative number of reports")
        if self.dose_budget_gy <= 0:
            raise ValueError("a stratum needs a positive dose budget")

    @property
    def fractions_available(self) -> int:
        """Fractions of the marking fraction size the budget allows, rounded down."""
        return int(self.dose_budget_gy // MAX_TOLERATED_CANINE_FRACTION_GY)

    @property
    def required_probability(self) -> float:
        """Per-fraction marking probability this stratum demands, at the conservative burden."""
        if self.fractions_available < 1:
            return 1.0
        return required_per_fraction_marking_probability(fractions=self.fractions_available)


def marking_strata() -> tuple[MarkingStratum, ...]:
    """The two strata, with the canine report counts that set their scope."""
    series = field_enclosability_of_the_canine_series()
    return (
        MarkingStratum(
            name="enclosable by one field (cranial, or a single named nerve trunk)",
            canine_reports=int(series["field_enclosable"]),
            field_approximates_total_body=False,
            dose_budget_gy=CANINE_BRAIN_TOLERANCE_GY[0],
            budget_source="PMID 8532974 and PMID 16355679 (canine brain tolerance, 46 dogs)",
        ),
        MarkingStratum(
            name="disseminated across the peripheral nervous system",
            canine_reports=int(series["not_field_enclosable"]),
            field_approximates_total_body=True,
            dose_budget_gy=CANINE_TBI_BARELY_LETHAL_GY,
            budget_source=(
                f"PMID 10360586 ({CANINE_TBI_BARELY_LETHAL_GY} Gy is the barely lethal canine "
                f"total-body dose, {CANINE_TBI_GRAFT_FAILURE_COHORT} dogs) and PMID 9039935 "
                f"({CANINE_TBI_UNIFORMLY_LETHAL_GY} Gy is uniformly lethal in dogs)"
            ),
        ),
    )


def implied_marked_fraction(
    fold: float, *, geometric_spread: float = FLOW_GEOMETRIC_SPREAD_SWEEP[0]
) -> float:
    """Marked fraction implied by a median fluorescence shift of ``fold``.

    Two-population mixture: a fraction ``p`` of cells become marked, the rest stay at the
    unmarked log-normal distribution with geometric standard deviation ``geometric_spread``.
    For ``p < 0.5`` the population median is the ``0.5/(1-p)`` quantile of the unmarked
    distribution, so ``fold = spread ** Phi_inv(0.5/(1-p))`` and ``p`` follows. The result is
    capped at 0.5, because a median shift larger than the unmarked distribution can supply means
    only that the median has moved into the marked population -- it carries no information above
    one half.

    Treating the marked population as cleanly separated is conservative in the direction that
    matters: overlap would lower the implied fraction, never raise it.
    """
    if fold <= 1.0:
        raise ValueError("a fold that does not exceed 1.0 is not a marking observation")
    if geometric_spread <= 1.0:
        raise ValueError("a geometric standard deviation must exceed 1.0")
    z = math.log(fold) / math.log(geometric_spread)
    q = NormalDist().cdf(z)
    if q >= 1.0:
        return 0.5
    return min(1.0 - 0.5 / q, 0.5)


def implied_versus_required() -> dict[str, object]:
    """The gap: what the median shift implies against what the course demands."""
    spread_lo, spread_hi = FLOW_GEOMETRIC_SPREAD_SWEEP
    fold_lo, fold_hi = ECTO_CRT_FOLD_BRACKET
    implied = [
        implied_marked_fraction(f, geometric_spread=s)
        for f in (fold_lo, fold_hi)
        for s in (spread_lo, spread_hi)
    ]
    required = [
        required_per_fraction_marking_probability(burden=b) for b in LETHAL_BURDEN_SWEEP
    ]
    best_implied, worst_required = max(implied), min(required)
    return {
        "implied_bracket": (round(min(implied), 4), round(best_implied, 4)),
        "required_bracket": (round(min(required), 4), round(max(required), 4)),
        "best_implied": round(best_implied, 4),
        "most_forgiving_requirement": round(worst_required, 4),
        "gap": round(worst_required - best_implied, 4),
        "implied_ever_meets_requirement": best_implied >= worst_required,
        "at_what_fractions": MAX_TOLERATED_CANINE_FRACTIONS,
        "why_the_cap_at_one_half": (
            "a median shift carries no information about the marked fraction above one half, "
            "so the implied value saturates there however large the fold"
        ),
        "note": THE_MEDIAN_IS_A_RANK_STATISTIC,
        "superseded_by": (
            "report 137: this reading is WITHDRAWN. implied_marked_fraction returns a floor, not a ceiling, and is censored at 0.5; see l6_marking_identifiability. Retained unchanged as an audit trail, as report 129's module was."
        ),
    }


def fractions_required_for_completeness(
    *, marking_probability: float = 0.5, burden: float = LETHAL_BURDEN_SWEEP[1]
) -> dict[str, object]:
    """Fractions needed to leave no unmarked cell, and the dose that costs."""
    if not 0.0 < marking_probability < 1.0:
        raise ValueError("a marking probability must lie strictly in (0, 1)")
    if burden <= 1.0:
        raise ValueError("a burden of one cell or fewer makes the question vacuous")
    exact = math.log(burden) / -math.log(1.0 - marking_probability)
    needed = math.ceil(exact)
    dose = needed * MAX_TOLERATED_CANINE_FRACTION_GY
    tol_lo, tol_hi = CANINE_BRAIN_TOLERANCE_GY
    return {
        "marking_probability": marking_probability,
        "burden": burden,
        "fractions_required": needed,
        "dose_required_gy": round(dose, 1),
        "canine_tolerance_gy": CANINE_BRAIN_TOLERANCE_GY,
        "within_tolerance": dose <= tol_hi,
        "overshoot_gy": round(max(0.0, dose - tol_hi), 1),
        "verdict": "deliverable" if dose <= tol_lo else "over the canine dose budget",
    }


def burden_threshold_for_completeness(
    *,
    marking_probability: float = 0.5,
    fractions: int = MAX_TOLERATED_CANINE_FRACTIONS,
) -> float:
    """Largest sanctuary burden leaving no unmarked cell, at a given probability and course.

    Inverts ``(1-p)**n * burden < 1``. This is the one number the enclosable stratum turns on,
    and the platform does not own it.
    """
    residual = unmarked_fraction_after_course(marking_probability, fractions)
    return 1.0 / residual


def sweep_flow_spread() -> RobustnessResult:
    """Does the implied marked fraction ever meet the requirement, across instrument spread?

    Load-bearing. The sweep is over the one parameter of the mixture model that is not
    reported, at the most favourable fold in the measured bracket.
    """
    lo, hi = FLOW_GEOMETRIC_SPREAD_SWEEP
    requirement = required_per_fraction_marking_probability(burden=LETHAL_BURDEN_SWEEP[0])

    def closes(spread: float) -> bool:
        return implied_marked_fraction(ECTO_CRT_FOLD_BRACKET[1], geometric_spread=spread) >= (
            requirement
        )

    return sweep(
        "geometric spread of the unmarked flow-cytometry distribution",
        lo,
        hi,
        closes,
        contingent_on=(
            (
                "evaluated at the top of the measured fold bracket and the most forgiving "
                "burden corner, so a failure here is a failure at the arm's best corner"
            ),
            (
                "WITHDRAWN by report 137: the estimator this sweep evaluates is censored at "
                "0.5 and every sample sits at that censoring point, so the unanimity reports "
                "the estimator's blind spot rather than the parameter's influence"
            ),
        ),
    )


def total_body_fraction_budget() -> dict[str, object]:
    """The canine total-body dose budget, and how many marking fractions it buys."""
    fractions = int(CANINE_TBI_BARELY_LETHAL_GY // MAX_TOLERATED_CANINE_FRACTION_GY)
    return {
        "barely_lethal_gy": CANINE_TBI_BARELY_LETHAL_GY,
        "uniformly_lethal_gy": CANINE_TBI_UNIFORMLY_LETHAL_GY,
        "conditioning_dose_gy": CANINE_TBI_CONDITIONING_GY,
        "cohort_dogs": CANINE_TBI_GRAFT_FAILURE_COHORT,
        "fraction_size_gy": MAX_TOLERATED_CANINE_FRACTION_GY,
        "fractions_available": fractions,
        "required_probability_at_that_budget": round(
            required_per_fraction_marking_probability(fractions=fractions), 5
        ),
        "sources": "PMID 10360586; PMID 9039935",
        "in_species": True,
    }


def disseminated_stratum_is_refuted() -> dict[str, object]:
    """The dominant stratum is refuted on canine data, not left open."""
    budget = total_body_fraction_budget()
    stratum = marking_strata()[1]
    gap = implied_versus_required()
    return {
        "stratum": stratum.name,
        "canine_reports_covered": stratum.canine_reports,
        "fractions_available": budget["fractions_available"],
        "required_probability": budget["required_probability_at_that_budget"],
        "best_implied_probability": gap["best_implied"],
        "shortfall_fold": round(
            float(budget["required_probability_at_that_budget"])
            / float(gap["best_implied"]),  # type: ignore[arg-type]
            3,
        ),
        "verdict": "REFUTED",
        "why": (
            "a field enclosing disseminated peripheral nervous system disease approaches total "
            "body, and the canine total-body budget buys "
            f"{budget['fractions_available']} marking fractions, which demand a per-fraction "
            f"marking probability of {budget['required_probability_at_that_budget']}. The "
            "median shift implies at most "
            f"{gap['best_implied']}. No endoplasmic-reticulum stress response closes that gap."
        ),
        "not_a_measurement_gap": (
            "this is a refutation on in-species dose data, so it is a negative result rather "
            "than an open route awaiting an assay"
        ),
        "superseded_by": (
            "report 137: this reading is WITHDRAWN. implied_marked_fraction returns a floor, not a ceiling, and is censored at 0.5; see l6_marking_identifiability. Retained unchanged as an audit trail, as report 129's module was."
        ),
        "corroborated_by": (
            "dogs on doxorubicin-containing protocols still present with nerve-compartment "
            "disease, and the one canine case combining irradiation with systemic therapy "
            "recorded it as ineffective (PMID 24419974), so a systemic marking agent that must "
            "cross the barrier is independently refuted in this compartment"
        ),
    }


def the_second_marking_route_points_the_wrong_way() -> dict[str, object]:
    """Phosphatidylserine: exposed by irradiation, and tolerogenic. Recorded as negative."""
    return {
        "candidate": "phosphatidylserine as an independent eat-me signal",
        "why_it_was_wanted": (
            "a second independent route would lift the joint per-fraction probability to "
            "1-(1-p_CRT)(1-p_PS), above threshold without either route reaching it alone"
        ),
        "is_exposed_by_irradiation": True,
        "is_pro_phagocytic_in_the_useful_sense": False,
        "what_the_literature_does_with_it": (
            "blocks it: anti-PS antibody with 10 Gy whole-brain irradiation doubled median "
            "survival and rendered 13% of rats with intracerebral F98 glioma disease free, "
            "because irradiation-induced PS exposure 'likely suppresses tumor antigen "
            "presentation' (PMID 19887482)"
        ),
        "the_distinction_kept": (
            "tolerogenic efferocytosis still removes the cell, and L6 asks for clearance from "
            "a sanctuary rather than for priming, which is L9's route and already closed -- so "
            "PS-mediated clearance would satisfy L6 while being useless for L9"
        ),
        "why_no_magnitude_is_taken": (
            "the irradiation-induced PS in that work is on tumour vasculature rather than on "
            "lymphoma cells, and the one canine experiment inside this compartment that "
            "combined irradiation with systemic therapy was ineffective (PMID 24419974), which "
            "under report 034's rule refutes rather than supports"
        ),
        "verdict": "REFUSED as a closing route; recorded as a negative result",
        "statement": PS_IS_THE_TOLEROGENIC_LIGAND,
    }


def decide_marking_completeness() -> dict[str, object]:
    """The honest decision across both strata. L6 stays PARTIAL."""
    gap = implied_versus_required()
    strata = marking_strata()
    enclosable, disseminated = strata
    threshold = burden_threshold_for_completeness()
    cost = fractions_required_for_completeness()
    total_reports = sum(s.canine_reports for s in strata)
    return {
        "implied_marked_fraction": gap["implied_bracket"],
        "required_marked_fraction": gap["required_bracket"],
        "implied_ever_meets_requirement": gap["implied_ever_meets_requirement"],
        "enclosable_stratum": {
            "name": enclosable.name,
            "canine_reports": enclosable.canine_reports,
            "scope_fraction": round(enclosable.canine_reports / total_reports, 4),
            "fractions_available": enclosable.fractions_available,
            "burden_threshold_for_closure": round(threshold, 1),
            "dose_if_the_full_lethal_burden_is_assumed_gy": cost["dose_required_gy"],
            "that_dose_is": cost["verdict"],
            "verdict": "OPEN on one unowned number: the sanctuary burden",
        },
        "disseminated_stratum": {
            "name": disseminated.name,
            "canine_reports": disseminated.canine_reports,
            "scope_fraction": round(disseminated.canine_reports / total_reports, 4),
            "fractions_available": disseminated.fractions_available,
            "verdict": "REFUTED",
        },
        "second_route": the_second_marking_route_points_the_wrong_way()["verdict"],
        "route_status": "PARTIAL",
        "programme_verdict": "NOT DURABLE",
        "why_this_is_not_closure": WHY_A_STRATUM_IS_NOT_THE_POPULATION,
    }


def completeness_claim() -> Claim:
    """The claim, graded DERIVED and explicitly not load-bearing for closure."""
    gap = implied_versus_required()
    budget = total_body_fraction_budget()
    threshold = burden_threshold_for_completeness()
    return Claim(
        name="L6 marking completeness",
        statement=(
            "The marking completeness report 134 called unmeasured is bounded by the statistic "
            "already published: a median fluorescence shift of "
            f"{ECTO_CRT_FOLD_BRACKET[0]}-{ECTO_CRT_FOLD_BRACKET[1]}x implies a marked fraction "
            f"of at most {gap['best_implied']}, against a requirement of "
            f"{gap['most_forgiving_requirement']} at the most forgiving burden corner. The "
            "disseminated nerve stratum is REFUTED on canine total-body dose data, which buy "
            f"{budget['fractions_available']} marking fractions and demand "
            f"{budget['required_probability_at_that_budget']}. The enclosable stratum turns on "
            f"one unowned number: it closes only if the sanctuary burden is below {threshold:.3g} "
            "cells, which the platform does not measure and will not assign."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derivation:median-rank-constraint on PMID 31807524 (median fluorescence "
                "intensity, 4 human carcinoma lines); PMID 10360586 and PMID 9039935 (canine "
                "total-body dose budget); PMID 8532974 and PMID 16355679 (canine brain "
                "tolerance); PMID 19887482 (phosphatidylserine exposed by irradiation is "
                "tolerogenic and is blocked, not exploited); PMID 24419974 (irradiation with "
                "systemic therapy ineffective inside this canine compartment)"
            ),
            note=THE_SANCTUARY_BURDEN_IS_UNOWNED,
            scope="population",
            stipulated_inputs=(
                (
                    "geometric spread of the unmarked flow-cytometry distribution, a "
                    "conventional instrument parameter swept over "
                    f"{FLOW_GEOMETRIC_SPREAD_SWEEP[0]}-{FLOW_GEOMETRIC_SPREAD_SWEEP[1]}"
                ),
                (
                    "clean separation of the marked from the unmarked population, which is "
                    "conservative: overlap lowers the implied fraction and never raises it"
                ),
            ),
        ),
        load_bearing=False,
        tags=("L6", "target-marking", "completeness", "report-135"),
    )
