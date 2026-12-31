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
from .core.blood_regimen import (Compartment, Effect, MissingAccess, Regimen, Stratum,
                                 Tier)

REPLACED = "CLEARED BY REPLACING THE COMPARTMENT"
CLOSED = "CLOSED"            # driven to nothing inside the course
HOLDS = "HOLDS"              # margin positive but too slow to clear inside the course
OPEN = "OPEN"                # margin zero or negative
NO_AGENT = "NO AGENT REACHES THIS COMPARTMENT"
ANSWERS = (CLOSED, REPLACED, HOLDS, OPEN, NO_AGENT)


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


_CACHE: dict = {}


def _cached(regimen: Regimen, stratum: Stratum, compartment: Compartment, mode: str, q: float,
            course_days: float, acquired: bool):
    """A route table asks the same question twenty times over, so the answer is kept. The key is
    the programme's CONTENT -- its agents and their doses -- not its name, because two programmes
    with the same content give the same answer whatever they are called."""
    key = (tuple(a.key for a in regimen.agents), tuple(sorted(regimen.doses.items())),
           stratum, compartment, mode, q, course_days, acquired)
    if key not in _CACHE:
        get = LEDGER.for_a_verdict if mode == "conservative" else LEDGER.value
        _CACHE[key] = worst_occupiable_route_with(get, regimen, stratum, compartment, mode, q,
                                                  course_days, acquired)
    return _CACHE[key]


def worst_occupiable_route(regimen: Regimen, stratum: Stratum, compartment: Compartment,
                           course_days: Optional[float] = None, mode: str = "conservative",
                           q: float = 1.0, acquired: bool = True):
    get = LEDGER.for_a_verdict if mode == "conservative" else LEDGER.value
    if course_days is None:
        course_days = get("course_days_provisional")
    return _cached(regimen, stratum, compartment, mode, q, course_days, acquired)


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

    # A set costing more than the floor allows cannot be a dog this programme is designed for, and
    # cost only rises as a set grows, so the search stops there. That bound is what keeps it quick:
    # without it the search walks the whole lattice to prove a negative.
    ceiling = -math.log(floor)
    best = None
    seen = {frozenset()}
    tick = 0
    heap = [(0.0, 0, tick, ())]
    visited = 0
    while heap and visited < budget:
        cost, nxt, _t, chosen = heapq.heappop(heap)
        if cost > ceiling:
            break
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
        return None            # no dog common enough to design for is left at or below the bar
    cost, chosen, multiple, alive, route = best
    share = math.exp(-cost)
    margin = bar * multiple - bar
    return WorstRoute(
        stratum, compartment, tuple(sorted(e.key for e in route)),
        tuple(sorted(e.key for e in chosen)), tuple(sorted(alive)), multiple, margin, share,
        share >= floor, math.log(burden) / margin if margin > 0 else math.inf)


def _clears_by_replacement(regimen: Regimen, stratum: Stratum, compartment: Compartment,
                           mode: str, get) -> Optional[dict]:
    """A compartment can be cleared by REPLACING it rather than by killing into it, and this
    catalogue holds one agent that does: a graft from a tissue-matched littermate, with the only
    measured canine result at the ten-year end of the question behind it. That is not a rate, so it
    is answered here before any margin is computed, and it is reported as what it is -- the share of
    dogs it cleared, and the named failure in the dogs it did not.

    Scoped to the compartment the graft actually replaces. There is no brain key, because
    replacement is not access and the brain's resident scavenger cell is self-renewing rather than
    marrow-derived; that is the same argument that caught a leukaemia figure travelling into another
    line's brain row on a lineage argument it did not license."""
    burden = _burden(stratum, mode)
    costs = E.escape_costs(stratum, burden, mode)
    free = frozenset(e for e in E.ESCAPES
                     if stratum in e.strata and costs.get(e.key) == 0.0)
    displayed = C.displayed_antigens(stratum)
    for a in regimen.agents:
        if a.effect is not Effect.ONE_OFF_CLEARANCE or compartment not in a.access:
            continue
        if a.defeated_by(free, stratum, displayed) is not None:
            continue              # defeated in every dog, so it clears nothing
        share = get(a.clearance_key)
        e = LEDGER._entries[a.clearance_key]
        return {"answer": REPLACED, "agent": a.key, "share of dogs cleared": share,
                "measured as": "%d of %d" % (e.k, e.n), "source": e.source,
                "failures": e.n - e.k,
                "why": "%s clears this compartment in %d of %d dogs measured; the %d that did not, "
                       "%s. That failure is a named route the rest of the programme has to cover, "
                       "not a residual probability."
                       % (a.name, e.k, e.n, e.n - e.k, "died of the disease")}
    return None


