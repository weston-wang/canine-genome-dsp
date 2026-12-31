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


def what_the_innate_arm_would_have_to_deliver(programme: tox.Programme | None = None,
                                             n: int = 2000) -> dict:
    """What a CD47-blockade-style innate agent would have to kill at, to close the shortfall.

    The agent is in the catalogue with NO kill term, because its only quantified result is a
    combination whose partner cannot be supplied in this disease (see the agent's note). Asserting
    a rate for it would be the repeated mistake this project has recorded: an assumed rate instantly
    becomes the best answer to everything. So this function runs the question the other way round
    and reports the REQUIREMENT, which needs no rate at all.

    Two things make the requirement a fair question rather than a rhetorical one. Its effector is
    innate, so it is not defeated by the three escapes that switch off the T cell -- that is in the
    agent's `not_defeated_by` and is a structural fact, not an effect size. And its organ charge is
    the marrow, which this programme has largely spent on nothing else, so there is budget for it.
    """
    programme = programme or RECORDED
    need = kill_required()["kappa needed"]
    have = what_the_catalogue_supplies(programme)["kappa delivered"]
    gap = need - have
    agent = cat.agent("cd47_blockade")
    rng = np.random.default_rng(11)
    fits = 0.0
    for dose in (1.0, 0.9, 0.8, 0.75, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1):
        trial = tox.Programme(programme.key + " + the innate agent",
                              {**programme.doses, agent.key: dose})
        if tox.gate(trial, np.random.default_rng(11), n)["passes at the central estimate"]:
            fits = dose
            break
    with_it = tox.Programme(programme.key + " + the innate agent",
                            {**programme.doses, agent.key: 1.0})
    g = tox.gate(with_it, rng, n)
    return {
        "kappa the closure needs": need,
        "kappa the catalogue delivers": have,
        "kappa this one agent would have to add": gap,
        "as a multiple of everything else combined": gap / have if have else float("inf"),
        "largest dose of it the whole-course budget allows": fits,
        # Kill linear in dose fraction is this line's conservative convention, so a dose cut
        # raises the kill-per-full-dose the agent would need by exactly its reciprocal.
        "kappa it would need at full dose, given that cut": gap / fits if fits else float("inf"),
        "does the budget have room for it at full dose": g["passes at the central estimate"],
        "binding organ once it is added at full dose": g["binding organ"],
        "worst load once it is added at full dose": g["worst load"],
        "escapes it is not defeated by": tuple(k for k, _ in agent.not_defeated_by),
        "is its rate known": False,
        "why the rate is not asserted": agent.note.split(". ")[0] + ".",
        "what would settle it": "a single-agent response or survival measurement of CD47 blockade "
                                "in a dog with a solid tumour -- the reagent exists and has been "
                                "given to mice carrying canine cells, so this is a trial that can "
                                "be run, not a molecule that has to be invented. Failing that, an "
                                "antigen on this tumour with a measured prevalence, to supply the "
                                "eat-me signal the mechanism needs; the one measured candidate in "
                                "this disease is IGF1R at 41%.",
    }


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
        {"what": "a single-agent kill rate for CD47 blockade in a dog",
         "state": "NO RATE IN ANY DOG",
         "because": "The agent is in the catalogue and its target escape is now enumerated (C7), "
                    "but its only quantified result is a COMBINATION in mice carrying canine "
                    "lymphoma cells, and the partner is an antibody against CD20, a lineage "
                    "antigen a mammary carcinoma does not carry. Asserting a single-agent rate "
                    "would transfer the partner's contribution too. The requirement is reported "
                    "instead: it would have to add 0.82 on its own, about 1.6 times everything "
                    "else in the catalogue combined, and the whole-course budget allows it at "
                    "0.8 of dose, so about 1.03 at full dose. Not impossible; entirely "
                    "unmeasured.",
         "which code path would change": "mammary_closure.what_the_innate_arm_would_have_to_"
                                         "deliver() would be replaced by a kill_key on "
                                         "mammary_catalogue.agent('cd47_blockade')."},
        {"what": "CD47 on the surface of THIS tumour's cells",
         "state": "MEASURED ON THE WRONG CELL",
         "because": "The one canine mammary CD47 measurement is in the circulating MONOCYTES of "
                    "tumour-bearing dogs. A monocyte displaying CD47 is not a tumour cell hiding "
                    "behind it. The escape is carried as EXPECTED on the conserved mechanism, "
                    "with its prevalence named as unmeasured rather than assumed. The proxy is a "
                    "CD47 immunostain of canine mammary carcinoma tissue.",
         "which code path would change": "the basis of mammary_escapes.route('C7') would move "
                                         "from EXPECTED to SHOWN IN DOGS, and the agent would "
                                         "gain a prevalence to be scaled by."},
        {"what": "an antigen with a measured prevalence in this disease for an antibody, an "
                 "engager or a cell therapy to aim at",
         "state": "ONE CANDIDATE, AT 41%",
         "because": "This is now a sharper statement than 'not assessed', and it is sharp in both "
                    "directions. HER2 is ruled OUT on measurement: not one of 350 invasive canine "
                    "mammary carcinomas scored 3+, which is why intrathecal trastuzumab -- the "
                    "one agent with clinical-stage evidence in the leptomeningeal compartment, "
                    "14 of 19 patients free of neurological progression at 8 weeks -- cannot be "
                    "used here. IGF1R is ruled IN as a target and OUT as a closure: 41% of 150 "
                    "tumours at a 3+ score, which cannot carry a closure that must hold in every "
                    "dog. The same gap keeps three classes unassessed AND keeps the innate agent "
                    "without its eat-me partner, so it is load-bearing twice over.",
         "which code path would change": "mammary_catalogue.CANDIDATE_UNIVERSE would move three "
                                         "classes from NOT YET ASSESSED into the model, each "
                                         "scaled by the measured prevalence of its antigen."},
    ]
    return tuple(rows)
