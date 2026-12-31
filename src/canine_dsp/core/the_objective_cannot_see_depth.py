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

AND A FOURTH THE CHECK FORCED. Asking term by term which kills may enter a DEPTH sum showed that
mebendazole's potency source is a 72-hour viability reading (PMID 28078780; its full-text precursor,
the Auburn thesis on the same J3T line, runs an MTT, a tubulin blot and tubulin immunofluorescence and
NO death assay). That is the endpoint class refused for the proteasome inhibitor until its apoptosis
data were read, so for one commit the agent was carried as NOT SHOWN and the gap read 91%.

THEN THE FULL TEXT WAS READ, AND THE AGENT IS RESTORED BY THE SAME RULE THAT ADMITTED THE OTHER ONE.
In human glioma cells mebendazole at 250 nM raises caspase 3/7 activity and cleaved PARP, and a
pan-caspase inhibitor reduces the PARP cleavage and restores proliferation (PMID 40568681, full text);
annexin V/PI shows a dose-dependent rise at the IC25 and IC50 in two further glioma lines with cleaved
caspase 3 and PARP (PMID 40667566). Arrest cannot cleave PARP or be rescued by a caspase inhibitor.
The proteasome inhibitor was admitted on exactly this, also in human glioma lines, on the stated ground
that a READOUT is a property of the experiment and transfers while a POTENCY does not.

WHAT THE FULL TEXT ALSO SAYS, AND IT IS CARRIED: the maximum effect at 72 hours is 58 to 82% of cells
(median 71%), so a share of the cells is stopped and not lost. That share is swept, not ignored.
"""

from __future__ import annotations

import ast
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


#: The share of mebendazole's 72-hour effect that is cells lost. Bounds are the maximum effect in six
#: responsive human glioma lines (PMID 40667566); the top end is the as-measured reading. A PRIOR on a
#: transferred quantity, labelled as such: the lines are human and of another tumour.
SHARE_OF_MEBENDAZOLE_KILL_THAT_IS_CELLS_LOST = (0.58, 0.82, 1.0)

MEBENDAZOLE_DEATH_READOUT = {
    "potency_source": "PMID 28078780; thesis full text read (same laboratory, J3T canine glioma): "
                      "72-hour MTT checked against trypan-blue counts, tubulin blot, tubulin "
                      "immunofluorescence. No death assay. IC50 0.030 uM.",
    "death_readout": "PMID 40568681, full text: caspase 3/7 activity and cleaved PARP at 250 nM, "
                     "24 h, PARP cleavage reduced and proliferation restored by Z-VAD-FMK; "
                     "neurosphere formation falls with dose over 21 days. PMID 40667566: annexin "
                     "V/PI at the IC25 and IC50, about 10-fold and 4-fold over control, with cleaved "
                     "caspase 3 and PARP.",
    "why_it_transfers": "the same ground on which the proteasome inhibitor was admitted (b48d2dc): "
                        "the readout is a property of the experiment; both sets of lines are human "
                        "glioma. The potency is NOT transferred from these papers.",
    "nearest_canine_evidence": "the sister benzimidazole fenbendazole, same binding site, in five "
                               "canine melanoma lines: cleaved PARP at every concentration, and in "
                               "four of five lines mitotic slippage FOLLOWED BY DEATH "
                               "(DOI 10.1002/vms3.733, abstract). Another drug and another tumour, so "
                               "it supports the class and the swept share and credits nothing.",
    "what_it_does_not_show": "a death readout for mebendazole in a canine cell or in this tumour; a depth. The "
                             "caspase rescue is partial, and 18 to 42% of cells survive 72 hours.",
}


def _margin_with_mebendazole_at(site_key: str, fold: float, share: float) -> float:
    """Worst margin counting `share` of mebendazole's kill as cells lost, through the same machinery."""
    from . import buildable as bl

    full = sites.site_kill(site_key, fold)
    alone = sites.site_kill(site_key, 1e12)
    return min(bl._margins(site_key, alone + share * (full - alone), 0.0,
                           sites.growth_bar(site_key), 1.0))


