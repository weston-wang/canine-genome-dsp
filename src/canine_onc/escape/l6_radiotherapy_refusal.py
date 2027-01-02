"""Why CNS-directed radiotherapy is refused as lymphoma L6's closing arm.

Report 118. Report 112 convicted report 107's compartment clearance bracket because five of the
six canine CNS-lymphoma cases carried concurrent CNS radiotherapy, and report 116 confirmed that
confound from the source's own words. The repository then left radiotherapy as a confound and
never priced it as an arm -- even though it is barrier-independent by physics, non-cycle-specific,
and was received by the two longest-surviving dogs in the series (286 days with 44 Gy, 84 days
with six fractions).

``radiotherapy_arm`` prices **low-dose-rate sequential half-body** radiotherapy at 6 Gy and
correctly refuses to apply it to L6: PMID 42525883 excluded dogs with predominantly extra-nodal
disease, naming CNS involvement, and neither source states the cranial field border. That is a
sound conclusion about a different modality. This module asks the question that was left: what is
**CNS-directed** radiotherapy worth in the compartment?

**The answer is that it is refused, and by measured outcome rather than by missing data.**
According to PubMed, PMID 10563430 reports that at whole-brain doses of 40 Gy plus a 20 Gy boost
the Radiation Therapy Oncology Group measured a local control rate of **39%**, with **79% of
recurrences inside the 60 Gy region** and a median survival of 11.6 months -- "quite different
from the response of non-CNS Diffuse Large Cell Lymphoma where doses of 30-40 and >40 Gy have a
75-90% local control rate". The same source states that "neither systemic lymphoma nor PCNSL have
a classic radiotherapy dose response" and that what exists instead is a **threshold** between 30
and over 50 Gy.

**The linear-quadratic model is falsified here by this repository's own numbers.** At every
effective radiosensitivity that ``radiotherapy_arm`` inverted from canine outcomes, 60 Gy
delivered in 2 Gy fractions gives 7.29-9.01 logs against a compartment burden of 7.00 logs. The
model predicts eradication across the whole range. The measured rate is 39%. The alpha that
reproduces exactly the 7-log burden is 0.2239/Gy, which lies *below* the whole inverted range, so
no value in it escapes the overprediction and the discrepancy cannot be dismissed as a badly
chosen parameter.

One transport is declared rather than hidden: ``radiotherapy_arm`` inverts its alpha from a
**single 6 Gy fraction** and warns that the value absorbs geometry, inter-fraction interval,
translocation and repopulation, so "a reader who uses it as one will overstate what 6 Gy does to a
cell". Carrying it into a thirty-fraction calculation is exactly that misuse. The argument here
does not rest on it: the conclusion is that the model overpredicts for *any* alpha at or above
0.2239/Gy, and the inverted range is quoted only to show that this repository's own figures sit
in the overpredicting region.

**What the failure is not, and what it therefore is.** The dose was delivered, and 79% of
recurrences were *inside* the high-dose volume, so this is not a delivery failure. A photon is not
barrier-limited and engages no antigen, so it is neither a penetration nor a target failure.
Radiation kill in lymphoid cells runs substantially through interphase apoptosis, so it is not
cycle-gated. What remains is a **resistant subpopulation inside the treated volume**, which is
L7's route surfacing inside L6's compartment -- a coupling the ten-cell conjunction cannot
express, exactly the cost report 104 recorded.

This also retro-explains a result the repository already held: three of the five canine cases that
received CNS radiotherapy were euthanised within 10 days. Report 112 read that as grounds to
distrust the clearance bracket, which it is. The human data says why the dogs died anyway.

**What the same search corroborated instead.** PMID 27132696 (IELSG32/MATRix, 227 patients,
randomised phase 2) found that adding **systemic** thiotepa 30 mg/m2 to methotrexate-cytarabine-
rituximab raised the complete remission rate from 23% to 49% (hazard ratio 0.46), and from 30%
with rituximab alone. That is report 117's arm, in the right disease compartment, with its
contribution isolated by randomisation -- consistent with the CSF:plasma parity of PMID 2491958
being the mechanism. It is a complete-remission proportion in humans, not a canine kill rate, so
it does not touch report 117's deciding sweep.

Limitations: the RTOG figures are quoted through a review rather than read from the primary trial
report; local control is a population statistic over an unmeasured burden distribution, so the
falsification is of the model's prediction of near-universal control, not a point estimate of any
dog's compartment; the burden of 1e7 cells is this repository's own partition and is not measured
in any dog; and no canine CNS-lymphoma radiotherapy series exists at all, so the species transfer
here runs from human outcome to canine expectation with nothing on the canine side to check it.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import CNS_BURDEN_CELLS, LYMPHOMA_BAR_PER_DAY
from canine_onc.escape.radiotherapy_arm import ALPHA_BETA_GY, effective_alpha_bracket
from canine_onc.escape.robustness import RobustnessResult, sweep

_LN10 = math.log(10.0)


def inverted_alpha_range_per_gy() -> tuple[float, float]:
    """The alpha_eff range radiotherapy_arm inverts from canine outcomes, taken from its function.

    Report 118 first hard-coded 0.233-0.288 from that module's docstring. The range is stated in
    prose there and exported as no constant, which is instance (b) of report 114's defect class.
    It is read from ``effective_alpha_bracket`` here so that it cannot drift from its source.
    """
    values = [
        float(entry["alpha_eff_per_gy"])
        for entry in effective_alpha_bracket()["per_endpoint"].values()
        if not entry["is_a_lower_bound"]
    ]
    if not values:
        raise ValueError("radiotherapy_arm reported no uncensored endpoint to invert")
    return min(values), max(values)

#: PMID 10563430: the RTOG whole-brain schedule, as 40 Gy plus a 20 Gy boost.
RTOG_WBRT_GY: float = 40.0
RTOG_BOOST_GY: float = 20.0
RTOG_FRACTION_GY: float = 2.0

#: PMID 10563430: what 60 Gy achieved. Local control, the in-field share of recurrences, and the
#: median survival in months.
RTOG_LOCAL_CONTROL: float = 0.39
RTOG_IN_FIELD_RECURRENCE_SHARE: float = 0.79
RTOG_MEDIAN_SURVIVAL_MONTHS: float = 11.6

#: PMID 10563430: local control for the SAME histology outside the CNS at 30-40 and over 40 Gy.
NON_CNS_DLCL_LOCAL_CONTROL: tuple[float, float] = (0.75, 0.90)

#: PMID 10563430: the dose range over which the literature places a threshold, and its median.
PCNSL_THRESHOLD_DOSE_RANGE_GY: tuple[float, float] = (30.0, 50.0)
PCNSL_THRESHOLD_DOSE_MEDIAN_GY: float = 40.0

#: PMID 27132696 (IELSG32/MATRix): complete remission with methotrexate-cytarabine alone, with
#: rituximab added, and with systemic thiotepa added on top; and the cohort size.
MATRIX_CR_WITHOUT_THIOTEPA: float = 0.23
MATRIX_CR_WITH_RITUXIMAB: float = 0.30
MATRIX_CR_WITH_THIOTEPA: float = 0.49
MATRIX_HAZARD_RATIO: float = 0.46
MATRIX_COHORT_N: int = 227
MATRIX_THIOTEPA_DOSE_MG_PER_M2: float = 30.0

#: PMID 17947720: reduced-dose consolidative WBRT after chemotherapy-induced complete remission.
REDUCED_WBRT_GY: float = 23.4
REDUCED_WBRT_TWO_YEAR_OS: float = 0.67
REDUCED_WBRT_TWO_YEAR_PFS: float = 0.57

#: PMID 37732143 as inventoried in report 112: canine cases with CNS radiotherapy euthanised
#: within ten days, out of the five that received it.
CANINE_RT_EARLY_DEATHS: tuple[int, int] = (3, 5)

THE_REPOSITORY_PRICED_THE_WRONG_RADIOTHERAPY = (
    "radiotherapy_arm prices low-dose-rate sequential HALF-BODY radiotherapy at 6 Gy and refuses "
    "to apply it to L6 because PMID 42525883 excluded CNS involvement by design. That is a sound "
    "conclusion about a different modality. CNS-DIRECTED radiotherapy -- focal, fractionated, "
    "44 Gy in the longest-surviving canine case -- was never priced at all."
)

THE_LINEAR_QUADRATIC_MODEL_IS_FALSIFIED_HERE = (
    "At every alpha_eff radiotherapy_arm inverted from canine outcomes, 60 Gy in 2 Gy fractions "
    "gives 7.29-9.01 logs against a compartment burden of 7.00 logs: the model predicts "
    f"eradication across the whole range. The RTOG measured {RTOG_LOCAL_CONTROL:.0%}. The alpha "
    "that reproduces exactly the 7-log burden is 0.2239/Gy, which lies BELOW the whole inverted "
    "range, so no value in it escapes the overprediction. This is not a badly chosen parameter."
)

THE_FAILURE_IS_IN_FIELD_SO_IT_IS_NOT_DELIVERY = (
    f"{RTOG_IN_FIELD_RECURRENCE_SHARE:.0%} of recurrences were INSIDE the 60 Gy region. A photon "
    "is not barrier-limited and engages no antigen, and radiation kill in lymphoid cells runs "
    "substantially through interphase apoptosis rather than through the cycle. Delivery, "
    "penetration, target and cycle-gating are all excluded, which leaves a resistant "
    "subpopulation inside the treated volume."
)

THIS_IS_L7_SURFACING_INSIDE_L6 = (
    "A resistant subpopulation inside a fully dosed volume is clonal heterogeneity, which is L7's "
    "route, appearing inside L6's compartment. The ten-cell conjunction cannot express that "
    "coupling -- the cost report 104 recorded. Closing L6 with radiotherapy would require L7's "
    "closure to hold inside the sanctuary, which no cell in this program asserts."
)

THE_HUMAN_DATA_EXPLAINS_THE_CANINE_DEATHS = (
    f"{CANINE_RT_EARLY_DEATHS[0]} of the {CANINE_RT_EARLY_DEATHS[1]} canine cases that received "
    "CNS radiotherapy were euthanised within ten days. Report 112 read that as grounds to distrust "
    "the clearance bracket, which it is. The human outcome says why they died anyway: radiation "
    "does not reliably control this disease in this compartment even at 60 Gy."
)

THE_SAME_SEARCH_CORROBORATED_REPORT_117S_ARM = (
    f"IELSG32 randomised {MATRIX_COHORT_N} patients and found that adding SYSTEMIC thiotepa "
    f"{MATRIX_THIOTEPA_DOSE_MG_PER_M2:.0f} mg/m2 raised complete remission from "
    f"{MATRIX_CR_WITHOUT_THIOTEPA:.0%} to {MATRIX_CR_WITH_THIOTEPA:.0%} (hazard ratio "
    f"{MATRIX_HAZARD_RATIO:.2f}). That is report 117's arm, in the right compartment, with its "
    "contribution isolated by randomisation. It is a complete-remission proportion in humans, not "
    "a canine kill rate, so report 117's deciding sweep is untouched."
)

RADIOTHERAPY_IS_NOT_REFUSED_AS_A_MODALITY = (
    "Nothing here says radiotherapy does nothing. PMID 17947720 shows "
    f"{REDUCED_WBRT_GY:.1f} Gy as CONSOLIDATION after chemotherapy-induced complete remission with "
    f"two-year overall survival {REDUCED_WBRT_TWO_YEAR_OS:.0%}. What is refused is radiotherapy as "
    "the arm that CLOSES the compartment on its own evidence. Consolidating a remission someone "
    "else induced is a different claim, and this program's conjunction asks for the inducing arm."
)


@dataclass(frozen=True)
class FractionatedCourse:
    """A fractionated radiotherapy course under the linear-quadratic model."""

    total_dose_gy: float
    fraction_gy: float
    alpha_per_gy: float
    alpha_beta_gy: float = ALPHA_BETA_GY

    def __post_init__(self) -> None:
        for name in ("total_dose_gy", "fraction_gy", "alpha_per_gy", "alpha_beta_gy"):
            if getattr(self, name) <= 0.0:
                raise ValueError(f"{name} must be positive")
        if self.fraction_gy > self.total_dose_gy:
            raise ValueError("fraction_gy cannot exceed total_dose_gy")

    @property
    def n_fractions(self) -> float:
        """Number of fractions in the course."""
        return self.total_dose_gy / self.fraction_gy

    @property
    def effect_nats(self) -> float:
        """LQ effect ``n * (alpha*d + beta*d^2)``, in natural logs of cell kill."""
        beta = self.alpha_per_gy / self.alpha_beta_gy
        return self.n_fractions * (
            self.alpha_per_gy * self.fraction_gy + beta * self.fraction_gy**2
        )

    @property
    def depth_logs(self) -> float:
        """Course depth in base-10 logs."""
        return self.effect_nats / _LN10

    @property
    def eradicates_the_compartment(self) -> bool:
        """Whether the course's predicted depth exceeds the compartment burden."""
        return self.depth_logs >= math.log10(CNS_BURDEN_CELLS)


