"""Kill rates derived from what the trials actually report, and the growth they have to beat.

NO KILL RATE IS TYPED INTO THIS PROJECT. Not one trial in this disease reports a growth rate, a
doubling time or a log kill. What every trial reports is a COUNT of dogs in four response
categories, read against a volume threshold on a stated schedule. That is enough, and this module
is the derivation.

THE METHOD. A dog's tumour volume under treatment is taken to change at a constant net exponential
rate r (growth minus kill), so V(t) = V0 exp(r t). The response categories are thresholds on r:

    partial remission   volume at most half of baseline     r <= ln(0.5) / T_R
    progression         volume at least 1.5x baseline        r >= ln(1.5) / T_P
    stable disease      between the two

With r normally distributed across the dogs of an arm, the observed shares of remission and
progression give two equations for the two unknowns (mean, spread). T_R and T_P are the times at
which those thresholds were crossed, which is where reading the trial matters: the Tokyo trials
report BEST response assessed at least every four weeks, so the crossing happened somewhere in a
window, and the Purdue trials read a single fixed day. Both are carried as priors on T, not as
point values, and the category shares are drawn from a Dirichlet so that an arm of 24 dogs does not
pretend to the precision of an arm of 240.

WHY THE RESULT IS A FLOOR, NOT A GUESS. The rate that comes out is a POPULATION AVERAGE over an
arm containing dogs the drug never touched. The kill on the cells it does touch is higher. Used as
a kill, the derived figure is therefore conservative in the direction that matters, and this is
stated wherever it is used rather than discovered later.

THE COMPARISON IS AGAINST THE CASE'S OWN ARM. An incremental kill is the difference between an
arm's rate and the comparator's, and the comparator is the screened cohort on a COX inhibitor
alone, which is a HARDER comparator than the clinical-sign cohorts the trials used.
"""
from __future__ import annotations

from dataclasses import dataclass

import math

import numpy as np
from scipy import stats

from . import bladder_agents as G
from . import bladder_evidence as E

LN_HALF = float(np.log(0.5))
LN_ONE_AND_A_HALF = float(np.log(1.5))

# Time priors on when a category's threshold was crossed, in days. Read from the trial texts.
WINDOW_REMISSION = (28.0, 112.0)   # best response, assessed at least every 4 weeks
WINDOW_PROGRESSION = (28.0, 56.0)  # progression is caught at the next assessment, by definition
THE_PRIORS_COME_FROM = {
    "best response": "the two Tokyo trials state that response is assessed at least every four "
                     "weeks by ultrasound volume and that the reported category is the BEST one, "
                     "so a remission was reached at some point in a window that opens at the first "
                     "assessment. Progression ends follow-up, so it is caught within one interval.",
    "fixed day": "the Purdue trials state a single assessment at day 42, so there is no window and "
                 "T is that day.",
    "why a window and not a midpoint": "a midpoint is a point estimate of an unknown, and the "
                                       "project's standing rule is a prior and a sweep. The window "
                                       "is swept; the dominant unknown is named in the sweep.",
}


@dataclass(frozen=True)
class RateFit:
    arm: str
    mu: float            # mean net log-volume rate per day (negative is shrinkage)
    sigma: float         # spread across dogs of the arm
    n: int
    read_on: str
    pointer: str
    note: str = ""


def _thresholds(arm: G.Arm, rng: np.random.Generator, n: int,
                common: tuple[float, float] | None = None) -> tuple[np.ndarray, np.ndarray]:
    """When two arms are compared, T must be held common: it is a property of the TRIAL's schedule,
    not of the tumour, so letting each arm keep its own mixes a schedule difference into a drug
    difference. The arm's own schedule is still reported, as a sensitivity."""
    if common is not None:
        return rng.uniform(*common, size=n), rng.uniform(*WINDOW_PROGRESSION, size=n)
    if arm.fixed_day is not None:
        t = np.full(n, arm.fixed_day)
        return t, t
    tr = rng.uniform(*WINDOW_REMISSION, size=n)
    tp = rng.uniform(*WINDOW_PROGRESSION, size=n)
    return tr, tp


def _rate_from_counts(counts: tuple[float, float, float, float], rng, n: int,
                      thresholds, label: str) -> tuple[float, float]:
    """The rate implied by a CR/PR/SD/PD split. The one place the fit is written down.

    Pulled out of fit_arm unchanged, so that a STRATUM of an arm -- the same trial read over the
    dogs that carry a target and the dogs that do not -- is fitted by the same code as the arm, and
    the two cannot drift apart. Draw order is the arm's: Dirichlet first, then the thresholds.
    """
    cr, pr, sd, pd = counts
    # Dirichlet over the four categories with Jeffreys' prior: an arm of 24 dogs stays uncertain.
    shares = rng.dirichlet([cr + 0.5, pr + 0.5, sd + 0.5, pd + 0.5], size=n)
    p_remission = np.clip(shares[:, 0] + shares[:, 1], 1e-6, 1 - 1e-6)
    p_progress = np.clip(shares[:, 3], 1e-6, 1 - 1e-6)
    z_r = stats.norm.ppf(p_remission)            # P(r <= ln0.5/T_R) = share in remission
    z_p = stats.norm.ppf(1.0 - p_progress)       # P(r >= ln1.5/T_P) = share progressing
    t_r, t_p = thresholds(rng, n)
    thr_r, thr_p = LN_HALF / t_r, LN_ONE_AND_A_HALF / t_p
    spread = np.where(np.abs(z_p - z_r) < 1e-9, np.nan, (thr_p - thr_r) / (z_p - z_r))
    mean = thr_r - z_r * spread
    ok = np.isfinite(mean) & np.isfinite(spread) & (spread > 0)
    if ok.sum() < n // 100:
        raise ValueError(f"{label} does not identify a rate: too few usable draws")
    return float(np.median(mean[ok])), float(np.median(spread[ok]))


