"""Net survival: is the dog more likely to be alive UNDER the programme than without it?

THE CASE UNDER ANALYSIS is canine oral and mucosal melanoma (CLAUDE.md rule 10). Every figure here
is sourced for this disease, or carried as a labelled transfer with its direction stated.

WHY THIS MODULE EXISTS, in the user's own words: "isn't the whole point about finding a treatment to
keep the patient from mortality", and "I thought I set a constraint that the treatment can't kill the
patient, also that 20% chance is a generalization right? Shouldn't our constraint catch it". A cap in
one module and the quantity it caps in another, with no call between them, is not a constraint. So
treatment mortality is a term in the SAME calculation as the tumour, and a programme fails when it
kills more dogs than it saves.

FOUR THINGS THIS MODULE REFUSES TO DO, each because a line in this project did it and was corrected.

1. ONE COHORT AVERAGE IN EVERY DRAW. A single population mortality figure is the flat-prior error
   wearing a citation. Risks here are PER EPISODE with their own denominators, and they condition on
   what the programme actually does: how many anaesthetics, which operation, which bone-cutting
   instrument, and whether radiation precedes surgery or follows it.

2. SCORING AT ONE ENDPOINT. The spleen line's programme was scored only at 540 days, where it was
   hugely ahead, and turned out to be BEHIND standard care for the first three months because it pays
   two operations up front. This programme has the same shape: an operation, up to six anaesthetised
   radiation fractions, and a vaccine course of about twenty-five more. So every arm is evaluated at
   30, 60, 90, 180, 365 and 730 days, and the gate reads all of them.

3. SCORING AT ONE MIXTURE. A verdict averaged over starting states hides a failing state inside a
   passing average. Arms are reported BY STAGE and by whether the jaw bone is involved.

4. A WEAK COMPARATOR. The histiocyte line measured the band a weak comparator waves through: 4%
   disease control beat palliative care there while 72% was needed to beat standard care. Here the
   gap is wider still -- a dog with this tumour and no local treatment has a median survival of 93
   days (Teng 2026, PMID 41672547) against 594 days after curative-intent excision (Giacobino 2021,
   PMID 33751759), so a programme scored against no treatment would pass on a sixth of the benefit.
   STANDARD OF CARE IS THE GATE. The untreated arm is reported beside it as the floor, never as the
   test.

WHAT THE CONTROL SHARE IS NOT. The Monte Carlo share is epistemic: it says how much of OUR parameter
uncertainty the conclusion survives. A survival curve needs an aleatory probability: how often a DOG
is alive. The two are not interchangeable and this module keeps them apart by name.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

import numpy as np

from . import oral_evidence as ev
from . import oral_sites as sites
from .oral_evidence import Direction, EventKind, Grade, Transfer

EVALUATED_AT_DAYS: tuple[int, ...] = (30, 60, 90, 180, 365, 730)
"""The whole curve, not one endpoint. 730 is there because the user's question is ten-year
durability and two years disease-free is the inference he asked about; 30 is there because
treatment mortality is front-loaded and that is where a programme loses dogs it never gets back."""


class NetSurvivalError(ValueError):
    """Raised when an arm, an episode or a programme is not admissible."""


# ---------------------------------------------------------------------------
# Stage, because every number here moves with it.
# ---------------------------------------------------------------------------

class Stage(str, Enum):
    I = "I: under 2 cm, no node, no distant disease"
    II = "II: 2 to 4 cm, no node, no distant disease"
    III = "III: over 4 cm or any node involvement"
    IV = "IV: distant metastasis"


STAGE_TIME_RATIO: dict[Stage, ev.Input] = {}
"""Measured within ONE stage-stratified cohort, so the ratios are internally comparable."""

_STAGE_RATIO_SOURCE = "41672547"
_STAGE_RATIO_NOTE = (
    "Teng 2026 (PMID 41672547), 123 dogs at a Japanese referral hospital, log-logistic parametric "
    "survival model. Time ratios AGAINST STAGE I: stage III 0.60 (95% CI 0.33-1.07, p = 0.084) and "
    "stage IV 0.42 (95% CI 0.22-0.77, p = 0.006). Stage II is not published separately in that model "
    "and is interpolated geometrically between I and III, which is stated on its row rather than "
    "hidden. This is the SAME cohort the growth module scales its per-stage bar with, on purpose: "
    "two modules disagreeing about what a stage does to time would be a divergence with a margin "
    "attached. Found in the Japanese-language search by journal name (J Vet Med Sci).")

STAGE_TIME_RATIO[Stage.I] = ev.Input(
    name="stage_i_time_ratio", what="time ratio for stage I, the reference stage (dimensionless)",
    dist=ev.point(1.0), grade=Grade.MEASURED, sources=(_STAGE_RATIO_SOURCE,),
    subject=("this-disease",), population="123 dogs with melanoma, 1 Japanese referral hospital",
    note="The reference, by construction. " + _STAGE_RATIO_NOTE)

STAGE_TIME_RATIO[Stage.III] = ev.Input(
    name="stage_iii_time_ratio", what="time ratio for stage III against stage I (dimensionless)",
    dist=ev.lognormal_from_interval(0.33, 1.07), grade=Grade.MEASURED,
    sources=(_STAGE_RATIO_SOURCE,), subject=("this-disease",),
    population="123 dogs with melanoma, 1 Japanese referral hospital",
    note="Carried with its published confidence interval, which CROSSES ONE. A ratio whose interval "
         "includes no effect is reported as published rather than narrowed. " + _STAGE_RATIO_NOTE)

STAGE_TIME_RATIO[Stage.IV] = ev.Input(
    name="stage_iv_time_ratio", what="time ratio for stage IV against stage I (dimensionless)",
    dist=ev.lognormal_from_interval(0.22, 0.77), grade=Grade.MEASURED,
    sources=(_STAGE_RATIO_SOURCE,), subject=("this-disease",),
    population="123 dogs with melanoma, 1 Japanese referral hospital", note=_STAGE_RATIO_NOTE)

STAGE_TIME_RATIO[Stage.II] = ev.Input(
    name="stage_ii_time_ratio", what="time ratio for stage II against stage I (dimensionless)",
    dist=None, grade=Grade.DERIVED, sources=(_STAGE_RATIO_SOURCE,),
    derivation="geometric mean of the stage I and stage III ratios, sqrt(1.0 * 0.60) = 0.775, "
               "because the published model reports no stage II coefficient. A geometric mean is the "
               "right interpolation for a RATIO: it is the arithmetic mean on the log scale the "
               "model was fitted on. Independently checked against a second cohort that does "
               "stratify: Tellado 2020 (PMID 32187017) reports median survival after "
               "electrochemotherapy of 16.5, 9.0, 7.5 and 4.5 months for stages I to IV, so its "
               "stage II ratio is 9.0/16.5 = 0.545 and its stage III ratio 7.5/16.5 = 0.455. "
               "Those dogs were NOT candidates for first-line therapy, so the cohort is sicker "
               "within every stage and its ratios are steeper; it bounds the interpolation rather "
               "than replacing it.",
    note="Interpolated, and said so on the row. " + _STAGE_RATIO_NOTE)


# ---------------------------------------------------------------------------
# The tumour's own curve, per arm.
# ---------------------------------------------------------------------------

def weibull_shape_from_two_points(median_days: float, survival_at: float,
                                  at_day: float) -> float:
    """Shape k of S(t) = exp(-(t/L)^k) passing through a median AND a later survival fraction.

    Two published points pin a two-parameter curve. One point does not, and assuming the
    memoryless case (k = 1) where a second point exists throws away a measurement.
    """
    if not 0.0 < survival_at < 0.5:
        raise NetSurvivalError(
            f"a survival fraction of {survival_at} at day {at_day} is not after the median; "
            f"two points only pin a shape when the second lies beyond the first")
    if at_day <= median_days:
        raise NetSurvivalError("the second point must lie after the median")
    return float(np.log(-np.log(survival_at) / np.log(2.0)) / np.log(at_day / median_days))


def weibull_scale_from_median(median_days: float, shape: float) -> float:
    return float(median_days / np.log(2.0) ** (1.0 / shape))


def survival(t_days: np.ndarray | float, median_days: np.ndarray | float,
             shape: np.ndarray | float) -> np.ndarray | float:
    """S(t) for a Weibull pinned at its median. Vectorised over draws."""
    scale = np.asarray(median_days) / np.log(2.0) ** (1.0 / np.asarray(shape))
    return np.exp(-(np.asarray(t_days) / scale) ** np.asarray(shape))


# The one two-point anchor this disease has for surgery alone.
MEASURED_SHAPE = weibull_shape_from_two_points(median_days=301.0, survival_at=0.21, at_day=365.0)
"""Kosovsky 1991 (PMID 1369522): 37 dogs with oral melanoma after partial mandibulectomy, median
survival 9.9 months (301 days) and a 21% one-year survival rate. Those two numbers together say the
hazard RISES steeply -- an exponential with the same median would leave 43% alive at a year, twice
what was counted. Mechanistically that is what this tumour does: it is excised, it regrows locally
and seeds, and the dogs die within a few months of each other rather than at a constant rate.

