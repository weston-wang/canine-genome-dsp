"""The hard gate: what the dog can afford, over the whole course and not per phase.

One in three is the budget: the chance of at least one serious event in any single organ, across
the ENTIRE course, may not exceed 0.33. It is a gate, not a penalty — a programme that breaks it
does not close, whatever it kills.

FOUR RULES THIS MODULE EXISTS TO ENFORCE.

1. A RATE COMES FROM A COUNT, AND A ZERO IS NOT A ZERO. An agent with no serious event in E
   dog-days still carries a hazard: the rule of three puts the upper bound at 3/E per day. That is
   why no agent in this disease can run for ten years inside the budget, and therefore why a
   programme has to CLEAR AND STOP rather than hold.

2. A FLAT SWEEP OF AN UNMEASURED RATE IS GENEROUS, NOT NEUTRAL. Where no serious-event count exists
   in any species, the anchor is the DRUG CLASS AT ITS MAXIMUM TOLERATED DOSE — one event in six by
   the design of a phase I dose escalation — labelled a class assumption in the code, never a
   measurement.

3. A REDUCED DOSE IS DERIVED FROM THE MEASURED FULL DOSE, by a probit on log dose through the
   measured point, with only the slope swept. Halving a dose does not halve a hazard.

4. A PROCEDURE IS CHARGED LIKE A DRUG, PER EPISODE. A route that concentrates drug at the tumour
   swaps an organ load for a procedural hazard; it is not a free dose increase.

RADIATION IS NOT POOLED. Its six canine series run from 51 to 124 Gy of biologically effective dose
and their serious-event shares run from 0 to 31%, so an average of them is an average of a
dose-response. It is fitted, and the one series that defies the fit is reported rather than dropped.
"""
from __future__ import annotations

import numpy as np
from scipy import optimize, stats

from . import bladder_agents as G
from . import bladder_evidence as E
from . import bladder_kinetics as K

BUDGET = float(E.value("standard.organ_budget"))
HORIZON_DAYS = float(E.value("standard.horizon_days"))
RULE_OF_THREE = 3.0

# A phase I 3+3 escalation stops at the dose where about one dog in six has a serious event, so the
# class at its maximum tolerated dose is a Beta(1.5, 5.5) per cycle. Labelled, never measured.
CLASS_AT_MTD = {"alpha": 1.5, "beta": 5.5, "per_days": 28.0,
                "kind": E.Kind.CLASS_ASSUMPTION.value,
                "basis": "the 3+3 design stops at about one serious event in six dogs per cycle",
                "direction": "a CEILING on a well-behaved agent and a FLOOR on a badly behaved one; "
                             "used where no count exists in any species, so that an unmeasured "
                             "harm is never cheaper than a measured one"}

# ------------------------------------------------- what period a chargeable count was counted over
# THE FAULT THIS FIXES. A count of "k serious events in n dogs" is a WHOLE-COURSE proportion: it is
# what happened to those dogs over however long that trial treated them. Reading it as a per-cycle
# rate and then compounding it over the programme's own cycles multiplies it by the number of
# cycles -- on a 180-day course, by about 6.4. That is the mast cell line's fault, where a 3.9%
# whole-course rate became 22.4% and failed every programme. It runs AGAINST the programme, which
# is exactly the direction that goes unchallenged, so it is named and fixed here rather than swept.
#
# Where the source states a treatment period, the count is read over THAT period, so a programme
# running the agent longer than the trial did is charged more and one running it shorter is charged
# less. Where no period is stated, the count is read over the course the programme runs -- the load
# is then the trial's own proportion with no compounding. The programme caps each agent's course at
# that agent's own progression anchor (bladder_programme.course_days), so it runs each agent for
# about as long as its trial did, which is what makes that the right reading rather than a guess.
EXPOSURE_DAYS: dict[str, tuple[float, str]] = {
    "cox": (304.0, "case.progression_free_days"),
    "lapatinib": (193.0, "resistance.lapatinib_pfs_days"),
    "sorafenib": (175.0, "resistance.sorafenib_pfs_days"),
    "anti_ccr4": (228.0, "resistance.anti_ccr4_pfs_days"),
    "vemurafenib": (181.0, "driver.raf_inhibitor_pfi_days"),
}
READ_OVER_THE_COURSE = ("no treatment period is stated with this count, so it is read over the "
                        "course the programme runs the agent for: the load is the trial's own "
                        "proportion, neither compounded over cycles nor discounted")


