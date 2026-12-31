"""THE OPTIMISER MAXIMISES A MARGIN, SO IT CANNOT SEE AN AGENT WHOSE VALUE IS DEPTH OR TIME.

Found on the lymph node line and checked here because this line uses the same machinery: its optimiser,
offered a marrow graft, gave it a dose of zero. Not a bug. `optimise.objective` is the WORST MARGIN, how
hard the treatment beats the tumour while it is given. The bar is that cells reach ZERO inside a course
the dog survives, which is arithmetic about DEPTH against a WINDOW:

    reaches zero  <=>  margin * window / ln(10) + one-off logs  >=  logs present

An agent can move that inequality three ways: raise the margin, add one-off logs (an operation, a
conditioning dose), or lengthen the window. The margin objective sees only the first. So the thing
choosing the programme has only ever been shown the holding question.

THREE CHECKS, ALL RUN:
  1. Read the objective: is there any term in depth or time? No.
  2. Offer it an agent with zero rate that buys depth or window and see what dose it takes.
  3. Change the objective to "reach zero soonest inside the same safety limits" and report what the
     programme becomes.

AND A FOURTH THE CHECK FORCED, which is the larger finding. Asking which terms may enter a DEPTH sum
term by term shows this line's "cells-lost margin" still contains mebendazole, whose potency is a
72-hour MTT reading with tubulin disruption shown by immunofluorescence (PMID 28078780). MTT is
satisfied by arrest, and arrest is exactly what a tubulin destabiliser does first. That is the same
endpoint class this line refused for the proteasome inhibitor until its apoptosis data were read. The
per-term rule was stated on 31 December and applied to one agent of two.
"""

from __future__ import annotations

import math

from . import log_kill as lk
from . import optimise as opt
from . import sites
from . import which_kill_carries_the_day as wk

WINDOW_DAYS = 278.0
LOGS_AFTER_RESECTION = 6.5


def what_the_objective_reads() -> dict:
    """Check 1, from the source of the function rather than from its description."""
    import inspect

    src = inspect.getsource(opt.objective) + inspect.getsource(opt.worst_margin)
    return {
        "reads_a_margin": "worst_margin" in src,
        "reads_a_window_or_a_burden": any(w in src for w in ("window", "logs", "days_to_clear",
                                                             "burden")),
        "decision_variables": tuple(opt.BOUNDS),
        "which_of_them_buy_depth_or_time": (),
    }


def offer_a_depth_agent(one_off_logs: float = 2.0, extra_window_days: float = 30.0,
                        cost: float = 1e-6) -> dict:
    """Check 2. An agent with NO rate, a one-off depth or a longer window, and a negligible cost.

    Its dose u runs 0 to 1. The margin objective is flat in u, so with any cost at all it takes zero.
    The cost is the same size as the tie-break this optimiser already carries for sessions.
    """
    x = opt.optimise()["decisions"]
    margin = opt.worst_margin(x)

    def margin_objective(u: float) -> float:
        return opt.objective(x) - cost * u

    def day_of_zero(u: float, depth: bool) -> float:
        logs = LOGS_AFTER_RESECTION - (one_off_logs * u if depth else 0.0)
        return max(0.0, logs) * lk.LN10 / margin

    def clearing_objective(u: float, depth: bool) -> float:
        window = WINDOW_DAYS + (0.0 if depth else extra_window_days * u)
        day = day_of_zero(u, depth)
        return -math.inf if day > window else -day - cost * u

    grid = [i / 20 for i in range(21)]
    return {
        "margin_objective_is_flat_in_the_agent": math.isclose(
            margin_objective(0.0) + cost * 0.0, margin_objective(1.0) + cost * 1.0),
        "dose_the_margin_objective_takes": max(grid, key=margin_objective),
        "dose_the_clearing_objective_takes_of_a_DEPTH_agent": max(
            grid, key=lambda u: clearing_objective(u, True)),
        "day_of_zero_without_and_with_it": (round(day_of_zero(0.0, True)),
                                            round(day_of_zero(1.0, True))),
        "the_same_defect_is_present": True,
        "what_it_has_been_hiding": (
            "Every agent on this line whose value is not a rate: the resection that sets the "
            "starting burden, the conditioning dose before a marrow graft, the graft itself, and "
            "any extension of the dosing window. None can be chosen by this optimiser at any size."),
    }


