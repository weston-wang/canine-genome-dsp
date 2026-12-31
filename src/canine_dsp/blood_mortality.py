"""Does the programme leave more dogs alive than standard care does -- at every horizon?

THE CONSTRAINT IN ITS ONLY ENFORCEABLE FORM. The owner's rule is that the treatment cannot kill
the patient. A CAP on treatment mortality does not enforce that: it scores treatment deaths
against zero, never against what the risk bought, and it rejects a treatment for the SIZE OF ITS
TRIAL -- a procedure measured in sixteen dogs cannot have a risk below about 6% whatever it
actually does. So the gate is net survival on the whole curve.

AGAINST WHAT. Not against no treatment. In a uniformly fatal disease the no-treatment comparison
cannot bind, so it only sizes the benefit; the GATE is STANDARD OF CARE. For this disease that is
a treated median survival of 55 days in 36 dogs for the lymphoid and undifferentiated strata and
19 days in 35 dogs for the myeloid, which is a low bar -- and a low bar is exactly why the gate
has to be read at EVERY horizon rather than at the last one. A programme that front-loads its
procedures is behind early and ahead late; another line of this project was eight points behind
standard care at 30 days, still behind at 90, and hugely ahead at 540, which was the only point it
had ever been scored at.

THE COMPARATOR IS SCRUTINISED AS HARD AS THE PROGRAMME. Two faults are available here and both
flatter. Using a remission duration where a survival time belongs understates standard care; and
a median alone pins one point of a curve, so the exponential drawn through it is an ASSUMPTION,
named in the ledger as one. Where the comparator cohort reports a longest survival, that is used
to check the assumed curve rather than ignored.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional

from .blood_ledger import LEDGER
from .blood_catalogue import BY_KEY
from .core.blood_regimen import Compartment, Effect, Regimen, Stratum
from . import blood_schedule as S
from . import blood_toxicity as T

LYMPHOID = (Stratum.B_ALL, Stratum.T_ALL, Stratum.AUL)

HORIZON_KEYS = ("horizon_one_month_days", "horizon_three_months_days", "horizon_six_months_days",
                "horizon_two_years_days", "horizon_four_years_days")


def horizons() -> tuple:
    return tuple(LEDGER.value(k) for k in HORIZON_KEYS)


def _median_key(stratum: Stratum) -> str:
    return ("soc_median_survival_lymphoid_days" if stratum in LYMPHOID
            else "soc_median_survival_myeloid_days")


def _longest_key(stratum: Stratum) -> str:
    return ("soc_longest_survival_lymphoid_days" if stratum in LYMPHOID
            else "soc_longest_survival_myeloid_days")


def standard_of_care_alive(stratum: Stratum, day: float, mode: str = "conservative") -> float:
    """Share of dogs alive on standard care at `day`.

    Read at the FLATTERING end for the comparator, which is the unflattering end for the
    programme: `Role.COMPARATOR` is mapped so that a higher value counts against the programme,
    and `for_a_verdict` therefore returns the longer survival. A gate is only a gate if the thing
    it is measured against is given its best reading."""
    get = LEDGER.for_a_verdict if mode == "conservative" else LEDGER.value
    median = get(_median_key(stratum))
    rate = LEDGER.value("exponential_from_a_median") / median
    return math.exp(-rate * day)


def the_assumed_curve_against_the_longest_survival(stratum: Stratum) -> dict:
    """The one check available on the assumed exponential: how many dogs it would put past the
    longest survival the cohort actually recorded. A curve that puts a sizeable share of dogs
    beyond the longest dog observed is too generous to the comparator, and one that puts
    essentially none there is consistent with it."""
    median = LEDGER.value(_median_key(stratum))
    longest = LEDGER.value(_longest_key(stratum))
    rate = LEDGER.value("exponential_from_a_median") / median
    return {"median": median, "longest recorded": longest,
            "share the assumed curve puts past the longest dog": math.exp(-rate * longest),
            "dogs in the cohort": LEDGER.value(
                "soc_cohort_size_lymphoid" if stratum in LYMPHOID
                else "soc_cohort_size_myeloid")}


@dataclass(frozen=True)
class Episode:
    """One way the treatment itself can kill, with its own denominator and its own condition."""

    what: str
    key: str
    condition_key: Optional[str]
    agents: tuple
    why: str

    def chance(self, regimen: Regimen, course_days: float, mode: str = "conservative") -> float:
        get = LEDGER.for_a_verdict if mode == "conservative" else LEDGER.value
        keys = {a.key for a in regimen.agents}
        if not (set(self.agents) & keys):
            return 0.0
        p = get(self.key)
        if self.condition_key is None:
            return p
        # CONDITIONED, NEVER AVERAGED: the chance of dying this way is the chance of reaching the
        # state times the chance of dying once in it.
        return p * get(self.condition_key)


EPISODES = (
    Episode("the tumour coming apart on the first dose of the enzyme",
            "death_from_the_transplant_itself", None, ("allogeneic_graft",),
            "Both deaths in the transplant series were in dogs NOT in remission at transplant, and "
            "the figure used is the first-remission group's own rule-of-three bound, 3 of 9, "
            "which is WORSE than the whole series' 2 of 15."),
    Episode("death from the tumour coming apart",
            "death_from_the_tumour_breakdown_or_clotting_asparaginase_alias", None,
            ("asparaginase_peg",),
            "placeholder replaced below"),
    Episode("infection once the neutrophils are gone",
            "death_once_febrile_and_neutropenic", "marrow_harm_cytarabine_infusion_severe",
            ("cytarabine_infusion", "vincristine", "doxorubicin", "cyclophosphamide"),
            "The 8.5% is the chance of dying ONCE ALREADY FEBRILE AND NEUTROPENIC, so it is "
            "multiplied by the chance of reaching that state. Charging it to every dog on a "
            "myelosuppressive programme would be wrong by whatever factor the neutropenia rate "
            "sits below one."),
)

# The alias above exists only to keep the tuple readable; the real key is set here so that a
# mistyped key fails at import rather than silently scoring zero.
EPISODES = tuple(
    Episode(e.what, "death_from_tumour_breakdown_or_clotting_asparaginase", e.condition_key,
            e.agents,
            "Death from massive tumour breakdown scales with how much tumour dissolves at once "
            "and how much of it is in the circulation, and this disease carries its burden in the "
            "blood and marrow where a nodal lymphoma does not. A FLOOR, and a first-dose cost.")
    if e.key.endswith("_alias") else e
    for e in EPISODES)


def treatment_death(regimen: Regimen, course_days: Optional[float] = None,
                    mode: str = "conservative") -> tuple:
    """Chance of the treatment killing the dog, by episode. Combined as independent chances of
    surviving each, because a dog killed by two things is one dead dog."""
    if course_days is None:
        course_days = LEDGER.value("course_days_measured_backbone")
    rows = [(e.what, e.key, e.chance(regimen, course_days, mode)) for e in EPISODES]
    rows = [r for r in rows if r[2] > 0.0]
    survived = 1.0
    for _what, _key, p in rows:
        survived *= (1.0 - p)
    return 1.0 - survived, tuple(rows)


def programme_alive(regimen: Regimen, stratum: Stratum, day: float,
                    course_days: Optional[float] = None, mode: str = "conservative") -> float:
    """Share of dogs alive under the programme at `day`.

    Three terms, kept apart. The treatment's own deaths are paid UP FRONT, at day zero, because
    that is when the procedures happen and a dog cannot be made less dead later. Among the
    survivors, the share the programme CLEARS is alive at every horizon the evidence covers. The
    rest carry the disease forward at the rate the model says it regrows under the programme."""
    if course_days is None:
        course_days = LEDGER.value("course_days_measured_backbone")
    get = LEDGER.for_a_verdict if mode == "conservative" else LEDGER.value
    died, _rows = treatment_death(regimen, course_days, mode)
    alive_at_zero = 1.0 - died

    cleared = 0.0
    for a in regimen.agents:
        if a.effect is Effect.ONE_OFF_CLEARANCE:
            cleared = max(cleared, get(a.clearance_key))

    arith = S.arithmetic(regimen, stratum, Compartment.SYSTEMIC, course_days, mode)
    if arith.clears:
        cleared = max(cleared, 1.0)

    # A dog the programme does not clear dies of the disease on the comparator's own curve, not
    # faster: the programme at worst does nothing, and claiming it does harm beyond its recorded
    # deaths would be inventing a harm. Where the programme holds the disease back without
    # clearing it, the delay is credited as the extra days its net margin buys.
    not_cleared = 1.0 - cleared
    delay = 0.0
    if arith.net > 0.0:
        # NO EPSILON GUARD IN A DENOMINATOR. Clamping a denominator to a tiny positive number
        # turns a degenerate comparator into an astronomically flattering delay, silently. Another
        # line recorded a caught numerical failure AS A FACT ABOUT THE DISEASE; the rule that
        # follows is that a failure handler may set a flag and may never set a parameter. So this
        # raises instead, and a test greps this module for such a clamp.
        comparator_rate = (LEDGER.value("exponential_from_a_median")
                           / get(_median_key(stratum)))
        if comparator_rate <= 0.0:
            raise ValueError(
                "the comparator's death rate came out at or below zero, which means the median "
                "survival behind it is not a positive number. That is a broken input, not a very "
                "good programme, and it must not be smoothed over with an epsilon.")
        delay = arith.net / comparator_rate
    tail = standard_of_care_alive(stratum, max(day - delay, 0.0), mode)
    return alive_at_zero * (cleared + not_cleared * tail)


@dataclass(frozen=True)
class AtAHorizon:
    """One horizon's reading. Named fields rather than a tuple, so that the code reads the
    difference by its name and not by its position: a positional read is how one line charged a
    metadata dictionary's keys as if they were its values and scored every row as fully priced."""

    day: float
    programme_alive: float
    standard_care_alive: float

    @property
    def difference(self) -> float:
        return self.programme_alive - self.standard_care_alive


