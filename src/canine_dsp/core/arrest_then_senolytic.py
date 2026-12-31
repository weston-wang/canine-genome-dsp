"""STOP THE CELLS, THEN KILL THE STOPPED ONES. Wes, 31 December: "Can't you stop it then give a
senolytic".

The dominant unknown on this line is the share of mebendazole's effect that is cells lost rather than
cells stopped (0.58 to 0.82 by maximum effect, PMID 40667566). This axis attacks that unknown directly:
a second agent whose target is the stopped cell. Nothing here enters the in-hand catalogue. It is
scored as a crossover and a sweep, on the forward track.

WHAT THE STOPPED CELL IS, AND WHY IT MATTERS MORE THAN THE WORD "SENOLYTIC". A colchicine-site drug
holds the cell in mitosis. During that hold the cell cannot make new MCL-1, the short-lived survival
protein, so it comes to depend on BCL-xL alone. Block BCL-xL and it dies in mitosis instead of slipping
out alive: with a kinesin-5 inhibitor, death rose from 14-95% of cells to 89-100% across four lines when
navitoclax was added, and the fate changed from slippage to death (PMIDs 21546570, 21220478). So the
target dependency is created BY THE ARREST ITSELF and does not wait for a senescence programme. That
answers the first objection (a slipped tetraploid cell is not automatically senescent) by moving the
kill earlier: the agent is given WITH the arrest, and whether a cell that already slipped is still
vulnerable is the second, weaker route, swept from never to always.

THE CEILING, WHICH IS MECHANISTIC AND NOT A CAUTION. The second agent kills cells the first has
stopped. It does not stop more cells. So it can raise the cells-lost share to 1.0 and no further, and
every row that is short AT a share of 1.0 stays short.
"""

from __future__ import annotations

import math
import random

from . import derived_rates as dr
from . import escape_by_escape as ebe
from . import optimise as opt
from . import sites
from .toxicity import Organ

SHARE_RANGE = (0.58, 0.82)

#: Of the cells an antimitotic alone leaves alive, the fraction that die when BCL-xL is blocked during
#: the arrest. From (with - alone) / (100 - alone) in the four lines of PMID 21546570, navitoclax at a
#: saturating 1 uM: 100%, 98%, 87%, 90%. HUMAN EPITHELIAL LINES, another antimitotic, in a dish.
CONVERSION_IN_A_DISH = (0.87, 1.00)

#: Grade 3/4 harm of navitoclax given continuously at 250 mg/day, 26 patients (PMID 33236943):
#: thrombocytopenia 10 of 26, any grade 3/4 event 17 of 26. Platelets die because BCL-xL is what keeps
#: a platelet alive; measured in the DOG with the parent compound, platelets falling during dosing and
#: recovering within days of stopping (PMID 17205078). Charged to the marrow axis, where the blood
#: count is read, between the platelet figure and the all-events figure.
HARM_AT_FULL_CONTINUOUS_DOSE = (10 / 26, 17 / 26)

CANINE_EVIDENCE = {
    "the harm, in the dog": "platelet loss with the parent compound, reversible in days (PMID 17205078)",
    "canine tumour cells": "navitoclax somewhat active alone in 2 of 4 canine bone-tumour lines "
                           "(PMID 29998615) and tested on canine blood-cancer cells (PMID 36433867)",
    "in this tumour": "NOTHING on BCL-xL dependence in canine histiocytic cells, in any language searched",
    "dasatinib, the other senolytic": "growth-inhibits 4 of 6 canine histiocytic sarcoma lines at 5-55 nM "
                                      "and raises the apoptotic index in a xenograft (PMIDs 23369384, "
                                      "28833247, 30717820): a DIRECT agent in this tumour in a subset "
                                      "of lines, not evidence that it kills an arrested cell",
    "languages searched": "English, Japanese, Chinese, Korean",
}


def share_after(share: float, conversion: float) -> float:
    """Cells-lost share once `conversion` of the stopped cells are killed. Capped at 1 by mechanism."""
    return share + (1.0 - share) * min(max(conversion, 0.0), 1.0)


def conversion_needed_in_brain_tissue(share: float) -> float:
    """Share of the stopped cells that must be killed for brain tissue to reach zero.

    ABOVE 1.0 MEANS THIS AXIS CANNOT DO IT. Since the brain-row audit (commit 1161dd8) the row falls
    short even at a cells-lost share of 1.0, which is this axis's ceiling by mechanism."""
    need = ebe.crossover_share()
    return 0.0 if share >= need else (need - share) / (1.0 - share)


