"""The toxicity gate for the oral line: what the treatment costs the dog, over the whole course.

THE GATE IS HARD. Nothing on this line is reported as closing a site unless the dog that receives the
programme also survives it, so this module is consulted by the closure engine rather than printed
beside it. The limit is 0.33 per organ over the WHOLE COURSE, not per phase: a programme that passes
four phases at 0.30 each has spent 0.76 of that organ and fails.

THREE CONVENTIONS, stated here because every row depends on them.

1. RATE TO LOAD. A charge is a probability of a serious event. Independent probabilities do not add,
   so they are converted to a load that does: load = ln(1 - p) / ln(1 - 0.33). Summing loads is
   exactly multiplying survivals, and the gate "total load <= 1" is exactly "the chance of a serious
   event in this organ over the whole course <= 0.33". A single charge at the budget scores 1.0.

2. WHAT THE COUNT COUNTED. A cap on serious events cannot be met with a count of any-grade events,
   and a death is not interchangeable with a grade 3. Every charge carries its event kind and the
   gate refuses to mix them. Deaths are ALSO carried here, because a death is a serious event by
   definition, and separately in `oral_net_survival`, because a reduced dose cannot undo a death.
   That is two constraints on one fact, not a figure counted twice.

3. NO FLAT PRIOR ON AN UNMEASURED RATE. A flat prior is generous, not neutral. Where a drug has a
   measured rate at full dose, a reduced dose is derived from it by a probit on log dose. Where no
   anchor exists in any species, the charge is the drug CLASS AT ITS MAXIMUM TOLERATED DOSE, which
   the 3+3 rule fixes at about one dose-limiting event in six per cycle, and the row is labelled a
   class assumption rather than a measurement.

THE COUPLING THIS DISEASE FORCES. The jaw is both a tumour site and the organ radiotherapy injures.
A dog whose tumour has invaded the bone needs that bone in the field at full dose, and lytic bone is
what later necroses, so the kill requirement and the harm charge read ONE tissue. Scoring them side
by side as if independent credits a combination that cannot occur. `draw_jointly` returns the bone
involvement draw so the closure engine spends the same number in both places.

PROCEDURES ARE CHARGED LIKE DRUGS. Radiotherapy here is six fractions under six anaesthetics,
electrovaccination about twenty-five more, and surgery one. A local route is not a free dose
increase: it substitutes a procedural hazard, and the budget is charged for the procedure exactly as
it is charged for a drug.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

import numpy as np
from scipy import stats

from . import oral_evidence as ev
from .oral_evidence import EventKind, Grade
from .oral_sources import cite

BUDGET = 0.33
"""Probability of a serious event in ONE organ over the WHOLE course, above which a programme fails."""


class ToxicityError(ValueError):
    """A charge the gate refuses to score: an unknown organ, a mixed event kind, an unsourced rate."""


class Organ(str, Enum):
    """The axes a charge can land on. An unrecognised name RAISES rather than opening a new axis:
    a budget keyed by one spelling while the model stores another matches nothing and passes
    silently, which is how another line's gate came to bind on nothing at all."""
    JAW = "jaw bone and its mucosa"
    MUCOSA = "oral and pharyngeal mucosa outside the bone"
    MARROW = "bone marrow"
    GUT = "gastrointestinal tract"
    LIVER = "liver"
    KIDNEY = "kidney"
    IMMUNE = "immune-mediated injury to any organ"
    CIRCULATION = "circulating volume and blood pressure"
    LUNG = "lung and airway"
    EYE = "eye"


class Per(str, Enum):
    """What the charge's denominator was. The programme states a count in the same unit."""
    OPERATION = "per operation"
    ANAESTHETIC = "per anaesthetic episode"
    RADIATION_COURSE = "per radiotherapy course"
    CYCLE = "per 28-day drug cycle"
    COURSE = ("per treatment course of this agent: ALREADY THE WHOLE-COURSE RATE, so it is applied "
              "ONCE and never multiplied by a cycle count")
    SESSION = "per local-treatment session"


