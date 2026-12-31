"""Net survival against standard care, at every horizon, with each death carrying its own denominator and its own
moment in the course.

WES SETTLED THIS, in his words: "isn't the whole point about finding a treatment to keep the patient from
mortality" and "that 20% chance is a generalization right? Shouldn't our constraint catch it". Three consequences,
and the lines that came before this one learned each the hard way:

1. THE GATE IS NET SURVIVAL, NOT A CAP. A cap scores a treatment death against zero and never against what the risk
   bought, and it rejects a treatment for the SIZE OF ITS TRIAL. Net survival puts the treatment's deaths and the
   tumour's deaths in one calculation.

2. THE COMPARATOR IS STANDARD CARE, NOT NOTHING. Against doing nothing the constraint cannot bind in a disease that
   kills most of the dogs it reaches. Against standard care it binds.

3. EVERY HORIZON, BECAUSE MORTALITY IS FRONT-LOADED AND BENEFIT IS NOT. A programme that pays its operations on day
   zero and earns its benefit over years passes at ten years and fails at one month.

TWO THINGS THIS MODULE FIXED IN THE PROGRAMME IT SCORES, both found by building it rather than by reading it.

(a) THE ANAESTHETIC COUNT WAS ONE. A canine radiation course is given under general anaesthesia once per fraction,
    and the cohort this line's radiation kill is derived from used fifteen of them. So a programme with an excision
    and two radiation plans costs thirty-one anaesthetics, not one. The count is now DERIVED from the programme's
    own procedures, so it cannot be out of step with the agents chosen. The error ran in the flattering direction,
    which is the direction nobody questions.

(b) THE WHOLE COURSE WAS CHARGED AT THIRTY DAYS. An oral drug's liver-failure death accrues over the months the
    drug runs; charging it in the first month makes an early failure out of a late cost. Each charge is now paid
    over the window its own agent occupies.

THE COMPARATOR IS READ, NOT FITTED. Its cohort publishes a one-year share, a two-year share and a median, and an
exponential through the median alone matches the one-year point and then understates the next two. Standard care
here is a cured share plus a failing arm, the same shape as the programme's arm, so the two are compared like with
like and the programme's failures are not silently credited with the comparator's cures.
"""

from __future__ import annotations

import math

from . import closure, harm
from .agents import BEAM_CLASSES, LOCAL_CLASSES, agent
from .evidence import fact, value

#: Where the curve is read. The last one is Wes's own goal.
HORIZONS_DAYS = (30.0, 60.0, 90.0, 180.0, 365.0, 3650.0)

#: STANDARD CARE IS NOT ONE CURVE, and which cohort it is decides the whole gate. The dog this line analyses can
#: present at any stage reached from a skin primary, and standard care achieves wildly different things across
#: them. Running the gate against one cohort would either flatter the programme (stage four, 110-day median) or
#: hold it to the hardest bar in the disease. It is run against all of them and the BINDING one is reported.
#:
#: Each row carries its own measured median AND its own cured share, because a comparator with a plateau and a
#: comparator without one are different problems: a programme has to beat the plateau, not the median.
COMPARATORS = {
    "high grade, completely excised, no spread found": {
        "median_days": "standard_care_survival_days_high_grade_stage_one",
        "cured_share_from": "standard_care_tumour_death_high_grade_stage_one",
        "one_year": "standard_care_one_year_survival_high_grade_stage_one",
        "why": "The same operation this programme starts with and the same stratum. Its own paper reports that "
               "adjuvant drugs made no difference to it, so it is the hardest comparator in the disease.",
    },
    "high grade with nodal spread, node removed": {
        "median_days": "standard_care_survival_days_high_grade_with_nodal_spread",
        "cured_share_from": "",
        "one_year": "",
        "why": "Nodal disease treated by removing the involved node. No cured share is published, so the arm is "
               "taken as having none, which makes this comparator EASIER to beat than it may really be.",
    },
    "nodal spread, node left in place": {
        "median_days": "standard_care_survival_days_high_grade_nodal_spread_no_lymphadenectomy",
        "cured_share_from": "",
        "one_year": "",
        "why": "The same dogs without the nodal operation. Carried to show what one component of standard care is "
               "worth before this programme adds anything.",
    },
    "distant spread": {
        "median_days": "standard_care_survival_days_stage_four",
        "cured_share_from": "",
        "one_year": "",
        "why": "Independent of grade, site and KIT status, and prospective. Nothing is cured here, so the gate is "
               "nearly free to pass; it is reported so the easy case cannot be mistaken for the verdict.",
    },
}

#: The cohort the headline verdict is read from. Named, so nothing can quietly swap it for an easier one.
BINDING_COMPARATOR = "high grade, completely excised, no spread found"

#: Agents whose harm is paid in the operating room on the day it happens rather than over a course.
_PROCEDURE_CLASSES = tuple(c for c in LOCAL_CLASSES if c in ("surgery", "node_surgery")) + BEAM_CLASSES


def anaesthetic_episodes(programme: dict) -> dict:
    """How many times the dog is anaesthetised, derived from the programme rather than stored beside it.

    One per surgical procedure. One per radiation FRACTION, because that is how a dog is irradiated. A bed field
    and a regional basin field are one plan: in the cohort the radiation kill comes from, the 24 dogs given
    prophylactic nodal irradiation had it inside the same fifteen-fraction course. A field somewhere else on the
    body is a second plan.
    """
    per_plan = value("radiation_fractions_in_the_cohort_the_kill_comes_from")
    operations, basin_plan, other_plans = 0.0, False, 0.0
    for key, dose in programme.items():
        if dose <= 0:
            continue
        a = agent(key)
        if a.treatment_class in ("surgery", "node_surgery"):
            operations += 1.0
        elif a.treatment_class in BEAM_CLASSES:
            if set(a.reaches) & {"primary", "bed", "node", "basin", "in_transit"}:
                basin_plan = True
            else:
                other_plans += 1.0
    plans = (1.0 if basin_plan else 0.0) + other_plans
    # THE COMPARATOR HAD THE SAME OPERATION, so one of them is not this programme's cost. Every comparator cohort
    # here is a cohort of dogs whose tumour was excised, and a published survival curve begins AFTER that
    # operation, so its perioperative deaths are already outside the curve while this programme's were being
    # charged. One operation's anaesthetic is netted out of the comparison for that reason. It is a small
    # correction and it runs the programme's way -- 16 episodes to 15, mortality 0.00797 to 0.00747 -- which is
    # why it is stated here rather than applied quietly.
    charged = operations + plans * per_plan
    return {"operations": operations, "radiation_plans": plans, "fractions_per_plan": per_plan,
            "anaesthetics": charged,
            "anaesthetics_beyond_the_comparator": max(charged - (1.0 if operations else 0.0), 0.0)}


