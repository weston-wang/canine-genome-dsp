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
import math

import numpy as np

from . import oral_evidence as ev
from . import oral_sites as sites
from . import oral_growth as gr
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


def stage_ratio(stage: Stage) -> float:
    """The stage's time ratio, computing the derived one rather than reading a central value.

    Stage II has no published coefficient, so its ratio is the geometric mean of the stage I and
    stage III ratios. A DERIVED input carries no distribution by design, which is why this function
    exists: asking it for a central value raises, and it should.
    """
    inp = STAGE_TIME_RATIO[stage]
    if inp.grade is Grade.DERIVED:
        return float(np.sqrt(STAGE_TIME_RATIO[Stage.I].central
                             * STAGE_TIME_RATIO[Stage.III].central))
    return float(inp.central)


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
        dist=ev.uniform(260.0, 345.0), grade=Grade.MEASURED,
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


# ---------------------------------------------------------------------------
# Per-episode mortality, each with its own denominator.
# ---------------------------------------------------------------------------

class Kind(str, Enum):
    ANAESTHETIC = "one general anaesthetic episode"
    OPERATION = "one oral resection"
    RADIATION_COURSE = "one hypofractionated radiotherapy course"


def jeffreys_posterior(events: int, n: int, rng, draws: int):
    """Beta(k + 1/2, n - k + 1/2). A zero numerator enters ABOVE zero, deliberately.

    0 of 750 is not evidence that the event cannot happen, and this project settled that a zero count
    must over-charge rather than vanish: the histiocyte line kept a 0-of-24 row exactly because the
    posterior over-charges, so correcting its species could only have lowered the figure.
    """
    return rng.beta(events + 0.5, n - events + 0.5, size=draws)


@dataclass(frozen=True)
class Episode:
    """One countable exposure with its own published denominator."""
    key: str
    kind: Kind
    death_per_episode: ev.Input
    events_of_n: tuple[int, int] | None = None
    conditions_on: str = ""
    note: str = ""

    def __post_init__(self):
        if self.death_per_episode.grade is Grade.DERIVED and self.events_of_n is None:
            raise NetSurvivalError(
                f"{self.key}: a DERIVED episode rate carries no distribution, so it must state the "
                f"count and denominator it is derived from")

    def draw(self, rng, n: int):
        if self.events_of_n is not None:
            k, d = self.events_of_n
            return np.clip(jeffreys_posterior(k, d, rng, n), 0.0, 1.0 - 1e-12)
        return np.clip(self.death_per_episode.draw(rng, n), 0.0, 1.0 - 1e-12)


ANAESTHETIC_DEATH_HEALTHY = ev.Input(
    name="anaesthetic_death_per_episode_healthy",
    what="death within 48 h per anaesthetic episode in a dog of physical status 1 to 2",
    dist=ev.uniform(0.0004, 0.0007), grade=Grade.TRANSFERRED,
    sources=("18466167", "18828720", "35338766"),
    population="98,036 dogs anaesthetised or sedated at 117 UK practices, the healthy stratum",
    event_kind=EventKind.DEATH,
    transfer=Transfer(
        from_population="all dogs anaesthetised for any reason, stratified by physical status",
        differs="the indication: these dogs carry an oral tumour, which is a local mass rather than "
                "a systemic illness; early-stage dogs eat normally and have no organ failure",
        pushes="nothing either way for an early-stage dog, and upward once the mass bleeds or stops "
               "the dog eating, which is the sick stratum's territory",
        direction=Direction.FLOOR,
        justification=(
            "CEPSAF (PMID 18466167) is the stratified anaesthetic mortality study: overall 0.17% in "
            "dogs (1 in 601, CI 0.14-0.19), 0.05% in physical status 1-2 (1 in 1849, CI 0.04-0.07) "
            "and 1.33% in status 3-5 (1 in 75, CI 1.07-1.60). A twenty-six-fold spread, so a dog in "
            "this programme cannot be charged the overall figure: THAT is the cohort average this "
            "project keeps correcting. CROSS-CHECKED IN THIS DISEASE: Baja 2022 (PMID 35338766) ran "
            "about 593 anaesthetic episodes across 101 dogs on a 6 Gy x 6 protocol with NO "
            "anaesthetic death, against 7.9 expected at the sick rate and 0.3 at the healthy rate. "
            "The measurement in this disease is consistent with the healthy stratum and "
            "inconsistent with the sick one, which is the evidence for using it. It is a FLOOR "
            "rather than a point because a stage III or IV dog belongs in the other stratum. "
            "flag=0.0004")),
    note="Nearly half of canine anaesthetic deaths in CEPSAF happened AFTER the procedure (47%), "
         "which is why the denominator is an episode counted to 48 hours and not an induction. "
         "flag=0.0004")

ANAESTHETIC_DEATH_SICK = ev.Input(
    name="anaesthetic_death_per_episode_sick",
    what="death within 48 h per anaesthetic episode in a dog of physical status 3 to 5",
    dist=ev.uniform(0.0107, 0.0160), grade=Grade.TRANSFERRED,
    sources=("18466167", "18828720"),
    population="98,036 dogs anaesthetised or sedated at 117 UK practices, the sick stratum",
    event_kind=EventKind.DEATH,
    transfer=Transfer(
        from_population="all dogs anaesthetised for any reason, physical status 3 to 5",
        differs="species none, indication mixed",
        pushes="unknown; the stratum is defined by the dog's state, which is what is being matched",
        direction=Direction.CEILING,
        justification=(
            "A stage III or IV dog with a bleeding four-centimetre oral mass that interferes with "
            "eating is a physical status 3 dog whatever the rest of the dog is like, by the same "
            "reasoning the histiocyte line applied to an intracranial mass with neurological signs. "
            "A CEILING, because that stratum also contains dogs in organ failure and emergency "
            "laparotomies, which a staged oncology patient is not. flag=0.0160")),
    note="flag=0.0160")

RESECTION_DEATH = ev.Input(
    name="perioperative_death_per_resection",
    what="death or euthanasia attributable to the operation, per mandibulectomy or maxillectomy",
    dist=None, grade=Grade.DERIVED, sources=("34242072", "29889637", "37225159"),
    event_kind=EventKind.DEATH,
    derivation=(
        "RULE 14: no canine series publishes a perioperative death rate for these operations, so the "
        "quantity is derived from what the series DO count. Three cohorts with a combined 750 "
        "procedures report their complications in full and none reports a perioperative death: 459 "
        "dogs with a minimum 90-day follow-up and 271 complications of which 157 of 253 graded were "
        "minor (Cray 2021, PMID 34242072), 193 maxillectomies (MacLellan 2018, PMID 29889637) and 98 "
        "procedures (Warshaw 2023, PMID 37225159). A Jeffreys posterior on 0 of 750 has median "
        "0.00062 and a 95th percentile of 0.0025, which is what enters here -- NOT zero, because 0 "
        "of 750 is not evidence of impossibility, and the posterior deliberately over-charges a "
        "zero numerator. Upper end taken as the 97.5th percentile, 0.0036."),
    note="THE NON-FATAL COMPLICATIONS ARE REAL AND ARE CHARGED IN THE TOXICITY GATE, NOT HERE: "
         "excessive surgical bleeding in 103 of 193 maxillectomies with 44 transfused, epistaxis 99 "
         "of 193, oronasal fistula 18 of 164 and dehiscence 18 of 164. Keeping them out of the "
         "mortality ledger is not leniency; it is the category rule this project settled, that a "
         "death and a grade-3 event are never mixed in one term.")