@dataclass(frozen=True)
class Charge:
    """One agent's cost to one organ, as a probability in one stated unit."""
    agent: str
    organ: Organ
    per: Per
    rate: ev.Input
    dose_responsive: bool = True
    """False for a procedure: an operation is not given at 60% of its dose."""
    anchor_dose_fraction: float = 1.0
    """The dose, as a fraction of the drug's full dose, at which the CITED rate was measured. A rate
    measured at two thirds of the dose is not the rate at the full dose, and treating it as one is a
    silent under-charge in the direction that makes a programme look survivable."""
    multiplied_by_bone_involvement: float = 1.0
    """>1 where the charge is higher in a dog whose tumour has invaded the jaw. Drawn from the SAME
    number as the jaw-bone tumour site, never independently."""
    note: str = ""

    def __post_init__(self):
        if not isinstance(self.organ, Organ):
            raise ToxicityError(f"{self.agent}: {self.organ!r} is not an organ this gate scores")
        if self.rate.event_kind is None:
            raise ToxicityError(f"{self.agent}: a charge must say what its count counted")
        if self.rate.grade is Grade.ASSUMED:
            raise ToxicityError(f"{self.agent}: an assumed rate cannot be charged; derive or transfer it")


# ---------------------------------------------------------------------------------------------
# The class-at-maximum-tolerated-dose anchor, for a drug with no measured rate in any species.
# ---------------------------------------------------------------------------------------------

CLASS_AT_MTD = ev.Input(
    "class_at_mtd_per_cycle",
    "probability of a dose-limiting event per 28-day cycle for a cytotoxic given at its maximum "
    "tolerated dose",
    ev.CLASS_AT_MTD_PER_CYCLE,
    Grade.CLASS_ASSUMPTION,
    sources=("32510792",),
    population="dogs on a 3+3 dose-escalation trial of an oral alkylator",
    event_kind=EventKind.GRADE3PLUS,
    note="A class assumption, not a measurement of any drug. The 3+3 design declares a dose tolerated "
         "when at most one of six dogs has a dose-limiting event, so the maximum tolerated dose IS "
         "the dose where that probability is about one in six; Beta(2,6) has mean 0.25 and puts most "
         "of its mass between 0.08 and 0.47. Used only where no rate exists for the drug in any "
         "species. It is deliberately not flat: a flat prior over 0 to 1 would put a quarter of its "
         "mass below 0.25, which is generous to a drug nobody has dosed.",
)


def _probit_dose_reduction(rng: np.random.Generator, n: int, full_dose_rate: np.ndarray,
                           dose_fraction: float) -> np.ndarray:
    """The rate at a reduced dose, derived from the measured rate at full dose.

    A probit on log dose through the measured anchor: z = Phi^-1(p_anchor) + slope * log2(fraction),
    where the fraction is relative to THE DOSE THE ANCHOR WAS MEASURED AT, not to a nominal full dose.
    Above that dose the same relation raises the rate, which is why the fraction may exceed one.
    Only the slope is swept, over 0.5 to 2.0 probits per halving, because that is the range human
    and veterinary dose-finding data support; the anchor itself is not moved. Halving the dose of a
    drug whose full-dose rate is 0.25 gives about 0.10 at the central slope, not 0.125, because the
    relation is sigmoid rather than linear.
    """
    if dose_fraction <= 0.0:
        raise ToxicityError(f"dose fraction {dose_fraction} is not a dose")
    if dose_fraction == 1.0:
        return full_dose_rate
    slope = rng.uniform(0.5, 2.0, size=n)
    z = stats.norm.ppf(np.clip(full_dose_rate, 1e-9, 1 - 1e-9))
    return stats.norm.cdf(z + slope * np.log2(dose_fraction))


def load(p: np.ndarray | float) -> np.ndarray | float:
    """Convert a probability of a serious event into budget units, where 1.0 is the whole budget."""
    return np.log1p(-np.asarray(p, dtype=float)) / np.log1p(-BUDGET)


def probability_from_load(total_load: np.ndarray | float) -> np.ndarray | float:
    """The inverse: what chance of a serious event a total load corresponds to."""
    return 1.0 - np.power(1.0 - BUDGET, np.asarray(total_load, dtype=float))


# ---------------------------------------------------------------------------------------------
# Bone involvement: the one draw the kill term and the harm term share.
# ---------------------------------------------------------------------------------------------

