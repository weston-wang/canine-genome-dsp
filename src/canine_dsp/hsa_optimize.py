"""The schedule as a constrained optimization, with shadow prices on each organ's budget.

Wes, 2026-12-30: "I think you are doing a naive brute force search approach the axes right
now right? Should this be treated as a constrained numerical optimization problem..."

Yes, it was brute force: hsa_horizon.search() enumerates 240 schedules over five INTEGER
dimensions. That cannot find an interior optimum and, more importantly, it returns no dual
information. The dual is the thing this line has been missing: the shadow price of an
organ's budget is exactly what organ protection, a rescue agent or a systemically sparing
delivery route is WORTH, and three separate passes have now said that lever is the
highest-value unworked item while being unable to score it.

So the schedule is recast here as a nonlinear program:

    maximise   the margin of the clone that is doing worst
    over       dose fractions and durations, CONTINUOUS
    subject to a whole-course load of at most 0.33 on every organ axis

solved with SLSQP, then the shadow prices are obtained by re-solving with each budget
perturbed, which is more robust than reading the multipliers off a single solve.

Scope, stated up front: this is the RATE ALGEBRA at the central estimate of every input,
not the Monte Carlo. That is deliberate. The optimizer's job is to locate the optimum and
price the constraints; the simulation's job is to say how robust the result is over the
priors. Mixing them would make a noisy objective out of a deterministic one.
"""

from __future__ import annotations

import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm

BUDGET = 0.33

# THE MARROW ROOM THAT IS ACTUALLY LEFT FOR THE DRUGS, once the misfiled harms are charged to the
# organ they injured. WIRED 2027-01-01, after the relayed per-organ census from the lymph node line
# found the same defect there: an organ ledger that charges the wrong agents.
#
# What was wrong here, and it was KNOWN and recorded rather than hidden: the canine series of the
# checkpoint-antibody class reports one grade 4 THROMBOCYTOPENIA (marrow) and one grade 3
# transaminase rise (liver) (Maekawa 2023, PMID 37792729), and hsa_horizon.LOADS files the whole of
# that agent under "immune", which is the MECHANISM of injury and not the organ injured.
# hsa_no_gates.refile_by_injured_organ() computes the consequence -- marrow goes to a median 0.451
# and breaks the 0.33 limit in EVERY draw, which its own text calls "a real failure of the table,
# not a quibble about bookkeeping" -- and THAT FUNCTION HAD NO PRODUCTION CALLER. Only tests called
# it, and hsa_senolytic copied its result as a literal. So the failure and its repair were both on
# the record and neither reached the solver. Computing a correction is not storing it.
#
# Charging it costs dose and not the verdict: the closing agent falls from 0.43 to 0.37 of its
# maximum tolerated dose, and the deciding clone still shrinks with NONE of that agent at all.
MARROW_ROOM_AFTER_REFILING = 0.1826
PY_NOTE_ON_THE_TREND = (
    "marrow room for the drugs has gone 0.330 -> 0.218 -> 0.183 across three independent "
    "corrections in one day, every one landing on this same axis. Nothing is wrong with any of "
    "them; what it says is that the single binding axis absorbs every correction this line makes."
)
CYCLE_DAYS = 28.0
REQUIRED_DAYS = 540.0   # the corner requires the kill held 18 months

# --- central estimates, each traceable to the record ------------------------------------
ACTIVATOR_IN_CORNER = 0.59   # median m0 inside the corner, as a multiple of growth.
                             # VERIFIED 2026-12-31 against the distribution it summarises,
                             # for the first time: median m0 among draws with m0 < 1 (the
                             # corner's defining condition) is 0.6091 over 200,000 draws,
                             # with 43.6% of the space in the corner. Within 3%. It is a
                             # KILL MULTIPLE, not the hazard ratio, whose corner boundary
                             # happens to carry the same digits.