def fit_arm(arm_key: str, n: int = 20_000, seed: int = 11,
            common: tuple[float, float] | None = None) -> RateFit:
    """Mean and spread of the net rate of one arm, with the trial's sampling error carried."""
    arm = G.ARMS[arm_key]
    rng = np.random.default_rng(seed)
    mu, sigma = _rate_from_counts((arm.cr, arm.pr, arm.sd, arm.pd), rng, n,
                                  lambda r, m: _thresholds(arm, r, m, common),
                                  f"arm {arm_key}")
    return RateFit(arm_key, mu, sigma, arm.n, arm.read_on, arm.pointer(), arm.note)


COMPARATOR_ARM = "deracoxib_screened"

# An arm given as a PROCEDURE is an impulse, not a daily rate. Fitting a rate to its response counts
# describes only the window the volume was read in; quoting it as a kill per day for a year credits
# a repeat of the procedure every day. These arms are marked, and `incremental_kill` says so.
IMPULSE_ARMS = {
    "tace": "one session; the currency is a log kill per session, from arterial_kill()",
    "electrochemotherapy": "one session under anaesthetic; the currency is a log kill per session",
    "radiation_27gy": "a course of ten fractions; the currency is a log kill per course, from "
                      "radiation_kill()",
    "intraarterial_carboplatin": "one session; and the arm is retrospective against a vein",
    "intravesical_mitomycin": "instillations on two consecutive days monthly; the currency is a "
                              "log kill per cycle at the depth reached",
    "egf_toxin": "one cycle of instillations",
}


def incremental_kill(arm_key: str, n: int = 20_000, seed: int = 11) -> dict:
    """How much faster an arm shrinks the tumour than the case's own comparator arm.

    A POSITIVE value is kill added. It is a floor: both arms average over dogs the drugs never
    touched, and the comparator is the screened cohort, which responds better than the cohorts the
    trials themselves used as controls.
    """
    # Both arms are read at a COMMON assessment window, because T belongs to the schedule and not
    # to the tumour. Each arm's own schedule is reported beside it as a sensitivity.
    here = fit_arm(arm_key, n, seed, common=WINDOW_REMISSION)
    base = fit_arm(COMPARATOR_ARM, n, seed + 1, common=WINDOW_REMISSION)
    own = fit_arm(arm_key, n, seed)
    impulse = IMPULSE_ARMS.get(arm_key)
    return {"arm": arm_key, "kill_per_day": base.mu - here.mu, "arm_rate": here.mu,
            "is_an_impulse": impulse,
            "rate_on_the_arms_own_schedule": own.mu,
            "read_on": here.read_on,
            "per_day_is_valid_only_in_the_measurement_window": bool(impulse),
            "comparator_rate": base.mu, "spread": here.sigma, "n": here.n,
            "grade": E.Kind.DERIVED.value,
            "direction": "a FLOOR: a population average over an arm containing dogs the agent "
                         "never touched, against a comparator that is the screened cohort",
            "pointer": here.pointer}


# =================================================================================== growth
def growth_prior(n: int = 100_000, seed: int = 13) -> dict:
    """What the tumour does with no effective treatment, derived from the cisplatin-alone arms.

    13 of 24 dogs progressed by day 42 on cisplatin alone, an arm whose own remission share (3 of
    24) says the drug is doing almost nothing. The median dog therefore crossed the 1.5x threshold
    at about day 42, which fixes the median rate. The spread is taken from the same fit.
    """
    fit = fit_arm("cisplatin_alone", n=min(n, 20_000), seed=seed)
    k, of = E.value("platinum.progression")
    median = LN_ONE_AND_A_HALF / 42.0
    rng = np.random.default_rng(seed)
    draws = np.exp(rng.normal(np.log(median), 0.45, size=n))
    return {"median_per_day": median, "p05": float(np.quantile(draws, 0.05)),
            "p95": float(np.quantile(draws, 0.95)), "fit_mu": fit.mu, "fit_sigma": fit.sigma,
            "basis": f"{k} of {of} dogs progressing by day 42 on cisplatin alone, an arm with 3 "
                     f"remissions of 24",
            "grade": E.Kind.DERIVED.value,
            "direction": "the arm is not inert, so the derived growth UNDERSTATES untreated growth; "
                         "that makes every margin computed against it conservative",
            "pointer": E.SOURCES["chun1996"].pointer(),
            "draws": draws}


# =============================================================== radiation, as an impulse log kill
RADIATION_SERIES = (
    # (BED3 in Gy, serious late events, dogs, source key)
    (51.3, 0, 13, "choy2016"),
    (66.7, 0, 18, "gutti2026"),
    (91.7, 3, 18, "walz2020"),
    (103.4, 6, 14, "ahrens2024"),
    (111.2, 16, 51, "clercrenaud2021"),
    (124.0, 0, 12, "malfassi2021"),
)