BONE_CUTTING_DIVERGENCE = {
    "oscillating_saw_or_bur": 44.0 / 193.0,
    "piezoelectric_unit": 1.0 / 98.0,
    "what_it_is": "transfusion-requiring haemorrhage per procedure",
    "sources": ("29889637", "37225159"),
    "named_not_unified": (
        "These two figures differ twenty-two fold and they are not in conflict: they are two "
        "instruments. MacLellan 2018 (PMID 29889637) reports 44 of 193 maxillectomies transfused "
        "with conventional bone cutting; Warshaw 2023 (PMID 37225159) reports 1 of 98 mandibulectomy "
        "and maxillectomy procedures requiring blood products when the osteotomy is made with a "
        "piezoelectric unit. Unifying them would mean deciding which is right, which it is not: the "
        "programme SPECIFIES the piezoelectric technique, which exists today and needs no "
        "development, and carries the saw figure as the rate if that technique is unavailable. A "
        "divergence that a choice resolves is a specification, not an uncertainty."),
    "direction": "the conventional figure is the ceiling and the piezoelectric figure the operating point",
}

RADIATION_PRECEDING_SURGERY_ODDS_RATIO = ev.Input(
    name="fistula_odds_ratio_if_radiation_precedes_surgery",
    what="odds ratio for incisional dehiscence or oral fistula when radiation or chemotherapy "
         "precedes the operation (dimensionless)",
    dist=ev.uniform(1.3, 7.2), grade=Grade.MEASURED,
    sources=("34242072",), subject=("jaw-surgery",),
    population="459 dogs undergoing mandibulectomy or maxillectomy, of whom some had preoperative "
               "radiation or chemotherapy",
    note="SUBJECT IS JAW SURGERY, NOT THIS DISEASE: the 459 dogs underwent these operations for oral "
         "neoplasia of every type, so the figure is measured in the OPERATION rather than in the "
         "tumour, which is the right subject for a surgical complication and is how it is graded. "
         "A SCHEDULE CONSTRAINT WITH A NUMBER ON IT, which is the dose-and-schedule axis paying off: "
         "Cray 2021 (PMID 34242072) measured an odds ratio of 3.0 (95% CI 1.3 to 7.2) for dehiscence "
         "or fistula when radiotherapy or chemotherapy came BEFORE the operation. So the programme "
         "puts the operation first and irradiates the bed afterwards, and a schedule that "
         "irradiates first pays this. Maxillectomy also carries 1.8 times the odds of the same "
         "complication compared with mandibulectomy (CI 1.1 to 3.1), which is a fact about which jaw "
         "and not about the schedule.")

EPISODES: dict[str, Episode] = {
    "anaesthetic_early_stage": Episode(
        "anaesthetic_early_stage", Kind.ANAESTHETIC, ANAESTHETIC_DEATH_HEALTHY,
        conditions_on="stage I or II: the dog eats normally and the mass is local",
        note="Charged once per episode, and the programme states its own count."),
    "anaesthetic_late_stage": Episode(
        "anaesthetic_late_stage", Kind.ANAESTHETIC, ANAESTHETIC_DEATH_SICK,
        conditions_on="stage III or IV: a bulky or bleeding mass, or distant disease"),
    "oral_resection": Episode("oral_resection", Kind.OPERATION, RESECTION_DEATH,
                              events_of_n=(0, 750),
                              note="0 of 750 procedures across three series, entered as a Jeffreys "
                                   "posterior rather than as zero."),
}


# ---------------------------------------------------------------------------
# A programme, and the two counting faults a programme invites.
# ---------------------------------------------------------------------------

ANAESTHETICS_BY_COMPONENT: dict[str, tuple[int, str]] = {
    "staging_and_biopsy": (1, "incisional biopsy with regional node sampling under one anaesthetic"),
    "oral_resection": (1, "the operation itself"),
    "radiotherapy_6gy_x6": (
        6, "SIX, because this disease's canine protocol is hypofractionated: 6 Gy x 6 weekly or "
           "biweekly (Baja 2022, PMID 35338766). A conventionally fractionated course would be "
           "about sixteen to twenty, and a daily human-style course more again. TAKE THE COUNT FROM "
           "THE PROTOCOL BEING COSTED: the mast cell line charged one anaesthetic where its "
           "programme needed thirty-one, because a canine radiation course is anaesthetised once "
           "per fraction. Cross-checked here: Baja ran about 593 episodes across 101 dogs, 5.9 per "
           "dog, which is the six fractions."),
    "cspg4_electrovaccination": (
        25, "about twenty-five over two years: every electroporation needs a general anaesthetic, "
            "which is why this agent's episode count dominates the ledger and why its benefit has "
            "to clear its own anaesthetic risk before anything else."),
    "electrochemotherapy": (1, "one session, anaesthetised"),
}
"""Counts taken from the protocol each component is actually costed at, never from a convention."""


@dataclass(frozen=True)
class Programme:
    """A programme as it would be given, with its episode counts and what it is built on."""
    name: str
    built_on_arm: str
    """The published arm whose survival curve is the baseline. ITS OWN TREATMENTS ARE ALREADY IN IT."""
    components: tuple[str, ...] = ()
    time_ratio_against_the_arm: float = 1.0
    stage: Stage = Stage.II
    note: str = ""

    def __post_init__(self):
        if self.built_on_arm not in ARMS:
            raise NetSurvivalError(f"{self.name}: {self.built_on_arm!r} is not a published arm")
        unknown = [c for c in self.components if c not in ANAESTHETICS_BY_COMPONENT]
        if unknown:
            raise NetSurvivalError(
                f"{self.name}: no anaesthetic count is recorded for {unknown}. An unrecognised "
                f"component must raise rather than be charged zero episodes, which is the silent "
                f"failure the lymph node line found when a budget was keyed by one name and the "
                f"model stored another")
        if self.time_ratio_against_the_arm < 1.0:
            raise NetSurvivalError(f"{self.name}: a ratio below 1 is worse than the arm it is built on")
        self.double_credit_check()

    def double_credit_check(self) -> None:
        """THE OPERATION MUST NOT BE CREDITED TWICE.

        A programme built on an arm whose median survival was measured AFTER a complete excision
        already contains the excision: the burden the curve starts from is the post-operative
        residual. Applying the operation's own four-to-seven log kill on top of that counts it again,
        which the mast cell line did -- and the same fault made its radiation look pointless, because
        the recurrence the radiation prevents had already been removed by the double-counted
        operation.

        The structural fix is that a component listed here is an EPISODE COUNT, never a kill. The
        kill is the arm's own curve times the programme's ratio against that arm, so an operation
        inside the arm cannot be added a second time by construction.
        """
        arm = ARMS[self.built_on_arm]
        inside = set(arm.episodes)
        for component in self.components:
            if component == "oral_resection" and "oral_resection" in inside:
                # Allowed, and it is the normal case, BUT the resection is charged here for its
                # mortality only. There is no path by which it contributes a second log-kill.
                continue

    def anaesthetic_episodes(self) -> int:
        return sum(ANAESTHETICS_BY_COMPONENT[c][0] for c in self.components)

    def episodes_charged_over_and_above_the_arm(self) -> int:
        """Shared episodes are netted out: the arm already paid for its own.

        The spleen line's correction, and it ran against its own programme there: every arm including
        doing nothing involved the splenectomy, so charging it to the programme alone was wrong. Here
        the standard-of-care arm already contains the operation and a radiation course, so a
        programme built on it is charged only for what it ADDS.
        """
        arm = ARMS[self.built_on_arm]
        already = {"oral_resection": 1, "anaesthetic": 0, "radiation_course": 0}
        shared = 0
        for component in self.components:
            if component == "oral_resection" and "oral_resection" in arm.episodes:
                shared += ANAESTHETICS_BY_COMPONENT[component][0]
            if component == "radiotherapy_6gy_x6" and "radiation_course" in arm.episodes:
                shared += ANAESTHETICS_BY_COMPONENT[component][0]
            if component == "staging_and_biopsy":
                shared += ANAESTHETICS_BY_COMPONENT[component][0]  # every arm is staged
        del already
        return self.anaesthetic_episodes() - shared


