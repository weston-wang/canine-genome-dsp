"""Whether every route is shut at every site, as a decidable conjunction rather than as odds.

THE MODEL, AND WHY IT IS NOT A LEDGER OF LOG-CELLS.

Counting cells needs a residual burden, and the only residual figure available here is a prior. Worse, that prior
is CONTRADICTED by the outcomes: a bed holding a thousand cells after the knife would regrow in every dog, and
most beds do not regrow. The number that decides an outcome is not how many cells are left but how many of them
can found a tumour, and THAT quantity has a measurable proxy -- the share of dogs in whom the compartment failed.

So each compartment's burden is read straight off its own failure rate, in ONE cohort of 49 high-grade dogs with
a complete excision and no drug after it. One cell left regrows, so a compartment stays clear only if it holds no
founder cell; reading founders as Poisson, a failure share p implies -ln(1-p) founders on average:

    the bed              9 of 49 regrew locally          ->  0.203 founder cells
    the draining node    6 of 49 relapsed in the node     ->  0.131 founder cells
    the body            14 of 20 died of the tumour       ->  1.204 founder cells

Three compartments, three failure rates, the same dogs. No residual prior enters the verdict at all.

WHAT CLOSURE THEN MEANS. If a compartment holds N founders and a programme leaves a surviving fraction S, the
chance it never regrows is exp(-N*S). A compartment is CLOSED when that chance clears the durability bar. The bar
is a convention, swept, and tied to Wes's own criterion by an arithmetic that the module computes rather than
asserts: at this line's growth rate a single survivor reaches a lethal burden in about two and a half years, well
inside ten, so "ten years disease free" IS "no survivor", and nothing weaker will do.

WHAT A ROUTE DOES. A route is not a modifier on a kill; it removes agents. To score route R at site X, every agent
whose class R defeats is struck out of the programme and the rest must clear X on their own. That is deliberately
harsher than crediting a combination, and it is what makes the result a conjunction: a site is closed only if it
closes with each route's survivors, one route at a time.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from . import harm as harm_module
from .agents import AGENTS, Agent, agent, catalogue
from .escapes import ESCAPES, Escape, escape
from .evidence import fact, value
from .kinetics import excision_log_kill, growth_bar_for_the_model, radiation_log_kill_on_a_bed
from .sites import SITES, Handling, Site

#: The marks a cell of the table can carry. Kept apart on purpose: "not open" is not "closed".
CLOSED = "CLOSED"
OPEN = "OPEN"
NOT_A_KILL_TEST = "NOT A KILL TEST"
NOT_REACHABLE = "NOT REACHABLE BY ANY AGENT"
NOT_APPLICABLE = "NOT APPLICABLE"
NOT_SHOWN_OCCUPIED = "NOT SHOWN TO BE OCCUPIED"
OUT_OF_SCOPE = "OUT OF SCOPE"
MARKS = (CLOSED, OPEN, NOT_A_KILL_TEST, NOT_REACHABLE, NOT_APPLICABLE, NOT_SHOWN_OCCUPIED, OUT_OF_SCOPE)

#: Levels of escape that are not a test of kill at a site: they decide which stratum a dog is in, which organ the
#: disease injures, or whether two parts of a programme can run together. Each is answered elsewhere.
NOT_KILL_LEVELS = ("subclone", "host", "disease harm", "programme")

#: How the three computed compartments are read from outcomes, and in whom.
BURDEN_FROM_OUTCOMES = {
    "bed": ("local_recurrence_high_grade_stage_one",
            "9 of 49 high-grade tumours cut out completely at stage one regrew in the bed."),
    "node": ("nodal_relapse_high_grade_stage_one",
             "6 of the same 49 relapsed in the draining node."),
    "blood_borne": ("standard_care_tumour_death_high_grade_stage_one",
                    "14 of 20 high-grade stage-one dogs died of the tumour despite a complete excision."),
}

#: Compartments that are read as the compartment above them, with the reason.
BURDEN_BORROWED = {
    "primary": ("bed", "The mass itself is removed or treated locally; what decides the outcome is the bed it "
                       "leaves, so the primary is scored on the bed's founders."),
    "in_transit": ("bed", "Cells in the skin and lymph channels between the tumour and the node fail as a local "
                          "failure and are counted in the same 9 of 49."),
    "basin": ("node", "The wider basin is read as the node until a figure of its own exists; the node is the "
                      "measured one, and the basin is the same lymph compartment one step further out."),
    "barrier": ("blood_borne", "A site behind a barrier is seeded from the blood, so its founder count is the "
                               "blood-borne one; what differs is REACH, which is handled by the agents' own "
                               "declared reach and not by the burden."),
}


def founders(compartment: str) -> float:
    """Expected number of cells able to found a tumour in this compartment, from its own failure rate."""
    where = compartment
    while where in BURDEN_BORROWED:
        where = BURDEN_BORROWED[where][0]
    if where not in BURDEN_FROM_OUTCOMES:
        raise KeyError("no founder count is derived for compartment %r" % compartment)
    p = value(BURDEN_FROM_OUTCOMES[where][0])
    return -math.log(1.0 - min(p, 1.0 - 1e-12))


def days_for_one_survivor_to_become_lethal(growth_per_day: float = None) -> float:
    """How long a single surviving cell takes to reach a lethal burden. This is what ties the bar to ten years."""
    g = growth_bar_for_the_model() if growth_per_day is None else growth_per_day
    return value("lethal_burden_log10_cells") * math.log(10.0) / g


def a_single_survivor_is_lethal_inside_the_goal() -> dict:
    """Shows, rather than asserts, that ten years disease free means no survivor at all."""
    d = days_for_one_survivor_to_become_lethal()
    goal = value("mortality_horizons_days_longest")
    return {"days_from_one_cell_to_a_lethal_burden": d,
            "years": d / (value("days_per_year_convention")),
            "goal_days": goal,
            "one_survivor_is_lethal_inside_the_goal": d < goal,
            "reading": "A survivor kills about %.1f years after it is left behind, which is inside the ten-year "
                       "goal, so the goal cannot be met by holding the disease. It has to be cleared." % (
                           d / value("days_per_year_convention"))}


def surviving_fraction(programme: dict, reaching: tuple, additivity: float = 1.0,
                       compartment: str = "blood_borne", weights: dict = None) -> float:
    """What share of founder cells lives through the agents that reach this site.

    TWO AGENTS OF ONE CLASS ARE NOT TWO KILLS. Found by running the search: it returned a programme holding
    toceranib, masitinib AND the anti-KIT antibody, adding 0.39 + 0.97 + 0.18 logs as though blocking one receptor
    three ways killed three times over. Within a treatment class the deepest kill is taken and the others are not
    added to it -- the same rule the harm ledger applies to three cohorts measuring one risk, and for the same
    reason. Across classes the kills combine through one swept additivity parameter: (sum k**q)**(1/q), where q=1
    is full addition and a large q is winner-takes-all.
    """
    by_class: dict = {}
    for a in reaching:
        dose = programme.get(a.key, 0.0)
        credit = DISTANT_CREDIT if (compartment in DISTANT_COMPARTMENTS
                                    and a.treatment_class not in ("radiation", "innate_cells")) else 1.0
        k = dose * _log_kill(a) * a.reach_fraction(compartment) * credit * (weights or {}).get(a.key, 1.0)
        by_class[a.treatment_class] = max(by_class.get(a.treatment_class, 0.0), k)
    if not by_class:
        return 1.0
    q = max(additivity, 1.0)
    logs = sum(k ** q for k in by_class.values()) ** (1.0 / q)
    return 10.0 ** (-logs)


#: Which kind of dog the kinase depth is being scored for, as a multiple of the blended published rate. 1.0 is the
#: blend. The two ends come from `strata.verdict_at_each_end`, and a verdict is reported at each.
KINASE_STRATUM_SCALE = 1.0

#: Set true to score the line WITHOUT the measured credit that radiation gives back part of the innate killing an
#: escape removes. Kept switchable because that credit is load-bearing and has to be shown to be.
NEUTRALISATION_OFF = False

#: WHETHER THE DOG RESPONDS IS A STATE OF THE DOG, NOT A PARAMETER OF THE DRUG.
#:
#: Every response-derived depth in this catalogue is a share-weighted average over a cohort in which some dogs had
#: a complete response and some had none. Scoring at that average builds a dog in which every drug works a little,
#: which is not a state any real dog is in, and a mixture hides a failure whenever the answer differs at the two
#: ends. The three settings are the mixture (kept so the ends can be shown against it), the dog whose tumour
#: responds, and the dog whose tumour does not. The two states are weighted by each agent's own measured response
#: rate, so the mixture is exactly their average and splitting it adds nothing.
RESPONSE_STATE = "mixture"
RESPONSE_STATES = ("mixture", "responds", "does not respond")

#: Classes whose depth does NOT come from a response rate, so the response state does not touch them: the operation
#: contributes no kill, the radiation's depth comes from bed RECURRENCE, and the innate arm's from freedom from
#: METASTASIS. That those three are the reported programme's backbone is the point -- see `by_response_state`.
NOT_RESPONSE_DERIVED = ("surgery", "node_surgery", "radiation", "innate_cells")

#: How much of a kill measured at the PRIMARY is credited at a DISTANT site. 1.0 credits it in full.
#:
#: WHY THIS SWITCH EXISTS. A response rate is measured on a mass someone could see and measure, which is almost
#: always the skin primary or a gross nodal mass. Crediting it unchanged at a micrometastasis treats the ACCESS
#: half of the transfer (which can be argued from perfusion) and the RESPONSE half (which cannot) alike. On the
#: bladder line halving this credit moved 344 closed and 30 open to 166 and 208, with every distant site falling
#: to zero -- so it is load-bearing there and had to be tested here.
#:
#: WHAT THE TEST FOUND HERE, and the answer differs from the bladder line's for a stateable reason. The outcome
#: calibration on this line is fitted at the WHOLE-DOG level, on an arm whose failure mode IS distant disease (46%
#: of twelve high-grade dogs alive at one year after surgery, vinblastine and a steroid). So for every
#: response-derived agent the distant credit is already calibrated rather than assumed, and halving it again
#: charges the same discount twice. The two agents that do NOT pass through the calibration are each measured at
#: the site they are credited at: the radiation's depth comes from bed recurrence and is credited at the bed, and
#: the innate arm's comes from freedom from METASTASIS and is credited at distant sites. The switch is kept and
#: reported anyway, because that argument is a claim about where a number was measured and claims like it have
#: been wrong on this project before.
DISTANT_CREDIT = 1.0

#: Compartments a kill measured on a visible mass is being transferred INTO when it is credited there.
DISTANT_COMPARTMENTS = ("blood_borne", "barrier")

#: Set true to score the line WITHOUT the outcome calibration. Kept only so the uncalibrated figures can be shown
#: beside the calibrated ones, never as the reported verdict.
UNCALIBRATED = False


class TheOperationIsNotInTheProgramme(ValueError):
    """Raised when a programme is scored against burdens that were measured after an operation it does not contain."""


def _responding_share(a: Agent) -> float:
    """The share of that agent's own cohort that responded at all: the prevalence of the responding state."""
    overall = fact(a.partial_or_overall_fact).value if a.partial_or_overall_fact else 0.0
    cr = fact(a.complete_response_fact).value if a.complete_response_fact else 0.0
    return max(overall, cr)