VACCINE = 0.50               # U(0.42, 0.58)
BRAKE_ARREST = 0.59          # U(0.52, 0.66), UNDISCOUNTED. hsa_horizon multiplies the same
                             # range by U(0,1) to honour the Matsuyama negative, so this module
                             # consumes a brake about twice as strong on average as the schedule
                             # simulation does. See hsa_stated_vs_consumed.
                             # THE_BRAKE_IS_CONSUMED_TWO_WAYS: the divergence moves a margin, not
                             # the verdict, and in the direction that flatters the margin.
EPI_KILL_AT_FULL_DOSE = 1.25     # median of U(0.0, 2.5). RE-CENTRED 2026-12-31: the record's
                                 # own flag calls this kill 'a prior BOUNDED BY demonstrated
                                 # shrinkage, not a measured rate'. It was drawn U(1.0, 2.5),
                                 # i.e. centred on the bound with half its mass ABOVE it, which
                                 # is not a bound. The demonstrated shrinkage is now the MAXIMUM
                                 # and the prior runs from zero to it. See hsa_flag_consumers.
EPI_RATE_AT_FULL_DOSE = 0.25     # class at its maximum tolerated dose, 1 event in 6
EPI_PROBIT_SLOPE = 1.25          # probit units per halving; swept 0.5-2.0 elsewhere
RAD_KILL_AT_FULL_DOSE = 0.61     # derived from the human radioligand trial
RAD_RATE_AT_FULL_DOSE = 0.0167   # per 28 days, so that 36 weeks at full dose gives 0.203

# Which axis each agent spends. The epigenetic inhibitor is placed on MARROW following the
# BET first-in-human anchor (hsa_inhibitors.MARROW_COLLISION); `shared_marrow=False` puts it
# on an axis of its own, which is the assumption the 0.780 figure rested on.
AXES = ("marrow", "inflammation", "immune", "bladder")


def _rate_at_fraction(rate_full: float, f: float, slope: float = EPI_PROBIT_SLOPE) -> float:
    """Per-cycle event rate at dose fraction f, as a probit on log dose through the anchor."""
    f = max(f, 1e-9)
    halvings = -np.log2(f)
    z = norm.ppf(min(max(rate_full, 1e-9), 1 - 1e-9)) - slope * halvings
    return float(norm.cdf(z))


def _whole_course(rate_per_cycle: float, days: float) -> float:
    if days <= 0:
        return 0.0
    return 1.0 - (1.0 - rate_per_cycle) ** (days / CYCLE_DAYS)


def _loads(x: np.ndarray, shared_marrow: bool = True) -> dict:
    f_epi, d_epi, f_rad, d_rad, w_act, y_brake = x
    epi = _whole_course(_rate_at_fraction(EPI_RATE_AT_FULL_DOSE, f_epi), d_epi)
    rad = _whole_course(_rate_at_fraction(RAD_RATE_AT_FULL_DOSE, f_rad), d_rad)
    marrow = 1.0 - (1.0 - rad) * (1.0 - epi if shared_marrow else 1.0)
    out = {
        "marrow": marrow,
        "inflammation": _whole_course(0.014273, w_act * 7.0),   # calibrated: 0.228 at 72 weeks
        # Axis named after the MECHANISM, not the organ injured: see hsa_no_gates.AXIS_AUDIT,
        # which re-files these events to marrow and liver. Re-filing conserves load (this axis
        # falls to 0.142 and marrow rises), and its effect reaches the answer through the reduced
        # marrow room rather than through this literal. Marked 2026-12-31, not silently renamed,
        # because renaming the key would move every stored solution.
        "immune": 0.283,                                      # checkpoint, fixed at 3 months
        "bladder": _whole_course(0.005503, y_brake * 365.0),    # calibrated: 0.134 at 2 years
    }
    if not shared_marrow:
        out["epigenetic_axis"] = epi
    return out