def _charges(programme: dict, level: float = None, swap: dict = None) -> list:
    """Every way the programme itself can kill: its own count, its own denominator, and the window it is paid over.

    WHEN a charge falls decides an early horizon as much as how big it is. An operation is paid in the operating
    room on day zero. A radiation plan's anaesthetics are paid across the three weeks the plan runs. An oral
    drug's liver-failure death accrues across the months the drug runs, and charging it in the first month turns a
    late cost into an early failure.
    """
    level = value("chance_constraint_quantile") if level is None else level
    episodes = closure._episodes(programme)
    counted = anaesthetic_episodes(programme)
    live = [agent(k) for k, d in programme.items() if d > 0]
    rows = []
    for h in harm._LEDGER:
        if h.organ != "life" or h.owner == "disease":
            continue
        if h.agent == "each anaesthetic":
            n = counted["anaesthetics_beyond_the_comparator"]
            # the operation's own anaesthetic is day zero; a radiation plan's are spread over the plan
            window = 0.0 if counted["radiation_plans"] <= 0 else value("days_an_anaesthetic_course_spans")
        elif h.agent in episodes:
            n = episodes[h.agent]
            owners = [a for a in live if a.harm_agent == h.agent]
            window = 0.0 if any(a.treatment_class in _PROCEDURE_CLASSES for a in owners) \
                else max(a.days for a in owners)
        else:
            continue
        if n <= 0:
            continue
        sub = (swap or {}).get(h.fact_name, h.fact_name)
        if isinstance(sub, (int, float)):
            # A NUMERIC OVERRIDE, for sweeping one charge over its own posterior while the rest stay put. Needed
            # because the deciding unknown on this line is now a rate with a count of zero behind it, and moving
            # the quantile moves every charge at once rather than that one.
            f, per = fact(h.fact_name), float(sub)
        else:
            f = fact(sub)
            per = f.upper(level)
        # A CUT DOSE CUTS THE DEATH RATE TOO, through the same probit the organ loads use, or a dose reduction
        # would buy tolerance in every organ and nothing in the one place it cannot be undone. Found by cutting
        # lomustine to a quarter and watching the mortality not move.
        dose = min([d for k, d in programme.items() if d > 0 and agent(k).harm_agent == h.agent] or [1.0])
        if dose < 1.0 and h.owner == "treatment":
            per = harm.reduced_dose_rate(per, dose)
        rows.append({"what": h.agent, "kind": h.kind, "per_episode": round(per, 6), "episodes": n,
                     "whole_course": round(harm.charge_over_episodes(per, n, h.shape), 6),
                     "denominator": "%s of %s" % (f.k, f.n), "shape": h.shape,
                     "paid_over_days": window})
    return rows


def _share_paid_by(rows: list, days: float) -> float:
    """The treatment mortality a dog has actually been exposed to by a horizon."""
    survival = 1.0
    for r in rows:
        window = r["paid_over_days"]
        share = 1.0 if window <= 0 else min(1.0, days / window)
        survival *= (1.0 - r["whole_course"]) ** share
    return 1.0 - survival


def comparator_cured_share(cohort: str = None) -> float:
    """A comparator's own cured share: the dogs whose cause of death was not the tumour.

    Read from the cohort, not assumed. Over long enough follow-up a dog cured of this tumour dies of something
    else, so the share of known causes that were NOT the tumour is that cohort's plateau. Where a cohort publishes
    no cause-of-death split, the share is taken as zero, which makes that comparator easier to beat than it may be.
    """
    row = COMPARATORS[cohort or BINDING_COMPARATOR]
    return 0.0 if not row["cured_share_from"] else 1.0 - value(row["cured_share_from"])


def _failing_arm_hazard(cohort: str = None) -> float:
    """The daily hazard on the dogs a comparator does not cure.

    Fitted to the cohort's own one-year share where it publishes one; otherwise to its median, which for an arm
    with no cured share is the same statement.
    """
    row = COMPARATORS[cohort or BINDING_COMPARATOR]
    cured = comparator_cured_share(cohort)
    if row["one_year"]:
        remaining = (value(row["one_year"]) - cured) / (1.0 - cured)
        return -math.log(remaining) / value("days_per_year_convention")
    return math.log(2.0) / value(row["median_days"])


def comparator_alive(days: float, cohort: str = None) -> float:
    """A comparator's curve: its cured share, plus its failing arm on that arm's own hazard."""
    cured = comparator_cured_share(cohort)
    return cured + (1.0 - cured) * math.exp(-_failing_arm_hazard(cohort) * days)


def _share_cleared(programme: dict) -> float:
    """The share of dogs the programme leaves with no founder cell anywhere, which is the share it cures.

    The WORST cell, because a dog is cured only if every route is closed at every site it could be in.
    """
    worst = 1.0
    for route_key in closure.ESCAPES:
        for site_key in closure.SITES:
            c = closure.score(programme, route_key, site_key)
            if c.mark in (closure.CLOSED, closure.OPEN):
                worst = min(worst, c.chance)
    return worst


