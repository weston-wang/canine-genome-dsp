"""Treatment mortality as a term in the same calculation as the tumour.

WHY THIS REPLACES A CAP

The line had no mortality term at all, and the first proposal was a cap: reject any programme whose
whole-course treatment mortality exceeds some percentage. Wes rejected that, and he was right twice
over.

    "isn't the whole point about finding a treatment to keep the patient from mortality"
    "I thought I set a constraint that the treatment can't kill the patient, also that 20% chance is
     a generalization right? Shouldn't our constraint catch it"

A cap compares treatment mortality with nothing. It therefore rejects a treatment for the size of its
trial rather than for its effect, and it cannot say the one thing that matters, which is whether the
dog is more likely to be alive with the programme than without it. The constraint that CAN be
enforced is NET SURVIVAL:

    a programme fails if it kills more dogs than the disease would.

And the 20% was a cohort average. Carried as one number it is the flat-prior error again, in the
mortality term this time: it ignores how many anaesthetic episodes a particular programme needs, which
procedures are in it, and the fact that the published surgical cohort contains dogs sicker than one
selected for this programme. Every component below is a distribution with its own denominator.

WHAT THE COMPARATOR IS, which is the whole gate

Against DOING NOTHING the constraint cannot bind in a uniformly fatal disease. The spleen line proved
it by construction: a programme killing four dogs in five still beat no treatment, because no
treatment is nearly always fatal. So the pass/fail comparator is STANDARD OF CARE and no treatment is
reported alongside as the MAGNITUDE of what is bought.

    standard of care   median 44 days, 95% CI 17 to 97, in 27 dogs with central-nervous-system
                       histiocytic sarcoma given DEFINITIVE treatment, defined by that paper as
                       surgical resection, radiation treatment or lomustine in any combination
                       (PMID 31919895). This is the strongest honest version of conventional care in
                       the right dogs: same disease, same site, treated exactly as standard of care
                       treats it. For primary (non-disseminated) disease alone the arm reads 43 days,
                       95% CI 5 to 127.
    no treatment       median 5 days, 95% CI 3 to 22, in 36 dogs from the same cohort given
                       palliative treatment only, which that paper defines as anti-inflammatories,
                       corticosteroids, antiepileptics or analgesia alone. Concordant with median 3
                       days in 19 dogs with this disease in the central nervous system
                       (PMID 25711602).

A COHORT THAT HAD TO BE THROWN OUT, and it is the one that would have made the gate HARDER

The record carried 568 days from 16 dogs with histiocytic sarcoma on local therapy plus adjuvant
lomustine (PMID 19453368). Those are the WRONG DOGS: that cohort is LOCALIZED, overwhelmingly
non-central-nervous-system disease, where local therapy is curative in intent and the failure mode is
distant spread. The 102-dog central-nervous-system cohort treated on that same protocol reports a
maximum documented survival under eight months, in a dog with a primary intracranial tumour treated
with surgery and lomustine, and only 8 of 96 dogs surviving past four months (PMID 31919895). So 568
days is not attainable at this site on this protocol. Dropping it makes this gate EASIER to pass,
which is the direction an exclusion must be justified hardest in; the justification is the site, and
it is the published cohort definition, not a judgement.

A FIGURE THAT WAS ALSO THE WRONG DOGS, in the other direction

The untreated arm previously ran to 69 days, from 51 dogs with primary brain tumours of five
histological types on palliative care (PMID 23276095), where supratentorial tumours reached 178 days.
Those are mostly meningiomas and gliomas, which do far better than this disease. Replacing it with the
palliative arm of the right cohort LOWERS the untreated comparator and therefore RAISES the reported
magnitude, which flatters the programme. It is kept anyway because it is the right dogs, and the gate
no longer rests on that comparator at all.

"""

from __future__ import annotations

import math
import random
import re

from . import presentation


def _ci_from(measurement, fallback: tuple[float, float]) -> tuple[float, float]:
    """Read the confidence interval out of the anchor's own source string, so the interval and the
    median cannot drift apart. The fallback is asserted equal, never silently substituted: a default
    that quietly replaces a read is how a figure stops being read while every guard still passes."""
    found = re.search(r"95% CI (\d+)-(\d+)", measurement.source)
    assert found, f"the anchor's source must carry its interval: {measurement.source!r}"
    interval = (float(found.group(1)), float(found.group(2)))
    assert interval == fallback, (
        f"the anchor's interval {interval} disagrees with the one this module used {fallback}; "
        "that is a real disagreement between two copies and must be resolved at the anchor")
    return interval
from dataclasses import dataclass, field

HORIZON_DAYS = 365.0

#: The gate is evaluated at EVERY one of these, not at one endpoint. A dog killed during induction is
#: not redeemed by a better one-year number, and this programme's mortality is front-loaded (the
#: operation and the whole radiation course are paid inside the first month) while its survival
#: benefit is back-loaded. An endpoint-only gate is therefore the one test this programme would find
#: easiest to pass, so it is not the test used.
TIME_GRID_DAYS = (30.0, 60.0, 90.0, 180.0, 365.0, 3650.0)
#: 3,650 days was ADDED on 2026-12-31. Until then the grid stopped at one year, so the gate Wes's
#: ten-year bar is supposed to pass had never been evaluated at his horizon at all, and every "the
#: gate passes at every horizon" statement on this line was a statement about the first twelve months.

#: How long a dog whose disease is only HELD stays alive, in days. A hold removes logs while the drug
#: is given and the tumour climbs back through exactly those logs when the budget forces the course to
#: stop, so the figure is the dosing window times (1 + margin/bar). The value here is the BEST row on
#: the line, computed in ten_year_horizon rather than typed: 8.14 years at the periarticular site in a
#: responder at no resistance. Using the best row is deliberately generous to the programme.
HELD_ONLY_SURVIVAL_DAYS = 8.14 * 365.0