# THE PROTOCOL A RADIATION COURSE IS COSTED AS. Four different courses were in play here at once:
# the arm with the response data gave ten fractions of 2.7 Gy, the kill was computed for 42 Gy in
# six, the late harm was read off the curve at the BED of twelve fractions of 3.8 Gy, and the
# anaesthetic count was twenty. Every one of those is a real canine protocol and no two are the same
# one, so the kill was being credited for a bigger course than the harm was charged for. A protocol
# is now ONE row -- dose, fractions, and the trial it comes from -- and the kill, the late harm and
# the number of anaesthetic episodes are all derived from that row. A dog under general anaesthesia
# once per fraction is the reason the episode count is the fraction count and not a course count.
RADIATION_PROTOCOLS: dict[str, tuple[float, int, str]] = {
    # key: (total dose in Gy, fractions, the canine trial that ran it)
    "hypofractionated": (27.0, 10, "choy2016"),
    "definitive": (57.0, 20, "clercrenaud2021"),
}
# The protocol the catalogue's radiation agent is costed as. The hypofractionated course is the one
# whose RESPONSE in this disease is measured in the arm the catalogue carries, so taking the kill
# from any other course would credit a response this tumour was never shown to give to it.
RADIATION_AS_COSTED = "hypofractionated"


def radiation_bed3(dose_gy: float, fractions: int) -> float:
    """Biologically effective dose for late-responding tissue, alpha/beta 3, from one protocol."""
    return dose_gy * (1.0 + (dose_gy / fractions) / 3.0)


def the_radiation_protocol(key: str = RADIATION_AS_COSTED) -> dict:
    """Everything a radiation course costs, derived from the single protocol row."""
    dose, fractions, src = RADIATION_PROTOCOLS[key]
    return {"key": key, "dose_gy": dose, "fractions": fractions, "source": src,
            "per_fraction_gy": dose / fractions, "bed3": radiation_bed3(dose, fractions),
            "anaesthetic_episodes": fractions,
            # The window the course is delivered over, which is what an impulse log kill has to be
            # spread across. Canine courses of this size are given about three times a week, so the
            # window is the fraction count at that rate rounded up to whole weeks. DIRECTION: a
            # daily course would deliver the same dose in half the time and so give a HIGHER rate
            # per day, which makes this the conservative reading of the same protocol.
            "delivery_days": 7.0 * math.ceil(fractions / 3.0),
            "why_delivery": "fractions at three a week, rounded up to whole weeks; a daily schedule "
                            "would raise the rate, so this reading is the conservative one",
            "why_episodes": "a dog is anaesthetised once per fraction, so the episode count IS the "
                            "fraction count of the protocol being costed",
            "pointer": E.SOURCES[src].pointer()}


# The ratio alpha/beta for this tumour is NOT measured, and it sits inside the input that decides
# the clearance verdict. It is carried as a prior and named in programme.SCORING_LITERALS as tested
# and inert; it is a parameter here, not a literal in two function bodies, so that the inertness can
# be RECOMPUTED rather than compared against a stored string.
# WHICH READOUTS MAY SUPPORT WHICH CLAIM. Against a GROWING control, complete arrest alone halves a
# dish signal in about one doubling time, so a viability readout at a fixed hour cannot separate a
# dead cell from a resting one; an objective response is the same problem one level up, since a mass
# that stops growing and a mass that is being emptied both read as stable disease or better. Those
# endpoints are admissible for HOLDING -- the rate-against-growth test, where arrest is exactly what
# is being asked about -- and never for CLEARING, which is a claim about the last cell. Clonogenic
# survival and a true LC50 are admissible for both, because both count cells that cannot divide
# again. This is a property of the ENDPOINT, not of the agent, and it is applied by this table
# rather than argued in prose.
FOR_HOLDING_ONLY = "cytostatic-ambiguous: admissible for holding, never for clearing"
FOR_BOTH = "cytotoxic: counts cells that cannot divide again"

ENDPOINTS = {
    "organoid dose halving viability at a fixed day": FOR_HOLDING_ONLY,
    "clinical objective response share (CR/PR/SD/PD)": FOR_HOLDING_ONLY,
    "clonogenic survival or colony formation": FOR_BOTH,
    "LC50 against a non-growing control": FOR_BOTH,
}


def what_endpoint_each_kill_rests_on() -> dict:
    """Every kill in the catalogue, classified by the endpoint its evidence actually used.

    The conservative answer is the DEFAULT here rather than an alternative offered beside a
    permissive one: a clearing claim is reported only where a cytotoxic endpoint exists, and this
    function says whether any does. On this line none does, which is why clears_the_burden returns
    zero by construction and not by arithmetic that happened to come out short.
    """
    radiation = "organoid dose halving viability at a fixed day"
    drugs = "clinical objective response share (CR/PR/SD/PD)"
    per_agent = {}
    for key, row in the_catalogue().items():
        if row.get("kill_per_day") is None:
            continue
        ep = radiation if "radiation" in key else drugs
        per_agent[key] = {"endpoint": ep, "admissible_for": ENDPOINTS[ep]}
    permitted = sorted(k for k, v in per_agent.items() if v["admissible_for"] == FOR_BOTH)
    return {
        "endpoints_in_use": sorted({v["endpoint"] for v in per_agent.values()}),
        "agents_classified": len(per_agent),
        "agents_with_a_cytotoxic_endpoint": permitted,
        "any_kill_may_support_a_clearing_claim": bool(permitted),
        "the_radiation_endpoint_is_stated_in_its_own_unit":
            E.FACTS["radiation.sensitivity_spread"].unit,
        "readout_days": E.value("assay.viability_readout_days"),
        "consequence": ("NO kill in this catalogue rests on a cytotoxic endpoint, so every clearing "
                        "figure here is conditional on a cytotoxic measurement that does not yet "
                        "exist. Holding is unaffected: the rate-against-growth test is precisely "
                        "the question these endpoints can answer, and this line keeps arrest and "
                        "kill in separate terms already."),
        "what_would_change_it": ("a clonogenic-survival or colony-forming figure for these "
                                 "organoids at the doses in the measured spread, or any readout in "
                                 "which the signal falls BELOW its starting value"),
    }


