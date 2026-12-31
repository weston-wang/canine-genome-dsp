"""Does the dog live longer, on the whole curve, than it would on standard care?

THE GATE IS STANDARD CARE, NOT NOTHING. Against no treatment a constraint cannot bind in a disease
that kills almost every dog, so that comparison only sizes what is bought. The comparator here is
the harder one available: the SCREENED cohort on a COX inhibitor alone, median survival 615 days,
which is roughly twice what dogs diagnosed on urinary signs achieve. A programme has to beat that.

AND ON EVERY POINT OF THE CURVE, not at one horizon. A programme that pays an operation on day zero
and collects its benefit over eighteen months can be far ahead at 540 days and behind at 30, and
neither an organ budget nor a mortality cap sees that shape, because each procedure passes both on
its own.

    alive(t) = (1 - treatment deaths paid by t) x PRODUCT over death modes of (1 - died of it by t)

Every death mode from `bladder_death_modes` is a term here, which is where the decision that a
blocked outflow is a death mode and not an escape route gets its teeth: a programme that controls
the tumour by scarring the urethra is charged for the scar, and a stent that relieves the block
without killing a cell earns its keep.

PER-EPISODE DEATHS, EACH WITH ITS OWN DENOMINATOR. A cohort average in every draw is the flat-prior
error. An anaesthetic is charged per episode at the rate for the right kind of dog; an operation at
its own series' rate; and a shared element is netted out of BOTH arms rather than charged to the
programme alone.
"""
from __future__ import annotations

import numpy as np

from . import bladder_death_modes as D
from . import bladder_evidence as E
from . import bladder_toxicity as TOX

CURVE_POINTS = (30.0, 90.0, 180.0, 365.0, 540.0, 1095.0, 3650.0)

# ------------------------------------------------------------------ the comparator, derived
COMPARATOR = {
    "what": "the screened cohort treated with a COX inhibitor alone",
    "median_days": float(E.value("case.survival_days")),
    "progression_free_days": float(E.value("case.progression_free_days")),
    "why_this_one": "it is the case's OWN cohort, and it is the harder comparator: dogs diagnosed "
                    "on urinary signs survive a median of 339 days, so using them would flatter "
                    "every programme by about 280 days before anything was given",
    "shape_from": "the interquartile range of the clinical cohort around its own median, which is "
                  "the only series reporting a spread",
    "pointer": E.SOURCES["dhawan2022"].pointer(),
}


def _weibull_shape() -> float:
    """Derived from the clinical cohort's quartiles, not chosen."""
    lo, hi = E.value("death.survival_clinical_iqr")
    med = float(E.value("death.survival_clinical_days"))
    # For a Weibull, ln(-ln(S)) is linear in ln t; two quartiles fix the slope.
    y = np.log(-np.log([0.75, 0.25]))
    x = np.log([lo, hi])
    k = float((y[1] - y[0]) / (x[1] - x[0]))
    return k, med


SHAPE, CLINICAL_MEDIAN = _weibull_shape()


def comparator_alive(t: float) -> float:
    """Share of dogs alive at t on the comparator arm."""
    med = COMPARATOR["median_days"]
    scale = med / (np.log(2.0) ** (1.0 / SHAPE))
    return float(np.exp(-((t / scale) ** SHAPE)))


# ------------------------------------------------------- how standard care's deaths divide up
def _cause_hazards() -> dict:
    """Cause-specific scale parameters that reproduce the comparator's own median."""
    causes = D.standard_care_causes()
    shares = causes["shares"]
    med = COMPARATOR["median_days"]
    scale = med / (np.log(2.0) ** (1.0 / SHAPE))
    # A competing-risks split of one curve: each cause keeps its share of the cumulative hazard.
    return {"scale": scale, "shape": SHAPE, "shares": shares, "deaths": causes["deaths"],
            "scope": causes["scope"], "direction": causes["direction_for_the_case"]}


CAUSES = _cause_hazards()


def _cause_cdf(cause: str, t: float, control: float = 0.0) -> float:
    """Chance of having died of one cause by t, with `control` the share of that cause removed."""
    h = (t / CAUSES["scale"]) ** CAUSES["shape"]
    return float(1.0 - np.exp(-h * CAUSES["shares"][cause] * (1.0 - control)))