#: The grid as it was before Wes's bar was added, kept for the questions that are genuinely ABOUT the
#: early curve. Mortality is front-loaded, so within a year the EARLIEST horizon binds, which is the
#: finding this line relayed to the others. At ten years the binding is of a different kind: both arms
#: are at zero under a holding programme, so the worst point is the latest and the comparison is
#: degenerate rather than informative. Keeping the two grids apart is what lets both facts be true.
WITHIN_A_YEAR_GRID: tuple[float, ...] = (30.0, 60.0, 90.0, 180.0, 365.0)

#: Median survival with PALLIATIVE care only, days: the magnitude comparator, not the gate.
#: READ FROM presentation, NOT RE-STATED. presentation's own docstring says the presentation "is
#: defined ONCE, here, and everything else in the restructured package reads it from here rather than
#: restating it" -- AND THESE TWO COMPARATORS WERE RESTATED HERE, while presentation's copies were
#: read by nothing but their own test. A docstring asserting singularity is not singularity, and this
#: is the second place on the branch where one was wrong tonight. Checking it also found that
#: presentation attached the COHORT's n (102) to the DEFINITIVE ARM's median, whose own n is 27.
UNTREATED_MEDIAN_DAYS = _ci_from(presentation.MEDIAN_SURVIVAL_PALLIATIVE, (3.0, 22.0))

#: Median survival under STANDARD OF CARE, days: the pass/fail comparator. Log-uniform over the
#: published confidence interval of the definitive arm, same cohort, same site, same disease. That
#: arm's own surgical and anaesthetic deaths are already inside its survival curve, so charging this
#: programme's mortality against it is not a double charge.
STANDARD_OF_CARE_MEDIAN_DAYS = _ci_from(presentation.MEDIAN_SURVIVAL_DEFINITIVE, (17.0, 97.0))
STANDARD_OF_CARE_SOURCE = (
    "27 dogs with central-nervous-system histiocytic sarcoma given definitive treatment (surgery, "
    "radiation or lomustine in any combination), median 44 days, 95% CI 17-97 (PMID 31919895)"
)


# ---------------------------------------------------------------------------- mortality components

@dataclass(frozen=True)
class Episode:
    """One source of treatment mortality, with its own denominator."""

    name: str
    deaths: int
    cohort: int
    #: How many times the programme incurs it. Anaesthesia is per episode; a procedure is per course.
    times: int = 1
    #: Multiplier range on the published rate, for case selection or severity. 1.0 means carry it as
    #: published. Below 1.0 says the published cohort is sicker than the dog being treated, and the
    #: reason must be in `conditioning`.
    conditioning: tuple[float, float] = (1.0, 1.0)
    why: str = ""
    source: str = ""
    #: The day by which this episode's risk has been paid in full. Nothing is charged before it, which
    #: is conservative at every earlier checkpoint. This is what makes the gate a curve, not a point.
    paid_by_day: float = 365.0
    #: "dog" or "human". A harm table must sum the same KIND of event in the same KIND of subject; see
    #: HARM_TABLE_CATEGORY_AUDIT.
    species: str = "dog"
    #: Whether the published cohort stratifies in a way that lets the otherwise-healthy patient model
    #: be DERIVED: "published", "published, not separable", or "none".
    stratified: str = "none"


def _beta(rng: random.Random, k: float, n: float) -> float:
    """Jeffreys posterior mean draw for a rate, by gamma ratio. Works at k = 0."""
    a, b = k + 0.5, n - k + 0.5
    x = rng.gammavariate(a, 1.0)
    y = rng.gammavariate(b, 1.0)
    return x / (x + y)