def what_it_closes_at_the_ceiling() -> dict:
    """Every place at a cells-lost share of 1.0, the most the second agent can deliver."""
    out = {}
    for p in ebe.by_place():
        top = p["rows"][0]                      # share 1.0
        low = p["rows"][-1]                     # share 0.58
        out[p["place"]] = {
            "without_it_at_the_low_share": "reaches zero" if low["zero"] else f"{low['short']:.0%} short",
            "with_it_at_its_ceiling": "reaches zero" if top["zero"] else f"{top['short']:.1%} short",
            "moved_by_this_axis": low["zero"] != top["zero"] or low["short"] != top["short"],
            "closed_by_this_axis": top["zero"] and not low["zero"],
        }
    gains = potency_gain_needed_where_the_ceiling_falls_short()
    for key, gain in gains.items():
        plain = next(v for k, v in ebe.PLAIN_SITE.items() if key.startswith(k))
        out[plain]["first_drug_potency_gain_still_needed"] = gain
    out["Bone marrow"] = {
        "without_it_at_the_low_share": "open", "with_it_at_its_ceiling": "open",
        "moved_by_this_axis": False, "closed_by_this_axis": False,
        "why": "the first drug is withheld there to protect the marrow, so there is no stopped cell "
               "to kill, and the second drug's own harm is to the blood count"}
    return out


def dose_intensity_the_budget_allows(n: int = 20_000, seed: int = 41) -> dict:
    """The largest fraction of the full continuous dose whose blood-count harm fits what the marrow
    axis has left, by this line's probit on log dose. Swept over the harm figure, the slope and the
    interaction factor; nothing is swept flat from zero."""
    rng = random.Random(seed)
    programme = {"mebendazole_dose": 0.5, "marizomib_dose": 1.0, "adjuncts": 1.0,
                 "delivery_gain": 4.95, "sessions": 6}
    used = opt.organ_loads(programme)[Organ.MARROW]
    draws = []
    for _ in range(n):
        p_ref = rng.uniform(*HARM_AT_FULL_CONTINUOUS_DOSE)
        beta = rng.uniform(*dr.BETA_RANGE)
        factor = rng.uniform(1.0, 1.5)
        room = 1.0 / factor - used
        if room <= 0:
            draws.append(0.0)
            continue
        p_max = 1.0 - (2.0 / 3.0) ** room
        z = dr._N.inv_cdf(p_max) - dr._N.inv_cdf(p_ref)
        draws.append(min(1.0, 2.0 ** (z / beta)))
    draws.sort()
    return {"marrow_load_already_used": round(used, 3),
            "intensity_allowed_5th_50th_95th": tuple(round(draws[int(n * q)], 3)
                                                     for q in (0.05, 0.50, 0.95)),
            "draws": draws}


