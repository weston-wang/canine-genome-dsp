"""Which question is the thing that chooses the programme answering? (2026-12-31)

Raised on the lymph node line: a solver that maximises the MARGIN (how hard the treatment beats
the tumour while given) cannot see an agent whose value is on the CLOCK. Checked here.

THIS LINE HAS TWO CHOOSERS AND THEY ANSWER DIFFERENT QUESTIONS.
  hsa_horizon.search   -- 240 schedules ranked by the share that reaches zero. A CLEARING
                          objective. The recommended schedule came from this one, so the defect is
                          ABSENT in the schedule. Two limits though: its activator course stopped
                          at 72 weeks, and it ranked on a share blended over dogs and inputs.
  hsa_optimize.solve   -- maximises the worst clone's margin. The defect is PRESENT, twice:
                          (a) offered a one-off, time-buying agent it gives it a dose of zero;
                          (b) every kill is credited as min(1, days/540), so any course past 540
                              days earns nothing -- the margin is identical at 78 and 120 weeks.
                          It sets the DOSES of the two forward agents, not the schedule.
"""
from __future__ import annotations

import itertools

import numpy as np
from scipy.optimize import minimize

from . import hsa_horizon as H
from . import hsa_optimize as O
from . import hsa_strata as S


def the_margin_solver_cannot_see_a_time_buying_agent() -> dict:
    """Offer it a one-off agent that costs marrow and adds nothing to a rate."""
    x0 = np.array([0.44, 540.0, 1.0, 252.0, 72.0, 2.0, 0.5])
    bounds = [(0.02, 1), (0, 730), (0, 1), (0, 365), (0, 72), (0, 3), (0, 1)]

    def loads(x):
        out = O._loads(x[:6])
        out["marrow"] = 1 - (1 - out["marrow"]) * (1 - 0.147 * x[6])
        return out
    # HALF-CORRECTED COMPARISON, FIXED 2027-01-01: this local solve constrained marrow at the
    # uncorrected 0.33 while margin_without_it below reads a bare O.solve(), which now returns the
    # refiled budget. One side of the comparison followed the correction and the other did not.
    def _budget(axis: str) -> float:
        return O.MARROW_ROOM_AFTER_REFILING if axis == "marrow" else O.BUDGET

    cons = [{"type": "ineq", "fun": (lambda x, a=a: _budget(a) - loads(x)[a])} for a in O.AXES]
    r = minimize(lambda x: -O._worst_margin(x[:6]), x0, method="SLSQP", bounds=bounds,
                 constraints=cons, options={"maxiter": 400, "ftol": 1e-10})
    if not r.success:
        raise RuntimeError("solve failed; refusing to report a dose from it")
    w = np.array([0.44, 540.0, 1.0, 252.0, 72.0, 2.0])
    by_weeks = {}
    for weeks in (78, 96, 120):
        w[4] = weeks
        by_weeks[weeks] = round(O._worst_margin(w), 4)
    return {"dose_given_to_the_time_buying_agent": round(float(r.x[6]), 4),
            "margin_with_it_offered": round(O._worst_margin(r.x[:6]), 4),
            "margin_without_it": O.solve()["worst_margin"],
            "margin_by_activator_weeks": by_weeks}


def reach_zero_inside_the_limits(n: int = 6000, seed: int = 41) -> list:
    """Clearing objective for the fixed patient at central inputs: the slowest tumour that
    still clears in every dog, schedule by schedule, toxicity gate applied first."""
    pc = S._central(S._patient(H.draw(n, seed), seed + 7))
    g = pc["g"]
    rows = []
    for weeks, brake in itertools.product((72, 84, 96, 104, 112), (1, 2)):
        stop = max(H.BLOCK_DAYS / 365 + brake, weeks * 7 / 365, 1.0)
        s = H.Schedule(brake, 0, weeks, 3, round(stop, 2))
        tox = H.cumulative_toxicity(s, n=4000)
        if not tox["passes"]:
            rows.append({"activator_weeks": weeks, "brake_years": brake,
                         "toxicity_passes": False, "fails_on": tox["worst"]})
            continue
        c = H.simulate(s, params={k: v.copy() for k, v in pc.items()}, seed=seed)["_cleared"]
        edge = float(g[~c].max())
        rows.append({"activator_weeks": weeks, "brake_years": brake, "toxicity_passes": True,
                     "every_dog_clears_above_growth": round(edge, 4),
                     "that_is_a_doubling_time_of_days": round(float(np.log(2) / edge), 1),
                     "dogs_cleared": round(float(c.mean()), 4)})
    return rows


WHAT_THE_CLEARING_OBJECTIVE_RECOMMENDS = {
    "schedule": "macrophage activator 104 weeks, brake tablets 2 years, checkpoint 3 months, "
                "vaccine to the end of the activator",
    "against_the_stored_recommendation": "72 weeks: every dog clears above a doubling time of "
                                         "about 12.7 days. 104 weeks: about 17.8 days.",
    "what_stops_it_going_further": "112 weeks fails the toxicity gate on inflammation; 3 years "
                                   "of brake fails it on the immune axis.",
    "not_wired_in_and_why": "hsa_horizon.RECOMMENDED is left at 72 weeks. 72 was an EVIDENCE cap "
                            "(dogs were dosed 8 weeks, people 36), so 104 is a longer "
                            "extrapolation of the agent the whole verdict rests on, and changing "
                            "it moves every stored figure. Reported as what the clearing "
                            "objective picks, with that flag.",
    "DECIDED_2026_12_31": "72 weeks STAYS the recorded programme; 104 weeks is carried beside it "
                          "as a documented alternative. When margin trades against confidence "
                          "the standing preference on this project is confidence, and 104 leans "
                          "harder on the weakest evidence on the line.",
    "the_gain_is_real_and_available": "if evidence for this drug at a longer duration improves, "
                                      "104 weeks moves the every-dog-clears boundary from about a "
                                      "13-day doubling time to about 18 inside the same toxicity "
                                      "gate. Do not rediscover it; it is here.",
    "starting_after_the_chemotherapy_block": "worse at every course length on this objective.",
}