#: WHAT EVERY EPISODE ROW BELOW STATES AND WHAT THE MODEL CONSUMES ARE NOT THE SAME NUMBER, and the
#: difference is here rather than buried in each row. A row states a published numerator over a
#: published denominator, such as 21 of 160. What `treatment_death` consumes is a draw from the
#: JEFFREYS POSTERIOR on that pair, Beta(k+0.5, n-k+0.5), multiplied by the row's own `conditioning`
#: range. The posterior matters most where the numerator is zero: 0 of 24 does not enter as 0, it
#: enters with a mean near 2%, which OVER-charges a drug with no attributable death anywhere. Each
#: row's `conditioning` states its own multiplier and why.
#: The programme of record: resection, then a fractionated radiation course, then the drug phase with
#: one sonication per drug cycle. Anaesthesia is counted ONCE PER EPISODE and the surgical figure is
#: NOT double-charged with it, because a 30-day post-operative death rate already contains the
#: anaesthetic death for that episode.
PROGRAMME_AS_IT_READ_WITH_THE_ULTRASOUND = (
    Episode(
        "craniotomy, 30-day death", 21, 160, times=1, conditioning=(1.0, 1.5),
        paid_by_day=30.0, species="dog", stratified="none",
        why="THE PATIENT MODEL BUYS NOTHING HERE, and the earlier 0.5 discount is withdrawn. Wes set "
            "the patient as otherwise healthy, which strips the excess from unrelated ill health and "
            "KEEPS whatever the tumour itself causes. The only risk factors this cohort publishes are "
            "abnormal preoperative neurological findings and a suboccipital approach. Abnormal "
            "neurological findings in a dog with an intracranial mass ARE the tumour, so they stay. "
            "The paper stratifies by nothing else: no physical-status grade, no comorbidity count, no "
            "age-related organ disease. There is therefore no published stratification from which an "
            "otherwise-healthy rate could be derived, and halving the rate would have been a "
            "discount, not a derivation. "
            "THE COHORT CHECK RUNS THE OTHER WAY. These are dogs with suspected primary intracranial "
            "masses, predominantly gliomas and meningiomas. This disease at this site is "
            "characteristically extra-axial with broad meningeal contact AND parenchymal involvement "
            "together (PMID 31919895), which is not an easier resection than a glioma. So the "
            "conditioning range now runs from the published rate to one and a half times it. The one "
            "fact pulling the other way is that this was a single pair of surgeons at a veterinary "
            "teaching hospital, which is a best-case operator; that is why the range starts at the "
            "published rate rather than above it.",
        source="160 dogs after cytoreductive surgery for suspected primary intracranial masses, 21 "
               "deaths within 30 days, 11 during hospitalisation and 10 after discharge "
               "(PMID 30668253)"),
    Episode(
        "anaesthesia, per radiation fraction", 0, 0, times=10, conditioning=(1.0, 1.0),
        paid_by_day=30.0, species="dog", stratified="published, not separable",
        why="A fractionated course needs one anaesthetic episode per fraction in a dog, and a "
            "ten-fraction course is delivered inside the first month, which is why the whole of it is "
            "charged at the earliest checkpoint. This is the contributor a single cohort percentage "
            "misses entirely, because it scales with the SCHEDULE rather than with the drugs.",
        source="rate drawn from the anaesthetic range below, not from a cohort of its own"),
    Episode(
        "anaesthesia, per sonication", 0, 0, times=6, conditioning=(1.0, 1.0),
        paid_by_day=180.0, species="dog", stratified="published, not separable",
        why="One barrier opening per drug cycle, as the coupling constraint requires, spread across "
            "the drug phase.",
        source="rate drawn from the anaesthetic range below"),
    Episode(
        "radiation course", 0, 57, times=1, paid_by_day=180.0, species="dog", stratified="none",
        why="A randomised controlled trial, and the only randomised denominator anywhere in this "
            "ledger. Mild transient acute or early-delayed effects in 5 dogs; severe late effects "
            "were not seen. Charged at the late-effect horizon rather than at the first checkpoint.",
        source="57 dogs with primary intracranial neoplasia randomised between two protocols "
               "(PMID 35775129)"),
    Episode(
        "barrier opening, no implant", 0, 10, times=1, paid_by_day=180.0, species="dog",
        stratified="none",
        why="Half-brain opening, single or repeated weekly. One adverse event resolved within 24 "
            "hours; follow-up imaging showed no tissue damage.",
        source="10 aged beagles (PMID 28912896)"),
    Episode(
        "mebendazole", 0, 24, times=1, paid_by_day=365.0, species="human", stratified="none",
        why="CATEGORY ERROR, FOUND AND LABELLED RATHER THAN QUIETLY FIXED: this is a count of deaths "
            "in 24 HUMANS being summed into a table of canine treatment mortality. It is at least the "
            "right kind of event (an attributable death, counted over a dosing course) and the "
            "numerator is zero, so the magnitude is not wrong in the dangerous direction: the "
            "Jeffreys posterior on 0 of 24 gives a mean near 2%, which OVER-charges a drug with no "
            "attributable death anywhere. The number is therefore left as it stands and the species "
            "mismatch is carried on the record, because correcting it could only lower the charge.",
        source="24 patients in the human glioma phase 1 (PMID 33506200)"),
    Episode(
        "checkpoint antibody", 0, 41, times=1, paid_by_day=365.0, species="dog", stratified="none",
        why="No grade 5 event in either canine study; the one grade 4 was an exacerbation of a "
            "pre-existing low platelet count from an earlier drug.",
        source="41 dogs across two canine studies"),
)

#: TWO CORRECTIONS TO THE LEDGER, BOTH OWED AND BOTH IN CODE RATHER THAN IN PROSE, and they pull in
#: OPPOSITE directions, which is why neither could be left for the other.
#: (1) THE ULTRASOUND SESSIONS BUY NOTHING AND WERE STILL CHARGED. The route audit took the barrier
#: opening's gain away (it was applied every day to an oral daily drug while six sessions are paid and
#: the barrier reseals in about an hour), so the two episodes it brings are harm charged to an agent
#: the programme no longer gives. brain_end_to_end named them; the ledger itself still carried them,
#: so every consumer of the ledger charged them. They leave here.
#: (2) THE ANAESTHETIC COUNT WAS FOR ONE FIELD WHEN THE PROGRAMME NOW PAYS FOR THREE. Ten fractions
#: was the lesion bed alone; the brain programme gives the bed (10), a whole-brain field (5, 6 or 10)
#: and the spine (10). A dog is anaesthetised once per fraction, so the count follows the plan.
#: Correction (1) lowers the charge and (2) raises it. Reported together and at every plan.
FRACTIONS_BY_PART = {"lesion bed": 10, "whole brain": 6, "spine": 10}
ANAESTHETIC_EPISODES_WERE_COUNTED_FOR = "the lesion bed alone"


#: THE SPINE RIDES ALONG, AND IT IS COMPUTED RATHER THAN PARKED. Whether the spine can be treated in
#: the same anaesthetic as a brain fraction was derived from machine specifications and anatomy in
#: `one_anaesthetic_or_two` rather than left waiting on a canine craniospinal report: the time under
#: comes out at 34-60 minutes against a 45-90 minute episode, and the whole target shares one episode
#: in 90% of the swept space on a helical machine and 99% on a C-arm machine with two isocentres. So
#: the spine's ten fractions ride with ten of the sixteen brain fractions and the count is 16, not 26.
#: The share is robustness over the inputs; the dominant unknown is the anaesthetic tolerance.
SPINE_SHARES_THE_SESSION = True