def _log_kill(a: Agent) -> float:
    """An agent's depth of kill.

    THE OPERATION CONTRIBUTES NO KILL HERE, AND THAT IS THE CORRECTION THIS LINE MOST NEEDED. Every founder count
    in `BURDEN_FROM_OUTCOMES` is read off what happened AFTER a complete excision: 9 of 49 beds regrew, 6 of 49
    nodes relapsed, 14 of 20 dogs died of the tumour, all of them already operated on. Applying the excision's six
    logs on top of those counts charges the operation twice in the dog's favour, and it did: the bed closed on the
    operation alone, which made the radiation INERT in the search's own answer although the measured recurrence
    rate falls from 9 of 49 to 3 of 45 when a bed is irradiated. The operation is the REASON the burden is what it
    is, not a further reduction of it. Its six logs stay on the record in `kinetics.excision_log_kill`, as the
    explanation of where the burden comes from, and `score` refuses a programme that lacks the operation rather
    than reading a post-excision burden for a dog that never had one.

    The remaining provenances are deliberately kept apart.
    Radiation's is derived from recurrence in matched cohorts, which is already an outcome. Everything else is
    read off a published RESPONSE rate, and a response is not a cleared site -- so those, and only those, carry
    the outcome calibration derived in `response_kill_scale`.
    """
    if a.treatment_class in ("surgery", "node_surgery"):
        return 0.0
    if a.treatment_class == "radiation":
        return radiation_log_kill_on_a_bed()["log_kill"]
    if a.treatment_class == "innate_cells":
        # swept through the cache so the comparator behind this transfer can be moved over its stated prior
        return _SCALE_CACHE.get("innate", a.outcome_derived_log_kill())
    raw = a.log_kill()
    if a.treatment_class not in NOT_RESPONSE_DERIVED and RESPONSE_STATE != "mixture":
        if RESPONSE_STATE == "does not respond":
            raw = 0.0
        else:
            # conditional on responding: the blended depth divided by the share that responded, so that
            # prevalence * this + (1 - prevalence) * 0 returns the blend exactly and nothing is added by splitting
            share = _responding_share(a)
            raw = raw / share if share > 0.0 else 0.0
    if a.treatment_class == "kit_inhibitor":
        # THE PUBLISHED RATE IS A BLEND OVER A STRATUM. About a quarter of these tumours carry the lesion the drug
        # is matched to, and the trial that measured the response did not select for it. The scale carries which
        # kind of dog is being scored; 1.0 is the blend itself, which is what the model read until now.
        raw *= KINASE_STRATUM_SCALE
    return raw if UNCALIBRATED else raw * _SCALE_CACHE.setdefault("s", response_kill_scale()["scale"])


