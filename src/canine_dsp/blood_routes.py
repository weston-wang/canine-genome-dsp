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


def _defeat_map(regimen: Regimen, stratum: Stratum, compartment: Compartment, costs: dict,
                displayed) -> tuple:
    """For each agent reaching this compartment: the escapes that can take its kill away, with the
    ones present in every dog already applied. Returns (always defeated, {agent: {escape keys}})."""
    free = tuple(e for e in E.ESCAPES
                 if stratum in e.strata and costs.get(e.key) == 0.0)
    priced = tuple(e for e in E.ESCAPES
                   if stratum in e.strata and 0.0 < costs.get(e.key, math.inf) < math.inf)
    here = [a for a in regimen.agents if compartment in a.access]
    always, by_agent = [], {}
    for a in here:
        if a.defeated_by(frozenset(free), stratum, displayed):
            always.append(a.key)
            continue
        by_agent[a.key] = frozenset(
            e.key for e in priced
            if a.defeated_by(frozenset(free) | {e}, stratum, displayed))
    return tuple(sorted(always)), by_agent, free, priced


def _cheapest_cover(targets: frozenset, by_agent: dict, costs: dict) -> Optional[tuple]:
    """Exact minimum-cost set of escapes that defeats every agent in `targets`, by Dijkstra over
    the bitmask of agents still standing. None where some agent in `targets` cannot be defeated by
    any escape at all -- which is itself an answer, and a strong one."""
    order = sorted(targets)
    if any(not by_agent.get(k) for k in order):
        return None
    index = {k: 1 << n for n, k in enumerate(order)}
    full = (1 << len(order)) - 1
    reach = {}
    for e_key, cost in costs.items():
        if not (0.0 < cost < math.inf):
            continue
        mask = 0
        for k in order:
            if e_key in by_agent[k]:
                mask |= index[k]
        if mask:
            reach[e_key] = (mask, cost)
    best = {0: (0.0, ())}
    heap = [(0.0, 0, ())]
    while heap:
        cost, mask, chosen = heapq.heappop(heap)
        if cost > best.get(mask, (math.inf,))[0]:
            continue
        if mask == full:
            return chosen, cost
        for e_key, (m, c) in reach.items():
            if m & ~mask == 0:
                continue
            nm, nc = mask | m, cost + c
            if nc < best.get(nm, (math.inf,))[0]:
                best[nm] = (nc, chosen + (e_key,))
                heapq.heappush(heap, (nc, nm, chosen + (e_key,)))
    return None


def worst_occupiable_route(regimen: Regimen, stratum: Stratum, compartment: Compartment,
                           course_days: float, mode: str = "conservative",
                           q: float = 1.0) -> Optional[WorstRoute]:
    """THE COMMONEST DOG IN WHICH THIS PROGRAMME FAILS AT THIS SITE, found as a minimum-cost cover
    rather than by enumerating routes.

    Why a search and not a list. A route is a set of resistance mechanisms; this disease has
    twenty-six whose prevalence is known or class-assumed, so there are sixty-seven million sets,
    and the two enumerations tried before this did not finish. More to the point, a list answers the
    wrong question. What decides a site is whether a dog common enough to design for can carry
    enough mechanisms to leave the programme too weak, so the quantity wanted is the CHEAPEST such
    dog, where a mechanism's cost is minus the log of the share of dogs carrying it. That is a
    weighted set cover, it is solved exactly here, and its answer is reportable: a named set of
    mechanisms, the agents that still work in that dog, and how often such a dog occurs.
    """
    get = LEDGER.for_a_verdict if mode == "conservative" else LEDGER.value
    bar = reported_bar(stratum)
    burden = _burden(stratum, mode)
    floor = get("dog_type_floor")
    costs = E.escape_costs(stratum, burden, mode)
    displayed = C.displayed_antigens(stratum)
    always, by_agent, free, _priced = _defeat_map(regimen, stratum, compartment, costs, displayed)
    if not by_agent:                      # nothing survives even the mechanisms every dog carries
        return WorstRoute(stratum, compartment, tuple(sorted(e.key for e in free)), (), (),
                          0.0, -bar, 1.0, True, math.inf)

    def kill_of(keys) -> float:
        sub = Regimen(regimen.name, tuple(C.BY_KEY[k] for k in keys), regimen.doses)
        return sub.kill_against(frozenset(free), stratum, compartment, get, displayed, q=q)

    standing_keys = sorted(by_agent)
    singles = {k: kill_of((k,)) for k in standing_keys}
    weakest = min(singles.values()) if singles else 1.0
    most = max(1, min(len(standing_keys), int(1.0 / weakest) + 1)) if weakest > 0 else len(standing_keys)
    best = None
    for size in range(0, most + 1):
        for keep in combinations(standing_keys, size):
            if kill_of(keep) > 1.0:                      # this many survivors already clears it
                continue
            cover = _cheapest_cover(frozenset(standing_keys) - set(keep), by_agent, costs)
            if cover is None:
                continue
            chosen, cost = cover
            share = math.exp(-cost)
            if best is None or share > best[0]:
                best = (share, chosen, keep)
    if best is None:
        return None                      # no dog, however rare, is left too weak to clear the site
    share, chosen, keep = best
    multiple = kill_of(keep)
    margin = bar * multiple - bar
    return WorstRoute(
        stratum, compartment,
        tuple(sorted([e.key for e in free] + list(chosen))), tuple(sorted(chosen)),
        tuple(sorted(keep)), multiple, margin, share, share >= floor,
        math.log(burden) / margin if margin > 0 else math.inf)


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