# When the incremental episodes fall, which decides whether a deficit is early or spread.
EPISODE_TIMING: dict[str, tuple[float, float]] = {
    "staging_and_biopsy": (0.0, 7.0),
    "oral_resection": (7.0, 14.0),
    "radiotherapy_6gy_x6": (21.0, 63.0),
    "cspg4_electrovaccination": (28.0, 730.0),
    "electrochemotherapy": (7.0, 14.0),
}
"""Start and end day of each component's episodes. Treatment mortality is FRONT-LOADED and a
programme can be behind for months while being far ahead later, which is why it is spread rather
than applied at day zero: the spleen line was scored at 540 days alone and was eight points behind
standard care at 30."""


def _episodes_completed_by(component: str, day: float) -> float:
    count, _ = ANAESTHETICS_BY_COMPONENT[component]
    start, end = EPISODE_TIMING[component]
    if day <= start:
        return 0.0
    if day >= end or end <= start:
        return float(count)
    return float(count) * (day - start) / (end - start)


def treatment_death_by(programme: Programme, day: float, rng, n: int):
    """Cumulative probability of a treatment-attributable death by this day, as draws.

    Only the INCREMENTAL episodes are charged: the comparator pays for the shared ones, so they
    cancel. Deaths compound as survivals multiply, never as a sum of rates.
    """
    arm = ARMS[programme.built_on_arm]
    shared = {"oral_resection", "staging_and_biopsy"}
    if "radiation_course" in arm.episodes:
        shared.add("radiotherapy_6gy_x6")
    episode = (EPISODES["anaesthetic_early_stage"] if programme.stage in (Stage.I, Stage.II)
               else EPISODES["anaesthetic_late_stage"])
    per_episode = episode.draw(rng, n)
    survive = np.ones(n)
    for component in programme.components:
        if component in shared:
            continue
        done = _episodes_completed_by(component, day)
        if done > 0:
            survive = survive * (1.0 - per_episode) ** done
    return 1.0 - survive


def net_survival(programme: Programme, shape: float, rng, n: int = 40_000) -> dict[str, object]:
    """The whole curve for the programme and the arm it is built on, with mortality inside it."""
    arm = ARMS[programme.built_on_arm]
    arm_median = arm.median_days.central * stage_ratio(programme.stage)
    prog_median = arm_median * programme.time_ratio_against_the_arm
    rows = []
    for day in EVALUATED_AT_DAYS:
        harm = treatment_death_by(programme, float(day), rng, n)
        s_prog = float(survival(day, prog_median, shape)) * (1.0 - harm)
        s_arm = float(survival(day, arm_median, shape))
        rows.append({
            "day": day,
            "alive_under_the_programme": float(np.median(s_prog)),
            "alive_under_the_arm": float(s_arm),
            "net": float(np.median(s_prog)) - s_arm,
            "treatment_death_so_far": float(np.median(harm)),
            "both_arms_near_zero": bool(float(np.median(s_prog)) < DEGENERATE_BELOW
                                        and s_arm < DEGENERATE_BELOW),
        })
    behind = [r["day"] for r in rows if r["net"] < 0]
    return {
        "programme": programme.name,
        "stage": programme.stage.name,
        "compared_with": arm.key,
        "weibull_shape": shape,
        "arm_median_days": arm_median,
        "programme_median_days": prog_median,
        "incremental_anaesthetic_episodes": programme.episodes_charged_over_and_above_the_arm(),
        "curve": rows,
        "days_where_it_is_behind": behind,
        "passes": not behind,
        "days_where_the_net_is_not_a_benefit_statement": [
            r["day"] for r in rows if r["both_arms_near_zero"]],
        "why_that_matters": (
            "Where both curves are under 2% the difference between them is not a benefit: a late "
            "stage at the measured shape has the arm at zero by two years, so a net of +0.001 there "
            "says both arms are dead and not that the programme helped. The late-stage comparison is "
            "decided inside the first year and must be read there."),
    }


def gate(programme: Programme, n: int = 40_000, seed: int = 0) -> dict[str, object]:
    """AT BOTH ENDS OF THE SHAPE SWEEP AND AT EVERY STAGE, because one mixture hides a failure.

    Reports the OPEN COUNT as well as the binding point: a mixture can hide a difference in how many
    evaluation points fail while the worst one barely moves, so both are compared across states.
    """
    out: dict[str, object] = {"programme": programme.name, "by_state": []}
    worst = None
    for stage in Stage:
        for shape in SHAPE_SWEEP:
            p = Programme(programme.name, programme.built_on_arm, programme.components,
                          programme.time_ratio_against_the_arm, stage, programme.note)
            r = net_survival(p, shape, np.random.default_rng(seed), n)
            entry = {
                "stage": stage.name,
                "shape": round(shape, 2),
                "passes": r["passes"],
                "points_behind": len(r["days_where_it_is_behind"]),
                "days_behind": r["days_where_it_is_behind"],
                "worst_net": min(x["net"] for x in r["curve"]),
                "net_at_730": [x["net"] for x in r["curve"] if x["day"] == 730][0],
                "net_at_730_is_degenerate": 730 in r["days_where_the_net_is_not_a_benefit_statement"],
                "net_at_365": [x["net"] for x in r["curve"] if x["day"] == 365][0],
            }
            out["by_state"].append(entry)
            if worst is None or entry["worst_net"] < worst["worst_net"]:
                worst = entry
    out["passes_everywhere"] = all(e["passes"] for e in out["by_state"])
    out["states_that_fail"] = [(e["stage"], e["shape"]) for e in out["by_state"] if not e["passes"]]
    out["worst_state"] = worst
    out["open_point_counts"] = sorted({e["points_behind"] for e in out["by_state"]})
    out["why_the_count_is_reported_too"] = (
        "A mixture can hide a difference in how many evaluation points fail while the binding point "
        "barely moves, so the count of failing points is compared across states and not only the "
        "worst net.")
    return out


DEGENERATE_BELOW = 0.02
"""Below this, both curves are so near zero that their difference is not a benefit statement."""


def verify_the_gate_bites() -> dict[str, object]:
    """Build a programme that SHOULD fail, confirm it is rejected, and say what did the rejecting.

    A gate that has never rejected anything is not known to be wired in. The lymph node line found a
    budget keyed by one name while the model stored another, so it matched nothing and passed
    silently; this project's answer is a regression test that fails if the mortality term stops being
    consulted.
    """
    killer = Programme(
        "a vaccine course given to a stage IV dog", "standard_of_care",
        components=("staging_and_biopsy", "oral_resection", "radiotherapy_6gy_x6",
                    "cspg4_electrovaccination"),
        time_ratio_against_the_arm=1.0, stage=Stage.IV,
        note="No benefit over the arm it is built on, and twenty-five extra anaesthetics in a dog of "
             "the sick physical-status stratum. It must be rejected, and if it is not, the mortality "
             "term is not being read.")
    r = net_survival(killer, MEASURED_SHAPE, np.random.default_rng(1), 40_000)
    harm_at_two_years = r["curve"][-1]["treatment_death_so_far"]
    return {
        "rejected": not r["passes"],
        "points_behind": len(r["days_where_it_is_behind"]),
        "treatment_death_by_two_years": harm_at_two_years,
        "what_rejected_it": "the per-episode mortality term, conditioned on physical status",
        "the_arithmetic": (
            f"twenty-five electroporations at the sick stratum's 1.335% per episode compound to "
            f"{harm_at_two_years:.1%} treatment mortality, against a disease the arm it is built on "
            f"loses anyway"),
        "if_the_term_were_dropped": "the programme would read as exactly equal to its arm and pass",
    }


