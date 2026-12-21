"""The platform already owned a measured canine intraparenchymal arm, and had never asked it L6.

Reports 122-124 priced three delivery routes into the lymphoma L6 sanctuary and refused all
three: an opsonising antibody (122, measured sub-bar in compartment), antibody plus radiation
priming (123, 1.5-10.3x short on the measured medians), and intraventricular delivery (124,
0.066-1.14 mm of diffusion against a centimetre-scale intraparenchymal deposit). Report 124
closed by naming the two arm classes that evade its geometric refusal: a **trafficking**
effector, which `SanctuaryReach` grants ``phi = 1`` by construction because it homes rather
than diffuses, and a **replicating** agent, which amplifies at the invasion front instead of
decaying from it.

They are the same agent, it is canine, and this platform has carried it since report 029.

``canine_onc.escape.trafficking_checkpoint`` encodes dCelyvir -- canine mesenchymal stem cells
infected with the canine oncolytic adenovirus ICOCAV17, dosed weekly by systemic endovenous
infusion -- from PMID 36600663 (Cloquell et al., *J Immunother Cancer* 10(12), 2022). It is
(CORRECTED AT REPORT 242: this module attributed that paper to "Rodriguez et al." at two
sites. The record's first author is Cloquell. The quantities taken from it are unaffected;
the name was wrong, and a wrong first-author name is how a reader fails to find the paper.)
simultaneously a trafficking cellular effector and a replicating oncolytic agent, and it is the
only arm anywhere in this platform with **measured canine intraparenchymal delivery**. It was
used to grade CNS-tumour L9, and the L6 question -- which is the delivery question, and is
therefore the question this trial was designed to answer -- was never put to it.

This module puts it, reusing ``trafficking_checkpoint``'s constants rather than redefining
them. The answer is OPEN on four independent grounds, two of which also correct arithmetic
this platform had already published.

The measured reach, at last
---------------------------
Every previous L6 report inferred ``phi`` -- from antibody CSF:serum ratios (122), from a
diffusion length (124), from an efflux ratio (109). Here it is counted. ICOCAV17-positive
cells were detected inside gliomas at necropsy in **3 of 9 dogs assayed**, so the measured
canine intraparenchymal reach of a trafficking replicating agent is **0.3333**, not 1.

``SanctuaryReach`` would have granted this arm ``phi = 1`` by construction, because it
traffics. The trial measured 0.3333. Report 122 found the same type-level grant to be an
artefact in the other direction; this is the first canine number that bounds it.

Under report 120's conjunction rule -- eradication is a conjunction over sub-populations, so
the least accessible sub-population sets the requirement -- a reach of 0.3333 leaves two
thirds of the compartment unserved, and that alone refuses closure at any kill rate.

The dogs the agent reached are the dogs that did not respond
-----------------------------------------------------------
This is the finding that matters, and it was available in the paper's own tables.

* Virus detected inside the tumour: patients **1, 6, 10** (Figure 3D).
* Partial responders: patients **3, 9** (Table 1).

The sets are **disjoint**. Patient 1 had progressive disease, patient 6 stable disease, and
patient 10 died after four doses without a second MRI. Patient 3 -- a partial responder -- was
necropsied and assayed and was virus-negative; patient 9 was not necropsied. So of the two
dogs whose tumours shrank, the one that could be assayed had no detectable virus at the
target, and all three dogs with detectable virus at the target failed to respond.

``trafficking_checkpoint`` converts the 76% and 86% reductions of patients 3 and 9 into net
on-therapy rates of -0.0255 and -0.0351/day and grades CNS-tumour L9 PARTIAL "on the responder
subset (kill > growth measured directly in 2/7)". Those two rates come from the two dogs in
which the arm's mechanism was never demonstrated at the tumour. The rates are real; their
**attribution to the virus** is not established by this trial, and the trial's own delivery
assay points the other way. This module records that discrepancy; it does not silently
re-grade another disease's route.

The response percentages are areas, not burdens
-----------------------------------------------
RAVNO, like RANO, scores the contrast-enhancing lesion bidimensionally -- the paper reports
pre-treatment "mass areas" in mm^2 -- so a 76% reduction is a 76% reduction in *area*.
``net_on_therapy_rate`` applies it as a reduction in cell number. Under isotropic shrinkage a
surviving area fraction ``a`` is a surviving volume fraction ``a**1.5``, so the platform's
published rates understate the kill by a factor of 1.5 in the log.

Corrected, the two responders give **-0.0382 and -0.0527/day**. This makes the arm look
*better* than the platform had it, which is why it is recorded here rather than left alone.

What the corrected rates still cannot do
----------------------------------------
Clearing three logs within the 56-day response window needs 0.1234/day and five logs needs
0.2056/day (``trafficking_checkpoint.eradication_rate_required``). The corrected rates are
**2.34-5.39x short**, down from 3.51-8.07x, and would need 131-181 days of sustained response
to clear three logs against 56 days observed.

The kill-rate inversion cuts the other way, and is reported as such
-------------------------------------------------------------------
``net = g - k``, so ``k = g + |net|``. The glioma's growth rate ``g`` is not measured in this
cohort, so the implied kill rate is **bounded below, not above**: this trial cannot refuse the
arm on potency. The arm's implied kill clears the guarded lymphoma bar whenever canine
high-grade glioma grows faster than 0.046-0.061/day, i.e. doubles in under 11.4-15.0 days. A
transplantable canine glioma model doubles intracranially in 1-2 days (PMID 6410857), which is
far inside that range -- but that is a transplant's initial exponential phase, an upper bound,
and these were spontaneous tumours. The honest statement is that the growth rate is the
unmeasured quantity, that it is swept here over two decades, and that **no value of it rescues
the arm**, because the refusal does not rest on rate.

This was the working hypothesis of this report and it was refuted. The refusal that survives
is delivery, attribution, survival and baseline -- not potency.

The conventional baseline beats it
----------------------------------
AGENTS.md invariant 6: beat a baseline or drop it. The authors make the comparison themselves.
Radiotherapy for canine high-grade glioma gives median survival 255-282 days; dCelyvir gave
**90 days from treatment start**, 123 days from diagnosis. Lomustine gives 138 days from
diagnosis. Radiotherapy beats the arm by **2.83-3.13x** and lomustine beats it by 1.12x. The
arm's own advertised margin is against *palliative care* (35 days from diagnosis).

Report 118 refused radiotherapy as a lymphoma kill arm and report 123 refused it as a priming
partner. Neither refusal licenses ignoring it as the comparator in the disease where the only
measured canine intraparenchymal delivery result was obtained.

Survival is a finite median with no survivors
---------------------------------------------
Report 034's rule is load-bearing across this platform: a finite median refutes, and only
censored survival closes. Median survival was 90 days from treatment; four dogs died naturally
and six were euthanised for clinical deterioration; there were **zero complete responses**. No
dog was censored alive. On the platform's own standing rule this refuses closure before any
rate is computed.

The reported dose-survival correlation is immortal time
-------------------------------------------------------
The paper reports r = 0.8455 between number of dCelyvir doses and survival time, and treats it
as supporting efficacy. Dosing was weekly and continued until death or progression, so a dog
that lived longer necessarily received more doses. The correlation is induced by the design,
not by the drug, and is not used here as evidence of anything.

Limitations
-----------
* The disease is canine high-grade glioma, not lymphoma. The reach fraction transfers across
  disease within species; the kill rate does not transfer across cell lineage, because
  ICOCAV17's replication depends on the target cell's E2F/pRB state.
* Nine dogs assayed, three positive, two responders. ``trafficking_checkpoint``'s own guard
  applies unchanged: Monte Carlo resolves *parameter* uncertainty, never *sampling*
  uncertainty, and 3/9 is not a population estimate.
* All ten dogs received prednisone for 73% of treatment time, which is the agent this platform
  prices under L6 glucocorticoid access, and which confounds any immune-mediated component.
* The area-to-volume correction assumes isotropic shrinkage. It is a geometric assumption, not
  a measurement, and it is applied in the direction that favours the arm.
* The glioma growth rate is ASSUMED and swept; the verdict does not turn on it.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import (
    GUARDED_BAR_PER_DAY,
    LYMPHOMA_BAR_PER_DAY,
)
from canine_onc.escape.robustness import RobustnessResult, sweep
from canine_onc.escape.trafficking_checkpoint import (
    DCELYVIR_RESPONSES,
    TRIAL_DAYS,
    days_to_clear,
    eradication_rate_required,
    net_on_therapy_rate,
)

__all__ = [
    "A_MEASURED_PHI_AT_LAST",
    "COMPLETE_RESPONSES",
    "DOGS_ENROLLED",
    "DOGS_EVALUABLE_RAVNO",
    "DOSE_SURVIVAL_CORRELATION_R",
    "ERADICATION_LOG_TARGETS",
    "EUTHANASIAS",
    "GLIOMA_DOUBLING_TIME_SWEEP_DAYS",
    "LOMUSTINE_MST_FROM_DIAGNOSIS_DAYS",
    "MST_FROM_DIAGNOSIS_DAYS",
    "MST_FROM_ONSET_DAYS",
    "MST_FROM_TREATMENT_DAYS",
    "NATURAL_DEATHS",
    "PALLIATIVE_MST_FROM_DIAGNOSIS_DAYS",
    "PARTIAL_RESPONDER_PATIENTS",
    "PREDNISONE_FRACTION_OF_TREATMENT_TIME",
    "RADIOTHERAPY_MST_DAYS",
    "THE_BASELINE_IS_RADIOTHERAPY_AND_IT_WINS",
    "THE_DELIVERED_DOGS_ARE_THE_ONES_THAT_DID_NOT_RESPOND",
    "THE_DOSE_SURVIVAL_CORRELATION_IS_IMMORTAL_TIME",
    "THE_RATE_INVERSION_CUTS_THE_OTHER_WAY",
    "TRANSPLANT_MODEL_DOUBLING_DAYS",
    "TUMOURS_ASSAYED_FOR_VIRUS",
    "VIRUS_POSITIVE_PATIENTS",
    "VIRUS_POSITIVE_TUMOURS",
    "ReachFraction",
    "attribution_discrepancy",
    "baseline_comparison",
    "corrected_net_rates",
    "decide_viroimmunotherapy_arm",
    "delivery_response_overlap",
    "eradication_shortfall",
    "growth_required_to_clear_bar",
    "implied_kill_rate",
    "measured_intraparenchymal_reach",
    "survival_is_a_finite_median",
    "sweep_glioma_growth",
    "the_viroimmunotherapy_arm_does_not_close_l6",
    "viroimmunotherapy_claim",
    "volume_fraction_from_area_fraction",
]

_LN2 = math.log(2.0)

#: PMID 36600663: dogs enrolled for weekly systemic dCelyvir.
DOGS_ENROLLED: int = 10
#: PMID 36600663: dogs surviving to the 2-month MRI and scored by RAVNO criteria.
DOGS_EVALUABLE_RAVNO: int = 7
#: PMID 36600663: tumours assayed for ICOCAV17 at necropsy (abstract reports 3/9).
TUMOURS_ASSAYED_FOR_VIRUS: int = 9
#: PMID 36600663: tumours in which ICOCAV17-positive cells were detected.
VIRUS_POSITIVE_TUMOURS: int = 3
#: PMID 36600663, Figure 3D: the patients whose tumours contained detectable virus.
VIRUS_POSITIVE_PATIENTS: tuple[int, ...] = (1, 6, 10)
#: PMID 36600663, Table 1: the patients scored as partial responders by RAVNO.
PARTIAL_RESPONDER_PATIENTS: tuple[int, ...] = (3, 9)
#: PMID 36600663: complete responses observed.
COMPLETE_RESPONSES: int = 0
#: PMID 36600663: median survival time from the start of dCelyvir treatment, days.
MST_FROM_TREATMENT_DAYS: float = 90.0
#: PMID 36600663: median survival time from diagnosis, days.
MST_FROM_DIAGNOSIS_DAYS: float = 123.0
#: PMID 36600663: median survival time from clinical onset, days.
MST_FROM_ONSET_DAYS: float = 128.0
#: PMID 36600663: dogs that died naturally.
NATURAL_DEATHS: int = 4
#: PMID 36600663: dogs euthanised for clinical deterioration at the owner's request.
EUTHANASIAS: int = 6
#: PMID 36600663 discussion: median survival on radiotherapy for canine high-grade glioma, days.
RADIOTHERAPY_MST_DAYS: tuple[float, float] = (255.0, 282.0)
#: PMID 36600663 discussion: lomustine MST from diagnosis as reported there, days. The
#: discussion's own primary citation for this figure was not retrieved, so it is attributed
#: to PMID 36600663 only.
LOMUSTINE_MST_FROM_DIAGNOSIS_DAYS: float = 138.0
#: PMID 36600663 discussion: palliative-care MST from diagnosis, days.
PALLIATIVE_MST_FROM_DIAGNOSIS_DAYS: float = 35.0
#: PMID 36600663: fraction of treatment time over which the cohort received prednisone.
PREDNISONE_FRACTION_OF_TREATMENT_TIME: float = 0.73
#: PMID 36600663, Figure 2G: Pearson r between dCelyvir dose count and survival time.
DOSE_SURVIVAL_CORRELATION_R: float = 0.8455
#: PMID 6410857: initial intracranial doubling time of a transplantable canine glioma, days.
TRANSPLANT_MODEL_DOUBLING_DAYS: tuple[float, float] = (1.0, 2.0)
#: Admissible doubling times for a spontaneous canine high-grade glioma, days. ASSUMED and
#: swept over two decades: the fast end is the transplant model's initial phase (PMID 6410857)
#: and the slow end is a lesion that still presents and kills on the observed timescale.
GLIOMA_DOUBLING_TIME_SWEEP_DAYS: tuple[float, float] = (1.0, 120.0)
#: Log reductions the arm is priced against, matching trafficking_checkpoint's targets.
ERADICATION_LOG_TARGETS: tuple[float, float] = (3.0, 5.0)

A_MEASURED_PHI_AT_LAST = (
    "Every earlier L6 report inferred the reach: report 122 from antibody CSF:serum ratios, "
    "report 124 from a diffusion length, report 109 from an efflux ratio. PMID 36600663 "
    "counted it. ICOCAV17-positive cells inside gliomas in 3 of 9 dogs assayed is the first "
    "measured canine intraparenchymal reach in this platform, and it is 0.3333, not the 1 that "
    "SanctuaryReach grants a trafficking effector by construction."
)

THE_DELIVERED_DOGS_ARE_THE_ONES_THAT_DID_NOT_RESPOND = (
    "Virus was detected inside the tumours of patients 1, 6 and 10; the partial responders were "
    "patients 3 and 9. The sets are disjoint. Patient 1 had progressive disease, patient 6 "
    "stable disease, patient 10 no second MRI; patient 3 was assayed and was virus-negative and "
    "patient 9 was not necropsied. The two net rates that trafficking_checkpoint uses to grade "
    "CNS-tumour L9 PARTIAL therefore come from the two dogs in which the mechanism was never "
    "demonstrated at the target, while all three dogs in which it WAS demonstrated failed to "
    "respond. The rates are measured; their attribution to the virus is not."
)

THE_RATE_INVERSION_CUTS_THE_OTHER_WAY = (
    "net = g - k, so k = g + |net| and the implied kill rate is bounded BELOW by the measured "
    "shrinkage, not above. Because the glioma's growth rate is unmeasured in this cohort, this "
    "trial cannot refuse the arm on potency at all: the implied kill clears the guarded "
    "lymphoma bar for any doubling time under 11.4-15.0 days. That was this report's working "
    "hypothesis and the arithmetic refuted it. The refusal rests on delivery, attribution, "
    "survival and baseline instead."
)

THE_BASELINE_IS_RADIOTHERAPY_AND_IT_WINS = (
    "The authors make the comparison themselves: radiotherapy gives 255-282 days median "
    "survival in canine high-grade glioma against dCelyvir's 90 days from treatment, and "
    "lomustine gives 138 days from diagnosis against 123. The arm's advertised margin is "
    "against palliative care at 35 days. AGENTS.md invariant 6 is beat a baseline or drop it, "
    "and the baseline here is not palliative care."
)

THE_DOSE_SURVIVAL_CORRELATION_IS_IMMORTAL_TIME = (
    "Dosing was weekly and continued until death or progression, so a dog that lived longer "
    "necessarily received more doses. The r = 0.8455 between dose count and survival is "
    "induced by the design, and is not used here as evidence of effect."
)


@dataclass(frozen=True)
class ReachFraction:
    """A counted reach into a compartment, with its denominator kept."""

    positive: int
    assayed: int
    compartment: str
    assay: str

    def __post_init__(self) -> None:
        if self.assayed <= 0:
            raise ValueError("assayed must be positive")
        if not 0 <= self.positive <= self.assayed:
            raise ValueError("positive must lie between 0 and assayed")
        if not self.compartment.strip():
            raise ValueError("compartment must be named")
        if not self.assay.strip():
            raise ValueError("assay must be named")

    @property
    def phi(self) -> float:
        """The measured reach fraction."""
        return self.positive / self.assayed

    @property
    def unserved_fraction(self) -> float:
        """The fraction of the compartment the arm was not shown to reach."""
        return 1.0 - self.phi


def measured_intraparenchymal_reach() -> ReachFraction:
    """The first measured canine intraparenchymal reach in this platform (PMID 36600663)."""
    return ReachFraction(
        positive=VIRUS_POSITIVE_TUMOURS,
        assayed=TUMOURS_ASSAYED_FOR_VIRUS,
        compartment="intraparenchymal brain tumour tissue",
        assay="anti-Ad5 immunohistochemistry on necropsy tumour sections",
    )


def delivery_response_overlap() -> dict[str, object]:
    """Whether the dogs the agent reached are the dogs that responded. They are not."""
    reached = set(VIRUS_POSITIVE_PATIENTS)
    responded = set(PARTIAL_RESPONDER_PATIENTS)
    return {
        "virus_positive_patients": VIRUS_POSITIVE_PATIENTS,
        "partial_responder_patients": PARTIAL_RESPONDER_PATIENTS,
        "overlap": tuple(sorted(reached & responded)),
        "sets_are_disjoint": not (reached & responded),
        "reading": THE_DELIVERED_DOGS_ARE_THE_ONES_THAT_DID_NOT_RESPOND,
    }


def volume_fraction_from_area_fraction(area_fraction: float) -> float:
    """Surviving volume fraction implied by a surviving bidimensional area fraction.

    RAVNO and RANO score the product of perpendicular diameters, i.e. an area. Under isotropic
    shrinkage a surviving area fraction ``a`` corresponds to a surviving volume fraction
    ``a ** 1.5``. The exponent is a geometric assumption, not a measurement.
    """
    if not 0.0 < area_fraction <= 1.0:
        raise ValueError("area_fraction must lie in (0, 1]")
    return area_fraction**1.5


def corrected_net_rates() -> tuple[tuple[float, float], ...]:
    """Published and area-corrected net on-therapy rates for the two responders.

    Returns one ``(published, corrected)`` pair per responder, both per day and both negative.
    """
    pairs: list[tuple[float, float]] = []
    for pct in DCELYVIR_RESPONSES:
        published = net_on_therapy_rate(pct)
        surviving_volume = volume_fraction_from_area_fraction(1.0 - pct / 100.0)
        corrected = math.log(surviving_volume) / TRIAL_DAYS
        pairs.append((published, corrected))
    return tuple(pairs)


def eradication_shortfall() -> dict[str, object]:
    """How far the corrected rates remain from clearing a burden inside the response window."""
    corrected = tuple(c for _, c in corrected_net_rates())
    best, worst = min(corrected), max(corrected)
    rows: list[dict[str, float]] = []
    for logs in ERADICATION_LOG_TARGETS:
        required = eradication_rate_required(logs, TRIAL_DAYS)
        rows.append(
            {
                "log10_burden": logs,
                "required_per_day": required,
                "shortfall_fold_best": required / abs(best),
                "shortfall_fold_worst": required / abs(worst),
                "days_to_clear_best": days_to_clear(logs, best),
                "days_to_clear_worst": days_to_clear(logs, worst),
            }
        )
    return {
        "observed_window_days": TRIAL_DAYS,
        "corrected_net_rates_per_day": corrected,
        "rows": tuple(rows),
        "every_row_is_short": all(
            r["required_per_day"] > abs(best) for r in rows
        ),
    }


def implied_kill_rate(growth_per_day: float) -> tuple[float, ...]:
    """Kill rate each corrected responder rate implies at a given tumour growth rate.

    ``net = g - k`` so ``k = g + |net|``. The growth rate is not measured in this cohort, so
    this is a bound below, and the function is the honest way to say so.
    """
    if growth_per_day <= 0:
        raise ValueError("growth_per_day must be positive")
    return tuple(growth_per_day + abs(c) for _, c in corrected_net_rates())


def growth_required_to_clear_bar(bar_per_day: float = GUARDED_BAR_PER_DAY) -> dict[str, object]:
    """The growth rate at which each responder's implied kill would clear the bar."""
    if bar_per_day <= 0:
        raise ValueError("bar_per_day must be positive")
    rows: list[dict[str, float]] = []
    for pct, (_, corrected) in zip(DCELYVIR_RESPONSES, corrected_net_rates(), strict=True):
        required = bar_per_day - abs(corrected)
        rows.append(
            {
                "area_reduction_percent": pct,
                "corrected_net_per_day": corrected,
                "growth_required_per_day": required,
                "doubling_time_days": _LN2 / required if required > 0 else math.inf,
            }
        )
    return {
        "bar_per_day": bar_per_day,
        "rows": tuple(rows),
        "transplant_model_doubling_days": TRANSPLANT_MODEL_DOUBLING_DAYS,
        "reading": THE_RATE_INVERSION_CUTS_THE_OTHER_WAY,
    }


