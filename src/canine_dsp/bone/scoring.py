"""SCORING EVERY ROUTE AT EVERY SITE, UNDER A NAMED PROGRAMME.

Nothing in this line was scored until this module, which is deliberate: the guards, the reach
table, the credit rules and the clearance arithmetic all had to be in place first, because each
of them refuses something a scorer would otherwise grant.

What a cell means here. A cell is one escape ROUTE at one SITE under one PROGRAMME. It is CLOSED
when at least one agent in the programme reaches that site, is not defeated by that route, and
delivers enough of the required log kill there within the window it is actually given. It is
PARTIAL when agents reach and survive the route but together fall short. It is OPEN when nothing
reaches, or everything that reaches is defeated by the route itself.

Four things are built in rather than checked afterwards, each from a defect found on another line
of this project:

ONE DRAW, ONE DOG. A kill derived from a growth rate has to be drawn against the SAME dog's
growth. Drawn separately, some draws score a fast tumour's drug against a slow tumour's growth
and make a tumour shrink that cannot; a sibling line's clearance fell from 19% to 3% when it was
fixed. Here a Draw carries one growth rate and every quantity in that draw reads it.

A DELAY-DERIVED KILL IS CAPPED at removing the whole growth rate, because no drug removes 150% of
a rate. Only a kill derived from shrinkage or from a measured concentration is uncapped. Ten of
this line's eleven effect sources are delay-derived, which makes the shortfall specific rather
than general.

AN ARREST IS A MULTIPLIER, swept rather than assumed, with zero reproducing the model as it
stands.

AND THE OPEN-CELL COUNT IS WHAT IS COMPARED between programmes, not the single cell that happens
to bind. A mixture can move the count a long way while the binding cell barely moves.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass, field

from . import candidates as _candidates
from . import clearance as _clearance
from . import closure as _closure
from . import escapes as _escapes
from . import gates as _gates
from . import harms as _harms
from . import kill as _kill
from . import reach as _reach
from . import sites as _sites

Site = _sites.Site


class UnknownName(KeyError):
    """A programme, agent or route this module does not hold."""


class TwoGrowthRatesInOneDraw(Exception):
    """A kill drawn against a different dog's growth than the dog it is scored in."""


class AKillFromSurvivalBelongsToTheCompartmentThatSetsSurvival(Exception):
    """A survival difference credited at a site that does not decide survival."""


# ------------------------------------------------------------------------------------------
# Where a survival difference is evidence of a kill, and where it is not
# ------------------------------------------------------------------------------------------

THE_COMPARTMENT_THAT_SETS_SURVIVAL = Site.LUNG
WHY_THE_LUNG_SETS_IT = (
    "54 of the 71 dogs that had spread at necropsy had it in the lung (Silver 2023, PMID "
    "37592810), and the lung is the first site of relapse in 60.8% of 162 dogs treated by "
    "amputation alone. A dog with this disease dies of its lung deposits."
)

WHERE_A_SURVIVAL_READOUT_MAY_BE_CREDITED = (
    "A KILL READ OFF A SURVIVAL DIFFERENCE IS A MEASUREMENT IN THE COMPARTMENT THAT SETS "
    "SURVIVAL, which in this disease is the lung, and nowhere else. The consequence falls on "
    "LOCAL agents and it is not a discount, it is a disqualification: focused radiation to the "
    "primary was carried with its 203-day survival difference credited AT THE PRIMARY, which is "
    "the one place that number is not about. Survival here is not decided at the primary, so a "
    "survival difference measured there is not a kill there; and the beam does not reach the "
    "lung, so it cannot be moved to where the number belongs either. It fails both halves and "
    "carries no kill at any site. That removes the second-largest entry from this line's kill "
    "table, which goes from eight contributing agents to seven. The primary is dealt with by "
    "the operation, which removes it rather than killing it, and that is already how this line "
    "carries it. The systemic agents are unaffected because their effect sources were already "
    "recorded at the lung."
)

LOCAL_AGENTS_WITH_A_SURVIVAL_READOUT = (
    "focused radiation to the primary instead of surgery",
    "pamidronate",
)


# ---------------------------------------------------------------------------------------------
# How each number was measured, which decides whether it is capped
# ---------------------------------------------------------------------------------------------

FROM_A_DELAY = "from a longer survival or disease-free interval"
FROM_SHRINKAGE = "from measured shrinkage of a tumour"
FROM_A_CONCENTRATION = "from a measured drug concentration in the tissue"

CAPPED_AT_THE_GROWTH_RATE = (FROM_A_DELAY,)

HOW_MEASURED: dict[str, str] = {
    "carboplatin, six doses, after amputation": FROM_A_DELAY,
    "cisplatin, four doses, after amputation": FROM_A_DELAY,
    "carboplatin alternating with doxorubicin": FROM_A_DELAY,
    "macrophage activator in liposomes (L-MTP-PE)": FROM_A_DELAY,
    "peptide vaccine made from bacteria-infected tumour cells": FROM_A_DELAY,
    "focused radiation to the primary instead of surgery": FROM_A_DELAY,
    "auranofin added to standard care": FROM_A_DELAY,
    "sirolimus added to standard care": FROM_A_DELAY,
    "toceranib": FROM_A_DELAY,
    "pamidronate": FROM_A_DELAY,
    "cisplatin into the limb artery, with radiation, before limb-sparing surgery":
        FROM_A_CONCENTRATION,
}


def is_capped(agent: str) -> bool:
    if agent not in HOW_MEASURED:
        raise UnknownName(f"{agent!r} has no recorded way of having been measured")
    return HOW_MEASURED[agent] in CAPPED_AT_THE_GROWTH_RATE


def what_the_catalogue_can_and_cannot_say() -> dict:
    counts: dict[str, int] = {}
    for how in HOW_MEASURED.values():
        counts[how] = counts.get(how, 0) + 1
    capped = [a for a in HOW_MEASURED if is_capped(a)]
    return {
        "by_how_it_was_measured": counts,
        "capped_at_the_growth_rate": len(capped),
        "uncapped": tuple(a for a in HOW_MEASURED if not is_capped(a)),
        "share_capped": len(capped) / len(HOW_MEASURED),
        "what_this_means": "a kill read off a longer survival cannot exceed the growth rate, "
                           "because a rate cannot be more than wholly removed. Ten of this "
                           "line's eleven effect sources are of that kind, so the ceiling is a "
                           "property of the EVIDENCE and not of the drugs, and the one uncapped "
                           "entry is a concentration measured in resected bone.",
    }


# ---------------------------------------------------------------------------------------------
# One draw, one dog
# ---------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Draw:
    """Every quantity in one scoring pass, drawn for ONE dog."""
    growth: float
    starting_burden_log10: float
    distant_credit: float
    arrest_fraction: float
    comparator_shape: float

    def __post_init__(self) -> None:
        if self.growth <= 0:
            raise UnknownName("a dog's growth rate must be positive")
        if not 0.0 <= self.arrest_fraction < 1.0:
            raise UnknownName("an arrest holds back a fraction of growth, below one")

    @property
    def growth_under_any_arrest(self) -> float:
        """What a route and site has to clear once an arrest is in the programme."""
        return self.growth * (1.0 - self.arrest_fraction)