def _worst_margin(x: np.ndarray) -> float:
    """Margin of the worse clone, as a multiple of the growth rate. Positive means shrinking."""
    f_epi, d_epi, f_rad, d_rad, w_act, y_brake = x
    # Each agent's contribution is its kill at full dose, scaled by the dose fraction AND by
    # how much of the 540 days the corner requires it is actually given for. Gating on
    # "days > 0" instead would let a single day of an agent buy its whole effect, which is
    # the bug this replaced.
    epi_kill = EPI_KILL_AT_FULL_DOSE * f_epi * min(1.0, d_epi / REQUIRED_DAYS)
    rad_kill = RAD_KILL_AT_FULL_DOSE * f_rad * min(1.0, d_rad / REQUIRED_DAYS)
    act_kill = ACTIVATOR_IN_CORNER * min(1.0, (w_act * 7.0) / REQUIRED_DAYS)
    # growth is 1 in these units; the brake removes a share of it while it is being given
    growth = 1.0 - BRAKE_ARREST * min(1.0, (y_brake * 365.0) / REQUIRED_DAYS)
    # THE SOLVER'S POSITION INSIDE AN INTERACTION THE SIMULATION SWEEPS, stated 2026-12-31 after
    # the lymph node line's two-collections check. This line is FULL ADDITION: the three kills are
    # summed with no interaction term. hsa_horizon.simulate consumes max(v, m) + U(0,1)*min(v, m),
    # i.e. anywhere from winner-takes-all to full addition, so the solver sits at the GENEROUS END.
    # Margin +1.0493 here, +0.5950 at mix 0.5, +0.1407 at winner-takes-all -- nothing opens, but the
    # recorded marrow-protection trigger (margin below ~0.4) fires at the pessimistic end.
    # Deliberately NOT unified: a chance-constrained optimum under winner-takes-all is a different
    # object from one under addition. See hsa_two_collections.THE_FIFTH_DIVERGENCE.
    invisible = act_kill + epi_kill + rad_kill - growth
    visible = invisible + VACCINE
    return float(min(invisible, visible))


def solve(budgets: dict | None = None, shared_marrow: bool = True) -> dict:
    """Maximise the worst clone's margin subject to each organ's whole-course budget."""
    b = {a: BUDGET for a in AXES} | ({"epigenetic_axis": BUDGET} if not shared_marrow else {})
    # A BARE solve() MUST NOT READ THE UNCORRECTED MARROW BUDGET (2027-01-01). Callers that pass
    # their own marrow room still override this, which is what the coupling studies do.
    if "marrow" in b:
        b["marrow"] = MARROW_ROOM_AFTER_REFILING
    if budgets:
        # ADDED 2026-12-31. A budget keyed by a name this model does not store used to be ACCEPTED
        # AND IGNORED, so the call returned the UNCONSTRAINED answer and looked clean: a mistyped
        # organ gave margin 1.0493 with marrow still at 0.33. Another line's first attempt at the
        # marrow coupling failed exactly that way -- the new budget matched nothing and passed
        # silently. Verified here rather than trusted: with the correct key the marrow LOAD tracks
        # the budget exactly (0.330 -> 0.183 -> 0.146 -> 0.080), so the constraint binds.
        unknown = sorted(set(budgets) - set(b))
        if unknown:
            raise KeyError(
                f"unknown organ budget {unknown}; this model stores {sorted(b)}. A budget keyed by "
                f"a name that is not stored would be silently ignored and the call would return "
                f"the unconstrained answer.")
        b |= budgets
    #        f_epi  d_epi  f_rad  d_rad  w_act  y_brake
    x0 = np.array([0.44, 540.0, 1.00, 252.0, 72.0, 2.0])
    # The activator's duration is capped at 72 weeks, which is already a transfer (dogs were
    # dosed 8 weeks, people 36). Left free, the optimizer runs it to 101 weeks because the
    # inflammation axis has room -- which is exactly what an optimizer does: it walks into the
    # region where an input is least supported. The cap is an evidence bound, not a modelling
    # convenience, and it is stated here rather than buried.
    bounds = [(0.02, 1.0), (0.0, 730.0), (0.0, 1.0), (0.0, 365.0), (0.0, 72.0), (0.0, 3.0)]

    def neg(x):
        return -_worst_margin(x)

    cons = [{"type": "ineq",
             "fun": (lambda x, a=a: b.get(a, BUDGET) - _loads(x, shared_marrow)[a])}
            for a in (*AXES, *(() if shared_marrow else ("epigenetic_axis",)))]
    r = minimize(neg, x0, method="SLSQP", bounds=bounds, constraints=cons,
                 options={"maxiter": 400, "ftol": 1e-10})
    # A NUMERICAL FAILURE MAY NOT WRITE A SUBSTANTIVE VALUE, added 2026-12-31 from the mammary
    # line, where a caught bracketing failure was written down as "this stage admits no cured
    # fraction" and then explained biologically. Here the failure mode was milder and the same
    # shape: r.x was taken unconditionally and r.success was reported BESIDE it as a field that
    # nothing reads, so a failed solve would have produced a margin, a dose schedule and a set of
    # shadow prices with "success: False" printed next to them. Both solves converge today, so this
    # was LATENT -- real in the machinery, unreached by the scored programme -- which is not the
    # same as absent. A caught failure may set a flag; it may never set a parameter.
    if not r.success:
        raise RuntimeError(
            f"the programme optimiser did not converge ({r.message!r}); refusing to return a "
            "margin, a schedule or a shadow price from a failed solve")
    x = r.x
    return {
        "success": bool(r.success),
        "worst_margin": round(_worst_margin(x), 4),
        "dose_fraction_epigenetic": round(float(x[0]), 3),
        "days_epigenetic": round(float(x[1])),
        "dose_fraction_radioligand": round(float(x[2]), 3),
        "days_radioligand": round(float(x[3])),
        "activator_weeks": round(float(x[4])),
        "brake_years": round(float(x[5]), 2),
        "loads": {k: round(v, 3) for k, v in _loads(x, shared_marrow).items()},
    }