BONE_INVOLVED = ev.Input(
    "jaw_bone_involved_at_presentation",
    "share of dogs of this line whose tumour has invaded the jaw bone when treatment starts",
    ev.beta_from_count(43, 67),
    Grade.MEASURED,
    sources=("35338766",),
    subject=("this-disease",),
    population="101 dogs of this line treated with 6 Gy x 6, bone involvement assessable in 67",
    event_kind=EventKind.ANY_GRADE,
    note="Not a harm rate. It is the shared state: the same draw decides whether the jaw-bone tumour "
         "row is occupied and how hard the jaw is charged, because the bone that must be irradiated "
         "to full dose is the bone that later necroses.",
)

BONE_RAISES_JAW_HARM = ev.Input(
    "bone_involvement_multiple_on_jaw_harm",
    "multiple on the jaw's radiation charge in a dog whose tumour has invaded the bone",
    ev.uniform(1.5, 3.0),
    Grade.DERIVED,
    derivation="Osteoradionecrosis of the jaw after radiotherapy for an oral tumour arises in the "
               "irradiated field in 12 of 13 reported dogs, and in 3 of those 13 it followed a "
               "dental extraction IN that field, i.e. a second insult to bone already irradiated. "
               "Tumour invasion is the same kind of insult and is present before the first fraction. "
               "The multiple is bounded below by 1.5, because a tumour-invaded jaw cannot be less "
               "fragile than an intact one, and above by 3.0, because the all-comers rate of 3 of 90 "
               "in this disease's own radiotherapy cohort times 3 is 0.10, which is the upper figure "
               "any canine series reports for necrosis alone once fistula is separated out.",
    sources=("26664934", "35338766"),
    event_kind=EventKind.GRADE3PLUS,
    note="Swept, not fitted. The direction is the only thing the evidence fixes and the range is "
         "between two measured anchors rather than over an unknown.",
)


# ---------------------------------------------------------------------------------------------
# The charges. Every rate here is this disease's own cohort where one exists, another canine cohort
# where it does not, and the drug class at its maximum tolerated dose where neither exists.
# ---------------------------------------------------------------------------------------------

def _rate(name, what, dist, grade, **kw) -> ev.Input:
    return ev.Input(name, what, dist, grade, event_kind=kw.pop("event_kind", EventKind.GRADE3PLUS), **kw)