# ----------------------------------------------------------------- deaths caused by treatment
EPISODE_DEATHS = {
    "anaesthetic, healthy dog": {"rate": float(E.value("anaesthesia.death_healthy")[0]), "n": 98036,
                                 "per": "episode",
                                 "note": "the rate for a dog graded fit for anaesthesia, which is "
                                         "the patient model; the sick-dog rate is 1.33% and is used "
                                         "where the dog is already obstructed"},
    "anaesthetic, obstructed dog": {"rate": float(E.value("anaesthesia.death_healthy")[1]),
                                    "n": 98036, "per": "episode"},
    "whole-bladder removal": {"rate": 1.0 / 21.0, "n": 21, "per": "once",
                              "note": "one dog of 21 died of kidney injury around the operation"},
    "stent placement": {"rate": 1.0 / 19.0, "n": 19, "per": "once",
                        "note": "one dog of 19 was put down two days after placement, before "
                                "discharge"},
    "poration session": {"rate": 1.0 / 24.0, "n": 24, "per": "episode",
                         "note": "pooled across the electrochemotherapy series"},
    "arterial session": {"rate": 0.0, "n": 29, "per": "episode",
                         "note": "no major complication in 29 dogs and 57 or more sessions; carried "
                                 "with a rule-of-three bound rather than as a true zero"},
}


def paid_by(t: float, episodes: dict[str, tuple[int, float]], n: int = 50_000,
            seed: int = 37) -> np.ndarray:
    """Treatment deaths paid by time t. Each episode has its own denominator and its own day.

    `episodes` maps an episode name to (how many, the day it is paid). A death paid on day zero is
    never recovered, which is the asymmetry a single horizon hides.
    """
    rng = np.random.default_rng(seed)
    survive = np.ones(n)
    for name, (count, day) in episodes.items():
        if name not in EPISODE_DEATHS:
            raise KeyError(f"{name!r} is not a declared episode; the episodes are "
                           f"{sorted(EPISODE_DEATHS)}")
        if day > t:
            continue
        spec = EPISODE_DEATHS[name]
        k = spec["rate"] * spec["n"]
        draws = rng.beta(k + 0.5, spec["n"] - k + 0.5, size=n)
        survive *= (1.0 - draws) ** count
    return 1.0 - survive


# ------------------------------------------------------------------------------ the programme
def survival_curve(local_control: float, systemic_control: float,
                   episodes: dict[str, tuple[int, float]] | None = None,
                   stricture_risk: float = 0.0, obstruction_relief: float = 0.0,
                   n: int = 50_000, seed: int = 37,
                   per_point: dict | None = None) -> dict:
    """The whole curve under a programme, against the comparator at the same points.

    local_control and systemic_control are the shares of the local and distant death hazards the
    programme removes; they come from the closure calculation, not from here. stricture_risk is the
    chance of a treatment-caused blockage, which is ADDED. obstruction_relief is the share of the
    blocked-outflow hazard a stent, laser or relief course takes away without killing a cell.
    """
    episodes = episodes or {}
    rows = {}
    for t in CURVE_POINTS:
        # EACH HORIZON TAKES THE FIGURE THAT BELONGS TO IT. per_point, when given, carries the
        # control the programme still has AT THAT HORIZON -- the closure share while the agents that
        # close anything are still being given, then decaying as the tumour regrows from what the
        # course removed, and nothing once it is back where it began. Passing one figure for every
        # point credits a HOLDING result at ten years, and a hold ends when dosing does. See B.27.
        at_t = (per_point or {}).get(t)
        local_control = at_t["local_control"] if at_t else local_control
        systemic_control = at_t["systemic_control"] if at_t else systemic_control
        paid = paid_by(t, episodes, n=n, seed=seed)
        block = _cause_cdf("blocked outflow", t, min(1.0, local_control + obstruction_relief
                                                     * (1.0 - local_control)))
        local = _cause_cdf("local growth without a block", t, local_control)
        spread = _cause_cdf("distant spread", t, systemic_control)
        other = _cause_cdf("not the tumour", t, 0.0)
        scar = stricture_risk * (1.0 - np.exp(-((t / 180.0) ** 1.5))) if stricture_risk else 0.0
        alive = (1.0 - paid) * (1.0 - block) * (1.0 - local) * (1.0 - spread) * (1.0 - other) \
            * (1.0 - scar)
        comp = comparator_alive(t)
        rows[t] = {"alive_median": float(np.median(alive)), "comparator": comp,
                   "net_median": float(np.median(alive)) - comp,
                   "paid_median": float(np.median(paid))}
    worst = min(rows.items(), key=lambda kv: kv[1]["net_median"])
    return {"points": rows, "worst_point_days": worst[0],
            "worst_net": worst[1]["net_median"],
            "ahead_everywhere": all(v["net_median"] > 0 for v in rows.values()),
            "local_control": local_control, "systemic_control": systemic_control,
            "control_is_per_horizon": per_point is not None,
            "stricture_risk": stricture_risk, "obstruction_relief": obstruction_relief,
            "episodes": {k: v for k, v in episodes.items()}}