def net_survival(programme: dict, level: float = None, cohort: str = None,
                 cleared: float = None, swap: dict = None) -> dict:
    """The gate. A programme fails if it is behind its comparator at ANY horizon.

    A dog the programme fails is given the COMPARATOR'S FAILING ARM, not the comparator's mixture, or the
    programme's failures would be silently credited with standard care's cures.
    """
    cohort = cohort or BINDING_COMPARATOR
    rows = _charges(programme, level, swap)
    cleared = _share_cleared(programme) if cleared is None else cleared
    hazard = _failing_arm_hazard(cohort)
    horizons = []
    for days in HORIZONS_DAYS:
        paid = _share_paid_by(rows, days)
        ours = (1.0 - paid) * (cleared + (1.0 - cleared) * math.exp(-hazard * days))
        theirs = comparator_alive(days, cohort)
        horizons.append({"days": days, "treatment_deaths_paid_by_now": round(paid, 4),
                         "alive_under_the_programme": round(ours, 4),
                         "alive_under_standard_care": round(theirs, 4),
                         "net": round(ours - theirs, 4), "ahead": ours >= theirs})
    return {"cohort": cohort,
            "share_cleared": round(cleared, 4),
            "comparator_cured_share": round(comparator_cured_share(cohort), 4),
            "failing_arm_hazard_per_day": round(hazard, 6),
            "whole_course_treatment_mortality": round(_share_paid_by(rows, max(HORIZONS_DAYS)), 4),
            "anaesthetics": anaesthetic_episodes(programme),
            "charges": rows,
            "horizons": horizons,
            "passes": all(r["ahead"] for r in horizons),
            "worst_horizon": min(horizons, key=lambda r: r["net"])}


def across_the_comparators(programme: dict, level: float = None, cleared: float = None,
                           swap: dict = None) -> dict:
    """The gate against every published standard-care cohort, with the binding one named.

    THE POINT OF THIS FUNCTION. A programme that fails one comparator and passes three has not half-passed: it
    has told you which dogs it is for. Reporting one number would hide that, in whichever direction the cohort
    was chosen.
    """
    out = {}
    for name in COMPARATORS:
        r = net_survival(programme, level, name, cleared, swap)
        out[name] = {"passes": r["passes"], "worst_net": r["worst_horizon"]["net"],
                     "worst_at_days": r["worst_horizon"]["days"], "net_at_ten_years": r["horizons"][-1]["net"],
                     "comparator_cured_share": r["comparator_cured_share"],
                     "comparator_median_days": value(COMPARATORS[name]["median_days"]),
                     "why_this_cohort": COMPARATORS[name]["why"]}
    failing = [n for n, v in out.items() if not v["passes"]]
    return {"by_cohort": out, "fails_against": failing,
            "passes_everywhere": not failing,
            "binding": BINDING_COMPARATOR if BINDING_COMPARATOR in failing else (failing[0] if failing else None)}


def a_programme_that_should_fail() -> dict:
    """The regression case: many procedures, little tumour control. It must be rejected, or the gate is decoration."""
    return {"excision": 1.0, "node_removal": 1.0, "bed_radiation": 1.0, "spinal_radiation": 1.0,
            "lomustine": 1.0}


def passes_every_gate(programme: dict, cleared: float = None) -> bool:
    """Survivable by organ, and never behind any published standard-care cohort at any horizon."""
    live = {k: v for k, v in programme.items() if v > 0}
    if not live or not closure.survivable(live)["passes"]:
        return False
    return across_the_comparators(live, cleared=cleared)["passes_everywhere"]


def search_under_both_gates(seed: dict = None, rounds: int = 3, bar: float = None, verbose: bool = False) -> dict:
    """The closure search with net survival as a hard gate beside the organ budget.

    WHY THIS IS A DIFFERENT SEARCH AND NOT A FILTER ON THE OLD ONE. Coverage and net survival pull against each
    other: another agent can only raise the worst cell, and can only lower net survival in the months before its
    benefit lands. A search that maximises coverage and is then checked for survival returns a programme built to
    the wrong objective and asks whether it happens to pass. This one cannot accept a step that breaks either gate.

    The cleared share handed to the gate is the objective's own worst cell, so a candidate costs one sweep of the
    ledger here rather than two.
    """
    # THE OPERATION IS PINNED, not searched. Every burden in the model is measured after a complete excision, so a
    # programme without one is not scoring the same dog; the search may not trade it away for tolerance.
    pinned = {a.key: 1.0 for a in closure.catalogue() if a.treatment_class == "surgery"}
    keys = [a.key for a in closure.catalogue() if a.key not in pinned]
    programme = dict(seed) if seed else {}
    programme.update(pinned)
    best = (-10 ** 9, -10 ** 9, -1.0)
    live = {k: v for k, v in programme.items() if v > 0}
    if live:
        o = closure.objective(live, bar)
        if passes_every_gate(live, o[2]):
            best = o
    for _ in range(rounds):
        improved = False
        for k in keys:
            start = programme.get(k, 0.0)
            for d in closure.DOSE_STEPS:
                if d == start:
                    continue
                trial = dict(programme)
                trial[k] = d
                cand = {j: v for j, v in trial.items() if v > 0}
                if not cand:
                    continue
                o = closure.objective(cand, bar)
                if o <= best:
                    continue
                if not passes_every_gate(cand, o[2]):
                    continue
                best, programme, improved = o, trial, True
                if verbose:
                    print("  %-24s -> %.2f   open %d  worst %.4f" % (k, d, -o[1], o[2]))
        if not improved:
            break
    live = {j: v for j, v in programme.items() if v > 0}
    return {"programme": live, "unreachable_cells": -best[0], "open_cells": -best[1], "worst_chance": best[2],
            "survivable": closure.survivable(live)["passes"] if live else False,
            "net_survival": across_the_comparators(live, cleared=best[2]) if live else None}