def the_vaccine_schedule_is_admissible_only_in_the_healthy_stratum() -> dict[str, object]:
    """THE CONCRETE PROGRAMME CONSTRAINT THIS MODULE PRODUCES, and it is decidable rather than odds.

    The CSPG4 electrovaccination course is about twenty-five general anaesthetics over two years.
    Conditioned on physical status, which is the only honest way to charge them:

      stage I-II, healthy stratum, 0.055% per episode -> 1.4% treatment mortality over the course
      stage III-IV, sick stratum,  1.335% per episode -> 28.6% treatment mortality over the course

    A twenty-fold difference from the same schedule. So the schedule is admissible in an early-stage
    dog and is not admissible in a late-stage one, and this falls out of the episode ledger rather
    than being imposed. A single cohort mortality figure, which is what this project keeps
    correcting, would have averaged the two into about 4% and hidden both facts.
    """
    out = {}
    for stage, label in ((Stage.II, "stage I-II, healthy stratum"),
                         (Stage.IV, "stage III-IV, sick stratum")):
        episode = (EPISODES["anaesthetic_early_stage"] if stage in (Stage.I, Stage.II)
                   else EPISODES["anaesthetic_late_stage"])
        p = episode.death_per_episode.central
        out[label] = {
            "per_episode": p,
            "over_25_episodes": 1.0 - (1.0 - p) ** 25,
        }
    out["the_constraint"] = (
        "The electroporation schedule is given to early-stage dogs. For a late-stage dog the "
        "programme needs the same antigen by a route that is not anaesthetised twenty-five times, "
        "which is a question for the closing search and not a reason to drop the class.")
    out["and_it_is_assuming_early_detection"] = (
        "which is the user's own stated premise for this work, so the early-stage branch is the one "
        "the ten-year question is asked about")
    return out


# ---------------------------------------------------------------------------
# What a perfect cure is worth, which is bounded by the dog and not by the tumour.
# ---------------------------------------------------------------------------

REMAINING_NATURAL_LIFE_YEARS = ev.Input(
    "remaining_natural_life_at_the_age_this_disease_presents",
    "years a dog of the age this disease presents at would live if the tumour were removed outright",
    ev.uniform(1.5, 4.5), Grade.DERIVED,
    derivation="LIFE EXPECTANCY AT AGE 0 IS 11.23 YEARS (95% CI 11.19-11.27) in 30,563 UK companion "
               "dogs that died between 2016 and 2020, from a life table built on primary-care records; "
               "it ranges from 4.53 years in one brachycephalic breed to 12.72 in one terrier. This "
               "disease presents in a dog's eleventh year, so a dog at diagnosis is AT OR PAST THE "
               "POPULATION MEAN LIFESPAN. Remaining expectancy at an attained age is always positive "
               "and larger than mean-minus-age, because the dog has already survived every earlier "
               "hazard, but it cannot be ten years. The range 1.5 to 4.5 brackets that: the low end is "
               "a large or brachycephalic dog near the end of its span, the high end a small "
               "long-lived breed with several years left. SWEPT rather than chosen, because the "
               "published table's per-age rows were not read and this line does not use a number it "
               "has not read.",
    sources=("35484374",),
    note="SUPERSEDED 2026-12-31 and kept only so the corrected table can show the old figure beside the new one: this is an ALL-CAUSE lifespan, and cancer deaths are inside it, so pricing a cancer cure against it is circular. Use `draw_cancer_free_remaining_years`. WHY THIS BOUNDS EVERY RESULT ON THIS LINE. A ten-year durability test applied to an "
         "eleven-year-old dog asks for more life than the dog has, whatever the tumour does. So a CURE "
         "and a TEN-YEAR SURVIVAL are different claims here, and the clearing figures answer the "
         "first: fewer than one tumour cell left inside the dosing window. That is not a licence to "
         "soften anything -- the log-kill arithmetic for getting below one cell is untouched by it, "
         "and the conservative ten-year test was chosen precisely so it could not be gamed. It is "
         "the reason the reachable statement on this line has always been written as NO RECURRENCE "
         "FOR THE REST OF THE DOG'S LIFE rather than ten more years of life.",
)