def answer(regimen: Regimen, stratum: Stratum, compartment: Compartment,
           course_days: Optional[float] = None, mode: str = "conservative",
           q: float = 1.0) -> dict:
    """One site in one lineage. Four answers, kept apart:

      CLOSED    the commonest dog in which the programme fails is rarer than the floor, AND the
                programme drives the burden below one cell inside the course it is given.
      HOLDS     the margin is positive but too slow to clear inside that course. On this line that
                is a distinct answer and not a soft closure: a ten-year remission here allows below
                one surviving cell, so holding the disease down is not what is being asked.
      OPEN      a dog common enough to design for is left at or below the growth bar.
      NO AGENT  nothing in the programme has a stated access figure for this compartment, which is
                neither zero access nor full access, and never a closure.
    """
    get = LEDGER.for_a_verdict if mode == "conservative" else LEDGER.value
    if course_days is None:
        course_days = get("course_days_provisional")
    replacement = _clears_by_replacement(regimen, stratum, compartment, mode, get)
    if replacement is not None:
        return replacement
    if not any(compartment in a.access and a.effect is Effect.RATE for a in regimen.agents):
        return {"answer": NO_AGENT, "why": "no agent in this programme has a stated access figure "
                                           "for this compartment"}
    w = worst_occupiable_route(regimen, stratum, compartment, course_days, mode, q)
    if w is None:
        burden = _burden(stratum, mode)
        bar = reported_bar(stratum)
        full = Regimen(regimen.name, tuple(a for a in regimen.agents if compartment in a.access),
                       regimen.doses)
        multiple = full.kill_against(frozenset(), stratum, compartment, get,
                                     C.displayed_antigens(stratum), q=q)
        days = math.log(burden) / (bar * multiple - bar)
        return {"answer": CLOSED if days <= course_days else HOLDS,
                "worst route": None, "share of dogs": 0.0,
                "margin per day": bar * multiple - bar, "days to clear": days,
                "course allowed": course_days,
                "why": "no dog, however rare, is left at or below the growth bar"}
    if w.occupiable:
        return {"answer": OPEN, "worst route": w.escapes, "paid for": w.priced,
                "share of dogs": w.share_of_dogs, "carried by": w.surviving,
                "margin per day": w.margin_per_day, "days to clear": w.days_to_clear,
                "course allowed": course_days,
                "why": "about one dog in %.0f carries %s, and in that dog the programme is left at "
                       "%.2f times the growth bar"
                       % (1.0 / w.share_of_dogs, ", ".join(w.priced) or "nothing it pays for",
                          w.kill_multiple)}
    return {"answer": CLOSED if w.days_to_clear <= course_days else HOLDS,
            "worst route": w.escapes, "paid for": w.priced, "share of dogs": w.share_of_dogs,
            "carried by": w.surviving, "margin per day": w.margin_per_day,
            "days to clear": w.days_to_clear, "course allowed": course_days,
            "why": "the cheapest dog this programme fails in occurs about once in %.0f, below the "
                   "floor of one in %.0f" % (1.0 / w.share_of_dogs, 1.0 / get("dog_type_floor"))}


def table(regimen: Regimen, course_days: Optional[float] = None, mode: str = "conservative",
          q: float = 1.0) -> dict:
    return {(s.name, c.name): answer(regimen, s, c, course_days, mode, q)
            for s in C.ALL_FOUR for c in Compartment}