CHARGES: tuple[Charge, ...] = (
    # ---- surgery -----------------------------------------------------------------------------
    Charge("wide excision of the primary", Organ.JAW, Per.OPERATION,
           _rate("jaw_breakdown_per_jaw_operation",
                 "probability of oronasal fistula or wound dehiscence after a jaw resection",
                 ev.beta_from_count(34, 164), Grade.MEASURED,
                 sources=("29889637",), subject=("jaw-surgery",),
                 population="193 dogs after maxillectomy for an oral tumour, 164 followed to 4 weeks",
                 note="Oronasal fistula 18 of 164 and wound dehiscence 18 of 164 are two different "
                      "failures of the same repair, so the count is combined as 34 of 164 rather "
                      "than multiplied as independent events: they share a cause, and a dog with "
                      "both is one dog with a broken repair. Charged at 0.207, which is the "
                      "arithmetic the independent-event rule would also give, by coincidence of "
                      "these two equal counts."),
           dose_responsive=False, multiplied_by_bone_involvement=1.0,
           note="Prior radiotherapy or chemotherapy triples the odds of this exact complication "
                "(OR 3.0, 95% CI 1.3-7.2, 459 dogs), which is why the programme's sequencing is "
                "scored and not assumed."),
    Charge("wide excision of the primary", Organ.CIRCULATION, Per.OPERATION,
           _rate("transfusion_requiring_bleed_per_jaw_operation",
                 "probability of surgical bleeding needing a transfusion, per jaw resection",
                 ev.uniform(0.0, 0.228), Grade.DERIVED,
                 derivation="Three canine cohorts of the same operation disagree by twenty-fold "
                            "because the bone-cutting technique differs: 44 of 193 transfused with "
                            "an oscillating saw, 1 of 98 with a piezoelectric unit, 0 of 51 with a "
                            "transfacial approach. The charge is uniform between the modern floor "
                            "and the conventional ceiling, which is a flat prior BETWEEN TWO "
                            "MEASURED ANCHORS rather than over an unknown range.",
                 sources=("29889637", "37225159", "43162350"),
                 population="342 dogs across three jaw-resection cohorts",
                 note="Rule-15 direction: a programme built today would use the piezoelectric or "
                      "transfacial technique, so the true charge sits at the low end; the ceiling "
                      "is kept because the technique is a choice the programme has to state."),
           dose_responsive=False),

    # ---- radiotherapy, this disease's own protocol ----------------------------------------------
    Charge("radiotherapy 6 Gy x 6", Organ.JAW, Per.RADIATION_COURSE,
           _rate("osteoradionecrosis_per_radiation_course",
                 "probability of osteoradionecrosis of the jaw after a hypofractionated course",
                 ev.beta_from_count(3, 90), Grade.MEASURED,
                 sources=("35338766",), subject=("this-disease", "radiotherapy-harm"),
                 population="101 dogs of this line on 6 Gy x 6, bone outcome assessable in 90",
                 note="This disease, this protocol, this organ. A stereotactic cohort of mixed oral "
                      "tumours reports necrosis or fistula in 23 of 81, but that figure is "
                      "significantly associated with squamous cell carcinoma rather than this "
                      "tumour, so it is a ceiling on the mixed population and not this line's rate."),
           dose_responsive=False, multiplied_by_bone_involvement=2.0,
           note="THE COUPLED ROW. The multiple is drawn from BONE_RAISES_JAW_HARM using the same "
                "bone-involvement draw that occupies the jaw-bone tumour site."),
    Charge("radiotherapy 6 Gy x 6", Organ.MUCOSA, Per.RADIATION_COURSE,
           _rate("severe_acute_mucosal_toxicity_per_course",
                 "probability of a severe acute reaction in an organ at risk in the field",
                 ev.beta_from_count(10, 85), Grade.MEASURED,
                 sources=("39478420",), subject=("radiotherapy-harm", "oral-tumours"),
                 population="98 dogs with oral tumours after stereotactic radiotherapy, 85 assessable",
                 note="Graded on the veterinary radiation oncology criteria. Mixed oral tumours "
                      "rather than this line alone, so it is indirect for this disease; kept "
                      "because it is the only severe-acute count with a denominator, and the "
                      "direction is unknown rather than flattering."),
           dose_responsive=False),

    # ---- the anaesthetics every local measure needs ----------------------------------------------
    Charge("anaesthesia", Organ.LUNG, Per.ANAESTHETIC,
           _rate("aspiration_pneumonia_per_anaesthetic",
                 "probability of aspiration pneumonia per anaesthetic episode",
                 ev.gamma_rate_from_count(1, 593), Grade.MEASURED,
                 sources=("35338766", "30375098"), subject=("this-disease", "anaesthesia"),
                 population="101 dogs of this line over about 593 anaesthetic episodes",
                 note="Charged per episode, so a programme with twenty-five anaesthetics pays "
                      "twenty-five times. A radiotherapy centre that changed its anaesthetic "
                      "procedures measured a REDUCED pneumonia risk afterwards, so this rate is a "
                      "ceiling for a programme built today."),
           dose_responsive=False),
    Charge("anaesthesia", Organ.CIRCULATION, Per.ANAESTHETIC,
           _rate("anaesthetic_death_per_episode",
                 "probability of death attributable to the anaesthetic, per episode",
                 ev.loguniform(0.0005, 0.0133), Grade.DERIVED,
                 event_kind=EventKind.DEATH,
                 derivation="This line's own cohort had no anaesthetic death in about 593 episodes, "
                            "which a Jeffreys posterior puts near 0.0008 rather than at zero. The "
                            "confidential enquiry into perioperative fatalities measures 0.05% in "
                            "healthy dogs and 1.33% in sick ones, and a dog with an oral tumour "
                            "sits between those. Drawn log-uniformly because the two ends are more "
                            "than an order of magnitude apart, so a uniform draw would put almost "
                            "all its mass at the sick end.",
                 sources=("35338766", "18466167", "18828720"),
                 population="593 episodes in this line, against 98,036 dogs in the enquiry",
                 note="Also in the mortality ledger. Two gates, one fact: a reduced drug dose cannot "
                      "undo a death, so it is capped here AND netted against the disease there."),
           dose_responsive=False),

    # ---- the checkpoint antibody ------------------------------------------------------------------
    Charge("caninised anti-PD-1 antibody", Organ.IMMUNE, Per.COURSE,
           _rate("grade3plus_immune_event_per_antibody_course",
                 "probability of a grade 3 or worse treatment-related event over a course",
                 ev.beta_from_count(17, 150), Grade.MEASURED,
                 sources=("41571458",), subject=("this-disease", "anti-pd1", "drug-harm"),
                 population="150 dogs of this line on a caninised anti-PD-1 antibody",
                 note="Sixty dogs had 108 events; 16 were grade 3 and 1 grade 4, none grade 5. The "
                      "40% figure in the abstract is ANY grade and must not be charged here, "
                      "because the budget is on serious events and mixing the two kinds is what "
                      "this gate refuses."),
           dose_responsive=False),
    Charge("caninised anti-PD-1 antibody", Organ.CIRCULATION, Per.COURSE,
           _rate("serious_infusion_event_per_antibody_course",
                 "probability of anaphylaxis, hypotension or tumour haemorrhage over a course",
                 ev.beta_from_count(3, 51), Grade.MEASURED,
                 sources=("42247661",), subject=("this-disease", "anti-pd1", "drug-harm"),
                 population="51 dogs on a caninised anti-PD-1 antibody, 25 of them of this line",
                 note="A different failure from immune-mediated organ injury and charged to a "
                      "different organ, so the two are scored as independent events rather than "
                      "combined."),
           dose_responsive=False),

    # ---- cytotoxic chemotherapy ----------------------------------------------------------------
    Charge("carboplatin with concurrent radiotherapy", Organ.MARROW, Per.COURSE,
           _rate("grade3plus_marrow_event_per_concurrent_course",
                 "probability of a grade 3 or worse marrow event over a course of carboplatin given "
                 "concurrently with radiotherapy",
                 ev.uniform(0.207, 0.363), Grade.DERIVED,
                 derivation="65 dogs given radiotherapy with concurrent carboplatin had grade 3 or 4 "
                            "neutropenia in 12 of 58 (0.207) and grade 3 or 4 thrombocytopenia in 11 "
                            "of 56 (0.196). Those are two readouts of ONE organ failing, and the "
                            "paper does not say how far the two sets of dogs overlap, so the charge "
                            "is drawn uniformly between the two assumptions that bound it: complete "
                            "overlap, which charges the higher single count 0.207, and independence, "
                            "which charges 1-(1-0.207)(1-0.196)=0.363. Charging the product outright "
                            "would assume the least overlap of a pair that shares a cause.",
                 sources=("19175716",),
                 population="65 dogs on radiotherapy with at least one concurrent carboplatin dose",
                 note="MEASURED IN THIS PROGRAMME'S OWN SETTING, which matters more than the drug's "
                      "name: the same four-dose carboplatin block WITHOUT radiation gives grade 3-4 "
                      "neutropenia in 9% of 33 dogs, and a 40-dog series of four or more doses finds "
                      "cumulative neutropenia low and mostly grade 2. The concurrency is what costs "
                      "the marrow, so the rate belongs to the combination and not to the drug. "
                      "CORRECTION, recorded on purpose: this row was first written as a class "
                      "assumption at the maximum tolerated dose, on the finding that this disease's "
                      "own carboplatin cohorts publish no graded counts. That was calling a quantity "
                      "unmeasured without searching its proxy. The proxy is the adverse-event rate "
                      "of concurrent carboplatin and radiation in dogs, it has been measured in 65 "
                      "of them, and the class assumption was charging 0.68 over four cycles against "
                      "a measured 0.21 to 0.36 over the course."),
           dose_responsive=True, anchor_dose_fraction=0.67,
           note="The cited cohort's median carboplatin dose was 200 mg/m2 against a usual 300, so "
                "the anchor sits at about two thirds of a full dose and a programme giving the full "
                "dose is charged UPWARD from it by the probit rather than at the published figure."),
    Charge("carboplatin with concurrent radiotherapy", Organ.GUT, Per.COURSE,
           _rate("grade3plus_gut_event_per_concurrent_course",
                 "probability of a grade 3 or worse gastrointestinal event over a course of "
                 "carboplatin given concurrently with radiotherapy",
                 ev.beta_from_count(6, 62), Grade.MEASURED,
                 sources=("19175716",), subject=("chemotherapy", "drug-harm"),
                 population="65 dogs on radiotherapy with concurrent carboplatin, 62 assessable",
                 note="Grade 3, 4 OR 5: one of the six events was fatal, so this count already "
                      "contains a death and the mortality ledger must not add the same dog twice."),
           dose_responsive=True, anchor_dose_fraction=0.67),
    Charge("temozolomide", Organ.LIVER, Per.CYCLE,
           _rate("temozolomide_dose_limiting_per_cycle",
                 "probability of a dose-limiting hepatic event per 5-day course at the canine "
                 "maximum tolerated dose",
                 ev.CLASS_AT_MTD_PER_CYCLE, Grade.DERIVED,
                 derivation="A canine 3+3 escalation in 33 dogs set the maximum tolerated dose at "
                            "150 mg/m2 over five days and found grade 3 hepatic toxicity and grade "
                            "4 thrombocytopenia dose-limiting at 160. The 3+3 rule declares a dose "
                            "tolerated at no more than one dose-limiting event in six, so the rate "
                            "AT the maximum tolerated dose is Beta(2,6) by the design, derived from "
                            "a canine trial rather than assumed from a class.",
                 sources=("32510792",),
                 population="33 dogs with advanced solid tumours on a canine dose-escalation trial",
                 note="Graded DERIVED and not CLASS ASSUMPTION because the escalation was run in "
                      "this species and the dose it fixed is the dose charged. The same posterior "
                      "arrives by two different routes and the grades are not interchangeable."),
           dose_responsive=True),
    Charge("temozolomide", Organ.MARROW, Per.CYCLE,
           _rate("temozolomide_dose_limiting_marrow_per_cycle",
                 "probability of a dose-limiting marrow event per 5-day course at the canine "
                 "maximum tolerated dose",
                 ev.CLASS_AT_MTD_PER_CYCLE, Grade.DERIVED,
                 derivation="Grade 4 thrombocytopenia was one of the two dose-limiting events in "
                            "the same canine escalation, so the marrow carries the same "
                            "design-derived posterior as the liver.",
                 sources=("32510792",),
                 population="33 dogs with advanced solid tumours on a canine dose-escalation trial"),
           dose_responsive=True),

    # ---- local measures -------------------------------------------------------------------------
    Charge("electrochemotherapy", Organ.MUCOSA, Per.SESSION,
           _rate("local_necrosis_per_electrochemotherapy_session",
                 "probability of a severe local reaction per session",
                 ev.CLASS_AT_MTD_PER_CYCLE, Grade.CLASS_ASSUMPTION,
                 sources=("32187017", "16432452"), subject=("this-disease", "electrochemotherapy"),
                 note="A class assumption. Four canine cohorts of this modality in this disease "
                      "report local control and survival and none publishes a graded local-toxicity "
                      "count, so there is no rate for the modality in this species; the charge is "
                      "the class at its tolerated dose. It is almost certainly too high, since the "
                      "published series describe the local reaction as expected and self-limiting, "
                      "and the direction is stated here rather than quietly assumed."),
           dose_responsive=False,
           note="Charged per session, median 1.5 sessions in this disease's largest cohort, 62% one "
                "and 7% three. Each session is also an anaesthetic episode and is charged there too."),
)


