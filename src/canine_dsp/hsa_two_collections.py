"""Does the audit read the SAME object the solver reads?

From the lymph node line (2026-12-31), and it is the shape a record-versus-code walk misses: its
pinning guard passed clean while the solver consumed a kill rate three times the recorded one -- the
central rather than the low end of the same published model. The record and the verdict disagreed
about which number was in force and NO CHECK COMPARED THEM, because each read a different
collection. Re-solved at the recorded value, all four of its closures went negative.

This line has two collections too: hsa_horizon.draw() produces the PRIORS the ten-year simulation
consumes, and hsa_optimize carries its own module-level CENTRAL ESTIMATES that the solver consumes.
Four divergences between them were already named. The check below compares every solver constant
against the median of what draw() actually produces -- not against what a comment says the prior is,
which is the move that makes it a different check from the pointer test.

IT FOUND A FIFTH, AND IT IS LOAD-BEARING. It also verified a constant nobody had ever checked.
"""
from __future__ import annotations

import numpy as np

from canine_dsp import hsa_horizon as H
from canine_dsp import hsa_optimize as O


def _draw_medians(n: int = 200_000, seed: int = 41) -> dict:
    p = H.draw(n, seed)
    m0 = p["m0"]
    return {
        "vaccine": float(np.median(p["vaccine"])),
        "brake": float(np.median(p["brake"])),
        "mix": float(np.median(p["mix"])),
        "m0_whole_space": float(np.median(m0)),
        # the corner's defining condition: the activator's effect while dosing is below growth
        "m0_in_the_corner": float(np.median(m0[m0 < 1.0])),
        "corner_share": float((m0 < 1.0).mean()),
    }


KNOWN_DIVERGENCES = {
    "BRAKE_ARREST": "declared. hsa_optimize consumes the recorded range's midpoint 0.59 while "
                    "draw() multiplies the same range by U(0,1) to honour the same-disease "
                    "negative, so the simulation's median is about 0.29. Named in "
                    "hsa_stated_vs_consumed.THE_BRAKE_IS_CONSUMED_TWO_WAYS before this check.",
    "THE_INTERACTION_RULE": "FOUND BY THIS CHECK. See THE_FIFTH_DIVERGENCE.",
}


THE_FIFTH_DIVERGENCE = {
    "what_it_is": "hsa_optimize._worst_margin adds the three kills LINEARLY -- "
                  "`invisible = act_kill + epi_kill + rad_kill - growth` -- so the solver assumes "
                  "FULL ADDITIVITY with no interaction term at all. hsa_horizon.simulate consumes "
                  "`max(v, m) + mix * min(v, m)` with mix ~ U(0, 1), i.e. anywhere from "
                  "winner-takes-all to full addition. The solver sits at the GENEROUS END of an "
                  "interaction the simulation sweeps, and nothing in hsa_optimize said so.",
    "why_no_earlier_check_saw_it": "it is not a NUMBER that differs, it is an ARITHMETIC RULE, and "
                                   "every check this line has built compares values. A rule has no "
                                   "field to pin a citation to and no stated value to compare "
                                   "against a consumed one, so the pointer test, the "
                                   "stated-versus-consumed test and the monotone census all pass "
                                   "over it. That is the lymph node line's lesson in its general "
                                   "form: TWO COLLECTIONS CAN DIFFER IN HOW THEY COMBINE, NOT ONLY "
                                   "IN WHAT THEY HOLD.",
    "it_is_the_shape_my_own_census_said_to_look_for": "monotone and favourable. Full addition can "
                                                      "only raise the margin relative to any "
                                                      "partial rule, and it has no no-effect end "
                                                      "because it IS the generous end.",
    "is_it_load_bearing": "yes, and it fires a trigger this line wrote earlier. Re-solved with the "
                          "same constants and the same constraints, only the combination rule "
                          "changed: full addition +1.0493, mix at 0.5 +0.5950, winner-takes-all "
                          "+0.1407. Still positive, so no cell opens -- but the line's own recorded "
                          "trigger is that marrow protection becomes DECISIVE if a margin falls "
                          "below about 0.4, and winner-takes-all is 0.14. The trigger had been "
                          "sitting unfired at 0.93.",
    "and_the_record_already_knew_the_sweep_mattered": "hsa_optimize's own additivity sweep moves "
                                                      "the corner from 0.080 to 0.334 between the "
                                                      "ends, and this line's notes say its closure "
                                                      "DEPENDS on partial additivity, unlike the "
                                                      "histiocyte line's. So the sensitivity was "
                                                      "known and the SOLVER'S OWN POSITION INSIDE "
                                                      "IT was not stated. Same shape as the course "
                                                      "length: the sensitivity was on the record, "
                                                      "the bound was not.",
    "what_to_do": "state the solver's position explicitly and report the margin at both ends of the "
                  "rule rather than at the generous end alone. Not a silent unification: the two "
                  "modules answer different questions, and a chance-constrained optimum computed "
                  "under winner-takes-all is a different object from one computed under addition.",
}


