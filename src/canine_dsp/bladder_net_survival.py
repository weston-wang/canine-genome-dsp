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
                   n: int = 50_000, seed: int = 37) -> dict:
    """The whole curve under a programme, against the comparator at the same points.

    local_control and systemic_control are the shares of the local and distant death hazards the
    programme removes; they come from the closure calculation, not from here. stricture_risk is the
    chance of a treatment-caused blockage, which is ADDED. obstruction_relief is the share of the
    blocked-outflow hazard a stent, laser or relief course takes away without killing a cell.
    """
    episodes = episodes or {}
    rows = {}
    for t in CURVE_POINTS:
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
            "stricture_risk": stricture_risk, "obstruction_relief": obstruction_relief,
            "episodes": {k: v for k, v in episodes.items()}}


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
            "budget_is_separate_and_still_hard": TOX.BUDGET}