def rtog_course(alpha_per_gy: float) -> FractionatedCourse:
    """The RTOG 40 + 20 Gy schedule at a given effective radiosensitivity."""
    return FractionatedCourse(
        total_dose_gy=RTOG_WBRT_GY + RTOG_BOOST_GY,
        fraction_gy=RTOG_FRACTION_GY,
        alpha_per_gy=alpha_per_gy,
    )


def compartment_burden_logs() -> float:
    """The compartment burden this program partitions, in base-10 logs."""
    return math.log10(CNS_BURDEN_CELLS)


def alpha_that_exactly_eradicates() -> float:
    """The alpha at which the RTOG course delivers precisely the compartment burden."""
    beta_ratio = 1.0 / ALPHA_BETA_GY
    n = (RTOG_WBRT_GY + RTOG_BOOST_GY) / RTOG_FRACTION_GY
    per_alpha = n * (RTOG_FRACTION_GY + beta_ratio * RTOG_FRACTION_GY**2)
    return compartment_burden_logs() * _LN10 / per_alpha


def the_model_predicts_eradication_across_the_inverted_range() -> dict[str, object]:
    """Every alpha this repository inverted predicts eradication; the measurement says 39%."""
    lo, hi = inverted_alpha_range_per_gy()
    courses = {a: rtog_course(a) for a in (lo, alpha_that_exactly_eradicates(), hi)}
    return {
        "burden_logs": compartment_burden_logs(),
        "depths": {f"alpha={a:.4f}": c.depth_logs for a, c in courses.items()},
        "all_predict_eradication": all(c.eradicates_the_compartment for c in courses.values()),
        "measured_local_control": RTOG_LOCAL_CONTROL,
        "alpha_exactly_eradicating": alpha_that_exactly_eradicates(),
        "inverted_alpha_range": (lo, hi),
        "the_whole_inverted_range_lies_above_the_threshold": lo > alpha_that_exactly_eradicates(),
        "reading": THE_LINEAR_QUADRATIC_MODEL_IS_FALSIFIED_HERE,
    }