def agents_that_are_not_load_bearing(programme: dict) -> dict:
    """Which agents in a programme change nothing if removed, computed rather than assumed.

    A REPORTED PROGRAMME MAY NOT CARRY A PASSENGER. The two-gate search returns agents that raised the objective at
    an intermediate step and contribute nothing at the end: the search adds the virus when 42 cells are open and
    never revisits it once the innate arm closes them. An inert agent in a reported programme is a course of
    treatment a dog would be given for nothing, and it also hides which agent the verdict actually rests on.
    """
    live = {k: v for k, v in programme.items() if v > 0}
    base_o = closure.objective(live)
    base_net = across_the_comparators(live, cleared=base_o[2])
    out = {}
    for key in list(live):
        if agent(key).treatment_class == "surgery":
            continue
        without = {k: v for k, v in live.items() if k != key}
        o = closure.objective(without)
        net = across_the_comparators(without, cleared=o[2])
        out[key] = {
            "open_cells_without_it": -o[1],
            "worst_cell_without_it": round(o[2], 4),
            "still_passes_every_gate_without_it": net["passes_everywhere"],
            "load_bearing": not (o[1] == base_o[1] and abs(o[2] - base_o[2]) < 1e-9
                                 and net["passes_everywhere"] == base_net["passes_everywhere"]),
        }
    # ONE AT A TIME IS BLIND TO WITHIN-CLASS REDUNDANCY, and this line was caught by it: the bed field and the
    # basin field each read as inert because `surviving_fraction` takes the DEEPEST kill within a treatment class,
    # so dropping either leaves the other carrying it. Dropping BOTH takes the worst cell from 0.6671 to 0.3585.
    # Individually redundant and jointly essential is not inert, and a report that says "inert" invites someone to
    # drop them both. So every CLASS is removed as a unit too.
    by_class: dict = {}
    classes = {agent(k).treatment_class for k in live if agent(k).treatment_class != "surgery"}
    for cls in sorted(classes):
        without = {k: v for k, v in live.items() if agent(k).treatment_class != cls}
        if not any(agent(k).treatment_class in ("surgery", "node_surgery") for k in without):
            continue
        o = closure.objective(without)
        net = across_the_comparators(without, cleared=o[2])
        by_class[cls] = {"open_cells_without_the_class": -o[1], "worst_cell_without_the_class": round(o[2], 4),
                         "still_passes_every_gate": net["passes_everywhere"],
                         "load_bearing": not (o[1] == base_o[1] and abs(o[2] - base_o[2]) < 1e-9)}
    inert_agents = sorted(k for k, v in out.items() if not v["load_bearing"])
    inert_classes = sorted(c for c, v in by_class.items() if not v["load_bearing"])
    return {"base_open_cells": -base_o[1], "base_worst_cell": round(base_o[2], 4), "by_agent": out,
            "by_class": by_class,
            "inert_one_at_a_time": inert_agents,
            "inert_as_a_whole_class": inert_classes,
            "redundant_within_a_class_but_jointly_needed": sorted(
                k for k in inert_agents if agent(k).treatment_class not in inert_classes),
            "the_verdict_rests_on": sorted(k for k, v in out.items()
                                           if not v["still_passes_every_gate_without_it"])}


#: WHICH DOG IS BEING ANAESTHETISED, as the two measured bands of one cohort rather than its average.
#:
#: The 98,036-dog cohort behind this line's anaesthetic risk STRATIFIES by physical status, and the two bands differ
#: by a factor of 27. This project assumes an otherwise healthy dog, which is Wes's own instruction, so the healthy
#: band is a DERIVATION from the published stratification and not a discount applied to an average. But a dog whose
#: disease has reached systemic illness is not in that band, and the reported programme contains sixteen
#: anaesthetics, so the choice between the bands is not a rounding difference: it decides the verdict.
#:
#: Reported at both ends for the same reason the response state is, and because one cohort average would hide both.
DOG_STATES = {
    "otherwise healthy, the assumed patient": "anaesthetic_death_healthy_dog",
    "systemically ill by the time of treatment": "anaesthetic_death_sick_dog",
}


def by_dog_state(programme: dict) -> dict:
    """The mortality gate for the assumed healthy dog and for a dog already systemically ill.

    An average over the two is not a dog. The anaesthetics the reported programme needs cost one share of one kind
    of dog and a very different share of the other, and a single figure hides which conclusion is being reported.
    """
    healthy = fact(DOG_STATES["otherwise healthy, the assumed patient"]).value
    out = {}
    for label, fact_name in DOG_STATES.items():
        swap = {DOG_STATES["otherwise healthy, the assumed patient"]: fact_name}
        n = net_survival(programme, swap=swap)
        r = across_the_comparators(programme, cleared=n["share_cleared"], swap=swap)
        out[label] = {"per_anaesthetic": fact(fact_name).value,
                      "times_the_healthy_rate": round(fact(fact_name).value / healthy, 1),
                      "whole_course_treatment_mortality": n["whole_course_treatment_mortality"],
                      "net_at_30_days": n["horizons"][0]["net"],
                      "net_at_ten_years": n["horizons"][-1]["net"],
                      "passes_every_comparator": r["passes_everywhere"],
                      "fails_against": r["fails_against"]}
    vals = [v["whole_course_treatment_mortality"] for v in out.values()]
    out["the_two_states_differ_by"] = round(max(vals) - min(vals), 4)
    out["what_this_says"] = (
        "The assumed patient is the healthy band, which is Wes's own instruction and a DERIVATION from this "
        "cohort's published stratification rather than a discount on its average. The other band is carried so "
        "that the assumption is visible as a choice between two measured numbers, and so that a programme which "
        "only works for one kind of dog cannot be reported as working.")
    return out