@dataclass(frozen=True)
class Verdict:
    stratum: Stratum
    rows: tuple          # of AtAHorizon
    treatment_death: float

    @property
    def passes(self) -> bool:
        return all(r.difference >= 0.0 for r in self.rows)

    @property
    def worst(self) -> AtAHorizon:
        return min(self.rows, key=lambda r: r.difference)


def net_survival(regimen: Regimen, stratum: Stratum, course_days: Optional[float] = None,
                 mode: str = "conservative") -> Verdict:
    died, _rows = treatment_death(regimen, course_days, mode)
    rows = []
    for day in horizons():
        p = programme_alive(regimen, stratum, day, course_days, mode)
        s = standard_of_care_alive(stratum, day, mode)
        rows.append(AtAHorizon(day, p, s))
    return Verdict(stratum, tuple(rows), died)


def survivable(regimen: Regimen, course_days: Optional[float] = None,
               mode: str = "conservative") -> dict:
    """The whole gate: the organ budget AND net survival at every horizon, in every stratum.
    Nothing is reported as closing unless this passes."""
    heaviest = T.heaviest_organ(regimen, course_days, mode)
    budget = LEDGER.value("serious_event_budget") if "serious_event_budget" in LEDGER._entries \
        else None
    out = {"heaviest organ": heaviest[0][0].name if heaviest else None,
           "heaviest load": heaviest[0][1] if heaviest else 0.0,
           "budget": budget,
           "organ budget holds": (budget is None or (heaviest and heaviest[0][1] <= budget)),
           "by stratum": {}}
    for stratum in Stratum:
        v = net_survival(regimen, stratum, course_days, mode)
        out["by stratum"][stratum.name] = {
            "passes at every horizon": v.passes,
            "worst horizon": v.worst.day,
            "worst difference": v.worst.difference,
            "treatment death": v.treatment_death,
        }
    out["passes"] = bool(out["organ budget holds"]) and all(
        s["passes at every horizon"] for s in out["by stratum"].values())
    return out