def brain_tissue(n: int = 20_000, seed: int = 43) -> dict:
    """The row this axis was thought to decide, and no longer does.

    As first scored (commit 16de930) brain tissue reached zero once at least 71% of the first drug's
    effect was cell death, so converting stopped cells into dead ones closed it. The brain-row audit
    (commit 1161dd8) removed a delivery credit that did not hold, and the row now falls short at a
    share of 1.0. This axis raises the share to 1.0 at most, so IT CANNOT CLOSE BRAIN TISSUE AT ANY
    BRAIN EXPOSURE, and the second drug's brain exposure stops being the question. The sweep is kept
    so that the result is computed rather than asserted."""
    rng = random.Random(seed)
    allowed = dose_intensity_the_budget_allows(n, seed)["draws"]
    worst_need = conversion_needed_in_brain_tissue(SHARE_RANGE[0])
    out = {"conversion_needed_at_the_low_share": round(worst_need, 3),
           "share_range_needing_no_second_drug": round(
               (SHARE_RANGE[1] - ebe.crossover_share()) / (SHARE_RANGE[1] - SHARE_RANGE[0]), 3),
           "by_what_a_slipped_cell_is": {}}
    for label, q in (("a slipped cell is never vulnerable (kill only during the arrest)", 0.0),
                     ("half of slipped cells stay vulnerable", 0.5),
                     ("every slipped cell stays vulnerable (true senescence)", 1.0)):
        closes = 0
        for i in range(n):
            share = rng.uniform(*SHARE_RANGE)
            duty = rng.choice(allowed)                       # fraction of days it can be given
            reached = rng.uniform(0.0, 1.0)                  # of the in-dish effect, in brain tissue
            conv = rng.uniform(*CONVERSION_IN_A_DISH) * reached * (duty + (1.0 - duty) * q)
            closes += share_after(share, conv) >= ebe.crossover_share()
        central_duty = allowed[n // 2]
        out["by_what_a_slipped_cell_is"][label] = {
            "robustness_closes_in": round(closes / n, 3),
            "in_dish_effect_needed_in_brain_at_the_low_share": round(
                worst_need / (sum(CONVERSION_IN_A_DISH) / 2) / (central_duty + (1 - central_duty) * q), 3)}
    ceiling = ebe.brain("tissue", 1.0, 1.0)
    out["closes_at_this_axis_ceiling"] = bool(ceiling["zero"])
    out["at_the_ceiling_per_day"] = round(ceiling["margin"], 4)
    out["needed_per_day"] = round(ceiling["need"], 4)
    out["dominant_unknown"] = (
        "how much of the second drug's in-dish effect is achieved in brain tissue"
        if ceiling["zero"] else
        "not the second drug's brain exposure: the first drug's kill at the level that reaches "
        "brain tissue is below growth even when every stopped cell is counted as killed")
    return out


def potency_gain_needed_where_the_ceiling_falls_short() -> dict:
    """At a share of 1.0 four places are still short. How much MORE potent the first drug would have
    to be there, solved by bisection on its potency. The second drug is not credited with this: it
    kills stopped cells, it does not stop more."""
    from . import the_objective_cannot_see_depth as tocd

    need = ebe._need(ebe.LOGS_AFTER_THE_OPERATION)
    out = {}
    for key in ebe.SITES_SCORED:
        lo, hi = 1e-4, 1.0                       # fold on the IC50; below 1 is more potent
        if tocd._margin_with_mebendazole_at(key, lo, 1.0) < need:
            out[key] = "not reachable by potency at any level"
            continue
        for _ in range(60):
            mid = math.sqrt(lo * hi)
            if tocd._margin_with_mebendazole_at(key, mid, 1.0) >= need:
                lo = mid
            else:
                hi = mid
        out[key] = round(1.0 / lo, 2)
    return out


#: WHICH STATE EACH FIGURE WAS MEASURED IN, because a figure from cells that were never arrested does
#: not bound cells that were. And the two routes split on p53, which makes the sweep over "what a
#: slipped cell is" a NAMED stratum rather than an unknown.
STATE_OF_EACH_FIGURE = {
    "death rising from 14-95% to 89-100%": "RIGHT STATE: cells held in mitosis, the agent present",
    "canine bone-tumour and blood-cancer sensitivity to navitoclax alone": (
        "WRONG STATE: cycling cells never driven into arrest. Not used to reject or to credit."),
    "dasatinib in canine histiocytic lines": "WRONG STATE for this axis: a direct effect on cycling cells",
}
BY_P53 = {
    "kill during the arrest": "does NOT need p53: the dependency comes from MCL-1 running out while "
                              "the cell is held in mitosis",
    "kill after the cell has slipped out": "NEEDS p53: a slipped cell stops and turns senescent only "
                                           "through p53 and p21 (PMID 35885908); where p53 is lost it "
                                           "cycles on, so this route fails by mechanism",
    "so": "the 'never vulnerable after slipping' reading IS the p53-lost tumour, and the two higher "
          "readings apply only where p53 is intact. Giving the agent WITH the arrest works in both.",
}

FORWARD_CONSTRUCT = {
    "what": "a BCL-xL degrader that spares platelets, given with the mitotic arrest",
    "why_it_can_be_built": "exists and has been dosed in people: DT2216, 20 patients, one dose-limiting "
                           "event (a platelet fall that resolved in 48 hours), BCL-xL degraded in blood "
                           "cells at the recommended dose (PMID 41225624); it works by an enzyme "
                           "platelets barely have",
    "what_it_would_change": "removes the blood-count charge that limits how many days the inhibitor "
                            "can be given; does not change the ceiling",
    "not_shown": "anything in a dog; whether dog platelets also lack that enzyme; brain exposure",
}