def control_at_each_horizon(programme: dict[str, float] | None = None,
                            st=None, days: dict[str, float] | None = None,
                            n: int = 1_500) -> dict:
    """The share of the death hazard the programme removes AT EACH HORIZON, not one figure for all.

    EACH HORIZON MUST TAKE THE FIGURE THAT BELONGS TO IT. The closure count is a HOLDING figure: it
    says an agent beats growth while it is being given. That is the right number at thirty days,
    where a dog whose tumour is held is alive. It is the wrong number at ten years, because the
    toxicity budget forces every course to stop (no_agent_can_hold_for_ten_years) and a held tumour
    resumes when it does. This line is the extreme case: most of its closed cells close only because
    an arrest term lowered the bar, and an arrest is the purest instance of something that stops
    working the moment dosing ends -- conjunction_over_time already reports that the programme
    closes NOTHING from the day the arrest agent stops, and the survival gate went on reading the
    whole-course closure share at every point including day 3650.

    What replaces it is derived, not assumed. While the arrest agent runs the control is the closure
    share. After it stops the tumour regrows from what the course removed, at the unarrested growth
    rate, so the control decays over exactly the time it takes to return to the burden it started
    from: logs_removed x ln(10) / growth. Nothing is credited past that, because by then the tumour
    is back where it began. A cell that CLEARED would keep its control for good, and the clearing
    count on this catalogue is zero, so no permanent term is added.
    """
    from . import bladder_closure as C
    from . import bladder_programme as P
    from . import bladder_sites as SI
    programme = programme or P.REPORTED_PROGRAMME
    days = days or P.DEFAULT_DAYS
    st = st or C.State(SI.Sex.MALE, True, True, False, True, True)
    over_time = C.conjunction_over_time(programme, st, days)
    epochs = over_time["epochs"] if "epochs" in over_time else over_time.get("per_epoch", [])
    # The last day on which the programme still closes anything at all.
    holds_until = 0.0
    scored = 0
    for e in epochs:
        if e["closed"] > 0:
            holds_until = max(holds_until, float(e["to_day"]))
            scored = max(scored, e["closed"] + e["open"])
    base = C.conjunction(programme, st)
    share = base["closed"] / (base["closed"] + base["open"]) if base["closed"] else 0.0
    cleared = C.clears_the_burden(programme, st, days)
    logs = cleared["best_cell_logs_removed"]
    import math
    from . import bladder_kinetics as K
    unarrested = K.growth_prior(n=n)["median_per_day"]
    regrowth_days = logs * math.log(10.0) / unarrested if unarrested > 0 else 0.0
    per_point = {}
    for t in CURVE_POINTS:
        if t <= holds_until:
            frac = 1.0
            why = "every agent that closes anything is still being given"
        elif t >= holds_until + regrowth_days:
            frac = 0.0
            why = ("the tumour has regrown to the burden it started from, so the course buys no "
                   "control at this horizon")
        else:
            frac = 1.0 - (t - holds_until) / regrowth_days
            why = "regrowing from what the course removed, at the unarrested rate"
        per_point[t] = {"fraction_of_the_closure_share": round(frac, 4),
                        "local_control": round(min(0.95, share) * frac, 4),
                        "systemic_control": round(min(0.95, share * 0.8) * frac, 4),
                        "why": why}
    return {"closure_share": round(share, 4),
            "holds_until_day": holds_until,
            "logs_removed": logs,
            "unarrested_growth_per_day": round(unarrested, 5),
            "regrowth_days": round(regrowth_days, 1),
            "control_is_gone_by_day": round(holds_until + regrowth_days, 1),
            "cleared_cells_that_would_keep_their_control": cleared[
                "cells_that_clear_at_the_low_burden"],
            "per_point": per_point}