def charges_for(agent: str) -> tuple[Charge, ...]:
    found = tuple(c for c in CHARGES if c.agent == agent)
    if not found:
        raise ToxicityError(f"no charge is recorded for {agent!r}")
    return found


def agents() -> tuple[str, ...]:
    out: list[str] = []
    for c in CHARGES:
        if c.agent not in out:
            out.append(c.agent)
    return tuple(out)


# ---------------------------------------------------------------------------------------------
# A programme, and the gate.
# ---------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Given:
    """One agent as the programme actually gives it."""
    agent: str
    count: float
    """How many units of this charge's own denominator: operations, episodes, cycles, sessions."""
    dose_fraction: float = 1.0
    note: str = ""

    def __post_init__(self):
        if self.count < 0:
            raise ToxicityError(f"{self.agent}: a negative count is not a schedule")
        charges_for(self.agent)


@dataclass(frozen=True)
class Programme:
    name: str
    given: tuple[Given, ...]
    anaesthetics: int = 0
    """Total anaesthetic episodes the programme needs, counted once across every measure that needs
    one. Stated separately so that two measures cannot each forget it or each charge it twice."""
    note: str = ""

    def unit_counts(self) -> dict[str, float]:
        return {g.agent: g.count for g in self.given}


def draw_jointly(rng: np.random.Generator, n: int) -> dict[str, np.ndarray]:
    """The draws the kill term and the harm term must share.

    Returned rather than drawn inside the gate so the closure engine spends the SAME numbers: a
    programme scored with one bone-involvement draw for its radiation harm and another for its
    jaw-bone kill requirement is scoring a dog that does not exist.
    """
    involved = rng.random(n) < BONE_INVOLVED.draw(rng, n)
    return {
        "bone_involved": involved,
        "jaw_harm_multiple": np.where(involved, BONE_RAISES_JAW_HARM.draw(rng, n), 1.0),
    }