THE_CONSTANT_NOBODY_HAD_CHECKED = {
    "which": "ACTIVATOR_IN_CORNER = 0.59, commented 'median m0 inside the corner, as a multiple of "
             "growth'. Consumed by the solver and by two other modules, and never verified against "
             "the distribution it claims to summarise.",
    "the_suspicion": "0.59 is also the corner's hazard-ratio boundary on this line, and a kill "
                     "multiple is not a hazard ratio -- one number carrying two meanings is exactly "
                     "the digits collision the pointer test was built for.",
    "the_check": "median m0 among the draws with m0 < 1, which is the corner's defining condition: "
                 "0.6091 over 200,000 draws, with 43.6% of the space in the corner.",
    "the_answer": "IT CHECKS OUT, within 3% of the stored 0.59. The suspicion was wrong and saying "
                  "so plainly is the point -- a constant that survives a check it had never faced "
                  "is worth recording as verified, because the next reader would otherwise form the "
                  "same suspicion.",
    "what_was_wrong_was_a_LABEL_of_mine": "hsa_distant_credit, written earlier the same night, "
                                          "described this constant as 'the macrophage activator's "
                                          "hazard ratio'. Corrected in place. The figure was right "
                                          "and my description of it was not.",
}


def divergences(n: int = 50_000) -> dict:
    """Every solver constant against the median of what the simulation actually draws."""
    med = _draw_medians(n=n)
    rows = {
        "VACCINE": (O.VACCINE, med["vaccine"], "the same range's midpoint; draw() agrees"),
        "BRAKE_ARREST": (O.BRAKE_ARREST, med["brake"], KNOWN_DIVERGENCES["BRAKE_ARREST"]),
        "ACTIVATOR_IN_CORNER": (O.ACTIVATOR_IN_CORNER, med["m0_in_the_corner"],
                                "verified against the corner's own draws for the first time"),
        "EPI_KILL_AT_FULL_DOSE": (O.EPI_KILL_AT_FULL_DOSE, 1.25,
                                  "median of U(0, 2.5); no draw() counterpart, the simulation "
                                  "carries no epigenetic agent"),
    }
    out = {}
    for name, (consumed, produced, note) in rows.items():
        ratio = consumed / produced if produced else float("inf")
        out[name] = {"solver_consumes": round(float(consumed), 4),
                     "simulation_produces": round(float(produced), 4),
                     "ratio": round(float(ratio), 3),
                     "agrees_within_5_percent": abs(ratio - 1.0) < 0.05,
                     "note": note}
    out["_the_interaction_rule"] = {
        "solver_consumes": "full addition of three kills",
        "simulation_produces": f"max + U(0,1)*min, median mix {med['mix']:.3f}",
        "agrees_within_5_percent": False,
        "note": "THE FIFTH DIVERGENCE, and it is a RULE rather than a value",
    }
    return out


def margin_under_each_interaction_rule() -> dict:
    """Re-solve with only the combination rule changed."""
    original = O._worst_margin

    def build(rule):
        def f(x):
            f_epi, d_epi, f_rad, d_rad, w_act, y_brake = x
            epi = O.EPI_KILL_AT_FULL_DOSE * f_epi * min(1.0, d_epi / O.REQUIRED_DAYS)
            rad = O.RAD_KILL_AT_FULL_DOSE * f_rad * min(1.0, d_rad / O.REQUIRED_DAYS)
            act = O.ACTIVATOR_IN_CORNER * min(1.0, (w_act * 7.0) / O.REQUIRED_DAYS)
            growth = 1.0 - O.BRAKE_ARREST * min(1.0, (y_brake * 365.0) / O.REQUIRED_DAYS)
            kills = [act, epi, rad]
            k = max(kills) + rule * (sum(kills) - max(kills))
            inv = k - growth
            return float(min(inv, inv + O.VACCINE))
        return f

    try:
        out = {}
        for label, rule in (("full_addition_as_consumed", 1.0), ("mix_0_5", 0.5),
                            ("winner_takes_all", 0.0)):
            O._worst_margin = build(rule)
            out[label] = round(float(O.solve()["worst_margin"]), 4)
    finally:
        O._worst_margin = original
    out["the_trigger"] = ("this line's recorded trigger is that marrow protection becomes decisive "
                          "below a margin of about 0.4; winner-takes-all is 0.14, so the rule "
                          "decides whether the trigger is fired")
    out["nothing_opens"] = True
    return out


def audit() -> dict:
    d = divergences()
    return {
        "constants_compared_against_the_simulation_s_own_draws": len(d) - 1,
        "agreeing": [k for k, v in d.items() if v["agrees_within_5_percent"]],
        "diverging": [k for k, v in d.items() if not v["agrees_within_5_percent"]],
        "new_this_pass": ["_the_interaction_rule"],
        "margins": margin_under_each_interaction_rule(),
        "a_constant_verified_for_the_first_time": "ACTIVATOR_IN_CORNER",
    }