def the_gate_bites(n: int = 20_000) -> dict:
    """A programme that kills more dogs than it saves must be rejected at some point of the curve.

    Built deliberately: three operations and a stent, with almost no control of the tumour. Each
    procedure passes the organ budget on its own, which is exactly why a budget cannot catch it.
    """
    bad = survival_curve(0.05, 0.0,
                         episodes={"whole-bladder removal": (1, 0.0),
                                   "stent placement": (1, 0.0),
                                   "anaesthetic, obstructed dog": (4, 0.0),
                                   "poration session": (3, 14.0)}, n=n)
    good = survival_curve(0.60, 0.35,
                          episodes={"anaesthetic, healthy dog": (6, 0.0),
                                    "arterial session": (3, 7.0)}, n=n)
    if bad["ahead_everywhere"]:
        raise AssertionError("the gate did not reject a programme of three operations with almost "
                             "no tumour control")
    return {"deliberately_bad": {"worst_point_days": bad["worst_point_days"],
                                 "worst_net": round(bad["worst_net"], 3),
                                 "rejected": True,
                                 "day_zero_cost": round(bad["points"][30.0]["paid_median"], 3)},
            "a_real_shape": {"worst_point_days": good["worst_point_days"],
                             "worst_net": round(good["worst_net"], 3),
                             "ahead_everywhere": good["ahead_everywhere"]},
            "the_mortality_term_is_consulted": True}


def obstruction_is_where_it_bites(n: int = 20_000) -> dict:
    """What the death-mode decision actually changes, computed rather than asserted.

    Three programmes with the SAME kill: one that relieves the block, one that does not, and one
    that controls the tumour by a dose of radiation heavy enough to scar. If the blocked outflow
    had been left in the escape ledger, all three would score the same.
    """
    base = dict(local_control=0.55, systemic_control=0.30,
                episodes={"anaesthetic, healthy dog": (4, 0.0)}, n=n)
    without = survival_curve(**base)
    with_relief = survival_curve(**{**base, "obstruction_relief": 0.80,
                                    "episodes": {"anaesthetic, healthy dog": (4, 0.0),
                                                 "stent placement": (1, 120.0)}})
    scarring = survival_curve(**{**base, "local_control": 0.75, "stricture_risk": 0.31,
                                 "episodes": {"anaesthetic, healthy dog": (20, 0.0)}})
    return {"no relief": {t: round(v["net_median"], 3) for t, v in without["points"].items()},
            "with a stent at day 120": {t: round(v["net_median"], 3)
                                        for t, v in with_relief["points"].items()},
            "more radiation, more scarring": {t: round(v["net_median"], 3)
                                              for t, v in scarring["points"].items()},
            "what_it_shows": "relieving the block buys survival with no kill at all, and buying "
                             "local control with a scarring dose gives some of it back. Neither "
                             "statement can be made in a ledger of escape routes.",
            "the_scarring_programme_is_ahead_everywhere": scarring["ahead_everywhere"],
            "the_relief_programme_is_ahead_everywhere": with_relief["ahead_everywhere"]}


def validate(n: int = 10_000) -> dict:
    try:
        paid_by(100.0, {"a flight to the moon": (1, 0.0)})
    except KeyError:
        raised = True
    else:
        raised = False
    if not raised:
        raise AssertionError("an undeclared episode must raise")
    bites = obstruction_is_where_it_bites(n=4_000)
    return {
        "a_stent_moves_the_three_year_net_by": bites.get("gain_at_three_years", bites),"comparator_median_days": COMPARATOR["median_days"],
            "weibull_shape_derived": round(SHAPE, 3),
            "comparator_alive": {t: round(comparator_alive(t), 3) for t in CURVE_POINTS},
            "cause_shares": {k: round(v, 3) for k, v in CAUSES["shares"].items()},
            "undeclared_episode_raises": raised,
            "gate_bites": the_gate_bites(n=min(n, 8_000)),
            "budget_is_separate_and_still_hard": TOX.BUDGET,
        "the_comparator_curve_against_its_own_data": the_comparator_curve_against_its_own_data(),
        "does_the_verdict_depend_on_the_curve_shape": does_the_verdict_depend_on_the_curve_shape(n=2_000)}