def draw_one(rng: random.Random | None = None, arrest_fraction: float | None = None) -> Draw:
    rng = rng or random.Random(5)
    bar = _gates.growth_bar(draws=2000, seed=rng.randrange(1, 10_000))["per_day"]
    growth = rng.uniform(bar["p05"], bar["p95"])
    burden = _gates.BURDEN_AT_START_UNDER_EARLY_DETECTION
    return Draw(
        growth=growth,
        starting_burden_log10=rng.uniform(burden.low, burden.high),
        distant_credit=rng.uniform(_kill.DISTANT_CREDIT_LOW, _kill.DISTANT_CREDIT_HIGH),
        arrest_fraction=(rng.uniform(0.0, 0.3) if arrest_fraction is None else arrest_fraction),
        comparator_shape=rng.uniform(_gates.COMPARATOR_SHAPE.low, _gates.COMPARATOR_SHAPE.high),
    )


def _cohort_growth_rate() -> float:
    """The growth rate the delays were measured against, read from the derivation.

    NOT A LITERAL. The first version of this module typed 0.0852 in as a module constant, which
    is the fault a sibling line names exactly: a guard keyed on declared fields cannot see a
    number that was never declared as a figure. Every kill in this module is derived against this
    rate, so a literal here would be the most load-bearing undeclared number on the line, and the
    figure catalogue would not have known it existed.
    """
    return _gates.growth_bar()["per_day"]["median"]


THE_COHORT_GROWTH_RATE = _cohort_growth_rate()
WHAT_TRANSFERS_IS_THE_KILL_NOT_THE_DELAY = (
    "A DRUG'S LOG KILL IS DERIVED AT THE GROWTH RATE OF THE COHORT THAT MEASURED IT, not at the "
    "growth rate of the dog being scored, and this reverses what this module did first. A "
    "sibling line warned that a kill derived from a growth rate must be drawn against the same "
    "dog's growth, which is right wherever the derivation happens inside the draw; here the "
    "derivation happens once, in another cohort, so reading the dog's own growth into it is the "
    "mirror of that same mistake. Taking g from the draw made carboplatin deliver 6.47 logs in a "
    "fast dog and 5.48 in an average one off ONE measured interval, which asserts that the same "
    "drug given to a faster tumour removes more cells. It does not: what the trial fixes is a "
    "DELAY, and a faster tumour would have shown a shorter one. The quantity that travels "
    "between dogs is the KILL, so the kill is computed once at the cohort's own rate and the "
    "dog's growth enters where it belongs, in the regrowth between and after treatment. The "
    "test that holds this in place asserts the kill does NOT move with the dog."
)


BACKBONE_COMPARATOR: dict[str, float] = {
    "the operation alone": 134.0,
    "standard care": 321.0,
    "standard care with the macrophage activator": 321.0,
    "standard care, the activator and an inhaled cytokine": 321.0,
    "standard care, the activator and a scavenger-cell release": 321.0,
    "the activator, a bone-seeker and a beam": 321.0,
    "the limb kept, with the artery infusion": 321.0,
}

WHICH_SOURCE_A_KILL_COMES_FROM = (
    "WHERE AN AGENT HAS TWO MEASURED DELAYS, THE ONE USED IS THE ONE WHOSE CONTROL ARM IS "
    "NEAREST THE BACKBONE IT IS BEING ADDED TO, not the one that gives the larger kill. This is "
    "the same correction as the inversion test and it is applied in the load-bearing place: the "
    "macrophage activator's two randomised sources have control arms of 77 and 298 days, giving "
    "5.37 and 2.33 logs, and every closed cell on this line rested on the larger. Added to "
    "amputation with carboplatin, whose own comparator is 321 days, the 298-day source is the "
    "matched one. The 77-day arm ran shorter than amputation alone in this line's 162-dog "
    "cohort, so its ratio describes a sicker group of dogs than any cell here is scored in."
)

AND_THE_CORRECTION_IS_NEARLY_FREE_HERE = (
    "APPLYING IT MOVED THE ACTIVATOR FROM 5.37 LOGS TO 5.18 AND NOT ONE CELL CHANGED STATE, "
    "which is the most useful thing the inversion test produced on this line, because it says "
    "why. A RATIO is cohort-sensitive and a DIFFERENCE is not. The activator's two randomised "
    "arms disagree about the ratio two-fold, 2.88 against 1.47, and agree about the difference "
    "to within 4%: 77 against 222 days is 145 days, and 298 against 438 is 140. Under the "
    "one-off reading a kill is g*dt/ln(10), so it reads the difference; under the proportional "
    "reading it is g*(1 - T0/T1), so it reads the ratio. This line declared the one-off reading "
    "for reasons that had nothing to do with strata, so the whole class of fault about carrying "
    "a strength between prognostic groups is largely inert here. It would not be inert on a line "
    "using the proportional reading, where the same two cohorts differ by a factor of two. The "
    "correction is kept because the next agent's two cohorts may not agree, and the test now "
    "runs on every one of them."
)


def logs_at(agent: str, site: Site, d: Draw, backbone_days: float | None = None) -> float:
    """The logs this agent may be credited with AT THIS SITE.

    Derived at the growth rate of the cohort that measured the delay, never at the dog's, for
    the reason in WHAT_TRANSFERS_IS_THE_KILL_NOT_THE_DELAY.
    """
    rows = [s for s in _kill.EFFECT_SOURCES
            if s.agent == agent and s.control_days and s.treated_days
            and agent not in _kill.NOT_IN_DAYS]
    if not rows:
        return 0.0
    if agent in _kill.ARREST_AGENTS:
        return 0.0            # an arrest removes no cells; it is in the multiplier instead
    if agent in LOCAL_AGENTS_WITH_A_SURVIVAL_READOUT:
        return 0.0            # see WHERE_A_SURVIVAL_READOUT_MAY_BE_CREDITED
    if backbone_days is not None and len(rows) > 1:
        rows = [min(rows, key=lambda s: abs(s.control_days - backbone_days))]
    best = 0.0
    for s in rows:
        if is_capped(agent) and s.measured_at is not THE_COMPARTMENT_THAT_SETS_SURVIVAL:
            raise AKillFromSurvivalBelongsToTheCompartmentThatSetsSurvival(
                f"{agent!r} carries a kill read off a survival difference but records it at "
                f"{s.measured_at.name}, and survival in this disease is set at "
                f"{THE_COMPARTMENT_THAT_SETS_SURVIVAL.name}. {WHY_THE_LUNG_SETS_IT}")
        logs = _readout_corrected_logs(agent, s)
        logs *= _kill.credit_fraction(agent, site, d.distant_credit)
        best = max(best, logs)
    return best


PRE_RELAPSE_SHARE = 46.0 / 148.0
"""The share of a survival difference credited as pre-relapse for agents with no relapse reading.

THE CORRECTED READING IS THE DEFAULT, not an alternative offered beside it. A sibling line
recorded that keeping the strict reading as an alternative was itself the wrong default, because
the standing rule is that a route is not closed on an assumed input and "the whole survival
difference is cell killing" is an assumption the only two checkable cohorts contradict.

0.311 is the FLOOR from the largest trial in this disease: its treated arm's relapse interval is
180 days against a control arm's survival of 134, and a cohort's relapse interval cannot exceed
its own survival, so at least 46 of the 148 days are pre-relapse. It is preferred over the 0.198
measured in the vaccine cohort because it comes from this disease's own biggest cohort rather
than by transfer, and because where a margin trades against confidence this project takes
confidence. 1.0 survives only as the named before-column in sweep_the_pre_relapse_share.
"""