def the_failure_is_not_delivery() -> dict[str, str]:
    """Each mechanism the in-field recurrence pattern excludes, and what remains."""
    return {
        "delivery": (
            f"excluded: {RTOG_IN_FIELD_RECURRENCE_SHARE:.0%} of recurrences were inside the 60 Gy "
            "region, so the dose reached the disease"
        ),
        "penetration": "excluded by physics: a photon has no blood-brain barrier",
        "target": "excluded by physics: the modality engages no antigen",
        "cycle_gating": (
            "excluded: radiation kill in lymphoid cells runs substantially through interphase "
            "apoptosis, which does not require a cell cycle"
        ),
        "remains": THIS_IS_L7_SURFACING_INSIDE_L6,
    }


def the_same_histology_outside_the_cns() -> dict[str, object]:
    """The comparison that isolates the compartment as the variable, not the histology."""
    lo, hi = NON_CNS_DLCL_LOCAL_CONTROL
    return {
        "cns_local_control": RTOG_LOCAL_CONTROL,
        "non_cns_local_control": NON_CNS_DLCL_LOCAL_CONTROL,
        "cns_dose_gy": RTOG_WBRT_GY + RTOG_BOOST_GY,
        "non_cns_dose_gy": "30-40 and above 40",
        "ratio_against_the_midpoint": ((lo + hi) / 2.0) / RTOG_LOCAL_CONTROL,
        "reading": (
            "The same histology outside the CNS is controlled in 75-90% of cases at a LOWER dose. "
            "Holding histology fixed and changing only the compartment costs most of the control, "
            "which is what makes this an L6 finding rather than a lymphoma-radiosensitivity one."
        ),
    }


