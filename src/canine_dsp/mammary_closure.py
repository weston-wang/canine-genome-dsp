"""The verdict: every escape route at every occupied site, computed, under both gates.

HOW THE VERDICT IS STATED (rule 12). Not as odds. The headline is a conjunction: for each of the
665 route-by-site cells, is the site cleared when that route is working, with the toxicity budget
respected and net survival positive against surgery alone? The swept share is reported beside each
cell as the ROBUSTNESS of that verdict -- a statement about this line's inputs, never about a dog.

WHAT THE PROGRAMME HAS TO BEAT. Clearing a site means taking ln(burden) below zero, so over a
course of T days at growth g the programme's average kill must satisfy

    (kappa_bar - 1) * g * T  >=  ln(burden)

which at the derived bar and a burden of a million cells comes to kappa_bar >= 1.33: a sustained
kill a third again as fast as the tumour grows, for the whole course. That is the bar, it is
computed rather than asserted, and this module reports where the catalogue stands against it.
"""

from __future__ import annotations

import numpy as np

from canine_dsp import mammary_catalogue as cat
from canine_dsp import mammary_escapes as es
from canine_dsp import mammary_model as mm
from canine_dsp import mammary_net_survival as ns
from canine_dsp import mammary_sites as st
from canine_dsp import mammary_toxicity as tox
from canine_dsp.mammary_evidence import LEDGER

#: The programme this line reports, chosen below by `best_programme` from what passes the
#: toxicity gate. Named so that every figure in the record is traceable to one object.
RECORDED = tox.Programme(
    "surgery, a depot in the bed, the vaccine, a COX-2 inhibitor and a kinase inhibitor",
    {"mastectomy": 1.0, "bed_gene_transfer": 1.0, "cytokine_vaccine": 1.0,
     "firocoxib": 0.75, "lapatinib": 0.5},
    note="Every member exists today and every member has been given to a dog. The two agents with "
         "the largest measured effects in this disease are in it; the cytotoxics are not, because "
         "their measured kill here is near zero while their marrow and gut charges are real. THE "
         "TWO DOSE FRACTIONS ARE NOT A PREFERENCE: at full dose the pair breaks the gut budget "
         "(0.79 against 0.33), because firocoxib runs for 180 days and lapatinib for 365 and both "
         "are charged on the gut. Three quarters and a half is the largest pair that fits, at a "
         "gut load of 0.19. Varying either one alone returns zero, because the other at full dose "
         "already breaks the budget by itself -- which is the shape of a budget that binds on a "
         "shared organ rather than on either drug.")


def kill_required(burden_log10: float = 6.0, course_days: int = 540) -> dict:
    """The average kill, as a multiple of growth, needed to clear a site. Computed, not asserted."""
    g = LEDGER.get("nh.growth_rate_per_day", "closure").central()
    ln_n = burden_log10 * np.log(10.0)
    return {"burden (log10 cells)": burden_log10, "course days": course_days,
            "growth per day": g, "kappa needed": 1.0 + ln_n / (g * course_days)}


def what_the_catalogue_supplies(programme: tox.Programme | None = None,
                                site_key: str = "lung") -> dict:
    """The average kill the programme actually delivers at a freely perfused site."""
    programme = programme or RECORDED
    rng = np.random.default_rng(11)
    d = mm.draw_shared(rng, 8000)
    kappas, _oneoff, _c, T = mm._kill_profile(programme, site_key, rng, d, (), "stage IIIB")
    weighted = sum(float(np.median(k)) * min(days, T) / T for k, days in kappas.values())
    return {"site": site_key, "course days": T, "kappa delivered": weighted,
            "per agent": {k: round(float(np.median(v[0])) * min(v[1], T) / T, 3)
                          for k, v in kappas.items()}}


def cells(programme: tox.Programme | None = None, n: int = 4000,
          stage: str = "stage IIIB") -> tuple[dict, ...]:
    """Every route-by-site cell, with the site's state while that route is working."""
    programme = programme or RECORDED
    rng = np.random.default_rng(4242)
    d = mm.draw_shared(rng, n)
    out = []
    for route_key, site_key in es.cells_to_score():
        r = es.route(route_key)
        res = mm.margin(programme, site_key, np.random.default_rng(4242), d,
                        defeated=tuple(r.defeats), stage=stage)
        out.append({"route": route_key, "site": site_key, "state": res["state"],
                    "margin": res["margin"],
                    "share of the space closed": res["share of the space closed"]})
    return tuple(out)