def _readout_corrected_logs(agent: str, s) -> float:
    """The kill at the readout the paper actually reported, not at the bundled label.

    Where the agent's own cohort reports a relapse interval as well as a survival, the relapse
    reading REPLACES the survival one. Where only a survival exists on one side, the figure is
    the CEILING of a bracket and this line scores at the FLOOR. See bone.readout.
    """
    from . import readout as _rd
    both = _rd.BOTH_READOUTS_IN_ONE_COHORT.get(agent)
    if both is None:
        logs = _kill.one_off_log_kill(s, THE_COHORT_GROWTH_RATE)
        return logs * PRE_RELAPSE_SHARE

    if both["relapse"][0] is not None:
        return _rd.kill_from_each_readout(
            THE_COHORT_GROWTH_RATE)[agent]["logs_from_time_to_relapse"]
    return _rd.bracket_for_an_agent_with_only_a_survival_reading(
        both["relapse"][1], s.control_days, THE_COHORT_GROWTH_RATE)["logs"]["floor"]


WHICH_END_OF_THE_BRACKET_THIS_LINE_SCORES = (
    "THE FLOOR, and the choice is the user's own standing preference where a margin trades "
    "against confidence. It is also the end the evidence points at: the two-year disease-free "
    "share, which was used in deriving neither end, lands at the floor rather than the ceiling. "
    "Scoring at the ceiling would have the programme clear three times as many dogs as the "
    "largest cohort in this disease measured free of disease at two years, which is not a "
    "difference of opinion about a prior -- a cleared dog is disease-free at every later day, so "
    "the predicted cleared share cannot exceed a measured disease-free share at any day."
)


THE_WINDOW_IS_NOT_A_CEILING_ON_A_ONE_OFF_KILL = (
    "AN EARLIER VERSION OF THIS FUNCTION CAPPED EVERY DELAY-DERIVED KILL at what a whole growth "
    "rate removes over the agent's own treatment window, and that was the two readings being "
    "mixed. Under the ONE-OFF reading, which this line has declared, a measured delay fixes the "
    "kill exactly: a one-off removal of X logs delays a tumour growing at g by X*ln(10)/g days, "
    "so a measured delay gives X = g*dt/ln(10) with nothing left to bound. The window ceiling "
    "belongs to the PROPORTIONAL reading, where the drug lowers the growth rate only while it is "
    "given, so its logs cannot exceed g*W/ln(10). Applying it to a one-off number cut radiation "
    "from 7.51 logs to 0.89 for a reason that was not about radiation. The ceiling is reported "
    "where it belongs, in bone.kill.what_the_window_can_buy, and a sibling line's cap of one "
    "whole growth rate is the same statement in the normalised form: both are ceilings on the "
    "PROPORTIONAL reading, and neither bounds a one-off kill. Radiation leaves this table "
    "anyway, for a reason that IS about radiation."
)


# ---------------------------------------------------------------------------------------------
# Programmes, built from agents that exist or are near-future, never from a theoretical one
# ---------------------------------------------------------------------------------------------

WHERE_AN_ARREST_ENTERS = (
    "AN ARREST DOES NOT MOVE A CELL ON THIS LINE, and the reason is worth more than the sweep. "
    "A cell here is closed by removing a burden, so what an agent has to beat is a NUMBER OF "
    "CELLS and not a rate; an arrest removes no cells, so it cannot close a cell however strong "
    "it is. On a sibling line the same correction moved 202 cells, because there the bar was a "
    "RATE COMPARISON, and against a rate an arrest is worth exactly as much as a kill of the same "
    "size. So the correction is right on both lines and its consequence is opposite, which means "
    "the thing to check is never the arrest itself but WHAT THE BAR IS MADE OF. Where it does "
    "enter here: the ten-year regrowth, which a 30% arrest cuts from 104 logs to 73, both of them "
    "far above the 6.3 logs of headroom, so holding stays ruled out either way; and the time an "
    "unfinished cell buys for the agent that follows it, which this table does not model."
)


@dataclass(frozen=True)
class Programme:
    name: str
    operation: str
    agents: tuple[str, ...]
    note: str = ""

    def tier_mix(self) -> dict[str, int]:
        mix: dict[str, int] = {}
        for a in self.agents:
            entry = next((c for c in _candidates.CANDIDATES if c.name == a), None)
            if entry is None:
                raise UnknownName(f"{a!r} is not in the candidate catalogue")
            mix[entry.tier] = mix.get(entry.tier, 0) + 1
        return mix


PROGRAMMES: tuple[Programme, ...] = (
    Programme(
        "the operation alone", _closure.AMPUTATED,
        ("amputation of the limb",),
        "the floor: 162 dogs, 11.5% alive at one year, 2.0% at two"),
    Programme(
        "standard care", _closure.AMPUTATED,
        ("amputation of the limb", "carboplatin, six doses, after amputation"),
        "what a dog with this disease is actually offered, and the arm every anchor measures"),
    Programme(
        "standard care with the macrophage activator", _closure.AMPUTATED,
        ("amputation of the limb", "carboplatin, six doses, after amputation",
         "macrophage activator in liposomes (L-MTP-PE)"),
        "the one randomised addition on this line with a positive result"),
    Programme(
        "standard care, the activator and an inhaled cytokine", _closure.AMPUTATED,
        ("amputation of the limb", "carboplatin, six doses, after amputation",
         "macrophage activator in liposomes (L-MTP-PE)",
         "inhaled interleukin-15, for visible lung spread"),
        "KEPT AS A FAILED PROGRAMME, NOT AS A CANDIDATE. It adds a delivery route that reaches "
        "the lung without passing through the marrow, and the drug it uses was tested in exactly "
        "this setting and did worse than the historical control, so the trial was stopped. The "
        "guard names it; the row stays so that the next reader sees the test was run"),
    Programme(
        "standard care, the activator and a scavenger-cell release", _closure.AMPUTATED,
        ("amputation of the limb", "carboplatin, six doses, after amputation",
         "macrophage activator in liposomes (L-MTP-PE)",
         "a blocker of the do-not-eat-me signal, built for the dog"),
        "pairs an agent that brings scavenger cells with one that releases their brake; the "
        "blocker is near-future and has no dog exposure, so its harm is undeclared"),
    Programme(
        "the activator, a bone-seeker and a beam", _closure.AMPUTATED,
        ("amputation of the limb", "carboplatin, six doses, after amputation",
         "macrophage activator in liposomes (L-MTP-PE)",
         "bone-seeking samarium-153",
         "focused radiation to the primary instead of surgery"),
        "built to answer the five sites nothing else reaches: the bone-seeker is the only agent "
        "here that a mineralised deposit takes up, and a beam is the only thing that reaches "
        "behind an intact barrier. Both arrive and neither carries a kill in logs, so this "
        "programme is what shows the open cells moving from a delivery problem to an evidence "
        "one, which is a different search"),
    Programme(
        "the limb kept, with the artery infusion", _closure.LIMB_KEPT,
        ("limb-sparing surgery with an implant or graft",
         "cisplatin into the limb artery, with radiation, before limb-sparing surgery",
         "carboplatin, six doses, after amputation"),
        "the only programme here with an uncapped kill, measured as a concentration in the "
        "resected bone itself; the systemic agent is the same drug given the same way"),
)


