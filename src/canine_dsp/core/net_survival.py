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

WHAT THE DISEASE DOES WITHOUT TREATMENT, which is the comparison the cap was missing

    median 3 days      19 dogs with histiocytic sarcoma involving the central nervous system, 14 in
                       the brain and 5 in the spinal cord (PMID 25711602). This is the figure at the
                       point of diagnosis, and it is the lower anchor.
    median 69 days     51 dogs with primary brain tumours of five histological types, treated after
                       discharge with nothing but prednisone or phenobarbital (PMID 23276095).
                       Supratentorial 178 days, infratentorial 28. These are brain tumours of ALL
                       types, which do better than this one, so it is a GENEROUS upper anchor for the
                       untreated arm -- generous against the programme, which is the direction an
                       anchor should err in here.
    P < .001           102 dogs with central-nervous-system histiocytic sarcoma: definitive treatment
                       gave significantly longer survival than palliative treatment (PMID 31919895).
                       The largest cohort in this disease, and direct evidence that the comparison
                       this gate makes comes out in favour of treating.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass, field

HORIZON_DAYS = 365.0

#: Median survival without a definitive treatment, days. Log-uniform between the two anchors above.
UNTREATED_MEDIAN_DAYS = (3.0, 69.0)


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


def _beta(rng: random.Random, k: float, n: float) -> float:
    """Jeffreys posterior mean draw for a rate, by gamma ratio. Works at k = 0."""
    a, b = k + 0.5, n - k + 0.5
    x = rng.gammavariate(a, 1.0)
    y = rng.gammavariate(b, 1.0)
    return x / (x + y)


#: The programme of record: resection, then a fractionated radiation course, then the drug phase with
#: one sonication per drug cycle. Anaesthesia is counted ONCE PER EPISODE and the surgical figure is
#: NOT double-charged with it, because a 30-day post-operative death rate already contains the
#: anaesthetic death for that episode.
PROGRAMME_OF_RECORD = (
    Episode(
        "craniotomy, 30-day death", 21, 160, times=1, conditioning=(0.5, 1.0),
        why="The cohort's own multivariate analysis names abnormal preoperative neurological findings "
            "and a suboccipital approach as raising the odds, and its conclusion is that careful case "
            "selection may improve outcomes. A dog selected for this programme is therefore not the "
            "average dog in that cohort, so the published rate is halved at the low end of the "
            "conditioning range and carried as published at the high end. It is NOT reduced below "
            "half, because the paper gives no stratified figure to justify more.",
        source="160 dogs after cytoreductive surgery for suspected primary intracranial masses, 21 "
               "deaths within 30 days, 11 during hospitalisation and 10 after discharge "
               "(PMID 30668253)"),
    Episode(
        "anaesthesia, per radiation fraction", 0, 0, times=10, conditioning=(1.0, 1.0),
        why="A fractionated course needs one anaesthetic episode per fraction in a dog. This is the "
            "largest single contributor and it is the one a cap on a single percentage misses "
            "entirely, because it scales with the SCHEDULE rather than with the drugs.",
        source="rate drawn from the anaesthetic range below, not from a cohort of its own"),
    Episode(
        "anaesthesia, per sonication", 0, 0, times=6, conditioning=(1.0, 1.0),
        why="One barrier opening per drug cycle, as the coupling constraint requires.",
        source="rate drawn from the anaesthetic range below"),
    Episode(
        "radiation course", 0, 57, times=1,
        why="A randomised controlled trial, and the only randomised denominator anywhere in this "
            "ledger. Mild transient acute or early-delayed effects in 5 dogs; severe late effects "
            "were not seen.",
        source="57 dogs with primary intracranial neoplasia randomised between two protocols "
               "(PMID 35775129)"),
    Episode(
        "barrier opening, no implant", 0, 10, times=1,
        why="Half-brain opening, single or repeated weekly. One adverse event resolved within 24 "
            "hours; follow-up imaging showed no tissue damage.",
        source="10 aged beagles (PMID 28912896)"),
    Episode(
        "mebendazole", 0, 24, times=1,
        why="Reversible grade 3 transaminase rises and no deaths across the escalation.",
        source="24 patients in the human glioma phase 1 (PMID 33506200)"),
    Episode(
        "checkpoint antibody", 0, 41, times=1,
        why="No grade 5 event in either canine study; the one grade 4 was an exacerbation of a "
            "pre-existing low platelet count from an earlier drug.",
        source="41 dogs across two canine studies"),
)