def radiation_anaesthesia(whole_brain_sessions: int = 6,
                          spine_shares_the_session: bool = SPINE_SHARES_THE_SESSION) -> Episode:
    """One anaesthetic episode per fraction, counted over every field the programme gives."""
    times = FRACTIONS_BY_PART["lesion bed"] + whole_brain_sessions
    if not spine_shares_the_session:
        times += FRACTIONS_BY_PART["spine"]
    return Episode(
        "anaesthesia, per radiation fraction", 0, 0, times=times, conditioning=(1.0, 1.0),
        paid_by_day=30.0, species="dog", stratified="published, not separable",
        why="A dog is anaesthetised once per fraction, and this programme gives three fields: the "
            f"lesion bed ({FRACTIONS_BY_PART['lesion bed']}), the whole brain "
            f"({whole_brain_sessions}) and the spine ({FRACTIONS_BY_PART['spine']}), the last of "
            "which rides in the same episode as a brain fraction where the derived session time "
            "allows, which it does across most of the swept space. The count was "
            f"previously {FRACTIONS_BY_PART['lesion bed']}, which was "
            f"{ANAESTHETIC_EPISODES_WERE_COUNTED_FOR}: an undercharge left behind when the two wider "
            "fields were added. This is the contributor a single cohort percentage misses entirely, "
            "because it scales with the SCHEDULE rather than with the drugs.",
        source="rate drawn from the anaesthetic range below, not from a cohort of its own")


#: Agents the programme no longer gives. Their harm leaves with them; nothing they were credited with
#: is left behind either, because the audit had already taken their gain away.
NO_LONGER_GIVEN = ("anaesthesia, per sonication", "barrier opening, no implant")

PROGRAMME_OF_RECORD = tuple(
    radiation_anaesthesia() if e.name == "anaesthesia, per radiation fraction" else e
    for e in PROGRAMME_AS_IT_READ_WITH_THE_ULTRASOUND if e.name not in NO_LONGER_GIVEN)


HARM_TABLE_CATEGORY_AUDIT = {
    "the_test": "every row must be (a) a DEATH, (b) ATTRIBUTABLE to that episode, (c) in a DOG, and "
        "(d) counted over a denominator of subjects who actually had that episode. Wrong magnitude is "
        "the easy error to catch; wrong KIND of event is the one that survives a reference check, "
        "because the citation is real and on topic.",
    "rows_that_pass_all_four": (
        "craniotomy, radiation course, barrier opening, checkpoint antibody, both anaesthesia rows"),
    "rows_that_fail": {
        "mebendazole": "fails (c): 24 humans, not dogs. Kept at its published value because the "
            "numerator is zero and the posterior over-charges; see that row's note.",
    },
    "rows_that_are_not_counts_at_all": {
        "marizomib": "no attributable mortality exists and none can be constructed, because its "
            "phase 3 ADDED the drug to an existing regimen rather than comparing it alone. Swept, "
            "not counted; see MARIZOMIB_UNRESOLVABLE.",
    },
    "what_is_NOT_in_this_table_and_must_not_be": "any grade 3 or grade 4 organ event. Those belong to "
        "the toxicity budget in core/survivable.py and are a different kind of harm; summing a "
        "non-fatal organ event into a mortality table is the same category error one step further on.",
}

#: Per-anaesthetic-episode death rate. THE ONE ROW WHERE THE PATIENT MODEL CAN BE DERIVED, because
#: this cohort publishes its own stratification by physical status:
#:     0.05%  (95% CI 0.04-0.07)  dogs graded healthy, physical status 1 to 2
#:     0.17%  (95% CI 0.14-0.19)  all 98,036 dogs
#:     1.33%  (95% CI 1.07-1.60)  dogs graded sick, physical status 3 to 5
#: Deriving it: "otherwise healthy" strips the excess from unrelated ill health and keeps what the
#: tumour itself causes. A dog with an intracranial mass and neurological signs is not graded healthy
#: by this scheme however good the rest of it is: an intracranial mass IS systemic disease that is a
#: constant threat to life, which is the definition of grade 3. So the healthy 0.05% is NOT the floor,
#: and the patient model does not move this row down to it. What the model WOULD strip is the share of
#: the sick band contributed by grades 4 and 5, where the grade comes from organ failure unrelated to
#: the tumour. The paper pools 3 to 5 and does not separate them, so that share cannot be derived:
#: the band is kept whole and the range runs from the all-dogs rate to the full sick-band rate.
ANAESTHETIC_RATE_RANGE = (0.0017, 0.0133)
#: WHAT THE MODEL CONSUMES: a LOG-UNIFORM draw across this range, not the range's midpoint and not
#: a uniform draw, because the ends are an order of magnitude apart and a uniform draw over them
#: would put most of its mass near the sick end. The ends are the published grade-stratified rates
#: themselves; no rate between them is published, which is why the draw is over the interval rather
#: than from a posterior.
ANAESTHETIC_SOURCE = "98,036 dogs, stratified by physical status (PMID 18466167)"

#: Marizomib has no attributable mortality and cannot acquire one: its phase 3 added it to an existing
#: regimen rather than comparing it alone, so no death in that trial is attributable to it. Carried as
#: an explicit unknown rather than as a zero.
MARIZOMIB_UNRESOLVABLE = (
    "749 patients randomised, marizomib added to an existing regimen rather than compared alone, so "
    "no attributable mortality exists even in the full text (PMID 38502052). Swept over the range a "
    "single agent's own contribution could have rather than entered as zero."
)
MARIZOMIB_RATE_RANGE = (0.0, 0.02)


def treatment_death(episodes=PROGRAMME_OF_RECORD, rng: random.Random | None = None,
                    include_marizomib: bool = True, horizon: float = HORIZON_DAYS) -> float:
    """One draw of the probability that the treatment has killed the dog BY `horizon`.

    An episode is charged in full once its `paid_by_day` has passed and not at all before. That is
    conservative at every earlier checkpoint in the sense that matters here: it never credits the
    programme with a death it has not yet paid, and it never defers one it has.
    """
    rng = rng or random.Random()
    survive = 1.0
    anaesthetic = math.exp(rng.uniform(math.log(ANAESTHETIC_RATE_RANGE[0]),
                                       math.log(ANAESTHETIC_RATE_RANGE[1])))
    for e in episodes:
        if e.cohort == 0:                      # drawn from the anaesthetic range
            p = anaesthetic
        else:
            p = _beta(rng, e.deaths, e.cohort) * rng.uniform(*e.conditioning)
        if e.paid_by_day <= horizon:
            survive *= (1.0 - p) ** e.times
    if include_marizomib and horizon >= HORIZON_DAYS:
        survive *= 1.0 - rng.uniform(*MARIZOMIB_RATE_RANGE)
    return 1.0 - survive