def _mechanism_of(agent: str) -> str:
    """How this agent is delivered, which is what decides the sites it reaches."""
    if agent in _reach.SURGICAL_TERRITORY:
        return _reach.BY_CUTTING_IT_OUT
    if agent in ("focused radiation to the primary instead of surgery",
                 "focused ultrasound that breaks the tumour up (histotripsy)",
                 "microwave heating of the primary", "microwave heating of a lung deposit"):
        return _reach.LOCAL_FIELD
    if agent.startswith("inhaled"):
        return _reach.INHALED
    if agent == "bone-seeking samarium-153":
        return _reach.BONE_SEEKING
    if agent.startswith("cisplatin into the limb artery"):
        return _reach.INTO_THE_LIMB_ARTERY
    return _reach.BY_VEIN_OR_MOUTH


CLOSED = "CLOSED"
PARTIAL = "PARTIALLY CLOSED"
OPEN_UNREACHED = "OPEN: nothing in the programme gets there"
OPEN_NO_KILL = "OPEN: what gets there carries no kill"
OPEN_MARKS = (OPEN_UNREACHED, OPEN_NO_KILL)
WHY_OPEN_IS_TWO_MARKS = (
    "An open cell has two quite different causes and one word for them hides which. Nothing "
    "REACHING the site is a delivery problem, answered by a route or a beam. Something reaching "
    "but carrying no kill is an evidence problem, answered by a measurement or another agent. "
    "The first version of this table marked both OPEN, and the count then said nothing about "
    "what would close them."
)


def score_cell(route: str, site: Site, programme: Programme, d: Draw) -> dict:
    """One route at one site under one programme, for one dog."""
    required = d.starting_burden_log10
    reaching, defeated, delivered = [], [], 0.0
    for agent in programme.agents:
        if not _reach.reaches(_mechanism_of(agent), site, agent):
            continue
        if not _closure.the_site_exists_under(site, programme.operation):
            continue
        if agent in _closure.AGENT_EFFECTORS and _closure.why_this_pairing_fails(route, agent):
            defeated.append(agent)
            continue
        reaching.append(agent)
        delivered += logs_at(agent, site, d, BACKBONE_COMPARATOR.get(programme.name))
    if not reaching:
        mark = OPEN_UNREACHED
    elif delivered >= required:
        mark = CLOSED
    elif delivered > 0.0:
        mark = PARTIAL
    else:
        mark = OPEN_NO_KILL
    return {
        "route": route, "site": site.name, "programme": programme.name,
        "mark": mark,
        "logs_required": required,
        "logs_delivered": delivered,
        "agents_that_reach_and_survive_the_route": tuple(reaching),
        "agents_the_route_defeats": tuple(defeated),
    }


def score(programme: Programme, d: Draw | None = None) -> dict:
    """Every cell under one programme, counted rather than summarised by its binding cell."""
    d = d or draw_one()
    cells, marks = [], {CLOSED: 0, PARTIAL: 0, OPEN_UNREACHED: 0, OPEN_NO_KILL: 0}
    unscored: list[str] = []
    for row in _sites.SITE_ROWS:
        if row.mark in (_sites.NOT_APPLICABLE, _sites.OUT_OF_SCOPE):
            continue
        if not _closure.the_site_exists_under(row.site, programme.operation):
            continue
        if HOW_OFTEN.get(row.site.name, (None,))[0] in LEFT_UNSCORED:
            unscored.append(row.site.name)
            continue
        for route in (e.key for e in _escapes.ESCAPES if e.kind == _escapes.CELL_ROUTE):
            cell = score_cell(route, row.site, programme, d)
            cells.append(cell)
            marks[cell["mark"]] += 1
    worst = min((c for c in cells if c["mark"] != CLOSED),
                key=lambda c: c["logs_delivered"] - c["logs_required"], default=None)
    carrying, silent = [], []
    for a in programme.agents:
        (carrying if any(e.agent == a and e.control_days and e.treated_days
                         and a not in _kill.NOT_IN_DAYS and a not in _kill.ARREST_AGENTS
                         for e in _kill.EFFECT_SOURCES) else silent).append(a)
    try:
        assert_no_agent_is_a_measured_negative_here(programme)
        negative = ""
    except AnAgentWithAMeasuredNegativeInThisSetting as exc:
        negative = str(exc)
    return {
        "programme": programme.name,
        "operation": programme.operation,
        "tier_mix": programme.tier_mix(),
        "a_measured_negative_in_this_setting": negative,
        "agents_carrying_a_kill_in_logs": tuple(carrying),
        "agents_that_change_no_cell": tuple(silent),
        "cells": len(cells),
        "cell_rows": tuple(cells),
        "marks": marks,
        "open_cells": marks[OPEN_UNREACHED] + marks[OPEN_NO_KILL],
        "share_closed": marks[CLOSED] / len(cells) if cells else 0.0,
        "the_cell_that_binds": worst,
        "sites_left_unscored": tuple(unscored),
        "why_they_are_unscored": WHY_A_THIN_SITE_IS_LEFT_UNSCORED if unscored else "",
        "draw": d,
    }


def compare(d: Draw | None = None) -> dict:
    """Every programme side by side, compared on the COUNT and not on the binding cell."""
    d = d or draw_one()
    rows = [score(p, d) for p in PROGRAMMES]
    return {
        "draw": {"growth": d.growth, "burden": d.starting_burden_log10,
                 "distant_credit": d.distant_credit, "arrest": d.arrest_fraction},
        "rows": tuple({"programme": r["programme"], "cells": r["cells"],
                       "closed": r["marks"][CLOSED], "partial": r["marks"][PARTIAL],
                       "open_unreached": r["marks"][OPEN_UNREACHED],
                       "open_no_kill": r["marks"][OPEN_NO_KILL],
                       "binding": (r["the_cell_that_binds"] or {}).get("route")}
                      for r in rows),
        "why_the_count_and_not_the_binding_cell":
            "a mixture can move the number of open cells a long way while the cell that happens "
            "to bind barely changes, so a verdict read off the binding cell alone misses most of "
            "what a programme did",
    }