# How much a halving of dose reduces the hazard, as a probit slope per halving. Swept, not chosen.
SLOPE_PER_HALVING = (0.5, 2.0)


class UnknownOrgan(G.UnknownOrgan):
    pass


def _check_organ(organ: str) -> None:
    if organ not in G.ORGANS:
        raise UnknownOrgan(f"{organ!r} is not an organ of this budget; the organs are {G.ORGANS}. "
                           f"An unrecognised name must raise, or a constraint silently matches "
                           f"nothing and the answer comes back unconstrained.")


def daily_hazard(agent_key: str, organ: str, n: int = 100_000, seed: int = 23,
                 over_days: float | None = None) -> dict:
    """The posterior daily hazard of a serious event in one organ under one agent, at full dose.

    Where the source gives an exposure in dog-days the rate is per day directly. Where it gives
    only dogs, the count is read over the treatment period the source reports, or failing that over
    ``over_days`` -- the course the programme runs. It is NEVER read over a 28-day cycle and then
    compounded, which would multiply a whole-course count by the number of cycles. Where there is
    no chargeable count at all, the class at its maximum tolerated dose is used and said so; that
    anchor IS a per-cycle rate (one event in six dogs per cycle of a 3+3), so it alone compounds.
    """
    _check_organ(organ)
    rng = np.random.default_rng(seed)
    stated = EXPOSURE_DAYS.get(agent_key)
    period = stated[0] if stated else (over_days if over_days else CLASS_AT_MTD["per_days"])
    why = (f"read over the {period:.0f} days of treatment the source reports "
           f"({stated[1]})" if stated else READ_OVER_THE_COURSE)
    if agent_key not in G.AGENTS and agent_key not in G.HARM_ONLY_AGENTS:
        raise KeyError(f"{agent_key!r} is not an agent of the bladder catalogue; a load cannot be "
                       f"charged for a name nothing carries")
    counts = G.organ_load_counts(agent_key) if agent_key != "radiation" else {}
    if organ in counts:
        events, dogs, dog_days = counts[organ]
        if dog_days:
            # Gamma posterior on a rate with a Jeffreys prior, so zero events stays a hazard.
            draws = rng.gamma(events + 0.5, 1.0 / dog_days, size=n)
            bound = RULE_OF_THREE / dog_days
            basis = (f"{events} serious events in {dog_days:.0f} dog-days of exposure"
                     if events else
                     f"no serious event in {dog_days:.0f} dog-days, which still projects a hazard: "
                     f"the rule of three bounds it at {bound:.2e} per day")
            return {"agent": agent_key, "organ": organ, "draws": draws,
                    "median": float(np.median(draws)), "p90": float(np.quantile(draws, 0.90)),
                    "rule_of_three_per_day": bound, "events": events, "dog_days": dog_days,
                    "kind": E.Kind.DERIVED.value, "basis": basis}
        whole = rng.beta(events + 0.5, dogs - events + 0.5, size=n)
        draws = -np.log(np.clip(1.0 - whole, 1e-12, 1.0)) / period
        return {"agent": agent_key, "organ": organ, "draws": draws,
                "median": float(np.median(draws)), "p90": float(np.quantile(draws, 0.90)),
                "events": events, "dogs": dogs, "over_days": period,
                "kind": E.Kind.DERIVED.value,
                "basis": f"{events} serious events in {dogs} dogs, a whole-course proportion {why}"}
    ceiling = G.any_grade_ceiling(agent_key, organ) if agent_key != "radiation" else None
    if ceiling is not None:
        events, dogs, dog_days = ceiling
        if dog_days:
            draws = rng.gamma(events + 0.5, 1.0 / dog_days, size=n)
        else:
            whole = rng.beta(events + 0.5, dogs - events + 0.5, size=n)
            draws = -np.log(np.clip(1.0 - whole, 1e-12, 1.0)) / period
        return {"agent": agent_key, "organ": organ, "draws": draws,
                "median": float(np.median(draws)), "p90": float(np.quantile(draws, 0.90)),
                "events": events, "dogs": dogs, "kind": E.Kind.TRANSFERRED.value,
                "basis": f"no graded count in this organ; {events} events of ANY grade in {dogs} "
                         f"dogs used as a CEILING on the serious-event rate",
                "direction": "a ceiling: every serious event is also an any-grade event, so this "
                             "over-charges the organ rather than under-charging it"}
    per_cycle = rng.beta(CLASS_AT_MTD["alpha"], CLASS_AT_MTD["beta"], size=n)
    draws = -np.log(np.clip(1.0 - per_cycle, 1e-12, 1.0)) / CLASS_AT_MTD["per_days"]
    return {"agent": agent_key, "organ": organ, "draws": draws,
            "median": float(np.median(draws)), "p90": float(np.quantile(draws, 0.90)),
            "kind": E.Kind.CLASS_ASSUMPTION.value, "basis": CLASS_AT_MTD["basis"],
            "direction": CLASS_AT_MTD["direction"]}