def repetitions(charge: Charge, given: Given) -> float:
    """How many times a charge's rate is incurred, which is NOT always the programme's count.

    CORRECTION, 2026-12-31. This function exists because the loop below multiplied EVERY charge by
    the programme's count, including the whole-course ones. A `Per.COURSE` rate is already the rate
    over the entire course of that agent, so multiplying it by four cycles charges the same events
    four times. The mast cell line found the same fault and measured what it costs: a 3.9% rate
    compounded into 22.4% and failed every programme it touched.

    It is load-bearing here. Carboplatin's marrow charge is the grade 3-4 neutropenia counted over a
    whole concurrent course of chemotherapy and radiation (Hume 2009, PMID 19175716, 12 of 58 dogs),
    and the programme gives four cycles, so the uncorrected loop charged it four times over. That is
    why this line's first gate run reported marrow load 0.84 at the trial's own dose; the true figure
    is a quarter of it, and WHICH ORGAN BINDS CHANGES as a result.

    A `Per.CYCLE` rate is per cycle and does scale. So do operations, anaesthetic episodes and local
    sessions, each of which is a fresh exposure with its own chance of the event.
    """
    if charge.per is Per.COURSE:
        return 1.0 if given.count > 0 else 0.0
    return given.count


def organ_loads(programme: Programme, rng: np.random.Generator, n: int = 100_000,
                shared: dict[str, np.ndarray] | None = None) -> dict[Organ, np.ndarray]:
    """Whole-course load per organ, in budget units, as draws."""
    shared = draw_jointly(rng, n) if shared is None else shared
    if len(shared["jaw_harm_multiple"]) != n:
        raise ToxicityError("the shared draws are a different size from this run")
    out: dict[Organ, np.ndarray] = {o: np.zeros(n) for o in Organ}
    for g in programme.given:
        for c in charges_for(g.agent):
            p = c.rate.draw(rng, n)
            if c.dose_responsive and g.dose_fraction != c.anchor_dose_fraction:
                p = _probit_dose_reduction(rng, n, p, g.dose_fraction / c.anchor_dose_fraction)
            if c.multiplied_by_bone_involvement > 1.0:
                p = np.clip(p * shared["jaw_harm_multiple"], 0.0, 1 - 1e-9)
            out[c.organ] = out[c.organ] + load(np.clip(p, 0.0, 1 - 1e-9)) * repetitions(c, g)
    if programme.anaesthetics:
        for c in charges_for("anaesthesia"):
            p = np.clip(c.rate.draw(rng, n), 0.0, 1 - 1e-9)
            out[c.organ] = out[c.organ] + load(p) * programme.anaesthetics
    return out