def sweep_the_arrest(fractions: tuple[float, ...] = (0.0, 0.1, 0.2, 0.3, 0.5),
                     programme: Programme | None = None) -> dict:
    """An arrest is swept rather than assumed, with zero reproducing the model as it stands.

    THE DOG IS HELD FIXED across the sweep. Drawing a fresh dog at each arrest fraction varies
    the growth rate and the burden as well, which is how a sweep comes out non-monotone and says
    nothing. The first version of this function did exactly that.
    """
    programme = programme or PROGRAMMES[2]
    base = draw_one(random.Random(17), arrest_fraction=0.0)
    out = []
    for f in fractions:
        d = Draw(base.growth, base.starting_burden_log10, base.distant_credit, f,
                 base.comparator_shape)
        r = score(programme, d)
        out.append({"arrest_fraction": f, "closed": r["marks"][CLOSED],
                    "partial": r["marks"][PARTIAL], "open": r["open_cells"],
                    "growth_a_route_must_clear": d.growth_under_any_arrest,
                    "regrowth_over_ten_years_in_logs":
                        d.growth_under_any_arrest * 3650.0 / math.log(10.0)})
    return {
        "programme": programme.name,
        "rows": tuple(out),
        "zero_reproduces_the_model": out[0]["arrest_fraction"] == 0.0,
        "the_count_does_not_move": len({r["closed"] for r in out}) == 1,
        "where_the_arrest_does_and_does_not_enter": WHERE_AN_ARREST_ENTERS,
        "what_an_arrest_does_here": "it lowers the growth rate every route and site has to clear, "
                                   "so it helps the whole table at once; it removes no cells and "
                                   "so does nothing to the ten-year arithmetic",
    }


def why_some_programmes_score_alike() -> dict:
    """Two programmes with the same counts are not a bug in the scorer.

    An agent moves a cell only if it carries a kill that can be put in logs. Three of this
    line's additions do not: the inhaled cytokine and the scavenger-cell blocker have no effect
    source at all, and the artery infusion's evidence is a necrosis fraction in resected bone
    rather than a survival difference, so no number of days can be read off it. They are in the
    catalogue, they reach sites the others do not, and they still change no cell. That is the
    honest reading of the evidence, not a gap in the arithmetic, and it is why an open-cell count
    must be reported next to the list of agents that contributed nothing to it.
    """
    out = {}
    for p in PROGRAMMES:
        r = score(p, draw_one())
        out[p.name] = {"carrying": r["agents_carrying_a_kill_in_logs"],
                       "silent": r["agents_that_change_no_cell"]}
    return out


def verify_the_scoring_bites() -> dict:
    """Checks that each refusal in front of the scorer actually refuses something."""
    d = draw_one()
    checks: dict[str, bool] = {}

    checks["the operation alone closes nothing"] = (
        score(PROGRAMMES[0], d)["marks"][CLOSED] == 0)

    base = score(PROGRAMMES[1], d)
    better = score(PROGRAMMES[2], d)
    # An agent with a kill must move SOME count. It used to be checked against the closed count
    # alone, which passed only while kills were read off whole survival differences; with the
    # readout correction nothing closes, so an agent with a real kill now moves cells out of
    # OPEN and into SHORT instead. Checking the closed count alone would read "this agent does
    # nothing" when what changed is the size of every kill on the line.
    checks["an agent with a kill moves the count"] = (
        better["marks"][CLOSED] > base["marks"][CLOSED]
        or better["marks"][PARTIAL] > base["marks"][PARTIAL])
    checks["and the move is out of open rather than into closed, under the corrected readout"] = (
        sum(better["marks"][m] for m in OPEN_MARKS)
        < sum(base["marks"][m] for m in OPEN_MARKS))

    checks["an agent with no kill moves no cell"] = (
        score(PROGRAMMES[3], d)["marks"] == better["marks"])
    reaching_more = score(
        next(p for p in PROGRAMMES if p.name == "the activator, a bone-seeker and a beam"), d)
    checks["an open cell says which of the two reasons it is open for"] = (
        reaching_more["marks"][OPEN_UNREACHED] > 0
        and reaching_more["marks"][OPEN_NO_KILL] > 0)

    cells = [score_cell(r, s.site, PROGRAMMES[2], d)
             for s in _sites.SITE_ROWS if s.mark not in (_sites.NOT_APPLICABLE,
                                                         _sites.OUT_OF_SCOPE)
             for r in (e.key for e in _escapes.ESCAPES if e.kind == _escapes.CELL_ROUTE)]
    checks["the pairing guard takes agents off cells"] = any(
        c["agents_the_route_defeats"] for c in cells)
    checks["a site out of reach has nothing on it"] = any(
        not c["agents_that_reach_and_survive_the_route"] for c in cells)

    fast = Draw(0.12, 6.0, 1.0, 0.0, 1.0)
    slow = Draw(0.04, 6.0, 1.0, 0.0, 1.0)
    a = "carboplatin, six doses, after amputation"
    checks["the kill does not move with the dog, because the kill is what transfers"] = (
        abs(logs_at(a, Site.LUNG, fast) - logs_at(a, Site.LUNG, slow)) < 1e-12)

    checks["a local agent's survival readout carries no kill anywhere"] = all(
        logs_at(x, st, fast) == 0.0 for x in LOCAL_AGENTS_WITH_A_SURVIVAL_READOUT
        for st in (Site.PRIMARY, Site.LUNG, Site.DISTANT_BONE))

    # The window must not cap a one-off kill. This is checked on the UNCORRECTED figure, because
    # the readout correction legitimately brings this agent below its own window ceiling and the
    # question here is whether the window is being applied as a cap at all, not how large the
    # kill is. Reading it off logs_at would conflate the two and the check would start passing
    # for the wrong reason, or failing for one.
    _row = next(x for x in _kill.EFFECT_SOURCES if x.agent == a)
    checks["the one-off kill is not capped by the treatment window"] = (
        _kill.one_off_log_kill(_row, THE_COHORT_GROWTH_RATE)
        > THE_COHORT_GROWTH_RATE * _kill.TREATMENT_WINDOW[a][0][1] / math.log(10.0))

    checks["an arrest lowers the bar and removes no cells"] = (
        Draw(0.1, 6.0, 1.0, 0.3, 1.0).growth_under_any_arrest < 0.1
        and logs_at("sirolimus added to standard care", Site.LUNG, d) == 0.0)

    return {"checks": checks, "all_pass": all(checks.values())}


# ---------------------------------------------------------------------------------------------
# How often a site is involved at all, before any plan is built for it
# ---------------------------------------------------------------------------------------------

SUBSTANTIAL = "a substantial share of the dogs that spread"
REAL_BUT_SMALL = "named in more than one series, in small numbers"
BREED_CONDITIONED = "shown in one breed and not in the others"
ONE_CASE_ONLY = "one reported dog"
NO_COUNT_OF_ITS_OWN = "no count of its own; bundled with another site in the source"

LEFT_UNSCORED = (ONE_CASE_ONLY, NO_COUNT_OF_ITS_OWN)

HOW_OFTEN: dict[str, tuple[str, str]] = {
    "DISTANT_BONE": (SUBSTANTIAL,
        "about 40% of the dogs with spread had new bone sites, and 13 of 71 had spread mainly to "
        "bone; a metabolic scan found suspicious bone lesions in 10 of 66 dogs at staging that "
        "whole-body CT missed"),
    "VERTEBRA": (REAL_BUT_SMALL,
        "named among the bone sites in the 83-dog necropsy series, 3 dogs in a 9-dog radiation "
        "series, one dog paralysed by a neck deposit"),
    "BRAIN": (BREED_CONDITIONED,
        "7% of Rottweilers against 0% of every other breed in a 258-dog review, and 1 of 26 in "
        "the Brazilian series"),
    "MENINGES": (NO_COUNT_OF_ITS_OWN,
        "recorded together with brain tissue in the 83-dog necropsy series"),
    "EYE": (ONE_CASE_ONLY,
        "one dog, whose deposit in the front of the eye appeared months before spread anywhere "
        "else and was first read as a different tumour"),
}