def conjunction(regimen: Regimen, course_days: Optional[float] = None,
                mode: str = "conservative", q: float = 1.0) -> dict:
    """The verdict as a conjunction, never as odds (repository rule 12). Every lineage-and-site cell
    carries one of four answers and the programme closes only if every cell reads CLOSED. The share
    of dogs beside an open cell is a WEIGHT ON THAT ROUTE, not a probability of success."""
    t = table(regimen, course_days, mode, q)
    counts = {a: sum(1 for v in t.values() if v["answer"] == a) for a in ANSWERS}
    return {"programme": regimen.name,
            "closes": all(v["answer"] == CLOSED for v in t.values()),
            "cells": len(t),
            "by answer": counts,
            "open cells": tuple(k for k, v in t.items() if v["answer"] == OPEN),
            "holding cells": tuple(k for k, v in t.items() if v["answer"] == HOLDS),
            "cells no agent reaches": tuple(k for k, v in t.items() if v["answer"] == NO_AGENT),
            "by stratum": {s.name: {a: sum(1 for (st, _c), v in t.items()
                                           if st == s.name and v["answer"] == a)
                                    for a in ANSWERS} for s in C.ALL_FOUR},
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

BACKBONE_WITHOUT_THE_ENZYME = Regimen(
    "the same backbone with the asparagine-depleting enzyme left out",
    _agents("vincristine", "prednisolone", "cyclophosphamide", "doxorubicin"))
"""The removal the canine record actually ran, by accident. 115 dogs on an identical backbone, 31
of them without the enzyme because the MANUFACTURER RATIONED IT AT RANDOM: first remission 206 vs
217 days, survival 310 vs 308, response 89.3% vs 87.1%, complete response 83.3% vs 77.4%, none
significant (PMID 16231719). That agent carries 0.221 of this programme's whole-course mortality,
read at the unflattering end of 3 deaths in 37 dogs -- more than half the total. So this regimen is
not a sensitivity: it is the one change on the line that moves the binding constraint."""

THE_GRAFT_PROGRAMME = Regimen(
    "the four drugs without the enzyme, then conditioning and a matched graft in first remission",
    _agents("vincristine", "prednisolone", "cyclophosphamide", "doxorubicin",
            "tbi_conditioning", "allogeneic_graft"))
"""THE FIRST PROGRAMME ON THIS LINE WITH A REAL LONG-RUN BENEFIT, and it is scored here as its own
programme rather than as a sensitivity because the one-off it carries is measured in this disease's
own cohort: 8 of 9 dogs grafted in first remission alive past four years, with every dog who passed
two years passing four (PMID 35789057). It beats standard care from day 90 onwards and by a third
of all dogs at four years, where standard care has no survivors at all. It still fails the gate,
at one horizon, for one reason, and the margin is reported rather than rounded away."""

PROGRAMMES = (BACKBONE, BACKBONE_WITHOUT_THE_ENZYME, THE_GRAFT_PROGRAMME,
              EVERYTHING_TODAY, EVERYTHING)


def the_same_dog_across_compartments(regimen: Regimen, stratum: Stratum, mode: str = "conservative",
                                     q: float = 1.0, course_days: Optional[float] = None,
                                     acquired: bool = True) -> dict:
    """ONE DOG, NOT ONE DOG PER COMPARTMENT.

    The worst-route search runs per compartment, so the same dog can be handed a different escape
    set at each site. For a property of the blast clone that is right -- a sanctuary clone can
    carry different genetics from the one in the blood. For a fact about the DOG or about the
    PROGRAMME it is wrong, and wrong in the FLATTERING direction: declining such a fact at one
    site makes that site look better, while nothing in the per-compartment answer shows the same
    dog was charged it somewhere else.

    So: run the search per compartment, take the union of every non-clone-local escape picked
    ANYWHERE, and re-score each compartment with those forced in. A fact about this dog is true of
    it everywhere, including where declining it would have been cheaper.
    """
    from .blood_schedule import arithmetic
    from .core.blood_regimen import Scope

    per_compartment, scored = {}, {}
    for compartment in Compartment:
        try:
            a = arithmetic(regimen, stratum, compartment, course_days, mode, q, acquired)
        except Exception:
            continue                       # no agent reaches this compartment in this programme
        per_compartment[compartment] = a
    if not per_compartment:
        return {"compartments scored": 0}

    about_the_dog = frozenset(
        k for a in per_compartment.values() for k in a.route
        if E.BY_KEY[k].scope is not Scope.CLONE_LOCAL)

    declined_somewhere = {}
    for compartment, a in per_compartment.items():
        missing = about_the_dog - frozenset(a.route)
        if missing:
            declined_somewhere[compartment.name] = sorted(missing)
        forced = tuple(sorted(frozenset(a.route) | about_the_dog))
        held = arithmetic(regimen, stratum, compartment, course_days, mode, q, acquired,
                          route_override=forced)
        scored[compartment.name] = {
            "as the per-compartment search had it": a.net,
            "with every fact about this dog charged everywhere": held.net,
            "moved": held.net - a.net,
            "escapes it had declined that are not the clone's to decline": sorted(missing),
        }
    return {
        "compartments scored": len(per_compartment),
        "facts about the dog or the programme picked anywhere": sorted(about_the_dog),
        "where one of them was declined": declined_somewhere,
        "per compartment": scored,
        "THE WORST COMPARTMENT MOVES BY": (
            min((d["moved"] for d in scored.values()), default=0.0)),
    }