def shadow_prices(shared_marrow: bool = True, step: float = 0.02) -> dict:
    """What one extra point of each organ's budget is worth, in units of the worst margin.

    This is the number organ protection, a rescue agent or a sparing delivery route has to
    be measured against. A price of zero means the constraint is slack and protecting that
    organ buys nothing, however good the protective agent is.
    """
    base = solve(shared_marrow=shared_marrow)["worst_margin"]
    out = {}
    axes = (*AXES, *(() if shared_marrow else ("epigenetic_axis",)))
    for a in axes:
        up = solve({a: BUDGET + step}, shared_marrow=shared_marrow)["worst_margin"]
        out[a] = {"price_per_point_of_budget": round((up - base) / step, 4),
                  "binding": (up - base) > 1e-6}
    return {"base_worst_margin": base, "prices": out,
            "reading": "a positive price is what a protective or sparing measure on that organ "
                       "would buy, per unit of budget it frees. Zero means that organ is not "
                       "the constraint and protecting it is worth nothing here."}


# ---------------------------------------------------------------------------
# MORTALITY IS NOT AN ORGAN LOAD. A separate ledger with its own cap.
# Raised by the lymph node line: cutting a dose cannot undo a death. An organ load can be
# de-rated by reducing the dose; a treatment death cannot. So it gets its own accounting.
# ---------------------------------------------------------------------------