WHY_A_THIN_SITE_IS_LEFT_UNSCORED = (
    "A SITE RESTING ON ONE DOG IS NOT SCORED EITHER WAY. Marking it closed needs a flattering "
    "guess and marking it open needs an unflattering one, and the honest reading of one case is "
    "that the rate is unknown rather than high or low. The same goes for a site with no count of "
    "its own: the meninges are recorded together with brain tissue in the only necropsy series "
    "that counts them, so a meningeal rate here would be the brain's rate wearing another label, "
    "which is this project's bundling fault one level down. On this line the rule takes the eye "
    "and the meninges out of the open column, 50 of the 125 cells, and it does NOT take out the "
    "brain: a 7% rate in Rottweilers against 0% in every other breed of a 258-dog review is a "
    "measured rate conditioned on breed, not a thin one, and this tumour's breeds are exactly "
    "where the predisposition sits. What is left genuinely open is bone: the distant skeleton at "
    "about 40% of the dogs that spread, and the vertebrae."
)


def how_often_marked(site_name: str) -> str:
    if site_name not in HOW_OFTEN:
        raise UnknownName(f"{site_name} has no recorded involvement rate on this line")
    return HOW_OFTEN[site_name][0]


# ---------------------------------------------------------------------------------------------
# Holding and clearing are two verdicts, and this line answers them in opposite directions
# ---------------------------------------------------------------------------------------------

HOLDING_AND_CLEARING = (
    "HOLDING AND CLEARING ARE NOT A STRONG AND A WEAK VERSION OF ONE VERDICT, and on this line "
    "they come out opposite ways round, which is why both are on every cell. HOLDING asks "
    "whether the kill per day beats the growth per day while the drug is being given: no agent "
    "here does, and that is a theorem rather than a finding, because a kill read off a survival "
    "difference satisfies k = g(1 - T0/T1), which is below g for any finite delay. CLEARING asks "
    "how many cells are left when dosing stops: in logs over the window each agent is actually "
    "given, the strongest deliver 85-96% of the 5.7-6.3 logs the burden requires, so clearing is "
    "nearly reached and is what every closed cell on this line rests on. A sibling line found the "
    "reverse, holding in 87% of its prior and clearing in under 1%, and the reason the two lines "
    "differ is the course: this disease is treated by taking the limb off and giving a short "
    "adjuvant course, so the dosing stops by design and a holding verdict would describe a state "
    "no dog is left in. The toxicity budget makes that structural rather than conventional."
)


def holding_margin(agent: str) -> dict:
    """Does this agent's kill per day beat the growth per day while it is being given."""
    rows = [s for s in _kill.EFFECT_SOURCES
            if s.agent == agent and s.control_days and s.treated_days
            and agent not in _kill.NOT_IN_DAYS]
    if not rows:
        return {"agent": agent, "holds": False, "rate": 0.0,
                "why": "no retrievable delay, so no rate can be read at all"}
    rate = max(_kill.net_effect_proportional(s, THE_COHORT_GROWTH_RATE) for s in rows)
    window, basis = _kill.TREATMENT_WINDOW.get(agent, (_kill.UNRETRIEVED, "not retrieved"))
    return {
        "agent": agent, "rate": rate, "growth": THE_COHORT_GROWTH_RATE,
        "holds": rate > THE_COHORT_GROWTH_RATE,
        "share_of_growth_removed": rate / THE_COHORT_GROWTH_RATE,
        # THE DAY THE RATE STOPS, carried with the rate rather than left in another module.
        "runs_until_day": None if window == _kill.UNRETRIEVED else float(window[1]),
        "window_basis": basis,
        "why": "a kill read from a survival difference is g*(1 - T0/T1), below g for any finite "
               "delay, so it can never hold on its own",
    }


EACH_HORIZON_TAKES_THE_FIGURE_THAT_BELONGS_TO_IT = (
    "A HOLDING MARGIN IS A STATEMENT ABOUT A DAY, NOT ABOUT A PROGRAMME. It says the treatment "
    "beats the tumour while the treatment is going in, which is the right answer at thirty days "
    "and the wrong one at ten years, because the toxicity budget forces the course to stop and a "
    "held tumour resumes the day it does. Worse, SUMMING RATES ACROSS AGENTS ASSERTS THEY ARE ALL "
    "RUNNING AT ONCE: six doses of chemotherapy end at about day 126, so a sum that includes it "
    "is a claim about the first four months and nothing later. So the holding verdict is reported "
    "per horizon, with only the agents actually running on that day in the sum, and the ten-year "
    "answer is whatever is still being given at day 3,650 -- which on this line is one agent given "
    "as maintenance, and its measured effect is 8% of the growth rate."
)


def holding_at(day: float, programme: Programme) -> dict:
    """Which agents are still running on that day, and whether what remains holds."""
    held = [holding_margin(a) for a in programme.agents]
    running, stopped, unknown = [], [], []
    for h in held:
        if h["rate"] <= 0.0:
            continue
        if h["runs_until_day"] is None:
            unknown.append(h)
        elif h["runs_until_day"] >= day:
            running.append(h)
        else:
            stopped.append(h)
    total = sum(h["rate"] for h in running)
    return {
        "day": day,
        "agents_still_running": tuple(h["agent"] for h in running),
        "agents_already_finished": tuple(h["agent"] for h in stopped),
        "agents_whose_schedule_was_never_retrieved": tuple(h["agent"] for h in unknown),
        "sum_of_the_rates_still_running": total,
        "growth": THE_COHORT_GROWTH_RATE,
        "holds_on_that_day": total > THE_COHORT_GROWTH_RATE,
        "note": EACH_HORIZON_TAKES_THE_FIGURE_THAT_BELONGS_TO_IT,
    }


def holding_over_the_horizons(programme: Programme,
                              days: tuple = (30, 90, 180, 365, 730, 1095, 1825, 3650)) -> dict:
    """The holding verdict at every horizon this line reports, which is the honest form."""
    rows = [holding_at(float(d), programme) for d in days]
    return {
        "programme": programme.name,
        "rows": rows,
        "last_day_it_holds": max((r["day"] for r in rows if r["holds_on_that_day"]), default=None),
        "holds_at_ten_years": rows[-1]["holds_on_that_day"],
        "what_is_left_at_ten_years": rows[-1]["agents_still_running"],
        "why": EACH_HORIZON_TAKES_THE_FIGURE_THAT_BELONGS_TO_IT,
    }


def both_verdicts(programme: Programme, d: Draw | None = None) -> dict:
    """The holding and the clearing verdict for one programme, side by side."""
    d = d or draw_one()
    held = tuple(holding_margin(a) for a in programme.agents)
    together = sum(h["rate"] for h in held)
    r = score(programme, d)
    return {
        "programme": programme.name,
        "holding": {
            "any_agent_alone": any(h["holds"] for h in held),
            "all_of_them_together": together > THE_COHORT_GROWTH_RATE,
            "sum_of_rates": together,
            "growth": THE_COHORT_GROWTH_RATE,
            "note": "summing these rates is the generous reading and is reported for that reason; "
                    "it assumes the agents act independently on the same cells",
        },
        "clearing": {
            "cells_closed": r["marks"][CLOSED],
            "cells_short": r["marks"][PARTIAL],
            "logs_required": d.starting_burden_log10,
        },
        "they_disagree": (together > THE_COHORT_GROWTH_RATE) != (r["marks"][CLOSED] > 0),
        "what_this_means": HOLDING_AND_CLEARING,
    }