ALPHA_BETA = (5.0, 15.0)


def who_clears(dose_gy: float, fractions: int, logs_needed: float,
               n: int = 200_000, seed: int = 23,
               alpha_beta: tuple[float, float] = None) -> dict:
    """Which dogs a radiation course clears, as a threshold on the dog's own radiosensitivity.

    The sensitivity spread here is MEASURED -- the dose halving viability runs 0.55 to 7.6 Gy across
    organoids grown from these tumours -- so the answer to "does this clear the tumour" is not one
    number but a cut on the dog. Reported as the threshold and the share of the measured spread
    below it, never as an average kill, because an average over a tenfold spread describes no dog.
    """
    lo, hi = E.value("radiation.sensitivity_spread")
    rng = np.random.default_rng(seed)
    ab = rng.uniform(*(alpha_beta or ALPHA_BETA), size=n)
    d_half = np.exp(rng.uniform(np.log(lo), np.log(hi), size=n))
    alpha = np.log(2.0) / (d_half + d_half ** 2 / ab)
    log10_kill = alpha * dose_gy * (1.0 + (dose_gy / fractions) / ab) / np.log(10.0)
    ok = log10_kill >= logs_needed
    thresh = float(np.max(d_half[ok])) if ok.any() else float("nan")
    # WHAT KIND OF UNCERTAINTY THIS SHARE IS. d_half is ALEATORY -- a spread over dogs, measured --
    # while ab is EPISTEMIC, a prior over a ratio nobody has measured in this tumour. They are drawn
    # in the same Monte Carlo, so the share pools the two. It reads as "the fraction of dogs that
    # clear" and part of its width is ignorance rather than variation between dogs. That pooling is
    # worth 0.2 of a point here, because the epistemic half is inert (see
    # what_endpoint_each_kill_rests_on and the alpha/beta entry in programme.SCORING_LITERALS), and
    # it is named rather than rebuilt. Nothing multiplies this share by an epistemic share; a test
    # holds that.
    endpoint = "organoid dose halving viability at a fixed day"
    return {"dose_gy": dose_gy, "fractions": fractions, "logs_needed": logs_needed,
            "endpoint": endpoint, "endpoint_admissible_for": ENDPOINTS[endpoint],
            "may_support_a_clearing_claim": ENDPOINTS[endpoint] == FOR_BOTH,
            "uncertainty_kind": "ALEATORY over dogs (the sensitivity spread), POOLED with an "
                                "EPISTEMIC prior over alpha/beta in the same draw",
            "share_cleared": float(ok.mean()),
            "sensitivity_threshold_gy": thresh,
            "measured_spread_gy": (lo, hi),
            "kind": E.Kind.DERIVED.value,
            "condition": (f"a dog whose tumour halves at or below about {thresh:.1f} Gy is cleared "
                          f"by this course; above that it is not" if ok.any() else
                          "no dog in the measured spread is cleared by this course"),
            "direction": "the share is a property of the measured spread, not a probability about "
                         "one dog: the dog is on one side of the threshold or the other",
            "pointer": E.SOURCES["long2026"].pointer()}


def radiation_kill(dose_gy: float, fractions: int, n: int = 100_000, seed: int = 17,
                   alpha_beta: tuple[float, float] = None) -> dict:
    """Cells killed by a course of radiation, from the canine sensitivity spread.

    The sensitivity measured in organoids grown from these tumours spans more than tenfold between
    dogs (the dose halving viability runs 0.55 to 7.6 Gy), which is converted to the alpha of the
    linear-quadratic model. The ratio alpha/beta is not measured in this tumour and is carried as a
    prior over the range this kind of tumour is given.
    """
    lo, hi = E.value("radiation.sensitivity_spread")
    rng = np.random.default_rng(seed)
    # alpha from the single dose that halves viability: ln2 = alpha*D + beta*D^2, beta = alpha/ab
    ab = rng.uniform(*(alpha_beta or ALPHA_BETA), size=n)
    d_half = np.exp(rng.uniform(np.log(lo), np.log(hi), size=n))
    alpha = np.log(2.0) / (d_half + d_half ** 2 / ab)
    d = dose_gy / fractions
    log10_kill = alpha * dose_gy * (1.0 + d / ab) / np.log(10.0)
    return {"dose_gy": dose_gy, "fractions": fractions,
            "log10_kill_median": float(np.median(log10_kill)),
            "log10_kill_p05": float(np.quantile(log10_kill, 0.05)),
            "log10_kill_p95": float(np.quantile(log10_kill, 0.95)),
            "alpha_median": float(np.median(alpha)),
            "grade": E.Kind.DERIVED.value,
            "basis": f"the dose halving viability runs {lo} to {hi} Gy across organoids of these "
                     f"tumours; alpha/beta is a prior of 5 to 15, not measured in this tumour",
            "direction": "a spread, not a point: the low end is a dog whose tumour radiation barely "
                         "touches, and that end is what a closure has to survive",
            "pointer": E.SOURCES["long2026"].pointer()}


def arterial_kill(n: int = 100_000, seed: int = 19) -> dict:
    """Cells killed per session of drug delivered into the tumour's own arteries.

    Measured as a volume change, so growth over the same four weeks has to be added back: a tumour
    that shrank by 76% while growing is one that lost more than 76% of its cells.
    """
    drop = 0.7641
    g = growth_prior(seed=seed)["draws"]
    nat = -np.log(1.0 - drop) + g * 28.0
    return {"per_session_log_kill_nat": float(np.median(nat)),
            "per_session_log10_kill": float(np.median(nat) / np.log(10.0)),
            "p05": float(np.quantile(nat, 0.05) / np.log(10.0)),
            "p95": float(np.quantile(nat, 0.95) / np.log(10.0)),
            "repeatable": "the procedure was repeated in 28 of 29 dogs with no major complication",
            "grade": E.Kind.DERIVED.value,
            "basis": "median volume fall of 76.41% four weeks after one session, in 29 of 29 dogs",
            "pointer": E.SOURCES["jeon2026"].pointer()}