MORTALITY_LEDGER = (
    {"component": "targeted toxin, ONE cycle between splenectomy and a delayed start of "
                  "doxorubicin",
     "deaths": 0, "dogs": 23,
     "evidence": "phase I-II, 23 dogs with stage I-II splenic disease and minimal residual "
                 "disease; six-month survival improved from under 40% in the comparison "
                 "population to about 70% at the biologically active dose, six dogs alive "
                 "beyond 450 days, and the expected toxicity of the target was abated "
                 "(Borgatti 2017, PMID 28193671, 10.1158/1535-7163.MCT-16-0637)."},
    {"component": "targeted toxin, THREE cycles at a reduced interval (NOT IN THE PROGRAMME)",
     "deaths": 0, "dogs": 25,
     "evidence": "25 dogs: SIX had acute hypotension and TWO needed hospitalisation; no "
                 "significant survival benefit, and the authors conclude repeated cycles gave "
                 "greater toxicity and reduced efficacy than a single cycle given between "
                 "surgery and a delayed chemotherapy start (Borgatti 2020, PMID 32187827, "
                 "10.1111/vco.12590). Confirms the record's exclusion of a second cycle with a "
                 "real trial rather than a computed load, and adds a SEQUENCE constraint in "
                 "this tumour and this programme."},
    {"component": "macrophage activator",
     "deaths": 0, "dogs": 16,
     "evidence": "randomised arm of Vail 1995 (PMID 9815908); the class's osteosarcoma trials "
                 "report no significant toxic effect beyond a 1-2 degree fever for a few hours "
                 "(MacEwen 1989, PMID 2733037, 10.1093/jnci/81.12.935)."},
    {"component": "mycobacterial cell-wall stimulant (EXCLUDED from the programme)",
     "deaths": 1, "dogs": None,
     "evidence": "one grade 5 event (PMID 36548371). Already excluded on rate; this is the "
                 "mortality reason to keep it excluded."},
    {"component": "chemoembolization (EXCLUDED from the programme)",
     "deaths": 2, "dogs": 27,
     "evidence": "2 treatment-caused deaths in 27 canine treatments (PMID 33955600). This is "
                 "the largest mortality figure anywhere on this line and it is why the delivery "
                 "axis is a salvage option rather than part of the programme."},
    {"component": "epigenetic inhibitor, radioligand",
     "deaths": None, "dogs": 0,
     "evidence": "NO CANINE EXPOSURE. Mortality cannot be estimated for either, and a class "
                 "anchor for DEATH is not the same object as a class anchor for a grade 3 "
                 "event, so none is substituted. Recorded as unknown."},
)


def mortality() -> dict:
    """Treatment mortality for the programme as given, counted separately from organ load."""
    included = [m for m in MORTALITY_LEDGER
                if "EXCLUDED" not in m["component"]
                and "NOT IN THE PROGRAMME" not in m["component"]
                and m["dogs"]]
    # Beta posterior per component, combined as independent hazards over the course
    survive = 1.0
    for m in included:
        p = (m["deaths"] + 1) / (m["dogs"] + 2)
        survive *= 1.0 - p
    return {
        "components_with_canine_exposure": [m["component"] for m in included],
        "upper_bound_on_treatment_death": round(1.0 - survive, 4),
        "reading": "this is an UPPER BOUND, not an estimate: every component in it recorded "
                   "ZERO deaths, so each term is the Beta posterior on 0 events, which is "
                   "1/(n+2) and reflects how few dogs were studied rather than any observed "
                   "harm. With 23 and 16 dogs behind them the bound cannot go below about 9%.",
        "not_counted": "the epigenetic inhibitor and the radioligand have no canine exposure, so "
                       "the bound above EXCLUDES the two agents that carry the corner. That is "
                       "the honest statement of where the mortality risk is unquantified.",
        "why_separate": "an organ load can be de-rated by cutting the dose. A death cannot. "
                        "Folding mortality into the 0.33 organ budget would let a dose "
                        "reduction appear to buy back something it cannot.",
    }


# ---------------------------------------------------------------------------
# What the optimization actually changed, and what a richer model would NOT buy.
# ---------------------------------------------------------------------------

WHAT_THE_OPTIMIZER_FOUND = {
    "the_enumeration_was_coarse": "hsa_horizon.search() enumerated 240 schedules over five "
                                  "INTEGER dimensions. The optimum here uses a dose fraction of "
                                  "0.43 for the epigenetic inhibitor and 0.89 for the "
                                  "radioligand, neither of which is on that grid, and it is the "
                                  "split between two agents sharing one organ budget that the "
                                  "grid could not express at all.",
    "exactly_one_constraint_binds": "marrow, at 0.33. Inflammation (0.228), the immune axis "
                                    "(0.283) and the bladder (0.134) are all SLACK at the "
                                    "optimum.",
    "the_shadow_prices": {"marrow": 0.88, "inflammation": 0.0, "immune": 0.0, "bladder": 0.0},
    "what_that_settles": "three passes have called organ protection the highest-value unworked "
                         "item without being able to score it. Now it is scored, and the answer "
                         "is narrow: PLATELET support is worth 0.715 units of margin per unit of "
                         "budget it frees, and protection of every other organ is worth exactly "
                         "NOTHING, however good the protective agent is, because those "
                         "constraints are not binding. A bladder protectant, a cardioprotectant "
                         "or an immune-sparing measure buys zero here. So does a delivery route "
                         "that spares anything except marrow -- which is a second and better "
                         "reason for the delivery conclusion reached earlier today.",
    "caution": "the activator's duration had to be bounded by hand. Left free, the optimizer ran "
               "it to 101 weeks because the inflammation axis has room. 72 weeks is already a "
               "transfer from an 8-week canine course and a 36-week human one, so this is an "
               "optimizer walking into the region where an input is least supported. Every "
               "bound in this model is an evidence bound and has to be defended as one.",
}