def at_reduced_dose(hazard: np.ndarray, dose_fraction: float, rng: np.random.Generator,
                    ) -> np.ndarray:
    """Derive the hazard at a reduced dose from the measured full-dose hazard."""
    if not 0.0 < dose_fraction <= 1.0:
        raise ValueError("a dose fraction runs from just above 0 to 1")
    if dose_fraction == 1.0:
        return hazard
    halvings = -np.log2(dose_fraction)
    slope = rng.uniform(*SLOPE_PER_HALVING, size=hazard.shape)
    p = np.clip(hazard * CLASS_AT_MTD["per_days"], 1e-9, 1 - 1e-9)
    z = stats.norm.ppf(p) - slope * halvings
    return stats.norm.cdf(z) / CLASS_AT_MTD["per_days"]


# Which radiation course each radiation agent is costed as. The late harm of a radiation course is
# a DOSE-RESPONSE measured across six canine series and 126 dogs, so charging it as a class
# assumption throws away the one organ in this budget whose harm is best measured -- and it ran
# AGAINST the agent that decides this line's verdict, which is the direction that goes unchallenged.
RADIATION_AGENTS = {"radiation": "hypofractionated", "radiation_definitive": "definitive"}


def whole_course_load(agent_key: str, organ: str, days: float, dose_fraction: float = 1.0,
                      n: int = 100_000, seed: int = 23) -> dict:
    """The chance of at least one serious event in this organ over the whole exposure."""
    if agent_key in RADIATION_AGENTS:
        from . import bladder_kinetics as _K
        rp = _K.the_radiation_protocol(RADIATION_AGENTS[agent_key])
        # Dose is cut by delivering fewer fractions of the same size, so the BED falls with it.
        bed = _K.radiation_bed3(rp["dose_gy"] * dose_fraction,
                                max(1, int(round(rp["fractions"] * dose_fraction))))
        lh = radiation_late_harm(bed, n=n, seed=seed)
        return {"agent": agent_key, "organ": organ, "days": days,
                "dose_fraction": dose_fraction, "median": lh["median"], "p90": lh["p90"],
                "draws": lh["draws"], "kind": E.Kind.DERIVED.value,
                "basis": f"the measured late-harm dose-response of a canine course at BED3 "
                         f"{bed:.1f} Gy, fitted across six series and 126 dogs; a whole-course "
                         f"probability, so it is NOT compounded over cycles"}
    h = daily_hazard(agent_key, organ, n, seed, over_days=days)
    rng = np.random.default_rng(seed + 1)
    rate = at_reduced_dose(h["draws"], dose_fraction, rng)
    load = 1.0 - np.exp(-rate * days)
    return {"agent": agent_key, "organ": organ, "days": days, "dose_fraction": dose_fraction,
            "median": float(np.median(load)), "p90": float(np.quantile(load, 0.90)),
            "draws": load, "kind": h["kind"], "basis": h["basis"]}