DIRECTION, and it runs AGAINST the programme: a rising hazard makes every comparator's early curve
flatter, so standard care looks better over the first months, which is exactly the window a
front-loaded programme has to survive. It is not adopted silently for that reason; `SHAPE_SWEEP`
reports the verdict at the memoryless end too."""

SHAPE_SWEEP: tuple[float, float] = (1.0, MEASURED_SHAPE)
"""NAMED, NOT UNIFIED. One cohort in this disease supports a steep shape; every other cohort
publishes a median alone and supports nothing beyond it. Picking one is a modelling decision with a
margin attached, so both ends are reported and the gate must hold at both."""


@dataclass(frozen=True)
class Arm:
    """One treatment arm with its own published survival curve."""
    key: str
    description: str
    median_days: ev.Input
    sources: tuple[str, ...]
    readout: str
    episodes: tuple[str, ...] = ()
    one_year_survival: float | None = None
    note: str = ""

    def __post_init__(self):
        if not self.sources:
            raise NetSurvivalError(f"{self.key}: an arm with no source is not an arm")
        if not self.readout:
            raise NetSurvivalError(f"{self.key}: say what the published number counted")

    def curve(self, t_days, shape, n: int = 1, seed: int = 0):
        med = self.median_days.draw(n, seed=seed) if n > 1 else self.median_days.central
        return survival(t_days, med, shape)


_NO_TREATMENT = Arm(
    key="no_local_treatment",
    description="the tumour, diagnosed and not resected",
    median_days=ev.Input(
        name="no_treatment_median_days", what="median survival with no surgery (days)",
        dist=ev.point(93.0), grade=Grade.MEASURED, sources=("41672547",),
        subject=("this-disease",),
        population="dogs with melanoma at a Japanese referral hospital that did not undergo "
                   "surgical tumour removal",
        note="Teng 2026 (PMID 41672547): median survival 93 days without surgery against 294 days "
             "with it, p < 0.001, in the same 123-dog cohort. A within-cohort contrast, which is "
             "why it is usable as a floor: the same hospital, the same years, the same staging."),
    sources=("41672547",),
    readout="overall survival",
    note="THE FLOOR, NOT THE GATE. Reported beside standard care so the size of what standard care "
         "already achieves is visible, and so that a programme cannot be credited for clearing a bar "
         "that surgery alone clears.")

_SURGERY_ALONE = Arm(
    key="surgery_alone",
    description="partial mandibulectomy or maxillectomy, nothing adjuvant",
    median_days=ev.Input(
        name="surgery_alone_median_days", what="median survival after excision alone (days)",
        dist=ev.lognormal_from_interval(260.0, 345.0), grade=Grade.MEASURED,
        sources=("1369522", "41672547"), subject=("this-disease",),
        population="37 dogs with oral melanoma after partial mandibulectomy (Kosovsky), and the "
                   "surgical arm of 123 dogs with melanoma (Teng)",
        note="TWO INDEPENDENT COHORTS FORTY YEARS APART AGREE: 9.9 months (301 days) in Kosovsky "
             "1991 (PMID 1369522) and 294 days in Teng 2026 (PMID 41672547). The interval here is "
             "the span of the two point estimates, not a published confidence interval, and says "
             "so. That agreement is the reason this arm, rather than a single series, carries the "
             "shape fit."),
    sources=("1369522", "41672547", "462717"),
    readout="overall survival",
    one_year_survival=0.21,
    episodes=("anaesthetic", "oral_resection"),
    note="Bostock 1979 (PMID 462717) supplies what the medians do not: 38 of 42 dogs (90%) with a "
         "histologically malignant oral or lip melanoma DIED OF THE TUMOUR after excision. So "
         "excision alone does not change what kills the dog, it changes when. That is why this arm "
         "is not the gate either.")

_STANDARD_OF_CARE = Arm(
    key="standard_of_care",
    description="curative-intent en bloc excision, with radiotherapy where margins are incomplete",
    median_days=ev.Input(
        name="standard_of_care_median_days",
        what="median survival under curative-intent excision (days)",
        dist=ev.lognormal_from_interval(458.0, 594.0), grade=Grade.MEASURED,
        sources=("33751759",), subject=("this-disease",),
        population="155 dogs with oral malignant melanoma at one institution, 24 stage I, 54 stage "
                   "II, 66 stage III, 11 stage IV; 594 days in the curative-intent group and 458 "
                   "days in the marginally excised group",
        note="Giacobino 2021 (PMID 33751759). The interval spans the two surgical groups of the one "
             "cohort rather than a published confidence interval, and says so. THE STRONGER FIGURE "
             "IS USED AS THE GATE deliberately: the difference between the groups did not reach "
             "significance for survival (p = .57) though it did for disease-free interval (232 vs "
             "183 days, p = .008), so taking the weaker group as standard care would credit the "
             "programme with a difference the cohort could not demonstrate."),
    sources=("33751759", "35338766", "26517618"),
    readout="overall survival, with a disease-free interval also published",
    episodes=("anaesthetic", "oral_resection", "radiation_course"),
    note="THE GATE. Includes the operation and a radiation course, so a programme built on the same "
         "operation is NOT charged for it twice: shared episodes are netted out of both sides, which "
         "is the spleen line's correction -- every arm including doing nothing involved the "
         "splenectomy there, and charging it to the programme alone was wrong.")

ARMS: dict[str, Arm] = {a.key: a for a in (_NO_TREATMENT, _SURGERY_ALONE, _STANDARD_OF_CARE)}