def _exponential_median(rng: random.Random, span: tuple[float, float]) -> float:
    lo, hi = span
    return math.exp(rng.uniform(math.log(lo), math.log(hi)))


def untreated_survival(rng: random.Random, horizon: float = HORIZON_DAYS) -> float:
    """Probability the dog is alive at the horizon with palliative care only."""
    return 0.5 ** (horizon / _exponential_median(rng, UNTREATED_MEDIAN_DAYS))


def standard_of_care_survival(rng: random.Random, horizon: float = HORIZON_DAYS) -> float:
    """Probability the dog is alive at the horizon under conventional definitive treatment.

    This curve already contains conventional care's OWN surgical and anaesthetic deaths, because it is
    an observed survival curve in dogs who received that care. So comparing this programme's
    mortality-adjusted survival against it charges this programme's procedures against a comparator
    that has already paid for its own.
    """
    return 0.5 ** (horizon / _exponential_median(rng, STANDARD_OF_CARE_MEDIAN_DAYS))


# ---------------------------------------------------------------------------------------- the gate

@dataclass(frozen=True)
class NetSurvival:
    """One horizon's comparison. The GATE is against standard of care; no treatment is the MAGNITUDE."""

    programme: str
    horizon_days: float
    alive_under_the_programme: float
    alive_under_standard_of_care: float
    alive_under_no_treatment: float
    treatment_death: float
    disease_control: float
    episodes: int

    @property
    def gain(self) -> float:
        """What the programme buys over DOING NOTHING. Reported, never gated on."""
        return self.alive_under_the_programme - self.alive_under_no_treatment

    @property
    def gain_over_standard_of_care(self) -> float:
        return self.alive_under_the_programme - self.alive_under_standard_of_care

    @property
    def passes(self) -> bool:
        """Wes's constraint, against the comparator that can actually reject something."""
        return self.gain_over_standard_of_care > 0.0


@dataclass(frozen=True)
class NetSurvivalCurve:
    """The gate across time. A dog killed during induction is not redeemed by a better one-year number."""

    programme: str
    points: tuple[NetSurvival, ...]

    @property
    def passes(self) -> bool:
        return all(p.passes for p in self.points)

    @property
    def failing_horizons(self) -> tuple[float, ...]:
        return tuple(p.horizon_days for p in self.points if not p.passes)

    @property
    def worst(self) -> NetSurvival:
        return min(self.points, key=lambda p: p.gain_over_standard_of_care)


def score(programme: str, control_share: float, episodes=PROGRAMME_OF_RECORD,
          n: int = 20_000, seed: int = 7, include_marizomib: bool = True,
          horizon: float = HORIZON_DAYS, clears: bool = False,
          held_only_survival_days: float = HELD_ONLY_SURVIVAL_DAYS) -> NetSurvival:
    """Net survival at ONE horizon for a programme whose disease control is `control_share`.

    `control_share` is the probability that this dog's disease is controlled by the programme. A dog
    whose disease is not controlled is treated as dying of the disease on the palliative schedule,
    which is conservative: partial control buys some time.

    IT IS NOT THE SWEPT SHARE, and an earlier version of this docstring said that it was. See
    WHAT_CONTROL_SHARE_IS_NOT: the swept share is a statement about our uncertainty in the inputs, not
    about how often a dog is cured, and substituting one for the other is the same category error this
    module audits its harm table for.
    """
    rng = random.Random(seed)
    alive_p = alive_s = alive_n = death = 0.0
    for _ in range(n):
        d = treatment_death(episodes, rng, include_marizomib, horizon)
        s_none = untreated_survival(rng, horizon)
        s_soc = standard_of_care_survival(rng, horizon)
        controlled = rng.random() < control_share
        # A CONTROLLED DOG IS NOT IMMORTAL. Until 2026-12-31 this branch contributed 1.0 at every
        # horizon, which is right at thirty days and wrong at ten years: disease control on this line
        # is a HOLDING statement, the toxicity budget forces the course to stop, and anything merely
        # held resumes when it stops. `clears` is False by default because this line's endpoint gate
        # credits NO cytotoxic readout, so its default clearing count is zero.
        if controlled:
            s_controlled = 1.0 if (clears or horizon <= held_only_survival_days) else 0.0
        else:
            s_controlled = s_none
        alive_p += (1.0 - d) * s_controlled
        alive_s += s_soc
        alive_n += s_none
        death += d
    return NetSurvival(programme, horizon, alive_p / n, alive_s / n, alive_n / n, death / n,
                       control_share, sum(e.times for e in episodes))


def score_curve(programme: str, control_share: float, episodes=PROGRAMME_OF_RECORD,
                n: int = 20_000, seed: int = 7, include_marizomib: bool = True,
                grid: tuple[float, ...] = TIME_GRID_DAYS, clears: bool = False) -> NetSurvivalCurve:
    """The gate as it is actually enforced: at every point on `grid`, against standard of care."""
    return NetSurvivalCurve(programme, tuple(
        score(programme, control_share, episodes, n, seed, include_marizomib, h, clears)
        for h in grid))