def gate(programme: Programme, rng: np.random.Generator | None = None, n: int = 100_000) -> dict:
    """Does the dog survive the programme, organ by organ, over the whole course?

    Reported as the share of the drawn space in which each organ stays inside its budget AND as the
    median load, because a share alone hides which organ is close to the line.
    """
    rng = np.random.default_rng(5) if rng is None else rng
    loads = organ_loads(programme, rng, n)
    per_organ = {}
    for organ, l in loads.items():
        if np.all(l == 0.0):
            continue
        per_organ[organ.name] = {
            "median_load": float(np.median(l)),
            "load_95th": float(np.quantile(l, 0.95)),
            "share_inside_budget": float(np.mean(l <= 1.0)),
            "median_chance_of_a_serious_event": float(probability_from_load(np.median(l))),
        }
    binding = max(per_organ, key=lambda k: per_organ[k]["median_load"]) if per_organ else None
    all_inside = np.ones(n, dtype=bool)
    for l in loads.values():
        all_inside &= l <= 1.0
    return {
        "programme": programme.name,
        "organs_charged": len(per_organ),
        "binding_organ": binding,
        "per_organ": per_organ,
        "share_where_every_organ_is_inside_budget": float(np.mean(all_inside)),
        "passes": bool(per_organ and all(v["median_load"] <= 1.0 for v in per_organ.values())),
        "budget_per_organ": BUDGET,
    }