def there_is_no_classic_dose_response() -> str:
    """The source's structural objection to using a dose-response model at all."""
    return (
        f"PMID 10563430: 'neither systemic lymphoma nor PCNSL have a classic radiotherapy dose "
        f"response'; what the literature shows instead is a threshold between "
        f"{PCNSL_THRESHOLD_DOSE_RANGE_GY[0]:.0f} and over "
        f"{PCNSL_THRESHOLD_DOSE_RANGE_GY[1]:.0f} Gy with a median of "
        f"{PCNSL_THRESHOLD_DOSE_MEDIAN_GY:.0f} Gy. A threshold is not a gradient, so the "
        "linear-quadratic form is refused for this disease on its own terms, independently of any "
        "alpha. This is why no sweep over alpha appears in this module as a closure test."
    )


def sweep_alpha_against_the_measured_control() -> RobustnessResult:
    """Magnitude probe: the alpha range over which the LQ model overpredicts control.

    Not a closure test. It prices the model's error, and the route is refused on the measured
    outcome rather than decided by this sweep.
    """

    def closes(alpha: float) -> bool:
        # "Closes" here means the model does NOT overpredict, i.e. predicts sub-eradication.
        return not rtog_course(alpha).eradicates_the_compartment

    return sweep(
        "effective radiosensitivity at which the LQ model stops overpredicting control",
        0.05,
        0.60,
        closes,
        contingent_on=(
            f"a compartment burden of {CNS_BURDEN_CELLS:.0e} cells, this program's own partition",
            "an alpha inverted from a single 6 Gy fraction, carried into a 30-fraction course",
            f"an alpha/beta of {ALPHA_BETA_GY:.0f} Gy and {RTOG_FRACTION_GY:.0f} Gy fractions",
        ),
    )