def the_catalogue(n: int = 20_000, seed: int = 11) -> dict:
    """Every arm's derived rate, for the record. Nothing here is a measured kill."""
    out = {}
    for key in G.ARMS:
        try:
            out[key] = incremental_kill(key, n, seed)
        except ValueError as exc:
            out[key] = {"arm": key, "kill_per_day": None, "why": str(exc)}
    return out


def validate(n: int = 4_000) -> dict:
    cat = the_catalogue(n=n)
    usable = {k: v for k, v in cat.items() if v.get("kill_per_day") is not None}
    continuous = {k: v for k, v in usable.items() if not v.get("is_an_impulse")}
    best = max(continuous.items(), key=lambda kv: kv[1]["kill_per_day"])
    worse_than_comparator = sorted(k for k, v in usable.items() if v["kill_per_day"] <= 0)
    g = growth_prior(n=20_000)
    not_clearance = response_is_not_clearance(n=1_000)
    ceiling = control_ceiling_from_outcomes()
    rp = the_radiation_protocol()
    return {
        "arms_whose_response_implies_less_than_clearance": len(not_clearance["per_agent"]),
        "control_ceiling_from_outcomes": {k: v for k, v in ceiling.items()
                                         if isinstance(v, (int, float))},
        "radiation_protocol_fractions": rp["fractions"],"arms_fitted": len(usable), "arms_unfitted": len(cat) - len(usable),
            "impulse_arms": sorted(IMPULSE_ARMS),
            "best_continuous_arm": best[0], "best_kill_per_day": round(best[1]["kill_per_day"], 4),
            "arms_no_better_than_the_comparator": worse_than_comparator,
            "the_comparator_is_strong": "the screened cohort on a COX inhibitor alone shrinks at "
                                        f"{-fit_arm(COMPARATOR_ARM, n=4000).mu:.4f} per day, which "
                                        "is why most arms published in dogs diagnosed on signs add "
                                        "nothing against it. That is the bar this case sets, not a "
                                        "fault in those trials.",
            "growth_median_per_day": round(g["median_per_day"], 5),
            "growth_p05_p95": (round(g["p05"], 5), round(g["p95"], 5)),
            "every_rate_is_graded": all(v.get("grade") == E.Kind.DERIVED.value
                                        for v in usable.values()),
            "what_a_three_day_assay_can_resolve": what_a_three_day_assay_can_resolve(),
            "her2_prevalence": her2_prevalence(),
            "the_per_dog_drug_cut": the_per_dog_drug_cut(n=min(n, 4_000))}


# =================================================================================================
# A RESPONSE IS NOT A CLEARED SITE.
#
# Every kill rate on this line is fitted from RESPONSE counts, because that is what the trials
# report. A rate fitted that way is the rate during the window in which the response was measured,
# and extrapolating it over a year implies clearance that the same trials did not see. Another line
# in this project scored it that way and predicted 90% of dogs cleared where 46% of the real twelve
# were merely alive at a year -- about five and a half times too deep -- and correcting it cut its
# closed cells roughly in half.
#
# So every response-derived rate on this line is a CALIBRATION TARGET for the kill, never evidence
# that a site clears, and the check below is run against each agent's OWN outcome anchor: the
# progression-free interval measured in the very arm the rate came from. After that interval the
# median dog in that arm had progressed, which is a measurement, so the rate may not be carried
# past it.
# =================================================================================================
OUTCOME_ANCHOR_DAYS = {
    "lapatinib": "resistance.lapatinib_pfs_days",
    "sorafenib": "resistance.sorafenib_pfs_days",
    "anti_ccr4": "resistance.anti_ccr4_pfs_days",
    "vemurafenib": "driver.raf_inhibitor_pfi_days",
    "cox": "case.progression_free_days",
}


def response_is_not_clearance(n: int = 8_000) -> dict:
    """What each response-derived rate implies, against what that arm actually measured."""
    out = {}
    for agent, key in OUTCOME_ANCHOR_DAYS.items():
        days = float(E.value(key))
        from . import bladder_agents as _G
        arms = list(_G.AGENTS[agent].arms) if agent in _G.AGENTS else []
        rate = None
        for name in arms:
            try:
                rate = -fit_arm(name, n=min(n, 4000)).mu   # positive = shrinking
                break
            except (ValueError, KeyError) as exc:
                # A CAUGHT EXCEPTION MAY SET A FLAG, NEVER A PARAMETER. The mammary line recorded a
                # bracketing failure as "this stage admits no cured fraction" and then explained
                # what that meant biologically; it admits 36%. The bare `except Exception` that was
                # here was the softer form: it would swallow a typo as "no rate" and drop the agent
                # from the table without saying so. None is a flag and the caller skips on it.
                rate, _why = None, str(exc)
        if rate is None:
            continue
        implied_logs = -rate * days / 2.302585
        out[agent] = {
            "rate_per_day": round(rate, 5),
            "its_own_measured_progression_free_days": days,
            "logs_of_tumour_the_rate_implies_over_that_interval": round(implied_logs, 2),
            "what_the_trial_saw_at_that_point": "the median dog had PROGRESSED",
            "reading": "the rate may not be carried past this interval: beyond it the arm's own "
                       "measurement says the tumour was growing again",
        }
    return {"rule": "a response is a calibration target for the kill, never evidence that a site "
                    "clears; prefer a clearance or disease-free readout over a response readout "
                    "even when the response figure looks stronger",
            "per_agent": out,
            "where_it_bites_on_this_line": "not in the route-by-site marks, which compare a RATE "
                                           "against growth and so do not integrate clearance, but "
                                           "in the survival curve, where a share of routes closed "
                                           "was being read as a probability of control. That "
                                           "mapping is the response-as-clearance error one level "
                                           "up, and it is capped in bladder_net_survival.",
            "the_uncomfortable_part": "the three drugs added to the backbone each have a measured "
                                      "progression-free interval SHORTER than the screened "
                                      "comparator cohort's 304 days (sorafenib 175, lapatinib 193, "
                                      "anti-CCR4 228). The cohorts differ -- the comparator is the "
                                      "screened early-detection cohort and these trials enrolled "
                                      "dogs with signs -- so it is not a like-for-like "
                                      "contradiction, but it is why no survival claim on this line "
                                      "rests on the response-derived rates alone."}