def holding_against_clearing_at_wes_s_bar(n: int = 8_000) -> dict:
    """The gate read at ten years under both readings, which is the comparison Wes asked for.

    HOLDING is the default and it is what this line's marks mean; CLEARING is shown beside it to say
    what the endpoint question is worth in survival rather than in counts.
    """
    held = score("disease held, not cleared", 1.0, n=n, clears=False, horizon=3650.0)
    cleared = score("disease cleared", 1.0, n=n, clears=True, horizon=3650.0)
    return {
        "alive_at_ten_years_if_the_programme_only_HOLDS": round(held.alive_under_the_programme, 4),
        "alive_at_ten_years_if_the_programme_CLEARS": round(cleared.alive_under_the_programme, 4),
        "alive_at_ten_years_under_standard_of_care": round(held.alive_under_standard_of_care, 4),
        "holding_passes_the_gate_at_ten_years": held.passes,
        "clearing_passes_the_gate_at_ten_years": cleared.passes,
        "what_the_endpoint_question_is_worth": round(
            cleared.alive_under_the_programme - held.alive_under_the_programme, 4),
        "note": (
            "HOLDING FAILS THE GATE AT TEN YEARS, and it fails it in the starkest possible way: no "
            "dog is alive under either arm, so there is no gain to have. I had written the opposite "
            "here before running it, on the reasoning that a near-zero comparator is easy to beat; "
            "the arithmetic says a near-zero comparator cannot be beaten by a programme that is also "
            "zero. CLEARING gives 0.692, which is simply one minus this programme's whole-course "
            "treatment mortality: once the disease is gone the only thing left to kill the dog is "
            "the treatment. So the entire distance between this line and Wes's bar is the endpoint "
            "question, worth 0.692 of a dog, and none of it is potency."),
    }


#: A programme built to FAIL the gate, so that the gate can be shown to bite. Nothing about it is
#: clinically proposed: it is the same procedural burden with no effective agent behind it, which is
#: exactly the shape a cap would wave through and net survival must not.
PROCEDURE_HEAVY_NO_AGENT = tuple(
    e for e in PROGRAMME_OF_RECORD if e.name.startswith(("craniotomy", "anaesthesia", "barrier"))
)


def the_gate_bites(n: int = 20_000) -> dict:
    """Proof that the term is consulted, that the comparator matters, and that a bad programme fails."""
    good = score_curve("programme of record", 1.0, n=n, grid=WITHIN_A_YEAR_GRID)
    at_ten_years = score("programme of record at Wes's bar", 1.0, n=n, horizon=3650.0)
    bad = score_curve("the same procedures with no effective agent", 0.0,
                      episodes=PROCEDURE_HEAVY_NO_AGENT, n=n, include_marizomib=False,
                      grid=WITHIN_A_YEAR_GRID)
    none = score("mortality term switched off", 1.0, episodes=(), n=n, include_marizomib=False)
    with_term = score("programme of record", 1.0, n=n)
    return {
        "programme_of_record_passes_at_every_horizon_within_a_year": good.passes,
        "programme_of_record_passes_at_ten_years": at_ten_years.passes,
        "why_the_two_differ": (
            "Within a year the programme is ahead of standard of care at every point. At ten years "
            "it is not, because a HELD disease resumes when the budget forces the course to stop and "
            "both arms are at zero by then. Both statements are true and the second is the one Wes "
            "asked for."),
        "programme_of_record_worst_horizon_days": good.worst.horizon_days,
        "programme_of_record_worst_gain_over_standard_of_care": round(
            good.worst.gain_over_standard_of_care, 4),
        "procedure_heavy_no_agent_passes": bad.passes,
        "procedure_heavy_no_agent_failing_horizons": bad.failing_horizons,
        "procedure_heavy_no_agent_worst_gain_over_standard_of_care": round(
            bad.worst.gain_over_standard_of_care, 4),
        "that_bad_programme_against_NO_TREATMENT_too": round(bad.worst.gain, 4),
        "with_the_mortality_term_removed": round(none.alive_under_the_programme, 4),
        "with_the_mortality_term_present": round(with_term.alive_under_the_programme, 4),
        "the_term_is_read": none.alive_under_the_programme > with_term.alive_under_the_programme,
    }