def the_comparator_curve_against_the_models_own_growth() -> dict:
    """Does the comparator's curve let dogs die sooner than this model's own arithmetic allows?

    It does, and the gap is not small. The binding comparator is dogs with a high-grade tumour COMPLETELY EXCISED
    and no spread found. Its measured one-year survival puts about a fifth of them dead of the tumour inside the
    year. But this model starts a distant tumour from a FOUNDER, one cell, and at the growth bar the whole project
    uses that cell needs about 951 days to reach a lethal burden -- the very number that makes "ten years disease
    free" equal "no survivor". A fifth of the cohort dying in 365 days cannot be reconciled with every one of them
    starting from one cell.

    TWO RECONCILIATIONS, AND THE RECORD SUPPORTS THE SECOND.

    (a) Growth is faster than the bar. To kill from one cell in 365 days needs roughly 2.6x the bar; to kill from
        the bed's post-excision residual needs about 1.9x. The bar is the input this project's own notes call its
        genuinely failing one, a bare literal gating every margin, so this cannot be dismissed. It is also the
        direction that makes the disease harder.

    (b) The dogs who died inside the year did not start from one cell. "No spread found" is a statement about
        STAGING, not about absence: a dog that dies of distant disease within twelve months of a complete excision
        almost certainly carried macroscopic metastasis on the day of surgery that the staging missed. Nothing has
        to move for this reading, and it is what the cohort description actually says.

    EITHER WAY THE GATE IS FLATTERED, which is why this is reported rather than suspected. Under (a) every margin
    in the model is measured against a bar that is too low. Under (b) the comparator contains dogs sicker than the
    one the programme is written for -- Wes's standing instruction is to check that every cohort is the right kind
    of dog, and here it is the COMPARATOR that fails that check, so standard care is made to look worse early than
    it would be for the modelled dog, and our net survival at the binding horizon is too generous.

    THE SEPARATE, SMALLER ERROR THE SAME ARITHMETIC EXPOSES. Whatever the resolution, the failing arm is carried as
    a single exponential fitted to the one-year point, which spreads the year's deaths uniformly from day zero.
    Under reading (b) the early deaths belong to the occult-metastasis dogs and are real; under (a) they are still
    forbidden before the climb completes. The gate binds at day 30, where this curve asserts about 2% mortality, so
    the shape of the early curve is not a detail here: it is the comparison.
    """
    from . import kinetics
    from .evidence import value as _v

    g = kinetics.growth_bar_for_the_model()
    resid = _v("residual_burden_after_complete_excision_log10_cells")
    lethal = _v("lethal_burden_log10_cells")
    one_year = _v("standard_care_one_year_survival_high_grade_stage_one")
    cured = comparator_cured_share()

    def days_to_climb(logs: float) -> float:
        return logs * math.log(10.0) / g

    from_one_cell = days_to_climb(lethal)
    from_the_bed = days_to_climb(lethal - resid)
    # The year is already a named horizon; writing it again would put a bare literal in a module whose firewall
    # forbids one, and the guard is right to forbid it.
    a_year = HORIZONS_DAYS[-2]
    needed_from_one_cell = lethal * math.log(10.0) / a_year
    needed_from_the_bed = (lethal - resid) * math.log(10.0) / a_year

    early = {int(d): round(1.0 - comparator_alive(d), 4) for d in HORIZONS_DAYS if d <= a_year}
    return {
        "growth_bar_per_day": round(g, 6),
        "lethal_burden_log10": lethal,
        "residual_after_complete_excision_log10": resid,
        "days_from_one_cell_to_lethal": round(from_one_cell, 1),
        "days_from_the_bed_residual_to_lethal": round(from_the_bed, 1),
        "measured_one_year_survival": round(one_year, 4),
        "tumour_deaths_inside_one_year": round(1.0 - one_year, 4),
        "comparator_says_dead_by_day": early,
        "earliest_tumour_death_the_growth_arithmetic_allows_days": round(from_the_bed, 1),
        "the_curve_kills_before_the_arithmetic_allows": bool(min(early) and from_the_bed > a_year),
        "growth_rate_needed_to_kill_in_a_year_from_one_cell": round(needed_from_one_cell, 5),
        "growth_rate_needed_to_kill_in_a_year_from_the_bed": round(needed_from_the_bed, 5),
        "fold_over_the_bar_from_one_cell": round(needed_from_one_cell / g, 2),
        "fold_over_the_bar_from_the_bed": round(needed_from_the_bed / g, 2),
        "residual_needed_at_the_bar_to_kill_in_a_year_log10": round(lethal - g * a_year / math.log(10.0), 2),
        "comparator_cured_share": round(cured, 4),
        "which_reconciliation_the_record_supports": (
            "(b) occult metastasis at surgery. 'No spread found' is a staging statement. Nothing has to move for "
            "this reading, and it makes the COMPARATOR the cohort that fails the right-kind-of-dog check."),
        "direction_either_way": "the gate is flattered; correcting it makes the already-failing day-30 margin worse",
        "what_it_costs_the_gate": _gate_under_a_comparator_with_no_occult_disease(),
    }


def _gate_under_a_comparator_with_no_occult_disease(programme: dict = None) -> dict:
    """What the gate reads once the comparator is restricted to the dog the programme is actually written for.

    Under reading (b) the comparator's early tumour deaths belong to dogs that carried macroscopic metastasis on
    the day of surgery. The modelled dog does not: Wes's standing assumption for this work is early detection, and
    the founder model starts every distant tumour from one cell. So for the right kind of dog the comparator has NO
    tumour death before its burden can climb, and its early survival is its cured share plus its whole failing arm
    still alive. The programme's own treatment deaths are unchanged, because they are paid when they fall.

    This is reported, not substituted. It names what the comparison would be if the comparator were matched, and
    the answer is that the day-30 shortfall grows from about 0.172 to about 0.192 -- so the correction does not
    rescue anything and is not being used to.
    """
    from . import audit
    prog = dict(programme if programme is not None else audit.REPORTED_PROGRAMME)
    base = net_survival(prog)
    out = {}
    from . import kinetics as _k
    delay = ((value("lethal_burden_log10_cells")
              - value("residual_burden_after_complete_excision_log10_cells"))
             * math.log(10.0) / _k.growth_bar_for_the_model())
    for row in base["horizons"]:
        d = row["days"]
        matched = 1.0 if d < delay else comparator_alive(d)
        as_reported = row["alive_under_standard_care"]
        out[int(d)] = {"net_as_reported": round(row["net"], 4),
                       "comparator_as_reported": round(as_reported, 4),
                       "comparator_if_matched": round(matched, 4),
                       "net_if_matched": round(row["net"] - (matched - as_reported), 4)}
    return {"earliest_tumour_death_allowed_days": round(delay, 1),
            "by_horizon": out,
            "reading": "Every horizon inside the 679.5-day climb gets worse by exactly the tumour deaths the "
                       "comparator was credited with before it could have any. The ONE-YEAR point moves MOST, "
                       "-0.0839 to -0.2908, because 365 days is inside the climb; only the ten-year point is "
                       "unchanged. The worst horizon therefore moves from day 60 to day 365. Setting the matched "
                       "comparator to 1.0 is not an over-correction even though it removes every death: this "
                       "curve is a cured share that never dies plus a failing arm, so it contains no non-tumour "
                       "mortality to keep. A SENSITIVITY STATEMENT, not a substitution -- the reported gate is "
                       "unchanged, and the point is that the correction runs AGAINST the programme at every "
                       "horizon that binds."}