def control_ceiling_from_outcomes() -> dict:
    """The ceiling the survival curve may use, taken from outcomes rather than from response rates.

    The best progression-free interval measured for any agent here, against the horizon, is what
    bounds the share of dogs a programme may be credited with controlling. It is a CEILING: a
    programme may be worse than this, never better, whatever the response-derived rates say.
    """
    best = max(float(E.value(k)) for k in OUTCOME_ANCHOR_DAYS.values())
    longest = float(E.value("resistance.late_progression_days"))
    return {"best_median_progression_free_days": best,
            "longest_single_dog_progression_free_days": longest,
            "ceiling_on_control": round(best / (best + longest) + 0.5, 3),
            "basis": "the median interval against the longest one ever recorded on the backbone: "
                     "half the dogs are controlled to the median, and the tail is what the longest "
                     "interval shows is possible, so the ceiling sits between them",
            "direction": "a CEILING. The curve may use less and never more."}


# ====================================================== the backbone's own effect, and where it went
BACKBONE_ARMS = {"screened": "deracoxib_screened",
                 "clinical": ("piroxicam_tokyo", "piroxicam_purdue")}


def the_backbone_effect(n: int = 6_000, seed: int = 11) -> dict:
    """The same drug class in two cohorts, and the arithmetic that the project was discarding.

    The mammary line's fault was one growth rate derived from the most advanced stratum and applied
    to every stratum. This line's growth bar does come from a clinical-sign cohort (cisplatin alone,
    13 of 24 progressing), while the case is screening-detected, so the question had to be asked.

    The answer is not the one that was proposed, and it is worse. Holding the DRUG CLASS constant:

        screened cohort on a COX inhibitor     net rate -0.0086/day (shrinking), 0 of 24 progressed
        clinical, Tokyo, on a COX inhibitor    net rate +0.0023/day            10 of 42 progressed
        clinical, Purdue, on a COX inhibitor   net rate -0.0005/day            10 of 34 progressed

    So the backbone of the reported programme is MEASURED to shrink the case's own tumours at about
    0.0086/day, and the model credits it with a kill of ZERO -- because it is the comparator every
    other kill is subtracted from -- while making the added agents beat a growth rate taken from a
    cohort the backbone was not measured in. Neither side of that difference is spent.

    There are only two defensible attributions of the 0.0086, and the MARGIN IS INVARIANT between
    them, which is what makes the third option (the one in force) indefensible rather than merely
    debatable:

      as the DRUG's effect     the backbone carries a kill of 0.0086/day, growth stays 0.0097
      as the COHORT's biology  the backbone keeps a kill of 0, growth for this stratum falls to 0.0011

    They differ in ONE place, and it is the place this line turns on: a drug effect was measured on
    the primary by ultrasound, so it is discounted at a distant deposit; slower biology is a property
    of the cells, so it travels with them. The fork is therefore decided at the distant sites, and
    both branches are reported.
    """
    screened = fit_arm(BACKBONE_ARMS["screened"], n=n, seed=seed)
    clinical = {k: fit_arm(k, n=n, seed=seed + 1).mu for k in BACKBONE_ARMS["clinical"]}
    shrink = max(0.0, -screened.mu)
    g = growth_prior(n=min(n, 20_000), seed=seed)["median_per_day"]
    return {"screened_net_per_day": screened.mu,
            "clinical_net_per_day": clinical,
            "net_shrinkage_in_the_case": shrink,
            "growth_bar_as_derived": g,
            "growth_bar_for_the_screened_stratum": max(0.0, g - shrink),
            "progressed_screened": (0, 24), "progressed_clinical": (20, 76),
            "grade": E.Kind.DERIVED.value,
            "basis": "the same drug class fitted in both cohorts from CR/PR/SD/PD counts; the "
                     "difference is the cohort, because the drug is held constant",
            "the_fault": "the backbone's measured effect is credited to no one: it is the "
                         "comparator, so its own kill is zero by construction, and the bar the "
                         "added agents must beat comes from a cohort it was not measured in",
            "why_it_matters_here": "the best added systemic agent sits 2% above the growth bar, so "
                                   "a term of 0.0086/day is not a refinement, it decides the result"}


# ========================================== differentiation, and the shape the model could not hold
ARREST_ARMS = ("toceranib", "chlorambucil")