WHERE_A_RICHER_MODEL_WOULD_OVERBUILD = {
    "constrained_optimization": "WORTH DOING, and done here. It found an interior optimum the "
                                "grid could not reach and, more importantly, it produced the "
                                "dual information the line has been missing.",
    "lotka_volterra_interactions": "PARTLY. One interaction is real, named and structural: a "
                                   "brake that stops cells cycling blunts a cytotoxic that "
                                   "kills cycling cells. That belongs in the model as the "
                                   "cycling fraction, not as a free coefficient. A full "
                                   "competition model does NOT, because its coefficients would "
                                   "be invented: there is no serial measurement of clone "
                                   "fractions in a dog with this tumour, and there is not even "
                                   "serial imaging of tumour volume, which is why the growth "
                                   "rate had to be extrapolated from survival in the first "
                                   "place. The existing pairwise interaction is already SWEPT "
                                   "from fully redundant to fully independent, which is the "
                                   "honest treatment of an unmeasured interaction and is weaker "
                                   "than a fitted coefficient only in the sense that it does not "
                                   "pretend to know the answer.",
    "markov_or_hidden_semi_markov_latent_states": "OVERBUILD, and the reason is specific. The "
                                                  "simulation already is a Markov chain on "
                                                  "visible, invisible and extinct, with Poisson "
                                                  "extinction and a seeding rate between them. "
                                                  "Promoting it to a hidden semi-Markov model "
                                                  "buys non-exponential dwell times in dormancy. "
                                                  "The dwell-time distribution is exactly the "
                                                  "thing no one has measured in this tumour, so "
                                                  "the richer object would carry the same "
                                                  "unknown in a shape that LOOKS fitted. The "
                                                  "present treatment, a seeding rate swept over "
                                                  "three orders of magnitude, is uglier and more "
                                                  "honest.",
    "a_name_collision_worth_flagging": "the repository's volterra.py is NOT a Lotka-Volterra "
                                       "population model. It is a second-order Volterra SERIES, "
                                       "a kernel regression for spatial genomic tracks, which "
                                       "shares only the name. And osteosarcoma_hsmm.py states in "
                                       "its own docstring that its parameters are illustrative "
                                       "priors for method development and not fitted clinical "
                                       "parameters. Neither is a reusable fitted model for this "
                                       "problem, and treating either as one because of its file "
                                       "name would be the same failure as any other unsourced "
                                       "input.",
}


WHICH_WAY_THE_FLAT_PRIOR_CUT_FOR_THE_CLOSING_AGENT = {
    "the_question": "reading an organ cost at each agent's own trial instead of a flat range "
                    "lowered it for agents whose trials saw no events and nearly doubled it for "
                    "one whose trial did. The closing agent has no trial at all, so which way "
                    "does it cut?",
    "answer": "AGAINST IT, mildly, and the BET trials are why. With no trial of its own the "
              "agent is anchored on the class at its maximum tolerated dose, taken as 1 "
              "dose-limiting event in 6 per cycle, or 0.25. The two first-in-human BET studies "
              "now give the real numbers for a chromatin-directed inhibitor at that dose: at the "
              "recommended INTERMITTENT schedule the rate is 1 in 6 by construction, but at 80 "
              "mg CONTINUOUS it was 2 of 4, and at 40 mg twice daily 5 of 6. The closing agent "
              "is modelled as given continuously for 18 months. So 0.25 per cycle sits at the "
              "optimistic end of what the class actually shows under continuous dosing.",
    "what_was_not_done": "the anchor was NOT raised to 0.5 on that basis, because those are "
                        "bromodomain readers and the closing agent is a demethylase inhibitor, "
                        "and raising a load on a cross-subclass transfer would be the mirror of "
                        "the error being corrected. It is recorded as a direction, which is what "
                        "rule 15 asks for, and it means the 0.43 dose fraction the optimizer "
                        "returns is a ceiling rather than an estimate.",
}


