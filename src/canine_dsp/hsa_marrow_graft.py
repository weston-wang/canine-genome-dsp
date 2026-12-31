"""Marrow / stem-cell graft, scored instead of excluded (2026-12-31).

Wes, verbatim: "I didn't bar marrow, so long as it's obtainable".

WHAT THE RECORD HELD. hsa_agent_tiers excluded the class for two stated reasons, neither a
prohibition, and BOTH ARE NOW SUPERSEDED:
  (1) "log removal alone cannot close route 8 -- only a permanently present negative-growth floor
      can". That was the holding bar. Under "closed means zero inside the course" a one-off log
      removal is exactly the right shape.
  (2) "the binding toxicities are cardiac, hepatic and renal, not marrow". Marrow has since
      become the binding axis (room 0.330 -> 0.218 -> 0.183).
So it is scored here on depth, obtainability and computed mortality.

MECHANISM, stated before any number. A graft makes ONE marrow-lethal pulse survivable. It does
not raise tolerance to a drug given every day, so it does not free the chronic marrow budget the
closing agent is short of. What it buys is a single growth-independent removal of cells -- which
is the kind of kill the slow-tumour stratum lacks.
"""
from __future__ import annotations

import dataclasses

import numpy as np

from . import hsa_brain_prophylaxis as B
from . import hsa_horizon as H
from . import hsa_strata as S

# OBTAINABILITY, from the two client-owned canine series (one centre, autologous, cells collected
# from the dog's own blood, total body irradiation as the conditioning):
#   Willcox 2012, PMID 22882500, DOI 10.1111/j.1939-1676.2012.00980.x -- 24 dogs, 10 Gy.
#   Warry 2014,   PMID 24467413, DOI 10.1111/jvim.12302               -- 15 dogs.
HARVEST_OK = (23 + 15, 24 + 15)          # enough cells collected
ENGRAFTED = (21 + 13, 24 + 15)
DIED_OF_THE_PROCEDURE = (2 + 1 + 2, 24 + 15)   # in hospital, plus one delayed-engraftment death
OBTAINABLE = {
    "autologous": "YES, today, as a clinical service for client-owned dogs; no donor needed. "
                  "Harvest succeeded in 38 of 39.",
    "allogeneic": "the technique exists (DLA-identical marrow allografts, PMID 11215693) but a "
                  "matched donor is a littermate, one chance in four each, and no unrelated-donor "
                  "registry exists. Not obtainable for a typical patient; not scored further.",
    "the_catch_specific_to_this_tumour": "this tumour travels in the blood, and an autologous "
                                         "graft is collected from the blood. Tumour cells "
                                         "returned with the graft are a re-seeding route that "
                                         "lymphoma series cannot speak to. Charged as a named "
                                         "risk, direction against.",
    "body_size": "collection uses a cell separator; no minimum weight is stated in either "
                 "abstract, so none is assumed either way for a non-large dog.",
}


def conditioning_depth() -> dict:
    """Logs removed from THIS tumour by the conditioning dose, from its own clonogenic curve."""
    lq = B.linear_quadratic()
    def logs(nfx, d):
        return nfx * (lq["alpha_per_Gy"] * d + lq["beta_per_Gy2"] * d * d) / np.log(10)
    return {"10 Gy as two 5 Gy fractions": round(float(logs(2, 5.0)), 2),
            "10 Gy as one fraction (extrapolated to twice the measured dose)":
                round(float(logs(1, 10.0)), 2),
            "why_so_little": "the line is radioresistant: SF2 0.86 (PMID 27257868)",
            "reaches_the_brain": True}


def what_depth_each_stratum_needs(n: int = 8000, seed: int = 41) -> dict:
    """One-off growth-independent pulse of X logs at day 200: which strata does it close?"""
    pc = S._central(S._patient(H.draw(n, seed), seed + 7))
    g = pc["g"]
    out = {}
    for weeks in (72, 96):
        s = dataclasses.replace(H.RECOMMENDED, activator_weeks=weeks)
        lo, hi = S.BOUNDARIES[weeks]
        slow, band = g < lo, (g >= lo) & (g < hi)
        rows = {}
        for logs in (0.0, 0.8, 1.58, 3.0, 6.0):
            c = H.simulate(s, params={k: v.copy() for k, v in pc.items()}, seed=seed,
                           pulse=None if logs == 0 else (200, logs))["_cleared"]
            rows[logs] = {"slow": round(float(c[slow].mean()), 3),
                          "band": round(float(c[band].mean()), 3)}
        out[f"activator_{weeks}_weeks"] = rows
    return out


def mortality(n: int = 100_000, seed: int = 3) -> dict:
    k, m = DIED_OF_THE_PROCEDURE
    d = np.random.default_rng(seed).beta(k + 1, m - k + 1, n)
    return {"deaths": f"{k} of {m}", "posterior_mean": round(float(d.mean()), 3),
            "p95": round(float(np.quantile(d, 0.95)), 3),
            "direction": "those dogs had lymphoma in remission, not this tumour after two "
                         "operations; a floor for this patient"}


THE_VERDICT = {
    "obtainable": "yes (autologous)",
    "depth_delivered": "0.8 logs within the measured dose range, 1.6 extrapolated",
    "depth_needed": "about 3 logs to close the middle band, about 6 to close the slow stratum",
    "what_it_does": "moves the middle band from about 0.75 to 0.86-0.93 cleared and leaves the "
                    "slow stratum essentially where it was",
    "what_it_costs": "about 0.15 of dogs die of the procedure",
    "result": "FAILS ON COMPUTED DEPTH AGAINST COMPUTED MORTALITY, not on a prohibition. It adds "
              "roughly as many deaths as it adds clearances in the band, closes no stratum, and "
              "is pure harm in the fast stratum, which is already closed.",
    "what_would_change_it": "a conditioning agent with a steep dose-response IN THIS TUMOUR. The "
                            "graft is the enabling half and is obtainable; the missing half is a "
                            "cell kill worth 3 to 6 logs when given once at a marrow-lethal dose. "
                            "Radiation is not it here. No alkylator has a measured kill in this "
                            "tumour, and at ordinary dose the in-disease evidence shows no "
                            "increment, so a high-dose alkylator is carried as a class prior of "
                            "0 to 3 logs: enough for the band at its top, never for the slow "
                            "stratum.",
    "the_chronic_marrow_budget": "not freed. A graft rescues one pulse, not daily dosing.",
}