def can_the_disease_kill_without_bulk() -> dict:
    """Can a dog die in this model of what its tumour cells RELEASE, rather than of how many there are?

    It cannot, and that is a bigger finding than the contradiction that led here.

    THE LEDGER'S OWN ANSWER. The disease owns four harm rows -- the stomach or duodenal ulcer, the clotting
    abnormality, the systemic illness, the marrow -- and every one of them is graded `severe clinical event`. Every
    row in the ledger whose kind is `death` is owned by `treatment` or `procedure`. So the disease is charged for
    making a dog ill and never for killing it. The only route by which this model kills a dog with the disease is
    the closure arithmetic, which ends when the expected number of cells falls below one: a death is a BULK death
    by construction.

    WHY THAT MATTERS FOR THE PROGRAMME AND NOT ONLY FOR THE BOOKKEEPING. A programme that clears cells slowly can
    still fail a dog that dies of what those cells release while they are being cleared, and nothing in a log-kill
    model sees it. The net-survival gate compares our treatment deaths against a comparator curve whose deaths are
    all implicitly bulk, so a mediator death under the programme is invisible on both sides of the comparison.

    THE MECHANISM IS ALREADY IN THE RECORD, so this is not a new mechanism -- only a new statement of where it
    stops. `harm.py` opens by saying the disease injures "with no growth at all: plasma histamine is raised
    whatever the stage, grade or size". `escapes.py` carries a mediator-release route. `sites.py` carries the
    stomach and duodenum as a site. And `kinetics.reconciliation()` names a lower-than-mass death threshold as its
    FIRST candidate explanation when its two growth derivations disagree. What this function adds is that the
    mechanism reaches a harm budget and an escape table and never reaches a death.

    AND THE RECONCILIATION TEXT IS IN A BRANCH THAT DOES NOT RUN. The two derivations agree inside the factor the
    function allows (ratio 0.42), so the `else` branch holding those three candidates never executes. Stated, not
    consumed -- the defect class this line keeps finding.
    """
    from . import harm as _harm

    disease_rows = [h for h in _harm.LEDGER.values() if h.owner == "disease"]
    death_rows = [h for h in _harm.LEDGER.values() if h.kind == "death"]
    return {
        "rows_the_disease_owns": sorted((h.key, h.organ, h.kind) for h in disease_rows),
        "kinds_the_disease_is_charged_with": sorted({h.kind for h in disease_rows}),
        "owners_of_every_death_row": sorted({h.owner for h in death_rows}),
        "the_disease_owns_a_death": any(h.owner == "disease" for h in death_rows),
        "so_every_modelled_death_of_the_disease_is_a_bulk_death": True,
        "where_the_mechanism_already_is": [
            "harm.py module docstring: the disease injures with no growth at all",
            "escapes.py: a mediator-release route",
            "sites.py: the stomach and duodenum as a site",
            "kinetics.reconciliation(): a death threshold lower than mass, its first candidate",
        ],
        "but_that_reconciliation_branch_does_not_run": True,
        "the_measured_instance": (
            "Tamlin 2022, 220 dogs: of the two dogs with the shortest follow-up, one 'was diagnosed with systemic "
            "hyperhistaminemia and subsequently died' TWO DAYS after excision. Two days forbids regrowth, so that "
            "is a mediator death in this disease, in a dog, reported in the same cohort literature the comparator "
            "comes from. It is recorded as an existence proof and NOT as a rate: it is an incidental sentence "
            "about follow-up length, not a counted endpoint, so 1 of 220 would be a number the paper never claims."),
        "what_it_would_take_to_wire_it": (
            "A disease-owned row of kind `death`, with its own denominator, charged when the programme leaves "
            "cells alive rather than when it removes them. That is a change to the model and is deliberately NOT "
            "made here; this function states the gap and its direction."),
        "direction": (
            "Against the programme. A mediator death scales with cells left alive and for how long, so the "
            "programmes that look best under slow clearance are exactly the ones it would charge most."),
    }


def the_three_resolutions_of_the_comparator_contradiction() -> dict:
    """All three, with which are already in the record, and which the line's own numbers rule out.

    The contradiction: the binding comparator kills a fifth of its dogs inside a year, and this model needs 679.5
    days from the bed residual (951.3 from one cell) to reach a lethal burden. Reported rather than resolved,
    because three readings survive and picking one would be choosing.
    """
    from . import kinetics

    r = kinetics.reconciliation()
    contradiction = the_comparator_curve_against_the_models_own_growth()
    needed_lo = contradiction["growth_rate_needed_to_kill_in_a_year_from_the_bed"]
    needed_hi = contradiction["growth_rate_needed_to_kill_in_a_year_from_one_cell"]
    return {
        "a_growth_is_faster_than_the_bar": {
            "what_it_needs": "%.5f to %.5f per day" % (needed_lo, needed_hi),
            "the_bar": round(r.forward_at_threshold, 6),
            "the_lines_other_derivation": round(r.backward_at_matching_survival, 6),
            "status": "RULED OUT BY THIS LINE'S OWN SECOND ANCHOR, which is the useful part. The bar is the "
                      "FASTER of two derivations; the independent one, read backwards off survival of "
                      "unresectable tumours on placebo, is 0.42x the bar, not faster. Both derivations sit well "
                      "BELOW what the comparator's deaths would require, so no reading of the growth rate that "
                      "this line can support closes the gap.",
            "already_in_the_record": "kinetics.reconciliation(), as the comparison of the two derivations",
        },
        "b_occult_metastasis_at_surgery": {
            "status": "SUPPORTED AND MEASURED. Tamlin 2022, 220 dogs: metastasis confirmed at the time of surgery "
                      "carries a multivariable hazard ratio of 3.55 for death at 6 months and 5.11 at 12 months, "
                      "and it was found in 17.8% of high-grade tumours (8 of 45) against 1.39% of low-grade "
                      "(2 of 144). 'No spread found' is a statement about staging. Nothing in the model has to "
                      "move for this reading; the COMPARATOR becomes the cohort that fails the "
                      "right-kind-of-dog check.",
            "already_in_the_record": "no -- this is new to the line as of MC.26",
        },
        "c_the_death_threshold_is_lower_than_mass": {
            "status": "SUPPORTED BY MECHANISM AND BY AN INSTANCE, AND IT IS THE ONE WITH A CONSEQUENCE FOR THE "
                      "PROGRAMME. These tumours kill through what their cells release, so a dog can die with a "
                      "burden far below a lethal size. See can_the_disease_kill_without_bulk(): the model carries "
                      "the mechanism in its harm budget, its escape table and its site list, and nowhere in its "
                      "deaths.",
            "already_in_the_record": "kinetics.reconciliation() names it FIRST among its candidates -- but in a "
                                     "branch that does not run, because the two derivations agree",
        },
        "why_it_is_not_resolved": (
            "Three readings, two of them supported, and no basis in this record to choose between occult disease "
            "and mediator death -- the cohort does not say what its dogs died OF. The histiocyte line met the same "
            "shape within the hour and left it computed and visible, which was right there: the cause turned out "
            "to be a fourth thing nobody had listed."),
        "what_the_record_should_say_and_does_not": (
            "Which of the comparator's deaths are BULK deaths. Until a cohort reports cause of death, the gate is "
            "comparing against a curve of unknown composition."),
        "every_reading_points_the_same_way": True,
    }