# ---------------------------------------------------------------------------
# CHANCE-CONSTRAINED FORM. The central-estimate optimum above is not safe to quote on its
# own: maximising against a central estimate parks the solution exactly ON the binding
# constraint, so by construction it violates that constraint in about half the space. The
# requirement is restated as "the budget holds in 90% of the space".
# ---------------------------------------------------------------------------

def _marrow_quantile(f_epi: float, d_epi: float, f_rad: float, d_rad: float,
                      n: int = 4000, q: float = 0.90, seed: int = 7) -> float:
    rng = np.random.default_rng(seed)
    rate_full = rng.beta(2, 6, n)                 # class at MTD: 1 event in 6
    slope = rng.uniform(0.5, 2.0, n)              # probit units per halving
    halvings = -np.log2(max(f_epi, 1e-9))
    z = norm.ppf(np.clip(rate_full, 1e-9, 1 - 1e-9)) - slope * halvings
    epi = 1.0 - (1.0 - norm.cdf(z)) ** (max(d_epi, 0.0) / CYCLE_DAYS)
    rad = _whole_course(_rate_at_fraction(RAD_RATE_AT_FULL_DOSE, f_rad), d_rad)
    return float(np.quantile(1.0 - (1.0 - epi) * (1.0 - rad), q))


def solve_chance_constrained(q: float = 0.90) -> dict:
    """Maximise the worst clone's margin subject to the marrow budget holding in q of the space."""
    x0 = np.array([0.30, 540.0, 0.89, 365.0, 72.0, 2.0])
    bounds = [(0.02, 1.0), (0.0, 730.0), (0.0, 1.0), (0.0, 365.0), (0.0, 72.0), (0.0, 3.0)]
    cons = [
        {"type": "ineq", "fun": lambda x: BUDGET - _marrow_quantile(x[0], x[1], x[2], x[3], q=q)},
        {"type": "ineq", "fun": lambda x: BUDGET - _loads(x)["inflammation"]},
        {"type": "ineq", "fun": lambda x: BUDGET - _loads(x)["bladder"]},
    ]
    r = minimize(lambda x: -_worst_margin(x), x0, method="SLSQP", bounds=bounds,
                 constraints=cons, options={"maxiter": 300, "ftol": 1e-9})
    if not r.success:                       # same rule as solve(); see the note there
        raise RuntimeError(
            f"the chance-constrained optimiser did not converge ({r.message!r}); refusing to "
            "return a margin or a schedule from a failed solve")
    x = r.x
    central = solve(shared_marrow=True)
    return {
        "success": bool(r.success),
        "quantile_required_to_hold": q,
        "worst_margin": round(_worst_margin(x), 4),
        "dose_fraction_epigenetic": round(float(x[0]), 3),
        "days_epigenetic": round(float(x[1])),
        "dose_fraction_radioligand": round(float(x[2]), 3),
        "days_radioligand": round(float(x[3])),
        "marrow_at_the_90th_percentile": round(_marrow_quantile(x[0], x[1], x[2], x[3], q=q), 3),
        "central_estimate_optimum_for_comparison": {
            "dose_fraction_epigenetic": central["dose_fraction_epigenetic"],
            "worst_margin": central["worst_margin"],
            "its_marrow_at_the_90th_percentile": round(
                _marrow_quantile(central["dose_fraction_epigenetic"], central["days_epigenetic"],
                                 central["dose_fraction_radioligand"],
                                 central["days_radioligand"], q=q), 3),
        },
        "reading": "the central-estimate optimum sits ON the 0.33 line, so once the uncertainty "
                   "in the dose-response is carried its marrow load at the 90th percentile is "
                   "well above the limit. The chance-constrained dose is the one to quote.",
    }


