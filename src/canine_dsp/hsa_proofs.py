"""EVERY VERDICT ON THIS LINE AS A PROPOSITION: premises, the inequality, where it fails.

Wes, 2027-01-01: "for the computational side, what I'm looking for is as if you are proving a math
theorem - don't necessarily need all the data although it would help."

So each row is stated as: PREMISES (with where each comes from and its grade), the INEQUALITY the
closure reduces to, and then either a proof that it holds or fails for EVERY admissible value of the
unknowns, or the exact failure region as an inequality in the parameters. The Monte Carlo shares in
hsa_reapproach stay underneath as robustness; they are not the verdict.

Notation. N0 cells in a deposit at the operation; g its growth per day; a kill k per day is written
as a multiple kappa of growth (k = kappa g). Closed means N < 1 at some time inside the course.
Each function below RETURNS the numbers its proposition states, computed from the premises.
"""

from __future__ import annotations

import math

import numpy as np

from . import hsa_brain_prophylaxis as BP
from . import hsa_horizon as H
from . import hsa_reapproach as R

LN10 = math.log(10.0)
BRAIN_TOLERANCE_BED = 120.0      # CLASS ASSUMPTION (hsa_reapproach.radiation_fractionation_ceiling)
BRAIN_ALPHA_BETA = 2.0           # Gy, late-responding brain; class value
OCCULT_LOGS = math.log10(R.OCCULT_CEILING_CELLS)     # a BOUND (scan limit), not a measured burden
GROWTH_ADMISSIBLE = (0.018, 0.143)   # per day; the range this line's record says the data allow
STRATUM_GROWTH = {"slow": 0.0287, "band": 0.0505, "fast": 0.102}


# ---------------------------------------------------------------------------------------------
# P1. NO FRACTIONATION OF WHOLE-BRAIN RADIATION REACHES THE OCCULT BOUND
# ---------------------------------------------------------------------------------------------
def p1_radiation_ceiling() -> dict:
    lq = BP.linear_quadratic()
    a, b = lq["alpha_per_Gy"], lq["beta_per_Gy2"]
    sup = BRAIN_ALPHA_BETA * BRAIN_TOLERANCE_BED * b / LN10
    d1 = (-1 + math.sqrt(1 + 4 * BRAIN_TOLERANCE_BED / BRAIN_ALPHA_BETA)) / (2 / BRAIN_ALPHA_BETA)
    best = (a * d1 + b * d1 ** 2) / LN10
    return {
        "premises": {
            "1": "tumour kill is linear-quadratic: logs = n(alpha d + beta d^2)/ln10. alpha, beta "
                 "from the clonogenic curve of a canine line of this tumour (Maeda 2016, PMID "
                 "27257868), used beyond its measured 5 Gy: EXTRAPOLATED.",
            "2": "the brain tolerates n d (1 + d/2) <= 120. CLASS ASSUMPTION.",
            "3": "tumour alpha/beta (%.3f Gy) is below the brain's (2 Gy)." % (a / b),
        },
        "statement": "for EVERY number of fractions n and dose d inside premise 2, "
                     "logs < 2 x 120 x beta / ln10.",
        "proof": "write D = n d and Q = n d^2. Kill = alpha D + beta Q and premise 2 is "
                 "D + Q/2 <= 120, so Q <= 2(120 - D) and kill <= 240 beta - (2 beta - alpha) D. "
                 "By premise 3 the bracket is positive and D > 0, so kill < 240 beta. The bound "
                 "does not contain alpha, n or d.",
        "supremum_logs": round(sup, 3),
        "best_real_schedule_single_fraction_logs": round(best, 3),
        "needed_for_the_whole_occult_range_logs": OCCULT_LOGS,
        "holds_for": "every fractionation. It moves only with beta and the tolerance: the bound "
                     "reaches 6 logs only if beta x tolerance is %.2f times larger." % (OCCULT_LOGS / sup),
        "needs_data": "only beta and the tolerance; nothing else enters.",
    }