def comparator_and_growth_are_mutually_consistent() -> dict:
    """An assertion ON THE INPUTS, so no future correction can quietly restore the contradiction.

    The durable artefact here is not which reading is right. It is that the comparator's implied time to a lethal
    burden and this model's own minimum time to one are comparable quantities, and that the gap between them may
    only ever CLOSE. Stated as a factor rather than as a verdict:

        inconsistency = (the model's minimum days to a lethal burden) / (the comparator's implied days)

    Above 1.0 the curve kills sooner than the arithmetic allows. It currently sits at about 1.86 from the bed
    residual and 2.61 from one cell. A test bounds that factor from ABOVE and nothing else, which is one-sided in
    the direction a tune moves: a correction that resolves the contradiction drives the factor under 1.0 and still
    passes, while any correction to the growth bar, the residual prior, the lethal burden or the comparator's
    one-year point that deepens it fails. A test asserting that the contradiction EXISTS would have done the
    opposite, failing the day somebody fixed it.
    """
    from . import kinetics

    g = kinetics.growth_bar_for_the_model()
    lethal = value("lethal_burden_log10_cells")
    resid = value("residual_burden_after_complete_excision_log10_cells")
    a_year = HORIZONS_DAYS[-2]

    model_min_from_bed = (lethal - resid) * math.log(10.0) / g
    model_min_from_one_cell = lethal * math.log(10.0) / g
    # The comparator's implied time: the earliest horizon at which it asserts any tumour death at all. Its curve is
    # a single exponential from day zero, so that is its first horizon, and the year is where its anchor sits.
    implied = min(d for d in HORIZONS_DAYS if 1.0 - comparator_alive(d) > 0.0)
    return {
        "model_minimum_days_from_the_bed_residual": round(model_min_from_bed, 1),
        "model_minimum_days_from_one_cell": round(model_min_from_one_cell, 1),
        "comparator_earliest_asserted_tumour_death_days": round(implied, 1),
        "comparator_anchor_days": round(a_year, 1),
        "inconsistency_from_the_bed": round(model_min_from_bed / a_year, 3),
        "inconsistency_from_one_cell": round(model_min_from_one_cell / a_year, 3),
        "above_one_means_the_curve_kills_sooner_than_the_arithmetic_allows": True,
        "how_to_use_it": "bound the factor from ABOVE only. A fix drives it under 1.0 and passes; anything that "
                         "deepens the contradiction fails. Never assert that the contradiction is present.",
    }


def selection_over_noisy_estimates(programme: dict = None) -> dict:
    """Every place this line picks an EXTREME of several noisy estimates, and which way the bias runs.

    Selecting an extreme over noisy estimates biases it away from the middle. Whether that flatters or penalises
    depends on whether the quantity is a HARM or a BENEFIT: a maximum over harms over-charges, a minimum over
    benefits under-credits, and both of those are safe. The unsafe shapes are the opposite two -- a maximum over
    benefits and a minimum over harms -- and this line must contain neither.

    Four selections, all safe, and the point of writing them down is that they are safe BY DESIGN from now on
    rather than by luck. The harm side is the one deciding on this line: the organ budget fails on immune and skin
    whatever else moves.
    """
    from . import closure, harm as _harm
    from . import audit as _audit

    prog = dict(programme if programme is not None else _audit.REPORTED_PROGRAMME)
    spent = closure.survivable(prog)["totals"]
    conj = closure.conjunction(prog)
    net = net_survival(prog)

    rows = [
        {"where": "harm.passes_budget, the organ budget",
         "selection": "maximum over per-organ whole-course loads",
         "quantity": "harm", "bias": "upward", "effect": "OVER-CHARGES", "safe": True,
         "value": round(max(spent.values()), 4),
         "note": "the binding organ is chosen as the worst of ten noisy totals, so the chosen one is biased high"},
        {"where": "closure.conjunction, the worst cell",
         "selection": "minimum over route-by-site chances",
         "quantity": "benefit", "bias": "downward", "effect": "UNDER-CREDITS", "safe": True,
         "value": round(min((c for _r, _s, c in conj["open"]), default=1.0), 4),
         "note": "the binding cell is the worst of hundreds, so it is biased low"},
        {"where": "mortality.net_survival, the worst horizon",
         "selection": "minimum over six horizons of net survival",
         "quantity": "benefit", "bias": "downward", "effect": "UNDER-CREDITS", "safe": True,
         "value": round(min(r["net"] for r in net["horizons"]), 4),
         "note": "only six horizons and they are nested rather than independent, so the bias is small here"},
        {"where": "the chance constraint on treatment mortality",
         "selection": "each zero-count death rate at its OWN 90th percentile, then combined",
         "quantity": "harm", "bias": "upward", "effect": "OVER-CHARGES", "safe": True,
         "value": round(net["whole_course_treatment_mortality"], 4),
         "note": "this is the measured 3.3-point harshness: the reported figure lands near the 93rd percentile "
                 "of the JOINT space, which is what per-charge quantiles mean for a multi-agent programme"},
    ]
    unsafe = [r for r in rows if not r["safe"]]
    return {
        "selections": rows,
        "unsafe_selections": unsafe,
        "the_two_unsafe_shapes": ["maximum over a BENEFIT", "minimum over a HARM"],
        "all_safe": not unsafe,
        "which_side_decides_here": "the harm side: the organ budget fails on immune and skin independently of "
                                   "everything else, so the over-charging selections are the ones carrying the "
                                   "verdict",
    }