def sweep_glioma_growth(n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep the unmeasured glioma growth rate; the verdict does not turn on it.

    Closure here requires the conjunction the route actually demands: the implied kill must
    clear the guarded bar AND the arm must have reached the compartment. The measured reach is
    0.3333, so the reach term fails at every growth rate and the sweep is decisive.
    """
    lo_doubling, hi_doubling = GLIOMA_DOUBLING_TIME_SWEEP_DAYS
    reach = measured_intraparenchymal_reach()

    def closes(doubling_days: float) -> bool:
        growth = _LN2 / doubling_days
        kills = all(k >= GUARDED_BAR_PER_DAY for k in implied_kill_rate(growth))
        return kills and reach.phi >= 1.0

    return sweep(
        "spontaneous canine high-grade glioma doubling time (days)",
        lo_doubling,
        hi_doubling,
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the measured intraparenchymal reach of 3/9 (PMID 36600663), which fails the "
                "conjunction at every growth rate"
            ),
        ),
    )


def baseline_comparison() -> dict[str, object]:
    """Invariant 6: the conventional baseline for this disease, and whether the arm beats it."""
    rt_lo, rt_hi = RADIOTHERAPY_MST_DAYS
    return {
        "arm_mst_from_treatment_days": MST_FROM_TREATMENT_DAYS,
        "arm_mst_from_diagnosis_days": MST_FROM_DIAGNOSIS_DAYS,
        "radiotherapy_mst_days": RADIOTHERAPY_MST_DAYS,
        "radiotherapy_advantage_fold": (
            rt_lo / MST_FROM_TREATMENT_DAYS,
            rt_hi / MST_FROM_TREATMENT_DAYS,
        ),
        "lomustine_mst_from_diagnosis_days": LOMUSTINE_MST_FROM_DIAGNOSIS_DAYS,
        "lomustine_advantage_fold": (
            LOMUSTINE_MST_FROM_DIAGNOSIS_DAYS / MST_FROM_DIAGNOSIS_DAYS
        ),
        "palliative_mst_from_diagnosis_days": PALLIATIVE_MST_FROM_DIAGNOSIS_DAYS,
        "arm_beats_radiotherapy": MST_FROM_TREATMENT_DAYS >= rt_lo,
        "arm_beats_lomustine": MST_FROM_DIAGNOSIS_DAYS >= LOMUSTINE_MST_FROM_DIAGNOSIS_DAYS,
        "reading": THE_BASELINE_IS_RADIOTHERAPY_AND_IT_WINS,
    }


def survival_is_a_finite_median() -> dict[str, object]:
    """Report 034's rule applied: a finite median refutes, only censored survival closes."""
    return {
        "median_survival_from_treatment_days": MST_FROM_TREATMENT_DAYS,
        "complete_responses": COMPLETE_RESPONSES,
        "natural_deaths": NATURAL_DEATHS,
        "euthanasias": EUTHANASIAS,
        "censored_survivors": DOGS_ENROLLED - NATURAL_DEATHS - EUTHANASIAS,
        "median_is_finite": True,
        "refutes_under_report_034": True,
        "reading": (
            "Four dogs died naturally and six were euthanised for clinical deterioration, so "
            "every dog is an event and none is censored alive. There were no complete "
            "responses. Report 034's rule refuses closure here before any rate is computed."
        ),
    }


def attribution_discrepancy() -> dict[str, object]:
    """The discrepancy this report raises against the platform's own CNS-tumour L9 grading.

    Recorded, not acted on: another disease's route is not re-graded from here, and nothing in
    the lymphoma ledger depends on these rates (lymphoma L9 closes on caninized anti-CD20
    depletion, PMID 38662527).
    """
    return {
        "module": "canine_onc.escape.trafficking_checkpoint",
        "its_verdict": "PARTIAL for CNS-tumour L9 on the responder subset",
        "what_it_rests_on": (
            "net on-therapy rates of -0.0255 and -0.0351/day from patients 3 and 9"
        ),
        "the_discrepancy": THE_DELIVERED_DOGS_ARE_THE_ONES_THAT_DID_NOT_RESPOND,
        "second_discrepancy": (
            "net_on_therapy_rate applies a bidimensional RAVNO area reduction as a reduction in "
            "cell number, understating the kill by a factor of 1.5 in the log. Corrected rates "
            "are -0.0382 and -0.0527/day"
        ),
        "lymphoma_l9_is_unaffected": True,
        "lymphoma_l9_basis": "caninized anti-CD20 depletion, PMID 38662527, 42 dogs",
        "action_taken": (
            "recorded as a discrepancy for the owning module to resolve; no route promoted or "
            "demoted from this module"
        ),
    }


def decide_viroimmunotherapy_arm() -> dict[str, object]:
    """The decision: OPEN, on four independent grounds, none of which is absent data."""
    reach = measured_intraparenchymal_reach()
    shortfall = eradication_shortfall()
    worst = max(r["shortfall_fold_worst"] for r in shortfall["rows"])  # type: ignore[index,union-attr]
    best = min(r["shortfall_fold_best"] for r in shortfall["rows"])  # type: ignore[index,union-attr]
    return {
        "arm": "systemic cellular viroimmunotherapy (dCelyvir: canine MSC + ICOCAV17)",
        "arm_is_both_classes_report_124_named": True,
        "status": "OPEN",
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "growth_bar_per_day": LYMPHOMA_BAR_PER_DAY,
        "measured_reach_phi": reach.phi,
        "sanctuary_reach_would_have_granted": 1.0,
        "independent_grounds": (
            (
                f"delivery: the measured canine intraparenchymal reach is "
                f"{reach.positive}/{reach.assayed} = {reach.phi:.4f}, leaving "
                f"{reach.unserved_fraction:.4f} of the compartment unserved, which under report "
                "120's conjunction rule sets the requirement at any kill rate"
            ),
            (
                "attribution: the three dogs with virus at the target all failed to respond and "
                "the assayable responder was virus-negative, so the two net rates this platform "
                "prices are not attributable to the arm by this trial"
            ),
            (
                f"survival: median {MST_FROM_TREATMENT_DAYS:.0f} days from treatment, "
                f"{COMPLETE_RESPONSES} complete responses, zero censored survivors -- a finite "
                "median, which report 034's rule refutes"
            ),
            (
                f"baseline: radiotherapy gives {RADIOTHERAPY_MST_DAYS[0]:.0f}-"
                f"{RADIOTHERAPY_MST_DAYS[1]:.0f} days against the arm's "
                f"{MST_FROM_TREATMENT_DAYS:.0f}, so invariant 6 drops it"
            ),
        ),
        "rate_shortfall_fold": (best, worst),
        "rate_is_not_a_ground": THE_RATE_INVERSION_CUTS_THE_OTHER_WAY,
        "what_would_close_it": (
            "an arm whose delivery assay is positive in the dogs that respond, with censored "
            "survivors rather than a longer finite median, in a comparison against radiotherapy "
            "rather than palliative care. The trial design that produces it already exists -- "
            "this one -- with the necropsy assay read against response rather than reported "
            "separately"
        ),
        "and_what_would_not": (
            "more dCelyvir doses. The dose-survival correlation the paper reports is immortal "
            "time, and the three dogs that were reached are the three that did not respond, so "
            "scaling delivery scales the arm that was measured not to work"
        ),
        "confounder": (
            f"all ten dogs received prednisone for {PREDNISONE_FRACTION_OF_TREATMENT_TIME:.0%} "
            "of treatment time, which this platform prices under L6 glucocorticoid access"
        ),
    }


def viroimmunotherapy_claim() -> Claim:
    """The gradeable claim: a measured canine intraparenchymal reach of 0.3333, which is not 1."""
    reach = measured_intraparenchymal_reach()
    return Claim(
        name="measured_canine_intraparenchymal_reach_of_a_trafficking_replicating_agent_is_one_third",
        statement=(
            "dCelyvir -- canine MSCs carrying the oncolytic adenovirus ICOCAV17, dosed "
            "systemically -- is simultaneously the trafficking effector and the replicating "
            f"agent report 124 named as the two arm classes that evade its geometric refusal. "
            f"Its measured canine intraparenchymal reach is {reach.positive}/{reach.assayed} = "
            f"{reach.phi:.4f}, not the 1 that SanctuaryReach grants a trafficking effector by "
            "construction. The three dogs it reached all failed to respond, median survival was "
            f"{MST_FROM_TREATMENT_DAYS:.0f} days with {COMPLETE_RESPONSES} complete responses "
            "and no censored survivors, and radiotherapy beats it by 2.83-3.13x in the same "
            "disease. The arm does not close L6, and not for want of a measurement."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "PMID 36600663 (Cloquell et al., J Immunother Cancer 10(12), 2022: ten dogs, "
                "spontaneous high-grade rostrotentorial glioma, weekly systemic dCelyvir for 8 "
                "weeks; ICOCAV17 detected in 3/9 tumour tissues at necropsy; 2 partial "
                "responses at 76% and 86%; MST 90 days from treatment); PMID 6410857 "
                "(transplantable canine glioma intracranial doubling time)"
            ),
            note=(
                "the reach is measured in canine high-grade glioma, not lymphoma -- it "
                "transfers across disease within species, while the kill rate does not transfer "
                "across cell lineage because ICOCAV17 replication depends on the target cell's "
                "E2F/pRB state. 3/9 is a count, not a population estimate. The area-to-volume "
                "correction assumes isotropic shrinkage and is applied in the direction that "
                "favours the arm. The glioma growth rate is ASSUMED and swept over two decades; "
                "the verdict does not turn on it"
            ),
            scope="population",
        ),
        load_bearing=False,
        tags=("L6", "sanctuary", "trafficking", "oncolytic", "measured-reach", "negative-result"),
    )


def the_viroimmunotherapy_arm_does_not_close_l6() -> str:
    """One paragraph: what was tested, what was found, and which prior it refuted."""
    reach = measured_intraparenchymal_reach()
    return (
        "Report 124 named a trafficking effector and a replicating oncolytic agent as the two "
        "arm classes that evade its diffusion refusal. They are one agent, it is canine, and "
        "this platform has carried it since report 029 without ever asking it the L6 question. "
        f"Asked, it answers with the first measured canine intraparenchymal reach in the "
        f"platform: {reach.positive}/{reach.assayed} = {reach.phi:.4f}, against the 1 that "
        "SanctuaryReach grants a homing effector by construction. The refusal does not rest on "
        "potency -- the kill-rate inversion is bounded below, not above, and this report's "
        "working hypothesis that the effector was too weak was refuted. It rests on four "
        "independent measured facts: two thirds of the compartment was not reached, the three "
        "dogs that were reached are the three that did not respond, the median survival is "
        "finite with no censored survivors, and radiotherapy beats the arm by 2.83-3.13x in the "
        "same disease. L6 stays PARTIAL."
    )