# ---------------------------------------------------------------------------------------------
# P2. THE BRAIN DEPOSIT: WHAT CLOSURE REDUCES TO, AND THE EXACT FAILURE REGION
# ---------------------------------------------------------------------------------------------
def brain_limit_logs(L: float, g: float, kappa: float, T: float = R.RT_DAY,
                     A: float = H.RECOMMENDED.activator_weeks * 7.0) -> float:
    """log10 of the largest deposit taken to zero: the closed form of hsa_reapproach._deposit_limit
    for one constant kill kappa g over [0, A] and a radiation pulse of L logs at day T."""
    if kappa <= 1.0:
        return L - (1.0 - kappa) * g * T / LN10
    return L + (kappa - 1.0) * g * A / LN10


def p2_brain_deposit() -> dict:
    L = BP.depth_by_scheme()["30 Gy in 5"]["logs_removed_central"]
    A = H.RECOMMENDED.activator_weeks * 7.0
    rows = {}
    for s, g in STRATUM_GROWTH.items():
        rows[s] = {
            "in_hand_closes_log10_N0_up_to": round(brain_limit_logs(L, g, 0.0), 3),
            "cells": int(10 ** brain_limit_logs(L, g, 0.0)),
            "kappa_needed_for_every_occult_deposit": round(1 + (OCCULT_LOGS - L) * LN10 / (g * A), 3),
        }
    return {
        "premises": {
            "1": "a deposit grows at g and is N0 cells at the operation (no lag: unfavourable).",
            "2": "radiation removes L logs on day T = %g; by P1, L < %.2f whatever the schedule."
                 % (R.RT_DAY, p1_radiation_ceiling()["supremum_logs"]),
            "3": "the only kills that can act in brain are the activator (share r of its body kill "
                 "m arriving) and, for a deposit a T cell can read, the vaccine v. As a multiple of "
                 "growth: kappa = (r m + [readable] v) (g_ref/g)^(1 - phi).",
        },
        "inequality": "closed  <=>  log10 N0 <= L - (1 - kappa) g T / ln10        if kappa <= 1\n"
                      "closed  <=>  log10 N0 <= L + (kappa - 1) g A / ln10        if kappa > 1",
        "failure_region": "kappa <= 1 and log10 N0 > L - (1 - kappa) g T / ln10. Inside it NOTHING "
                          "else matters: not the course length, not the vaccine schedule, not phi "
                          "except through kappa.",
        "theorem_a": "a deposit a T cell cannot read, with no activator in brain (kappa = 0), of "
                     "10^3.75 cells or more, is OPEN for every fractionation, every growth rate and "
                     "every course length. Proof: kappa = 0 gives log10 N0 <= L - gT/ln10 < L < 3.75.",
        "theorem_b": "every occult deposit closes <=> kappa >= 1 + (6 - L) ln10 / (g A). At "
                     "phi = 1 an unreadable deposit has kappa = r m, so this needs r m above the "
                     "value below; where that exceeds m it cannot be met at any reach.",
        "by_stratum": rows,
        "needs_data": "theorem a needs none beyond P1. Theorem b turns on r and phi, neither "
                      "measured: it is an exact region, not a proof either way.",
    }


# ---------------------------------------------------------------------------------------------
# P3. THE SENSITISED COURSE (FORWARD): EXACT REGION, AND A PROOF FOR THE p53-INTACT CLONE
# ---------------------------------------------------------------------------------------------
def sensitiser_threshold(g: float, target_logs: float = OCCULT_LOGS, n: int = 5, d: float = 6.0) -> float:
    """Smallest effective enhancement S with n(alpha S d + beta S^2 d^2)/ln10 - gT/ln10 >= target."""
    lq = BP.linear_quadratic()
    a, b = lq["alpha_per_Gy"], lq["beta_per_Gy2"]
    qa, qb, qc = n * b * d * d, n * a * d, -(target_logs * LN10 + g * R.RT_DAY)
    return (-qb + math.sqrt(qb * qb - 4 * qa * qc)) / (2 * qa)