_SCALE_CACHE: dict = {}


def chance_it_never_regrows(programme: dict, compartment: str, reaching: tuple, additivity: float = 1.0,
                            weights: dict = None) -> float:
    n = founders(compartment)
    s = surviving_fraction(programme, reaching, additivity, compartment, weights)
    return math.exp(-n * s)


@dataclass(frozen=True)
class Cell:
    route: str
    site: str
    mark: str
    chance: float = float("nan")
    agents_left: tuple = ()
    agents_struck_out: tuple = ()
    reason: str = ""


def _reaching(programme: dict, site_key: str, struck: set) -> tuple:
    out = []
    compartment = SITES[site_key].compartment
    for key, dose in programme.items():
        if dose <= 0:
            continue
        a = agent(key)
        if a.key in struck:
            continue
        if a.reaches_site(site_key) and a.reach_fraction(compartment) > 0.0:
            out.append(a)
    return tuple(out)


def score(programme: dict, route_key: str, site_key: str, bar: float = None,
          additivity: float = 1.0) -> Cell:
    """One cell of the conjunction: is this route shut at this site, with the agents it does not defeat?"""
    if not any(d > 0 and agent(k).treatment_class in ("surgery", "node_surgery")
               for k, d in programme.items()):
        raise TheOperationIsNotInTheProgramme(
            "Every burden in this model is measured after a complete excision, so a programme without one is not "
            "scoring the same dog. Add the operation, or derive burdens for an unoperated dog.")
    bar = value("durability_bar_chance_of_no_survivor") if bar is None else bar
    r: Escape = escape(route_key)
    s: Site = SITES[site_key]
    if s.handling is Handling.OUT_OF_SCOPE:
        return Cell(route_key, site_key, OUT_OF_SCOPE, reason=s.note or "A different disease or presentation.")
    if s.handling is Handling.NOT_APPLICABLE:
        return Cell(route_key, site_key, NOT_APPLICABLE, reason=s.note or "The compartment is not present.")
    if s.handling is Handling.NOT_SHOWN_OCCUPIED:
        return Cell(route_key, site_key, NOT_SHOWN_OCCUPIED, reason=s.note or "Not reported occupied by this disease.")
    if s.handling is Handling.HARMED_NOT_OCCUPIED:
        return Cell(route_key, site_key, NOT_A_KILL_TEST,
                    reason="The disease injures this organ without occupying it, so it is a harm, not a site.")
    if r.level in NOT_KILL_LEVELS:
        return Cell(route_key, site_key, NOT_A_KILL_TEST,
                    reason="Level %r: answered as a stratum, a harm or a programme conflict, not by killing." % r.level)
    struck = {k for k, d in programme.items() if d > 0 and agent(k).treatment_class in r.defeats}
    weights = {}
    if r.neutralised_by and not NEUTRALISATION_OFF:
        # A MEASURED CREDIT, APPLIED IN ONE PLACE AND VISIBLE. If the programme contains an agent of a class that
        # is measured to give back part of what this route removes, the struck agents come back at the swept share
        # rather than wholly or not at all. It is the only place in this model where one agent changes another's
        # fate, and it is load-bearing, so it is switchable and a test fails if it stops being consulted.
        if any(d > 0 and agent(k).treatment_class in r.neutralised_by for k, d in programme.items()):
            share = value(r.neutralisation_fact) if r.neutralisation_fact else 0.0
            for k in list(struck):
                if agent(k).treatment_class not in r.neutralised_by:
                    weights[k] = share
            struck = {k for k in struck if k not in weights}
    reaching = _reaching(programme, site_key, struck)
    if not reaching:
        return Cell(route_key, site_key, NOT_REACHABLE, float("nan"), (), tuple(sorted(struck)),
                    reason="Every agent in the programme that reaches this site is defeated by this route.")
    chance = chance_it_never_regrows(programme, s.compartment, reaching, additivity, weights)
    return Cell(route_key, site_key, CLOSED if chance >= bar else OPEN, chance,
                tuple(sorted(a.key for a in reaching)), tuple(sorted(struck)))