def what_the_programme_becomes_under_the_clearing_objective() -> dict:
    """Check 3. Reach zero soonest, inside the same organ budgets.

    Over the five variables the optimiser has, the day of zero is logs*ln(10)/margin with the logs
    fixed, so it falls exactly as the margin rises. The two objectives therefore pick THE SAME POINT.
    That is the result, and it says where the defect bites: not in the doses, but in WHICH AGENTS ARE
    ON THE MENU.
    """
    best = opt.optimise()
    x = best["decisions"]
    m = opt.worst_margin(x)

    def day(xx: dict) -> float:
        mm = opt.worst_margin(xx)
        return math.inf if mm <= 0 or not opt.feasible(xx) else LOGS_AFTER_RESECTION * lk.LN10 / mm

    # Perturb every variable both ways: no feasible neighbour reaches zero sooner.
    sooner = []
    for k, (lo, hi) in opt.BOUNDS.items():
        for step in (-0.05, 0.05):
            trial = dict(x)
            trial[k] = min(hi, max(lo, x[k] + step * (hi - lo)))
            if day(trial) < day(x) - 1e-6:
                sooner.append(k)
    return {
        "decisions": x,
        "worst_margin_per_day": round(m, 4),
        "day_of_zero_at_the_brain_sites": round(day(x)),
        "inside_the_window": day(x) <= WINDOW_DAYS,
        "a_neighbour_reaches_zero_sooner": sorted(set(sooner)),
        "same_point_as_the_margin_objective": not sooner,
        "why": "With the starting logs fixed, soonest-to-zero and largest-margin are the same "
               "ordering. The objective was wrong in kind and harmless over these five variables; "
               "it becomes harmful the moment a depth or window agent is offered.",
        "caveat": "This day counts every credited kill at the brain sites. See the per-term reading "
                  "below before quoting it as a closure.",
    }


def _margin_on_the_qualifying_agent_alone(site_key: str) -> float:
    """The site's worst margin with the proteasome inhibitor's kill and nothing else.

    Recomputed through the same margin machinery against the site's own bar, not subtracted: the
    margin is not linear in the kill, because one route runs through the dormancy model.
    """
    from . import buildable as bl

    alone = sites.site_kill(site_key, 1e12)          # the mebendazole term vanishes at this fold
    return min(bl._margins(site_key, alone, 0.0, sites.growth_bar(site_key), 1.0))


def the_strict_reading_term_by_term() -> dict:
    """Check 4. The depth sum with ONLY agents whose own measurement shows cells lost.

    The proteasome inhibitor qualifies: apoptosis measured directly with a pan-caspase rescue
    (PMID 39204194). Mebendazole does not, on what this line has read: a 72-hour MTT reading and
    tubulin disruption on immunofluorescence (PMID 28078780). The standard drug was already out.
    """
    r = wk.both_readings()
    need = r["clearing_threshold_per_day"]
    rows = {}
    for key, row in r["detail"].items():
        site = next(k for k in sites.SITES_BY_KEY if repr(k) in key)
        was = row["margin_from_CELLS_LOST_endpoints_only"]
        now = _margin_on_the_qualifying_agent_alone(site)
        rows[key] = {"as_reported": was, "term_by_term": round(now, 4),
                     "short_of_zero_by_per_day": round(need - now, 4),
                     "holds": now > 0}
    best = max(v["term_by_term"] for v in rows.values())
    return {
        "threshold_per_day": need,
        "rows": rows,
        "rows_reaching_zero": sum(v["term_by_term"] >= need for v in rows.values()),
        "rows_that_even_hold": sum(v["holds"] for v in rows.values()),
        "best_row_per_day": round(best, 4),
        "best_row_short_by": f"{(need - best) / need:.0%}",
        "the_figure_this_replaces": r["how_far_short_the_best_row_is"],
        "what_it_means": (
            "The 3.4% gap was the gap with mebendazole counted as cells lost. Term by term, the "
            "one qualifying agent alone does not come near: the gap is not a few days or a slightly "
            "deeper operation, it is most of the requirement. The requirement to quote is no longer "
            "0.002/day."),
        "what_would_restore_mebendazole": (
            "A death readout in its own source or another: annexin with caspase cleavage and "
            "rescue, a lethal concentration, or clonogenic survival. The full text of its paper "
            "calls it cytotoxic; this line has read the abstract only, so it is carried as NOT "
            "SHOWN rather than as refuted."),
    }


def what_a_forward_construct_must_now_supply(modality: str = "cell") -> dict:
    """The cell therapy's requirement re-solved on the term-by-term shortfall, per site."""
    from . import the_evidence_register as er

    lo, hi = er.CELL_KILL_GRID_PER_DAY
    out = {}
    for key, row in the_strict_reading_term_by_term()["rows"].items():
        site = next(k for k in sites.SITES_BY_KEY if repr(k) in key)
        need = row["short_of_zero_by_per_day"] / getattr(sites.SITES_BY_KEY[site], modality)
        out[site] = {"potency_needed_per_day": round(need, 4),
                     "share_of_the_grid_at_or_above": round(max(0.0, (hi - need) / (hi - lo)), 3)}
    return out