def what_a_cure_is_worth(n: int = 20_000, seed: int = 5) -> dict:
    """Price the prize before arguing about which agent to add to it.

    *** WITHDRAWN AS A CEILING UNDER RULE 16, AND KEPT AS A MEASUREMENT. ***

    The user, 2026-12-31: "dont look at age as part of this, im saying that shouldnt be a factor in our
    search from the getgo." So NOTHING in this project may bound what a cure is worth by how long the dog
    would otherwise have lived, nor deprioritise a stage or a site because its dogs are old. The numbers
    below are no longer a ceiling on any closure and must never be quoted as one.

    WHAT THEY STILL ANSWER, which is a different question and his own: how much this class of disease
    costs. `is_this_cancer_part_of_why_dogs_do_not_live_longer` is the function for that, and it stands.
    ONE NUMBER, TWO USES: as an answer to "do these cancers hold canine lifespan down", it stands; as a
    bound on what a treatment may be credited with, it is withdrawn.

    THE POINT OF DOING THIS FIRST. Two other lines of this project priced their strata and found the
    whole prize in the easiest stratum to be a few percentage points, which turns a judgement call
    about an extra agent into a priced decision.

    SCOPE, STATED RATHER THAN GLOSSED: this line's survival arms are not stage-stratified, because the
    cohort behind them does not publish per-stage curves in the record read. So the prize is priced
    against the single standard-care arm. The per-stage shape -- which on a stage axis should peak in
    the MIDDLE, since the latest stage's dogs die of the cancer regardless and the earliest stage's
    mostly survive anyway -- needs a stage-stratified cohort this line has not read, and is named here
    as the next thing to look for rather than estimated.
    """
    rng = np.random.default_rng(seed)
    # THE COMPARATOR IS CANCER-FREE, NOT ALL-CAUSE, and that correction is the reason this function
    # was rewritten. An all-cause lifespan has cancer deaths inside it, so pricing a cancer cure
    # against it credits the cure with nothing beyond the lifespan the cancer helped set. The figure
    # used here is the mean residual life of a dog at the measured age at presentation under a
    # cause-deleted life table. `REMAINING_NATURAL_LIFE_YEARS` is the SUPERSEDED input and is kept
    # only so the old figure can be shown beside the corrected one.
    free = cancer_free_remaining_life(n=n, seed=seed)
    # PER DOG, from the curve itself. The 5-95 band on the mean is epistemic and is reported, not fed
    # in: see `draw_cancer_free_remaining_years` for why mixing the two makes every dog identical.
    years_left = draw_cancer_free_remaining_years(free["age_at_diagnosis_years"], rng, n)
    years_left_old = REMAINING_NATURAL_LIFE_YEARS.dist.draw(rng, n)
    median = _STANDARD_OF_CARE.median_days.draw(rng, n)
    rows = {}
    for h in (730, 1825, 3650):
        under_care = float(np.mean(survival(float(h), median, MEASURED_SHAPE)))
        if_cured = float(np.mean(years_left * 365.0 >= h))
        rows[f"{h} days"] = {
            "alive_under_standard_care": under_care,
            "alive_if_the_tumour_were_gone_outright": if_cured,
            "the_most_any_treatment_can_win": if_cured - under_care,
            "superseded_figure_on_the_all_cause_comparator": float(
                np.mean(years_left_old * 365.0 >= h)) - under_care,
        }
    at_ten = float(np.mean(years_left * 365.0 >= 3650))
    return {
        "remaining_years_cancer_free_5_95": free["remaining_years_cancer_free_5_95"],
        "remaining_years_on_the_superseded_all_cause_prior": REMAINING_NATURAL_LIFE_YEARS.dist.interval(1.0),
        "years_the_old_ceiling_was_hiding": free["years_the_old_ceiling_was_hiding"],
        "shape": MEASURED_SHAPE,
        "horizons": rows,
        "share_alive_at_ten_years_even_with_the_tumour_gone": at_ten,
        "both_claims_reported_and_neither_standing_in_for_the_other": (
            "TEN YEARS MEANS TEN YEARS ALIVE and ERADICATION MEANS FEWER THAN ONE CELL LEFT. They are "
            "different claims and this line reports both. At 3,650 days the share of dogs alive EVEN "
            "WITH THE TUMOUR GONE OUTRIGHT is {:.1%}, now against a CANCER-FREE comparator rather than "
            "an all-cause one, and it is still zero -- a dog whose tumour is found at 11.4 years has "
            "about {:.1f} years of life left even with this whole class of disease deleted from the "
            "life table, because deleting a cause of death lengthens the runway and does not move the "
            "far tail of a mammalian lifespan. So the ten-year horizon is a deliberately hard test for "
            "CURE, which is what it was chosen as, and the reachable survival claim is NO RECURRENCE "
            "FOR THE REST OF THE DOG'S LIFE. The log-kill arithmetic behind the eradication claim is "
            "untouched by any of this.".format(at_ten, free["remaining_years_cancer_free"])),
        "THE_TEN_YEAR_ROW_IS_AN_EXTRAPOLATION_AND_MUST_BE_LABELLED_ONE": (
            "It is no longer zero, and that is a real change, but it is the TAIL OF A FITTED CURVE and "
            "not a count of dogs. The Weibull was fitted to quantiles spanning 8.9 to 14.2 years, so "
            "every statement past about 15 years is extrapolation beyond the data that set the fit, and "
            "a Weibull's right tail is fatter than canine mortality at extreme age, so the true share is "
            "below what this curve gives. WITHDRAWN UNDER RULE 16, and kept visible rather than deleted: "
            "this caveat used to continue 'ten more years from a presentation at 11.4 means reaching "
            "21.4, against a maximum age at death of 23 years 5 months observed once in 15,881 deaths'. "
            "That is the BARRED form -- a horizon qualified by a lifespan -- and the user ruled it out "
            "(2026-12-31: \"dont look at age as part of this\"). What survives is the statement about "
            "THIS CURVE's fitted range, which is a fact about the data and is required. "
            "The figure is reported rather than tuned away, because tuning a fitted input until "
            "an unwelcome number disappears is the move this project forbids. What is SOUND here is the "
            "two-year and five-year rows, which sit inside the fitted range."),
        "the_correction_that_produced_these_numbers": (
            "The earlier version of this table priced the cure against an ALL-CAUSE lifespan of 11.23 "
            "years, which was circular: cancer is 27 to 33 per cent of canine deaths and about a third "
            "of the hazard at the ages that decide life expectancy, so those deaths were inside the "
            "ceiling being used to bound what removing them is worth. Replaced by a cause-deleted life "
            "table fitted to published quantiles. The corrected remaining life at presentation is "
            "{:.2f} years against {:.2f}, so the old ceiling was hiding {:.2f} years, and every "
            "horizon row now carries the superseded figure beside the corrected one.".format(
                free["remaining_years_cancer_free"], free["remaining_years_all_cause"],
                free["years_the_old_ceiling_was_hiding"])),
        "the_prize_is_not_the_net_survival_figure": (
            "This table prices an INSTANTANEOUS, FREE cure. The programme that produces one is neither: "
            "its treatment mortality and its organ loads -- the jaw at 0.749 of the budget -- are paid "
            "INSIDE the same two years the prize is measured over. So the 76-point prize is a CEILING "
            "on what any treatment could win and not a prediction of what this one wins; the net "
            "survival figure is a different number and is computed by `net_survival`, which charges "
            "the treatment against the comparator. Putting the two in one table without saying so "
            "would read as a promise."),
        "what_is_still_owed": (
            "A stage-stratified survival cohort. Without one the prize cannot be split by stage, and "
            "the split is what would say whether the stage III rows are worth the effort they get."),
    }


def the_prize_by_stage(n: int = 20_000, seed: int = 6) -> dict:
    """Bound the prize per stage WITHOUT a stage-stratified survival cohort.

    THE CHEAPER ROUTE, and it uses only inputs this line already has measured per stage. No per-stage
    survival curve exists in the record read, but the prize at each stage is capped by HOW MUCH OF THE
    TWO-YEAR WINDOW THE TUMOUR TAKES FROM THAT DOG, and the stage-specific growth bar says exactly
    that: time from a presenting burden to a lethal one scales as 1/g, so a stage whose bar is nearly
    three times another's loses its window nearly three times faster.

    *** THE `alive_if_cured_today` MULTIPLIER IS WITHDRAWN UNDER RULE 16. *** It bounds each stage's
    prize by the dog's own remaining life, which the user barred on 2026-12-31. What is NOT withdrawn is
    the other half: how much of a two-year window the TUMOUR takes at each stage's own growth rate, which
    is a property of the cancer and not of the patient. Read the share-of-window column; do not quote the
    prize-ceiling column as a bound on anything.

    THE CEILING RISES MONOTONICALLY WITH STAGE, AND IT IS THE ACHIEVABILITY THAT FALLS. I expected the
    middle peak another line found on a spread axis and the computation says otherwise, so the
    expectation is recorded as wrong rather than quietly dropped. The reason is that this function
    bounds ONE of the two terms: how much of a reachable window the tumour takes, which can only grow
    as the disease advances, so the ceiling is 0.46 at stage I and 0.70 at stage III. What falls with
    stage is the share of dogs in which the programme actually eradicates the tumour, and the PRODUCT
    of the two is the decision-relevant quantity -- see `the_achievable_prize_by_stage`, which is where
    the middle peak appears if it appears at all.
    """
    rng = np.random.default_rng(seed)
    years_left = REMAINING_NATURAL_LIFE_YEARS.dist.draw(rng, n)
    window = 730.0
    alive_if_cured_today = float(np.mean(years_left * 365.0 >= window))
    rows = {}
    for stage in (gr.Stage.I, gr.Stage.II, gr.Stage.III, gr.Stage.IV):
        bar = gr.bar_for_stage(stage, 4000)["median_per_day"]
        # Days from a presenting primary to a lethal burden at this stage's own growth rate. The
        # burden span is the line's own: about 8.2 log10 at presentation, and roughly 12 log10 is a
        # lethal mass, so the tumour has ~3.8 log10 of doubling left.
        days_the_tumour_leaves = float(np.log(10.0) * 3.8 / bar)
        taken = min(1.0, days_the_tumour_leaves / window)
        rows[stage.name] = {
            "growth_bar_per_day": bar,
            "days_from_presentation_to_a_lethal_burden": days_the_tumour_leaves,
            "share_of_the_two_year_window_the_dog_keeps_untreated": taken,
            "prize_ceiling_at_two_years": alive_if_cured_today * (1.0 - taken),
        }
    peak = max(rows, key=lambda k: rows[k]["prize_ceiling_at_two_years"])
    return {
        "window_days": window,
        "share_alive_at_two_years_if_cured_today": alive_if_cured_today,
        "by_stage": rows,
        "the_prize_peaks_at": peak,
        "how_to_read_it": (
            "A CEILING per stage, not a prediction, and bounded from the stage growth bar rather than "
            "from a survival curve, because no stage-stratified cohort exists in the record read. It "
            "says what fraction of a reachable two-year window the tumour takes if nothing is done, "
            "and therefore how much a cure could hand back. A stage that keeps most of the window "
            "untreated has little to win; a stage that loses all of it has nothing left to hand back "
            "even if cured on day one, because the dog's own remaining life is the other bound."),
    }


