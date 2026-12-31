"""Margins per lineage, per site, per route -- and why a positive margin is not yet a closure.

WHAT THIS MODULE COMPUTES AND WHAT IT DELIBERATELY DOES NOT

For each lineage, each compartment and each maximal route, it answers: which agents in a programme
still kill a clone carrying that route, what their combined kill is, and how long that kill needs to
drive the disease to nothing. It does NOT pronounce a site closed. Three things stand between a
positive margin and a closure on this line, and each lives in its own module:

  * the whole-course toxicity budget, which decides how long a programme may run at all,
  * net survival against standard care at every horizon, which decides whether the programme is
    worth its own harm,
  * and the dose search, which decides what the doses actually are.

THE CRITERION IS ERADICATION, NOT CONTROL, AND THAT FOLLOWS FROM THIS LINE'S OWN GROWTH BAR.
At 0.1645 per day a ten-year remission allows fewer than one surviving cell (`blood_growth`
cross-checks it), so a programme that merely holds the disease down does not reach ten years at any
dose. A route therefore closes only if its margin drives the burden below one cell WITHIN THE COURSE
THE TOXICITY GATE PERMITS. A margin that is positive but too slow is reported as HOLDS, which is a
third answer and not a soft version of closed.

WHY THE MARGINS COME OUT AS COUNTS OF AGENTS. Potency in this catalogue is a multiple of the growth
bar from a prior that most agents share, because no per-drug kill per day has been measured in a dog
with this disease. Read at the unflattering end that multiple is one, so a surviving agent at full
access and full duty contributes exactly the growth rate and the combined kill is, to a first
approximation, THE NUMBER OF AGENTS THAT SURVIVE THE ROUTE. That is not a weakness of the model, it
is what the evidence supports, and it makes the verdict a decidable conjunction rather than a
number: a route is carried by a named set of agents, or it is not carried.
"""

from __future__ import annotations

import heapq
import math
from dataclasses import dataclass
from itertools import combinations
from typing import Optional

from . import blood_catalogue as C
from . import blood_escapes as E
from .blood_escapes import maximal_routes
from .blood_growth import reported_bar
from .blood_ledger import LEDGER
from .core.blood_regimen import Compartment, MissingAccess, Regimen, Stratum, Tier

CLOSED = "CLOSED"            # driven to nothing inside the course
HOLDS = "HOLDS"              # margin positive but too slow to clear inside the course
OPEN = "OPEN"                # margin zero or negative
NO_AGENT = "NO AGENT REACHES THIS COMPARTMENT"
ANSWERS = (CLOSED, HOLDS, OPEN, NO_AGENT)


def _burden(stratum: Stratum, mode: str) -> float:
    """The burden a programme starts from. Early detection is the standing assumption of this
    project, so the early-detection burden is used and the overt one is the sensitivity."""
    return (LEDGER.conservative if mode == "conservative" else LEDGER.value)("burden_early_cells")


@dataclass(frozen=True)
class WorstRoute:
    """The commonest dog in which a programme fails at one site, and what it costs that dog."""
    stratum: Stratum
    compartment: Compartment
    escapes: tuple                 # escape keys the dog's disease must carry
    priced: tuple                  # of those, the ones that cost something (a share of dogs)
    surviving: tuple               # agents still killing in that dog
    kill_multiple: float
    margin_per_day: float
    share_of_dogs: float           # how often such a dog occurs
    occupiable: bool
    days_to_clear: float


def _escapes_that_touch(regimen: Regimen, stratum: Stratum, costs: dict) -> tuple:
    """The escapes that change this programme's kill at all, split into the ones every dog carries
    and the ones a dog pays for. An escape touching no agent in the programme cannot make a route
    worse and is left out of the search."""
    tags = set()
    for a in regimen.agents:
        tags |= set(a.vulnerable_to) | set(a.retains)
    here = [e for e in E.ESCAPES if stratum in e.strata and (e.confers & tags)]
    free = tuple(e for e in here if costs.get(e.key) == 0.0)
    priced = tuple(sorted((e for e in here if 0.0 < costs.get(e.key, math.inf) < math.inf),
                          key=lambda e: costs[e.key]))
    # escapes that remove an antigen touch an agent without conferring a tag it names
    extra = [e for e in E.ESCAPES
             if stratum in e.strata and e.removes_antigens and e not in here
             and any(a.antigen_targets & e.removes_antigens for a in regimen.agents)]
    free += tuple(e for e in extra if costs.get(e.key) == 0.0)
    priced = tuple(sorted(priced + tuple(e for e in extra
                                         if 0.0 < costs.get(e.key, math.inf) < math.inf),
                          key=lambda e: costs[e.key]))
    return free, priced