# ---------------------------------------------------------------------------------------------
# Robustness is a property of how the dose is spread, not of the margin
# ---------------------------------------------------------------------------------------------

def how_the_kill_is_distributed(programme: Programme, site: Site = Site.LUNG,
                               d: Draw | None = None) -> dict:
    """How much of a programme's delivered kill rests on its single largest contributor.

    A programme leaning on one agent and a programme spreading the same total over four are not
    equally robust to an uncertain input, and a margin cannot tell them apart. A sibling line
    found the spread programme clearing where the concentrated one did not, which is the reverse
    of how the two had been described all along.
    """
    d = d or draw_one()
    shares = {a: logs_at(a, site, d, BACKBONE_COMPARATOR.get(programme.name))
              for a in programme.agents}
    total = sum(shares.values())
    if total <= 0.0:
        return {"programme": programme.name, "delivers_nothing_here": True}
    frac = {a: v / total for a, v in shares.items() if v > 0}
    largest = max(frac.values())
    return {
        "programme": programme.name,
        "agents_contributing": len(frac),
        "share_from_the_largest": largest,
        "herfindahl": sum(v * v for v in frac.values()),
        "total_logs": total,
        "concentrated": largest > 0.6,
        "why_it_matters": "if the largest contributor is the uncertain one, the programme's "
                          "verdict is that agent's verdict however good the total looks",
    }


# ---------------------------------------------------------------------------------------------
# A strength measured in advanced disease cannot be carried into a better-prognosis stratum
# ---------------------------------------------------------------------------------------------

THE_INVERSION_TEST = (
    "EVERY DELAY ON THIS LINE WAS MEASURED IN A COHORT, AND EVERY CELL IS SCORED IN A "
    "MICROMETASTATIC STATE, so each transfer has to be checked in the direction it is being "
    "made. The test is exact rather than a judgement: a delay-derived strength is a RATIO, "
    "T1/T0, so applying it to another stratum means multiplying that stratum's own comparator by "
    "the same ratio and asking whether the implied absolute survival is possible. A ratio read "
    "off dogs with gross disease and applied where the comparator is already long implies an "
    "absolute survival nobody has seen, and the error always runs the generous way."
)

# The comparator in each destination stratum, in days, from this line's own anchors.
DESTINATION_COMPARATORS: dict[str, tuple[float, str]] = {
    "amputation alone": (134.0, "162 dogs, Spodnick 1992"),
    "amputation with carboplatin": (321.0, "48 dogs, Bergman 1996, median survival"),
    "a dog surviving its first year": (243.0 + 365.0,
        "90 one-year survivors ran a further 243 days at the median, Culp 2014"),
    "the long tail": (1899.0, "the longest survivor in that series of 90"),
}

LONGEST_SURVIVAL_EVER_REPORTED_HERE = (1899.0, "Culp 2014, 90 one-year survivors, range to 1,899 "
                                               "days")

TWO_RATIOS_ONE_AGENT = (
    "THE INVERSION TEST FOUND A LIVE CASE ON THIS LINE AND IT IS THE STRONGEST AGENT IN THE "
    "TABLE. The macrophage activator has two randomised sources with two control arms: one whose "
    "placebo dogs ran 77 days and one whose placebo dogs ran 298. The first gives a ratio of "
    "2.88 and the second 1.47, from the same agent in the same disease. Seventy-seven days is "
    "SHORTER THAN AMPUTATION ALONE in this line's own 162-dog cohort, so that trial's control "
    "arm was doing worse than taking the limb off and nothing else, and its ratio is a statement "
    "about a sicker group of dogs. Taking the larger of two ratios is how a strength measured in "
    "advanced disease walks into a better-prognosis stratum, and this module did exactly that "
    "until the test was run. The source is now chosen by whose comparator is nearest the stratum "
    "being scored, and the generous reading is reported beside it rather than deleted, because "
    "which of the two is right is a question about those two cohorts and not about this code."
)


def inversion_test(agent: str, destination: str = "amputation with carboplatin") -> dict:
    """Carry this agent's measured ratio into another stratum and see what it implies."""
    rows = [s for s in _kill.EFFECT_SOURCES
            if s.agent == agent and s.control_days and s.treated_days
            and agent not in _kill.NOT_IN_DAYS]
    if not rows:
        return {"agent": agent, "no_ratio": True}
    if destination not in DESTINATION_COMPARATORS:
        raise UnknownName(f"{destination!r} is not a stratum with a comparator on this line")
    base, basis = DESTINATION_COMPARATORS[destination]
    # THE SOURCE IS CHOSEN BY HOW CLOSE ITS OWN COMPARATOR IS TO THE DESTINATION, not by which
    # ratio is largest. Taking the largest is what carries a strength measured in a sicker cohort
    # into a healthier one, and on this line it is not hypothetical: see TWO_RATIOS_ONE_AGENT.
    worst = min(rows, key=lambda s: abs(s.control_days - base))
    generous = max(rows, key=lambda s: s.treated_days / s.control_days)
    ratio = worst.treated_days / worst.control_days
    implied = base * ratio
    longest, longest_basis = LONGEST_SURVIVAL_EVER_REPORTED_HERE
    return {
        "agent": agent,
        "measured_in": f"{worst.control_days:.0f} vs {worst.treated_days:.0f} days",
        "ratio": ratio,
        "destination": destination,
        "destination_comparator": base,
        "destination_basis": basis,
        "implied_survival_days": implied,
        "the_generous_reading": {
            "ratio": generous.treated_days / generous.control_days,
            "measured_in": f"{generous.control_days:.0f} vs {generous.treated_days:.0f} days",
            "implied_survival_days": base * generous.treated_days / generous.control_days,
            "is_a_different_source": generous is not worst,
        },
        "longest_ever_reported": longest,
        "possible": implied <= longest,
        "verdict": ("the ratio can be carried as given" if implied <= longest else
                    f"CEILING ONLY: carried into {destination!r} this ratio implies "
                    f"{implied:.0f} days, against a longest survival ever reported here of "
                    f"{longest:.0f} ({longest_basis}), so the strength belongs to the cohort it "
                    f"was measured in and may be used only as an upper bound"),
    }


def which_transfers_survive_the_inversion(
        destination: str = "amputation with carboplatin") -> dict:
    rows = [inversion_test(a, destination) for a in HOW_MEASURED]
    tested = [r for r in rows if not r.get("no_ratio")]
    return {
        "destination": destination,
        "tested": len(tested),
        "carryable": tuple(r["agent"] for r in tested if r["possible"]),
        "ceiling_only": tuple(r["agent"] for r in tested if not r["possible"]),
        "the_test": THE_INVERSION_TEST,
        "rows": tuple(sorted(tested, key=lambda r: -r["implied_survival_days"])),
    }