def p3_sensitised_radiation() -> dict:
    out = {}
    for s, g in STRATUM_GROWTH.items():
        st = sensitiser_threshold(g)
        out[s] = {
            "S_star": round(st, 3),
            "p53_lost__closed_for_every_share_f_in_[0.3,1]_iff_S_at_least": round(1 + (st - 1) / 0.3, 2),
            "p53_lost__at_the_weakest_measured_S_1.9_needs_f_at_least": round((st - 1) / 0.9, 3),
            "p53_intact__largest_admissible_S_eff": 1.2,
            "p53_intact__one_sensitiser": "OPEN for every admissible value (1.2 < %.2f)" % st,
            "p53_intact__both_stacked_largest_admissible": round(1.2 * 1.4, 2),
            "p53_intact__both_stacked_needs_f_x_(S-1)_at_least": round(st - 1, 3),
        }
    return {
        "premises": {
            "1": "a sensitiser multiplies the dose the tumour feels by S_eff = 1 + f (S - 1), f the "
                 "share of the effect reached at brain concentration, in [0.3, 1]. CLASS ASSUMPTION.",
            "2": "S in [1.9, 3.0] where the clone has lost p53 and [1.0, 1.2] where it has not "
                 "(colony assays read in full: Chen 2024, Durant 2018). TRANSFER from glioma lines.",
            "3": "the brain's own dose factor is at most 1.2 and the course stays 30 Gy in 5.",
            "4": "kappa <= 1 (nothing else in brain out-kills growth); otherwise P2 closes it first.",
        },
        "inequality": "every occult deposit closed  <=>  5 (6 alpha S_eff + 36 beta S_eff^2) / ln10 "
                      ">= 6 + g T / ln10  <=>  S_eff >= S*(g)",
        "failure_region": "f (S - 1) < S*(g) - 1.",
        "theorem_lost": "NOT closed for every admissible value: it fails in the corner of a weak "
                        "sensitiser poorly delivered, f (S - 1) < S* - 1. It IS closed for every f "
                        "once S is at or above the value below.",
        "theorem_intact": "a p53-intact clone is OPEN above the P2 size for every admissible value "
                          "of one sensitiser: S_eff <= 1.2 < S*. No data inside the range can change "
                          "it. Stacking two can close it only in the corner f (S_both - 1) >= S* - 1, "
                          "which needs near-full delivery AND near-multiplicative stacking.",
        "by_stratum": out,
        "survivability": "a separate conjunct: every organ's charge below one in three. The gut and "
                         "mouth charge is a class assumption at the class's tolerated dose; the "
                         "closure holds only where that charge is below the gate.",
    }


# ---------------------------------------------------------------------------------------------
# P4. A KILL BELOW GROWTH CLOSES NOTHING. P5. STARVING THE CELL CANNOT BE DOSED PAST ITS NEIGHBOURS
# ---------------------------------------------------------------------------------------------
P4_A_SLOWING_CLOSES_NOTHING = {
    "premise": "the agent's kill is kappa g with kappa < 1 for as long as it is given.",
    "statement": "N(t) = N0 exp((1 - kappa) g t) >= N0 >= 1 for every t: the population never "
                 "reaches zero, at any dose that keeps kappa < 1, for any course length.",
    "corollary": "its whole contribution is to make a partner's target smaller by "
                 "kappa g t / ln10 logs. That is arithmetic for the partner's inequality, and zero "
                 "toward a closure of its own.",
    "applies_to": {"doxorubicin block": "the block leaves the tumour larger in 93% of draws",
                   "lomustine, temozolomide": "ceiling 0.49 of growth",
                   "the tablet brake": "an arrest, 0.29 of growth",
                   "arginine depletion": "slows in vivo (P5)",
                   "PI3K/mTOR candidate": "median 0.29 of growth"},
    "needs_data": "only the sign of kappa - 1.",
}