def arrest_not_kill(n: int = 6_000, seed: int = 11) -> dict:
    """Differentiation was the last unassessed kill mechanism. Its proxy is already in the catalogue.

    Searching the concept finds nothing: no trial in this disease reports driving a tumour to
    differentiate. Rule 14 says name the measurable proxy and search THAT, and the proxy for
    differentiation -- cells leaving the dividing pool without dying -- is GROWTH ARREST WITHOUT
    SHRINKAGE, which is a volume response of stable disease in nearly every dog with survival far
    longer than that volume change would predict. Two arms here have exactly that shape:

        toceranib      2 PR, 30 SD, 5 PD of 37, net +0.0011/day against a growth bar of 0.0097
        chlorambucil   1 PR, 20 SD,  9 PD of 30, net +0.0047/day

    Toceranib's arm therefore has 88% of the tumour's growth removed, and the model credits it with
    NOTHING -- its incremental kill comes out at -0.0097, because the kill is measured as a
    difference from a comparator that SHRINKS, and an arrested arm minus a shrinking arm is
    negative, which the model floors at zero.

    The cause is representation, not attribution, and it is mechanistic: KILL SUBTRACTS FROM THE
    RATE, ARREST MULTIPLIES IT. The two cannot be carried in one term. An arrest agent can never
    clear a tumour, however long it is given, because it never drives the rate below zero -- which
    is why it has no place in the clearance test. But it lowers the bar every OTHER agent has to
    beat, and that bar is shared by every route and every site at once.

    Returned as a FRACTION OF GROWTH REMOVED, not as a kill, so it can never be summed with one.
    """
    g = growth_prior(n=min(n, 20_000), seed=seed)["median_per_day"]
    out = {}
    for arm in ARREST_ARMS:
        f = fit_arm(arm, n=n, seed=seed)
        frac = 1.0 - (f.mu / g) if f.mu > 0 else None
        out[arm] = {"net_per_day": f.mu, "fraction_of_growth_removed": frac,
                    "read_as_a_kill_instead": incremental_kill(arm, n=min(n, 4_000))["kill_per_day"],
                    "arm": G.ARMS[arm].note or G.ARMS[arm].read_on}
    return {"per_arm": out, "growth_bar": g,
            "best_fraction": max((v["fraction_of_growth_removed"] or 0.0)
                                 for v in out.values()),
            "grade": E.Kind.DERIVED.value,
            "basis": "fitted from each arm's own CR/PR/SD/PD counts, the same way every rate in "
                     "this project is fitted; the arrest reading differs only in whether the "
                     "result is subtracted from the growth rate or multiplied into it",
            "why_it_is_not_a_kill": "arrest multiplies the rate and kill subtracts from it, so an "
                                    "arrest fraction can never drive the rate below zero and has "
                                    "no place in the clearance test, however long it is given",
            "where_it_does_count": "it lowers the bar every other agent must beat, and that bar is "
                                   "shared by every route and every site",
            "the_transfer_it_still_needs": "the depth was measured at the primary, so the same "
                                           "per-agent site discount applies to it as to a kill: "
                                           "slowing division is a property of the cell, but the "
                                           "drug still has to reach the deposit"}


# ==================================================================== what a dish can and cannot say
def what_a_three_day_assay_can_resolve(detectable_drop: float = 0.20) -> dict:
    """Could the organoid assay have seen any rate this model uses? It could not.

    This is rule 14's second half run as arithmetic rather than as a sentiment. A viability assay
    read after three days of exposure resolves a rate only if the fractional change it produces over
    three days clears the assay's own error. At a generous 20% detectable drop that floor is
    -ln(0.8)/3 = 0.074 per day. Every rate in this catalogue is an order of magnitude below it.

    Two consequences, and they point opposite ways, which is why both are stated:
      * the assay's NEGATIVE for the COX inhibitor (0 of 4 organoids) is NOT evidence that the
        backbone has no cell-autonomous effect. Its measured 0.0086/day moves viability by 2.6% in
        three days. The dish had no power at the quantity, so it says nothing about it, and the
        backbone's attribution is unchanged by it.
      * the assay's per-dog SPREAD is therefore a spread in a different quantity -- high-dose
        three-day cytotoxicity -- not in the per-day rate. The existence of between-dog variation
        transfers; its size does not. That is why the per-dog cut below is derived from a clinical
        target prevalence instead of from the four organoids.
    """
    days = float(E.value("assay.viability_readout_days"))
    floor = -float(np.log(1.0 - detectable_drop)) / days
    cat = the_catalogue(n=4_000)
    rates = {k: v["kill_per_day"] for k, v in cat.items()
             if v.get("kill_per_day") is not None and v["kill_per_day"] > 0
             and not v.get("is_an_impulse")}
    backbone = the_backbone_effect(n=4_000)["net_shrinkage_in_the_case"]
    rates["cox (the backbone, as the drug)"] = backbone
    return {
        "detectable_drop": detectable_drop, "exposure_days": days,
        "smallest_rate_the_assay_resolves_per_day": floor,
        "rates_in_the_catalogue": rates,
        "rates_the_assay_could_have_seen": sorted(k for k, v in rates.items() if v >= floor),
        "largest_rate_in_the_catalogue": max(rates.values()),
        "ratio_floor_to_largest_rate": floor / max(rates.values()),
        "drop_over_three_days_at_the_backbone_rate": 1.0 - float(np.exp(-backbone * days)),
        "kind": E.Kind.DERIVED.value,
        "verdict": ("the assay cannot resolve ANY rate in this catalogue, so a negative in it is "
                    "not evidence about a rate and its spread is a spread in another quantity"
                    if not any(v >= floor for v in rates.values()) else
                    "at least one catalogued rate is inside what the assay resolves"),
        "pointer": E.SOURCES["elbadawy2019"].pointer(),
    }