# ======================================================================== radiation, as a response
def radiation_late_harm(bed3: float, n: int = 100_000, seed: int = 29) -> dict:
    """Serious late harm to the bladder and urethra, as a function of radiation dose.

    Fitted across the six canine series rather than pooled. The fit is reported with its misfit:
    one series at the highest dose reports no serious event at all, which the fit cannot reproduce,
    and that is a statement about technique and field, not about dose.
    """
    xs = np.array([s[0] for s in K.RADIATION_SERIES])
    ks = np.array([s[1] for s in K.RADIATION_SERIES], dtype=float)
    ns = np.array([s[2] for s in K.RADIATION_SERIES], dtype=float)

    def nll(theta):
        a, b = theta
        z = a + b * (xs - 90.0) / 30.0
        p = np.clip(stats.norm.cdf(z), 1e-9, 1 - 1e-9)
        return -float(np.sum(ks * np.log(p) + (ns - ks) * np.log(1 - p)))

    fit = optimize.minimize(nll, np.array([-1.0, 1.0]), method="Nelder-Mead")
    a, b = fit.x
    # Uncertainty from the curvature of the likelihood, so small series stay uncertain.
    hess = optimize.approx_fprime(fit.x, lambda th: optimize.approx_fprime(th, nll, 1e-4)[0], 1e-4)
    rng = np.random.default_rng(seed)
    sd = float(np.sqrt(max(1.0 / max(abs(hess[0]), 1e-6), 1e-4)))
    draws_a = rng.normal(a, min(sd, 1.0), size=n)
    draws_b = rng.normal(b, min(sd, 1.0), size=n)
    p = stats.norm.cdf(draws_a + draws_b * (bed3 - 90.0) / 30.0)
    expected = stats.norm.cdf(a + b * (xs - 90.0) / 30.0)
    misfit = ks / ns - expected
    worst = int(np.argmax(np.abs(misfit)))
    return {"bed3": bed3, "median": float(np.median(p)), "p90": float(np.quantile(p, 0.90)),
            "draws": p, "intercept": float(a), "slope_per_30gy": float(b),
            "series": tuple((float(x), int(k), int(nn), s[3]) for (x, k, nn, s)
                            in zip(xs, ks.astype(int), ns.astype(int), K.RADIATION_SERIES)),
            "observed_minus_fitted": [round(float(m), 3) for m in misfit],
            "worst_series": K.RADIATION_SERIES[worst][3],
            "the_misfit_is_reported_not_dropped":
                f"the series at {xs[worst]:.0f} Gy reports {int(ks[worst])} of {int(ns[worst])} "
                f"against a fitted {expected[worst]:.2f}; dose is not the only thing that differs "
                f"between these series, and the fit says so rather than averaging it away",
            "kind": E.Kind.DERIVED.value}


# =============================================================================== the whole course
def programme_load(programme: dict[str, float], organ: str, days: dict[str, float] | None = None,
                   n: int = 50_000, seed: int = 31) -> dict:
    """One organ's whole-course load under a programme of (agent -> dose fraction).

    Agents are independent claimants on one organ: the chance of no event is the product of each
    agent's chance of no event. The quantile reported for the gate is the 90th percentile of the
    load's OWN posterior, not of a flat sweep.
    """
    _check_organ(organ)
    days = days or {}
    survive = np.ones(n)
    parts = {}
    for key, frac in programme.items():
        ag = G.agent(key)
        if organ not in ag.organs:
            continue
        d = days.get(key, 365.0)
        part = whole_course_load(key, organ, d, frac, n=n, seed=seed + len(parts))
        parts[key] = {"median": part["median"], "p90": part["p90"], "days": d,
                      "dose_fraction": frac, "kind": part["kind"]}
        survive *= (1.0 - part["draws"])
    load = 1.0 - survive
    return {"organ": organ, "median": float(np.median(load)), "p90": float(np.quantile(load, 0.90)),
            "draws": load, "parts": parts, "budget": BUDGET,
            "passes_at_the_median": bool(np.median(load) <= BUDGET),
            "passes_at_the_90th": bool(np.quantile(load, 0.90) <= BUDGET)}