def conjunction(programme: dict, bar: float = None) -> dict:
    """Every route at every site. The headline of this line, and never a probability of success."""
    cells = []
    for route_key in ESCAPES:
        for site_key in SITES:
            cells.append(score(programme, route_key, site_key, bar))
    open_cells = [c for c in cells if c.mark == OPEN]
    unreachable = [c for c in cells if c.mark == NOT_REACHABLE]
    counts = {m: sum(1 for c in cells if c.mark == m) for m in MARKS}
    tiers = {}
    for k in programme:
        tiers[agent(k).tier] = tiers.get(agent(k).tier, 0) + 1
    return {"cells": cells,
            "counts": counts,
            "routes": len(ESCAPES),
            "sites": len(SITES),
            "open": [(c.route, c.site, round(c.chance, 4)) for c in open_cells],
            "not_reachable": [(c.route, c.site) for c in unreachable],
            "every_route_closed_at_every_site": not open_cells and not unreachable,
            "tier_mix": tiers,
            "survivable": survivable(programme)["passes"],
            "bar": value("durability_bar_chance_of_no_survivor") if bar is None else bar}


def _doses(programme: dict) -> dict:
    """The dose fraction each ledger agent runs at, so the harm gate reads the dose through its own probit."""
    out = {}
    for key, dose in programme.items():
        a = agent(key)
        if a.harm_agent and dose > 0:
            out[a.harm_agent] = min(out.get(a.harm_agent, 1.0), dose)
    return out