def conjunction(programme: tox.Programme | None = None, n: int = 2000) -> dict:
    """The whole verdict, as a conjunction over cells, gates and conditions."""
    programme = programme or RECORDED
    rows = cells(programme, n)
    by_state: dict[str, int] = {}
    for c in rows:
        by_state[c["state"]] = by_state.get(c["state"], 0) + 1
    t = tox.gate(programme, np.random.default_rng(1), 8000)
    # The benefit the survival gate is allowed to credit is the SAME clearance share the model
    # computes, not a number chosen for it. Where the model clears nothing, it is zero.
    share = LEDGER.get("clear.share_of_sites_cleared_by_the_programme", "closure").central() \
        if any(k in mm.OUTCOME_CALIBRATED for k in programme.doses) else 0.0
    surv = {s: ns.gate(programme, s, share, np.random.default_rng(2), 4000)
            for s in ns.mi.STAGES}
    need = kill_required()
    have = what_the_catalogue_supplies(programme)
    return {
        "programme": programme.key,
        "route-by-site cells": len(rows),
        "by state": by_state,
        "sites open on every reading": tuple(sorted(
            {c["site"] for c in rows}
            - {c["site"] for c in rows
               if c["state"] in (mm.CLOSED, mm.CLOSED_ON_THE_OUTCOME)})),
        "sites closed on the arithmetic": tuple(sorted(
            {c["site"] for c in rows if c["state"] == mm.CLOSED})),
        "toxicity gate": {"binding organ": t["binding organ"], "worst load": t["worst load"],
                          "passes": t["passes at the central estimate"]},
        "benefit credited to the survival gate": share,
        "net survival by stage": {s: {"worst net": v["worst net"],
                                      "passes": v["passes at every checkpoint"],
                                      "share of harm that buys nothing":
                                          v["share of the harm that buys nothing"]}
                                  for s, v in surv.items()},
        "kill needed": need["kappa needed"],
        "kill delivered": have["kappa delivered"],
        "shortfall": need["kappa needed"] - have["kappa delivered"],
        "closed on the arithmetic": by_state.get(mm.CLOSED, 0) == len(rows),
        "closed on either reading": (by_state.get(mm.CLOSED, 0)
                                     + by_state.get(mm.CLOSED_ON_THE_OUTCOME, 0)) == len(rows),
    }


def break_even_table() -> str:
    """What a treatment that kills one dog in ten has to achieve, by stratum."""
    p = tox.Programme("a treatment that kills one dog in ten",
                      {"mastectomy": 1.0, "high_dose_with_graft": 1.0})
    out = ["| stratum | share of any harm that buys nothing | share of the uncured dogs a "
           "treatment killing 1 dog in 10 must cure, just to break even |", "|---|---|---|"]
    for s in ns.mi.STAGES:
        b = ns.harm_paid_by_dogs_who_never_needed_it(s)
        k = ns.kill_needed_to_break_even(p, s)
        out.append(f"| {s} | {b['share of any harm that buys nothing']:.0%} | "
                   f"{'impossible: more than all of them' if k >= 0.999 else f'{k:.0%}'} |")
    return "\n".join(out)


def what_is_missing() -> tuple[dict, ...]:
    """Named, computed statements of what this line does not have. Not a list of absences.

    Rule 11: an item belongs here only if its basis is missing or contradicted, not if it is
    merely undemonstrated in the dog. Each entry says which code path would have to change.
    """
    need = kill_required()["kappa needed"]
    have = what_the_catalogue_supplies()["kappa delivered"]
    rows = [
        {"what": "a sustained kill that exceeds the tumour's growth",
         "state": "FAILS",
         "because": f"clearing a site needs an average kill {need:.2f} times the growth rate for "
                    f"the whole course, and every agent in this disease with a measured effect "
                    f"adds up to {have:.2f}. The shortfall is {need - have:.2f}, so the gap is "
                    f"not a detail of scheduling: no combination of the measured agents holds "
                    f"the tumour still, let alone clears it.",
         "which code path would change": "mammary_inputs.kill.* would have to carry a larger "
                                         "measured or transferred kappa, or mammary_catalogue "
                                         "would have to hold an agent that is not there yet."},
        {"what": "an escape specific to natural-killer-cell killing",
         "state": "NOT ENUMERATED",
         "because": es.route_or_effector_note("natural-killer-cell killing"),
         "which code path would change": "mammary_escapes.ROUTES would gain a route, and every "
                                         "cell count in the record would change with it."},
        {"what": "an escape specific to macrophage phagocytosis",
         "state": "NOT ENUMERATED",
         "because": es.route_or_effector_note("macrophage phagocytosis"),
         "which code path would change": "mammary_escapes.ROUTES, as above."},
        {"what": "an antigen with a measured prevalence in this disease for an antibody, an "
                 "engager or a cell therapy to aim at",
         "state": "NOT ASSESSED",
         "because": cat.verdict(es.ANTIBODY).what_would_change_it,
         "which code path would change": "mammary_catalogue.CANDIDATE_UNIVERSE would move three "
                                         "classes from NOT YET ASSESSED into the model."},
    ]
    return tuple(rows)