def what_the_refusal_moves() -> dict[str, str]:
    """One-line summary of each change this refusal forces."""
    return {
        "refused": (
            "CNS-directed radiotherapy as L6's closing arm, on measured outcome: 39% local "
            "control at 60 Gy with 79% of recurrences in-field, against 75-90% for the same "
            "histology outside the CNS at a lower dose"
        ),
        "falsified": (
            "the linear-quadratic model in this compartment, using this repository's own inverted "
            "alpha range, which predicts eradication at every value in it"
        ),
        "relocated": (
            "the failure mechanism: not delivery, penetration, target or cycle-gating, but a "
            "resistant subpopulation inside a fully dosed volume -- L7 surfacing inside L6, a "
            "coupling the ten-cell conjunction cannot express"
        ),
        "explained": (
            f"{CANINE_RT_EARLY_DEATHS[0]} of {CANINE_RT_EARLY_DEATHS[1]} irradiated canine cases "
            "euthanised within ten days, which report 112 recorded without an account of it"
        ),
        "corroborated": (
            "report 117's systemic thiotepa arm, by a randomised trial in the right compartment "
            f"(complete remission {MATRIX_CR_WITHOUT_THIOTEPA:.0%} to "
            f"{MATRIX_CR_WITH_THIOTEPA:.0%}, hazard ratio {MATRIX_HAZARD_RATIO:.2f}, "
            f"n={MATRIX_COHORT_N})"
        ),
        "unchanged": "the verdict. L6 stays PARTIAL and the lymphoma program stays NOT DURABLE.",
    }