P5_STARVATION_HAS_A_FLOOR = {
    "premises": {
        "1": "a depleting enzyme acts in plasma; it lowers what the blood delivers.",
        "2": "a tumour cell takes the nutrient from the fluid around it, and normal neighbours "
             "that can make it (or hand it over in vesicles) keep that fluid at a floor c_f set by "
             "THEIR output, not by plasma (Bean 2016, Rogers 2023, read in full).",
        "3": "the cell dies only below a level c_min.",
    },
    "statement": "interstitial level >= c_f for every plasma level, including zero. So if "
                 "c_f >= c_min, no systemic dose kills: the kill is zero at every dose.",
    "proof": "the interstitial level is plasma supply plus neighbour supply; the enzyme can take "
             "the first term to zero and cannot touch the second.",
    "which_side_of_c_min": "in vivo the tumours slowed and did not regress in both papers, which "
                           "is c_f >= c_min observed. That is the only datum the proposition uses.",
    "where_it_is_weakest": "a site with few competent neighbours. Brain, liver and marrow are not "
                           "such sites.",
    "needs_data": "none for the inequality; one observation for which side of c_min.",
}


# ---------------------------------------------------------------------------------------------
# P6. BODY SITES: CLOSURE IS A THRESHOLD IN GROWTH RATE, AND WHY THE SLOW TUMOUR IS THE OPEN ONE
# ---------------------------------------------------------------------------------------------
def _body_terms(p: dict, g, phi: float, gref: float):
    comp = p["immune_competence"]
    sc = (gref / g) ** (1 - phi)
    mu = p["m0"] * (1 - H.MACROPHAGE_SENSITIVITY * (1 - comp)) * sc
    v = p["vaccine"] * comp * sc
    kv = np.maximum(v, mu) + p["mix"] * np.minimum(v, mu)
    log_n112 = p["log_death"] - g * (p["block_ratio"] * p["days"] - H.BLOCK_DAYS) / LN10
    rho = (log_n112 - p["log_left"]) * LN10 / H.BLOCK_DAYS / g          # block, in units of growth
    kblock = (mu * 30.0 + kv * (H.BLOCK_DAYS - 30.0)) / H.BLOCK_DAYS
    return mu, kv, rho, kblock


def body_closed(p: dict, g, phi: float, gref: float, weeks: float, tail: bool = False):
    """The inequality, per draw. tail=False is SUFFICIENT (ignores the activator's fading tail);
    tail=True adds the most that tail can give (mu g tau) and is NECESSARY."""
    mu, kv, rho, kblock = _body_terms(p, g, phi, gref)
    lhs = p["log_left"] * LN10 + (rho - kblock) * g * H.BLOCK_DAYS
    rhs = g * (kv + p["brake"] - 1.0) * (weeks * 7.0 - H.BLOCK_DAYS)
    return lhs <= rhs + (g * mu * p["tau"] if tail else 0.0)