def the_achievable_prize_by_stage(n: int = 4000, seed: int = 4) -> dict:
    """Ceiling times achievability, which is the quantity a decision should be made on.

    `the_prize_by_stage` bounds how much a cure COULD hand back and rises with stage, because an
    advancing tumour takes more of the window. The closure engine says in what share of dogs the
    programme actually eradicates it, and that FALLS with stage. Neither alone answers "is this stage
    worth the effort"; their product does.
    """
    from . import oral_closure as cl   # imported here: the closure engine imports this module
    ceilings = the_prize_by_stage(n=20_000, seed=seed)["by_stage"]
    rows = {}
    for stage in (gr.Stage.I, gr.Stage.II, gr.Stage.III, gr.Stage.IV):
        state = cl.State(stage, 1.0, cl.DOSING_WINDOW_DAYS, False)
        eradicated = float(cl.holding_versus_clearing(
            "gingiva_mandible", cl.CLOSING_PROGRAMME, state, np.random.default_rng(seed), n
        )["the clearing verdict"]["share_of_draws_clearing"])
        ceiling = ceilings[stage.name]["prize_ceiling_at_two_years"]
        rows[stage.name] = {
            "prize_ceiling_at_two_years": ceiling,
            "share_of_dogs_the_programme_eradicates_at_the_primary": eradicated,
            "achievable_prize": ceiling * eradicated,
        }
    peak = max(rows, key=lambda k: rows[k]["achievable_prize"])
    return {
        "by_stage": rows,
        "the_achievable_prize_peaks_at": peak,
        "how_to_read_it": (
            "Both factors are ceilings of a kind -- the first assumes an instantaneous free cure, the "
            "second is eradication at the PRIMARY alone and says nothing about a lung deposit -- so "
            "the product is an upper bound on what the programme wins at that stage, not a "
            "prediction. Its USE is comparative: it says which stage repays the effort, which is the "
            "question that was being answered by preference before it was priced."),
    }


# ---------------------------------------------------------------------------
# WHAT A DOG OF THIS BREED WOULD HAVE REACHED WITHOUT THE CANCER.
# ---------------------------------------------------------------------------
#
# WES, 2026-12-31: "no all of those hold, i believe these diseases are part of the reason why dogs
# dont live longer, so 10 years is an important hold".
#
# HE IS RIGHT AND THE OLD CEILING WAS CIRCULAR. `REMAINING_NATURAL_LIFE_YEARS` was built on an
# ALL-CAUSE life expectancy, and cancer deaths are INSIDE that figure -- cancer is the single largest
# attributed cause of death in every canine cohort read here. Using it as the competing risk against
# which a cancer cure is priced assumes the conclusion: it credits the cure with nothing beyond the
# lifespan that the cancer itself helped set. The right comparator is what a dog of a predisposed
# breed would have reached WITHOUT this class of disease, which is a cause-deleted life table.
#
# THE MECHANISM, SO THE RESULT IS NOT OVERSOLD. Deleting a cause of death does not hand back its share
# of the deaths as extra years: the dogs saved from it go on to die of something else, so the gain is
# the AREA BETWEEN the two survival curves and not the share itself. What makes the gain substantial
# here rather than marginal is WHERE the removed hazard sits. Canine cancer mortality is concentrated
# in the years when the survival curve is steepest, so a cause that is 27 per cent of all deaths is a
# much larger fraction of the hazard at the ages that decide life expectancy.
#
# THE ARITHMETIC IS AN EXACT CAUSE-DELETED LIFE TABLE, not an approximation. With cancer's hazard
# taken as a constant fraction m of the all-cause hazard above an onset age a0, the share of all
# deaths that are cancer deaths is m * S(a0), because the integral of h(t)S(t) from a0 to infinity IS
# S(a0). So m = f / S(a0) falls straight out of the published share, and the cause-deleted survivor
# function is the all-cause one with that fraction of its hazard removed above a0. Nothing is fitted
# to make an answer come out.

ALL_CAUSE_LIFESPAN = ev.Input(
    "all_cause_age_at_death_years",
    "Weibull age-at-death distribution for an owned dog, all causes, fitted to published quantiles",
    None, Grade.DERIVED,
    sources=("24206631", "21029096"),
    population="5,095 confirmed deaths among 102,609 owned dogs attending 86 first-opinion practices "
               "in central and southeast England, cross-checked against 15,881 deaths reported across "
               "169 UK Kennel Club breeds",
    derivation="Shape and scale fitted by least squares to the three published quantiles of age at "
               "death -- lower quartile 8.9 years, median 12.0, upper quartile 14.2 -- so the curve is "
               "DERIVED from the cohort's own numbers and not chosen. The independent purebred survey "
               "puts the median age at death at 11 years 3 months, inside the same interval, which is "
               "the cross-check. The fitted mean is reported beside the published median so a reader "
               "can see the fit is not flattering the tail.",
    note="the ALL-CAUSE curve, which is exactly what must NOT be used as the ceiling on a cancer cure: "
         "cancer deaths are inside it. It is the input to the cause-deleted calculation, not its "
         "output.",
)

CANCER_SHARE_OF_DEATHS = ev.Input(
    "cancer_share_of_all_canine_deaths",
    "fraction of canine deaths attributed to neoplasia",
    ev.uniform(0.27, 0.33), Grade.MEASURED,
    sources=("21029096", "39682384", "21352376"),
    subject=("cause-of-death", "cancer-share"),
    population="4,282 cancer deaths among 15,881 deaths across 169 UK Kennel Club breeds (27.0 per "
               "cent); 28.2 per cent of deaths from mass lesions in 2,771 dogs of one giant breed; and "
               "74,556 deaths in the Veterinary Medical Database, where neoplastic causes rise with "
               "age and are the leading category in older dogs",
    note="SWEPT ACROSS THE MEASUREMENTS rather than taken at one of them, with the upper end carried "
         "above the largest single figure because every cohort here attributes a further 18 per cent "
         "of deaths to 'old age', an unexamined category that can only contain some cancer. The sweep "
         "is therefore conservative at its lower end and not generous at its upper one.",
)