def worst_occupiable_route(regimen: Regimen, stratum: Stratum, compartment: Compartment,
                           course_days: Optional[float] = None, mode: str = "conservative",
                           q: float = 1.0, acquired: bool = True):
    get = LEDGER.for_a_verdict if mode == "conservative" else LEDGER.value
    if course_days is None:
        course_days = get("course_days_provisional")
    return worst_occupiable_route_with(get, regimen, stratum, compartment, mode, q, course_days,
                                       acquired)


def worst_occupiable_route_with(get, regimen: Regimen, stratum: Stratum, compartment: Compartment,
                                mode: str = "conservative", q: float = 1.0,
                                course_days: Optional[float] = None, acquired: bool = True,
                                budget: Optional[int] = None):
    """THE COMMONEST DOG IN WHICH THIS PROGRAMME FAILS AT THIS SITE, found as a cheapest-first
    search rather than by enumerating routes.

    Why a search and not a list. A route is a set of resistance mechanisms; this disease has
    twenty-six whose prevalence is known or class-assumed, so there are sixty-seven million sets and
    the two enumerations tried before this did not finish. More to the point a list answers the
    wrong question. What decides a site is whether a dog common enough to design for can carry
    enough mechanisms to leave the programme too weak, so the quantity wanted is THE CHEAPEST SUCH
    DOG, where a mechanism costs minus the log of the share of dogs carrying it.

    Why cheapest-first and not a set cover. The first version of this searched for the cheapest set
    of mechanisms that DEFEATED every agent outright, which only works while every mechanism either
    abolishes an agent's kill or leaves it untouched. Once the mechanisms that merely REDUCE a kill
    were wired as reductions -- a pump lowers the concentration, it does not remove the target --
    a set cover could no longer express the question, and it answered that an anthracycline could
    never be stopped. Reductions compound, so the real question is the cheapest set of mechanisms
    whose combined effect leaves the programme at or below the growth bar. Cost is additive and
    adding a mechanism never raises the kill, so a best-first search over sets by cost returns the
    cheapest qualifying set exactly, and in practice visits few of them."""
    bar = reported_bar(stratum)
    burden = _burden(stratum, mode)
    floor = get("dog_type_floor")
    if course_days is None:
        course_days = get("course_days_provisional")
    if budget is None:
        budget = int(get("route_sets_searched_at_most"))
    costs = E.escape_costs(stratum, burden, mode, acquired)
    displayed = C.displayed_antigens(stratum)
    here = tuple(a for a in regimen.agents if compartment in a.access)
    if not here:
        return None
    sub = Regimen(regimen.name, here, regimen.doses)
    free, priced = _escapes_that_touch(sub, stratum, costs)
    free_set = frozenset(free)

    def kill_and_survivors(extra) -> tuple:
        route = free_set | frozenset(extra)
        alive = tuple(a.key for a in here if not a.defeated_by(route, stratum, displayed))
        return sub.kill_against(route, stratum, compartment, get, displayed, q=q), alive, route

    best = None
    seen = {frozenset()}
    tick = 0
    heap = [(0.0, 0, tick, ())]
    visited = 0
    while heap and visited < budget:
        cost, nxt, _t, chosen = heapq.heappop(heap)
        visited += 1
        multiple, alive, route = kill_and_survivors(chosen)
        if multiple <= 1.0:                       # at or below the growth bar: the site is not cleared
            best = (cost, chosen, multiple, alive, route)
            break
        for j in range(nxt, len(priced)):
            e = priced[j]
            key = frozenset(chosen + (e,))
            if key in seen:
                continue
            seen.add(key)
            tick += 1
            heapq.heappush(heap, (cost + costs[e.key], j + 1, tick, chosen + (e,)))
    if best is None:
        return None                      # no dog, however rare, is left at or below the bar
    cost, chosen, multiple, alive, route = best
    share = math.exp(-cost)
    margin = bar * multiple - bar
    return WorstRoute(
        stratum, compartment, tuple(sorted(e.key for e in route)),
        tuple(sorted(e.key for e in chosen)), tuple(sorted(alive)), multiple, margin, share,
        share >= floor, math.log(burden) / margin if margin > 0 else math.inf)


@dataclass(frozen=True)
class RouteResult:
    stratum: Stratum
    compartment: Compartment
    route: tuple                 # escape keys
    surviving: tuple             # agent keys that still kill this clone
    defeated: dict               # agent key -> why it contributes nothing
    kill_multiple: float         # combined kill, in multiples of the growth bar
    margin_per_day: float
    days_to_clear: float         # infinite where the margin is not positive

    @property
    def carried_by(self) -> int:
        return len(self.surviving)