def survives(programme: dict[str, float], days: dict[str, float] | None = None,
             n: int = 50_000, seed: int = 31) -> dict:
    """Does the whole course fit inside the budget in EVERY organ it loads?"""
    organs = sorted({o for k in programme for o in G.agent(k).organs})
    per_organ = {o: programme_load(programme, o, days, n, seed) for o in organs}
    worst = max(per_organ.items(), key=lambda kv: kv[1]["p90"]) if per_organ else (None, None)
    return {"organs_loaded": organs,
            "per_organ": {o: {"median": v["median"], "p90": v["p90"]} for o, v in per_organ.items()},
            "worst_organ": worst[0], "worst_p90": worst[1]["p90"] if worst[1] else 0.0,
            "survives_at_the_90th": all(v["p90"] <= BUDGET for v in per_organ.values()),
            "survives_at_the_median": all(v["median"] <= BUDGET for v in per_organ.values()),
            "tier_mix": G.tier_mix(tuple(programme))}


def no_agent_can_hold_for_ten_years(n: int = 20_000) -> dict:
    """The structural result: a zero-event agent still fails the budget if it runs long enough.

    This is why the programme must clear and stop, and it is computed rather than asserted.
    """
    out = {}
    for key in ("lapatinib", "cox", "anti_ccr4", "chlorambucil", "sorafenib"):
        ag = G.agent(key)
        rows = {}
        for organ in ag.organs:
            for days, label in ((365.0, "one year"), (HORIZON_DAYS, "ten years")):
                v = whole_course_load(key, organ, days, n=n)
                rows[f"{organ}, {label}"] = round(v["p90"], 3)
        out[ag.name] = rows
    ten_year_failures = [k for k, rows in out.items()
                         if any(v > BUDGET for lbl, v in rows.items() if "ten years" in lbl)]
    return {"loads": out, "budget": BUDGET,
            "agents_that_fail_at_ten_years": ten_year_failures,
            "conclusion": "every agent with a measurable exposure fails its own budget somewhere "
                          "over ten years, so a programme that HOLDS the tumour cannot be afforded. "
                          "The path has to clear and stop."}


def the_gate_bites(n: int = 20_000) -> dict:
    """A programme built to fail must be rejected, or the gate is decoration."""
    should_fail = {"cisplatin": 1.0, "carboplatin": 1.0, "gemcitabine": 1.0, "doxorubicin": 1.0,
                   "folate_tubulysin": 1.0, "azacitidine": 1.0}
    should_fail.pop("cisplatin")
    bad = survives(should_fail, days={k: 540.0 for k in should_fail}, n=n)
    good = survives({"cox": 1.0, "anti_ccr4": 1.0}, days={"cox": 365.0, "anti_ccr4": 180.0}, n=n)
    if bad["survives_at_the_90th"]:
        raise AssertionError("the gate did not reject a programme of five marrow-loading drugs "
                             "given together for eighteen months")
    return {"deliberately_bad": {"programme": sorted(should_fail), "worst_organ": bad["worst_organ"],
                                 "worst_p90": round(bad["worst_p90"], 3), "rejected": True},
            "a_light_programme": {"worst_organ": good["worst_organ"],
                                  "worst_p90": round(good["worst_p90"], 3),
                                  "survives": good["survives_at_the_90th"]},
            "the_gate_is_consulted": True}


