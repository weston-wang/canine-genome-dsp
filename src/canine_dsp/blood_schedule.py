"""How long each agent is actually given, and what that adds up to.

THE FAULT THIS MODULE EXISTS TO FIX. Every rate in this line is a kill PER DAY, and the route
tables multiplied it by the whole course. Three of the four backbone drugs are not given every
day -- the anthracycline is given every third week and stops for good at a cumulative dose, the
vinca and the alkylating agent are weekly -- so crediting each with a kill on every day of a
course is crediting a drug for days on which nothing was administered. Another line found the
same thing from the opposite end and over-stated one agent elevenfold.

WHAT IS AND IS NOT DOUBLE COUNTING, because the obvious repair is wrong. The potency multiple on
this line was CALIBRATED against remission rates measured in dogs given these drugs on exactly
these protocols (blood_calibration.py). A rate fitted to a whole-course outcome is already
schedule-averaged: shrinking it again by a duty cycle would charge the schedule twice and would
break the fit it was pinned by. So for an agent that appears in a calibration anchor, running at
its rate across the course is EARNED, and this module says which agents those are. What is never
earned is:

  * a kill credited beyond the end of the course,
  * a kill credited beyond an agent's own CUMULATIVE CAP, after which the harm figure in the
    ledger no longer applies and the agent has to stop while the rest of the programme goes on,
  * a kill credited to an agent that no anchor covers, whose whole-course duty is an assumption
    inherited from the donor line rather than a measurement.

WHAT THIS MODULE DOES NOT DO, and the reason is worth keeping. It does not convert the marrow
graft's measured result into a log kill. Eight of nine dogs alive past four years IS the
long-horizon measurement; turning it into a per-day rate and integrating would replace a
measurement with assumptions no series supplies. The graft is Effect.ONE_OFF_CLEARANCE and this
module reports it beside the arithmetic, never inside it.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Optional

from .blood_ledger import LEDGER
from .blood_catalogue import BY_KEY, CATALOGUE
from .core.blood_regimen import Compartment, Effect, Regimen, Stratum
from . import blood_routes as R

#: Agents whose rate was pinned by a measured in-disease response, read out of the calibration
#: itself rather than restated here, so that this stays true if the anchors change.
def _combine(values, q):
    """(sum v^q)^(1/q), computed so that a large q does not silently return ZERO.

    The naive form underflows: for v < 1 and q = 50, v**q is 0.0 in double precision, so the sum
    is 0.0 and the whole combination returns 0.0 -- which reads as "these agents deliver no kill
    at all" when the intended answer at large q is "credit only the strongest one". It was
    returning exactly that on this line's winner-takes-all column. Factoring the largest value out
    first makes every term at most 1.0 and the result exact at both ends.
    """
    vs = [v for v in values if v > 0.0]
    if not vs:
        return 0.0
    if q == 1.0:
        return sum(vs)
    top = max(vs)
    return top * sum((v / top) ** q for v in vs) ** (1.0 / q)


def anchored_agents() -> frozenset:
    from .blood_calibration import AS_GIVEN_IN_THE_TRIALS
    keys = set()
    for regimen, _counts, _strata in AS_GIVEN_IN_THE_TRIALS.values():
        keys.update(a.key for a in regimen.agents)
    return frozenset(keys)


@dataclass(frozen=True)
class Given:
    """How an agent is administered. `cap_key` names a ledger entry giving the number of doses
    after which the agent must stop; `cycle_key` the interval between doses."""

    agent: str
    cap_key: Optional[str]
    cycle_key: Optional[str]
    basis: str

    def days_given(self, course_days: float) -> float:
        if self.cap_key is None:
            return course_days
        doses = LEDGER.value(self.cap_key)
        cycle = LEDGER.value(self.cycle_key)
        return min(course_days, doses * cycle)


#: Only agents that STOP before the end of a course need an entry; everything else runs the
#: course. Listing the exceptions rather than all twenty keeps the claim narrow: an agent is here
#: because a measurement says when it stops, not because a schedule was invented for it.
STOPS_EARLY = (
    Given("doxorubicin", "doxorubicin_doses_before_its_cap", "cycle_days_three_weekly",
          "The heart harm in the ledger was measured at a median cumulative 120 mg/m2 (PMID "
          "19742448) and rises with cumulative dose (PMID 30697816), so past four doses at the "
          "standard 30 mg/m2 neither the harm figure nor the kill figure is the one measured. "
          "Four doses every third week is 84 days of a 105-day course."),
)

BY_AGENT = {g.agent: g for g in STOPS_EARLY}


def days_given(agent_key: str, course_days: Optional[float] = None) -> float:
    if course_days is None:
        course_days = LEDGER.value("course_days_measured_backbone")
    g = BY_AGENT.get(agent_key)
    return course_days if g is None else g.days_given(course_days)


def logs_needed(stratum: Stratum, mode: str = "conservative") -> float:
    """Natural logs of killing required to take the disease below one cell. This is the bar a
    ten-year answer has to clear, and it follows from the growth derivation rather than from a
    choice: at this growth rate a remission held for ten years allows fewer than one surviving
    cell, so the question is eradication and not control."""
    return math.log(R._burden(stratum, mode))


@dataclass(frozen=True)
class Arithmetic:
    """What a programme removes, in natural logs, in the hardest dog it has to work in."""

    stratum: Stratum
    compartment: Compartment
    course_days: float
    needed: float
    delivered: float
    regrowth: float
    net: float
    per_agent: tuple          # (agent key, kill multiple against the route, days given, logs)
    intervals: tuple          # (from day, to day, agents active, combined multiple)
    one_off: tuple            # (agent key, clearance key, probability) -- NOT summed in
    arresting: tuple          # (agent key, arrest key, share of growth removed) -- in the BAR
    stopped_early: tuple
    route: tuple              # the escapes the hardest dog carries
    share_of_dogs: float

    @property
    def clears(self) -> bool:
        return self.net >= self.needed

    @property
    def shortfall(self) -> float:
        return self.needed - self.net


def arithmetic(regimen: Regimen, stratum: Stratum, compartment: Compartment,
               course_days: Optional[float] = None, mode: str = "conservative",
               q: float = 1.0, acquired: bool = True,
               route_override: Optional[tuple] = None) -> Arithmetic:
    """Logs removed inside the time the agents are actually given, against the commonest dog in
    which the programme fails.

    Run against the WORST OCCUPIABLE ROUTE and not against a clean dog, because a clean dog is not
    the question: four agents each at the growth rate, credited over a 105-day course with nothing
    resisting them, deliver about 69 logs against the 25 that eradication needs, which would make
    every programme on the line clear and would contradict the 12-of-21 remission rate the potency
    was pinned by. What makes the arithmetic informative is the escapes.

    INTEGRATED PIECEWISE, which matters as soon as one agent stops before the others. Kills
    combine at a point in time, not over a course, so the course is cut at each agent's last day,
    the surviving agents are combined inside each piece at the stated additivity, and the pieces
    are added. Summing each agent's own integral and calling that the total would silently assume
    full addition however `q` was set."""
    from .blood_growth import reported_bar
    from . import blood_escapes as E
    get = (LEDGER.for_a_verdict if mode == "conservative" else LEDGER.value)
    if course_days is None:
        course_days = LEDGER.value("course_days_measured_backbone")
    bar = reported_bar(stratum)
    # ARREST multiplies the bar rather than subtracting from it. Applied once, before anything
    # else, because it lowers a rate that every agent is then measured against -- which is why it
    # helps at every site at once and why it can never, on its own, take a rate below zero.
    for a in regimen.agents:
        if a.effect is Effect.ARREST:
            bar *= (1.0 - get(a.arrest_key))
    # WHY A ROUTE CAN BE FORCED, and it is only ever for a sensitivity. The escape set is chosen
    # AGAINST the programme, so moving any input re-selects the adversary: the search then scores
    # the moved input against a different dog, and the difference between the two numbers is not
    # the input's effect. Measuring an input means holding the route fixed at the one selected
    # under the base reading. Whether the selected route ITSELF moves is a second result, and is
    # reported separately rather than folded into the first.
    if route_override is None:
        w = R.worst_occupiable_route_with(get, regimen, stratum, compartment, mode, q,
                                          course_days, acquired)
        escapes = w.escapes
        share_of_dogs = w.share_of_dogs
    else:
        escapes = tuple(route_override)
        share_of_dogs = float("nan")      # not a dog's frequency: a route borrowed from elsewhere
    route = tuple(E.BY_KEY[k] for k in escapes)
    displayed = _displayed(stratum)

    rows, one_off, stopped, arresting = [], [], [], []
    # Same filter the route search uses: an agent with no stated access to this compartment is not
    # in the programme HERE. Asking it for a kill raises, by design -- an absent access figure is
    # neither zero nor full, and the ledger refuses to guess which.
    for a in (x for x in regimen.agents if compartment in x.access
              or x.effect is Effect.ONE_OFF_CLEARANCE):
        if a.effect is Effect.ONE_OFF_CLEARANCE:
            one_off.append((a.key, a.clearance_key, get(a.clearance_key)))
            continue
        if a.effect is Effect.ARREST:
            arresting.append((a.key, a.arrest_key, get(a.arrest_key)))
            continue
        m = a.kill_against(route, get, stratum, compartment, displayed) * regimen.dose(a)
        if m <= 0.0:
            continue
        d = days_given(a.key, course_days)
        if d < course_days:
            stopped.append((a.key, d))
        rows.append((a.key, m, d, m * bar * d))

    # Cut the course at every point where an agent stops, and integrate piece by piece.
    breaks = sorted({0.0, course_days} | {r[2] for r in rows})
    pieces, delivered = [], 0.0
    for lo, hi in zip(breaks, breaks[1:]):
        active = [r for r in rows if r[2] >= hi]
        ms = [r[1] for r in active]
        combined = 0.0 if not ms else (max(ms) if math.isinf(q)
                                       else _combine(ms, q))
        delivered += combined * bar * (hi - lo)
        pieces.append((lo, hi, tuple(r[0] for r in active), combined))

    regrowth = bar * course_days
    return Arithmetic(stratum, compartment, course_days, logs_needed(stratum, mode),
                      delivered, regrowth, delivered - regrowth, tuple(rows), tuple(pieces),
                      tuple(one_off), tuple(arresting), tuple(stopped), escapes,
                      share_of_dogs)


def _displayed(stratum: Stratum) -> frozenset:
    from . import blood_catalogue as C
    return C.displayed_antigens(stratum)


def duty_audit() -> dict:
    """Every agent carrying the whole-course duty convention, split by whether a measured
    in-disease response rate covers it. An agent in `earned` is credited for the whole course
    because that is how the trial that pinned its rate gave it. An agent in `inherited` is
    credited for the whole course because the donor line's convention said so, and nothing on
    this line has checked it -- which is the defect class this line was told to audit for."""
    anchored = anchored_agents()
    earned, inherited, own = [], [], []
    for a in CATALOGUE:
        if a.effect is not Effect.RATE:
            continue
        if a.duty != "duty_continuous":
            own.append((a.key, a.duty))
        elif a.key in anchored:
            earned.append(a.key)
        else:
            inherited.append((a.key, a.delivery.name))
    return {"earned": tuple(earned), "inherited": tuple(inherited),
            "duty_of_its_own": tuple(own)}


def agents_that_stop_early(course_days: Optional[float] = None) -> tuple:
    if course_days is None:
        course_days = LEDGER.value("course_days_measured_backbone")
    return tuple((g.agent, g.days_given(course_days), course_days) for g in STOPS_EARLY
                 if g.days_given(course_days) < course_days)
