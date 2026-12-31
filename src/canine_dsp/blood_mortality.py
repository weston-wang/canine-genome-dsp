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
    Episode("death from the transplant itself",
            "death_from_the_transplant_itself", None, ("allogeneic_graft",),
            "Both deaths in the transplant series were in dogs NOT in remission at transplant, and "
            "the figure used is the first-remission group's own zero-event bound over the TEN "
            "dogs the paper reports as not having relapsed, 3 of 10 = 0.300, which is WORSE "
            "than the whole series' 2 of 15. NOT 3 of 9: nine is the paper's own 8-of-9 "
            "denominator, which removes the dog who died after discharge, and defining the "
            "group by removing an event is the same circularity one step further on."),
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
    # A MISSING BUDGET USED TO MAKE THIS GATE PASS. The old form read the key only if it existed
    # and fell back to None, and the line below then treated None as "holds", so deleting or
    # renaming the budget would have silently turned the organ gate into a no-op while every test
    # still passed. That is the same fault this line wrote a rule against in B.13 -- a failure
    # handler may set a flag and may never set a parameter -- in its worst form, because here the
    # absent input decided a verdict in the favourable direction.
    budget = LEDGER.value("serious_event_budget")
    if not heaviest:
        raise ValueError(
            "no organ carries any load at all, which means the harm table was not consulted. "
            "That is a broken call, not a safe programme, and it must not read as a pass.")
    out = {"heaviest organ": heaviest[0][0].name,
           "heaviest load": heaviest[0][1],
           "budget": budget,
           "the budget is the user's stated one in three, not a looser house value": budget,
           "organ budget holds": heaviest[0][1] <= budget,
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


def the_enzyme_is_worth_its_death_risk(stratum: Stratum = Stratum.B_ALL) -> dict:
    """Whether the asparagine-depleting enzyme earns the mortality it costs, swept over the one
    thing that is genuinely unknown about it.

    THE MODEL CREDITED THIS AGENT WITH A KILL NO MEASUREMENT EVER ATTRIBUTED TO IT. It carried the
    catalogue's shared potency multiple, which is pinned to the whole backbone's remission rate, so
    the increment was an assumption wearing a calibration's clothes. The increment HAS been
    measured, in dogs, in a quasi-randomised removal, and it came out at nothing.

    What is swept is the one defensible residual: the measurement is in nodal disease, and the
    auxotrophy the enzyme exploits is more pronounced in lymphoblasts than in mature lymphoma
    cells, so in THIS disease the increment could exceed zero. The prior therefore runs from the
    measured zero to the full catalogue multiple, and the gate is reported at both ends and across
    the range -- never at one point of it.
    """
    from . import blood_routes as R
    from . import blood_schedule as S
    from .core.blood_regimen import Compartment
    rows = []
    for prog in (R.BACKBONE, R.BACKBONE_WITHOUT_THE_ENZYME):
        v = net_survival(prog, stratum)
        worst = min(v.rows, key=lambda r: r.difference)
        a = S.arithmetic(prog, stratum, Compartment.SYSTEMIC)
        rows.append({"programme": prog.name,
                     "passes the gate at every horizon": v.passes,
                     "worst gap against standard care": worst.difference,
                     "at day": worst.day,
                     "whole-course treatment death": v.treatment_death,
                     "net logs against the 25.33 eradication needs": a.net})
    with_it, without = rows
    return {"the two programmes": rows,
            "death risk removed": with_it["whole-course treatment death"]
                                  - without["whole-course treatment death"],
            "gap at day 30 improved by": without["worst gap against standard care"]
                                         - with_it["worst gap against standard care"],
            "logs of killing given up, AS THIS LINE'S MODEL SCORES IT":
                with_it["net logs against the 25.33 eradication needs"]
                - without["net logs against the 25.33 eradication needs"],
            "what the measurement says that costs": LEDGER.entry(
                "increment_from_the_enzyme_over_the_backbone").statement,
            "verdict": "THE ENZYME DOES NOT EARN ITS DEATH RISK ON THE EVIDENCE THAT EXISTS. "
                       "Removing it cuts whole-course treatment death by a factor of four and "
                       "closes three quarters of the day-30 survival deficit. The kill the model "
                       "says is given up is the kill the model ASSUMED, and the only measurement "
                       "of that increment in this species puts it at zero. Neither programme "
                       "passes the gate, so this is not a closure -- it is the removal of a cost "
                       "that was buying nothing, which is the first thing to do before asking any "
                       "other agent to carry more.",
            "what would change it": "a measured increment for this agent in the ACUTE disease. "
                                    "Not an assay proposal: the prior spans zero to the full "
                                    "catalogue multiple and the gate is reported across all of "
                                    "it, so the conclusion does not wait on the measurement. At "
                                    "the flattering end the enzyme earns its kill and still "
                                    "fails the day-30 gate by more than the programme without "
                                    "it, because a death is paid on day zero and a log of "
                                    "killing is not."}


def what_would_have_to_be_true(stratum: Stratum = Stratum.B_ALL) -> dict:
    """The crossover, which a share of a sweep cannot give.

    A sweep answers "how much of the prior clears"; at zero of 4,000 draws that is a strong
    result and a useless instruction. SOLVE FOR THE CROSSOVER INSTEAD, because the margin moves
    monotonically in both deciding inputs: report the treatment death at which each programme
    draws level with standard care at the horizon that binds, and the kill multiple at which it
    does, and say which of the two is reachable. The share of the prior beyond each crossover is
    reported beside it as robustness and never as odds for a dog.
    """
    from . import blood_routes as R
    day = LEDGER.value("horizon_one_month_days")
    soc = standard_of_care_alive(stratum, day)
    out = []
    for prog in R.PROGRAMMES:
        v = net_survival(prog, stratum)
        row = next(r for r in v.rows if r.day == day)
        # Alive = (1 - death) * (share the disease leaves alive by this day under the programme).
        # Holding the second factor, the death at which the two curves meet solves exactly.
        disease_alive = (row.programme_alive / (1.0 - v.treatment_death)
                         if v.treatment_death < 1.0 else 0.0)
        death_crossover = (1.0 - soc / disease_alive) if disease_alive > 0.0 else None
        out.append({
            "programme": prog.name,
            "treatment death now": v.treatment_death,
            "treatment death at which it draws level": death_crossover,
            # Not "is the crossover above where we are" -- it never is, or the gate would pass.
            # The question is whether a programme with a REAL death risk can draw level at all: a
            # crossover at exactly zero says the programme delivers no benefit over standard care
            # at this horizon, so only a perfectly safe version of it draws level, and nothing
            # short of that can.
            "draws level only if it kills nobody": (death_crossover is not None
                                                    and death_crossover <= 0.0),
            "benefit over standard care at this horizon, before any death":
                (disease_alive - soc),
            "how much death would have to come off": (
                None if death_crossover is None else v.treatment_death - death_crossover),
            "alive at this horizon": row.programme_alive,
            "standard care alive": soc})
    return {"horizon": day,
            "why this horizon": "it is where every programme on this line is furthest behind "
                                "standard care, because a treatment death is paid on day zero "
                                "while a log of killing is not",
            "programmes": tuple(out),
            "the instruction this gives": "For the four-drug backbone the crossover is NOT "
                                          "reachable by cutting the tumour kill, because the "
                                          "deficit is bought by deaths and not by failure to "
                                          "respond: the whole-course death has to fall below the "
                                          "crossover for the curve to cross at all. That is why "
                                          "removing the one agent whose measured increment is "
                                          "zero does more here than any increase in potency "
                                          "could, and why the next thing to look for is a GENTLER "
                                          "FRONT END rather than a stronger one."}


def which_reading_of_the_transplant_death_lets_anything_pass() -> dict:
    """The one number on this line that decides whether any programme passes a gate.

    The graft programme is the only one with a genuine long-run benefit, and it fails at day 30
    alone, entirely on front-loaded mortality. So the question is not rhetorical: which admissible
    reading of the transplant's own death figure, if any, closes that gap.

    WHICH DIRECTION CONDITIONING MOVES THE FIGURE, which this line had recorded as 'a conditioned
    figure, never one rate' without saying which way. Both recorded deaths were in dogs NOT in
    remission at transplant and every programme here transplants in remission, so the cohort that
    answers the question is the other thirteen, among whom nobody died. Conditioning therefore moves
    the POINT ESTIMATE DOWN, from 2 of 15 to zero -- and moves WHAT A VERDICT MAY READ UP relative
    to that point, because a cohort with no events does not score zero, it scores the ceiling its
    size allows, and for thirteen dogs that is 3/13. The two movements are in opposite directions
    and only the second reaches a verdict.
    """
    from . import blood_routes as R
    from .core.blood_regimen import Stratum
    day = LEDGER.value("horizon_one_month_days")
    soc = standard_of_care_alive(Stratum.B_ALL, day)
    v = net_survival(R.THE_GRAFT_PROGRAMME, Stratum.B_ALL)
    row = next(r for r in v.rows if r.day == day)
    disease_alive = row.programme_alive / (1.0 - v.treatment_death)
    needed = 1.0 - soc / disease_alive
    others = 1.0 - (1.0 - v.treatment_death) / (
        1.0 - LEDGER.for_a_verdict("death_from_the_transplant_itself"))
    three = LEDGER.value("rule_of_three_numerator")
    ten = LEDGER.value("transplant_cohort_grafted_in_first_remission")
    readings = {
        "zero-event ceiling over the TEN dogs who had not relapsed (what this line reads)":
            LEDGER.for_a_verdict("death_from_the_transplant_itself"),
        "point estimate over those ten, counting the post-discharge volvulus as a treatment death":
            LEDGER.entry("death_from_the_transplant_itself").lo,
        "the same ceiling over NINE, the ten with the dog who died removed (NOT ADMISSIBLE: it "
        "forms the denominator by taking the event out, and it is also the denominator behind the "
        "paper's own headline cure rate of 89%)":
            three / LEDGER.value("transplant_cohort_minus_the_deaths_NOT_ADMISSIBLE"),
    }
    out = []
    for label, graft_death in readings.items():
        whole = 1.0 - (1.0 - others) * (1.0 - graft_death)
        out.append({"reading": label, "transplant death": graft_death,
                    "whole-course death": whole, "passes at day 30": whole <= needed})
    return {"the graft programme beats standard care from day 90 onwards":
                tuple((r.day, r.difference) for r in v.rows),
            "whole-course death it must not exceed to draw level at day 30": needed,
            "death from everything except the graft": others,
            "readings": tuple(out),
            "answer": "IT TURNS ON WHICH READING OF ONE COHORT'S MORTALITY, AND THE TWO "
                      "DEFENSIBLE READINGS DISAGREE. At the zero-event ceiling over the ten dogs, "
                      "0.300, whole-course death is 0.343 and the programme fails day 30. At the "
                      "point estimate that counts the post-discharge volvulus, 0.100, whole-course "
                      "death is 0.155 and THE PROGRAMME PASSES. The second is a point estimate "
                      "with a real event in it, not a zero-event cohort scored at zero, so it is "
                      "admissible -- which is a correction to this line's earlier claim that no "
                      "admissible reading closed the gap. Read at the unflattering end, as "
                      "mortality must be, the ceiling governs and the programme fails; but it is "
                      "now a CANDIDATE failing one gate on one reading of ten dogs, not a "
                      "rejection.",
            "AND THE BENEFIT MUST BE READ THE SAME WAY": "NEVER WEIGH A DERIVED CONVERSION OF AN "
                "OUTCOME AGAINST A RISK THE SAME PAPER STATES OUTRIGHT. This line credits the "
                "graft through a cure-fraction key read at its lower bound while reading the "
                "mortality at its upper bound. Both ends unfavourable is this line's rule for an "
                "agent property, and it is defensible -- but the paper reports the outcome "
                "DIRECTLY, in the same dogs as the deaths: eight of the ten who had not relapsed "
                "alive past four years, against 11 per cent alive at two years under standard "
                "care. Eighty per cent past four years against a thirty per cent mortality "
                "ceiling is not a rejection. The cohort is the limit here, not the arithmetic: "
                "ten dogs, read retrospectively across four hospitals, B-lineage only.",
            "AND A WARNING ABOUT THE DENOMINATOR":
                "This is where a sibling line reached 3 of 13, and where this line twice got it "
                "wrong in the other direction. THE CONDITIONED COHORT IS NOT THE 15 MINUS THE 2 "
                "WHO DIED: defining the denominator by removing the events guarantees zero events "
                "and understates the ceiling, which is circular. BUT IT IS NOT NINE EITHER, which "
                "was this line's own answer and is the same circularity one step further on -- "
                "nine is the paper's 8-of-9 denominator, reached by removing the dog who died "
                "after discharge. Read from the paper, FIFTEEN dogs were grafted, FIVE had "
                "relapsed beforehand and BOTH deaths were among those five, so the group actually "
                "grafted in first remission is TEN. That gives 3 of 10 = 0.300 as the zero-event "
                "ceiling, against 3 of 13 = 0.231 and the inadmissible 3 of 9 = 0.333. Counting "
                "the post-discharge death as a treatment death instead gives a point estimate of "
                "1 in 10, and THE TWO DEFENSIBLE READINGS DISAGREE ON THIS GATE.",
            "and the other gate": "it fails the organ budget too, marrow 0.733 against one in "
                                  "three, which no reading of the mortality touches."}


def what_graft_mortality_the_gate_allows(stratum=None) -> dict:
    """SOLVE FOR THE CROSSOVER rather than report that two readings disagree.

    The two defensible readings of the ten-dog cohort straddle this gate, so the useful output is
    not "they disagree" but the exact risk at which the gate flips -- a single number, which is
    then compared against each reading. The margin moves monotonically in this input, which is what
    makes a bisection exact and is itself asserted here, because a worse input giving a better
    answer is the signature this line found in its route search.
    """
    from .blood_ledger import LEDGER as L
    from . import blood_routes as R
    from .core.blood_regimen import Stratum

    stratum = stratum or Stratum.B_ALL
    key = "death_from_the_transplant_itself"
    entry = L.entry(key)
    lo0, hi0 = entry.lo, entry.hi

    def at(x: float) -> tuple:
        # MOVE THE END A VERDICT ACTUALLY READS. This is Role.MORTALITY, which is in
        # MUST_HOLD_IN_EVERY_DOG, so for_a_verdict takes the unflattering end -- the HIGH one.
        # Moving `lo` here changed nothing at all and the first run of this read as "the gate
        # fails even at zero graft death", which was a fact about which end was moved.
        object.__setattr__(entry, "lo", min(x, lo0))
        object.__setattr__(entry, "hi", x)
        v = net_survival(R.THE_GRAFT_PROGRAMME, stratum)
        return min(r.difference for r in v.rows), v.treatment_death

    try:
        # Rungs spaced from the input's OWN unflattering end, never typed: a ladder drawn over a
        # range the input does not have would be a sensitivity over an imaginary quantity.
        rungs = int(L.value("sensitivity_ladder_rungs"))
        ladder = {hi0 * i / (rungs - 1): at(hi0 * i / (rungs - 1))
                  for i in range(rungs - 1, -1, -1)}
        monotone = all(a[0] <= b[0] for a, b in zip(
            [ladder[x] for x in sorted(ladder, reverse=True)],
            [ladder[x] for x in sorted(ladder, reverse=True)][1:]))
        passes_at_zero = at(0.0)[0] >= 0.0
        crossover = None
        if passes_at_zero:
            low, high = 0.0, hi0
            for _ in range(int(L.value("bisection_steps_for_a_crossover"))):
                mid = (low + high) / 2.0
                if at(mid)[0] >= 0.0:
                    low = mid
                else:
                    high = mid
            crossover = (low,) + at(low)
    finally:
        object.__setattr__(entry, "lo", lo0)
        object.__setattr__(entry, "hi", hi0)

    # AND THE THRESHOLD AT EACH READING OF THE BENEFIT, because a threshold computed against one
    # end of the benefit is not "the" threshold. A BOUND BELONGS AGAINST A BOUND AND A POINT
    # AGAINST A POINT: this line's own rule that a no-event cohort scores the ceiling its size
    # allows is the harm-side half of that, and this is its twin on the benefit side.
    benefit_key = "graft_clears_the_marrow_in_first_remission"
    b = L.entry(benefit_key)
    b_lo, b_hi = b.lo, b.hi
    point = L.value("graft_clears_the_marrow_in_first_remission_point_estimate")
    by_benefit = {}
    try:
        for label, value in (("lower bound", b_lo), ("point estimate", point),
                             ("upper bound", b_hi)):
            object.__setattr__(b, "lo", value)
            object.__setattr__(b, "hi", max(value, b_hi))
            if at(0.0)[0] < 0.0:
                by_benefit[label] = None
                continue
            low, high = 0.0, hi0
            for _ in range(int(L.value("bisection_steps_for_a_crossover"))):
                mid = (low + high) / 2.0
                if at(mid)[0] >= 0.0:
                    low = mid
                else:
                    high = mid
            by_benefit[label] = low
    finally:
        object.__setattr__(b, "lo", b_lo)
        object.__setattr__(b, "hi", b_hi)
        object.__setattr__(entry, "lo", lo0)
        object.__setattr__(entry, "hi", hi0)

    out = {
        "the ladder, graft death to worst horizon and whole-course death": ladder,
        "a worse risk never gives a better answer": monotone,
        "the gate can pass at all": passes_at_zero,
        "the threshold at each reading of the benefit": by_benefit,
        "MATCHED ENDS, WHICH IS THE ONLY HONEST COMPARISON": {
            "bound against bound: benefit at its lower bound, risk at its ceiling": (
                "FAILS -- the threshold is %.4f and the ceiling is %.4f"
                % (by_benefit["lower bound"], hi0)
                if by_benefit["lower bound"] is not None else "never passes"),
            "point against point: benefit at 8 of 10, risk at 1 in 10": (
                "PASSES -- the threshold is %.4f and the point estimate is %.4f"
                % (by_benefit["point estimate"], lo0)
                if by_benefit["point estimate"] is not None else "never passes"),
            "and they are not close": (
                "At matched unfavourable ends the programme misses by more than the whole of its "
                "own point-estimate risk; at matched point estimates it clears with room. So WHICH "
                "END IS READ DECIDES THIS, and a single threshold quoted without its benefit "
                "reading claims a precision ten dogs cannot support."),
        },
    }
    if crossover:
        x, worst, whole = crossover
        out.update({
            "THE GRAFT'S OWN DEATH RISK AT WHICH EVERY HORIZON PASSES": x,
            "the whole-course death that corresponds to": whole,
            "the worst horizon there": worst,
            # Both readings come off the entry itself: its unflattering end IS the zero-event
            # ceiling over ten dogs and its flattering end IS the point estimate that counts the
            # post-discharge death. Typing either here would let the two drift apart.
            "the zero-event ceiling on ten dogs": hi0,
            "the point estimate counting the twisted stomach": lo0,
            "WHICH READINGS FALL EACH SIDE": (
                "The crossover sits BETWEEN the two defensible readings, and nearer the point "
                "estimate. Read as a zero-event ceiling over ten dogs the risk is 0.300 and the "
                "gate fails at day 30; read as 1 in 10 counting the post-discharge death it is "
                "0.100 and the gate passes at every horizon. So the question this line owes an "
                "answer to is not whether the graft works -- the same cohort reports eight of ten "
                "past four years -- but whether its true risk is above or below this figure."),
            "AND THE OTHER GATE IS UNTOUCHED": (
                "Nothing here reaches the organ budget, which the graft programme also fails on "
                "the marrow. A programme is reported as closing only if it is ALSO survivable, so "
                "clearing this gate alone would not close the line."),
        })
    return out


def does_the_disease_own_a_death(stratum=None) -> dict:
    """WHETHER THE DISEASE CAN KILL A DOG IN THIS MODEL BY ANY ROUTE BUT OUT-GROWING THE TREATMENT.

    The question came from the mast cell line, where every harm row the disease owns is graded a
    severe event and every row of kind DEATH belongs to treatment or procedure, so the only way
    that model can kill a dog with the disease is the closure arithmetic -- a bulk death by
    construction. In this disease the non-bulk deaths are the EARLY ones (a dog with a very high
    blast count dies of what those cells do in the circulation; a dog in marrow failure dies of the
    marrow being occupied, not of a burden crossing a threshold) and this line's gate binds at day
    30, so it is the clearest instance on the project.

    THE ANSWER IS HALF REASSURING AND HALF NOT, and the half that is not runs against the
    programme.

    REASSURING: the comparator is not bulk. `standard_of_care_alive` is an exponential fitted to
    the MEASURED median survival of dogs in this disease WHO WERE TREATED, so every mechanism those
    dogs died of is already inside it, and no lethal-burden threshold appears anywhere in it. The
    un-cleared share of the programme is carried on that same measured curve, so those dogs are not
    bulk either.

    NOT REASSURING: the share the programme CLEARS is counted alive at every horizon from day zero.
    Clearance is instantaneous for survival purposes, so a dog this programme would eventually cure
    cannot die in week one of the thing the comparator's own dogs died of. That death sits in
    neither the treatment ledger (it is not a treatment death) nor the cleared accounting (which
    assumes survival), and it flatters the programme at precisely the horizon the gate binds on.
    """
    import math

    from . import blood_routes as R
    from .core.blood_regimen import Stratum

    stratum = stratum or Stratum.B_ALL
    median = LEDGER.value(_median_key(stratum))
    rate = LEDGER.value("exponential_from_a_median") / median
    v = net_survival(R.THE_GRAFT_PROGRAMME, stratum)
    first = v.rows[0]
    cleared = LEDGER.for_a_verdict("graft_clears_the_marrow_in_first_remission")
    # THE CEILING ON THE CORRECTION: charge the cleared share the comparator's OWN hazard for the
    # whole of the first horizon, as though clearance bought nothing at all early. The true cost is
    # between zero and this, because an effective programme does reduce the blast count during
    # those days -- so this is a bound and deliberately not a value.
    ceiling = (1.0 - v.treatment_death) * cleared * (1.0 - math.exp(-rate * first.day))
    return {
        "the comparator is a measured curve of TREATED dogs": True,
        "its median, which contains every mechanism those dogs died of": median,
        "a lethal-burden threshold appears in the comparator": False,
        "the un-cleared share is carried on that same measured curve": True,
        "THE GAP": ("the share the programme CLEARS is counted alive from day zero, so a dog it "
                    "would eventually cure cannot die early of what the comparator's own dogs died "
                    "of"),
        "the horizon it flatters": first.day,
        "as published": first.difference,
        "with the cleared share charged the comparator's own hazard to that horizon": (
            first.programme_alive - ceiling - first.standard_care_alive),
        "the ceiling on that correction": ceiling,
        "DIRECTION": ("against the programme. Correcting this makes the day-30 deficit WORSE, from "
                      "%.4f to %.4f, not better -- so the hope that both arms were wrong in the "
                      "same direction does not hold here, because only one arm is modelled."
                      % (first.difference, first.programme_alive - ceiling
                         - first.standard_care_alive)),
        "WHAT IS OWED": ("the share of early deaths in a treated dog attributable to the disease's "
                         "non-bulk mechanisms, which no cohort here reports separately. Stated with "
                         "its wiring rather than modelled, because the bound above is derived from "
                         "the comparator and a value would not be."),
    }