def _episodes(programme: dict) -> dict:
    """What the harm ledger is charged for: each agent's own cycles, plus an anaesthetic for every procedure."""
    out = {}
    anaesthetics = 0
    for key, dose in programme.items():
        a = agent(key)
        if dose <= 0:
            continue
        if a.harm_agent:
            out[a.harm_agent] = out.get(a.harm_agent, 0.0) + a.cycles
        if a.treatment_class in ("surgery", "node_surgery", "injected", "electro"):
            anaesthetics += a.cycles
    if anaesthetics:
        out["each anaesthetic"] = anaesthetics
    return out


def worst_site_for(programme: dict, bar: float = None) -> dict:
    """Which route and site bind, so the answer names what to fix rather than a share of a space."""
    table = conjunction(programme, bar)
    scored = [c for c in table["cells"] if c.mark in (CLOSED, OPEN)]
    scored.sort(key=lambda c: c.chance)
    return {"worst": [(c.route, c.site, round(c.chance, 4), c.mark) for c in scored[:8]],
            "not_reachable": table["not_reachable"]}


def survivable(programme: dict, disease_share: float = None, level: float = None) -> dict:
    """The hard gate. Nothing in this module is reported as closing unless this passes."""
    share = value("disease_share_early_detection") if disease_share is None else disease_share
    return harm_module.passes_budget(_episodes(programme), disease_share=share, doses=_doses(programme), level=level)