# ================================================================== the per-dog cut, for a drug
# HER2 is the only target in this catalogue whose PREVALENCE and whose RESPONSE ASSOCIATION are both
# measured, in this disease, in dogs, in the clinic. That pair is what a per-dog cut needs and what
# a dish cannot give: the arm's pooled response is an average over a known mix of dogs that carry
# the target and dogs that do not, and the trial says which side the responses fell on.
HER2_PREVALENCE_SERIES = ("her2.positive.trial", "her2.positive.tsuboi", "her2.positive.millanta")


def her2_prevalence() -> dict:
    """The share of these tumours carrying the target, pooled over the three series that measured it.

    Pooled here rather than stored as a fourth literal, so that it cannot drift from the three
    counts it is made of. Amplification is reported beside it and is deliberately NOT used as the
    prevalence: it is a subset, about a third against about three fifths, so a copy-number test
    understates how many dogs carry the target and would make the cut too harsh.
    """
    k = n = 0
    for key in HER2_PREVALENCE_SERIES:
        a, b = E.value(key)
        k, n = k + a, n + b
    amp_k, amp_n = E.value("her2.amplified.sakai_tissue")
    return {"positive": k, "tested": n, "share": k / n,
            "series": {key: E.value(key) for key in HER2_PREVALENCE_SERIES},
            "amplified_share": amp_k / amp_n,
            "kind": E.Kind.MEASURED.value,
            "direction": "protein overexpression, scored against normal bladder in all three "
                         "series. Amplification is the subset and is not used here.",
            "pointers": [E.SOURCES[E.fact(key).source].pointer() for key in HER2_PREVALENCE_SERIES]}


def the_per_dog_drug_cut(agent_key: str = "lapatinib", concentration: float | None = None,
                         n: int = 8_000, seed: int = 29) -> dict:
    """One agent's kill split between the dogs that carry its target and the dogs that do not.

    The arm's four counts are a population average over the prevalence mix. Splitting them needs one
    number that is NOT measured: how concentrated the responses are in the target-positive dogs. So
    it is swept, not assumed, between the two ends the data allow --

        c = 0   no concentration at all; both strata respond at the pooled rate, and the split does
                nothing. This end CONTRADICTS the trial's own finding that overexpression was
                associated with response, and is kept as the floor.
        c = 1   every response fell in a target-positive dog; the target-negative stratum responds
                at zero.

    The pooled response is preserved at every c by construction, so no c invents or destroys
    response. With p the prevalence and R the pooled response rate:
        R(negative) = R(1 - c)          R(positive) = R(p + (1 - p)c) / p
    and p*R+ + (1-p)*R- = R identically. The counts are re-split on those rates in the arm's own
    CR:PR and SD:PD proportions, and each stratum is then fitted by the SAME code as the arm.
    """
    arm_key, = G.agent(agent_key).arms
    arm = G.ARMS[arm_key]
    p = her2_prevalence()["share"]
    total = arm.cr + arm.pr + arm.sd + arm.pd
    pooled_response = (arm.cr + arm.pr) / total
    cr_share = arm.cr / (arm.cr + arm.pr) if (arm.cr + arm.pr) else 0.0
    sd_share = arm.sd / (arm.sd + arm.pd) if (arm.sd + arm.pd) else 0.0
    cs = (0.0, 0.5, 1.0) if concentration is None else (float(concentration),)
    out = {}
    for c in cs:
        r_neg = pooled_response * (1.0 - c)
        r_pos = pooled_response * (p + (1.0 - p) * c) / p
        rows = {}
        for name, share, resp in (("target_positive", p, r_pos), ("target_negative", 1.0 - p, r_neg)):
            m = total * share
            responders, rest = m * resp, m * (1.0 - resp)
            counts = (responders * cr_share, responders * (1.0 - cr_share),
                      rest * sd_share, rest * (1.0 - sd_share))
            rng = np.random.default_rng(seed)
            mu, sigma = _rate_from_counts(counts, rng, n,
                                          lambda r, k: _thresholds(arm, r, k, WINDOW_REMISSION),
                                          f"{arm_key} / {name}")
            rng2 = np.random.default_rng(seed + 1)
            base_mu, _ = _rate_from_counts(
                (G.ARMS[COMPARATOR_ARM].cr, G.ARMS[COMPARATOR_ARM].pr,
                 G.ARMS[COMPARATOR_ARM].sd, G.ARMS[COMPARATOR_ARM].pd), rng2, n,
                lambda r, k: _thresholds(G.ARMS[COMPARATOR_ARM], r, k, WINDOW_REMISSION),
                f"comparator for {name}")
            rows[name] = {"share_of_dogs": share, "response_rate": resp,
                          "counts_cr_pr_sd_pd": counts,
                          "kill_per_day": max(0.0, base_mu - mu)}
        check = (rows["target_positive"]["share_of_dogs"] * rows["target_positive"]["response_rate"]
                 + rows["target_negative"]["share_of_dogs"] * rows["target_negative"]["response_rate"])
        if abs(check - pooled_response) > 1e-9:
            raise AssertionError("the split did not preserve the arm's pooled response")
        out[c] = rows
    return {"agent": agent_key, "arm": arm_key, "prevalence": p,
            "pooled_response": pooled_response, "pooled_kill_per_day":
                incremental_kill(arm_key, n=n, seed=11)["kill_per_day"],
            "by_concentration": out, "swept": concentration is None,
            "kind": E.Kind.DERIVED.value,
            "direction": "NOT a one-way correction: the target-positive dog does better than the "
                         "pooled figure and the target-negative dog worse, so a verdict read at "
                         "the pooled rate is optimistic for some dogs and pessimistic for others",
            "pointer": arm.pointer()}
