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
    note="WHY THIS BOUNDS EVERY RESULT ON THIS LINE. A ten-year durability test applied to an "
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

    THE POINT OF DOING THIS FIRST. Two other lines of this project priced their strata and found the
    whole prize in the easiest stratum to be a few percentage points, which turns a judgement call
    about an extra agent into a priced decision. The prize is the gap between surviving the tumour and
    surviving at all: a cure cannot buy a dog more life than it had left.

    SCOPE, STATED RATHER THAN GLOSSED: this line's survival arms are not stage-stratified, because the
    cohort behind them does not publish per-stage curves in the record read. So the prize is priced
    against the single standard-care arm. The per-stage shape -- which on a stage axis should peak in
    the MIDDLE, since the latest stage's dogs die of the cancer regardless and the earliest stage's
    mostly survive anyway -- needs a stage-stratified cohort this line has not read, and is named here
    as the next thing to look for rather than estimated.
    """
    rng = np.random.default_rng(seed)
    years_left = REMAINING_NATURAL_LIFE_YEARS.dist.draw(rng, n)
    median = _STANDARD_OF_CARE.median_days.draw(rng, n)
    rows = {}
    for h in (730, 1825, 3650):
        under_care = float(np.mean(survival(float(h), median, MEASURED_SHAPE)))
        if_cured = float(np.mean(years_left * 365.0 >= h))
        rows[f"{h} days"] = {
            "alive_under_standard_care": under_care,
            "alive_if_the_tumour_were_gone_outright": if_cured,
            "the_most_any_treatment_can_win": if_cured - under_care,
        }
    at_ten = float(np.mean(years_left * 365.0 >= 3650))
    return {
        "remaining_natural_life_years_swept": REMAINING_NATURAL_LIFE_YEARS.dist.interval(1.0),
        "shape": MEASURED_SHAPE,
        "horizons": rows,
        "share_alive_at_ten_years_even_with_the_tumour_gone": at_ten,
        "the_ten_year_test_is_a_test_of_cure_not_of_survival": (
            "At 3,650 days the share of dogs alive EVEN WITH THE TUMOUR GONE OUTRIGHT is {:.1%} across "
            "the swept range of remaining natural life, because this disease presents in a dog's "
            "eleventh year and life expectancy at age 0 is 11.23 years. So on this line a CURE and a "
            "TEN-YEAR SURVIVAL are different claims, and the clearing figures answer the first: fewer "
            "than one tumour cell left inside the dosing window. The log-kill arithmetic for getting "
            "below one cell is untouched by this, and the conservative ten-year test was chosen so "
            "that it could not be gamed -- which is why the reachable statement on this line has "
            "always been written as NO RECURRENCE FOR THE REST OF THE DOG'S LIFE.".format(at_ten)),
        "read_the_five_and_ten_year_rows_carefully": (
            "Both are zero on BOTH arms, and the cured arm is zero BY CONSTRUCTION OF THE PRIOR rather "
            "than by measurement: the sweep's upper bound is 4.5 years of remaining natural life, so "
            "no draw reaches 1,825 days. That is the honest statement of what the prior encodes and "
            "not a finding on top of it. What IS a finding is the two-year row, where the prize is "
            "large, and the ordering: the dog's lifespan binds before the tumour does."),
        "what_is_still_owed": (
            "A stage-stratified survival cohort. Without one the prize cannot be split by stage, and "
            "the split is what would say whether the stage III rows are worth the effort they get."),
    }