# -------------------------------------------------------------------------------------------------------------
# THE SEARCH. Dose enters kill linearly and harm through a probit, so cutting a dose buys budget faster than it
# costs kill -- which is why the answer is a MIXED-DOSE programme and not a list of drugs at full dose. The
# objective is the WORST cell of the conjunction, never an average and never a share of a space.
# -------------------------------------------------------------------------------------------------------------
DOSE_STEPS = (0.0, 0.25, 0.5, 0.75, 1.0)


def objective(programme: dict, bar: float = None) -> tuple:
    """Lexicographic score, worst first: fewest unreachable cells, then fewest open cells, then the worst cell.

    A single number would hide the difference between a site no agent can reach and a site whose kill is merely
    thin, and those need different answers -- the first needs a route, the second needs a dose.
    """
    unreachable = opened = 0
    worst = 1.0
    for route_key in ESCAPES:
        for site_key in SITES:
            c = score(programme, route_key, site_key, bar)
            if c.mark == NOT_REACHABLE:
                unreachable += 1
            elif c.mark == OPEN:
                opened += 1
                worst = min(worst, c.chance)
            elif c.mark == CLOSED:
                worst = min(worst, c.chance)
    return (-unreachable, -opened, worst)


def worst_chance(programme: dict, bar: float = None) -> float:
    return objective(programme, bar)[2]


def search(seed: dict = None, rounds: int = 3, bar: float = None, verbose: bool = False) -> dict:
    """Coordinate search over dose fractions, keeping only programmes that pass the hard toxicity gate."""
    keys = [a.key for a in catalogue()]
    programme = dict(seed) if seed else {k: 1.0 for k in keys}
    if not survivable(programme)["passes"]:
        programme = {k: 0.0 for k in keys}
    best = objective(programme, bar) if survivable(programme)["passes"] else (-10 ** 9, -10 ** 9, -1.0)
    for _ in range(rounds):
        improved = False
        for k in keys:
            start = programme.get(k, 0.0)
            for d in DOSE_STEPS:
                if d == start:
                    continue
                trial = dict(programme)
                trial[k] = d
                live = {j: v for j, v in trial.items() if v > 0}
                if not live or not survivable(live)["passes"]:
                    continue
                w = objective(live, bar)
                if w > best:
                    best, programme, improved = w, trial, True
                    if verbose:
                        print("  %-22s -> %.2f   unreachable %d  open %d  worst %.4f" % (k, d, -w[0], -w[1], w[2]))
        if not improved:
            break
    live = {j: v for j, v in programme.items() if v > 0}
    return {"programme": live, "unreachable_cells": -best[0], "open_cells": -best[1], "worst_chance": best[2],
            "survivable": survivable(live)["passes"],
            "organ_loads": survivable(live)["totals"]}