def evaluate(regimen: Regimen, stratum: Stratum, compartment: Compartment,
             mode: str = "conservative", q: float = 1.0) -> tuple:
    """Every maximal route in one lineage at one site, with the agents that survive it."""
    get = LEDGER.for_a_verdict if mode == "conservative" else LEDGER.value
    bar = reported_bar(stratum)
    burden = _burden(stratum, mode)
    displayed = C.displayed_antigens(stratum)
    out = []
    for route in maximal_routes(stratum, burden, mode):
        agents = [a for a in regimen.agents if compartment in a.access]
        surviving, defeated = [], {}
        for a in agents:
            why = a.defeated_by(route, stratum, displayed)
            (defeated.__setitem__(a.key, why) if why else surviving.append(a.key))
        for a in regimen.agents:
            if compartment not in a.access:
                defeated[a.key] = "no stated access to this compartment"
        here = Regimen(regimen.name, tuple(a for a in agents), regimen.doses)
        multiple = here.kill_against(route, stratum, compartment, get, displayed, q=q)
        margin = bar * multiple - bar
        out.append(RouteResult(
            stratum, compartment, tuple(sorted(e.key for e in route)), tuple(sorted(surviving)),
            defeated, multiple, margin,
            math.log(burden) / margin if margin > 0 else math.inf))
    return tuple(out)


def answer(regimen: Regimen, stratum: Stratum, compartment: Compartment, course_days: float,
           mode: str = "conservative", q: float = 1.0) -> dict:
    """One site in one lineage: the worst route decides, and the answer names it."""
    if not any(compartment in a.access for a in regimen.agents):
        return {"answer": NO_AGENT, "routes": 0, "worst route": None,
                "why": "no agent in this programme has a stated access figure for this "
                       "compartment, and an absent figure is neither zero nor full access"}
    results = evaluate(regimen, stratum, compartment, mode, q)
    worst = min(results, key=lambda r: r.margin_per_day)
    if worst.margin_per_day <= 0:
        verdict = OPEN
    elif worst.days_to_clear > course_days:
        verdict = HOLDS
    else:
        verdict = CLOSED
    return {"answer": verdict,
            "routes": len(results),
            "worst route": worst.route,
            "carried by": worst.surviving,
            "margin per day": worst.margin_per_day,
            "days to clear": worst.days_to_clear,
            "course allowed": course_days,
            "why": ("the slowest route clears in %.0f days against a course of %.0f"
                    % (worst.days_to_clear, course_days)) if verdict != OPEN else
                   ("every agent that reaches this compartment is defeated by this route: "
                    + "; ".join(f"{k} ({v})" for k, v in sorted(worst.defeated.items())))}


def table(regimen: Regimen, course_days: float, mode: str = "conservative", q: float = 1.0) -> dict:
    return {(s.name, c.name): answer(regimen, s, c, course_days, mode, q)
            for s in C.ALL_FOUR for c in Compartment}


def conjunction(regimen: Regimen, course_days: float, mode: str = "conservative",
                q: float = 1.0) -> dict:
    """The verdict as a conjunction, never as odds (repository rule 12). Every lineage-and-site
    cell has one of four answers, and the programme closes only if every cell reads CLOSED."""
    t = table(regimen, course_days, mode, q)
    counts = {a: sum(1 for v in t.values() if v["answer"] == a) for a in ANSWERS}
    open_cells = tuple(k for k, v in t.items() if v["answer"] != CLOSED)
    return {"programme": regimen.name,
            "closes": not open_cells,
            "cells": len(t),
            "by answer": counts,
            "cells that are not closed": open_cells,
            "tier mix": {tier.name: sum(1 for a in regimen.agents if a.tier is tier)
                         for tier in Tier},
            "antagonism": C.check_antagonism(a.key for a in regimen.agents)}


# ---- the programmes this line scores --------------------------------------------------------
# Repository rule 13: search from agents that exist today FIRST, and report a programme that needs
# a near-future agent separately and as such.

def _agents(*keys):
    return tuple(C.BY_KEY[k] for k in keys)


EVERYTHING_TODAY = Regimen(
    "every agent that exists today",
    tuple(a for a in C.CATALOGUE if a.tier is Tier.EXISTS_TODAY
          and a.key != "azacitidine"))          # the measured antagonism with the enzyme
EVERYTHING = Regimen(
    "every agent, near-future included",
    tuple(a for a in C.CATALOGUE if a.key != "azacitidine"))
BACKBONE = Regimen(
    "the four-drug backbone with the enzyme, as given in the calibration cohort",
    _agents("vincristine", "prednisolone", "cyclophosphamide", "doxorubicin", "asparaginase_peg"))

PROGRAMMES = (BACKBONE, EVERYTHING_TODAY, EVERYTHING)