def worst_organ(programme: Programme, rng: np.random.Generator | None = None, n: int = 50_000) -> tuple[str, float]:
    g = gate(programme, rng, n)
    return g["binding_organ"], g["per_organ"][g["binding_organ"]]["median_load"]


# ---------------------------------------------------------------------------------------------
# Proving the gate bites.
# ---------------------------------------------------------------------------------------------

SHOULD_FAIL = Programme(
    "everything at full dose for a year, which is what the gate exists to refuse",
    given=(
        Given("wide excision of the primary", 1),
        Given("radiotherapy 6 Gy x 6", 1),
        Given("caninised anti-PD-1 antibody", 1),
        Given("carboplatin with concurrent radiotherapy", 4),
        Given("temozolomide", 13),
        Given("electrochemotherapy", 3),
    ),
    anaesthetics=32,
    note="Thirteen cycles each of two cytotoxics is a year of continuous full-dose chemotherapy. No "
         "organ survives it, and a gate that passes this is not a gate.",
)


def verify_the_gate_bites(n: int = 50_000) -> dict:
    """A gate nobody has seen reject anything is a decoration. This runs the programme built to fail."""
    rng = np.random.default_rng(7)
    g = gate(SHOULD_FAIL, rng, n)
    return {
        "programme": g["programme"],
        "rejected": not g["passes"],
        "binding_organ": g["binding_organ"],
        "median_load_on_it": g["per_organ"][g["binding_organ"]]["median_load"],
        "share_where_every_organ_is_inside_budget": g["share_where_every_organ_is_inside_budget"],
    }


def coupling_changes_the_answer(n: int = 100_000) -> dict:
    """What the jaw coupling costs, measured rather than asserted.

    Scored twice: once with the bone-involvement draw shared between the harm charge and the kill
    requirement, and once with the harm charge taking its own independent draw. If the two agree the
    coupling is decoration; the figures below say by how much it does not.
    """
    rng = np.random.default_rng(13)
    programme = Programme("radiotherapy alone, to isolate the jaw",
                          given=(Given("radiotherapy 6 Gy x 6", 1),), anaesthetics=6)
    shared = draw_jointly(rng, n)
    coupled = organ_loads(programme, np.random.default_rng(13), n, shared)[Organ.JAW]
    independent = organ_loads(programme, np.random.default_rng(13), n,
                              draw_jointly(np.random.default_rng(99), n))[Organ.JAW]
    return {
        "share_of_dogs_with_bone_involvement": float(np.mean(shared["bone_involved"])),
        "median_jaw_load_in_a_dog_with_bone_involvement":
            float(np.median(coupled[shared["bone_involved"]])),
        "median_jaw_load_in_a_dog_without":
            float(np.median(coupled[~shared["bone_involved"]])),
        "ratio": float(np.median(coupled[shared["bone_involved"]]) /
                       np.median(coupled[~shared["bone_involved"]])),
        "independent_draw_median": float(np.median(independent)),
        "coupled_median": float(np.median(coupled)),
        "why_those_two_medians_agree":
            "They must, and their agreeing is not evidence against the coupling. Sharing a draw "
            "does not change the MARGINAL distribution of the jaw load, only its JOINT distribution "
            "with the kill requirement. A gate scored on its own therefore cannot show the defect, "
            "which is exactly why scoring the two side by side looks sound.",
        "what_this_means":
            "The jaw load splits by a factor of about two on a state that ALSO decides whether the "
            "jaw-bone tumour row needs killing. The closure engine therefore cannot score the "
            "hardest kill against the lightest harm; it has to spend one draw in both places.",
    }


def summary() -> dict:
    return {
        "budget_per_organ_over_the_whole_course": BUDGET,
        "organs": {o.name: o.value for o in Organ},
        "charges": len(CHARGES),
        "agents": agents(),
        "grades": {g.name: sum(1 for c in CHARGES if c.rate.grade is g) for g in Grade
                   if any(c.rate.grade is g for c in CHARGES)},
        "event_kinds": {k.name: sum(1 for c in CHARGES if c.rate.event_kind is k)
                        for k in EventKind if any(c.rate.event_kind is k for c in CHARGES)},
        "gate_bites": verify_the_gate_bites(),
        "coupling": coupling_changes_the_answer(),
    }