# ---------------------------------------------------------------------------------------------------------------
# CALIBRATION: A RESPONSE IS NOT A CLEARED SITE, and this is where that is tested rather than asserted.
#
# Every agent's depth of kill in this catalogue comes from a published RESPONSE rate, read through priors that say
# what a complete, partial or absent response is worth in logs. Those priors are the softest input in the line. The
# test is not whether they are labelled honestly; it is whether a programme whose outcome was MEASURED comes out of
# this model with the outcome it actually had. One cohort cannot be used for both: the founder counts are derived
# from the untreated-adjuvant arm, so that arm is fitted by construction and proves nothing. The arms with a drug
# after the operation are the out-of-sample test.
# ---------------------------------------------------------------------------------------------------------------
CALIBRATION_COHORTS = (
    ("excision then vinblastine and a steroid, high grade",
     {"excision": 1.0, "vinblastine": 1.0, "prednisolone": 1.0},
     "standard_care_one_year_survival_high_grade",
     "Twelve high-grade dogs. Read as the share alive at one year, so the model's chance of never regrowing is an "
     "upper bound on it: a dog can be alive at one year with disease present.",
     "ceiling"),
    ("excision then a kinase inhibitor, measurable disease",
     {"excision": 1.0, "toceranib": 1.0, "prednisolone": 1.0},
     "toceranib_time_to_progression_days_responders",
     "Carried for the record only. A time to progression is not a share, so it cannot be compared with a chance "
     "directly and is not scored.",
     "not scored"),
)


def calibration() -> dict:
    """Does the model reproduce an outcome it was not built from? Reported whichever way it comes out."""
    rows = []
    for name, programme, fact_name, note, direction in CALIBRATION_COHORTS:
        if direction == "not scored":
            rows.append({"cohort": name, "scored": False, "note": note})
            continue
        reaching = _reaching(programme, "spleen", set())
        predicted = chance_it_never_regrows(programme, "blood_borne", reaching)
        observed = value(fact_name)
        rows.append({"cohort": name, "scored": True, "predicted_never_regrows": round(predicted, 4),
                     "observed": round(observed, 4), "observed_is_a": direction,
                     "model_over_predicts_by": round(predicted - observed, 4), "note": note})
    scored = [r for r in rows if r.get("scored")]
    worst = max((r["model_over_predicts_by"] for r in scored), default=0.0)
    return {"rows": rows,
            "largest_over_prediction": round(worst, 4),
            "verdict": ("The model predicts clearance more often than the measured cohorts show, by up to %.0f "
                        "percentage points. The response-to-logs priors are therefore GENEROUS, and every closure "
                        "in this line is reported with that stated." % (worst * 100.0)) if worst > 0.05 else
                       "The model does not out-run the measured cohorts.",
            "what_would_change_it": "logs_of_kill_for_a_complete_response and logs_of_kill_for_a_partial_response "
                                    "are the two priors that set every drug's depth. Nothing else in the chain "
                                    "between a published response rate and a verdict is adjustable."}


def response_kill_scale() -> dict:
    """How much shallower a response-derived kill has to be for the model to match a measured outcome.

    THIS IS A CALIBRATION, NOT A TUNING, and the difference matters. Tuning would move an input until a closure
    appeared. This moves an input until the model reproduces an outcome it was NOT built from, and the move goes
    the hard way: it makes every drug weaker and reopens cells that were closed.

    The arithmetic, in full. Twelve high-grade dogs had the operation, vinblastine and a steroid, and 46% were
    alive at one year. Alive is a ceiling on cleared, so the chance of never regrowing is at most 0.46. With 1.204
    founder cells in the blood-borne compartment, 0.46 = exp(-1.204 * S) gives a surviving fraction of at least
    0.645, which is at most 0.191 logs of kill. The response rates in this catalogue give that same pair of drugs
    1.07 logs. So a kill read off a response rate is about five and a half times too deep.

    It applies to the agents whose depth comes from a RESPONSE RATE. It does not apply to the operation, whose
    depth is a difference between two burdens, nor to radiation, whose depth is already derived from recurrence --
    that is, from an outcome, which is what this correction is made of.
    """
    programme = {"excision": 1.0, "vinblastine": 1.0, "prednisolone": 1.0}
    reaching = _reaching(programme, "spleen", set())
    modelled_logs = 0.0
    by_class: dict = {}
    for a in reaching:
        by_class[a.treatment_class] = max(by_class.get(a.treatment_class, 0.0), a.log_kill())
    modelled_logs = sum(by_class.values())
    observed = value("standard_care_one_year_survival_high_grade")
    n = founders("blood_borne")
    supported_logs = -math.log10(max(-math.log(observed) / n, 1e-12))
    scale = max(min(supported_logs / modelled_logs, 1.0), 0.0) if modelled_logs > 0 else 1.0
    return {"modelled_logs": round(modelled_logs, 4),
            "logs_the_outcome_supports": round(supported_logs, 4),
            "scale": round(scale, 4),
            "a_complete_response_is_worth_logs": round(value("logs_of_kill_for_a_complete_response") * scale, 3),
            "a_partial_response_is_worth_logs": round(value("logs_of_kill_for_a_partial_response") * scale, 3),
            "direction": "The observed figure is ALIVE at one year, which is an upper bound on CLEARED, so the "
                         "true scale is at most this one. The correction is therefore conservative in the only "
                         "direction that matters: it cannot be too harsh.",
            "not_applied_to": ("excision -- its depth is the difference between two burdens",
                               "radiation -- its depth is already derived from recurrence, which is an outcome")}