def radiotherapy_refusal_claim() -> Claim:
    """The graded claim this module supports. CONTRADICTED is the point, not a defect."""
    return Claim(
        name="CNS-directed radiotherapy refused as L6's closing arm (lymphoma)",
        statement=(
            "CNS-directed radiotherapy cannot close lymphoma's L6 sanctuary route on its own "
            f"evidence. At 40 Gy plus a 20 Gy boost the RTOG measured local control of "
            f"{RTOG_LOCAL_CONTROL:.0%} with {RTOG_IN_FIELD_RECURRENCE_SHARE:.0%} of recurrences "
            f"inside the 60 Gy region, against {NON_CNS_DLCL_LOCAL_CONTROL[0]:.0%}-"
            f"{NON_CNS_DLCL_LOCAL_CONTROL[1]:.0%} for the same histology outside the CNS at a "
            "lower dose, and the source states the disease has no classic dose response but a "
            "threshold. The linear-quadratic model is falsified in this compartment by this "
            "repository's own inverted alpha range, every value of which predicts eradication of "
            "the 7-log compartment burden at 60 Gy. Because the recurrences are in-field, the "
            "failure is not delivery, penetration, target or cycle-gating, which locates it in a "
            "resistant subpopulation inside the treated volume: L7 surfacing inside L6."
        ),
        provenance=Provenance(
            grade=Grade.CONTRADICTED,
            source=(
                "PMID:10563430 for the RTOG outcome and the threshold; PMID:27132696 for the "
                "systemic thiotepa randomisation; PMID:17947720 for consolidative reduced-dose WBRT"
            ),
            note=(
                "The RTOG figures are quoted through a review rather than read from the primary "
                "trial report. Local control is a population statistic over an unmeasured burden "
                "distribution, so what is falsified is the model's prediction of near-universal "
                "control, not any dog's compartment. The 1e7 compartment burden is this "
                "program's own partition and is measured in no dog. No canine CNS-lymphoma "
                "radiotherapy series exists, so nothing on the canine side checks this transfer."
            ),
            transfer_direction=(
                "SPECIES transfer, human to canine, of a NEGATIVE result: a modality that fails "
                "in-field in the human compartment at 60 Gy is not promoted to a closing arm in "
                "the canine one. A negative transfer carries the weaker burden of the two, which "
                "is why it is admitted here while the positive direction was refused."
            ),
            scope="population",
            stipulated_inputs=(
                (
                    f"the compartment burden of {CNS_BURDEN_CELLS:.0e} cells, carried from "
                    "program_simulation's partition and measured in no dog"
                ),
                (
                    f"an alpha/beta of {ALPHA_BETA_GY:.0f} Gy and {RTOG_FRACTION_GY:.0f} Gy "
                    "fractions, neither measured for canine lymphoma"
                ),
            ),
        ),
        load_bearing=False,
        tags=("L6", "L7", "lymphoma", "sanctuary", "radiotherapy", "negative-result"),
    )


def the_bar_is_unchanged_by_this_report() -> float:
    """The growth bar, imported and untouched; recorded so the module states its own scope."""
    return LYMPHOMA_BAR_PER_DAY


__all__ = [
    "CANINE_RT_EARLY_DEATHS",
    "MATRIX_COHORT_N",
    "MATRIX_CR_WITHOUT_THIOTEPA",
    "MATRIX_CR_WITH_RITUXIMAB",
    "MATRIX_CR_WITH_THIOTEPA",
    "MATRIX_HAZARD_RATIO",
    "MATRIX_THIOTEPA_DOSE_MG_PER_M2",
    "NON_CNS_DLCL_LOCAL_CONTROL",
    "PCNSL_THRESHOLD_DOSE_MEDIAN_GY",
    "PCNSL_THRESHOLD_DOSE_RANGE_GY",
    "RADIOTHERAPY_IS_NOT_REFUSED_AS_A_MODALITY",
    "REDUCED_WBRT_GY",
    "REDUCED_WBRT_TWO_YEAR_OS",
    "REDUCED_WBRT_TWO_YEAR_PFS",
    "RTOG_BOOST_GY",
    "RTOG_FRACTION_GY",
    "RTOG_IN_FIELD_RECURRENCE_SHARE",
    "RTOG_LOCAL_CONTROL",
    "RTOG_MEDIAN_SURVIVAL_MONTHS",
    "RTOG_WBRT_GY",
    "THE_FAILURE_IS_IN_FIELD_SO_IT_IS_NOT_DELIVERY",
    "THE_HUMAN_DATA_EXPLAINS_THE_CANINE_DEATHS",
    "THE_LINEAR_QUADRATIC_MODEL_IS_FALSIFIED_HERE",
    "THE_REPOSITORY_PRICED_THE_WRONG_RADIOTHERAPY",
    "THE_SAME_SEARCH_CORROBORATED_REPORT_117S_ARM",
    "THIS_IS_L7_SURFACING_INSIDE_L6",
    "FractionatedCourse",
    "alpha_that_exactly_eradicates",
    "compartment_burden_logs",
    "inverted_alpha_range_per_gy",
    "radiotherapy_refusal_claim",
    "rtog_course",
    "sweep_alpha_against_the_measured_control",
    "the_bar_is_unchanged_by_this_report",
    "the_failure_is_not_delivery",
    "the_model_predicts_eradication_across_the_inverted_range",
    "the_same_histology_outside_the_cns",
    "there_is_no_classic_dose_response",
    "what_the_refusal_moves",
]