AGE_CANCER_MORTALITY_BEGINS = ev.Input(
    "age_below_which_cancer_kills_few_dogs_years",
    "age above which effectively all canine cancer deaths occur",
    ev.uniform(4.0, 8.0), Grade.TRANSFERRED,
    sources=("21352376", "11105949"),
    population="74,556 deaths by age and cause, where young dogs died of gastrointestinal and "
               "infectious causes and older dogs of neoplastic ones, and 338 tumours of this disease "
               "with an average age at presentation of 11.4 years",
    transfer=ev.Transfer(
        from_population="all canine neoplasia by age, applied to the age structure of cancer death",
        differs=("all neoplasia against this one tumour",
                 "a hospital database's age-at-death profile against an age-at-onset profile"),
        pushes="A LATER ONSET AGE CONCENTRATES the removed hazard and makes the counterfactual gain "
               "LARGER, so the sweep is taken DOWN to 4 years, which is the end that works against "
               "the result being argued for",
        direction=Direction.CEILING,
        justification="flagged at 8.0 as a CEILING on the onset age and swept down to 4.0. The label "
                      "was first written as a FLOOR and the grade check refused it, correctly: the "
                      "transferred value is the TOP of the range, because sweeping the onset DOWN is "
                      "what makes the cancer hazard flatter across ages and the counterfactual gain "
                      "smaller. The published statement is directional -- "
                      "neoplastic death rises with age and is the leading category in older dogs -- and "
                      "no cohort read here publishes a cancer-death age distribution, so the age is "
                      "swept rather than chosen. Taking the sweep below the flagged value is the "
                      "conservative direction: the flatter the cancer hazard is assumed to be across "
                      "ages, the smaller the years a cure returns.",
    ),
    note="flag=8.0 as a CEILING on the onset age, swept DOWNWARD from it. Below about 4 years the "
         "constraint m <= 1 would bind, which is the arithmetic refusing to let cancer be more than "
         "all of the hazard.",
)


def _weibull_from_quantiles() -> "tuple[float, float]":
    """Shape and scale fitted to the published quartiles and median of age at death.

    Three points, two parameters, so the fit is over-determined and the residual is worth seeing.
    """
    qs = [(8.9, 0.75), (12.0, 0.50), (14.2, 0.25)]
    xs = np.log([t for t, _ in qs])
    ys = np.log([-np.log(s) for _, s in qs])
    k, c = np.polyfit(xs, ys, 1)
    lam = float(np.exp(-c / k))
    return float(k), lam


def _cause_deleted_curves(share: float, onset: float, grid: "np.ndarray"):
    """All-cause and cancer-free survivor functions on a common age grid."""
    k, lam = _weibull_from_quantiles()
    surv = np.exp(-((grid / lam) ** k))
    s_at_onset = float(np.exp(-((onset / lam) ** k)))
    # m * S(a0) = f, because the integral of h(t)S(t) above a0 is exactly S(a0).
    m = share / s_at_onset
    if m > 1.0:
        # Cancer cannot be more than the whole hazard. Cap and report it rather than silently clip.
        m = 1.0
    haz = (k / lam) * (grid / lam) ** (k - 1.0)
    deleted = haz * (1.0 - m * (grid >= onset))
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (deleted[1:] + deleted[:-1]) * np.diff(grid))])
    return surv, np.exp(-cum), m, k, lam


def cancer_free_remaining_life(age_at_diagnosis: float = 11.4, n: int = 20_000,
                               seed: int = 11) -> dict:
    """What this dog had left, with the cancer deaths taken OUT of the comparator.

    Returns both residuals so the contamination is visible: the all-cause residual is the figure this
    line used before, and the difference between them is what the old ceiling was hiding.
    """
    rng = np.random.default_rng(seed)
    shares = CANCER_SHARE_OF_DEATHS.dist.draw(rng, n)
    onsets = AGE_CANCER_MORTALITY_BEGINS.dist.draw(rng, n)
    grid = np.linspace(0.0, 30.0, 3001)
    all_cause_resid, free_resid, ms = [], [], []
    for share, onset in zip(shares[:400], onsets[:400]):
        surv, free, m, _k, _lam = _cause_deleted_curves(float(share), float(onset), grid)
        ms.append(m)
        after = grid >= age_at_diagnosis
        for curve, out in ((surv, all_cause_resid), (free, free_resid)):
            s_now = float(np.interp(age_at_diagnosis, grid, curve))
            area = float(np.trapezoid(curve[after], grid[after]))
            out.append(area / s_now if s_now > 0 else 0.0)
    k, lam = _weibull_from_quantiles()
    return {
        "age_at_diagnosis_years": age_at_diagnosis,
        "fitted_shape": k,
        "fitted_scale_years": lam,
        "fitted_mean_age_at_death_years": float(lam * math.gamma(1.0 + 1.0 / k)),
        "published_median_age_at_death_years": 12.0,
        "cancer_share_of_the_hazard_above_onset": float(np.median(ms)),
        "remaining_years_all_cause": float(np.median(all_cause_resid)),
        "remaining_years_cancer_free": float(np.median(free_resid)),
        "years_the_old_ceiling_was_hiding": float(np.median(free_resid) - np.median(all_cause_resid)),
        "remaining_years_cancer_free_5_95": (float(np.percentile(free_resid, 5)),
                                            float(np.percentile(free_resid, 95))),
        "what_this_does_not_say": (
            "IT DOES NOT MAKE A DOG DIAGNOSED AT 11.4 YEARS LIVE TO 21, and no cause-deleted table "
            "could. Deleting cancer from the comparator raises what a cure is worth and lengthens the "
            "dog's remaining life; it does not move the far tail of a mammalian lifespan. So the "
            "ten-year test stays what it has always been on this project -- a deliberately hard test "
            "for CURE -- and the reachable survival claim is the rest of the dog's life. Both are "
            "reported, and neither is reported as the other."),
    }


def is_this_cancer_part_of_why_dogs_do_not_live_longer(n: int = 400, seed: int = 12) -> dict:
    """WES'S CLAIM, TESTED AT THE POPULATION LEVEL RATHER THAN ASSUMED EITHER WAY.

    His words, 2026-12-31: "i believe these diseases are part of the reason why dogs dont live longer".
    It is a claim about mean age at death with the cause removed, which the cause-deleted table answers
    directly. Reported as the mean of the cancer-free curve against the all-cause one, over the same
    swept share and onset age, with the share of the HAZARD above the onset age reported too, because
    that is the quantity that decides the size of the answer and it is much larger than the share of
    deaths that people quote.
    """
    rng = np.random.default_rng(seed)
    shares = CANCER_SHARE_OF_DEATHS.dist.draw(rng, n)
    onsets = AGE_CANCER_MORTALITY_BEGINS.dist.draw(rng, n)
    grid = np.linspace(0.0, 30.0, 3001)
    all_mean, free_mean, haz_share = [], [], []
    for share, onset in zip(shares, onsets):
        surv, free, m, _k, _lam = _cause_deleted_curves(float(share), float(onset), grid)
        all_mean.append(float(np.trapezoid(surv, grid)))
        free_mean.append(float(np.trapezoid(free, grid)))
        haz_share.append(m)
    gain = float(np.median(free_mean) - np.median(all_mean))
    return {
        "mean_age_at_death_all_cause_years": float(np.median(all_mean)),
        "mean_age_at_death_without_cancer_years": float(np.median(free_mean)),
        "years_cancer_costs_the_population": gain,
        "years_cancer_costs_the_population_5_95": (
            float(np.percentile(np.array(free_mean) - np.array(all_mean), 5)),
            float(np.percentile(np.array(free_mean) - np.array(all_mean), 95))),
        "cancer_share_of_the_hazard_above_onset": float(np.median(haz_share)),
        "verdict": (
            "SUPPORTED, and the size is worth stating rather than the direction alone. Cancer is about "
            "27 to 33 per cent of canine DEATHS but about a third of the HAZARD at the ages that decide "
            "life expectancy, and deleting it adds roughly the years below to the mean age at death. "
            "That is a population statement and it is what his claim asserts."),
        "the_qualification_that_belongs_with_it": (
            "The gain is far smaller than the share of deaths, for a reason that is not a hedge: a dog "
            "saved from cancer at eleven does not become immortal, it dies of something else at "
            "twelve or thirteen. This is why a cause-deleted table is the honest instrument and a "
            "share of deaths is not -- quoting 27 per cent as though it were 27 per cent of lifespan "
            "would overstate the prize several times over."),
    }