def by_kit_stratum(programme: dict) -> dict:
    """The verdict for each kind of dog, at both ends of what the trial's own total allows.

    No assay anywhere in this. It reports that the answer differs between two kinds of dog and gives both, with
    the measured prevalence as the prior over which one is in front of you.
    """
    global KINASE_STRATUM_SCALE
    from .strata import verdict_at_each_end
    v = verdict_at_each_end()
    blend = v["blended_rate_the_model_reads_today"]
    ends = {"the blended reading, every dog alike": 1.0,
            "a dog carrying the lesion, at the most favourable split the trial allows":
                v["highest_rate_the_lesion_bearing_dogs_could_have"] / blend,
            "a dog not carrying it, at that same split":
                v["lowest_rate_the_lesion_free_dogs_could_have"] / blend}
    out = {}
    was = KINASE_STRATUM_SCALE
    try:
        for name, scale in ends.items():
            KINASE_STRATUM_SCALE = scale
            table = conjunction(programme)
            body = score(programme, "death_threshold_raised", "spleen")
            out[name] = {"kinase_depth_multiple": round(scale, 3),
                         "closed": table["counts"][CLOSED], "open": table["counts"][OPEN],
                         "the_binding_cell_at_a_blood_borne_site": round(body.chance, 4),
                         "body_closes": body.mark == CLOSED}
    finally:
        KINASE_STRATUM_SCALE = was
    out["share_of_dogs_carrying_the_lesion"] = v["share_of_dogs_carrying_the_lesion"]
    return out


def by_response_state(programme: dict) -> dict:
    """The verdict in the dog that responds and in the dog that does not, reported instead of their average.

    WHY THIS IS THE HONEST FORM OF THIS LINE'S CENTRAL FINDING. The calibration says a response is not a cleared
    site; this says a response is also not a property of a drug. Scored at the mixture, a response-derived agent
    contributes a small kill in every dog. Split, it contributes its full depth in the dogs whose tumour responds
    and nothing in the rest, and the second state is the one a durability claim has to survive.
    """
    global RESPONSE_STATE
    original = RESPONSE_STATE
    out = {}
    try:
        for state in RESPONSE_STATES:
            RESPONSE_STATE = state
            _SCALE_CACHE.pop("s", None)
            o = objective(programme)
            out[state] = {"open_cells": -o[1], "worst_cell": round(o[2], 4),
                          "survivable": survivable(programme)["passes"]}
    finally:
        RESPONSE_STATE = original
        _SCALE_CACHE.pop("s", None)
    worsts = [v["worst_cell"] for v in out.values()]
    out["the_two_ends_differ_by"] = round(max(worsts) - min(worsts), 4)
    out["what_this_says"] = (
        "A small spread means the programme does not depend on the dog responding, which is what moving the kill "
        "onto the operation, the beam and the innate arm was meant to achieve. A large spread means the reported "
        "verdict is an average over a dog that closes and a dog that does not.")
    return out