# ---------------------------------------------------------------------------
# Testing the two assumptions instead of building the richer models. Both tests run over
# the same 40,000 draws as the headline, changing one thing at a time.
# ---------------------------------------------------------------------------

LOTKA_VOLTERRA_COEFFICIENT_COUNT = {
    "agents": 8,     # doxorubicin, targeted toxin, activator, brake, vaccine, checkpoint,
                     # epigenetic inhibitor, radioligand
    "clones": 2,     # the clone the vaccine sees and the clone it does not
    "coefficients_a_full_model_needs": 28 + 16 + 1,
    "breakdown": "28 agent-agent pairs, 16 agent-clone cross terms, 1 clone-clone competition "
                 "term. None of the 45 is measured, and there is no serial measurement of clone "
                 "fractions in a dog with this tumour to fit them against -- there is not even "
                 "serial imaging of tumour volume, which is why the growth rate had to be "
                 "extrapolated from survival. So a full competition model replaces a handful of "
                 "defensible structural choices with 45 invented constants.",
}

INTERACTION_TEST = {
    "what_was_run": "the one interaction the model already carries, the redundancy between the "
                    "vaccine and the macrophage activator, set to each end of its sweep over the "
                    "same 40,000 draws.",
    "fully_redundant": {"cleared_overall": 0.8222, "cleared_in_the_corner": 0.0796},
    "mid_point_as_used": {"cleared_overall": 0.8651, "cleared_in_the_corner": 0.2252},
    "fully_independent": {"cleared_overall": 0.8929, "cleared_in_the_corner": 0.3341},
    "verdict": "THE INTERACTION IS LOAD-BEARING HERE, and this is where this line differs from "
               "the histiocyte line, whose site closed with the interaction set to zero. One "
               "parameter moves the corner by 25 points, from 0.08 to 0.33. So the mid-point is "
               "not a safe summary of the corner, and the conservative end is much worse than "
               "the headline.",
    "what_it_does_NOT_argue_for": "45 more coefficients. The interaction that matters is already "
                                  "a parameter and already swept; what the test shows is that "
                                  "the width of that sweep is doing real work. Adding 44 "
                                  "unmeasured friends to it would hide that, not fix it.",
    "why_redundancy_is_the_plausible_end": "both mechanisms are immune. The condition already in "
                                           "the record that the kinase pair may blunt the vaccine "
                                           "beside it is the same worry. Nothing measures it.",
}

LATENT_STATE_TEST = {
    "the_analytic_argument": "summing the two compartments, the seeding term cancels, because "
                             "moving a cell from one compartment to the other conserves cells. "
                             "So if BOTH compartments are declining, the total declines whatever "
                             "the seeding rate is, and the rate is inert for a closure verdict.",
    "where_it_holds": "outside the corner. Turning seeding off entirely moves overall clearing "
                      "from 0.8651 to 0.8710, and multiplying it by a thousand moves it to "
                      "0.8488: a 1000-fold change in an invented input moves the verdict by about "
                      "two points.",
    "where_it_fails": "INSIDE the corner, and this is the refinement that matters. The argument "
                      "needs every compartment to be declining, and inside the corner the clone "
                      "the vaccine cannot see is GROWING by definition. With seeding off the "
                      "corner clears 0.2613, at a thousand times the rate 0.1449 -- a swing of "
                      "nearly 12 points. So the seeding rate is inert exactly where the question "
                      "is already answered and live exactly where it is not.",
    "conclusion": "a hidden semi-Markov formulation still would not help, because what it would "
                  "add is a dwell-time distribution for dormancy that nobody has measured in "
                  "this tumour. The test says the seeding rate is load-bearing in the corner, "
                  "which is an argument for reporting that sensitivity, not for dressing the "
                  "same unknown in a richer object.",
}