def p6_body_sites(n: int = 8000, seed: int = 41) -> dict:
    pc, g, masks = R._setup(n, seed)
    gref = float(np.median(g))
    one = {k: (float(np.median(v)) if hasattr(v, "size") else v) for k, v in pc.items()}
    mu, kv, rho, kblock = _body_terms(one, 1.0, 1.0, 1.0)          # phi = 1: none depends on g
    lnN = one["log_left"] * LN10
    b = one["brake"]

    def g_star(weeks):
        return lnN / ((kv + b - 1) * (weeks * 7.0 - H.BLOCK_DAYS) - (rho - kblock) * H.BLOCK_DAYS)

    def weeks_needed(gr, ln_left=lnN):
        return (H.BLOCK_DAYS + (ln_left / gr + (rho - kblock) * H.BLOCK_DAYS) / (kv + b - 1)) / 7.0
    hi_left = float(np.quantile(H.draw(20_000, seed)["log_left"], 0.95)) * LN10
    worst = float(weeks_needed(GROWTH_ADMISSIBLE[0], hi_left))
    # the inequality against the simulation it summarises
    import dataclasses
    check = {}
    for w, phi in ((36, 1.0), (72, 1.0), (72, 0.8), (104, 1.0), (104, 0.8)):
        sim = H.simulate(dataclasses.replace(H.RECOMMENDED, activator_weeks=w),
                         params={k: v.copy() for k, v in pc.items()}, seed=seed,
                         immune_scale=(gref / g) ** (1 - phi))["_cleared"]
        suff, nec = body_closed(pc, g, phi, gref, w), body_closed(pc, g, phi, gref, w, tail=True)
        check[f"{w} wk, phi {phi:g}"] = {
            "sufficient_but_simulation_open": round(float((suff & ~sim).mean()), 3),
            "simulation_closed_but_necessary_fails": round(float((sim & ~nec).mean()), 3)}
    cap = 150.0       # weeks at which the activator's own harm meets the gate if ALL of it is its own
    return {
        "premises": {
            "1": "after the operation N_left cells remain; the 112-day block changes them at "
                 "rho g (rho = %.2f: the block SLOWS, it does not shrink)." % rho,
            "2": "then the activator and vaccine kill at kappa g and the tablet brake arrests a "
                 "share b, until the activator stops at day A. kappa = %.2f, b = %.2f at the "
                 "line's central inputs." % (kv, b),
            "3": "phi = 1: every immune kill is a fixed multiple of growth (the line's choice, the "
                 "unfavourable end for a slow tumour).",
        },
        "inequality": "closed  <=>  ln N_left + (rho - kappa_block) g 112 <= g (kappa + b - 1) (A - 112)\n"
                      "        <=>  g >= g*(A) = ln N_left / [ (kappa + b - 1)(A - 112) - (rho - kappa_block) 112 ]",
        "theorem": "at phi = 1 every term but ln N_left is proportional to g, so closure is a "
                   "THRESHOLD IN GROWTH RATE: every tumour faster than g* closes and every slower "
                   "one is open. A slow tumour is open because the same multiple of a small growth "
                   "rate removes fewer cells per day against the same number of cells. Nothing "
                   "about the agents' strength has to be known to get the direction.",
        "g_star_per_day": {f"{w} weeks": round(float(g_star(w)), 4) for w in (36, 72, 104, 140)},
        "simulated_boundaries_at_72_weeks": list(R.S.BOUNDARIES[72]),
        "failure_region": "g < g*(A); equivalently A < A*(g) below.",
        "weeks_needed": {f"g = {gr}": round(float(weeks_needed(gr)), 0)
                         for gr in (GROWTH_ADMISSIBLE[0], STRATUM_GROWTH["slow"], 0.033,
                                    STRATUM_GROWTH["band"], 0.062)},
        "against_the_harm_cap": "the course may run to 150 weeks / (the share of the harm that is "
                                "the activator's own). So at phi = 1 the slowest admissible tumour "
                                "(g = %.3f) closes iff that share is at most %.2f; the median slow "
                                "tumour closes at any share." % (
                                    GROWTH_ADMISSIBLE[0], cap / weeks_needed(GROWTH_ADMISSIBLE[0])),
        "the_band_is_not_chance": "g* depends on ln N_left, so the 'unresolved' band between "
                                  "the simulated boundaries is the spread of the burden left after "
                                  "the operation. The deciding property is the pair (g, N_left), "
                                  "through this one inequality.",
        "unfavourable_end_of_everything_at_once": {
            "what": "phi = 1, slowest admissible growth, burden left at its 95th centile",
            "weeks_needed": round(worst, 0),
            "verdict": "OPEN unless the activator's own share of its harm is at most %.2f. This "
                       "is the corner of the body row: reachable, not deep enough inside a "
                       "survivable window." % (cap / worst)},
        "for_phi_below_1": "replace kappa by kappa (g_ref/g)^(1 - phi): the right side falls more "
                           "slowly than g, and at phi = 0 it does not fall at all, so the "
                           "threshold disappears and every admissible g closes.",
        "the_inequality_against_the_simulation": check,
        "needs_data": "the direction needs none. The threshold's VALUE needs kappa and N_left.",
    }


def all_propositions() -> dict:
    return {"P1 radiation ceiling": p1_radiation_ceiling(), "P2 brain deposit": p2_brain_deposit(),
            "P3 sensitised radiation (forward)": p3_sensitised_radiation(),
            "P4 a slowing closes nothing": P4_A_SLOWING_CLOSES_NOTHING,
            "P5 starvation has a floor": P5_STARVATION_HAS_A_FLOOR,
            "P6 body sites": p6_body_sites()}