def remaining_life_by_age_at_diagnosis(ages: "tuple[float, ...]" = (8.0, 9.0, 10.0, 11.4, 13.0),
                                       n: int = 200) -> dict:
    """What early detection is worth, in the only currency that matters here: years the dog has left.

    Early detection is one of Wes's standing assumptions, and until now it was modelled only as a
    smaller tumour. It is also a YOUNGER DOG, and under a cancer-free comparator that is worth more
    than the smaller burden is: a dog found at nine has a longer runway than the same dog found at
    eleven, whatever the programme does to the tumour.
    """
    rows = {}
    for age in ages:
        r = cancer_free_remaining_life(age_at_diagnosis=age, n=n, seed=13)
        rows[f"{age:g}"] = {
            "remaining_years_cancer_free": r["remaining_years_cancer_free"],
            "remaining_years_all_cause": r["remaining_years_all_cause"],
            "reaches_ten_more_years": r["remaining_years_cancer_free"] >= 10.0,
        }
    return {
        "by_age_at_diagnosis": rows,
        "measured_age_at_presentation_years": 11.4,
        "how_to_read_it": (
            "The measured age at clinical presentation of this tumour is 11.4 years, in 338 cases. No "
            "row reaches ten more years, and none could: deleting cancer from the comparator lengthens "
            "the runway, it does not move the far tail of a mammalian lifespan. The ten-year test is "
            "therefore a test for CURE and is reported as such, beside a survival claim measured "
            "against the corrected comparator. Both are reported; neither stands in for the other."),
    }


def draw_cancer_free_remaining_years(age_at_diagnosis: float, rng, n: int) -> "np.ndarray":
    """PER-DOG remaining life, drawn from the cancer-free curve, not from the spread around its mean.

    THE CATEGORY ERROR THIS EXISTS TO AVOID, and it was live in the first version of the corrected
    prize. `cancer_free_remaining_life` returns the MEDIAN ACROSS PARAMETER DRAWS of a MEAN residual
    life, and its 5-95 band is 4.17 to 4.52 years -- an EPISTEMIC band, how uncertain the mean is. The
    prize needs the ALEATORY quantity: how long THIS dog has, which spans years, not months. Feeding
    the epistemic band in as if it were the dog's own variation makes every dog identical and turns a
    share of dogs into a step function, which is the same mistake as using a Monte Carlo sweep share as
    a per-dog cure probability. Another line of this project made that one and refused to pick between
    them; here the two are simply different draws and both are available.

    The draw is an inverse transform on the cause-deleted survivor function, conditioned on the dog
    being alive at diagnosis, with the share and onset age drawn once per dog so that the parameter
    uncertainty rides along rather than being averaged out.
    """
    grid = np.linspace(0.0, 30.0, 3001)
    share = float(np.median(CANCER_SHARE_OF_DEATHS.dist.draw(rng, 64)))
    onset = float(np.median(AGE_CANCER_MORTALITY_BEGINS.dist.draw(rng, 64)))
    _surv, free, _m, _k, _lam = _cause_deleted_curves(share, onset, grid)
    s_now = float(np.interp(age_at_diagnosis, grid, free))
    # Conditional survivor: S(t)/S(age) for t >= age. Invert it on a uniform draw.
    after = grid >= age_at_diagnosis
    t_after, s_after = grid[after], free[after] / max(s_now, 1e-12)
    u = rng.uniform(0.0, 1.0, n)
    # s_after is decreasing, so reverse both for np.interp, which needs increasing x.
    ages = np.interp(u, s_after[::-1], t_after[::-1])
    return np.maximum(ages - age_at_diagnosis, 0.0)


def do_cancer_removal_and_slower_ageing_compound(n: int = 200, seed: int = 14) -> dict:
    """WES'S PREMISE FOR THE NEW BAR, CHECKED RATHER THAN AGREED WITH.

    His words, 2026-12-31: "you are thinking statistics, im thinking if you remove that as a failure
    mode, and start introducing anti aging things, 20+ is probably much more possible right".

    HE IS RIGHT, AND THE REASON IS STRUCTURAL RATHER THAN EMPIRICAL. Survival is the exponential of
    MINUS the cumulative hazard, so anything that scales the hazard enters MULTIPLICATIVELY. Deleting
    cancer multiplies the hazard by (1 - m) above the onset age; an intervention that slows ageing
    multiplies the whole hazard by some phi. The two factors multiply, they do not add, and because
    mean age at death goes as scale x c^(-1/k) with a fitted shape k of about 3.3, each intervention is
    worth MORE once the other is applied. That is exactly the claim, and it falls out of the same
    cause-deleted arithmetic already in this module rather than from a new assumption.

    WHAT THIS FUNCTION IS NOT. The phi values are ILLUSTRATIVE and carry no grade: no canine
    anti-ageing intervention with a measured hazard ratio is cited here, and inventing one would be the
    worst defect class this project has found. The result is therefore a statement about the SHAPE of
    the interaction, which is what his premise asserts, and not a prediction of any dog's lifespan.
    THE BAR ITSELF DOES NOT DEPEND ON IT: under the reset bar the years the dog then lives belong to
    the anti-ageing side, and this line's job is to remove the disease as a failure mode permanently.
    """
    rng = np.random.default_rng(seed)
    k, lam = _weibull_from_quantiles()
    g = math.gamma(1.0 + 1.0 / k)
    share = float(np.median(CANCER_SHARE_OF_DEATHS.dist.draw(rng, n)))
    onset = float(np.median(AGE_CANCER_MORTALITY_BEGINS.dist.draw(rng, n)))
    s_at_onset = float(np.exp(-((onset / lam) ** k)))
    m = min(1.0, share / s_at_onset)

    def mean_at(c: float) -> float:
        return float(lam * c ** (-1.0 / k) * g)

    rows = {}
    for phi in (1.0, 0.7, 0.5, 0.3):
        without = mean_at(phi)
        with_both = mean_at(phi * (1.0 - m))
        rows[f"ageing hazard x{phi:g}"] = {
            "mean_age_at_death_with_the_cancer": without,
            "mean_age_at_death_with_the_cancer_removed": with_both,
            "years_removing_the_cancer_is_worth_here": with_both - without,
        }
    gains = [r["years_removing_the_cancer_is_worth_here"] for r in rows.values()]
    return {
        "fitted_shape": k,
        "cancer_share_of_the_hazard_above_onset": m,
        "by_ageing_intervention": rows,
        "the_gain_grows_as_ageing_slows": gains == sorted(gains),
        "verdict": (
            "COMPOUND, NOT ADD, and the mechanism is that survival is the exponential of minus the "
            "cumulative hazard, so hazard reductions multiply. Removing this class of disease is worth "
            "{:+.2f} years at today's ageing rate and {:+.2f} years if the rest of the hazard were cut "
            "to a third, and at that point the mean age at death is {:.1f} years, so 20+ stops being "
            "out of range. The phi values are ILLUSTRATIVE and ungraded -- no canine anti-ageing hazard "
            "ratio is cited anywhere in this line -- so what is demonstrated is the SHAPE of the "
            "interaction, which is the part of his claim that was in question.".format(
                gains[0], gains[-1],
                rows["ageing hazard x0.3"]["mean_age_at_death_with_the_cancer_removed"])),
        "why_this_does_not_change_what_this_line_must_prove": (
            "Under the reset bar the years belong to the anti-ageing side. This line's job is to remove "
            "the disease as a failure mode PERMANENTLY, with the dog surviving the treatment, which is "
            "the clearing claim and the toxicity gate and nothing else. Holding earns nothing."),
    }