def the_curve_shape_priced_rather_than_assumed(n: int = 6_000) -> dict:
    """The comparator is built by turning a MEDIAN into an exponential curve. That is a SHAPE, and on
    another line of this project an assumed functional form was the deciding input of a whole row, so it
    is priced here rather than left as the one unexamined premise of the gate.

    Weibull pinned to the SAME median, S(t) = 0.5 ** ((t/m)**k), with k = 1 the exponential in use. k < 1
    is decreasing hazard (deaths front-loaded, responders persist); k > 1 is increasing hazard.
    """
    original = (standard_of_care_survival, untreated_survival)

    def shaped(k: float):
        def soc(rng, horizon: float = HORIZON_DAYS) -> float:
            return 0.5 ** ((horizon / _exponential_median(rng, STANDARD_OF_CARE_MEDIAN_DAYS)) ** k)

        def none(rng, horizon: float = HORIZON_DAYS) -> float:
            return 0.5 ** ((horizon / _exponential_median(rng, UNTREATED_MEDIAN_DAYS)) ** k)

        return soc, none

    rows: dict[float, dict] = {}
    globals_ = globals()
    try:
        for k in (0.5, 0.7, 1.0, 1.5, 2.0, 3.0):
            globals_["standard_of_care_survival"], globals_["untreated_survival"] = shaped(k)
            curve = score_curve("programme of record", 1.0, n=n,
                                grid=(30.0, 60.0, 90.0, 180.0, 365.0))
            rows[k] = {"passes": curve.passes,
                       "worst_horizon_days": curve.worst.horizon_days,
                       "worst_gain": round(curve.worst.gain_over_standard_of_care, 4)}
    finally:
        globals_["standard_of_care_survival"], globals_["untreated_survival"] = original

    return {
        "*** THE VERDICT SURVIVES EVERY SHAPE, WHICH IS A PROOF OVER A RANGE AND NOT A SWEPT SHARE ***": (
            f"The gate passes within a year at every k from 0.5 to 3.0. The margin at the binding "
            f"horizon falls monotonically from {rows[0.5]['worst_gain']} to {rows[3.0]['worst_gain']} "
            f"and never reaches zero, and THE BINDING HORIZON STAYS DAY THIRTY THROUGHOUT -- so the "
            "shape moves the size of the margin and not which point decides. A conclusion that holds "
            "at every value in a range does not need the value inside it."),

        "*** THE EXPONENTIAL SITS IN THE MIDDLE OF THE RANGE, NOT AT AN END ***": (
            "So calling it conservative would be as wrong as calling it generous, which is the exact "
            "form of another line's finding on its own assumed curve. Nothing on this record bounds k: "
            "the published interval is a confidence interval on the MEDIAN, not on individual survival, "
            "so it says nothing about the hazard's shape. The honest statement is that the premise is "
            "unsourced and the verdict does not depend on it."),

        "*** THE EXPOSURE IS ONE-SIDED, WHICH IS WHY THE MARGIN IS MONOTONE ***": (
            "At full disease control the programme's survival inside the held-only window is "
            "(1 - treatment death) x 1 and carries NO shape term at all, while the comparator carries "
            "one. So the shape only ever moves the comparator, and the two arms are not protected "
            "against it together. Worth knowing before anyone reads the monotonicity as reassurance: "
            "it is monotone BECAUSE only one side moves."),

        "AND_I_NEARLY_REPORTED_AN_ESTIMATE_INSTEAD": (
            "Subtracting the shape's effect on a point median by hand gave a margin of about 0.079 at "
            "k = 2; RE-RUNNING THE GATE GIVES 0.1412. The estimate was wrong because the median is "
            "itself drawn log-uniformly over its interval, so the transform does not move the sampled "
            "survival the way a point calculation says. A by-hand subtraction is not a re-run, and the "
            "difference here was nearly twofold in the direction that would have looked alarming."),

        "the_rows": rows,
    }


def the_comparator_is_the_whole_gate(n: int = 8_000) -> dict:
    """Why no treatment cannot be the gate, on this line's own numbers rather than borrowed ones.

    The spleen line showed this with a programme that killed four dogs in five and still beat doing
    nothing. That construction does NOT reproduce here, and the reason is worth recording: with zero
    disease control a programme is worse than nothing BY CONSTRUCTION, because it inherits the
    palliative survival curve and then subtracts its own mortality. So the demonstration has to be
    made properly, by finding the BAND of disease control that no treatment waves through and
    standard of care rejects.
    """
    lo_none = lo_soc = None
    for i in range(0, 101):
        c = i / 100.0
        curve = score_curve(f"control {c:.2f}", c, n=n, grid=WITHIN_A_YEAR_GRID)
        if lo_none is None and all(p.gain > 0.0 for p in curve.points):
            lo_none = c
        if lo_soc is None and curve.passes:
            lo_soc = c
        if lo_none is not None and lo_soc is not None:
            break
    return {
        "lowest_disease_control_that_beats_no_treatment_at_every_horizon": lo_none,
        "lowest_disease_control_that_beats_standard_of_care_at_every_horizon": lo_soc,
        "the_band_only_the_standard_of_care_gate_rejects": (lo_none, lo_soc),
        "why": "palliative survival in this disease has a median of 5 days (95% CI 3-22), so a "
               "programme needs very little real control to beat it once the dog survives the "
               "procedures. Standard of care has a median of 44 days (95% CI 17-97, PMID 31919895) in the same "
               "cohort, and the programme's mortality is paid inside the first month, so the early "
               "checkpoints are where a weak programme is caught.",
        "binding_horizon": "30 days, for every control share in the band",
    }


def debulking_on_its_own_terms(n: int = 20_000) -> dict:
    """Does the operation pass the test it is held to, counted on its own?

    This is the question a cap could not ask. Surgery carries the largest single mortality in the
    programme AND produces the growth bar everything else is measured against, so a cap set below its
    rate does not select a safer programme, it selects one with no computed closure at all.
    """
    with_surgery = score("with debulking", 1.0, n=n)
    without = score("without debulking", 1.0, n=n,
                    episodes=tuple(e for e in PROGRAMME_OF_RECORD
                                   if not e.name.startswith("craniotomy")))
    return {
        "treatment_death_with_debulking": round(with_surgery.treatment_death, 4),
        "treatment_death_without": round(without.treatment_death, 4),
        "cost_of_the_operation_in_treatment_deaths": round(
            with_surgery.treatment_death - without.treatment_death, 4),
        "but_the_growth_bar_without_it": "the 0.055/day bar is measured in dogs who HAD the "
            "operation; without it the bar moves toward the untreated 0.19/day at which the hardest "
            "ledger row already opens, so removing the operation does not leave the rest of the "
            "programme intact",
        "net_survival_gain_with_debulking": round(with_surgery.gain, 4),
    }


WHY_A_CAP_WAS_THE_WRONG_SHAPE = {
    "what_a_cap_compares": "the treatment's mortality with a number somebody picked",
    "what_this_compares": "the probability the dog is alive with the programme against the "
        "probability without it",
    "the_failure_a_cap_has": "it rejects a treatment for the SIZE OF ITS TRIAL. With denominators of "
        "10 and 24 the upper bound on this programme's mortality cannot fall below about 57% whatever "
        "the drugs do, so a cap read off an upper bound rejects every programme, and a cap read off a "
        "point estimate ignores the schedule entirely.",
    "the_failure_a_single_percentage_has": "20% is a cohort average. It does not move when the "
        "schedule adds ten anaesthetic episodes, and it does not move when the dog is selected more "
        "carefully than the published cohort. Both of those are the whole question.",
}