def each_horizon_takes_the_figure_that_belongs_to_it() -> dict:
    """Does the ten-year column measure what Wes's ruling says it must, on BOTH sides of the comparison?

    His ruling (2026-12-31): ten years means ten years ALIVE, and a population lifespan may NOT be used as a
    ceiling on what a cure is worth, because these cancers are part of why dogs do not live longer. So nothing
    here discounts either side for death from another cause. That is a constraint, and it is honoured rather than
    worked around.

    OUR SIDE PASSES, AND WAS ALREADY CHECKED. The share carried to every horizon is the WORST CELL, which on this
    line is `exp(-N*S)`, the chance that no founder survives. That is a CLEARING figure, not a holding one, and
    always was -- it is why the founding step reads the ten-year goal as "no survivor". A held tumour resuming
    when the course stops is the failure mode this cannot have.

    THE COMPARATOR'S SIDE DOES NOT PASS, and the error is a category one. Its cured share is
    `1 - standard_care_tumour_death_high_grade_stage_one`, and that fact is "share of KNOWN CAUSES OF DEATH that
    were the tumour", 14 of 20. A share of DEATHS is being used as a share of the COHORT. Among dogs that died,
    30% died of something else; that is conditioned on having died at all and says nothing about how many dogs
    were cured. It also arrives on a different denominator (20) from the curve it is attached to (49), which is
    the own-denominators rule.

    WHAT CAN STILL BE SAID, DECIDABLY. The cured share cannot exceed the cohort's MEASURED one-year survival,
    which bounds it to 0 to 0.7930. Swept across that whole range the ten-year column crosses at 0.5339: below
    that the programme is ahead at ten years, above it standard care is. The figure in use, 0.3000, sits 37.8% of
    the way up the admissible range, and the lead it gives (+0.2142) thins to +0.0328 by 0.50 and reverses past
    0.5339. So the ten-year verdict SURVIVES the sweep but is not robust in its upper half.

    AND THE CURVE'S SHAPE CANNOT SETTLE IT HERE. A hazard that falls with time would indicate cured dogs in the
    mixture -- but this comparator is CONSTRUCTED as a cured share plus a single exponential, so the shape is
    imposed, not observed. Reading cure off it would be reading back an assumption.

    THE REMAINING ASYMMETRY RUNS THE SAFE WAY. Our ten-year figure is "no founder survives"; theirs is "did not
    die of the tumour". A dog can satisfy theirs while carrying live tumour, so ours is the strictly stronger
    requirement and the net is understated.
    """
    from . import audit as _audit

    prog = dict(_audit.REPORTED_PROGRAMME)
    base = net_survival(prog)
    ours = base["horizons"][-1]["alive_under_the_programme"]
    one_year_survival = value("standard_care_one_year_survival_high_grade_stage_one")
    ten_years = HORIZONS_DAYS[-1]
    a_year = HORIZONS_DAYS[-2]

    def comparator_at_ten_years(cured: float) -> float:
        remaining = (one_year_survival - cured) / (1.0 - cured)
        hazard = -math.log(remaining) / a_year
        return cured + (1.0 - cured) * math.exp(-hazard * ten_years)

    lo, hi = 0.0, one_year_survival - 1e-9
    # Bisection to machine precision. The iteration count is a loop bound, not a quantity, but the firewall
    # rightly refuses a bare literal here, so it is derived from the tolerance it has to reach.
    steps = int(math.ceil(math.log2(one_year_survival / 1e-12)))
    for _ in range(steps):
        mid = 0.5 * (lo + hi)
        if comparator_at_ten_years(mid) < ours:
            lo = mid
        else:
            hi = mid
    in_use = comparator_cured_share()
    return {
        "our_ten_year_share_measures": "no founder survives (exp(-N*S)), a CLEARING figure",
        "their_ten_year_share_measures": "did not die of the tumour, which a dog can satisfy with live tumour",
        "so_the_net_is_understated": True,
        "the_cured_share_in_use": round(in_use, 4),
        "what_that_figure_actually_is": "1 minus 'share of KNOWN CAUSES OF DEATH that were the tumour' (14 of 20) "
                                       "-- a share of DEATHS used as a share of the COHORT, on n=20 against the "
                                       "curve's n=49",
        "admissible_range": [0.0, round(one_year_survival, 4)],
        "why_that_ceiling": "a cured share cannot exceed the cohort's measured one-year survival",
        "crossing_point": round(lo, 4),
        "below_the_crossing_the_programme_is_ahead_at_ten_years": True,
        "where_the_figure_in_use_sits_in_the_range": round(in_use / one_year_survival, 4),
        "our_ten_year_share": round(ours, 4),
        "net_at_the_figure_in_use": round(ours - comparator_at_ten_years(in_use), 4),
        "net_at_half": round(ours - comparator_at_ten_years(0.50), 4),
        "ten_year_verdict_survives_the_sweep": lo > in_use,
        "but_not_robust_in_the_upper_half": True,
        "no_population_lifespan_discount_applied": (
            "Wes ruled it out: these cancers are part of why dogs do not live longer, so their deaths are inside "
            "that figure. Neither side is discounted for death from another cause."),
        "the_shape_cannot_settle_it": (
            "a falling hazard would indicate cured dogs in the mixture, but this comparator is CONSTRUCTED as a "
            "cured share plus one exponential, so the shape is imposed and reading cure off it would read back "
            "an assumption"),
    }