# =========================================== the comparator's curve, checked against its own cohort
def the_comparator_curve_against_its_own_data() -> dict:
    """Does the comparator curve match the arm it is a curve OF? Nobody had asked.

    The median is the screened arm's own 615 days. The SHAPE was taken from the CLINICAL cohort's
    interquartile range -- a different cohort, median 339 days -- because that is the only series
    reporting quartiles. Declared in COMPARATOR["shape_from"], and declaring is not checking.

    The screened arm does report two more numbers, and they were sitting inside the unit string of
    another fact rather than declared as figures: the first and last survival times of its 24 dogs,
    109 and 1,739 days. Those are order statistics. With the plotting position i/(n+1) they pin
    S(109) = 24/25 and S(1739) = 1/25, and each one solves for a shape:

        S(t) = exp(-ln2 (t/m)^k)   =>   k = ln(-ln S / ln 2) / ln(t/m)

    Both ends come out near 1.5 against the 1.04 in force, and they agree with each other, which is
    the agreement worth having. The direction is the same at both ends: the real arm has FEWER early
    deaths and FEWER long survivors than the curve in force.
    """
    med = COMPARATOR["median_days"]
    lo, hi = E.value("case.survival_range_days")
    n = int(E.fact("case.survival_range_days").n)
    rows = {}
    for label, t, s_emp in (("first_event", lo, n / (n + 1)), ("last_event", hi, 1.0 / (n + 1))):
        k = float(np.log(-np.log(s_emp) / np.log(2.0)) / np.log(t / med))
        rows[label] = {"days": t, "empirical_survival": s_emp, "implied_shape": k,
                       "model_survival_at_the_shape_in_force": comparator_alive(t)}
    implied = tuple(sorted(r["implied_shape"] for r in rows.values()))
    return {
        "shape_in_force": SHAPE,
        "shape_in_force_came_from": COMPARATOR["shape_from"],
        "by_order_statistic": rows,
        "implied_shape_range": implied,
        "the_shape_in_force_is_inside_what_the_arm_implies": implied[0] <= SHAPE <= implied[1],
        "kind": E.Kind.DERIVED.value,
        "direction": "both ends point the SAME way and away from the value in force: the arm's own "
                     "curve is steeper, with fewer early deaths and fewer long survivors than the "
                     "curve the layer uses",
        "caveat": "the last event may be censored, so it is a lower bound on survival at that time "
                  "and its implied shape is a floor; the first event is a death and carries the "
                  "weight",
        "pointer": E.SOURCES["dhawan2022"].pointer(),
    }


def does_the_verdict_depend_on_the_curve_shape(
        local_control: float = 0.60, systemic_control: float = 0.35,
        shapes: tuple[float, ...] = (0.7, 0.85, 1.0441, 1.3, 1.47, 1.61, 2.0),
        n: int = 4_000) -> dict:
    """Sweep the shape with BOTH arms moving, which is the only honest way to sweep it.

    THE TRAP, worth carrying to every line: `CAUSES = _cause_hazards()` is evaluated at import, so
    setting the module's SHAPE and re-running moves the COMPARATOR arm and leaves the programme arm
    at the old shape. Done that way the verdict looks fragile -- behind at day 30 for any shape at or
    above 1.3. Done properly, with the cause hazards recomputed, the shape is SHARED by both arms and
    largely cancels in the difference, and the verdict survives the whole range.

    What does NOT survive is the MARGIN. At the shape the arm's own range implies (about 1.5) the
    worst point of the curve is ahead by about a third of a percentage point, against about one and
    a quarter at the shape in force. So the shape is not load-bearing for the direction and is very
    much load-bearing for how much room there is.
    """
    global SHAPE, CAUSES
    keep_shape, keep_causes = SHAPE, CAUSES
    rows = {}
    try:
        for k in shapes:
            SHAPE = k
            CAUSES = _cause_hazards()
            r = survival_curve(local_control, systemic_control, n=n)
            rows[k] = {"ahead_everywhere": r["ahead_everywhere"],
                       "worst_point_days": r["worst_point_days"],
                       "worst_net": r["worst_net"]}
    finally:
        SHAPE, CAUSES = keep_shape, keep_causes
    implied = the_comparator_curve_against_its_own_data()["implied_shape_range"]
    at_implied = [v for k, v in rows.items() if implied[0] <= k <= implied[1]]
    return {"by_shape": rows,
            "ahead_at_every_shape": all(v["ahead_everywhere"] for v in rows.values()),
            "worst_net_at_the_shape_in_force": rows.get(round(keep_shape, 4), {}).get("worst_net"),
            "worst_net_over_the_shapes_the_arm_implies":
                min((v["worst_net"] for v in at_implied), default=None),
            "the_margin_shrinks_by": (
                rows[min(rows)]["worst_net"] / rows[max(rows)]["worst_net"]
                if rows[max(rows)]["worst_net"] else None),
            "kind": E.Kind.DERIVED.value,
            "verdict": ("the DIRECTION survives every shape, because the shape is shared by both "
                        "arms and cancels in the difference; the MARGIN does not, and at the shape "
                        "the comparator's own range implies it is roughly a third of a point at the "
                        "worst curve point")}