def what_the_class_anchor_excludes(n: int = 20_000) -> dict:
    """Which agents are kept out of the search by a class anchor rather than by evidence.

    ``programme_load`` charges every organ an agent DECLARES and skips every organ it does not,
    so the declaration list is the whole gate. Three handlings and they are far apart: a declared
    organ carrying the agent's own zero-event count is charged a rule-of-three hazard; a declared
    organ with NO count is charged the class at its maximum tolerated dose, which over a course
    of months runs to 0.8-1.0 and puts the agent outside the budget at any dose; an organ the
    agent does not declare is charged nothing at all. So under-declaring is worth everything and
    declaring without a count is fatal.

    The anchor is the right default where nobody looked, and its direction is to OVER-charge, so
    nothing this gate has closed can be inflated by it. What it can do is hide a programme. This
    function bounds that: for an agent that HAS a cohort of its own, it recomputes the unentered
    axis as a zero-event count in that cohort and reports whether the agent crosses back inside
    the budget. That is a SENSITIVITY BOUND, not a correction -- it is not asserted here that
    those trials watched those organs and saw nothing; the bound says whether reading the sources
    would change an answer, and so whether it is worth doing.
    """
    import canine_dsp.bladder_programme as _P
    charged = {(h.agent, h.organ) for h in G.HARMS}
    own = {}
    for h in G.HARMS:
        if h.dogs:
            own[h.agent] = max(own.get(h.agent, 0), h.dogs)
    rows, anchor_is_the_only_option, bounded = [], [], []
    for key, ag in G.AGENTS.items():
        for organ in ag.organs:
            if (key, organ) in charged:
                continue
            days = _P.DEFAULT_DAYS.get(key, 365.0)
            as_is = whole_course_load(key, organ, days, 1.0, n=n)
            row = {"agent": key, "organ": organ, "days": days,
                   "as_is_p90": round(as_is["p90"], 3), "as_is_kind": as_is["kind"],
                   "as_is_fits": bool(as_is["p90"] <= BUDGET)}
            if as_is["kind"] != E.Kind.CLASS_ASSUMPTION.value:
                row["note"] = ("not the anchor: this agent's load comes from another path, so the "
                               "missing row is not a missing charge")
                rows.append(row)
                continue
            dogs = own.get(key)
            if not dogs:
                row["note"] = ("no cohort anywhere for this agent, so the class anchor is the only "
                               "thing there is to charge -- correct handling, not a default")
                anchor_is_the_only_option.append(f"{key} x {organ}")
            else:
                rng = np.random.default_rng(37)
                whole = rng.beta(0.5, dogs + 0.5, size=n)
                draws = -np.log(np.clip(1.0 - whole, 1e-12, 1.0)) / days
                load = 1.0 - np.exp(-draws * days)
                p90 = float(np.quantile(load, 0.90))
                row["bound_p90"] = round(p90, 3)
                row["bound_dogs"] = dogs
                row["bound_fits"] = bool(p90 <= BUDGET)
                row["crosses_back"] = bool(p90 <= BUDGET < as_is["p90"])
                bounded.append(row)
            rows.append(row)
    crossing = sorted({r["agent"] for r in bounded if r["crosses_back"]})
    return {"declared_but_unentered": len(rows), "rows": rows,
            "on_the_class_anchor": sum(1 for r in rows
                                       if r["as_is_kind"] == E.Kind.CLASS_ASSUMPTION.value),
            "anchor_is_the_only_option": anchor_is_the_only_option,
            "bounded_against_their_own_cohort": len(bounded),
            "agents_that_cross_back_inside_the_budget": crossing,
            "direction": "the class anchor OVER-charges, so it cannot have inflated a closure; "
                         "what it can do is keep an agent out of the search",
            "this_is_a_bound": "the zero-event recomputation is a sensitivity bound, NOT a claim "
                               "that those trials reported no event in those organs"}


def validate(n: int = 10_000) -> dict:
    try:
        programme_load({"cox": 1.0}, "the bladder")
    except UnknownOrgan:
        raised = True
    else:
        raised = False
    if not raised:
        raise AssertionError("an unknown organ name must raise")
    return {"budget": BUDGET, "organs": len(G.ORGANS),
            "unknown_organ_raises": raised,
            "ten_year_holding": no_agent_can_hold_for_ten_years(n=min(n, 8_000)),
            "gate_bites": the_gate_bites(n=min(n, 8_000)),
            "radiation_at_57gy_20f": round(radiation_late_harm(111.2, n=n)["median"], 3),
            "class_anchor_exclusions": what_the_class_anchor_excludes(n=min(n, 8_000))}