# ---------------------------------------------------------------------------------------------
# Three things the scoring must not do, each from a defect found on another line
# ---------------------------------------------------------------------------------------------

class TheSameMeasurementChargedTwice(Exception):
    """Two agents summed on a verdict whose kills come from one measurement."""


class AnAgentWithAMeasuredNegativeInThisSetting(Exception):
    """A programme carrying an agent this disease has already tested and found not to help."""


def _input_identity(source) -> tuple:
    """What a kill IS, independent of which agent is credited with it.

    GROUP BY THE INPUT, NEVER BY THE AGENT. Two agents whose kills come from the same trial arm
    are two names for one measurement, and summing them charges that measurement twice. On this
    line it is not hypothetical: sirolimus and carboplatin both read off LeBlanc's 324-dog trial,
    where the sirolimus arm's comparator IS the carboplatin arm, and toceranib reads off a trial
    whose control arm is the same backbone again.
    """
    return (source.measured_at, round(source.control_days or 0.0, 1),
            round(source.treated_days or 0.0, 1))


def the_same_measurement_twice(programme: Programme) -> dict:
    """Which agents in this programme would charge one measurement more than once."""
    seen: dict[tuple, list[str]] = {}
    for a in programme.agents:
        for s in _kill.EFFECT_SOURCES:
            if s.agent != a or not (s.control_days and s.treated_days):
                continue
            if a in _kill.NOT_IN_DAYS or a in _kill.ARREST_AGENTS:
                continue
            seen.setdefault(_input_identity(s), []).append(a)
    shared = {k: v for k, v in seen.items() if len(set(v)) > 1}
    return {
        "programme": programme.name,
        "distinct_inputs": len(seen),
        "inputs_shared_by_more_than_one_agent": len(shared),
        "the_agents_sharing_them": tuple(tuple(sorted(set(v))) for v in shared.values()),
        "why": _input_identity.__doc__.split("\n\n")[1].strip() if _input_identity.__doc__ else "",
    }


def assert_no_measurement_is_charged_twice(programme: Programme) -> None:
    out = the_same_measurement_twice(programme)
    if out["inputs_shared_by_more_than_one_agent"]:
        raise TheSameMeasurementChargedTwice(
            f"{programme.name!r} sums agents whose kills come from one measurement: "
            f"{out['the_agents_sharing_them']}")


def assert_no_agent_is_a_measured_negative_here(programme: Programme) -> None:
    """A measured negative is the strongest evidence this line holds, and it may not be a zero.

    An agent that a randomised or controlled trial in THIS disease has already tested in THIS
    setting and found not to help is not merely an agent with no kill: it is an agent with a
    result. The scorer gives it zero logs either way, so it changes no cell and reads as inert,
    which is exactly how a tested-and-failed agent survives in a programme.
    """
    bad = []
    for a in programme.agents:
        for name in _escapes.WHAT_EACH_NEGATIVE_TEACHES:
            if a == name:
                bad.append((a, "the entry itself is a measured negative"))
            elif _same_drug(a, name) and _is_the_adjuvant_setting(name):
                # The catalogue holds the same drug twice, under two settings, and the
                # programme used the name measured in the other one.
                bad.append((a, f"the same drug is a measured negative under the name {name!r}, "
                               "and this programme gives it in that setting"))
    if bad:
        raise AnAgentWithAMeasuredNegativeInThisSetting(
            f"{programme.name!r} contains {[b[0] for b in bad]}, which this line records as a "
            f"measured negative")


ADJUVANT_WORDING = ("added to amputation", "after amputation", "added to standard care",
                    "before limb-sparing surgery")


def _is_the_adjuvant_setting(name: str) -> bool:
    return any(w in name for w in ADJUVANT_WORDING)


def _same_drug(a: str, b: str) -> bool:
    """Whether two catalogue entries name the same drug given in different settings."""
    head_a = a.split(",")[0].strip().lower()
    head_b = b.split(",")[0].strip().lower()
    return head_a == head_b and a != b


def programmes_carrying_a_tested_and_failed_agent() -> dict:
    """Run the negative check over every programme and say what it finds."""
    out = {}
    for p in PROGRAMMES:
        try:
            assert_no_agent_is_a_measured_negative_here(p)
            out[p.name] = "no agent here has been tested and found not to help"
        except AnAgentWithAMeasuredNegativeInThisSetting as e:
            out[p.name] = str(e)
    return {
        "by_programme": out,
        "the_near_miss": (
            "THE INHALED CYTOKINE IS IN THIS CATALOGUE TWICE and the two entries point opposite "
            "ways. Given to dogs with visible lung deposits it produced one complete response "
            "lasting over a year, one partial and five stable of 18, which is the only "
            "SHRINKAGE-measured result anywhere in this line's record at the site that kills "
            "these dogs. Added to amputation and chemotherapy, in the adjuvant setting every "
            "cell here is scored in, it was WORSE than the historical control for both "
            "relapse-free and overall survival and the trial was stopped. The programme built "
            "to test a delivery route used the adjuvant name, so it carried a tested-and-failed "
            "agent, and the scorer could not see it: an agent with no retrievable kill and an "
            "agent with a measured negative both deliver zero logs and both change no cell. "
            "That is how a failed agent survives in a programme, and it is why the check is a "
            "guard rather than a note."),
    }


def sweep_the_pre_relapse_share() -> dict:
    """Every programme re-scored at each share of a survival difference that is cell killing.

    The grid did not move when the two CHECKABLE agents were corrected, because the cells that
    close are carried by the macrophage activator and the agents that fell were already short.
    That is the finding, not a reassurance: the closure rests on the one kill the correction
    cannot reach directly. This sweep reaches it by transfer instead.
    """
    from . import readout as _rd
    global PRE_RELAPSE_SHARE
    shares = {"as carried, the whole survival difference": 1.0}
    for name, (share, _src) in _rd.PRE_RELAPSE_SHARE_OF_A_SURVIVAL_DIFFERENCE.items():
        shares[name] = share
    original, rows = PRE_RELAPSE_SHARE, []
    try:
        for label, share in shares.items():
            PRE_RELAPSE_SHARE = share
            for programme in PROGRAMMES:
                marks = score(programme)["marks"]
                rows.append({"share": share, "share_named": label,
                             "programme": programme.name,
                             "closed": marks[CLOSED],
                             "short": marks[PARTIAL],
                             "nothing_arrives": marks[OPEN_UNREACHED],
                             "arrives_with_no_kill": marks[OPEN_NO_KILL]})
    finally:
        PRE_RELAPSE_SHARE = original
    # Ranked by closed cells, then by fewest cells left open, so that a programme which closes
    # nothing because it REACHES nothing cannot win a tie against one that reaches every site.
    def rank(r: dict) -> tuple:
        return (r["closed"], -(r["nothing_arrives"] + r["arrives_with_no_kill"]))

    best = {}
    for r in rows:
        key = r["share_named"]
        if key not in best or rank(r) > rank(best[key]):
            best[key] = r
    return {
        "rows": rows,
        "best_programme_at_each_share": best,
        "closure_survives_every_share": all(v["closed"] > 0 for v in best.values()),
        "direction": _rd.DIRECTION_OF_THE_TRANSFER,
    }