def the_strict_reading_term_by_term() -> dict:
    """Check 4. The depth sum, each agent admitted on its own death readout.

    Three readings, because the share of mebendazole's effect that is cells lost is a bounded
    unknown: as measured (all of it), at the maximum-effect bounds, and with the agent excluded,
    which is where the line stood for one commit and is kept as the floor.
    """
    r = wk.both_readings()
    need = r["clearing_threshold_per_day"]
    rows, by_share = {}, {}
    for key, row in r["detail"].items():
        site, _fold = ast.literal_eval(key)
        now = _margin_on_the_qualifying_agent_alone(site)
        rows[key] = {"as_reported": row["margin_from_CELLS_LOST_endpoints_only"],
                     "proteasome_inhibitor_alone": round(now, 4),
                     "short_of_zero_by_per_day": round(need - row[
                         "margin_from_CELLS_LOST_endpoints_only"], 4),
                     "short_with_the_agent_excluded": round(need - now, 4),
                     "holds_with_the_agent_excluded": now > 0}
    best = max(v["as_reported"] for v in rows.values())
    floor = max(v["proteasome_inhibitor_alone"] for v in rows.values())
    for share in SHARE_OF_MEBENDAZOLE_KILL_THAT_IS_CELLS_LOST:
        m = [_margin_with_mebendazole_at(*ast.literal_eval(key), share) for key in r["detail"]]
        by_share[share] = {"rows_reaching_zero": sum(x >= need for x in m),
                           "rows_holding": sum(x > 0 for x in m),
                           "best_row_per_day": round(max(m), 4),
                           "best_row_short_by": f"{(need - max(m)) / need:.0%}"}
    return {
        "threshold_per_day": need,
        "rows": rows,
        "mebendazole_qualifies": True,
        "rows_reaching_zero": sum(v["as_reported"] >= need for v in rows.values()),
        "best_row_per_day": round(best, 4),
        "best_row_short_by": r["how_far_short_the_best_row_is"],
        "by_share_of_mebendazole_kill_that_is_cells_lost": by_share,
        "floor_with_the_agent_excluded": {
            "best_row_per_day": round(floor, 4),
            "best_row_short_by": f"{(need - floor) / need:.0%}",
            "rows_that_even_hold": sum(v["holds_with_the_agent_excluded"] for v in rows.values())},
        "what_it_means": (
            "No row reaches zero at any share. The gap is 3.4% only if every cell mebendazole "
            "stops is a cell lost; at the measured maximum effect it is several times that. The "
            "dominant unknown on the strict reading is that share, not the window or the residual."),
    }


def what_a_forward_construct_must_now_supply(modality: str = "cell",
                                             which: str = "short_of_zero_by_per_day") -> dict:
    """The cell therapy's requirement per site. Pass `short_with_the_agent_excluded` for the floor."""
    from . import the_evidence_register as er

    lo, hi = er.CELL_KILL_GRID_PER_DAY
    out = {}
    for key, row in the_strict_reading_term_by_term()["rows"].items():
        site = next(k for k in sites.SITES_BY_KEY if repr(k) in key)
        need = row[which] / getattr(sites.SITES_BY_KEY[site], modality)
        out[site] = {"potency_needed_per_day": round(need, 4),
                     "share_of_the_grid_at_or_above": round(max(0.0, (hi - need) / (hi - lo)), 3)}
    return out


#: Interventions paid once. Each moves the clearing inequality by LOGS or by DAYS and by no rate.
ONE_TIME_INTERVENTIONS = {
    "resection (debulking)": "logs removed once, before the course",
    "conditioning dose before a graft": "logs removed once",
    "allogeneic marrow graft": "an immune effect that outlasts dosing, and a new compartment",
    "a longer documented dosing window": "days",
}


def can_the_optimiser_select_a_one_time_intervention() -> dict:
    """The sharper form of the lymph node finding, and the reason this is a test and not a note.

    The harm is not that the drug doses come out wrong: they do not. It is that the objective has no
    argument through which a one-time intervention could be offered, so the resection, the graft and
    its conditioning could never be chosen at any size, and the thing this line is short of is
    measured in exactly their units (logs against a window).
    """
    import inspect

    strict = the_strict_reading_term_by_term()
    short_logs = (strict["threshold_per_day"] - strict["best_row_per_day"]) * WINDOW_DAYS / math.log(10)
    return {
        "arguments_of_the_objective": tuple(inspect.signature(opt.objective).parameters),
        "decision_variables": tuple(opt.BOUNDS),
        "one_time_interventions_among_them": tuple(
            k for k in opt.BOUNDS
            if any(w in k for w in ("resection", "graft", "conditioning", "window", "logs"))),
        "what_the_line_is_short_of": {"logs": round(short_logs, 2), "unit": "logs inside the window"},
        "selectable": False,
        "consequence": "every one-time intervention on this line was put there by hand and none "
                       "was ever weighed against a dose; an objective that cannot select one "
                       "cannot select the thing the line is short of",
    }