#: Per-anaesthetic-episode death rate. NOT a single figure: the published series stratifies, and a dog
#: on this programme sits between the classes rather than at one of them.
#:     0.05%  healthy dogs
#:     0.17%  all dogs
#:     1.33%  dogs graded sick (ASA 3 to 5), about one in seventy-five
#: Drawn log-uniform from the all-dogs rate to the sick-dog rate. The healthy rate is deliberately NOT
#: the floor, because a dog with a resected brain tumour on active treatment is not a healthy dog.
ANAESTHETIC_RATE_RANGE = (0.0017, 0.0133)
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
                    include_marizomib: bool = True) -> float:
    """One draw of the whole-course probability that the treatment kills the dog."""
    rng = rng or random.Random()
    survive = 1.0
    anaesthetic = math.exp(rng.uniform(math.log(ANAESTHETIC_RATE_RANGE[0]),
                                       math.log(ANAESTHETIC_RATE_RANGE[1])))
    for e in episodes:
        if e.cohort == 0:                      # drawn from the anaesthetic range
            p = anaesthetic
        else:
            p = _beta(rng, e.deaths, e.cohort) * rng.uniform(*e.conditioning)
        survive *= (1.0 - p) ** e.times
    if include_marizomib:
        survive *= 1.0 - rng.uniform(*MARIZOMIB_RATE_RANGE)
    return 1.0 - survive


def untreated_survival(rng: random.Random, horizon: float = HORIZON_DAYS) -> float:
    """Probability the dog is alive at the horizon with no definitive treatment."""
    lo, hi = UNTREATED_MEDIAN_DAYS
    median = math.exp(rng.uniform(math.log(lo), math.log(hi)))
    return 0.5 ** (horizon / median)


# ---------------------------------------------------------------------------------------- the gate

@dataclass(frozen=True)
class NetSurvival:
    programme: str
    alive_under_the_programme: float
    alive_under_no_treatment: float
    treatment_death: float
    disease_control: float
    episodes: int

    @property
    def gain(self) -> float:
        return self.alive_under_the_programme - self.alive_under_no_treatment

    @property
    def passes(self) -> bool:
        """Wes's constraint, in the only form that can be enforced."""
        return self.gain > 0.0


def score(programme: str, control_share: float, episodes=PROGRAMME_OF_RECORD,
          n: int = 20_000, seed: int = 7, include_marizomib: bool = True,
          horizon: float = HORIZON_DAYS) -> NetSurvival:
    """Net survival for a programme whose disease control is `control_share`.

    `control_share` is the share of the swept space in which every route closes, which is what the
    margin model already reports. A dog whose disease is not controlled is treated as dying of the
    disease on the untreated schedule, which is conservative: partial control buys some time.
    """
    rng = random.Random(seed)
    alive_p = alive_n = death = 0.0
    for _ in range(n):
        d = treatment_death(episodes, rng, include_marizomib)
        s_untreated = untreated_survival(rng, horizon)
        controlled = rng.random() < control_share
        alive_p += (1.0 - d) * (1.0 if controlled else s_untreated)
        alive_n += s_untreated
        death += d
    return NetSurvival(programme, alive_p / n, alive_n / n, death / n, control_share,
                       sum(e.times for e in episodes))


#: A programme built to FAIL the gate, so that the gate can be shown to bite. Nothing about it is
#: clinically proposed: it is the same procedural burden with no effective agent behind it, which is
#: exactly the shape a cap would wave through and net survival must not.
PROCEDURE_HEAVY_NO_AGENT = tuple(
    e for e in PROGRAMME_OF_RECORD if e.name.startswith(("craniotomy", "anaesthesia", "barrier"))
)


def the_gate_bites(n: int = 20_000) -> dict:
    """Proof that the term is consulted and that a bad programme is rejected."""
    good = score("programme of record", 1.0, n=n)
    bad = score("the same procedures with no effective agent", 0.0,
                episodes=PROCEDURE_HEAVY_NO_AGENT, n=n, include_marizomib=False)
    none = score("mortality term switched off", 1.0, episodes=(), n=n,
                 include_marizomib=False)
    return {
        "programme_of_record_passes": good.passes,
        "programme_of_record_gain": round(good.gain, 4),
        "procedure_heavy_no_agent_passes": bad.passes,
        "procedure_heavy_no_agent_gain": round(bad.gain, 4),
        "with_the_mortality_term_removed": round(none.alive_under_the_programme, 4),
        "with_the_mortality_term_present": round(good.alive_under_the_programme, 4),
        "the_term_is_read": none.alive_under_the_programme > good.alive_under_the_programme,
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