WHAT_CONTROL_SHARE_IS_NOT = {
    "the_error": "using the Monte Carlo sweep's closure share as the probability a dog's disease is "
        "controlled. Those are different quantities. The sweep share is EPISTEMIC: it is the fraction "
        "of OUR uncertainty about parameters in which the model can demonstrate closure. The gate "
        "needs an ALEATORY probability: how often a treated dog's disease is actually controlled. A "
        "model that was certain of every parameter would report a sweep share of 1.0 and would still "
        "say nothing about how many dogs are cured.",
    "why_it_matters_here": "the two readings land on opposite sides of the gate. The line's own "
        "reporting convention is the discrete one: at the central estimate every enumerated route "
        "closes at every brain site, which reads as control 1.0 and clears the gate with 0.2066 at "
        "the binding 30-day checkpoint. The pessimistic reading, in which every draw where closure "
        "cannot be DEMONSTRATED is counted as a dog whose disease is not controlled, puts the share "
        "at 0.242 for the obtainable-today programme on the occupancy sweep, which is below the 0.72 "
        "this gate requires and therefore FAILS.",
    "what_this_module_does_about_it": "it refuses to pick. score() takes the control share as an "
        "argument and the_comparator_is_the_whole_gate() reports the THRESHOLD, so the result is "
        "stated as a requirement on disease control rather than as a verdict resting on a number the "
        "model does not have. No calibrated per-dog control probability exists on this line, and "
        "inventing one would be the flat-prior error in the efficacy term.",
    "what_would_supply_one": "a survival curve for this programme in dogs, which by definition does "
        "not exist for a programme not yet run; or an explicit prior over cure fraction, which would "
        "have to be argued rather than read off the sweep.",
}


def whole_course_before_and_after(n: int = 40_000, seed: int = 11) -> dict:
    """Whole-course treatment mortality before and after the otherwise-healthy patient model.

    The point of reporting both is that the model moved the figure UP, not down. Wes set the patient
    as otherwise healthy, which in the usual direction of travel lowers every mortality. Derived
    rather than applied as a discount it did the opposite here, because the only discount previously
    taken on the largest row (halving the surgical rate for case selection) turned out to rest on a
    stratification the cohort does not publish, while the one stratification that IS published
    (physical status, for anaesthesia) puts this dog in the sick band and not the healthy one.
    """
    before = tuple(
        Episode(e.name, e.deaths, e.cohort, e.times,
                (0.5, 1.0) if e.name.startswith("craniotomy") else e.conditioning,
                e.why, e.source, e.paid_by_day, e.species, e.stratified)
        for e in PROGRAMME_OF_RECORD)
    rng_a, rng_b = random.Random(seed), random.Random(seed)
    a = sum(treatment_death(before, rng_a) for _ in range(n)) / n
    b = sum(treatment_death(PROGRAMME_OF_RECORD, rng_b) for _ in range(n)) / n
    rows = {}
    for e in PROGRAMME_OF_RECORD:
        r = random.Random(seed)
        rows[e.name] = round(sum(treatment_death((e,), r, include_marizomib=False)
                                 for _ in range(n)) / n, 4)
    return {
        "whole_course_before_the_patient_model": round(a, 4),
        "whole_course_after_the_patient_model": round(b, 4),
        "direction": "UP" if b > a else "DOWN",
        "per_row_contribution": rows,
        "rows_resting_on_a_PUBLISHED_stratification": [
            e.name for e in PROGRAMME_OF_RECORD if e.stratified.startswith("published")],
        "rows_resting_on_OUR_assumption": [
            e.name for e in PROGRAMME_OF_RECORD if e.stratified == "none"],
        "note": "no row rests on an assumed stratification, because where a cohort publishes none the "
                "unadjusted rate is kept. The otherwise-healthy model is therefore DERIVED on one row "
                "(anaesthesia, to the sick band and not to the healthy rate) and declined on the "
                "rest.",
    }


#: WES'S RULING, 2026-12-31: "dont look at age as part of this, im saying that shouldnt be a factor in
#: our search from the getgo". Drawn in code rather than left to judgement, in the form the soft tissue
#: and oral lines settled on.
AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH: dict[str, str] = {
    "barred": (
        "Bounding what a cure is worth by how long the dog would otherwise live; ranking or dropping "
        "a stratum because its dogs are old; and any sentence of the form 'the dog could not live "
        "that long anyway', however well sourced. THE FORM TEST: a qualification that says the dog "
        "has less life than the horizon is barred; one that says a figure lies beyond the range the "
        "curve was fitted to is a statement about the DATA and is required."),
    "untouched": (
        "Treatment mortality and the toxicity budget, which are about what the therapy does to the "
        "animal rather than what the animal had left. Wes's standing rule that the therapy cannot "
        "kill the patient is unaffected, and the 0.692-if-it-clears figure is one minus this "
        "programme's whole-course treatment mortality, which is on the right side of that line."),
    "the_comparator_was_checked_too": (
        "From the soft tissue line: removing age from the SEARCH is not removing it from a COMPETING "
        "RISK, and stripping it out would charge every death in the comparator series to the cancer, "
        "flattering doing nothing. This line's comparator is a MEASURED survival curve in 27 dogs "
        "(PMID 31919895), not an age-adjusted construction, so there is nothing to strip and nothing "
        "to restore."),
    "no_exclusion_here_rests_on_a_lifespan": (
        "Checked by search rather than asserted. The one record that argued from age was log_kill's "
        "HORIZON wording, which is read by nothing and is now superseded and quoted beside its "
        "replacement. No closure, exclusion or ordering on this line has a lifespan-derived reason "
        "anywhere in its justification, so unlike the soft tissue line there is no load-bearing "
        "instance to withdraw. The 8.14-year best row is arithmetic about the dosing window and "
        "stands on its own."),
    "not_quotable_for": (
        "Excluding an agent, ordering the states, or deciding what is worth doing."),
}
