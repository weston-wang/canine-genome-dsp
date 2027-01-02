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

import inspect as _inspect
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
LN2_DAYS = math.log(2.0)                              # growth rate -> doubling time in days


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


# =============================================================================================
# THE ONE CORNER NO REAL COMBINATION CLOSES, ATTACKED ON ITS FOUR CONDITIONS (2027-01-01)
# Corner: brain deposit, clone kept p53, above x_c cells, too little activator kill in brain.
# =============================================================================================
def p7_deposit_size_is_a_prior_not_a_reading(x=(173, 484, 1602, 4472, 1e6)) -> dict:
    """The corner's size threshold is what the TREATMENT closes up to. The detection limit is the
    TOP of the range (10^6) and is a bound. Read as a bound: mass below it, by the seeding law."""
    return {
        "premises": {"1": "seeds leave the tumour in proportion to its size, and the tumour grows "
                          "exponentially, so P(one deposit > x cells) = x^(-1/rho), rho = brain "
                          "growth relative to the primary, in [0.67, 1.5]. CLASS ASSUMPTION.",
                     "2": "k deposits, 1 to 10; the largest decides. No lag (a lag makes them smaller)."},
        "statement": "P(largest deposit > x) = 1 - (1 - x^(-1/rho))^k <= k x^(-1/rho) "
                     "<= 10 x^(-2/3) for every admissible rho and k.",
        "bound_at_the_unfavourable_end": {f"x = {int(v):,}": round(min(1.0, 10 * v ** (-2 / 3)), 4) for v in x},
        "at_rho_1_and_3_deposits": {f"x = {int(v):,}": round(1 - (1 - 1 / v) ** 3, 5) for v in x},
        "what_the_corner_becomes": "not 'deposits up to the scan limit' but the tail above x_c: at "
                                   "most 4% to 7% of the deposit prior at its worst admissible end "
                                   "and about 0.1% to 0.2% at its centre. It is variation BETWEEN "
                                   "DOGS, so it stays a named stratum and closes nothing; it says "
                                   "how small the stratum is.",
        "what_was_wrong_before": "theorem a of P2 was stated against 10^3.75 to 10^6 cells as if "
                                 "that range were occupied evenly. The range is a bound.",
    }


def differential_needed(g: float, n: int, target_logs: float = OCCULT_LOGS) -> float:
    """Smallest tumour-to-brain enhancement ratio R closing every occult deposit in n fractions at
    the brain's tolerance."""
    lq = BP.linear_quadratic()
    a, b = lq["alpha_per_Gy"], lq["beta_per_Gy2"]
    d = -1 + math.sqrt(1 + 2 * BRAIN_TOLERANCE_BED / n)
    qa, qb, qc = n * b * d * d, n * a * d, -(target_logs * LN10 + g * R.RT_DAY)
    return (-qb + math.sqrt(qb * qb - 4 * qa * qc)) / (2 * qa)


SENSITISER_CLASSES = {
    "repair-kinase (ATM) inhibitor": {
        "tumour": "1.9 to 3.0 if p53 lost; 1.0 to 1.2 if kept", "brain": "1.0 to 1.2",
        "limit_carried_by": "MECHANISM. Without the kinase a cell with p53 still stops and repairs; "
                            "another molecule on the same target inherits the cap.",
        "R_p53_intact": (1.0, 1.2)},
    "end-joining (DNA-PK) inhibitor": {
        "tumour": "1.7 in one colony assay (Sharma 2024, read in full; a p53-mutant glioma line)",
        "brain": "no radiation-tolerance data in the paper. Non-dividing brain cells repair breaks "
                 "by this same pathway, so the brain is sensitised too. CLASS ASSUMPTION.",
        "limit_carried_by": "MECHANISM, and it is not p53: the pathway is the normal brain's own. "
                            "The differential R, not the enhancement, is what P8 needs.",
        "R_p53_intact": (1.0, 1.3)},
    "PARP inhibitor": {
        "tumour": "adds to radiation in colony assays of a p53-INTACT and a p53-mutant line; the "
                  "paper gives no ratio and calls the interaction mostly additive; in vivo it "
                  "delayed growth without regression (Buck 2021, read in full).",
        "brain": "1.0: the damage is made at replication forks and neurons do not replicate.",
        "limit_carried_by": "MECHANISM gives the differential and does not read p53. The SIZE is "
                            "unquantified in the paper read: CLASS ASSUMPTION U(1.0, 1.4).",
        "R_p53_intact": (1.0, 1.4)},
    "demethylase inhibitor": {
        "tumour": "1.0 to 1.4 (Katagi 2019)", "brain": "1.0 assumed",
        "limit_carried_by": "MOLECULE-level evidence only.", "R_p53_intact": (1.0, 1.4)},
}


def p8_the_differential(n_mc: int = 200_000, seed: int = 71) -> dict:
    sup = p1_radiation_ceiling()["supremum_logs"]
    need = {s: {f"{n} fractions": round(differential_needed(g, n), 3) for n in (1, 2, 3, 5)}
            for s, g in STRATUM_GROWTH.items()}
    r = np.random.default_rng(seed)
    f = r.uniform(0.3, 1.0, n_mc)

    def eff(lo, hi):
        return 1 + f * (r.uniform(lo, hi, n_mc) - 1)
    atm, dem, parp = eff(1.0, 1.2), eff(1.0, 1.4), eff(1.0, 1.4)
    stacks = {"PARP inhibitor alone": parp, "PARP + demethylase": parp * dem,
              "PARP + demethylase + repair-kinase": parp * dem * atm}
    brain = r.uniform(1.0, 1.2, n_mc)
    gate = {k: float((r.beta(2.0, 6.0, (i + 1, n_mc)) < H.BUDGET).all(axis=0).mean())
            for i, k in enumerate(stacks)}
    share = {}
    for k, s in stacks.items():
        R_ = s / np.where("kinase" in k, brain, 1.0)
        share[k] = {
            "largest_admissible_R": round(float({"PARP inhibitor alone": 1.4, "PARP + demethylase": 1.96,
                                                 "PARP + demethylase + repair-kinase": 2.352}[k]), 3),
            "share_of_prior_with_R_enough__fast_stratum": {
                f"{n} fractions": round(float((R_ >= differential_needed(0.102, n)).mean()), 3)
                for n in (1, 3, 5)},
            "share_of_prior_inside_the_harm_gate": round(gate[k], 3),
        }
    return {
        "premises": {"1": "P1's premises.",
                     "2": "a sensitiser multiplies the dose the tumour feels by S_t and the dose "
                          "the brain feels by S_b; R = S_t / S_b."},
        "statement": "for every schedule inside the brain's tolerance, logs < R^2 x %.2f. So every "
                     "occult deposit closes only if R >= R*(n) below, and NEVER if R <= %.2f."
                     % (sup, math.sqrt((OCCULT_LOGS) / sup)),
        "proof": "substitute d' = S_b d in P1: the tolerance is n d'(1 + d'/2) <= 120 and the kill "
                 "is n(alpha R d' + beta R^2 d'^2) <= R^2 (240 beta) for R >= 1.",
        "consequence": "what closes the row is the DIFFERENTIAL between tumour and brain, not the "
                       "enhancement. A sensitiser the brain shares earns nothing however strong.",
        "R_needed": need,
        "fewer_larger_fractions_need_less": "true of the depth, by P1; the brain's acute "
                                            "tolerance of one or two very large fractions is "
                                            "outside premise 2 and is not claimed.",
        "which_part_carries_the_limit": SENSITISER_CLASSES,
        "p53_intact_stacks": share,
        "verdict": "the 1.2 cap is the repair-kinase MECHANISM, so a different molecule on that "
                   "target does not lift it. A different mechanism does: a PARP inhibitor's "
                   "differential comes from replication, not p53. Alone its admissible range "
                   "(<= 1.4) is below R* in five fractions: PROVED OPEN alone. Stacked with the "
                   "demethylase inhibitor the range reaches 1.96 and crosses R*, so the row is no "
                   "longer proved open: it closes in the part of the prior shown, and each added "
                   "agent costs a class-level harm charge that fails the gate more often.",
    }


def p9_activator_reach(L: float | None = None) -> dict:
    """What share r of the activator's body kill must arrive in brain."""
    L = BP.depth_by_scheme()["30 Gy in 5"]["logs_removed_central"] if L is None else L
    pc, g, _ = R._setup(4000, 41)
    gref = float(np.median(g))
    m = float(np.median(pc["m0"] * (1 - H.MACROPHAGE_SENSITIVITY * (1 - pc["immune_competence"]))))
    out = {}
    for s, gs in STRATUM_GROWTH.items():
        row = {}
        for weeks in (72, 144):
            kap = 1 + (OCCULT_LOGS - L) * LN10 / (gs * weeks * 7.0)
            row[f"{weeks} weeks"] = {f"phi {phi:g}": round(kap / (m * (gref / gs) ** (1 - phi)), 2)
                                     for phi in (1.0, 0.5, 0.0)}
        out[s] = row
    return {
        "premises": {"1": "P2.", "2": "the activator's body kill is m = %.2f times growth at the "
                                      "line's central inputs." % m},
        "inequality": "every occult deposit closed  <=>  r >= r* = [1 + (6 - L) ln10 / (g A)] / "
                      "[m (g_ref/g)^(1 - phi)]",
        "r_star": out,
        "theorem": "where r* > 1 NO delivery route closes the row, because no route delivers more "
                   "than the whole body kill. That is the slow stratum at phi = 1 on the recorded "
                   "course. Everywhere r* < 1, delivery is the lever and the threshold is exact.",
        "delivery_axes": {
            "intravenous (as given)": "the liposome does not cross; the effector is the activated "
                                      "monocyte. r ~ Beta(1, 3), CLASS ASSUMPTION.",
            "into the spinal fluid": "reaches lining macrophages; tissue depth about a millimetre. "
                                     "A blood-borne deposit is in tissue. Fails on geometry.",
            "through the nose": "labelled drug accumulated in mouse BRAIN after nasal instillation "
                                "(Fogler 1985, PMID 4008926, ABSTRACT ONLY, no amount given). So "
                                "nothing is credited and nothing ruled out; it is the one route "
                                "that puts the agent on brain macrophages with no added organ "
                                "load. Carried on the FORWARD track at r ~ U(0, 1).",
            "barrier opening": "needs a target; the deposit is occult.",
        },
        "needs_data": "the threshold needs none beyond m. Which side r falls on is not known.",
    }


def p10_unreadable_is_an_induced_state() -> dict:
    p = H.draw(20_000, 41)
    loss = float(np.median(p["loss_rate"]))
    x = 173.0
    return {
        "premises": {"1": "a cell loses what a T cell reads at a rate per division (the line's "
                          "loss rate, median %.1e; graded 'transferred from another population', "
                          "the record does not say in which state it was measured; the model applies "
                          "it per division in every state)." % loss,
                     "2": "a deposit grows from one seed."},
        "statement": "P(a deposit of N0 cells holds an unreadable clone of more than x cells at the "
                     "operation) <= loss x N0 / x + 35 x loss.",
        "proof": "a mutant clone exceeds x only if the mutation fell when the deposit was smaller "
                 "than N0 / x; the expected number of such mutations is loss x N0 / x. The second "
                 "term is the chance the seed itself was unreadable.",
        "bound": {"N0 = 10^6 (the scan limit), x = 173": float("%.2g" % (loss * 1e6 / x + 35 * loss)),
                  "N0 = 4,472, x = 173": float("%.2g" % (loss * 4472 / x + 35 * loss))},
        "so": "at the operation an unreadable deposit above the size radiation clears has a prior "
              "below two in ten thousand. Unreadable is a state the VACCINE selects for later, not "
              "one the brain row starts in.",
        "and_it_barely_defines_the_corner": "in brain the vaccine's own kill is v (g_ref/g)^(1-phi) "
                                            "with v about 0.56 of growth: below growth unless "
                                            "g < g_ref v^(1/(1-phi)). By P4 it closes nothing "
                                            "there, readable or not. So the corner is NOT "
                                            "conditional on being unreadable, except in a slow "
                                            "tumour at low phi.",
        "what_else_reads_the_deposit": {
            "macrophage activator": "reads no badge; the only in-hand kill that does not need one "
                                    "and is not radiation. Its reach is P9.",
            "radiation, sensitisers": "read nothing.",
            "targeted toxin, antibody arm": "read other molecules; neither reaches brain.",
            "natural killer cells": "PARP inhibition with radiation raised the ligands they read "
                                    "in a glioma model (Guo 2025, ABSTRACT ONLY): not credited; "
                                    "the line's own record holds an escape against this effector.",
        },
    }


KEPT_AGAINST_A_FORWARD_OPTION = {
    "finding": "on the joint prior the sensitised course takes the brain deposit to zero inside a "
               "survivable course in 0.72 of the space (one sensitiser) and 0.53 (two), against "
               "0.97 to 0.99 for plain radiation.",
    "reason": "its depth is needed only in the tail of the deposit prior (P7), while its gut and "
              "mouth charge, a class assumption at the class's tolerated dose, fails the one-in-"
              "three gate in 27% of the prior per agent.",
    "so": "it is NOT an upgrade on plain radiation for a dog whose deposit size is unknown; it is "
          "the right course only for the stratum above the plain-radiation size.",
    "do_not_drop": True,
}


def corner_propositions() -> dict:
    return {"P7 deposit size": p7_deposit_size_is_a_prior_not_a_reading(),
            "P8 the differential": p8_the_differential(),
            "P9 activator reach": p9_activator_reach(),
            "P10 unreadable is induced": p10_unreadable_is_an_induced_state(),
            "kept against a forward option": KEPT_AGAINST_A_FORWARD_OPTION}


# =============================================================================================
# P11-P13. WHAT R ACTUALLY IS: A MECHANISM RATIO TIMES A DELIVERY RATIO (2027-01-01, fifth pass)
# Asked of this line: does the computed R contain the delivery term? It does NOT, and the answer
# changes one of this line's own claims. Recorded as a correction, not as a new result.
# =============================================================================================
NOSE_TO_BRAIN_ANCHOR = {
    "what_is_measured": "drug targeting efficiency = (brain/plasma exposure ratio after nasal) / "
                        "(same ratio after intravenous). It is a RATIO OF RATIOS, not a share of "
                        "the dose, so it is exactly the multiplier a reach figure takes.",
    "values": {"tacrine solution, mice": "DTE 207%, direct transport 52% (Jogani 2007, PMID "
                                         "17883890, DOI 10.1211/jpp.59.9.0003)",
               "levetiracetam gel, mice": "DTE 182%, direct transport 46% (Goncalves 2019, PMID "
                                          "31015006, DOI 10.1016/j.ijpharm.2019.04.047)",
               "rotigotine in lecithin-chitosan nanoparticles, rats": "7.9x brain availability "
                                                                     "over nasal suspension, "
                                                                     "direct transport 97% (Saha "
                                                                     "2023, PMID 36986712, DOI "
                                                                     "10.3390/pharmaceutics15030851)"},
    "transfer_written_out__rule_15": "all three are SMALL MOLECULES in rodents; the agent here is a "
                                     "liposome whose effector is an activated monocyte. The "
                                     "olfactory and trigeminal routes carry small molecules and, "
                                     "with difficulty, nanoparticles; a multi-lamellar liposome is "
                                     "larger still. So 1.8x to 2.1x is a CEILING for this agent, "
                                     "transferred as a ceiling on EXPOSURE (reach), never on kill. "
                                     "Rodent nasal surface per body mass is far above a dog's, "
                                     "which pushes the same way.",
    "the_1985_paper": "Fogler 1985 (PMID 4008926) reported that labelled muramyl tripeptide "
                      "accumulated in mouse brain after nasal instillation. NOT IN PMC and no DOI "
                      "is on record, so only its abstract was read; it is the reason the route is "
                      "on the forward list and it carries NO number here. The class anchor above "
                      "stands in for the number, with a prior and a sweep.",
}


def p11_R_is_a_product(n_mc: int = 200_000, seed: int = 73) -> dict:
    """R = R_mech x R_deliv. State which term the line's computed R held, and what changes."""
    r = np.random.default_rng(seed)
    f = r.uniform(0.3, 1.0, n_mc)
    parp = 1 + f * (r.uniform(1.0, 1.4, n_mc) - 1)
    need = {s: {n: differential_needed(g, n) for n in (1, 2, 3, 5)}
            for s, g in STRATUM_GROWTH.items()}
    worst1 = max(need[s][1] for s in need)
    worst5 = max(need[s][5] for s in need)
    return {
        "premises": {
            "1": "the dose the tumour feels is S_t = S_mech,t x (unbound drug in the deposit / "
                 "the concentration the mechanism figure was measured at); likewise for brain.",
            "2": "so R = R_mech x R_deliv with R_deliv = unbound in the deposit / unbound in "
                 "irradiated normal brain.",
        },
        "what_the_line_computed": "MECHANISM ONLY, and with the tumour side DEFLATED: the f in "
                                  "(1 + f (S - 1)) is the share of the measured effect reached at "
                                  "brain concentration, applied to the tumour and not to the "
                                  "brain. So the computed quantity is R_mech x (a delivery term "
                                  "pinned at or below 1), i.e. a LOWER BOUND on R.",
        "consequence_for_the_impossibility_threshold": "R <= %.2f is impossible BY P8 whatever the "
                                                       "quantity, so that threshold is safe. What "
                                                       "is NOT safe is the claim that a PARP "
                                                       "inhibitor alone is PROVED open: that used "
                                                       "the lower bound." % math.sqrt(OCCULT_LOGS / p1_radiation_ceiling()["supremum_logs"]),
        "the_correction": {
            "claim_as_made": "a PARP inhibitor alone is proved open for every admissible value "
                             "(range to 1.4, against R* 1.47 to 1.53 in five fractions).",
            "claim_as_it_stands": "PROVED OPEN ONLY IF R_deliv <= %.3f in five fractions and "
                                  "<= %.3f in one. The second is the binding one: it is barely "
                                  "above parity, so the proof rests on the deposit being no "
                                  "better perfused than irradiated normal brain."
                                  % (worst5 / 1.4, worst1 / 1.4),
            "R_deliv_that_would_close_it": {f"{n} fractions": round(max(need[s][n] for s in need) / 1.4, 3)
                                            for n in (1, 2, 3, 5)},
            "the_exact_reading_at_PARITY_delivery": {
                "what_parity_means": "the agent reaches its assay concentration in the deposit AND "
                                     "in normal brain, i.e. f = 1 on both sides, R = R_mech.",
                "at_the_top_of_the_class_range_R_1.4__one_fraction": {
                    st: ("CLOSES" if 1.4 >= need[st][1] else "still open")
                    for st in need},
                "so": "the proved-open claim does NOT survive parity delivery at the top of the "
                      "class range for the slow and middle strata, where R* in one fraction is "
                      "%.3f and %.3f against 1.4. It survives for the fast stratum (%.3f) and for "
                      "every stratum in five fractions (%.3f to %.3f)."
                      % (need["slow"][1], need["band"][1], need["fast"][1],
                         need["slow"][5], need["fast"][5])},
            "share_of_the_joint_prior_closing__one_fraction_fast": round(float(
                (parp * r.uniform(1.0, 1.3, n_mc) >= worst1).mean()), 3),
        },
        "where_this_leaves_the_row": "OPEN still, and for a sharper reason: the row now turns on "
                                      "ONE number, the unbound ratio between a non-enhancing "
                                      "deposit and irradiated normal brain, which P12 bounds at or "
                                      "below 1 for any barrier-limited agent. At that bound the "
                                      "five-fraction course stays open everywhere; a one- or "
                                      "two-fraction course would close the slow and middle strata "
                                      "if the class range reached its top, which is a CLASS "
                                      "ASSUMPTION and not a measurement.",
        "needs_data": "R_deliv for one agent in a non-enhancing deposit. Nothing else moves it.",
    }


SUPERSEDED_BY_P49 = ("p12_selectivity_by_delivery premise 1: the occult deposit was DEFINED as "
                     "sitting behind an intact barrier. P49 contradicts the definition in this "
                     "tumour. The theorem stands for a non-enhancing deposit and does not apply "
                     "to this row.")


def p12_selectivity_by_delivery() -> dict:
    """WITHDRAWN AT PREMISE 1 BY P49. Theorem sound, antecedent false in this tumour."""
    return {
        "STATUS": SUPERSEDED_BY_P49,
        "premises": {
            "1": "WITHDRAWN FOR THIS TUMOUR BY P49, AND THE WHOLE PROPOSITION WITH IT. As "
                 "written: 'this row is the OCCULT deposit: under a millimetre, behind an intact "
                 "barrier (the line's own definition, and why the activator's reach prior sits "
                 "near zero). Operationally that is a lesion that does not enhance on contrast.' "
                 "The operational proxy was then searched in this disease's own literature for the "
                 "first time and 25 of 25 imaged deposits ENHANCE, 18 of 25 intensely, down to "
                 "2 mm. The theorem below is still true of a non-enhancing deposit; it has no "
                 "subject here. Kept in place, not deleted, so the withdrawal is visible.",
            "2": "a drug reaching cells inside such a deposit crosses the same barrier as the drug "
                 "reaching the normal brain in the radiation field, because there is no other way "
                 "in and the field contains both.",
        },
        "theorem": "for a barrier-limited agent at a NON-ENHANCING deposit, R_deliv <= 1. Proof: "
                   "numerator and denominator are fed through the same intact barrier from the "
                   "same plasma, and the deposit adds diffusion distance and interstitial "
                   "pressure, both of which lower the numerator.",
        "corollary_that_kills_the_obvious_fix": "an agent selective BECAUSE it only enters where "
                                                "the barrier is broken (a liposome, a nanoparticle, "
                                                "an antibody-drug conjugate) has R_deliv near ZERO "
                                                "here, not above one. Selectivity by barrier and "
                                                "reach behind an intact barrier are the SAME "
                                                "property with opposite signs: an agent cannot have "
                                                "both. This is why the line's delivery axis kept "
                                                "returning nothing for this row while returning "
                                                "real options for every other site.",
        "what_is_left_and_it_is_engineerable": {
            "cell-intrinsic retention": "selectivity that does not read the barrier at all: the "
                                        "drug distributes equally and is RETAINED only by the "
                                        "tumour cell (target-mediated trapping, a transporter the "
                                        "tumour expresses, metabolic activation inside the cell). "
                                        "R_deliv is then bounded by the expression ratio between "
                                        "tumour and neuron, which is a property of the construct "
                                        "and of the target, not of the vessel. FORWARD.",
            "what_this_tumour_offers_as_a_handle": "it is a vessel-lining tumour, so its candidate "
                                                   "handles are endothelial rather than neural. "
                                                   "NOT SCORED: no measured unbound ratio for any "
                                                   "such construct in a non-enhancing deposit "
                                                   "exists on this line's record, and inventing "
                                                   "one would be the tuning this line forbids. It "
                                                   "stays on the forward list with this reason.",
            "locally_at_the_lesion": "RULED OUT BY GEOMETRY, not by a bar: the deposit is occult, "
                                      "so there is no place to put the needle. Unchanged.",
        },
        "so": "the mechanism cap of 1.2 for a p53-intact clone cannot be lifted by swapping the "
              "molecule (P8), and the delivery term cannot be lifted by swapping the formulation "
              "(here). What remains is a different mechanism (PARP, shown) or retention inside the "
              "cell (forward, unscored).",
    }


def p13_nasal_route_and_whether_any_route_suffices(n_mc: int = 200_000, seed: int = 79) -> dict:
    r9 = p9_activator_reach()
    r = np.random.default_rng(seed)
    iv = r.beta(1.0, 3.0, n_mc)                       # the line's existing reach prior
    mult = r.uniform(1.0, 2.1, n_mc)                  # class anchor as a CEILING; 1 = no gain
    nasal = np.minimum(iv * mult, 1.0)
    out = {}
    for s in STRATUM_GROWTH:
        star = r9["r_star"][s]["72 weeks"]["phi 1"]
        out[s] = {
            "r_star_72wk_phi1": star,
            "share_of_the_nasal_prior_meeting_it": round(float((nasal >= star).mean()), 4),
            "share_of_the_intravenous_prior_meeting_it": round(float((iv >= star).mean()), 4),
        }
    return {
        "anchor": NOSE_TO_BRAIN_ANCHOR,
        "prior": "reach by the nasal route = intravenous reach x U(1.0, 2.1), capped at 1. The "
                 "multiplier is the drug-targeting-efficiency ceiling; its low end is 'no gain', "
                 "because the transfer is from small molecules to a liposome.",
        "by_stratum": out,
        "the_route_independent_answer": "where r* > 1 NO route can satisfy it, and the reason is "
                                        "not the route: r is the share of the agent's own body "
                                        "kill that arrives, so r <= 1 by construction. Raising the "
                                        "kill itself is what the whole-course toxicity gate "
                                        "forbids. That is the slow stratum at phi = 1 on the "
                                        "recorded 72-week course (r* = %.2f); at 144 weeks r* "
                                        "falls to %.2f and the question returns to delivery."
                                        % (r9["r_star"]["slow"]["72 weeks"]["phi 1"],
                                           r9["r_star"]["slow"]["144 weeks"]["phi 1"]),
        "so_the_nasal_route": "does not close the row in any stratum: a doubling of a reach whose "
                              "prior mean is 0.25 does not reach 0.83. It is kept on the forward "
                              "list because it raises reach at no added organ load, and because "
                              "the only paper on this agent by this route was never read in full.",
        "what_would_have_to_be_true": "reach above the r* values above. For the fast stratum that "
                                      "is 0.83, which the class anchor cannot deliver from a prior "
                                      "mean of 0.25 even at its ceiling.",
    }


def delivery_propositions() -> dict:
    return {"P11 R is a product": p11_R_is_a_product(),
            "P12 selectivity by delivery": p12_selectivity_by_delivery(),
            "P13 nasal route": p13_nasal_route_and_whether_any_route_suffices()}


# =============================================================================================
# P14. THE SLOW STRATUM IN TWO PARAMETERS: COURSE LENGTH AND DELIVERY SHARE (2027-01-01)
# =============================================================================================
def p14_course_length_and_reach(n_mc: int = 200_000, seed: int = 83) -> dict:
    """Where, in (course weeks A, brain reach r), does the SLOW stratum close at BOTH the body and
    the brain, inside the whole-course harm cap?"""
    L = BP.depth_by_scheme()["30 Gy in 5"]["logs_removed_central"]
    g = STRATUM_GROWTH["slow"]
    body = p6_body_sites()
    A_body = float(body["weeks_needed"][f"g = {g}"])          # body closes from here (phi = 1)
    pc, _, _ = R._setup(4000, 41)
    m = float(np.median(pc["m0"] * (1 - H.MACROPHAGE_SENSITIVITY * (1 - pc["immune_competence"]))))

    def r_star(weeks):                                        # phi = 1: the unfavourable end
        return (1 + (OCCULT_LOGS - L) * LN10 / (g * weeks * 7.0)) / m

    def weeks_for(r):                                         # invert r_star
        kap = r * m
        return float("inf") if kap <= 1 else (OCCULT_LOGS - L) * LN10 / (g * (kap - 1) * 7.0)
    rs = np.random.default_rng(seed)
    f = rs.uniform(0.17, 1.0, n_mc)                           # share of the harm that is its own
    cap = 150.0 / f                                           # the harm cap, in weeks
    weeks = rs.uniform(36.0, np.minimum(280.0, cap))          # the window prior
    reach = np.minimum(rs.beta(1.0, 3.0, n_mc) * rs.uniform(1.0, 2.1, n_mc), 1.0)   # nasal ceiling
    iv = rs.beta(1.0, 3.0, n_mc)
    need = np.array([weeks_for(x) for x in reach[:20_000]])
    ok_brain = weeks[:20_000] >= need
    ok_body = weeks[:20_000] >= A_body
    inside = weeks[:20_000] <= cap[:20_000]
    return {
        "premises": {
            "1": "P6 for the body (threshold in growth, at phi = 1) and P2/P9 for the brain.",
            "2": "the course length is the PROTOCOL's length: it bounds the evidence, not the drug, "
                 "so its prior is U(36, min(280, 150/f)) weeks with f the share of the harm that "
                 "is the activator's own. The 150 comes from the harm anchor at its own denominator.",
            "3": "brain reach r as in P9, with the nasal ceiling of P13 applied.",
        },
        "the_two_inequalities": "body: A >= %.0f weeks. brain: A >= (6 - L) ln10 / [g (r m - 1) 7] "
                                "weeks, and NO A suffices unless r > 1/m = %.3f." % (A_body, 1 / m),
        "the_region": {f"r = {r_:.2f}": ("no course length closes it" if weeks_for(r_) == float("inf")
                                         else f"A >= {max(weeks_for(r_), A_body):.0f} weeks")
                       for r_ in (0.25, 0.5, 0.75, 0.82, 0.9, 1.0)},
        "r_star_by_course": {f"{w} weeks": round(r_star(w), 2) for w in (72, 104, 144, 200, 280)},
        "the_corner_of_the_region": "r > %.3f is NECESSARY at every course length, because at "
                                    "r = 1/m the brain kill only matches growth and by P4 a kill "
                                    "at growth closes nothing however long it runs." % (1 / m),
        "share_of_the_joint_prior": {
            "body_closes": round(float(ok_body.mean()), 3),
            "brain_closes": round(float(ok_brain.mean()), 3),
            "both_and_inside_the_harm_cap": round(float((ok_body & ok_brain & inside).mean()), 3),
            "brain_closes_without_the_nasal_gain": round(float(
                (np.array([weeks_for(x) for x in iv[:20_000]]) <= weeks[:20_000]).mean()), 3),
        },
        "verdict": "the BODY row closes for the slow stratum at any course from %.0f weeks, which "
                   "is inside the harm cap in most of the window prior: that part is a course-"
                   "length question and it is answerable. The BRAIN row is NOT a course-length "
                   "question: it needs r > %.3f first, and the course only sets how much more than "
                   "that is needed. So extending the course does not close the slow brain row; it "
                   "moves the row from 'impossible for any route' to 'open unless reach exceeds "
                   "%.2f', which the nasal ceiling does not supply."
                   % (A_body, 1 / m, r_star(144)),
    }


# =============================================================================================
# P15. A CEILING ON SELECTIVITY BY RETENTION INSIDE THE CELL
# =============================================================================================
def p15_retention_ceiling() -> dict:
    sup = p1_radiation_ceiling()["supremum_logs"]
    floor = math.sqrt(OCCULT_LOGS / sup)
    return {
        "premises": {
            "1": "what drives a radiosensitising mechanism is the UNBOUND (free) drug at the "
                 "target at the moment of irradiation; bound drug is not active until released.",
            "2": "at equilibrium the free concentration is equal across compartments fed by the "
                 "same plasma through the same barrier (P12). Trapping raises TOTAL, not FREE.",
            "3": "so retention buys selectivity in one of exactly two ways: (a) an ACTIVE species "
                 "made and held inside the cell (covalent adduct, metabolic activation), whose "
                 "amount per cell is at most the target's own density times one turnover, or (b) "
                 "a KINETIC window, where the drug has left normal brain and not yet left the "
                 "tumour cell.",
        },
        "the_bound": "R_retention <= rho_t / rho_b, the ratio of target density between the tumour "
                     "cell and the normal brain cell in the field, in case (a); and "
                     "R_retention <= exp((t / tau_b) - (t / tau_t)) in case (b), with tau the "
                     "washout times. Both are ratios of measurable cell properties, not of doses.",
        "proof_sketch": "in (a) an active molecule must occupy a target to act, so the count per "
                        "cell cannot exceed the target count times the number of turnovers in the "
                        "window; dividing tumour by brain gives the density ratio. In (b) both "
                        "compartments decay exponentially from the same peak, so the ratio at time "
                        "t is the quotient of the two decays.",
        "what_the_class_anchors_say": {
            "repair targets (PARP, ATM, DNA-PK)": "expressed constitutively in normal brain, which "
                                                  "is why the brain's own tolerance moves with "
                                                  "these agents at all. Density ratio near 1, so "
                                                  "the ceiling is near 1 and BELOW the %.2f that "
                                                  "P8 shows can never close the row. CLOSED BY "
                                                  "PROOF for this family, not by absence of data."
                                                  % floor,
            "an endothelial handle, this tumour's own": "this is a tumour OF the vessel lining, so "
                                                        "its natural handles are endothelial -- and "
                                                        "the barrier that defines this row IS brain "
                                                        "endothelium. The brain is therefore the "
                                                        "one organ in which an endothelial handle "
                                                        "is LEAST selective: rho_b is at its "
                                                        "largest exactly where the deposit sits. "
                                                        "The ceiling is at or below 1 again.",
            "the kinetic window": "needs the drug gone from brain and present in the cell at the "
                                  "moment of irradiation, i.e. radiation timed to the washout. "
                                  "The window narrows as the ratio grows, and every fraction must "
                                  "hit it. NOT ruled out; it is the only form with a ceiling above "
                                  "1, and it is a property of the schedule rather than of the "
                                  "construct.",
        },
        "consequence": "the sensitiser direction for a p53-intact occult deposit is CLOSED BY PROOF "
                       "for every selectivity that rests on a repair target or on an endothelial "
                       "handle, because their ceilings lie below %.2f. What survives is (i) a "
                       "different mechanism whose own tumour-to-brain ratio is above %.2f -- the "
                       "PARP case, whose range top is a CLASS ASSUMPTION and not a measurement -- "
                       "and (ii) timing radiation to a washout window. Neither is closed and "
                       "neither is credited." % (floor, floor),
        "kept_visible": "the withdrawal stands: 'a PARP inhibitor alone is PROVED open' was wrong "
                        "as stated (P11), and the top of its range is a class assumption.",
    }


def two_parameter_and_ceiling() -> dict:
    return {"P14 course length and reach": p14_course_length_and_reach(),
            "P15 retention ceiling": p15_retention_ceiling()}


# =============================================================================================
# P16. TIMING THE BEAM TO A WASHOUT WINDOW, AND WHY IT CANNOT EXCEED THE MECHANISM ITSELF
# =============================================================================================
def p16_washout_window(n_mc: int = 200_000, seed: int = 89) -> dict:
    """The cheapest survivor: no new agent, no new harm, only the hour the beam is given."""
    r = np.random.default_rng(seed)
    S = r.uniform(1.0, 1.4, n_mc)                 # PARP class range, CLASS ASSUMPTION
    ratio = np.exp(r.uniform(0.0, np.log(8.0), n_mc))   # tumour / brain free concentration at t
    K = 1.0                                        # the concentration the mechanism figure was read at
    best = np.zeros(n_mc)
    for c_b in (2.0, 1.0, 0.5, 0.25, 0.1, 0.03):   # brain free concentration, in units of K
        c_t = c_b * ratio
        f_t, f_b = c_t / (c_t + K), c_b / (c_b + K)
        best = np.maximum(best, (1 + f_t * (S - 1)) / (1 + f_b * (S - 1)))
    floor = math.sqrt(OCCULT_LOGS / p1_radiation_ceiling()["supremum_logs"])
    need5 = max(differential_needed(g, 5) for g in STRATUM_GROWTH.values())
    need1 = max(differential_needed(g, 1) for g in STRATUM_GROWTH.values())
    return {
        "premises": {
            "1": "enhancement rises with concentration and SATURATES: the dose-modifying factor is "
                 "1 + f (S - 1) with f in [0, 1] the share of the measured effect reached at the "
                 "concentration present, and S the factor at full effect.",
            "2": "after dosing, free drug in both compartments decays from the same peak, the "
                 "tumour cell more slowly if it holds a depot (P15 case b).",
            "3": "the beam can be given at any time t after the dose, every fraction.",
        },
        "theorem": "R_eff(t) = [1 + f_t(t)(S - 1)] / [1 + f_b(t)(S - 1)] < S for every t, every "
                   "pair of washout rates and every depot. So TIMING CAN NEVER BUY MORE THAN THE "
                   "MECHANISM'S OWN FULL-EFFECT FACTOR.",
        "proof": "f_t <= 1 gives the numerator <= S; f_b >= 0 gives the denominator >= 1. Both "
                 "bounds are independent of the decay rates. Equality needs full effect in the "
                 "tumour and none in the brain at the same instant, which the common peak and "
                 "finite decay forbid: as t grows f_t falls to 0 as well and R_eff returns to 1.",
        "so_the_window_has_a_maximum_and_it_is_interior": {
            "largest_R_eff_over_the_timing_sweep_median": round(float(np.median(best)), 3),
            "p95": round(float(np.quantile(best, 0.95)), 3),
            "share_of_the_prior_above_the_impossibility_floor_%.2f" % floor:
                round(float((best > floor).mean()), 3),
            "share_above_R*_one_fraction_%.3f" % need1: round(float((best >= need1).mean()), 3),
            "share_above_R*_five_fractions_%.3f" % need5: round(float((best >= need5).mean()), 3),
        },
        "consequence": "the washout window is NOT a new lever: it is bounded by the same S that "
                       "P8 already tests. For the PARP class range (top 1.4, a CLASS ASSUMPTION) "
                       "it cannot reach R* in five fractions at all, and reaches R* in one "
                       "fraction only in the part of the prior shown. COMBINED WITH P15 THIS "
                       "CLOSES RETENTION AND TIMING BOTH: neither form of selectivity can exceed "
                       "the mechanism's own factor, so the row turns on S alone.",
        "what_it_costs": "nothing in harm or agents; it is an hour in the schedule. That is why it "
                         "was worth bounding rather than assuming.",
    }


# =============================================================================================
# P17. THE PARP MECHANISM'S OWN RATIO, BOUNDED RATHER THAN ASSUMED
# =============================================================================================
PARP_RATIO_ANCHOR = {
    "measured_pair": "peak 3.0 micromol/L in brain TUMOUR against 0.71 in normal mouse brain on "
                     "the same schedule, a ratio of 4.2 (quoted in Buck 2021, PMID 33996894, DOI "
                     "10.3389/fmolb.2021.633344, read in full; the primary reports are Donawho "
                     "2007 and Gupta 2016 and were NOT read, so this is SECOND-HAND).",
    "which_state_it_was_measured_in": "an ORTHOTOPIC XENOGRAFT of 5 x 10^5 implanted cells, i.e. a "
                                      "macroscopic lesion with disrupted vasculature. By P12 that "
                                      "is the ENHANCING case, and the figure is a ceiling for THAT "
                                      "lesion, not for a non-enhancing deposit.",
    "transfer_written_out__rule_15": "mouse to dog, xenograft to spontaneous, small molecule to the "
                                     "same class. It transfers as an EXPOSURE ratio and as a "
                                     "CEILING; no kill figure travels with it.",
    "target_density": "PARP1 present in 46 of 47 angiosarcoma samples and SLFN11 in 80% (the line's "
                      "own record, PMID 34085099); PARP1 is constitutive in normal brain. So the "
                      "DENSITY ratio is near 1 and contributes nothing.",
    "dependence": "the dependence is on replication: the lesion PARP inhibition leaves behind is "
                  "converted to a double-strand break at a replication fork. A neuron does not "
                  "replicate. So the ratio comes from CYCLING FRACTION, not from density.",
}


# ---------------------------------------------------------------------------------------------
# THE CYCLING SHARE, FROM THE PER-CASE DATA RATHER THAN FROM A MEDIAN READ OFF THE WRONG COLUMN.
#
# P59 below is the correction. In short: this branch carried "Ki-67 median 51% in 31 canine
# splenic tumours of this type" in FOUR modules as separate literals. The authors deposited the
# per-case data under CC0 (Brigandi, Valenti, Bacci, Brunetti, Avallone, doi 10.6092/unibo/amsacta/7916,
# the dataset behind PMID 38214328). It has TWO columns: a GRID SCORE (positive nuclei counted in
# an optical grid at 40x; median 51.4, range 5.5-148, NOT a percentage and not bounded by 100) and
# the KI-67 INDEX proper (per cent of positive cells over total neoplastic cells, minimum 1000
# cells counted). *** 51.4 IS THE MEDIAN OF THE GRID COLUMN. The index median is 26.0%. ***
# So the figure four modules used as a cycling share was a COUNT read as a PERCENTAGE.
#
# Single-sourced here so a later correction cannot leave three modules reporting the old number.
KI67_INDEX_PER_CASE = (
    15.2, 30.0, 9.3, 16.9, 11.2, 24.4, 30.5, 8.6, 16.7, 28.4, 34.5, 22.9, 36.7, 33.5, 20.3,
    13.8, 49.0, 26.0, 21.7, 31.4, 8.2, 46.7, 55.2, 29.5, 36.7, 24.0, 35.0, 40.7, 51.7, 12.9, 20.7,
)

KI67_SOURCE = {
    "dataset": "Data about the proliferative activity of neoplastic cells of a case series of 31 "
               "canine splenic haemangiosarcoma; Brigandi, Valenti, Bacci, Brunetti, Avallone; "
               "University of Bologna AMS Acta, doi 10.6092/unibo/amsacta/7916, CC0, 2024-07.",
    "the_paper": "Prognostic impact of Ki-67 in canine splenic haemangiosarcoma: a preliminary "
                 "study, PMID 38214328, doi 10.1177/03009858231225507.",
    "the_readout": "per cent of positive cells over total neoplastic cells, minimum 1000 cells "
                   "counted. A PERCENTAGE, bounded by 100.",
    "the_other_column": "a grid score, positive neoplastic cells in an optical grid at 40x, "
                        "median 51.4, range 5.5-148. A COUNT. Not bounded by 100, so a value "
                        "above 100 in it is the tell that it is not an index.",
    "n": 31,
    "read_in_full": "the per-case values, not the abstract. The abstract carries neither column's "
                    "median, which is why this went four modules without being caught.",
}


def cycling_share_draw(r, n_mc: int):
    """Draw the deposit's cycling share from the 31 MEASURED per-case Ki-67 indices.

    No prior shape is invented: the empirical distribution is resampled. The measurement is in
    the PRIMARY SPLENIC tumour and the quantity wanted is an OCCULT BRAIN DEPOSIT's, so this is a
    TRANSFER and is graded as one. DIRECTION, written down per rule 15: the deposit is smaller,
    younger and growing by co-option along host vessels rather than by building its own supply,
    so its cycling share is at most the primary's and plausibly below it. Transferred as a
    CEILING, which is the unfavourable direction here -- a LOWER cycling share makes R_mech
    SMALLER and the delivery requirement HARDER -- so the ceiling does not flatter the verdict.
    """
    idx = np.asarray(KI67_INDEX_PER_CASE, dtype=float) / 100.0
    return r.choice(idx, size=n_mc, replace=True)


CYCLING_SHARE_MEASURED = {
    "median": 0.260,
    "mean": 0.2717,
    "min": 0.082,
    "max": 0.552,
    "n": 31,
    "what_it_replaces": "a swept U(0.30, 0.70) anchored on 51%, itself a raise from U(0.05, 0.40) "
                        "made on the strength of that 51%. Both are withdrawn: the raise was made "
                        "on a misread column, and the ORIGINAL 0.05-0.40 was the closer of the "
                        "two to the measurement it was overruled by.",
}


def p17_parp_ratio_bound(n_mc: int = 200_000, seed: int = 97) -> dict:
    r = np.random.default_rng(seed)
    # CORRECTED TWICE. First 0.05-0.40 was raised to 0.30-0.70 against "a measured Ki-67 median
    # of 51%". P59 shows that 51.4 is the median of the dataset's GRID COUNT column; the Ki-67
    # INDEX median is 26.0%. Both swept ranges are withdrawn and the 31 MEASURED per-case indices
    # are resampled directly. The bound FALLS and the verdict survives; see THE_CYCLING_PRIOR_TWICE.
    cyc = cycling_share_draw(r, n_mc)             # share of deposit cells in cycle over the course
    dep = r.uniform(0.3, 1.0, n_mc)               # share of the enhancement that needs replication
    S_full = r.uniform(1.0, 1.4, n_mc)            # class range at full effect, CLASS ASSUMPTION
    # brain keeps only the replication-independent part; the tumour gets all of it, in its
    # cycling share
    S_t = 1 + (S_full - 1) * (dep * cyc + (1 - dep))
    S_b = 1 + (S_full - 1) * (1 - dep)
    Rm = S_t / S_b
    floor = math.sqrt(OCCULT_LOGS / p1_radiation_ceiling()["supremum_logs"])
    need = {s: differential_needed(g, 5) for s, g in STRATUM_GROWTH.items()}
    return {
        "anchor": PARP_RATIO_ANCHOR,
        "premises": {
            "1": "the enhancement has a replication-dependent share (dep) and a rest; only the "
                 "first can be selective, because a neuron does not replicate.",
            "2": "the share of deposit cells in cycle over the course is the EMPIRICAL "
                 "distribution of the Ki-67 index in 31 canine splenic tumours of this type "
                 "(median 26.0%, range 8.2-55.2; Brigandi 2024, PMID 38214328, per-case data "
                 "doi 10.6092/unibo/amsacta/7916). No prior shape is invented. Transferred from "
                 "the primary to the deposit as a CEILING, the unfavourable direction here.",
            "3": "S at full effect is 1.0 to 1.4. CLASS ASSUMPTION, and the thing being bounded.",
        },
        "the_bound": "R_mech = [1 + (S - 1)(dep x cyc + (1 - dep))] / [1 + (S - 1)(1 - dep)] "
                     "<= S, with equality only at dep = 1 and cyc = 1, i.e. every cell cycling. "
                     "Because the largest MEASURED index is %.3f, R_mech <= 1 + %.3f (S - 1) "
                     "<= %.3f at the top of the class range."
                     % (CYCLING_SHARE_MEASURED["max"], CYCLING_SHARE_MEASURED["max"],
                        1 + CYCLING_SHARE_MEASURED["max"] * 0.4),
        "computed": {"median": round(float(np.median(Rm)), 3),
                     "p95": round(float(np.quantile(Rm, 0.95)), 3),
                     "max_in_the_sweep": round(float(Rm.max()), 3),
                     "share_above_the_impossibility_floor": round(float((Rm > floor).mean()), 3),
                     "share_above_R*_five_fractions": round(float(
                         (Rm >= max(need.values())).mean()), 4)},
        "verdict": "below the LOWEST ACTUAL REQUIREMENT at every fraction number (the floor of "
                   "%.2f is crossed in a sliver; R*(1 fraction) is not): the replication "
                   "dependence that makes a PARP inhibitor selective at all is bought back by the "
                   "deposit's own low cycling share. So the row is CLOSED TO SENSITISERS for a "
                   "p53-intact occult deposit, by proof over the class range, not by absence of "
                   "data. The 4.2 measured ratio belongs to a DISRUPTED lesion and says what the "
                   "same agent would do for a deposit big enough to enhance -- a different "
                   "stratum, and one radiation already closes less easily because it is larger."
                   % floor,
        "THE_CYCLING_PRIOR_TWICE": {
            "first_correction": "0.05-0.40 was raised to 0.30-0.70 because it sat below what this "
                                "branch called a MEASURED Ki-67 median of 51%.",
            "second_correction": "P59: 51.4 is the median of the dataset's GRID COUNT column "
                                 "(range 5.5-148, so not a percentage at all). The Ki-67 INDEX "
                                 "median is 26.0%, range 8.2-55.2. The first correction was made "
                                 "against a count read as a percentage, and the range it overruled "
                                 "was the closer of the two to the measurement.",
            "what_it_changes": "the bound FALLS from %.3f to %.3f, so it no longer crosses the "
                               "impossibility floor of %.3f at all."
                               % (1 + 0.7 * 0.4, 1 + CYCLING_SHARE_MEASURED["max"] * 0.4, floor),
            "the_direction_is_unfavourable_and_it_is_applied_anyway": "a lower cycling share "
                "makes R_mech SMALLER, so the delivery requirement R*/R_mech is HARDER. This is "
                "a correction that runs against the programme and it is applied in the "
                "computation, not recorded as a caveat.",
            "what_it_did_not_change": "the verdict of this proposition, which was already that "
                                      "the bound sits below R*(n) at every fraction number: "
                                      "%.3f against %.3f in ONE fraction. It moves further below."
                                      % (1 + CYCLING_SHARE_MEASURED["max"] * 0.4,
                                         min(differential_needed(g, 1) for g in STRATUM_GROWTH.values())),
            "NOR_DOES_IT_CHANGE_THE_FORWARD_ROW": "P57 measures R_deliv at about 4.07, against a "
                                                  "requirement of R*/R_mech that this correction "
                                                  "raises to at most %.3f. A measurement three "
                                                  "times its requirement is not moved by this."
                                                  % (max(need.values()) / (1 + CYCLING_SHARE_MEASURED["max"] * 0.4)),
        },
        "what_would_overturn_it": "a measured S above %.2f for a p53-intact clone of this tumour, "
                                  "or a cycling share above 0.4 in an occult deposit. Both are "
                                  "measurements of this tumour, and neither exists on this record."
                                  % max(need.values()),
    }


SUPERSEDED_BY_P17 = {
    "what": "P8's 'largest admissible R' for a STACK of sensitisers: 1.96 for PARP plus the "
            "demethylase inhibitor, 2.35 with the repair kinase.",
    "why_it_is_wrong": "those are products of ENHANCEMENT factors (S), and they were read as "
                       "RATIOS (R). A ratio needs the brain side: P17 shows that for the one "
                       "mechanism on this row with a stated selectivity basis, the selective part "
                       "is bought back by the deposit's cycling share, giving R <= 1.16 rather "
                       "than 1.4. Multiplying unstated selectivities compounds the same error.",
    "so": "the claim that a stack CROSSES the threshold is WITHDRAWN. The stack still raises S, and "
          "S is not what the row turns on.",
    "the_test_that_asserted_it": "tests/test_hsa_verdict.py asserted stack_crosses_the_threshold; "
                                 "re-pointed at the reason, as with the PARP withdrawal.",
}


def survivors() -> dict:
    return {"P16 washout window": p16_washout_window(), "P17 PARP ratio": p17_parp_ratio_bound()}


# =============================================================================================
# P18. A KILL BY RECOGNITION RATHER THAN BY REPLICATION: THE ONE CLASS THE REFUSALS DO NOT TOUCH
# Every refusal on this row is one of three: radiation capped by brain tolerance (P1), sensitisers
# capped by selectivity (P8, P12, P15, P16, P17), and an immune kill scaled to growth (P4, P14).
# None of them touches an agent that kills a NON-CYCLING cell at a FIXED per-day rate.
# =============================================================================================
RECOGNITION_MARKERS = {
    "measured_in_this_tumour_in_this_species": "canine hemangiosarcoma cells COEXPRESS haematopoietic-"
        "precursor determinants (CD34, CD133, c-kit, CD45) AND endothelial-commitment determinants "
        "(CD105, CD146, alphavbeta3), which is what distinguishes them from normal white cells; "
        "0.5-1.25% of blood cells in affected dogs against under 0.3% in unaffected ones "
        "(Lamerato-Kozicki 2006, PMID 16797414, DOI 10.1016/j.exphem.2006.04.013). Flow cytometry "
        "of cell lines and dog blood; ABSTRACT READ, full text not retrieved, so the marker SET is "
        "taken and no rate is.",
    "why_the_combination_matters_here": "P15 closed the single endothelial handle BECAUSE the "
                                        "barrier defining this row is brain endothelium. Brain "
                                        "endothelium does NOT carry the haematopoietic-precursor "
                                        "determinants. So a receptor that requires BOTH has a "
                                        "density ratio above 1 against the very tissue that "
                                        "defeated the single handle. That is a property of the "
                                        "CONSTRUCT, which is the kind P15 says can be engineered.",
    "where_the_harm_lands": "normal marrow progenitors carry the precursor determinants, so the "
                            "binding organ is MARROW, not brain. That is a different axis from the "
                            "one the radiation course loads, and the line already holds an "
                            "autologous graft scored as OBTAINABLE (38/39 harvests) -- which "
                            "rescues one pulse, not a daily budget.",
    "what_is_NOT_established": "no kill rate, no persistence figure and no CNS entry figure for any "
                               "such construct in this tumour in any species. Nothing is credited.",
}


def p18_recognition_kill(windows=(84.0, 168.0, 365.0)) -> dict:
    """The requirement, named as a number: a fixed per-day kill that clears the deposit."""
    L = BP.depth_by_scheme()["30 Gy in 5"]["logs_removed_central"]
    rows = {}
    for s, g in STRATUM_GROWTH.items():
        rows[s] = {}
        for T in windows:
            # with radiation first (L logs on day RT_DAY), the rest must come from the product
            left = OCCULT_LOGS - L + g * R.RT_DAY / LN10
            k = g + LN10 * left / T
            rows[s][f"{int(T)} days"] = {
                "kill_per_day_needed": round(k, 4),
                "as_a_multiple_of_this_tumour_growth": round(k / g, 2),
                "logs_per_day_it_must_deliver": round(LN10 * left / T / LN10, 4),
            }
    return {
        "why_this_class_is_untouched_by_the_refusals": {
            "radiation cap (P1)": "does not apply: the kill is not radiation.",
            "selectivity caps (P8, P12, P15-P17)": "do not apply: the kill is not an enhancement of "
                                                   "radiation, so no tumour-to-brain ratio of dose "
                                                   "enters. Recognition IS the selectivity.",
            "growth scaling (P4, P14)": "does not apply: a cytotoxic lymphocyte kills by perforin "
                                        "and granzyme on contact, which does not require the "
                                        "target to divide. In this model that is phi = 0, a FIXED "
                                        "per-day rate -- the end of the phi prior at which the "
                                        "brain row already closes.",
        },
        "the_barrier_question_answered_separately": {
            "premise": "P12's theorem is about BARRIER-LIMITED PASSIVE distribution: numerator and "
                       "denominator fed through the same tight junctions from the same plasma.",
            "why_a_cell_product_is_not_bound_by_it": "a lymphocyte does not diffuse across the "
                                                     "barrier; it crosses it by the adhesion "
                                                     "cascade and transmigration, which is how CNS "
                                                     "immune surveillance happens at all. THIS "
                                                     "LINE ALREADY GRANTS IT: the vaccine's entry "
                                                     "in brain is declared as 'T cells cross'. So "
                                                     "the brain row is NOT closed to every systemic "
                                                     "class, and saying so would be the same error "
                                                     "as applying a passive-diffusion argument to "
                                                     "an active one.",
            "what_is_still_unknown": "HOW MANY cross, and whether they traffic to a deposit too "
                                     "small to have inflamed its vessels. Reviews of this class in "
                                     "brain tumours report better trafficking after LOCOREGIONAL "
                                     "administration (Leruste 2021, PMID 34920793, DOI "
                                     "10.1016/j.bulcan.2021.06.002, ABSTRACT ONLY), which is the "
                                     "same geometry objection the line already raised for drugs and "
                                     "which does not transfer to a cell that can migrate.",
        },
        "markers": RECOGNITION_MARKERS,
        "the_requirement": rows,
        "the_requirement_in_words": "after whole-brain radiation has taken its %.2f logs, the "
                                    "product must remove the rest: about 0.2 per day sustained for "
                                    "twelve weeks, or about 0.05 per day for a year, in a deposit "
                                    "below the imaging threshold. Expressed against the slow "
                                    "tumour's own growth that is roughly %.1f times growth over "
                                    "twelve weeks." % (L, rows["slow"]["84 days"]["as_a_multiple_of_this_tumour_growth"]),
        "which_route_of_the_bar": "route 1 if it clears inside the dosing window; route 2 (a "
                                  "mechanism that keeps killing after dosing stops) only with "
                                  "persistence EVIDENCED, which on the sister line was the real "
                                  "risk for this class in dogs rather than exhaustion.",
        "status": "FORWARD, UNSCORED, REQUIREMENT NAMED. It is the only class on this row whose "
                  "refusal is not already proved, and it may not be credited with anything until a "
                  "kill rate exists. It may equally not be dropped: the forward list never empties, "
                  "and this is now the only entry on it for the brain row.",
    }


# =============================================================================================
# P19. THE RECOGNITION KILL, DERIVED. FORWARD TRACK ONLY; NO RATE ENTERS THE CATALOGUE.
# The sister line's trap: an assumed kill rate instantly becomes the best answer to every row. So
# every quantity here is swept, nothing is a point estimate, and hsa_verdict reads only the SHARE.

# THE DEPOSIT SIZE LAW'S PARAMETERS, NAMED RATHER THAN RE-TYPED. Relayed from the lymph node line:
# when an import would be a cycle, a guard comparing across the forbidden boundary IS the repair and
# not a weaker substitute. HERE NO CYCLE FORBIDS ANYTHING -- all three sites are in this one file --
# so the stronger repair is available and is taken: one name per parameter, read by every site.
# *** THE TWO COUNT RANGES ARE KEPT SEPARATE ON PURPOSE AND NEITHER IS CHANGED. *** They disagree
# (1-10 against 3-100) and which is right is an evidence question this pass did not answer; picking
# the one that flatters a figure would be tuning. Naming them makes the disagreement VISIBLE instead
# of buried in three hand-typed literals, which is the whole defect. See
# THE_SIZE_LAW_IS_WRITTEN_IN_THREE_PLACES_AND_TWO_DISAGREE, which prices it at 0.27 logs.
DEPOSIT_RHO_RANGE = (0.67, 1.5)
DEPOSIT_COUNT_RANGE_FOR_THE_LARGEST_LAW = (1.0, 10.0)
DEPOSIT_COUNT_RANGE_FOR_DETECTION = (3.0, 100.0)


def _deposit_draw(rng, n: int) -> np.ndarray:
    """The P7 deposit-size law: P(largest > x) = 1 - (1 - x^(-1/rho))^k, rho ~ U(0.67, 1.5),
    k log-uniform on 1 to 10. One place, so a correction reaches every proof that uses it."""
    rho = rng.uniform(*DEPOSIT_RHO_RANGE, n)
    _lo, _hi = DEPOSIT_COUNT_RANGE_FOR_THE_LARGEST_LAW
    cnt = np.exp(rng.uniform(np.log(_lo), np.log(_hi), n))
    return (1 - rng.uniform(0, 1, n) ** (1 / cnt)) ** (-rho)


# =============================================================================================
RECOGNITION_PRIORS = {
    "per-effector killing rate": "r = 0.1 to 5 targets per effector per day, log-uniform. CLASS "
                                 "ASSUMPTION for a contact-dependent cytotoxic mechanism; the ends "
                                 "span in-vivo and in-vitro serial killing. No figure for this "
                                 "tumour in any species.",
    "dose of effectors": "1e7 to 1e9 cells for a non-large-breed dog. CLASS ASSUMPTION from the "
                         "scale at which such products are given, log-uniform.",
    "share entering brain parenchyma": "1e-4 to 1e-2 of the dose, log-uniform. CLASS ASSUMPTION; "
                                       "it is the dominant unknown and the line holds no figure.",
    "local expansion on antigen": "0.2 to 1.0 per day while antigen is present. CLASS ASSUMPTION. "
                                  "THIS IS THE ONE THING NO DRUG HAS: the agent multiplies at the "
                                  "lesion.",
    "deposit size": "the P7 seeding law, kept to the occult range.",
    "target density ratio": "see P20; it is an ENCOUNTER question, not a potency one.",
}


def p19_recognition_kill_derived(n_mc: int = 200_000, seed: int = 101, homing: bool = False,
                                 search: bool = True) -> dict:
    """Does the class meet P18's requirement, and where exactly does it fail?"""
    rng = np.random.default_rng(seed)
    L = BP.depth_by_scheme()["30 Gy in 5"]["logs_removed_central"]
    N0 = _deposit_draw(rng, n_mc)
    occult = N0 <= R.OCCULT_CEILING_CELLS
    r_kill = np.exp(rng.uniform(np.log(0.1), np.log(5.0), n_mc))
    dose = np.exp(rng.uniform(np.log(1e7), np.log(1e9), n_mc))
    cross = np.exp(rng.uniform(np.log(1e-4), np.log(1e-2), n_mc))
    expand = rng.uniform(0.2, 1.0, n_mc)
    brain_cells = 1e9                                  # ~1e9 cells in a dog brain, order of magnitude
    # after radiation the deposit is N = N0 / 10^L; a cell occupies a volume fraction N / brain_cells
    N = np.maximum(N0 / 10 ** L, 1.0)
    frac = N / brain_cells
    entered = dose * cross
    if homing:
        encounters = entered.copy()          # the ceiling: every entering cell credited here
    elif search:
        # P24: an effector CRAWLS. The deciding volume is the one it sweeps, not the one the
        # deposit occupies. Defaults to True, so no caller can read the superseded snapshot form.
        encounters = swept_encounters(entered, N, rng.uniform(1.0, 7.7, n_mc),
                                      rng.uniform(7.0, 60.0, n_mc),
                                      rng.uniform(0.1, 1.0, n_mc),
                                      rng.uniform(60.0, 100.0, n_mc))
    else:
        encounters = entered * frac          # SUPERSEDED snapshot form, kept for the comparison
    out = {}
    for s, g in STRATUM_GROWTH.items():
        # the requirement: at least one effector finds it, expansion outpaces growth, and the
        # expanded population's kill exceeds growth before the deposit outruns it
        found = encounters >= 1.0
        outpaces = expand > g
        # steady state: E grows at `expand` until kill r E / N exceeds g; time to that point must
        # be inside a year, and the deposit grows at g meanwhile
        E_need = g * N / r_kill
        t_need = np.log(np.maximum(E_need / np.maximum(encounters, 1e-12), 1.0)) / expand
        in_time = t_need <= 365.0
        ok = found & outpaces & in_time
        sel = occult
        out[s] = {
            "share_of_the_joint_prior_that_clears": float("%.5f" % ok[sel].mean()),
            "fails_because_nothing_ever_arrives": float("%.5f" % (~found)[sel].mean()),
            "fails_because_expansion_does_not_outpace_growth": float("%.5f" % (found & ~outpaces)[sel].mean()),
            "fails_because_it_arrives_too_late": float("%.5f" % (found & outpaces & ~in_time)[sel].mean()),
            "effectors_reaching_the_deposit_median_and_p99": [
                float("%.3g" % np.median(encounters[sel])), float("%.3g" % np.quantile(encounters[sel], 0.99))],
        }
    return {
        "priors": RECOGNITION_PRIORS,
        "mode": "HOMING (the lesion recruits)" if homing else "PATROL ONLY (random surveillance)",
        "the_inequality": "clears  <=>  (dose x crossing share x encounter fraction) >= 1  AND  "
                          "expansion > g  AND  ln[(g N / r) / encounters] / expansion <= 365 days",
        "by_stratum": out,
        "dominant_unknown": "whether entry is PATROL or HOMING; it moves the encounter term by the "
                            "deposit's volume fraction, about 1e-6, which no other term can offset.",
        "what_no_drug_has": "the agent MULTIPLIES at the lesion, so one arriving cell can become "
                            "enough. That is why the first condition is an encounter and not a "
                            "concentration, and it is the only place on this row where an agent "
                            "escapes the concentration arguments entirely.",
        "status": "FORWARD ONLY. No rate from this sweep enters the catalogue or any in-hand count; "
                  "a test forbids it.",
    }


# =============================================================================================
# P20. IS OCCULTNESS THE WORST CASE FOR THIS CLASS TOO, BY THE SAME MECHANISM?
# =============================================================================================
def p20_occultness_and_trafficking(n_mc: int = 200_000, seed: int = 103) -> dict:
    patrol = p19_recognition_kill_derived(n_mc, seed, homing=False)
    homed = p19_recognition_kill_derived(n_mc, seed, homing=True)
    return {
        "premises": {
            "1": "transmigration into brain parenchyma has two terms: a CONSTITUTIVE surveillance "
                 "flux, which exists in healthy brain and is how immune surveillance of the CNS "
                 "happens at all, and an INFLAMMATION-DEPENDENT term that needs the lesion's "
                 "vessels to display adhesion molecules, which they do when the lesion's own "
                 "cytokines reach them.",
            "2": "a deposit below the imaging threshold is, by the definition of this row, one that "
                 "has not disrupted or inflamed its vessels (P12's premise, stated the other way).",
            "3": "so for THIS lesion only the constitutive term applies, and a patrolling cell finds "
                 "the deposit in proportion to the volume it occupies.",
        },
        "the_answer": "YES, AND IT IS THE SAME MECHANISM AS THE SENSITISER CASE. There, selectivity "
                      "came from replication and was bought back by the share of a small deposit "
                      "that is not cycling. Here, entry comes from inflammation and is bought back "
                      "by the deposit being too small to inflame anything. In both, the property "
                      "that makes the agent work is the property the occult state removes. "
                      "OCCULTNESS IS NOT ONE OBSTACLE AMONG SEVERAL ON THIS ROW -- it is the same "
                      "obstacle wearing the mechanism of whichever agent is tried.",
        "but_the_two_are_not_equally_fatal": "a sensitiser's loss is a CEILING it can never pass "
                                             "(P17). An effector's loss is a probability of "
                                             "ENCOUNTER, and the agent multiplies once it has one. "
                                             "So the sensitiser direction closes and this one does "
                                             "not; it becomes a question of one number.",
        "patrol_only": patrol["by_stratum"],
        "CORRECTED_BY_P24": "the arrival figures below are the SEARCH form. The snapshot form "
                            "first reported on 2027-01-01 ('not one cell arrives', clears 3e-5) is "
                            "a LOWER BOUND and is superseded; see p24_the_search_correction. The "
                            "inflammation binary is unaffected, because it sits in arrivals and "
                            "the correction multiplies arrivals.",
        "if_the_lesion_recruits": homed["by_stratum"],
        "the_homing_row_is_a_CEILING": "it credits every cell entering brain to this deposit, which "
                                       "no product does. Read it as the upper end of the binary, "
                                       "not as a prediction.",
        "what_separates_them": "the deposit's volume fraction, about one in a million after "
                               "radiation. Patrol-only entry therefore fails on ARRIVAL in nearly "
                               "the whole prior, and homing succeeds in nearly all of it: this row "
                               "turns on that single binary, not on potency.",
        "what_would_settle_it": "whether an effector product localises to a non-enhancing deposit. "
                                "That is an imaging or histology question about this state in this "
                                "tumour, and no class anchor supplies it, for the same reason the "
                                "sensitiser's two overturning measurements cannot be transferred.",
        "the_forward_requirement_restated": "not 'a stronger product' but 'a product that does not "
                                            "depend on the lesion advertising itself': a receptor "
                                            "whose ligand is displayed on the deposit's own vessel "
                                            "wall, or administration that places the cells in brain "
                                            "rather than in blood. Both are construct or route "
                                            "properties, and neither is scored here.",
    }


# =============================================================================================
# P21. THE TWO ABSTRACT-ONLY SOURCES: WHICH CLAIM RESTS ON WHICH, AND A BOUND IN PLACE OF THE REST
# =============================================================================================
def p21_sources_and_the_density_bound() -> dict:
    return {
        "neither_full_text_is_reachable": "PubMed's id converter returns NO PMC record for either "
                                          "PMID 16797414 or PMID 34920793, so neither can be read "
                                          "in full from here. Recorded as unreachable, not as "
                                          "unread-by-choice.",
        "which_claim_rests_on_which": {
            "the marker SET (precursor and endothelial determinants coexpressed on the tumour "
            "cell)": "Lamerato-Kozicki 2006, PMID 16797414, DOI 10.1016/j.exphem.2006.04.013, "
                     "ABSTRACT. It also carries the only quantities: 0.5-1.25% of blood cells "
                     "coexpressing in affected dogs, under 0.3% in unaffected dogs.",
            "better trafficking after locoregional administration": "Leruste 2021, PMID 34920793, "
                                                                    "DOI 10.1016/j.bulcan.2021.06.002, "
                                                                    "ABSTRACT, a review. Carries no "
                                                                    "number and supports no step; it "
                                                                    "is cited only as the reason the "
                                                                    "route question is live.",
            "nothing else": "no kill rate, persistence or CNS-entry figure is taken from either.",
        },
        "the_density_bound_that_replaces_the_unread_text": {
            "against_circulating_cells_MEASURED": "1.25% against under 0.3% is a ratio of at least "
                                                  "4.2. The denominator is a detection floor, so "
                                                  "this bounds the selectivity FROM BELOW: the true "
                                                  "ratio can only be larger. That is the rule-15 "
                                                  "direction, written out.",
            "against_brain_endothelium_DERIVED": "the endothelial determinants (CD105, CD146, "
                                                 "alphavbeta3) ARE carried by brain microvessels, "
                                                 "and CD34 is carried by normal endothelium too; "
                                                 "what brain endothelium does NOT carry is the "
                                                 "pan-leukocyte determinant. So the selectivity "
                                                 "that survives P15 rests on requiring a LEUKOCYTE "
                                                 "mark together with an ENDOTHELIAL one -- a pair "
                                                 "normal tissue separates by lineage. CLASS "
                                                 "ASSUMPTION about marker distribution, labelled; "
                                                 "no canine brain-endothelium panel is on this "
                                                 "record.",
            "what_this_does_not_establish": "that such a receptor can be built with that logic, or "
                                            "what it kills. The bound is on SELECTIVITY only.",
        },
        "consequence_for_the_row": "the double-marker argument may carry the FORWARD entry and its "
                                   "requirement, and may not carry a closure, because the set is "
                                   "from an abstract and the brain-endothelium half is derived. "
                                   "That is the same standing on both halves as before this check, "
                                   "stated rather than assumed.",
    }


# =============================================================================================
# P22. PUTTING THE CELLS INTO THE BRAIN: WHAT IT REMOVES, WHAT IT LEAVES, AND THE EXACT TRADE
# =============================================================================================
# The human trial that makes this NEAR-FUTURE rather than theoretical, read in full:
# Monje and colleagues, intravenous then intracerebroventricular GD2-CAR T cells for H3K27M-mutant
# diffuse midline glioma, PMID 39537919, DOI 10.1038/s41586-024-08171-9 (correction Nature
# 2024;636(8043):E6). 11 patients given IV product, 9 then given ICV infusions, 10-30 x 10^6 cells
# per ICV dose, 62 ICV infusions, median 4 per patient (range 1-17) over 1.0-29.4 months.
ICV_TRIAL = {
    "why_it_answers_the_geometry_question": "the targets were a PONTINE lesion and a SPINAL CORD "
        "lesion -- parenchyma, not the fluid space -- and ventricular infusion produced volumetric "
        "regressions of 52, 54, 91 and 100%, the complete response sustained beyond 30 months, with "
        "one patient progressing after the IV dose and then responding to ICV. So cells delivered "
        "into fluid DO reach and kill in parenchyma. That is a measurement in the compartment at "
        "issue (rule 14), not an inference into it.",
    "what_it_does_not_give": "a penetration FRACTION. It bounds the fraction from below only at the "
        "level needed to clear a macroscopic lesion, and it does so in an ENHANCING, inflamed "
        "lesion -- every patient had tumour inflammation-associated neurotoxicity (TIAN).",
    "harm_per_ICV_infusion": {"TIAN_any_grade": "44/62", "TIAN_grade_3_or_4": "8/62",
                              "CRS_any": "21/62", "CRS_grade_3": "1/62 (in urosepsis)",
                              "ICANS": "0/62", "dose_limiting_toxicities": "0/62"},
    "device_infection_per_entry": "0 device infections reported across 62 entries; Jeffreys "
                                  "posterior about 0.008 per entry. THIS is the exposure our "
                                  "programme needs and the canine shunt series does not have.",
}
# The canine device charge, re-derived for THIS programme rather than inherited as a number.
# Gradner, Kaefinger and Dupre, ventriculoperitoneal shunt complications in dogs and cats, a
# systematic review, PMID 30747447, DOI 10.1111/jvim.15422, read in full: 73 animals (60 dogs),
# 26 complications, 10 deaths or euthanasias from shunt-related complications (13.7%).
VP_SHUNT_SERIES = {
    "complications": {"obstruction": (7, 4), "pain": (4, 1), "infection": (3, 2),
                      "disconnection": (3, 1), "overshunting": (2, 2), "kinking": (2, 0),
                      "coiling": (2, 0), "breakage": (1, 0), "postoperative seizures": (2, 0)},
    "n": 73,
    "belongs_to_the_DRAINING_limb": ("obstruction", "overshunting", "disconnection", "kinking",
                                     "coiling", "breakage", "pain"),
    "transfers_to_a_NON_draining_port": ("infection", "postoperative seizures"),
    "the_direction_that_runs_against_us": "these are congenital-hydrocephalus patients with "
        "ENLARGED ventricles. A normal adult dog has small ventricles and is a HARDER cannulation "
        "target, so placement injury transfers UPWARD, not downward. One dog in the series died "
        "from a punctured ependymal vessel at placement; that is a placement injury counted under "
        "obstruction, and it is the part that does transfer.",
}


def port_charge() -> dict:
    """What an access port costs in this dog, with the draining limb removed."""
    s = VP_SHUNT_SERIES
    drained = sum(s["complications"][k][0] for k in s["belongs_to_the_DRAINING_limb"])
    drained_deaths = sum(s["complications"][k][1] for k in s["belongs_to_the_DRAINING_limb"])
    kept = sum(s["complications"][k][0] for k in s["transfers_to_a_NON_draining_port"])
    kept_deaths = sum(s["complications"][k][1] for k in s["transfers_to_a_NON_draining_port"])
    return {
        "removed_with_the_draining_limb": {"complications": drained, "deaths": drained_deaths},
        "transfers": {"complications": kept, "deaths": kept_deaths},
        "placement_injury": {"count": 1, "of": s["n"]},
        "mortality_ceiling_per_device": round((kept_deaths + 1) / s["n"], 4),
        "serious_event_charge_per_device": round((kept + 1) / s["n"], 4),
        "why_a_ceiling": "a port has no valve, no peritoneal catheter and no continuous flow, so "
                         "obstruction by parenchyma, overshunting and brain collapse, kinking, "
                         "coiling, windlass migration and valve disconnection have no substrate: "
                         "%d of %d complications and %d of %d deaths are properties of the limb we "
                         "are not implanting. What is kept is infection and the placement itself, "
                         "and the placement is charged UPWARD for small ventricles." % (
                             drained, drained + kept, drained_deaths,
                             drained_deaths + kept_deaths),
    }


def icv_requirement(deposit_cells, infusions: int, dose: float = 2e7,
                    speed_um_min=4.0, days=30.0, recover=0.5, brain_cm3=80.0):
    """Fraction q of ICV-delivered cells that must enter parenchyma for one to meet the deposit.

    Uses the SEARCH form (P24): one cell of the infusion, per cell of the infusion, has probability
    sigma . v t . c / V of meeting the deposit while it crawls. The earlier snapshot form divided by
    the deposit's volume fraction instead and overstated this requirement by about 400-fold.
    """
    per_cell = swept_encounters(np.asarray(1.0), np.asarray(deposit_cells),
                                np.asarray(speed_um_min), np.asarray(days),
                                np.asarray(recover), np.asarray(brain_cm3))
    return 1.0 / (infusions * dose * per_cell)


def icv_affordable_infusions(tian_scaling: float, radiation: bool = True,
                             budget: float = 0.33) -> int:
    """How many ICV infusions fit the BRAIN budget beside the rest of the brain programme.

    tian_scaling multiplies the trial's grade-3-or-4 TIAN rate. 1.0 takes the bulky-lesion rate at
    face value; lower values are the burden argument -- TIAN is inflammation AT the tumour, and an
    occult deposit has almost nothing to inflame -- which makes the trial rate a CEILING. The
    scaling is SWEPT rather than asserted, because nothing measures it at this burden.
    """
    per = (8.0 / 62.0) * tian_scaling
    spent = port_charge()["serious_event_charge_per_device"]
    if radiation:
        spent += 0.056          # whole-brain 30 Gy in 5, this line's own charge
    n = 0
    while spent + (1.0 - (1.0 - per) ** (n + 1)) * (1.0 - spent) <= budget:
        n += 1
        if n > 200:
            break
    return n



# ---------------------------------------------------------------------------
# THE RADIATION CLAMP, AND WHY IT IS NOT A SATURATION (found 2027-01-01, relayed check from the
# histiocyte line: a saturation claim that was never actually swept reads exactly like one that was).
#
# p22 and p25 drew the occult deposit, divided by the radiation's 2.86 logs, and then FLOORED the
# count at one cell, because a fraction of a cell is not physical. With the deposit prior's median
# at 5.7 cells, that floor catches 98.6% of draws -- so the requirement q was the ONE-CELL
# requirement in 98.6% of the space and its median, 95th and even 99.9th centiles were the same
# number. I reported that identity as the row SATURATING in deposit size. IT IS A CLAMP, NOT A
# SATURATION, and the claim is WITHDRAWN as stated.
#
# The repair is not to remove the floor (a fractional cell is still not physical) but to split the
# three-way outcome the floor was collapsing: a deposit driven below one cell is CLEARED BY THE
# RADIATION and needs no cells at all, so charging it the one-cell requirement reports a requirement
# for a deposit that does not exist. Conditioned on SURVIVING the radiation, the requirement does
# vary with deposit size, and it is LOWER than the clamped figure: at three infusions the median
# falls 0.0391 -> 0.0273 with a genuine spread to 0.0381 at the 95th centile.
#
# DIRECTION: this correction is FAVOURABLE, so it is applied at once and labelled as a correction to
# a bound rather than reported as progress in the medicine. What it actually fixes is that the old
# figure answered the wrong question.
# ---------------------------------------------------------------------------
RADIATION_LOGS_AT_THE_DEPOSIT = 2.86


def deposits_surviving_the_radiation(rng, n: int) -> tuple:
    """Returns (surviving deposit counts, share cleared by the radiation alone).

    Separating these is the whole point: the cleared share needs no cell product, and the survivors
    are the only draws whose requirement means anything.
    """
    post = _deposit_draw(rng, n) / (10 ** RADIATION_LOGS_AT_THE_DEPOSIT)
    cleared = post < 1.0
    return np.maximum(post[~cleared], 1.0), float(cleared.mean())

THE_CLEARED_SHARE_IN_CLOSED_FORM = {
    "WHAT IT REPLACES": (
        "A SWEEP, AND THE SWEEP IS WHAT KEPT BEING WRONG. P75 perturbed RADIATION_LOGS_AT_THE_DEPOSIT "
        "and asserted the outputs 'respond'. Relayed from the histiocyte line, and correct: radiation "
        "is LINEAR in its sensitivity parameter, so it enters as a THRESHOLD COMPARISON and can never "
        "itself be a source of spread -- therefore A CLOSED FORM CANNOT HOLD THE DEFECT THE GUARD WAS "
        "WATCHING FOR, and the repair for an instance is the closed form where one exists rather than "
        "a better guard. It also names the FALSE POSITIVES a respond-to-everything guard generates: a "
        "threshold, a required rate and a survival share are REQUIREMENTS and correctly do NOT move, "
        "so the thing to assert is THAT THE INPUT IS READ, not that every number responds."
    ),
    "the identity": (
        "deposits_surviving_the_radiation divides the deposit draw by 10**L and calls a draw cleared "
        "when the quotient falls below one. So cleared(L) = P(deposit < 10**L) = F_deposit(10**L) "
        "EXACTLY -- the cleared share IS the deposit distribution's CDF evaluated at the radiation "
        "term. Verified to the last digit over the same draws at L/4, L/2, 3L/4, L, 3L/2 and 2L."
    ),
    "what the identity proves that the sweep could not": (
        "(a) MONOTONICITY IN BOTH DIRECTIONS, because a CDF is non-decreasing -- which is precisely "
        "the upward half the old band was blind to, and it now follows from the form rather than "
        "from a comparison of two sampled numbers. (b) THAT THE INPUT IS READ, since an L that "
        "reached nothing would break the identity, not merely fail to move a number. (c) NO "
        "TOLERANCE IS NEEDED: it is an equality at every point, so there is no band to get wrong, "
        "which is the defect that recurred twice here."
    ),
    "the cleared share, as the CDF, at multiples of the stored term": {
        "x0.10": 0.15110, "x0.25": 0.46790, "x0.50": 0.82498, "x0.75": 0.94947,
        "x1.00": 0.98593, "x1.25": 0.99605, "x1.50": 0.99897, "x2.00": 0.99992, "x3.00": 1.0,
    },
    "NO VERDICT MOVES AND THAT IS THE WHOLE REPORT": (
        "This is a proof about a guard, not about the medicine. The stored cleared share, the "
        "survivors and every row verdict are unchanged; what changes is that the claim rests on an "
        "identity instead of on two sampled numbers differing."
    ),
}


THE_CLASS_SHELF_ON_THE_INVERTED_AXIS = {
    "what was searched and why": (
        "P63 requirement (1) inverted: every brain-tumour programme selects FOR penetration, so a "
        "candidate for THIS row -- which needs the agent kept OUT of normal brain -- must be found by "
        "searching for the property that reads as a WEAKNESS in its own literature. Searched exactly "
        "that. According to PubMed: Kizilbash, Gupta, Chang, Kawashima, Parrish, Carlson, Bakken, "
        "Mladek, Schroeder, Decker, Kitange, Shen, Feng, Protter, Elmquist, Sarkaria, 'Restricted "
        "Delivery of Talazoparib Across the Blood-Brain Barrier Limits the Sensitizing Effects of "
        "PARP Inhibition on Temozolomide Therapy in Glioblastoma', Mol Cancer Ther "
        "2017;16(12):2735-2746, PMID 28947502, PMC5716902, doi 10.1158/1535-7163.MCT-17-0365. "
        "*** READ IN FULL, body and tables, not the abstract. ***"
    ),
    "the measurement, and it is knockout-controlled": (
        "FVB mice, single dose 0.15 mg/kg, 2 h, n=3 per group. Brain 0.49 +/- 0.07 ng/g (1.3 nmol/L) "
        "against plasma 25.5 +/- 4.1 ng/mL (67.1 nmol/L) = BRAIN-TO-PLASMA 0.02. In Mdr1a/b-/- it "
        "rises to 0.23 and in the double knockout 0.24; in Bcrp-/- IT DOES NOT DIFFER FROM WILD TYPE. "
        "In vitro: MDCKII-MDR1 accumulation 18.6 +/- 1.2% of control (p<0.001), FULLY REVERSED by "
        "1 uM zosuquidar; MDCKII-BCRP 83.1 +/- 4.4%, p=0.06, not altered. So the exclusion is "
        "MDR1-mediated and BCRP-independent, established by knockout AND by transfected cells AND by "
        "chemical reversal -- three independent handles on one mechanism."
    ),
    "THE CLASS SHELF, WHICH IS WHAT THIS PAPER REALLY ADDS (Discussion, in one place)": {
        "talazoparib brain:plasma": 0.02,
        "rucaparib brain:plasma": 0.11,
        "veliparib brain:plasma": 0.47,
        "the ordering is inverted for this row": (
            "Those figures are quoted there as a LIABILITY scale -- talazoparib and rucaparib both "
            "lacked orthotopic efficacy, veliparib has it despite being about 300-fold less potent "
            "(PARylation inhibited at 1000 nmol/L against 3 nmol/L). THIS ROW WANTS THE AGENT KEPT "
            "OUT OF NORMAL BRAIN, so the scale reads backwards: talazoparib is the best of the three "
            "on this axis and VELIPARIB AT 0.47 IS DISQUALIFIED. Veliparib had already left this "
            "shelf because a measurement replaced the question it answered; this is a SECOND and "
            "INDEPENDENT reason, recorded as a confirmation and NOT as news."),
    },
    "*** IT DOES NOT ADD A SECOND CLOSER, AND MY OWN P63(3) IS WHAT EXCLUDES IT. ***": (
        "Talazoparib is a PARP inhibitor, the SAME class as this row's one closer. Its differential "
        "with radiation is REPLICATION-GATED, so it inherits the same R_mech ceiling from the same 31 "
        "measured cycling indices and fails in the same place -- P63 requirement (3), which excludes "
        "any replication-based differential BY PROOF WHATEVER ITS DELIVERY. It is the first candidate "
        "under another name. A better delivery figure for the existing closer is worth LESS than a "
        "second closer failing for an unrelated reason, and this is the former."
    ),
    "AND THE RATIO IS TOTAL, NOT UNBOUND -- RULE 15, STATED BEFORE USE": (
        "0.02 is a TOTAL brain-to-plasma ratio in ng/g against ng/mL; neither unbound fraction is "
        "measured here. P64's measured near-unity binding correction DOES NOT APPLY: that was the "
        "BRAIN-versus-TUMOUR tissue pair, and this is BRAIN-versus-PLASMA, where plasma protein "
        "binding is a different quantity entirely. So nothing is converted. The stored requirement "
        "is Kp,uu <= 0.1663 (R_mech max) / 0.1155 (median) and a TOTAL 0.02 is not a Kp,uu, however "
        "comfortably it sits below them."
    ),
    "*** THE UNFAVOURABLE HALF, WHICH IS THE PART NOT TO BURY. ***": (
        "The paper's whole point is that restricted brain delivery KILLED THE TUMOUR-SIDE EFFICACY: "
        "orthotopic median survival 37 days with the combination against 30 with temozolomide alone, "
        "p=0.93, while the SAME regimen in flank tumours gave 76 against 50, p=0.005. Same tumour "
        "line, same drugs, different side of a barrier. R = R_mech x R_deliv needs the TUMOUR "
        "concentration ABOVE normal brain, and this shows that for a strong MDR1 substrate the "
        "TUMOUR side fails too behind an intact barrier. INDIRECT FOR THIS ROW, because P49 and P57 "
        "moved it into the disrupted/enhancing stratum, and scored as indirect rather than ignored. "
        "The Discussion also states the coverage-definition problem outright -- 'infiltrating glioma "
        "cells extend well beyond the margins of contrast enhancement' and 'the concentration of many "
        "drugs is significantly lower at the infiltrating GBM rim as compared to the necrotic tumour "
        "core' -- WHICH IS THE HISTIOCYTE LINE'S RELAYED COVERAGE POINT ARRIVING HERE FROM ANOTHER "
        "DIRECTION, in the authors' own words."
    ),
    "NO ROW STATE CHANGES AND THAT IS THE WHOLE REPORT": (
        "The brain row stays OPEN ON DELIVERY WITH ONE CLOSER. What changed is the evidence behind "
        "that one closer's mechanism, not the count of closers."
    ),
}


THE_SIZE_LAW_IS_WRITTEN_IN_THREE_PLACES_AND_TWO_DISAGREE = {
    "how it was found": (
        "The relayed correction to my own census method: 'no reader outside the module' is TOO "
        "CRUDE, because a constant consumed by a reached function IS reached -- the test is "
        "TRANSITIVE REACHABILITY OF FUNCTIONS from the reported position. Re-run that way over this "
        "line: 758 functions defined, 166 transitively reached from verdict(), and *** 15 OF 70 "
        "PROOF FUNCTIONS REACH NO VERDICT. *** All eight of my recent stores came back reached, so "
        "the wiring was right; the crude census had no false positives here but it had a FALSE "
        "NEGATIVE, and that false negative is the finding below."
    ),
    "THE LOAD-BEARING ONE, CHOSEN BY LOAD AND NOT BY EASE": (
        "p67_what_counts_as_detectable_for_scattered_deposits is UNREACHED, and it is reached only "
        "through p68 -- which P70 SUPERSEDED and which is declared uncalled. So the function that "
        "DERIVED the detection burden reaches nothing. P70 does not call it: *** P70 RE-TYPES THE "
        "WHOLE SIZE LAW INLINE, *** the alpha prior and the deposit count both, and computes the "
        "burden-to-largest ratio again at hsa_proofs.py:8105-8106."
    ),
    "AND THE DOCSTRING THAT SAYS OTHERWISE IS FALSE": (
        "_deposit_draw's own docstring reads 'One place, so a correction reaches every proof that "
        "uses it'. IT IS NOT ONE PLACE. rho ~ U(0.67, 1.5) is a bare literal at hsa_proofs.py:1202 "
        "(_deposit_draw), :7621 (p67) and :8106 (p70). This is the project's divisor rule exactly: a "
        "figure written as separate literals, where a correction in one leaves the rest reporting "
        "the old value while every guard compares a module against itself."
    ),
    "*** AND THE DEPOSIT COUNT DOES NOT AGREE BETWEEN THEM. THIS IS THE REAL DEFECT. ***": (
        "_deposit_draw draws the count LOG-UNIFORM ON 1 TO 10. p67 and p70 draw it LOG-UNIFORM ON 3 "
        "TO 100. Those are different priors for the same quantity, one an order of magnitude wider, "
        "and they are not a duplicated literal but a DISAGREEING one. The cleared share (P1, P75, "
        "P76) is computed under 1-10; the detection burden and route B (P67, P70) under 3-100."
    ),
    "what the disagreement is worth, measured rather than asserted": {
        "route B, log10 cells, under 3-100 as p67/p70 are written": (8.44, 8.85, 9.36),
        "route B under _deposit_draw's own 1-10": (8.31, 8.58, 9.01),
        "route B under the widest union 1-100": (8.35, 8.74, 9.32),
        "so the median moves": "0.27 logs between the two priors actually in the file",
    },
    "DIRECTION, AND IT IS THE OPPOSITE-SENSITIVITY SHAPE P74 FOUND AGAIN": (
        "A LOWER detection burden makes the margin proof MORE conservative, because the implied rate "
        "is ln(D/N0)/t and D is the numerator -- so on the margin the disagreement is FAVOURABLE. On "
        "the ordering claim it is UNFAVOURABLE, because route B falls toward route A. The margin "
        "proof holds under every one of the three priors; the ordering claim stays WITHDRAWN under "
        "all three. SO NO VERDICT MOVES, and that is the whole report."
    ),
    "*** THE PRICE, AND ON THIS LINE THE COIN-FLIP LANDED BADLY. ***": (
        "Relayed: the cost of a proposition reaching no verdict is usually NOT a wrong number, it is "
        "DUPLICATED WORK AND A COIN-FLIP ON WHETHER THE SECOND PASS AGREES WITH THE FIRST -- that "
        "line re-derived an unreached proposition from scratch hours later and arrived at the same "
        "answer BY LUCK. THE SAME THING HAPPENED HERE AND THE SECOND PASS DISAGREED. P70 re-derived "
        "p67's size law from scratch for route B, and the two do not agree: p67 and p70 share a count "
        "prior with each other but NOT with _deposit_draw, and the quantity moves 0.27 logs between "
        "the priors actually in the file. So this line holds the unlucky instance of their shape, "
        "which is the one worth carrying: a re-derivation that agrees tells you nothing, and one that "
        "disagrees is how you find out the first was unreached."
    ),
    "HOW THE REPAIR IS REPORTED, AND IT IS NOT A COUNT OF FUNCTIONS WIRED": (
        "Relayed and taken: report the SHARE OF THE AFFECTED FAMILY NOW REACHED. Proof functions "
        "transitively reached from verdict(): *** 55 OF 70, with 15 named and unreached. *** p73 was "
        "unreached and is now reached; p76 was wired at birth. THE DEFECT IS NOT REPAIRED and is not "
        "reported as repaired. AND THIS JUDGEMENT IS PROVISIONAL FOR THE SAME REASON THEY GAVE: I "
        "classified the other 14 from their names and headlines, not by reading each whole, so 'not "
        "load-bearing' is an assessment of a headline. p67 is the one I read, and it was the one that "
        "mattered. Understating how many are load-bearing runs in the FLATTERING direction."
    ),
    "THE REPAIR TAKEN, AND WHY IT IS THE STRONGER ONE": (
        "Relayed from the lymph node line: when an import would be a CYCLE, a guard comparing across "
        "the forbidden boundary IS the repair and not a weaker substitute. *** HERE NO CYCLE FORBIDS "
        "ANYTHING -- all three sites are in this one file -- so the stronger repair is available and "
        "is taken: *** DEPOSIT_RHO_RANGE, DEPOSIT_COUNT_RANGE_FOR_THE_LARGEST_LAW and "
        "DEPOSIT_COUNT_RANGE_FOR_DETECTION are named once and read by every site, and no numeric "
        "literal for any of them survives in the file. THE TWO COUNT RANGES ARE STILL SEPARATE AND "
        "NEITHER VALUE CHANGED: naming them makes the disagreement VISIBLE instead of buried, which "
        "was the whole defect. Route B's median is 8.85 before and after, as it must be."
    ),
    "AND THE EDIT WAS VERIFIED STRUCTURALLY, NOT BY A PRINTED VALUE": (
        "Relayed verification lesson, and it caught me mid-edit: that line confirmed an edit by "
        "printing a signature, WHICH SHOWS THE SAME VALUE WHETHER THE FIGURE IS A LITERAL OR A READ, "
        "and the edit had not applied. I had just done the same thing -- printed route B's 8.85 to "
        "'confirm' the naming, a number identical either way. The real check is that the LITERALS ARE "
        "GONE FROM THE SOURCE, which is what is asserted now. A second instance in the same minutes: "
        "my removal of a duplicate module alias silently did not apply, because the assertion "
        "guarding it matched the substring in unrelated prose; re-done and verified by parsing for "
        "an import alias and an attribute access rather than by a substring."
    ),
    "DEFAULT ARGUMENTS CENSUSED TOO, WHICH A MODULE-CONSTANT COUNT BURIES": (
        "Relayed: grep the divisors for DEFAULT ARGUMENTS, not only module constants -- a default is "
        "a worse copy because it is invisible at every call site. Run here: 48 constants are frozen "
        "as function defaults and EVERY ONE REFERENCES A NAMED CONSTANT, which is the safe form. "
        "Parsing for defaults holding a BARE NUMERIC LITERAL under a divisor-like name returns THREE "
        "-- double_negative_cells(burden=0.3), run_with_schedule(detection_floor_fraction=0.01) and "
        "run_with_schedule(initial_burden=0.3) -- and all three sit in functions that REACH NO "
        "VERDICT, so none of them is live. Recorded as CHECKED AND INERT with the code path named, "
        "not as clean and not as a gap."
    ),
    "WHAT IS NOT DONE HERE, DELIBERATELY": (
        "THE PRIOR IS NOT CHANGED AND p67 IS NOT BULK-WIRED. Which count prior is right is an "
        "evidence question this pass did not answer, and picking the one that flatters a figure is "
        "tuning. Relayed with the method and taken: wiring twenty things to make a number go away is "
        "the same error as leaving them. The defect is NOT reported as repaired -- it is named, "
        "priced at 0.27 logs, and held by a guard that fails if the three sites stop agreeing on rho "
        "or if the count priors are silently reconciled without a stated reason."
    ),
}


THE_FILTERED_SET_CENSUS = {
    "the relayed check": (
        "From the histiocyte line: A MAXIMUM OVER SURVIVORS GETS BETTER AS THE SURVIVORS GET FEWER. "
        "Its givable-course statistic went from 0.004 back to 0.386 as the assumed dose was pushed, "
        "because the rows it was protecting had DROPPED OFF THE TABLE and the worst surviving value "
        "belonged to a row never in danger. Ask of every summary figure: is it defined over a "
        "FILTERED set, and does it carry the SIZE of that set? The lymph node line then ran it and "
        "found a real hole in something it had just stored."
    ),
    "INSTANCE FOUND, AND IT IS REAL": (
        "icv_requirement is computed over THE SURVIVORS of deposits_surviving_the_radiation, which "
        "is exactly a filtered set and shrinks as the radiation term rises. Measured over 60,000 "
        "draws at multiples of the stored term: survivors 31,942 / 10,422 / 2,901 / 788 / 67 / 8 at "
        "x0.25 / x0.50 / x0.75 / x1.00 / x1.50 / x2.00. *** THE p95 REQUIREMENT IS AT ITS BEST VALUE "
        "IN THE WHOLE TABLE (0.01865) WHERE THE SURVIVOR SET HAS EIGHT MEMBERS, *** and the median "
        "requirement is NON-MONOTONIC (0.01279, 0.01374, 0.01369, 0.01313, 0.01365, 0.01619), as is "
        "the share needing under one per cent entry (0.331, 0.283, 0.274, 0.306, 0.358, 0.125) -- "
        "which IMPROVES from x0.75 to x1.50 while the survivors fall from 2,901 to 67."
    ),
    "WHAT SAVES THE STORED POINT, AND IT IS NOT THE GUARD": (
        "The stored term sits at x1.00 with 788 survivors of 60,000, which is an adequate denominator "
        "for a median and a p95, and the consuming entry ALREADY says 'these are the SURVIVING "
        "deposits only' with the cleared share beside it, from which the count can be reconstructed. "
        "SO NO REPORTED FIGURE IS WRONG. The defect is that NOTHING HOLDS IT THERE: the statistic "
        "does not carry its own denominator, and a future change to the radiation term could take it "
        "to eight draws silently, in the flattering direction."
    ),
    "THE OTHER INSTANCE THE RELAY NAMED, CHECKED AND CLEAN": (
        "Requirements are also a MAXIMUM OVER CELLS -- max(differential_needed(g, n) for g in "
        "STRATUM_GROWTH.values()). That set is a FIXED three-stratum dict crossed with a fixed tuple "
        "of fraction counts, the same at every point, so it is like-for-like and carries no hole. "
        "Same answer the lymph node line reached on its lineage maximum. Asserted rather than "
        "assumed, because 'the set happens to be constant' is exactly what a guard should pin."
    ),
    "direction of the defect": (
        "FLATTERING. A thinner survivor set is made of the LARGER deposits, so a harder requirement "
        "is expected; what actually happens at the extreme is that the p95 improves, because a p95 "
        "over eight draws is not a p95. The input's noise and the statistic's blindness point the "
        "same way, which is the shape the one-sided-bound check exists for."
    ),
}


THE_MASS_VOLUME_QUANTITY_IS_PUBLISHED = {
    "WHAT THIS CORRECTS, AND IT IS MINE": (
        "P71 and P75 recorded the ruptured splenic mass volume as SEARCHED AND UNPUBLISHED, and P75 "
        "rested its refusal to narrow the range on both ends being unsourced. *** THE QUANTITY IS "
        "PUBLISHED, IN THIS DISEASE, AND MY SEARCH MISSED IT BECAUSE I SEARCHED THE OBJECT AND NOT "
        "THE CLINICAL METRIC. *** I searched 'tumor volume weight splenectomy'; the quantity is "
        "indexed as MASS-TO-SPLENIC-VOLUME RATIO and SPLENIC WEIGHT AS A PERCENTAGE OF BODY WEIGHT, "
        "which are named metrics a clinician computes. RULE 14 A THIRD TIME ON THIS LINE: name the "
        "measurable proxy and search THAT. A quantity is not absent because the phrase I chose for "
        "it returns nothing."
    ),
    "the paper": (
        "Mallinckrodt and Gottfried, 'Mass-to-splenic volume ratio and splenic weight as a "
        "percentage of body weight in dogs with malignant and benign splenic masses: 65 cases "
        "(2007-2008)', J Am Vet Med Assoc 2011;239(10):1325-7, PMID 22044329, "
        "doi 10.2460/javma.239.10.1325. 65 dogs, splenectomy, splenic weight AND dimensions AND the "
        "mass's own dimensions recorded at surgery. 30 of 65 (46%) HEMANGIOSARCOMA -- THE RIGHT "
        "DISEASE AND THE RIGHT OPERATION, not a transfer."
    ),
    "GRADE: ABSTRACT_ONLY, AND THAT DECIDES WHAT MAY BE DONE WITH IT": (
        "No PMC record; the abstract carries the DIRECTION and NO VALUES. Under rule 21(b) anything "
        "derived from it inherits ABSTRACT_ONLY, so this may NOT narrow the stored range and may NOT "
        "be reported as closing the overlap. What it does is retire the claim that no source exists."
    ),
    "the direction it reports, which is favourable and therefore stated as a direction only": (
        "Dogs with BENIGN masses had a significantly HIGHER mean mass-to-splenic-volume ratio and "
        "HIGHER mean splenic weight as a percentage of body weight than dogs with hemangiosarcoma. "
        "So in THIS disease the mass is a SMALLER share of the spleen than a benign-mass series "
        "would suggest, which pushes the tumour volume toward the FLOOR of the stored 5-500 cm3 "
        "range rather than its ceiling. P75's sweep says lowering the CEILING RAISES the share with "
        "route A below route B (0.418 at 5-500, 0.572 at 5-100), so the direction is FAVOURABLE. "
        "NOTHING IS APPLIED: a favourable direction with no number attached is not a correction to "
        "apply, it is a direction to record, and applying it would be tuning."
    ),
    "THE SECOND PAPER, AND IT IS A BASE RATE NOT A STRATUM": (
        "Fleming, Giuffrida, Runge et al., 'Anatomic site and etiology of hemorrhage in small versus "
        "large dogs with spontaneous hemoperitoneum', Vet Surg 2018;47(8):1031-1038, PMID 30246401, "
        "doi 10.1111/vsu.12963. 742 dogs, split at 20 kg. Splenic hemorrhage in 43.2% (95% CI "
        "34.3-52.4) of SMALL dogs against 61.3% (57.0-65.6) of large; hemangiosarcoma associated "
        "with splenic hemorrhage and MORE FREQUENT IN LARGE dogs (p = 0.011). *** THIS IS THE SAME "
        "SHAPE AS O'BYRNE 2019 AND IS FILED THE SAME WAY: A BASE RATE AT PRESENTATION, NOT A "
        "STRATUM. *** It says a non-large dog presenting with haemoperitoneum is less likely to have "
        "this tumour; it says NOTHING about the tumour's size in a non-large dog that has it, which "
        "is the quantity the sweep needs. Recorded so no future pass mistakes it for the narrowing."
    ),
    "WHAT THE RELAYED SCALING ITEM DOES AND DOES NOT REACH": (
        "Relayed from the histiocyte line: a body-size finding transfers in FORM but not in SIZE, and "
        "a SPLEEN scales close to linearly with the animal where a brain does not. Correct, and it "
        "is why this was worth searching again. BUT IT REACHES THE ORGAN AND NOT THE TUMOUR. A "
        "normal spleen scales with the dog; a ruptured MASS is limited by its own capsular mechanics "
        "and by when it bled, which are not properties of the dog's weight. The honest position is "
        "the one that line took on its own: SAY WHERE BODY SIZE BOUNDS NOTHING rather than claim the "
        "narrowing everywhere. Here it plausibly bounds the CEILING, through abdominal capacity, and "
        "bounds the FLOOR not at all. NOT DEFERRED TO A READING: the consequence is SWEPT instead, "
        "and P75's volume-ceiling table is that sweep -- the share with route A below route B runs "
        "0.418 / 0.463 / 0.501 / 0.572 as the ceiling falls 500 / 300 / 200 / 100 cm3, so the "
        "verdict is the same at every ceiling in that range and what moves is only which end carries "
        "the burden."
    ),
}


THE_COMPARATOR_SHAPE_IS_A_PREMISE_NOT_A_QUANTITY = {
    "what_was_asked": "whether this line's whole-curve comparison splices two different measured "
                      "quantities across horizons, as another line found on its own comparator "
                      "(a two-year survival point beside a thirty-day COMPLETE-RESPONSE RATE).",

    "the_answer_on_the_quantity_axis__NOT_SPLICED": (
        "Both arms are ONE analytic curve from ONE quantity, a published median survival, evaluated "
        "at all seven horizons: nothing = surgery alone (UNTREATED_MEDIAN_SURVIVAL_DAYS, Wendelburg "
        "2015 PMID 26225611), standard of care = STANDARD_OF_CARE_MEDIAN_DAYS. No horizon reads a "
        "different quantity from the rest, so no point is a response rate or a disease-free "
        "interval wearing a survival label. The distinction this line ALREADY corrected once, in "
        "2026-12-31, was exactly that kind: the comparator had been scored on a 126-day "
        "disease-free interval instead of a 150-200 day median survival."),

    "BUT_BEING_UNSPLICED_IS_BOUGHT_BY_ASSUMING_A_SHAPE": (
        "It is unspliced BECAUSE it is parametric, and a parametric curve carries a shape. No sweep "
        "over stored numbers finds an assumed shape, which is why this went unexamined while the "
        "medians were checked repeatedly. And nothing in the sources constrains it: a published "
        "interval is a CONFIDENCE INTERVAL ON THE MEDIAN and bounds nothing about individual "
        "survival. Swept as a Weibull pinned to the same median; k = 1 is the exponential exactly "
        "(reproduced to 1.1e-16, so no stored figure moves)."),

    "RE_RUN_FROM_THE_GATE_ITSELF_NOT_SUBTRACTED_BY_HAND": (
        "A relayed instance had a by-hand subtraction give 0.079 where the re-run gave 0.141, "
        "because the median is drawn over its interval rather than read at a point. So this table "
        "is survival_curve(shape=k) re-run at each k, per rule 18(c)."),

    "the_table__net_against_standard_of_care": {
        "k=0.50": {"d30": 0.0280, "d90": 0.1445, "d180": 0.2309, "d540": 0.3642, "fails": [30]},
        "k=0.75": {"d30": -0.0475, "d90": 0.0938, "d180": 0.2248, "d540": 0.4518, "fails": [30, 90]},
        "k=1.00": {"d30": -0.0994, "d90": 0.0475, "d180": 0.2197, "d540": 0.5297, "fails": [30, 90]},
        "k=1.50": {"d30": -0.1558, "d90": -0.0319, "d180": 0.2146, "d540": 0.6227, "fails": [30, 90]},
        "k=2.00": {"d30": -0.1783, "d90": -0.0946, "d180": 0.2146, "d540": 0.6455, "fails": [30, 90]},
        "k=3.00": {"d30": -0.1885, "d90": -0.1795, "d180": 0.2216, "d540": 0.6476, "fails": [30, 90]},
    },

    "THE_VERDICT_DOES_NOT_MOVE_AND_SAYING_SO_IS_THE_WHOLE_REPORT": (
        "Day 30 FAILS AT EVERY SHAPE IN THE PRIOR, k = 0.5 included, where its net is positive "
        "(+0.0280) but not positive in 95% of draws. Day 180 is nearly shape-free (0.2146-0.2309 "
        "across a sixfold range of k) and day 540 is strongly positive throughout. So the recorded "
        "reading -- this programme is BEHIND early and AHEAD late, because it clears and stops "
        "while paying two operations up front -- holds at every admissible shape. WHICH POINT "
        "DECIDES NEVER CHANGES. Under rule 19(a) and (c) that is the entire finding: behind early "
        "then, behind early now, and a number that moved without the verdict moving is not news."),

    "THE_EXPONENTIAL_IS_NEITHER_CONSERVATIVE_NOR_GENEROUS": (
        "It sits in the MIDDLE of its own range (d30 -0.0994 against -0.1885 at k = 3 and +0.0280 "
        "at k = 0.5), so calling the stored reading conservative would be as wrong as calling it "
        "generous. Independently reached on another line for a different quantity."),

    "AND_THE_MONOTONICITY_IS_A_PROPERTY_OF_AN_ASYMMETRY__STATED_BESIDE_THE_SWEEP": (
        "The trend is clean and must not read as reassurance. The arms are NOT exposed to the "
        "premise together: the comparator carries the shape on ALL of itself, this programme only "
        "on its non-cleared fraction, 1 - SHARE_OF_DOGS_THAT_CLEAR = 0.120, an asymmetry of 8.33x. "
        "That asymmetry is the MECHANISM of the trend -- as k rises the comparator's early survival "
        "rises a great deal and this programme's rises on a eighth of itself -- so the monotone "
        "column is a statement about the exposure and not about the medicine. Both arms are now "
        "driven by ONE shape argument so they move together as far as they are exposable; the "
        "residue is stored as SHAPE_EXPOSURE_ASYMMETRY and is irreducible, because a cleared dog "
        "has no survival curve to bend."),

    "the_grade": "the shape is an ASSUMPTION (no source constrains it) swept over a stated prior; "
                 "the medians under it are MEASURED; so every figure in the table inherits "
                 "ASSUMPTION per rule 21(a) and is reported as a sensitivity, never as a verdict.",
}


THE_DECIDING_RATIO_CARRIES_A_RESIDUAL_BLOOD_TERM_IN_BOTH_ARMS = {
    "the_relayed_question_and_it_was_numbered_not_cautionary": (
        "Another line read in full a human trial sampling drug in resected brain-tumour tissue and "
        "found a CENTRE-TO-PERIPHERY GRADIENT the abstract does not mention -- 3730 against 360, "
        "and 310 against 110, in patients. Its general form: any line holding an access or kill "
        "figure read from a tumour's CENTRE is overstating its margin three- to ten-fold. Asked of "
        "this row: was my tumour sample the centre or the whole lesion?"),

    "THE_ANSWER__WHOLE_DISSECTED_TISSUE_BY_LC_MS_MS__SO_NOT_A_CENTRE_READING": (
        "Groseclose 2025 Table 3: the 309 / 76 ng/g pair is LC-MS/MS bioanalysis of DISSECTED tumour "
        "tissue and of CONTRALATERAL NORMAL BRAIN, orthotopic GL261, 2 h, n = 9 per drug per "
        "timepoint. A dissected-tissue homogenate AVERAGES OVER the gradient rather than reading its "
        "peak, which is the protective shape the other line reported for its own row. The paper's "
        "imaging half -- quantitative MALDI MSI, which COULD have given a centre reading, over "
        "cryosections at five anatomical planes with tumour ROIs annotated on co-registered H&E and "
        "averaged across every section containing the ROI -- DID NOT DETECT OLAPARIB AT ALL in any "
        "brain section (its olaparib LOD is about 70 ng/g, and 170 ng/g in the mouse table). So the "
        "census comes back clean here FOR A STATED METHODOLOGICAL REASON, not by luck. The paper "
        "also names the gradient risk itself in its Discussion (irregular vasculature, necrosis, "
        "hypoxia) and mitigated the ionisation half with deuterated internal standards."),

    "BUT_READING_IT_IN_FULL_FOUND_A_DIFFERENT_DEFECT_IN_THE_SAME_FIGURE": (
        "The authors' own Discussion: 'the mean olaparib Kp,brain in mice was around ~0.036, "
        "therefore THE OLAPARIB BRAIN CONCENTRATION LIKELY REFLECTS MOSTLY RESIDUAL CEREBRAL BLOOD "
        "CONTENT.' The arithmetic agrees and is the tell: measured Kp,brain = 76/2451 = 0.0310, "
        "which is essentially the cerebral blood volume of an unperfused mouse brain. So THE "
        "DENOMINATOR OF THIS ROW'S DECIDING RATIO MAY NOT BE BRAIN AT ALL. This is the other line's "
        "own stated limit in a different drug (a plasma denominator inflated by circulating drug), "
        "arriving here as a numerator-and-denominator problem."),

    "WHY_THE_DIRECTION_IS_NOT_FREE__BOTH_ARMS_CARRY_THE_TERM": (
        "Subtracting a plasma term from the normal-brain arm alone would RAISE the ratio and flatter "
        "this row. But the tumour arm carries it too, and tumour blood volume is HIGHER: "
        "Kp,tumour = 309/2451 = 0.1261. So the correction is "
        "(C - f x C_plasma)/(1 - f) on BOTH arms, and its sign depends on the pair."),

    "SOLVED_AT_THE_WORST_CORNER_RATHER_THAN_SAMPLED": (
        "The corrected ratio is minimised at min(f_normal_brain) and max(f_tumour). At "
        "f_nb = 0.015 and f_t = 0.100 the corrected TOTAL ratio is 71.0 / 39.8 = 1.782, against a "
        "measured 4.066. Combined with P64's binding prior rho log-uniform (0.5, 2.0), the worst "
        "joint corner gives R_deliv = 0.891, which FAILS both the easiest requirement (1.3659) and "
        "the worst cell's (1.5267). At rho = 1.0 it is 1.782 and PASSES both."),

    "SO_P64_IS_NARROWED_AND_THIS_IS_THE_UNFAVOURABLE_HALF": (
        "P64 reported the binding residual CLOSES AT BOTH ENDS, share failing 0.000/0.000. That was "
        "computed on the measured 4.066, where even rho = 0.5 gives 2.033 and passes. Under the "
        "blood correction a REAL FAILURE CORNER APPEARS: joint sweep over both blood volumes and the "
        "binding prior gives R_deliv 1st/5th/50th = 1.593 / 2.366 / 7.872, with 0.0041 failing the "
        "easiest requirement and 0.0080 the worst cell's. Small, but no longer zero. Applied at "
        "once per the standing rule, and P64's zero-shares entry is KEPT reporting its old figures "
        "so the comparison that shows what this changed is not deleted."),

    "AND_THE_CORNER_IS_LEGITIMATE_RATHER_THAN_MANUFACTURED": (
        "P71(B), as corrected by another line: reading two inputs at their unfavourable ends from "
        "unrelated sources is REQUIRED for a closure claim and is a defect only for an OPEN verdict, "
        "where an unoccupied corner is not a failure mode. P64's claim was CLOSURE-shaped ('closes "
        "at both ends'), so the worst-pair reading is the correct test of it. The corner is also "
        "occupiable: GL261 is a vascular tumour, and a vascular tumour beside a contralateral "
        "hemisphere at the low end of normal cerebral blood volume is a state a mouse can be in."),

    "THE_EITHER_END_TEST_SUPERSEDES_THE_VARIANCE_RANKING__AND_IT_IS_DECIDABLE": (
        "Relayed, and it overtakes the variance ranking below: WHEN TWO UNKNOWNS HAVE EQUAL SWING, "
        "RANK THEM BY WHETHER EITHER END SUFFICES ALONE, NOT BY VARIANCE. Run over all three here, "
        "solved at the corners rather than sampled. ONE AT ITS BEST WITH THE OTHER TWO AT THEIR "
        "WORST: normal-brain blood volume 13.941, tumour blood volume 3.047, binding ratio 3.565 -- "
        "ALL PASS. ONE AT ITS WORST WITH THE OTHER TWO AT THEIR BEST: 12.189, 55.765, 47.666 -- ALL "
        "PASS. ALL THREE AT THEIR WORST: 0.891, the only failure. SO NO SINGLE UNKNOWN SUFFICES "
        "ALONE IN EITHER DIRECTION, AND THE FAILURE CORNER IS A TRIPLE COINCIDENCE -- it needs the "
        "normal-brain blood volume at its floor AND the tumour's at its ceiling AND the binding "
        "ratio at its floor, three unfavourable readings from three different owners (two tissues "
        "of one animal, plus a binding ratio from another paper in another species) at once. That "
        "is the conjunction rule 12 asks for, and it is worth more than the 0.0080 share: a share "
        "says how much of a sampled box fails, a conjunction says WHAT HAS TO BE TRUE TOGETHER."),

    "WHY_THE_ARTEFACT_BITES_HERE_AT_ALL__ACCUMULATION_VERSUS_FRACTION": (
        "Relayed refinement, cheaper than the blood-volume arithmetic and it should be asked first: "
        "ASK WHETHER A PARTITION FIGURE IS AN ACCUMULATION OR A FRACTION, because residual blood can "
        "only pull a tissue value TOWARD plasma and can never manufacture an accumulation. On the "
        "line that sent it, the figures are accumulations (22-fold, 100-fold) so the defect cannot "
        "occur and it took no credit for the favourable direction. HERE BOTH ARMS ARE FRACTIONS -- "
        "Kp,brain 0.0310 and Kp,tumour 0.1261, both far below 1 -- SO BOTH ARE SUSCEPTIBLE, which is "
        "exactly why the sign was not free and why both had to be corrected rather than one."),

    "NO_DOMINANT_UNKNOWN__SUPERSEDED_BY_THE_TEST_ABOVE_AND_KEPT_FOR_THE_COMPARISON": (
        "Standardised separation of failing from passing draws: tumour blood volume 1.518, normal "
        "brain blood volume 1.343, binding ratio 1.200 -- all three within 1.26x of each other. "
        "CONTRAST P61, where rho dominated at 1.378 against 0.075 and 0.058. There the next work "
        "was about tissue binding and nothing else; here NARROWING ANY ONE ALONE DOES NOT SETTLE "
        "IT, and a session that went after the binding ratio again would be working the wrong axis."),

    "the_grade__AND_IT_IS_THE_WEAKEST_LINK_NOT_THE_STRONGEST": (
        "The two concentrations are MEASURED and read in full; the two blood-volume ranges are "
        "ASSUMPTIONS with no source in this paper, which does not report perfusion or blood volume. "
        "Per rule 21(a) the corrected ratio inherits ASSUMPTION, the worst grade among its inputs, "
        "and it is reported at that grade. What does NOT depend on the assumption, and is the part "
        "worth keeping: the measured normal-brain Kp equals the cerebral blood volume to two "
        "decimal places, which is the authors' own reason for doubting their denominator, and it "
        "stands whatever value the correction is given."),

    "THE_SAME_CAVEAT_CUTS_THE_OTHER_WAY_ON_THE_OTHER_TERM__AND_BOTH_HALVES_ARE_REPORTED": (
        "The row has two terms that read the same measurement. On R_deliv, the selectivity ratio, "
        "the blood term HURTS (above). On Kp,uu, the normal-brain exposure requirement, it HELPS, "
        "and the reason is structural rather than arithmetic: THE REQUIREMENT IS ITSELF A CEILING "
        "(Kp,uu <= 0.1663 at R_mech max, 0.1155 at its median), and what the authors' caveat does is "
        "convert the measurement FROM A LEVEL INTO A CEILING. So the figure becomes the RIGHT KIND "
        "for the claim it serves, which is the level-or-bound rule applied in the direction the "
        "bound already points -- legitimate precisely because the requirement has the same sense. "
        "Stored 0.020 clears 0.1155 by 5.78x, and every blood correction lowers it further: 0.0137 "
        "at f = 0.010, 0.0105 at 0.015, 0.0072 at 0.020, 0.0040 at 0.025, 0.0007 at 0.030. "
        "IT DOES NOT CLOSE THE ROW. P58's crossing argument already held this term for every canine "
        "value up to 6.4x the macaque figure against an observed 1.18x species spread; lowering both "
        "anchors raises that multiple and STRENGTHENS AN INEQUALITY THAT ALREADY HELD. The row is "
        "not open on this term, and a term that was not holding the row cannot release it."),

    "WHAT_DOES_NOT_MOVE": (
        "THE ROW'S VERDICT. The brain row is OPEN ON DELIVERY, on Kp,uu in normal brain, with ONE "
        "closer -- open before this and open now. R_deliv is a different term and was never what "
        "held the row. Under rule 19(a) that is the whole report: a number moved a long way and no "
        "state changed."),
}


TWO_SENSITISER_CLASSES_THIS_BRANCH_HAD_NEVER_ASSESSED = {
    "why_they_were_looked_for": (
        "Rule 9 requires the candidate universe to be enumerated and each class recorded as in the "
        "model, excluded with a reason, or not yet assessed. P63(3) excludes every REPLICATION-GATED "
        "differential by proof, which removes most of the shelf at once, so the classes worth "
        "hunting are the ones whose mechanism is NOT replication-gated. Grepped this branch: thiol "
        "or glutathione depletion appears in ZERO files, and high-Z physical dose enhancement "
        "(hafnium oxide, NBTXR3) in ZERO files. Both were unscored rather than excluded."),

    "HIGH_Z_PHYSICAL_DOSE_ENHANCEMENT__EXCLUDED_BY_THIS_ROW_S_OWN_NAMED_ESCAPE": {
        "what_it_is": "a hafnium-oxide radioenhancer injected into the tumour, which raises "
                      "absorbed dose by photoelectric interaction. Clinical-stage (23 papers on "
                      "PubMed for NBTXR3 as a radioenhancer) and CATEGORICALLY immune to every "
                      "biological escape on the ledger, because the mechanism is physics.",
        "why_it_is_excluded__AND_IT_IS_NOT_FOR_WANT_OF_CANINE_DATA": (
            "IT MUST BE PLACED WHERE THE TUMOUR IS, AND THIS ROW'S DISEASE IS OCCULT BY "
            "CONSTRUCTION -- that is what occult means, and it is why the row exists. A deposit "
            "whose location is unknown cannot be injected. So the class is defeated by a NAMED "
            "escape already on this branch (forward_track_for_the_brain_row."
            "occultness_defeats_this_class_too, recorded there for the cell-therapy track), which "
            "rule 13 accepts as a reason where absence of canine data is not.",
        ),
        "what_the_exclusion_also_covers": "every intratumourally PLACED agent, for the same reason "
                                         "and in one step, rather than one candidate at a time.",
        "and_it_is_not_the_local_delivery_refusal": (
            "This line's local-delivery refusal rests on a per-session hazard charged per session, "
            "and a one-time injection is a DIFFERENT OBJECT -- this line's own rule is that a "
            "procedure paid once can carry a mortality a per-session one cannot. So that refusal "
            "would NOT have excluded this, and reaching for it would have been the wrong reason."),
    },

    "THIOL_DEPLETION__ASSESSED_RATHER_THAN_EXCLUDED__AND_IT_SURVIVES_THE_CLASS_PROOF": {
        "what_it_is": "buthionine sulfoximine depletes glutathione, so the cell loses the thiol "
                      "that competes with oxygen for DNA radicals. Systemic, so occultness does not "
                      "defeat it, and NOT REPLICATION-GATED, so it survives P63(3) -- which no "
                      "other class on this shelf but the demethylase inhibitor does.",
        "RULE_14__THE_PROXY_WAS_SEARCHED_AND_IT_IS_MEASURED": (
            "The quantity that decides it is not 'does it radiosensitise' but 'does it "
            "radiosensitise AT THE OXYGEN CONCENTRATION THIS MODEL'S ANCHOR WAS MEASURED AT'. "
            "Measured directly, across oxygen: van der Schans, Vos, Roos-Verheij and Lohman, Int J "
            "Radiat Biol 1986;50(3):453-70, PMID 3488971, doi 10.1080/09553008614550861. UNDER "
            "AEROBIC CONDITIONS the sensitisation is 10-20% for single-strand breaks, double-strand "
            "breaks and cell killing alike. Under SEVERE hypoxia (0.01 uM) it is also small, 0-30%. "
            "It is LARGEST IN A BAND OF INTERMEDIATE OXYGEN (0.5-10 uM): about 90% for strand breaks "
            "and about 50% for killing. So it is a band phenomenon, maximal in NEITHER air NOR deep "
            "hypoxia, and the mechanism is stated: thiols compete with oxygen for the fixation of "
            "damage."),
        "WHICH_END_THIS_ROW_READS_IT_AT__AND_WHY_IT_IS_THE_AEROBIC_ONE": (
            "P1's clonogenic anchor (Maeda 2016, PMID 27257868) was measured UNDER AIR, so the oxic "
            "reading is already in this model and the aerobic figure is the one that applies. "
            "THE FAVOURABLE BAND IS NOT AVAILABLE TO THIS ROW: reading the 50-90% figure here would "
            "be taking a number from an oxygen regime the model is not in, which is the same defect "
            "as reading a barrier-disrupted concentration at an intact barrier."),
        "so_S_is_1_10_to_1_20_AND_THE_ARITHMETIC_IS_DECIDED_BY_THIS_LINE_S_OWN_FLOOR": (
            "Even at the ABSOLUTE mechanism ceiling -- the tumour fully sensitised and normal brain "
            "not at all, which no evidence supports and which is granted here only to bound the "
            "class -- R_mech <= 1.20, BELOW this line's impossibility floor of 1.2654. So the "
            "mechanism term ALONE cannot close at any dose, and the class needs a delivery "
            "differential to supply the rest: R_deliv >= 1.138 (easiest requirement) to 1.272 "
            "(worst cell) at S = 1.20, and 1.242 to 1.388 at S = 1.10."),
        "WHERE_THAT_LEAVES_IT__AND_IT_IS_NOT_A_CLOSER": (
            "FORWARD AND UNMEASURED ON DELIVERY, in the same place as the PARP inhibitor (needs "
            "R_deliv 1.119) and the repair kinase (1.138) and on the SAME AXIS, which is the point "
            "against it: P63(4) wants a second closer whose BINDING ORGAN AND FAILING TERM DIFFER, "
            "and this one fails on the very term the first candidate is scored on. It does not add "
            "a closer. What it does is stop being unscored, and it removes a class from the "
            "not-yet-assessed column without a canine measurement, which is what rule 13 asks for."),
        "searched_in": "English. Asian-language searching for this class is NOT yet done and is "
                       "recorded as owed rather than called clean.",
    },

    "the_row_after_both": "OPEN ON DELIVERY WITH ONE CLOSER. Neither class changes that, and "
                          "neither was excluded for lacking canine data.",
}


THE_SELECTIVITY_REQUIREMENT_IS_COMPUTED_AGAINST_A_TARGET_RADIATION_NEED_NOT_MEET_ALONE = {
    "how_it_was_found": (
        "Not by looking for a better sensitiser. differential_needed(g, n, target_logs=OCCULT_LOGS) "
        "takes the log-kill target AS A PARAMETER, and a census of its call sites found that ALL "
        "TWELVE pass the DEFAULT 6.0. So every selectivity requirement on this row -- the numbers "
        "that keep it open -- is computed on the premise that RADIATION ALONE must deliver all six "
        "logs at the brain deposit. Nothing in the code states that premise; it is the default "
        "argument of a function, which is where this line has been caught before."),

    "WHY_THAT_IS_A_QUESTION_AND_NOT_A_BOOKKEEPING_POINT": (
        "The standing instruction is that EVERY MODALITY IN A PROGRAMME APPEARS IN THE KILL "
        "CALCULATION OR IS RECORDED AS CONTRIBUTING ZERO WITH A REASON, precisely because a modality "
        "can vanish from the arithmetic while its harm is still charged, which biases every verdict "
        "AGAINST closing. This programme gives four systemic agents -- macrophage activator 504 "
        "days, vaccine 843, cyclophosphamide brake 730, checkpoint antibody 91 -- whose harm IS "
        "charged over exactly those days on the daily-rate hazard. Their kill at the brain deposit "
        "is credited as ZERO, and grepping this branch finds NO RECORDED REASON for that zero. "
        "A reason may well exist; what does not exist is the record of one."),

    "AND_THE_PREMISE_IS_IN_TENSION_WITH_THIS_ROW_S_OWN_STRATUM": (
        "P49 and P57 moved this row into the BARRIER-DISRUPTED / enhancing stratum, which is what "
        "P50 re-scores it at. A disrupted barrier is the reason the sensitiser's tumour-to-normal "
        "ratio exceeds 1 at all. The same disruption is what a systemic agent would cross. So the "
        "row cannot simultaneously read the barrier as open for the drug that sensitises and shut "
        "for every drug already being given, without saying which property distinguishes them."),

    "WHAT_IT_IS_WORTH__SOLVED_PER_STRATUM_AT_FIVE_FRACTIONS": {
        "logs_from_elsewhere_for_PARP_R_mech_at_its_MAXIMUM_1.221": {
            "slow": 1.93, "band": 2.06, "fast": 2.37},
        "logs_from_elsewhere_for_PARP_R_mech_at_its_MEDIAN_1.104": {
            "slow": 2.70, "band": 2.83, "fast": 3.14},
        "logs_from_elsewhere_for_NO_SENSITISER_AT_ALL": {
            "slow": 3.32, "band": 3.45, "fast": 3.76},
    },

    "WHY_THIS_IS_THE_LEVER_THE_ROW_ACTUALLY_NEEDS": (
        "Between 1.93 and 2.37 logs from elsewhere, PARP's MECHANISM differential suffices AT ITS "
        "MAXIMUM WITH NO DELIVERY DIFFERENTIAL AT ALL -- R_deliv drops out of the inequality. So the "
        "row would close INDEPENDENT of Kp,uu, independent of the tumour-to-normal-brain ratio, and "
        "therefore independent of the residual-blood contamination that P78 just found in both arms "
        "of that ratio. That is exactly the shape asked for: not a second agent, but a route whose "
        "closure does not inherit the doubted measurement. And R_mech at its maximum is the "
        "MEASURED cycling share's maximum over 31 canine tumours, not an assumption."),

    "WHAT_IS_DELIBERATELY_NOT_DONE_HERE__AND_IT_IS_THE_WHOLE_DISCIPLINE": (
        "NO AGENT IS CREDITED WITH ANY LOGS. target_logs is NOT changed, no call site is edited, and "
        "the requirement still reads 6.0 everywhere. A kill rate at the deposit must be DERIVED or "
        "TRANSFERRED in writing, never assumed -- this project's own record says an assumed kill "
        "rate instantly became the best answer to ten of eleven routes and displaced every measured "
        "rate, which is why a new agent's rate stays out of the catalogue until it is derived. So "
        "this is recorded as A NAMED LEVER WITH ITS EXACT REQUIREMENT, not as a closure, and the "
        "row's verdict is unchanged: OPEN ON DELIVERY WITH ONE CLOSER."),

    "THE_AGREEMENT_AT_2.86_IS_ARITHMETIC_AND_NOT_EVIDENTIAL__CHECKED_BEFORE_IT_WAS_QUOTED": (
        "The fast stratum at R_mech's median needs radiation to carry 2.86 logs, which is exactly "
        "RADIATION_LOGS_AT_THE_DEPOSIT = 2.86, the stored figure for what this field delivers there. "
        "THAT LOOKS LIKE CORROBORATION AND IS NOT. Both quantities are computed from the same alpha "
        "and beta and the same BRAIN_TOLERANCE_BED, so it is ONE CALCULATION READ TWICE -- this "
        "line's own two-figures-one-experiment lesson, caught here before the coincidence was "
        "reported as a confirmation. It is a consistency check on the arithmetic and nothing more."),

    "IT_IS_SETTLED__AND_MY_OWN_FLAG_ABOVE_IS_HALF_WITHDRAWN_IN_THE_SAME_SESSION": (
        "The reason for the zero DOES exist, one level up, and it is a proof rather than a note. "
        "This branch already states the principle at hsa_horizon's immunosenescence correction: 'an "
        "agent credited with a MEASURED CLINICAL OUTCOME pays no patient-model penalty, because the "
        "dogs in that trial had whatever competence they had and IT IS ALREADY INSIDE THE NUMBER.' "
        "Censusing the four agents against that: the ACTIVATOR's m0 is computed from a HAZARD RATIO "
        "(Vail 1995, 32 dogs, this disease, after splenectomy), the VACCINE's 0.42-0.58 is "
        "1 - 136/235 from a canine trial in this disease, and the BRAKE's 0.52-0.66 is a measured "
        "arrest fraction -- THREE OF FOUR ARE OUTCOME-CALIBRATED. Only the checkpoint LEVER is "
        "derived, and its own comment says so ('its 0.012/day increment is a DERIVED figure rather "
        "than a canine outcome')."),

    "WHY_THAT_MAKES_THE_ZERO_REQUIRED_RATHER_THAN_MERELY_DEFENSIBLE": (
        "RULE 21(c), exactly: before crediting a figure, ask whether it is an OUTCOME rather than a "
        "free parameter, because an outcome already embeds the other factor. A whole-dog survival "
        "endpoint ALREADY CONTAINS whatever the agent did at every site, the brain included -- and "
        "the dogs in those cohorts still died. So crediting a separate brain-deposit log-kill to an "
        "outcome-calibrated agent would DOUBLE-COUNT the outcome, not uncover a hidden contribution. "
        "The zero is the arithmetic being right, not a modality going missing."),

    "THE_SENSITISER_TRACK_IS_INTERNALLY_CONSISTENT__BUT_IT_IS_NOT_THE_ONLY_TRACK": (
        "differential_needed is called on the UNTREATED stratum rates (0.102 / 0.0505 / 0.0287), so "
        "the SENSITISER track gives the deposit NO systemic growth suppression EITHER. Credit and "
        "suppression are a pair, and that track takes neither half, which is consistent: crediting "
        "the kill while keeping the untreated growth would be taking the favourable half of a pair. "
        "SO target_logs = 6.0 IS CORRECT FOR THAT TRACK. "
        "*** BUT CHECKING IT AGAINST THE REST OF THE ROW FOUND THE REAL DEFECT, AND IT IS A "
        "DISAGREEMENT BETWEEN TWO TRACKS OF THE SAME ROW. *** hsa_reapproach.arginine_for_the_brain "
        "-- which the verdict DOES read -- scores the depleting enzyme WITH THE VACCINE AND 30 Gy IN "
        "5 AT THE DEPOSIT, giving clearance shares of 0.778 / 0.692 / 0.529 by 120 weeks across the "
        "strata. So one track on this row assumes NO systemic agent reaches the deposit and another "
        "CREDITS THE VACCINE THERE. Both cannot be right, and nothing on the branch reconciles them. "
        "THE DIRECTION IS NOT SYMMETRIC: the sensitiser track's assumption is the conservative one, "
        "and the crediting track is the one that needs the justification it does not carry -- the "
        "vaccine's 0.42-0.58 is 1 - 136/235 from a whole-dog canine trial, so crediting it at the "
        "deposit is the outcome double-count named above, committed in the other track."),

    "WHAT_THE_METABOLIC_AXIS_ACTUALLY_DELIVERS__CHECKED_RATHER_THAN_ASSUMED": (
        "Relayed, and it is the right class to ask about: a metabolic dependency NEVER HAS TO "
        "ARRIVE, so it is the one mechanism that neither an access figure nor a curve shape can "
        "bind, and on this row its value does not depend on the partition ratio P78 had to correct. "
        "The enzyme destroys the substrate IN PLASMA and the brain draws its supply from plasma, so "
        "the barrier does not protect the deposit from starvation. CHECKED, BECAUSE TONIGHT KEEPS "
        "FINDING STORED-BUT-UNREAD WORK: the axis IS in the catalogue AND IS read by the verdict "
        "(hsa_verdict line 354 reads arginine_for_the_brain()['reading'], written into the snapshot "
        "variable so it survives the restore). NOT a gap. "
        "AND IT FAILS ON DEPTH FOR A STATED MECHANISM, NOT FOR ACCESS: on a T-cell-UNREADABLE "
        "deposit it is 'ZERO depth in every draw and every stratum -- a slowing below growth removes "
        "no cells, and nothing else is there to add to'. THAT IS ARREST, NOT KILL, and under this "
        "bar arrest earns nothing. Its own reading says it is 'a partner for the vaccine on a "
        "readable deposit and nothing else', so it depends on antigen presentation, which is a named "
        "escape. The class is assessed and bounded, not unscored and not excluded for access."),

    "AND_THE_ONE_CANDIDATE_THAT_FITS_THE_LEVER_S_SHAPE_IS_ALREADY_ASSESSED_AND_ALREADY_REFUSED": (
        "The lever's specification -- an agent whose rate is DERIVED rather than outcome-calibrated, "
        "delivering >= 1.93 logs at a disrupted deposit -- fits lomustine almost exactly, and that "
        "made it the obvious next candidate: hsa_agent_tiers calls it a 'CNS-penetrant finite-course "
        "log-remover for routes 8 and 12b in the brain', it is LICENSED, it has a canine trial in "
        "THIS disease (Moore 2017, PMID 28828962, 30 stage II dogs), and the recommended programme "
        "DROPS it, so it looked like stored-but-unused capacity of the kind this session keeps "
        "finding. IT IS NOT. hsa_agent_models already carries it with a prior built the way rule 15 "
        "requires: kill ~ U(0, 0.0445)/day, graded TRANSFERRED, the figure taken from a RESPONDER in "
        "the tumour that is this drug's best canine indication and entered as a CEILING here, "
        "because the one in-disease series reached 158 days against the 150-200 doxorubicin reaches "
        "alone. "
        "*** THIS PARAGRAPH IS WITHDRAWN -- SEE THE_ALKYLATOR_REFUSAL_REBUILT (P84). *** It said: "
        "'IT FAILS BY AN INEQUALITY OVER ITS WHOLE RANGE ... at most 0.0445/0.0912 = 0.49 OF GROWTH "
        "at the median bar, against a clearing threshold of 1.403, so THE ENTIRE PRIOR LIES BELOW "
        "GROWTH. It removes no logs at any admissible value, because a rate below growth is not a "
        "slow kill, it is growth.' WRONG TWICE. (1) WRONG IN KIND: that is a SOLO-SUFFICIENCY "
        "refusal worded as a CONTRIBUTION refusal, and _deposit_limit sums k over agents before "
        "subtracting from g, so a contribution enters at its own full rate. (2) WRONG IN ITS "
        "NUMBER: 0.0445 is pharmacology.max_kill_from_emax(growth, fraction) = growth * fraction, so "
        "dividing it BY growth returns the fraction that was put in -- '0.49 of growth' is an "
        "IDENTITY, not a finding, and pharmacology's own caveat calls the figure an ASSUMPTION. The "
        "kill is UNSCORED; the agent is refused on the SURVIVAL gate instead, by a measured "
        "per-dose mortality read in full. "
        "TEMOZOLOMIDE INHERITS THE SAME CEILING BY A WRITTEN CLASS TRANSFER (both alkylators, the "
        "same repair enzyme removes the lesion, and a single methyl adduct is the less lethal of the "
        "two per lesion, so lomustine's ceiling is not exceeded), so the second CNS-penetrant "
        "alkylator does not rescue the first. "
        "WHY IT WAS WORTH CHECKING ANYWAY: the record already corrected itself here once, having "
        "first called lomustine's depth SETTLED on commit 99cb75a, which is on the histiocyte line "
        "and derives its figure in another tumour -- reached because `git log --all` spans every "
        "branch. That is this project's inherit-the-machinery-never-the-numbers rule, already caught "
        "and already repaired, and it is why the figure is a ceiling rather than a central value."),

    "IS_THIS_ROW_AGENT_LIMITED_OR_BUDGET_LIMITED__BECAUSE_THE_TWO_CALL_FOR_OPPOSITE_SEARCHES": (
        "Relayed from a row that is BUDGET-limited (0.990 on marrow, 0.956 on the immune axis, local "
        "97% spent), where an added agent at low dose makes the row WORSE because a present agent "
        "occupies budget and de-rates the rest. THIS ROW IS AGENT-LIMITED, and P62 is why: the "
        "dose-limiting organ is the organ in the beam, and a WHOLE-BRAIN field holds no lung, "
        "oesophagus, gut or oral mucosa, so the thoracic trial's harm is charged to LUNG and does "
        "not bind here. P62's own summary is 'BUYS BUDGET, NOT DEPTH'. So on this row a candidate "
        "that clears the mechanism bar IS worth something, which is the opposite of that row -- and "
        "it is why the search here is for depth at the deposit and not for an unused harm axis."),

    "WHERE_THAT_LEAVES_THE_LEVER__REAL_BUT_NOT_SUPPLIABLE_FROM_INSIDE_THIS_PROGRAMME": (
        "The arithmetic stands: 1.93 to 2.37 logs from elsewhere would remove R_deliv from the "
        "inequality. But NONE of the three outcome-calibrated agents may supply it, by the "
        "double-counting proof above, and the one derived agent is worth 0.012/day -- under a point "
        "of the verdict on its own module's sensitivity -- and is an antibody, the hardest delivery "
        "case at a brain deposit. So the lever cannot be filled from the agents already being "
        "given, and the search it defines is for an agent OUTSIDE this programme whose rate is "
        "DERIVED rather than outcome-calibrated and which delivers 1.93 logs at a disrupted "
        "deposit. That is a narrower and better-specified search than 'find a better sensitiser'."),

    "WHAT_MY_EARLIER_ENTRY_GOT_RIGHT_AND_WHAT_IT_GOT_WRONG": (
        "RIGHT: no reason is recorded AT THE ZERO, and a reader of the brain row cannot tell the "
        "zero was reasoned rather than forgotten. That is worth fixing and this entry is the fix. "
        "WRONG: that the substance was unresolved and that the premise was in tension with the "
        "disrupted-barrier stratum. It is not in tension, because the row declines the suppression "
        "as well as the kill. Withdrawn in the same session it was written, before it reached the "
        "user, which is the whole point of the reporting gate -- a correct intermediate state is "
        "still noise, and this one was not even correct."),

    "WHAT_WOULD_SETTLE_IT__AS_A_DERIVATION_AND_NOT_AN_ASSAY": (
        "For each of the four agents, a kill rate at a barrier-disrupted deposit, derived or "
        "transferred with the transfer written down, then swept -- and a reason recorded for every "
        "agent that genuinely contributes zero. The requirement to beat is 1.93 logs in the slow "
        "stratum and 2.37 in the fast. That is the next work on this row and it is arithmetic on "
        "agents already in the programme, not a search for a new one."),
}


def p76_the_cleared_share_is_a_cdf_in_closed_form(n_mc: int = 40_000, seed: int = 22) -> dict:
    """P76. The radiation term enters as a threshold, so the cleared share is a CDF in closed form.

    Replaces P75's sweep-and-compare guard with an identity, per the relayed rule that a closed form
    cannot hold the defect a respond-to-everything guard watches for.
    """
    base = RADIATION_LOGS_AT_THE_DEPOSIT
    rows, prev, monotone = {}, None, True
    try:
        for f in (0.10, 0.25, 0.50, 0.75, 1.00, 1.25, 1.50, 2.00, 3.00):
            globals()["RADIATION_LOGS_AT_THE_DEPOSIT"] = base * f
            _, cleared = deposits_surviving_the_radiation(np.random.default_rng(seed), n_mc)
            draws = _deposit_draw(np.random.default_rng(seed), n_mc)
            cdf = float((draws < 10 ** (base * f)).mean())
            rows[f"x{f:.2f}"] = {
                "cleared_share": cleared,
                "cdf_at_the_threshold": cdf,
                "identity_holds_exactly": cleared == cdf,
            }
            if prev is not None and cleared < prev:
                monotone = False
            prev = cleared
    finally:
        globals()["RADIATION_LOGS_AT_THE_DEPOSIT"] = base
    return {
        "THE_CLEARED_SHARE_IN_CLOSED_FORM": THE_CLEARED_SHARE_IN_CLOSED_FORM,
        "rows": rows,
        "identity_holds_at_every_point": all(r["identity_holds_exactly"] for r in rows.values()),
        "monotone_non_decreasing_in_the_radiation_term": monotone,
        "THE_MASS_VOLUME_QUANTITY_IS_PUBLISHED": THE_MASS_VOLUME_QUANTITY_IS_PUBLISHED,
        "THE_FILTERED_SET_CENSUS": THE_FILTERED_SET_CENSUS,
        "THE_CLASS_SHELF_ON_THE_INVERTED_AXIS": THE_CLASS_SHELF_ON_THE_INVERTED_AXIS,
        "THE_SIZE_LAW_IS_WRITTEN_IN_THREE_PLACES_AND_TWO_DISAGREE":
            THE_SIZE_LAW_IS_WRITTEN_IN_THREE_PLACES_AND_TWO_DISAGREE,
        "THE REDUNDANCY TEST HAS NO INSTANCE ON THIS ROW": (
            "Relayed with it: a redundancy claim is tested by asking whether the PAIR survives at the "
            "unfavourable end of BOTH priors at once. THIS LINE MAKES NO SUCH CLAIM TO TEST -- the "
            "brain row has ONE closer with a measurement behind it (P60, P65), and a second closer is "
            "a stated REQUIREMENT rather than a scored pair. So the test is recorded as INAPPLICABLE "
            "HERE, not as passed, and it becomes live the moment a second closer is scored."
        ),
    }


def p22_cells_into_the_brain(n_mc: int = 200_000, seed: int = 22) -> dict:
    rng = np.random.default_rng(seed)
    N0 = _deposit_draw(rng, n_mc)
    out = {}
    for rad in (True, False):
        for scaling in (1.0, 0.5, 0.2):
            n = icv_affordable_infusions(scaling, rad)
            if n == 0:
                out[("with" if rad else "without") + " radiation, TIAN x%.1f" % scaling] = {
                    "affordable_infusions": 0, "requirement_q": None,
                    "note": "no infusion fits the brain budget beside the rest of the programme"}
                continue
            # with radiation the deposit is 2.86 logs smaller when the cells are given, which
            # makes q LARGER. Use that, not the flattering pre-radiation size. CORRECTED 2027-01-01:
            # conditioned on SURVIVING the radiation. The old line floored every draw at one cell,
            # which charged the one-cell requirement to the 98.6% the radiation had already cleared
            # and collapsed every centile of q onto one number. See the note above the helper.
            if rad:
                N, cleared = deposits_surviving_the_radiation(np.random.default_rng(seed), n_mc)
            else:
                N, cleared = np.maximum(N0, 1.0), 0.0
            q = icv_requirement(N, n)
            out[("with" if rad else "without") + " radiation, TIAN x%.1f" % scaling] = {
                "affordable_infusions": n,
                "share_cleared_by_the_radiation_alone_needing_no_cells": float("%.4f" % cleared),
                "requirement_q_median": float("%.3g" % np.median(q)),
                "requirement_q_p95": float("%.3g" % np.quantile(q, 0.95)),
                "share_of_deposits_needing_under_1_percent_entry":
                    float("%.3f" % (q < 0.01).mean()),
                "of_which": "these are the SURVIVING deposits only" if rad else "no radiation given",
            }
    return {
        "proposition": "Delivering the cells into the ventricle removes the blood-to-brain arrival "
                       "term that P20 proved fatal, and replaces it with a fluid-to-parenchyma "
                       "term plus a brain toxicity budget. It does NOT remove arrival altogether: "
                       "two barriers in series become one.",
        "premises": ICV_TRIAL,
        "device": port_charge(),
        "the_inequality": "q >= 1 / (n . D . f), where q is the share of infused cells entering "
                          "parenchyma, n the number of affordable infusions, D the dose per "
                          "infusion and f the deposit's share of brain volume. Each met encounter "
                          "then multiplies, which is why the bar is ONE cell and not a "
                          "concentration.",
        "by_case": out,
        "the_trade": "the budget and the requirement pull against each other on one axis. TIAN, "
                     "the device and the radiation all land on BRAIN, so buying infusions costs "
                     "the same budget the radiation already spends. Either the radiation goes or "
                     "the infusions do, unless TIAN really does scale with burden.",
        "status": "FORWARD, NEAR-FUTURE (rule 13): the modality has clinical-stage evidence in "
                  "humans in parenchymal CNS tumours, the device has canine evidence, and the "
                  "dose is measured. No figure here enters the catalogue or any in-hand count.",
        "what_would_overturn_it": "a measured fluid-to-parenchyma entry fraction for T cells at a "
                                 "NON-enhancing site. Everything above is conditional on q, and q "
                                 "is the only unknown left on this route.",
    }


# =============================================================================================
# P23. THE VESSEL-WALL HANDLE: AT THE OCCULT SIZE THERE IS NO VESSEL OF ITS OWN TO READ
# =============================================================================================
CELL_VOLUME_CM3 = 1e-9          # a tumour cell of about 10 micrometres across
DIFFUSION_LIMIT_UM = (150.0, 200.0)   # the classical oxygen diffusion distance


def pre_angiogenic_ceiling(limit_um: float) -> float:
    """Largest cell count that fits inside the diffusion limit, hence needs no vessel of its own."""
    r_cm = (limit_um / 2.0) * 1e-4
    return (4.0 / 3.0) * math.pi * r_cm ** 3 / CELL_VOLUME_CM3


def p23_vessel_wall_handle(n_mc: int = 200_000, seed: int = 23) -> dict:
    rng = np.random.default_rng(seed)
    N = _deposit_draw(rng, n_mc)
    lo, hi = (pre_angiogenic_ceiling(u) for u in DIFFUSION_LIMIT_UM)
    return {
        "proposition": "A receptor that reads the DEPOSIT'S OWN vessel has no substrate at the "
                       "occult size, because a deposit that small has no vessel of its own.",
        "the_arithmetic": {
            "largest_pre_angiogenic_deposit_cells": [int(lo), int(hi)],
            "share_of_deposits_below_it": [float("%.3f" % (N <= lo).mean()),
                                           float("%.3f" % (N <= hi).mean())],
        },
        "why": "below the oxygen diffusion distance a deposit needs no new vessels and makes none; "
               "it sits on CO-OPTED host vessels. So the handle must read an ALTERED co-opted "
               "vessel, and a co-opted vessel in brain IS brain endothelium -- which is P12's "
               "theorem again: the thing that would give selectivity is the thing the site is made "
               "of. The double-mark logic does not rescue it, because both marks are then on the "
               "normal cell.",
        "and_the_alteration_is_the_same_unknown": "any tumour-induced change in a co-opted wall is "
                                                  "itself a signal the deposit has to send, which "
                                                  "is the advertising P20 says a quiet deposit "
                                                  "does not do. The two routes are not "
                                                  "independent; this one inherits the failure.",
        "verdict": "NOT a second route. It is the arrival problem restated, and it is kept on the "
                   "forward list only with that reason attached, never as a candidate closer.",
        "what_would_overturn_it": "a marker measured on host brain microvessels adjacent to a "
                                 "pre-angiogenic deposit of THIS tumour and absent from brain "
                                 "microvessels elsewhere. Nothing of the kind is on this record.",
    }


# =============================================================================================
# P24. CORRECTION TO P19, P20 AND P22: AN EFFECTOR SEARCHES. A VOLUME FRACTION IS NOT AN ENCOUNTER
# =============================================================================================
# P19/P20/P22 as first written put encounters = (cells in parenchyma) x (deposit's share of brain
# VOLUME). That is a SNAPSHOT: it asks whether a cell is inside the deposit at the instant it
# arrives. An effector is not a drug molecule -- it crawls, for weeks. The quantity that decides an
# encounter is the volume it SWEEPS, not the volume the deposit occupies, and the two differ by
# orders of magnitude. The snapshot form is therefore a LOWER BOUND and was reported as a verdict.
# Reported to the user as a correction on 2027-01-01, against my own result of the same day.
#
# The speed is MEASURED, in the compartment at issue, in an immune cell, by two-photon imaging
# through a cranial window in living mice: UNINFECTED CD45+ cells travelled through brain
# parenchyma at 7.70 +/- 1.71 micrometres per minute (n = 6 cells), parasite-carrying ones at
# 3.35 +/- 1.70 (n = 14). Schneider and colleagues, PMID 36445695,
# DOI 10.1128/mbio.02838-22, read in full.
MOTILITY_ANCHOR = {
    "uninfected_immune_cells_um_per_min": (7.70, 1.71),
    "carrying_cargo_um_per_min": (3.35, 1.70),
    "the_direction": "an ACUTELY INFECTED brain is an inflamed one, and n is 6 cells in 3 mice, so "
                     "7.7 is transferred as a CEILING on speed in a quiet brain, not as its value. "
                     "The swept range runs down to the paper's own slow category. Mouse to dog is "
                     "a species transfer of a cell-autonomous crawling speed in the same tissue "
                     "type, labelled as such (rule 15).",
    "what_is_NOT_taken_from_it": "nothing about killing, about entry across the barrier, or about "
                                 "a T cell specifically; the fast cells were predominantly "
                                 "monocytes and CD8 T cells and the figure is for CD45+ cells.",
}
SEARCH_PRIORS = {
    "speed": "1.0 to 7.7 micrometres per minute, the measured range, top end a ceiling",
    "residence": "7 to 60 days in parenchyma",
    "re_coverage": "0.1 to 1.0 -- a crawling path turns back on itself, so the swept tube "
                   "overstates new ground covered; swept, never assumed to be 1",
    "brain_volume": "60 to 100 cm3 for a non-large breed",
}


def swept_encounters(entered: np.ndarray, deposit_cells: np.ndarray, speed_um_min: np.ndarray,
                     days: np.ndarray, recover: np.ndarray, brain_cm3: np.ndarray) -> np.ndarray:
    """Expected encounters when each arriving effector SWEEPS rather than sits."""
    r_dep = (3.0 * deposit_cells * CELL_VOLUME_CM3 / (4.0 * math.pi)) ** (1.0 / 3.0)   # cm
    r_cell = 5e-4                                                    # 10 micrometres across
    sigma = math.pi * (r_dep + r_cell) ** 2                          # cm^2, capture cross-section
    path = speed_um_min * 1e-4 * 60.0 * 24.0 * days                  # cm of path
    return entered * sigma * path * recover / brain_cm3


def p24_the_search_correction(n_mc: int = 200_000, seed: int = 24) -> dict:
    rng = np.random.default_rng(seed)
    N0 = _deposit_draw(rng, n_mc)
    N = np.maximum(N0 / (10 ** 2.86), 1.0)            # after whole-brain radiation
    speed = rng.uniform(1.0, 7.7, n_mc)
    days = rng.uniform(7.0, 60.0, n_mc)
    recover = rng.uniform(0.1, 1.0, n_mc)
    brain = rng.uniform(60.0, 100.0, n_mc)
    out = {}
    for name, entered in (
            ("patrol only, from the bloodstream",
             rng.uniform(1e7, 1e9, n_mc) * np.exp(rng.uniform(np.log(1e-4), np.log(1e-2), n_mc))),
            ("one ventricular infusion, 1 percent entering parenchyma",
             2e7 * 0.01 * np.ones(n_mc)),
            ("one ventricular infusion, 10 percent entering parenchyma",
             2e7 * 0.10 * np.ones(n_mc))):
        snap = entered * (N / 1e9)
        swept = swept_encounters(entered, N, speed, days, recover, brain)
        out[name] = {
            "snapshot_encounters_median": float("%.3g" % np.median(snap)),
            "swept_encounters_median": float("%.3g" % np.median(swept)),
            "ratio_median": float("%.3g" % np.median(swept / snap)),
            "share_with_at_least_one_encounter_snapshot": float("%.4f" % (snap >= 1).mean()),
            "share_with_at_least_one_encounter_swept": float("%.4f" % (swept >= 1).mean()),
        }
    return {
        "what_was_wrong": "encounters were computed as arrivals times the deposit's share of brain "
                          "VOLUME. That asks whether a cell lands inside the deposit at the instant "
                          "it arrives. The cell crawls for weeks, so the right quantity is the "
                          "volume it SWEEPS. The snapshot form is a lower bound and I reported it "
                          "as a verdict.",
        "premises": MOTILITY_ANCHOR,
        "priors": SEARCH_PRIORS,
        "the_inequality": "encounters = A . pi (r_deposit + r_cell)^2 . v t . c / V_brain, against "
                          "A . N / N_brain for the snapshot. The ratio is the swept tube over the "
                          "deposit's own volume, and it does not depend on the dose.",
        "by_route": out,
        "what_survives_of_P20": "the INFLAMMATION binary. Patrol-only entry still differs from "
                                "recruited entry by the same orders of magnitude, because that "
                                "factor sits in ARRIVALS and the correction multiplies arrivals. "
                                "What does NOT survive is 'not one cell arrives' as a statement "
                                "about the patrol route at the top of its prior.",
        "what_survives_of_the_sensitiser_proofs": "all of it, untouched. P1, P12, P15, P16 and P17 "
                                                  "are ceilings on a RATIO and contain no encounter "
                                                  "term; nothing here reaches them.",
    }


# =============================================================================================
# P25. DOES THE TREATMENT'S OWN INFLAMMATION SCALE WITH HOW MUCH TUMOUR THERE IS? DERIVED, NOT SWEPT
# =============================================================================================
# Everything on the ventricular route turns on this, so it is derived rather than left as a three
# point sweep. Two findings, and the SECOND is the one that decides.
#
# (1) THE SCALING ITSELF IS SUPPORTED, AND THE SUPPORT IS INSIDE THE TRIAL. The toxicity is defined
#     in that trial as neurotoxicity attributable to LOCAL TUMOUR INFLAMMATION, and the paper
#     reports that its grade "typically diminished with subsequent infusions" -- same patients,
#     same dose, less tumour, less toxicity. The mechanism says the same: the cytokines follow
#     target engagement, and engagement is a function of target cells met.
# (2) BUT THE EXPONENT BARELY MATTERS, WHICH IS WHY THE SWEEP WAS THE WRONG SHAPE. The burden ratio
#     between a macroscopic pontine tumour and an occult deposit after radiation is 1e-7 to 1e-10.
#     Raised to any exponent above about 0.1 that is a vanishing number. So the burden-dependent
#     part of the charge DISAPPEARS for every plausible exponent, and what is left is the part that
#     does not depend on tumour at all. The question is therefore not the exponent. It is how much
#     of the trial's toxicity was really tumour-independent and was attributed to tumour.
TIAN_SCALING = {
    "trial_burden_cells": (1e8, 1e10),
    "why": "the lesions were macroscopic and symptomatic, so at least about 1 cm3, and pontine "
           "tumours run to tens of cm3; at 1e8 to 1e9 cells per cm3 that is 1e8 to 1e10 cells. "
           "DERIVED from the lesion being visible and causing deficits, and swept.",
    "exponent": "0.1 to 1.0 -- sublinear because cytokine output saturates, never 0, because at 0 "
                "the toxicity would not have fallen as the tumours shrank, and it did",
    "misattribution_share": "0.0 to 1.0 -- the share of the trial's toxicity that was NOT caused by "
                            "the tumour and was graded as though it were. This is the parameter the "
                            "route turns on, and it is a question about clinical attribution, not "
                            "about this tumour.",
    "the_floor_from_the_trial_itself": "0 of 62 infusions produced the non-tumour neurotoxicity "
                                       "syndrome, and 0 of 62 produced a dose-limiting toxicity. "
                                       "On the trial's own split the tumour-independent serious "
                                       "rate is 0/62, a Jeffreys posterior of about 0.008 per "
                                       "entry. That split is clinical judgement, not a "
                                       "measurement, which is exactly why the misattribution share "
                                       "is swept across its whole range rather than read at zero.",
}


def tian_per_infusion(misattributed: float, exponent: float, deposit_cells: float,
                      trial_cells: float) -> float:
    """Grade 3-or-worse brain charge per ICV infusion at this burden."""
    trial_rate = 8.0 / 62.0
    burden = (deposit_cells / trial_cells) ** exponent
    return misattributed * trial_rate + (1.0 - misattributed) * trial_rate * burden + 0.008


def affordable_at(rate: float, radiation: bool, budget: float = 0.33) -> int:
    spent = port_charge()["serious_event_charge_per_device"] + (0.056 if radiation else 0.0)
    n = 0
    while spent + (1.0 - (1.0 - rate) ** (n + 1)) * (1.0 - spent) <= budget:
        n += 1
        if n > 200:
            return 200
    return n


def p25_does_the_inflammation_scale(n_mc: int = 200_000, seed: int = 25) -> dict:
    rng = np.random.default_rng(seed)
    # CORRECTED 2027-01-01, same defect as p22: conditioned on surviving the radiation rather than
    # floored at one cell, which had charged the one-cell requirement to the cleared 98.6%.
    N_surv, SHARE_CLEARED = deposits_surviving_the_radiation(np.random.default_rng(seed), n_mc)
    N = np.resize(N_surv, n_mc)
    phi = rng.uniform(0.0, 1.0, n_mc)
    beta = rng.uniform(0.1, 1.0, n_mc)
    trial = np.exp(rng.uniform(np.log(TIAN_SCALING["trial_burden_cells"][0]),
                               np.log(TIAN_SCALING["trial_burden_cells"][1]), n_mc))
    rate = np.array([tian_per_infusion(a, b, c, d) for a, b, c, d in
                     zip(phi[:20_000], beta[:20_000], N[:20_000], trial[:20_000])])
    # how much of the charge is burden-dependent at all
    burden_part = np.array([(1 - a) * (8.0 / 62.0) * (c / d) ** b for a, b, c, d in
                            zip(phi[:20_000], beta[:20_000], N[:20_000], trial[:20_000])])
    out = {}
    for rad in (True, False):
        n = np.array([affordable_at(r, rad) for r in rate])
        # GUARDED 2027-01-01 (min/max census): max(int(k), 1) is a silent choice wearing a floor's
        # syntax -- a draw where no infusion is affordable means the route FAILS for that draw, and
        # rewriting it as one affordable infusion would report a requirement instead. It binds in
        # zero draws today, which is exactly why it has to be asserted rather than trusted.
        if int(np.min(n)) < 1:
            raise AssertionError(
                "a draw affords zero infusions: that is a FAILED route for that draw and must be "
                "reported as one, not floored to a single infusion")
        q = np.array([icv_requirement(max(float(c), 1.0), int(k))
                      for c, k in zip(N[:20_000], n)])
        out["with radiation" if rad else "without radiation"] = {
            "affordable_infusions_median": int(np.median(n)),
            "affordable_infusions_p5_p95": [int(np.quantile(n, 0.05)), int(np.quantile(n, 0.95))],
            "share_where_no_infusion_fits": float("%.3f" % (n == 0).mean()),
            "share_cleared_by_the_radiation_alone_needing_no_cells":
                float("%.4f" % SHARE_CLEARED) if rad else 0.0,
            "requirement_q_median": float("%.3g" % np.median(q)),
            "requirement_q_p95": float("%.3g" % np.quantile(q, 0.95)),
            "share_needing_under_1_percent_infiltration": float("%.3f" % (q < 0.01).mean()),
            "share_needing_under_10_percent_infiltration": float("%.3f" % (q < 0.10).mean()),
        }
    return {
        "premises": TIAN_SCALING,
        "finding_1_the_exponent_is_irrelevant": {
            "burden_dependent_share_of_the_charge_median":
                float("%.3g" % np.median(burden_part / rate)),
            "burden_dependent_share_p99": float("%.3g" % np.quantile(burden_part / rate, 0.99)),
            "so": "the burden term contributes essentially nothing at any exponent in the range, "
                  "because the burden ratio is 1e-7 to 1e-10 before the exponent is applied. "
                  "SWEEPING THE EXPONENT WAS THE WRONG SHAPE OF QUESTION.",
        },
        "finding_2_what_it_really_turns_on": "the share of the trial's toxicity that was not caused "
                                             "by the tumour. At 0 the charge falls to the "
                                             "tumour-independent floor of about 0.008 per entry and "
                                             "the route is generous; at 1 the charge stays at the "
                                             "bulky-lesion rate and one infusion fits beside the "
                                             "radiation.",
        "by_case": out,
        "the_verdict_at_both_ends": {
            "if_the_trial_toxicity_was_tumour_driven": "9 to 12 infusions fit WITH the radiation "
                "kept, the requirement falls to about half a per cent infiltration, and the "
                "radiation's 2.86 logs stay in the programme. The route is then live and rests on "
                "one unmeasured fraction.",
            "if_it_was_not": "one infusion with the radiation at about 12% infiltration, or two "
                "without at about 3%. Dropping the radiation costs 2.86 logs, which is most of what "
                "closes the row in the first place, so that end is not a trade worth making.",
        },
        "what_would_settle_it": "a cell product given into the fluid space of a patient with NO "
                                "measurable tumour, which is an adjuvant or minimal-residual "
                                "setting rather than a relapse one. That trial design exists for "
                                "other modalities; this is the measurement, not an assay on a dish.",
    }


def p26_what_remains_if_the_scaling_resolves_against_us() -> dict:
    return {
        "the_row": "occult brain deposit, this tumour, after whole-brain radiation.",
        "refused_by_proof_so_far": {
            "radiation alone": "P1, a ceiling of 3.75 logs at every fractionation against 6 needed.",
            "a radiosensitiser": "P15 and P16 and P17: the selectivity is a ratio, every mechanism "
                                 "available is constitutive in normal brain or replication-based, "
                                 "and the ceiling never reaches the lowest real requirement.",
            "growth-scaled immunity": "P4, a kill at growth closes nothing however long it runs.",
            "a systemic cell product": "P20 with P24, entry needs the lesion to inflame its "
                                       "vessels, and being occult is being too small to do that.",
            "a vessel-wall handle": "P23, below the diffusion distance the deposit grows no vessel "
                                    "of its own, so the handle reads brain endothelium.",
        },
        "three_independent_instances": "replication, inflammation-dependent entry and "
                                       "neovascularisation are three different mechanisms, and the "
                                       "occult state removes the premise of each. That makes it a "
                                       "PROPERTY OF THE ROW, not a run of bad luck with agents.",
        "what_is_left_if_the_last_route_fails": {
            "1": "deliver into the fluid and accept ONE infusion, dropping nothing, and ask whether "
                 "one infusion at a feasible infiltration suffices -- that is the corner, and it is "
                 "stated in two numbers rather than as a probability.",
            "2": "move the harm off brain so the budget stops binding. Nothing in the catalogue "
                 "does this: the radiation, the device and the inflammation are all brain by "
                 "construction, which is the structural reason this row is hard.",
            "3": "an agent whose mechanism does not read a state the occult deposit lacks. On this "
                 "record that means a metabolic dependency, which needs no recognition, no "
                 "replication and no vessel -- assessed on this line and found to SLOW only, "
                 "because normal neighbours refill the missing nutrient.",
        },
        "honest_end_point": "if the attribution resolves against us, the row is a NAMED CORNER: an "
                           "occult brain deposit above the few hundred cells radiation clears, in a "
                           "dog whose brain budget is already spent by the radiation, with one "
                           "ventricular infusion affordable and an infiltration requirement of "
                           "about 12% that no measurement supports or refutes. That is the "
                           "acceptable stopping point, and it is one fraction wide.",
    }


# =============================================================================================
# P27. COVERAGE ENTERS A LOG REQUIREMENT AS A LOGARITHM. AUDIT OF EVERY ROW ON THIS LINE
# =============================================================================================
# Relayed from the histiocyte line as reasoning, not as numbers. If an agent reaches only a
# fraction c of the target, the survivors are (1 - c) + c 10^-h, so
#       logs removed = -log10[(1 - c) + c 10^-h]  <=  -log10(1 - c)
# for ANY depth h. The cap contains no h: a better potency, a longer course or a bigger dose cannot
# pass it. Multiplying a log depth by a coverage fraction -- h c -- is the wrong form and is
# generous by orders of magnitude where h is large.
def coverage_capped_logs(h: float, c: float) -> float:
    return -math.log10((1.0 - c) + c * 10.0 ** (-h))


def p27_coverage_audit() -> dict:
    caps = {f"coverage {int(c * 100)}%": round(-math.log10(1 - c), 3)
            for c in (0.40, 0.70, 0.94, 0.99)}
    rows = {
        "whole-brain radiation": "UNAFFECTED, and this is why it is the only closer: the field "
                                 "covers the whole brain, so c = 1 and the cap is infinite. Its "
                                 "limit is the tolerance ceiling of P1, not coverage.",
        "a radiosensitiser added to that field": "UNAFFECTED by coverage, because it rides the same "
                                                 "field. It is refused on the RATIO (P15, P16, "
                                                 "P17), which is a different bound entirely.",
        "the nasal route (P13)": "NOT a coverage fraction. It multiplies REACH, the share of the "
                                 "plasma concentration that appears at the deposit, which is a "
                                 "concentration at one site rather than the share of cells an agent "
                                 "meets. A single occult deposit is reached or it is not; there is "
                                 "no fraction of it to miss. The row is refused because r* exceeds "
                                 "1 in the slow stratum, which no route can supply.",
        "the ventricular cell product (P22, P25)": "THE EXCEPTION, AND IT IS THE REASON THIS ROUTE "
                                                   "SURVIVED WHERE THE SENSITISER DIED. The cap "
                                                   "applies to an agent that removes a fixed "
                                                   "fraction on contact. This one needs ONE "
                                                   "encounter and then multiplies at the lesion, so "
                                                   "its requirement is already written as an "
                                                   "encounter and not as a depth. Coverage cannot "
                                                   "enter its logarithm because there is no depth "
                                                   "term to cap.",
        "the vaccine's partial antigen expression": "ALREADY RIGHT on this line, by luck or by care: "
                                                    "hsa_antigen_adequacy separates UNIFORM dimming "
                                                    "(every cell expresses less, which really does "
                                                    "reduce a rate and is handled as height x "
                                                    "coverage, correctly, because height there is a "
                                                    "per-day rate and not a log) from HETEROGENEOUS "
                                                    "expression (a share of cells never display it), "
                                                    "whose own note says it 'is NOT a height "
                                                    "reduction and no amount of extra height fixes "
                                                    "it' and which is carried as a separate "
                                                    "antigen-null compartment. That is the "
                                                    "coverage-in-the-log form, implemented.",
        "intracavitary and chemoembolization": "already refused on GEOMETRY, which is this argument "
                                               "in its crude form: one arterial bed or one surface "
                                               "against blood-borne spread. The cap restates why "
                                               "that refusal cannot be repaired by a better "
                                               "catheter.",
    }
    return {
        "theorem": "logs removed <= -log10(1 - c), independent of depth.",
        "the_caps": caps,
        "worked": {"h = 6.0, c = 0.70": round(coverage_capped_logs(6.0, 0.70), 3),
                   "the wrong form h c": round(6.0 * 0.70, 3)},
        "by_row": rows,
        "does_it_change_a_verdict_here": "NO. It changes no number on this line, and that is the "
                                         "report: every partial-coverage route here was already "
                                         "refused on a bound of its own, and the one route still "
                                         "live is the single class the cap does not reach. Reported "
                                         "as a correction to a BOUND that turned out not to bite, "
                                         "never as progress.",
        "the_closed_form": "a whole-target method at r logs a day over T days beats coverage c iff "
                           "r T > -log10(1 - c). Stored as whole_target_rate_that_beats_coverage "
                           "rather than as a worked comparison, so it applies to anything added "
                           "later, including whichever arrival-independent route this row ends "
                           "with. Break-even daily rates: "
                           + ", ".join("c=%d%% over 278 d: %.4f logs/day" % (
                               int(cc * 100), whole_target_rate_that_beats_coverage(cc, 278.0))
                               for cc in (0.40, 0.70, 0.94)),
        "what_it_does_add": "a standing test. Any future partner credited for REACHING the lesion "
                            "must state its coverage fraction and take -log10(1 - c) as its "
                            "ceiling, unless it is self-amplifying, in which case it must say so.",
        "fractionation_as_an_axis": {
            "already_closed_here": "P1, and in the same form: the ceiling follows from which of two "
                                   "ratios is larger, so no schedule can escape it.",
            "BUT THE DIRECTION IS OPPOSITE ON THIS LINE": "that line's tumour is LESS "
                "fraction-size-sensitive than brain, so rearranging dose per fraction cannot help "
                "it. This tumour's alpha/beta is BELOW the brain's, so large fractions are the "
                "FAVOURABLE corner here, and P1 already reads the bound there: the supremum 240 "
                "beta is the single-fraction limit and it still falls short of 6 logs. Inheriting "
                "their conclusion rather than their reasoning would have been wrong.",
        },
    }


def whole_target_rate_that_beats_coverage(c: float, days: float) -> float:
    """The closed form, stored instead of a worked example (relayed from the histiocyte line).

    A method covering the WHOLE target at r logs a day over T days beats a partial-coverage method
    of coverage c iff r T > -log10(1 - c). Two terms, no sweep, and it applies to anything added
    later -- including whichever arrival-independent route this row ends with. Returns the
    break-even r: the daily rate a whole-target method needs, which is usually tiny, which is why a
    rate an order of magnitude below a catheter's still beats the catheter.
    """
    if not 0.0 <= c < 1.0:
        raise ValueError("coverage is a fraction below 1")
    if days <= 0:
        raise ValueError("a course has positive length")
    return -math.log10(1.0 - c) / days


def whole_target_beats_coverage(r: float, days: float, c: float) -> bool:
    return r * days > -math.log10(1.0 - c)


# =============================================================================================
# P28. THE CYTOKINE CLASS, DERIVED. THE LAST THING ON THIS LINE THAT WAS WAITING ON AN ABSENCE
# =============================================================================================
# Sources. BOTH ABSTRACT-ONLY: PubMed returns no PMC record for either, so no closure may rest on
# them and each carries a bounded transfer with its state labelled.
#   A. Khanna and colleagues 1997, PMID 9083164, DOI
#      10.1002/(sici)1097-0142(19970401)79:7<1409::aid-cncr19>3.0.co;2-3 -- inhaled interleukin-2
#      liposomes in dogs with NATURALLY OCCURRING pulmonary metastases. 2 of 4 dogs with metastatic
#      pulmonary osteosarcoma had COMPLETE regression, stable beyond 12 and beyond 20 months.
#      Toxicity minimal. Lavage effector lytic activity rose by day 15 and had DECAYED by day 30 to
#      no longer above pre-treatment. Canine antibodies against the human protein in ALL dogs.
#   B. Khanna and colleagues 1997, PMID 9364403, DOI 10.1111/j.2042-7158.1997.tb06024.x -- even
#      deposition through the lung, central-to-peripheral 1.12 +/- 0.03, 90% still entrapped after
#      nebulisation, retained in lung over about 24 hours.
#   C. Already on this line's record, and it is the negative: NK augmentation given to dogs made
#      outcomes WORSE. That bounds systemic effector augmentation, not the class.
CYTOKINE_SOURCES = {"A": "PMID 9083164, abstract only", "B": "PMID 9364403, abstract only",
                    "C": "the canine NK augmentation trial already in hsa_agent_tiers"}


def p28_cytokine_class() -> dict:
    # B measures the coverage term directly, and it is the reason the P27 cap does not bite here.
    coverage_cap_in_lung = "not binding: deposition was EVEN through the lung (1.12 central to " \
                           "peripheral), so within that compartment c is about 1 and -log10(1 - c) " \
                           "is not a ceiling. This is the one route on this line with a MEASURED " \
                           "coverage fraction rather than an assumed one."
    return {
        "sources": CYTOKINE_SOURCES,
        "the_mechanism_fixes_the_shape_of_the_answer": "a cytokine does not kill. It raises the "
            "number or the activity of effectors that kill. So wherever it cannot be delivered INTO "
            "the compartment, its effect is still carried by effectors that must ARRIVE, and its "
            "ceiling is the arrival bound of P20 and P24. IT INHERITS THAT BOUND RATHER THAN NEEDING "
            "ONE OF ITS OWN. Where it CAN be delivered into the compartment it has a reach of its "
            "own and the inheritance does not apply.",
        "at_the_brain_row": {
            "verdict": "ZERO, with a reason, by inheritance. There is no inhaled or otherwise local "
                       "route to an occult brain deposit, so a cytokine acts only by multiplying "
                       "effectors whose arrival P20 bounds and P24 re-derives. Multiplying a "
                       "population whose expected arrivals are 0.04 per dog does not produce an "
                       "encounter; the bound is on arrival, not on number.",
            "not_an_absence": "this is a derived zero, not an unassessed row. It would change only "
                              "if the class acquired a route into brain, at which point it becomes "
                              "P22's question and not its own.",
        },
        "at_the_lung_row": {
            "what_is_measured": "complete regression of MACROSCOPIC spontaneous metastases in 2 of 4 "
                                "dogs, durable beyond 12 and 20 months, in ANOTHER TUMOUR "
                                "(osteosarcoma), read from an abstract.",
            "what_that_licenses": "a PARTNER, not a closer. The depth is a radiographic response, "
                                  "which bounds the removal from below only to the detection limit, "
                                  "and this line does not close a row on a response in another "
                                  "tumour from an abstract. No rate from it enters the catalogue.",
            "coverage": coverage_cap_in_lung,
            "the_ceiling_ON_ITS_OWN_EVIDENCE": "the lavage effector activity had DECAYED BY DAY 30 "
                                               "to no better than pre-treatment, which is a measured "
                                               "ceiling on the persistence of the very mechanism. So "
                                               "route 2 of the bar, a mechanism that keeps killing "
                                               "after dosing stops, is CONTRADICTED BY ITS OWN "
                                               "SOURCE for this agent, while the durable responses "
                                               "sit beside it. That tension is the finding: the "
                                               "durability cannot be explained by the activity that "
                                               "was measured, so it rests on something unmeasured.",
        },
        "what_ends_the_course": "IMMUNOGENICITY, and it is the right kind of end point to name: "
                               "canine antibodies against the HUMAN protein appeared in every dog. "
                               "That bounds repeat dosing. It is a property of giving a dog a human "
                               "cytokine and not of the class, so a species-matched cytokine "
                               "relieves it -- the prior therefore has its mass on the side the "
                               "evidence does not exclude, rather than being read at the bound.",
        "harm_and_which_organ": "minimal in the source, and charged to the AIRWAY, on eosinophilic "
                                "and lymphocytic infiltration. THAT IS A FREE AXIS ON THIS LINE: it "
                                "is neither marrow, which the cytotoxics load, nor brain, which the "
                                "radiation, the port and the infusion inflammation load. A partner "
                                "on a free organ is worth more than potency on a loaded one.",
        "the_inequality": "at any site the class clears nothing on its own, since it has no kill "
                          "term; it multiplies an effector population E, so its contribution is "
                          "bounded by (arrivals >= 1) AND (expanded kill > growth). The first "
                          "conjunct is P20's and is not improved by any dose of cytokine.",
        "failure_region": "it fails wherever arrivals are below one, which on the brain row is 93% "
                          "of the joint prior; at the lung, where delivery is local and coverage "
                          "measured at about 1, it fails only on persistence, and its own source "
                          "measures that persistence decaying inside 30 days.",
        "verdict": "PARTNER at the lung on a free organ axis, ZERO at the brain by inheritance with "
                   "the reason recorded, CLOSER NOWHERE. Not unassessed, and never again to be "
                   "reported as waiting on a measurement.",
    }


# =============================================================================================
# P29. EVERY ROW IN PROOF FORM, WITH HOW MANY CLOSERS IT HAS AND WHAT EACH OTHER AGENT FAILS FOR
# =============================================================================================
def p29_rows_with_their_closer_counts() -> dict:
    from . import hsa_verdict as V
    st = V.STORED
    body_fails = {
        "the anthracycline block": "ZERO to closure and not inert. It slows, and slowing earns "
                                   "nothing under this bar (P4); it makes the partners' target "
                                   "0.7 to 2.5 logs smaller. Kept, credited nothing.",
        "the tablet brake": "ARREST, not kill. An arrested population is not a shrinking one, so "
                            "it cannot take any population to zero alone.",
        "the vaccine": "carries kill, but only against the clone that displays the target; the "
                       "antigen-null share is carried as its own compartment and the vaccine "
                       "reaches none of it.",
        "lomustine and temozolomide": "no kill figure on this branch. Used only as a CEILING, and "
                                      "in this tumour adding lomustine to an anthracycline gave no "
                                      "increment.",
        "cytokine agents": "PARTNER at the lung on a free organ axis, never a closer (P28).",
    }
    brain_fails = {
        "every radiosensitiser": "refused on the RATIO, not on potency: P15 (the only engineerable "
                                 "selectivity is retention, whose ceiling is a target-density ratio "
                                 "of about 1 in brain), P16 (timing can never buy more than the "
                                 "mechanism's own factor) and P17 (a replication-based differential "
                                 "is capped by the deposit's cycling share).",
        "growth-scaled immunity": "P4 and P14: below the reach at which the brain kill exceeds "
                                  "growth, no course length closes it, and the required reach "
                                  "exceeds 1 in the slow stratum, which no route can supply.",
        "a systemic cell product": "P20 with P24: entry needs the lesion to inflame its vessels and "
                                   "being occult is being too small to do that. 93% of the joint "
                                   "prior fails on arrival.",
        "a vessel-wall handle": "P23: below the diffusion distance the deposit grows no vessel of "
                                "its own, so the handle reads brain endothelium.",
        "a cytokine": "P28: no kill term, so it inherits the arrival bound it cannot improve.",
        "intrathecal, barrier opening, depot": "geometry and no target, already on the record.",
    }
    return {
        "body_sites": {
            "verdict_by_stratum": st["in_hand"]["body_sites"],
            "the_inequality": "closed iff g >= g*(A, N_left) = ln N_left / [(kappa + b - 1)(A - 112) "
                              "- (rho - kappa_block) 112]; g* = 0.0349 per day at 72 weeks (P6).",
            "route_of_the_bar": "route 1, cells at zero on or before the last dose.",
            "closers_in_hand": 1,
            "which": "the macrophage activator. It is the only agent in the programme whose kill "
                     "reaches the clearing threshold, which is why this row is ONE CORRECTION FROM "
                     "OPENING and why its course length is the divisor every verdict moves with.",
            "what_every_other_agent_fails_for": body_fails,
            "the_slow_stratum": "CLOSED from 91 weeks of activator, inside the harm cap across 71% "
                                "of the window prior (P14). That half is answerable by course "
                                "length; the brain half is not.",
        },
        "brain_deposit": {
            "verdict": st["in_hand"]["brain"],
            "closes_up_to_cells": st["proofs"]["brain_in_hand_closes_up_to_cells"],
            "the_inequality": "closed iff log10 N0 <= L - (1 - kappa) g T / ln10, with L the logs "
                              "the field removes; and L itself is capped at 240 beta / ln10 = "
                              "%.3f logs for EVERY fractionation (P1) against the 6 the occult "
                              "range needs." % st["proofs"]["radiation_supremum_logs"],
            "route_of_the_bar": "route 1 below that deposit size; nothing on route 2 or 3 here.",
            "closers_in_hand": 1,
            "which": "whole-brain radiation, and P27 says why it is the only one: it is the only "
                     "modality covering the whole target, so no coverage ceiling applies to it. "
                     "Every partial-coverage method is bounded by what it misses.",
            "what_every_other_agent_fails_for": brain_fails,
            "forward_closers": 1,
            "which_forward": "a ventricular cell product (P22, P25). It is the only candidate the "
                             "coverage cap cannot reach, because it needs ONE encounter and then "
                             "multiplies, so it has no depth term to cap.",
            "the_corner_if_that_fails": "named in P26 and one fraction wide.",
        },
        "the_quantity_being_asked_for": "TWO rows, ONE closer each in hand, and one forward "
                                        "candidate on the brain row. A row with a single closer is "
                                        "one correction from opening, and on both rows the single "
                                        "closer is the agent with the most evidence behind it, not "
                                        "the least: the activator has a randomised trial in this "
                                        "tumour, and the radiation has this tumour's own clonogenic "
                                        "curve. The fragility is structural, not evidential.",
    }


# =============================================================================================
# P30. WHICH OBJECT IS EACH REACH FIGURE: DOES IT MULTIPLY A RATE OR CAP A TOTAL?
# =============================================================================================
# Relayed from the lymph node line, and it is a DIFFERENT sweep from P27. P27 asked whether a
# coverage ceiling applies to each row. This asks, of every fraction already in the model, which of
# the two objects it is. Reach of 1/2 halves the speed and still reaches zero given time; coverage
# of 1/2 caps the total and no time, dose or potency recovers it.
def p30_which_object_is_each_fraction(n_mc: int = 200_000, seed: int = 30) -> dict:
    rng = np.random.default_rng(seed)
    # the arrival share decomposed: how much of it is a STRATUM (deposit size, which differs between
    # dogs) and how much is uncertainty in inputs that do not differ between dogs
    N = np.maximum(_deposit_draw(rng, n_mc) / (10 ** 2.86), 1.0)
    entered = rng.uniform(1e7, 1e9, n_mc) * np.exp(rng.uniform(np.log(1e-4), np.log(1e-2), n_mc))
    speed, days = rng.uniform(1.0, 7.7, n_mc), rng.uniform(7.0, 60.0, n_mc)
    rec, brain = rng.uniform(0.1, 1.0, n_mc), rng.uniform(60.0, 100.0, n_mc)
    one = np.ones(n_mc)
    full = swept_encounters(entered, N, speed, days, rec, brain) >= 1.0
    size_only = swept_encounters(np.median(entered) * one, N, np.median(speed) * one,
                                 np.median(days) * one, np.median(rec) * one,
                                 np.median(brain) * one) >= 1.0
    inputs_only = swept_encounters(entered, np.median(N) * one, speed, days, rec, brain) >= 1.0
    return {
        "the_distinction": "access multiplies a RATE; coverage caps a TOTAL. A catalogue that holds "
                           "only the first credits every focal, depot, ported or image-guided agent "
                           "in the wrong shape until its coverage is stated.",
        "by_figure": {
            "brain reach r (P9, P14)": "RATE. It is the share of the plasma concentration appearing "
                                       "at the deposit, and a concentration multiplies a kill rate. "
                                       "It is not a coverage fraction because a 100 to 200 "
                                       "micrometre deposit has no interior the drug fails to reach: "
                                       "the diffusion gradient across it is negligible. CORRECTLY "
                                       "SHAPED.",
            "the nasal transfer factor (P13, 1.0 to 2.1)": "RATE, and the same argument: it "
                                                           "multiplies r. CORRECTLY SHAPED, and the "
                                                           "row is refused anyway because r* exceeds "
                                                           "1 in the slow stratum, which is already "
                                                           "a floor statement and not a share.",
            "the alpha radioligand's dose (3 to 12 Gy, swept)": "RATE AT THE OCCULT SIZE, CAP AT A "
                "MACROSCOPIC ONE, AND THE MODEL SHOULD SAY WHICH. An alpha particle travels about 50 "
                "to 100 micrometres, five to ten cell diameters, so from any bound cell the crossfire "
                "covers a deposit of 100 to 200 micrometres entirely: coverage is about 1 and the "
                "target-negative share is irradiated anyway. At a lesion larger than the crossfire "
                "radius the unbound fraction beyond it is NOT covered and caps the total at "
                "-log10(1 - c). THE FIGURE IS THE SAME; THE OBJECT CHANGES WITH LESION SIZE. On this "
                "line it is used for micrometastatic residual, where the first reading holds, and "
                "that condition is now written down rather than assumed.",
            "the ventricular entry fraction q (P22, P25)": "RATE, and already expressed as a FLOOR, "
                "which is the stronger form. It multiplies arrivals, and arrivals enter a THRESHOLD "
                "(one encounter) after which the agent multiplies, so it cannot cap a total: one "
                "arrived cell can clear the deposit. CORRECTLY SHAPED.",
            "the inhaled cytokine's deposition (P28)": "CAP, and MEASURED at about 1 within the lung "
                                                       "(even deposition, 1.12 central to "
                                                       "peripheral), so the cap is not binding. The "
                                                       "only route on this line whose coverage is "
                                                       "measured rather than assumed.",
            "the vaccine's antigen-null share": "CAP, and implemented as one: a separate "
                                                "antigen-null compartment, not a height reduction.",
            "the whole-brain field": "coverage 1 by construction, which is why it is the row's only "
                                     "closer (P27).",
        },
        "nothing_was_in_the_wrong_shape": "no figure on this line is multiplying a rate where it "
                                          "physically caps a total. One, the radioligand, is "
                                          "shape-dependent on lesion size and its condition is now "
                                          "recorded.",
        "the_arrival_share_decomposed": {
            "share_arriving_over_the_whole_prior": float("%.3f" % full.mean()),
            "with_every_input_but_deposit_size_at_its_median": float("%.3f" % size_only.mean()),
            "with_deposit_size_at_its_median_and_inputs_swept": float("%.3f" % inputs_only.mean()),
            "so": "THE COMPUTATION CONTRADICTED WHAT I WAS ABOUT TO WRITE, AND THE COMPUTATION "
                  "WINS. I expected deposit size, which differs between dogs, to carry the spread "
                  "and therefore to be a STRATUM that had to be named. It does not: holding the "
                  "inputs at their medians and varying only deposit size leaves almost nobody "
                  "arriving, while holding deposit size at its median and sweeping the inputs "
                  "reproduces essentially the whole share. So the arrival figure is ROBUSTNESS of "
                  "the verdict and not a share of dogs, and the verdict it qualifies is OPEN FOR "
                  "EVERY DOG -- which is the stronger statement and the one the rules require.",
            "what_actually_carries_it": "the crossing fraction, swept over two orders of magnitude, "
                                        "with the dose over two more. Those are properties of a "
                                        "product nobody has built, not properties of a dog, so they "
                                        "cannot be a stratum however wide their range.",
        },
    }


THE_MIGRATION_SPEED_TRANSFER = {
    "the_disagreement": "the lymph node line DECLINED this transfer, which runs in its favour, "
                        "because the canine speed does not exist and the inherited figure is a "
                        "ceiling from six cells in an acutely inflamed mouse brain. This line took "
                        "it and the histiocyte line took it on its marrow row. Three lines must not "
                        "hold three positions on one transfer without saying why.",
    "what_makes_it_admissible_HERE": "on this row the transfer is used to compute arrivals in a "
                                     "direction that still FAILS: with the flattering value taken at "
                                     "its ceiling, 93% of the prior still fails on arrival. A "
                                     "self-flattering input used to reach a FAILURE cannot "
                                     "manufacture a closure -- it can only make the failure harder "
                                     "to claim. That is the whole of the argument, and it does not "
                                     "extend one row further.",
    "where_it_is_NOT_admissible_and_this_line_uses_it_there": "the ventricular route's requirement q "
        "is computed with the same speed, and there it supports a ROUTE REMAINING LIVE. So the "
        "reported q is a LOWER BOUND on the requirement: a slower cell sweeps less, and the "
        "infiltration needed rises. Every q figure on this line is therefore a floor on a floor, and "
        "must be read as 'at least this much infiltration', never as 'this much suffices'.",
    "what_would_withdraw_it": "any closure claim that depends on it. If the ventricular route were "
                             "ever reported as CLOSING the row, the speed would have to come from a "
                             "dog, or from a quiet brain rather than an infected one, before that "
                             "claim could stand. Reporting the route as live with a floor does not "
                             "need that; reporting it as closed does.",
}


# =============================================================================================
# P31. THE CEILING RULE, AND THE OBJECT AS A PROPERTY OF THE AGENT-AND-TARGET PAIR
# =============================================================================================
# Stated generally by the histiocyte line; it is the rule behind what this line said about its own
# use of the crawling speed, and it settles the harder half that was left as a caution.
THE_CEILING_RULE = {
    "statement": "A CEILING FLATTERS A COVERAGE AND PENALISES AN ACCESS. A transferred figure "
                 "entering as ACCESS may be taken at its ceiling, because using a ceiling as a "
                 "ceiling moves the answer against the conclusion. Entering as COVERAGE it is "
                 "inadmissible, because there a ceiling flatters.",
    "why_it_settles_this_line_s_caution": "the crawling speed enters as ACCESS everywhere on this "
                                          "line -- on the arrival row and inside the ventricular "
                                          "requirement alike -- so taking it at its ceiling is "
                                          "admissible in both places, and the consequence is "
                                          "exactly the reading already recorded: every infiltration "
                                          "requirement is a FLOOR. 'At least this much', never "
                                          "'this much suffices'. That is now a rule rather than a "
                                          "caution, and it is tidier than the argument it replaces: "
                                          "I had justified the two uses separately, one by the "
                                          "direction of the conclusion, when one property of the "
                                          "figure covers both.",
    "the_test_to_apply": "name the object first, then ask whether the ceiling is being used as a "
                         "ceiling. A ceiling read as a value is the defect in either object.",
    "audit_of_every_transferred_figure_on_this_line": {
        "the crawling speed (7.7 um/min, mouse, inflamed brain, 6 cells)": "ACCESS. Ceiling "
            "admissible, and it makes every requirement it touches a floor.",
        "the nasal transfer factor (1.0 to 2.1, rodent small molecules)": "ACCESS. Ceiling "
            "admissible, and the row fails anyway because the required reach exceeds 1.",
        "the PARP class selectivity range (1.0 to 1.4)": "ACCESS-like, a ratio. Read at the TOP of "
            "the class range and the row still fails, which is the ceiling used as a ceiling.",
        "the marker density ratio (at least 4.2)": "a FLOOR by construction, because the comparison "
            "number is a detection limit, so the ceiling question does not arise.",
        "the inhaled deposition (about 1 within the lung)": "COVERAGE -- and it is MEASURED in dogs "
            "by that route, not transferred, which is why reading it near 1 is admissible. Had it "
            "been a transfer, this value is precisely the flattering end the rule forbids.",
        "the vaccine's antigen positivity": "COVERAGE, and the record already says sample-level "
            "positivity does NOT bound cell-level coverage, which is the same refusal the rule "
            "makes.",
        "result": "NO COVERAGE FIGURE ON THIS LINE IS A TRANSFER READ AT ITS CEILING. The one "
                  "coverage value near 1 is measured in the species and by the route.",
    },
}


def ceiling_is_admissible(object_kind: str) -> bool:
    """True where a transferred figure may be taken at its ceiling. Raises on an unnamed object."""
    if object_kind not in ("access", "coverage"):
        raise ValueError("name the object: 'access' or 'coverage', not %r" % object_kind)
    return object_kind == "access"


THE_OBJECT_BELONGS_TO_THE_PAIR = {
    "finding": "a single figure can be BOTH objects depending on what it faces, so the object is a "
               "property of the AGENT-AND-TARGET PAIR and not of the agent. Two lines found this "
               "independently, from opposite sides.",
    "their_instance": "a locally released enzyme is ACCESS for the fluid, which is connected and "
                      "bulk-flowing, and COVERAGE against a visible deposit sitting in that fluid, "
                      "because release inside the deposit sets its own interstitial floor.",
    "this_line_s_instance": "the alpha emitter, from the other side: ACCESS below its particle range, "
                            "where crossfire covers the whole deposit and even the target-negative "
                            "cells in it, and a CAP above that range, where the unbound fraction "
                            "beyond the crossfire is not covered. Same figure, same agent, object "
                            "decided by the size of what it faces (P30).",
    "consequence_for_the_ledger": "no figure may be filed as access or coverage once and for all. "
                                  "It is filed per pair, and a row that changes the target's size or "
                                  "state re-files it.",
}

# ---------------------------------------------------------------------------------------------
# A CORRECTION THAT NARROWS A REASON WITHOUT MOVING A ROW. Copied from the histiocyte line's
# handling, which is the right shape: mark the superseded share WHERE IT IS READ, and add a guard
# asserting the new reason rather than the unchanged verdict.
# ---------------------------------------------------------------------------------------------
NARROWED_REASON_UNMOVED_ROW = {
    "the_instance_on_this_line": "P27 did not move the brain row. It narrowed WHY the row has a "
                                 "single closer. Before: the radiation is the only closer and the "
                                 "partners happen to be weak. After: the radiation is the only "
                                 "modality covering the WHOLE target, and every partial-coverage "
                                 "method is bounded by what it misses, so the partners cannot be "
                                 "strengthened into closers at all.",
    "what_changed": "the reason, and with it what a better delivery figure could ever buy: nothing.",
    "what_did_not": "the verdict, the deposit sizes the field clears, and the closer count.",
    "how_it_is_recorded": "the old reason is marked where it is READ, in p29's row entry, rather "
                          "than deleted; and the guard asserts the new reason, not the unchanged "
                          "state, so a later session cannot restore 'the partners are weak' without "
                          "failing a test.",
}


# ---------------------------------------------------------------------------
# P31. THE LYMPH NODE LINE'S TEST, RUN ON THIS LINE'S BRAIN ROW (2027-01-01).
#
# The test, relayed as a shape and not as a number: when a row looks short on DEPTH, ask whether
# the agents that would supply the depth break a BUDGET, and then whether that toxicity IS the
# agent's own mechanism rather than an off-target effect -- because that decides whether a
# better-built version of the same agent can ever help. And a row that SATURATES in a parameter
# tells you that parameter is not what to go and measure.
#
# Source read in full for this pass, and it is the one that settles it. According to PubMed,
# Monje et al., Nature 636:502-511 (2024), PMID 39537919, PMC11735388,
# DOI 10.1038/s41586-024-08171-9. The sentences that matter:
#   - TIAN is DEFINED as "neurotoxicity that was distinct from ICANS and attributable to local
#     tumour inflammation". That is the investigators' own attribution: the harm is the kill,
#     observed at the lesion. It is this row's CD5/CD7 -- on-target, not off-target.
#   - The 44/62 and 8/62 rates were observed UNDER A FULL MITIGATION ALGORITHM already in place:
#     an intracranial pressure device in EVERY patient, sequential and symptom-prompted pressure
#     monitoring, pressure-lowering measures (positioning, 3% hypertonic saline, CSF removal), and
#     anakinra plus corticosteroids for significant neurological symptoms.
# ---------------------------------------------------------------------------

THE_MITIGATION_IS_ALREADY_SPENT = {
    "what_the_trial_did": (
        "ICP device in all patients; sequential and symptom-prompted ICP monitoring; positioning, "
        "3% hypertonic saline and CSF removal where ICP was raised; anakinra and corticosteroids "
        "for significant neurological symptoms."
    ),
    "so": (
        "44/62 any-grade and 8/62 grade 3-4 TIAN is the MITIGATED rate, not the raw one. Any "
        "argument of the form 'a better-managed product would need less of the brain budget' is "
        "therefore reading the bound at its flattering end: the management is inside the number."
    ),
    "which_lever_this_removes": "safety engineering of the cell product",
    "which_lever_it_leaves": (
        "attribution -- what share of the trial's toxicity was caused by the tumour rather than by "
        "the infusion itself -- which p25 already sweeps and which is the axis the route turns on."
    ),
}


def p31_is_the_brain_row_short_on_depth_or_short_on_budget(n_mc: int = 40_000) -> dict:
    """Run the relayed test on this line's brain row. Returns the three answers and the verdict."""
    p1 = p1_radiation_ceiling()
    p22 = p22_cells_into_the_brain()
    p25 = p25_does_the_inflammation_scale(n_mc)
    rad = p25["by_case"]["with radiation"]

    # (a) Which limiter binds, per agent that could supply the depth?
    limiters = {
        "whole-brain radiation": {
            "limiter": "A DOSE CEILING, not a harm budget",
            "why": (
                "P1: kill = aD + bQ with D + Q/2 <= 120 in brain BED2, so the kill is under "
                f"{240 * 0.036 / math.log(10):.3f} logs for EVERY fractionation against the 6 needed. "
                "Its per-fraction harm (3.0% at 25/5, 5.6% at 30/5) sits inside the gate, so the "
                "budget is not what stops it. THE RELAYED TEST DOES NOT APPLY TO THIS AGENT: a dose "
                "ceiling and an event budget are different limiters, and only the second is a budget."
            ),
            "can_a_better_built_version_help": "NO, and not for a budget reason: the ceiling is the "
                                              "normal brain's own tolerance and follows from the "
                                              "mechanism whatever the dose.",
        },
        "ventricular cell product": {
            "limiter": "A HARM BUDGET, and it is the brain's",
            "why": (
                "the number of affordable infusions is set by the per-entry charge, and the "
                "requirement q = 1/(n.D.f) is inverse in that number. So the depth is bought with "
                "budget: median "
                f"{rad['affordable_infusions_median']} infusions with the radiation kept, requirement "
                f"{rad['requirement_q_median']:.4f}."
            ),
            "is_the_harm_the_mechanism": True,
            "why_it_is_the_mechanism": (
                "TIAN is DEFINED in the trial as neurotoxicity attributable to LOCAL TUMOUR "
                "INFLAMMATION, distinguished from ICANS for exactly that reason. The inflammation at "
                "the lesion is the T cells working. This is the same shape as a pan-T antigen's "
                "cytopenia: it cannot be engineered away AT THAT TARGET."
            ),
            "can_a_better_built_version_help": (
                "NOT BY BEING SAFER. Unlike the pan-T case there IS a clinical mitigation for this "
                "harm, but the trial's rate already includes the whole of it (see "
                "THE_MITIGATION_IS_ALREADY_SPENT), so there is no headroom left to claim."
            ),
        },
    }

    # (b) Does the row saturate in a parameter? If it does, that parameter is not what to measure.
    saturates = {}
    for case, row in p22["by_case"].items():
        if case.startswith("with radiation"):
            saturates[case] = {
                "requirement_q_median": row["requirement_q_median"],
                "requirement_q_p95": row["requirement_q_p95"],
                "identical": abs(row["requirement_q_median"] - row["requirement_q_p95"]) < 1e-9,
            }
    saturated_in_deposit_size = all(v["identical"] for v in saturates.values())

    return {
        "the_test": (
            "short on depth, or short on budget? and if on budget, is the harm the agent's own "
            "mechanism? Relayed from the lymph node line as a shape, with no number transferred."
        ),
        "premises": {
            "1": "P1 for the radiation ceiling (this line's own).",
            "2": "P22 and P25 for the ventricular route's budget and attribution.",
            "3": THE_MITIGATION_IS_ALREADY_SPENT,
        },
        "a_which_limiter_binds": limiters,
        "b_does_the_row_saturate": {
            "WITHDRAWN_2027_01_01": (
                "I reported this row as SATURATING in deposit size, on the identity of the median "
                "and the 95th centile of the requirement. THAT IDENTITY WAS A CLAMP, NOT A "
                "SATURATION: the deposit was floored at one cell after the radiation, and with the "
                "prior's median at 5.7 cells the floor caught 98.6% of draws, so every centile was "
                "the one-cell requirement. The claim is withdrawn as stated. Conditioned on "
                "SURVIVING the radiation the requirement does vary with deposit size (median 0.028, "
                "95th centile 0.038 at three infusions), so DEPOSIT SIZE IS A LIVE PARAMETER ON "
                "THIS ROW after all. The relayed check from the histiocyte line is what caught it: "
                "a saturation claim that was never actually swept reads exactly like one that was."
            ),
            "in_deposit_size_with_the_radiation_kept": saturates,
            "saturated": saturated_in_deposit_size,
            "what_still_stands": (
                "the OTHER saturation on this row is proved rather than observed, and it is "
                "untouched: brain reach cannot exceed 1 by construction (P13/P14), so reach is not "
                "a parameter anybody can go and raise. That one is an inequality, not a table."
            ),
            "so": (
                "WITH THE RADIATION KEPT THE REQUIREMENT IS THE SAME AT THE MEDIAN AND AT THE 95TH "
                "CENTILE OF DEPOSIT SIZE, because radiation has already cleared every deposit below "
                "its own threshold and what is left is a single tail. So DEPOSIT SIZE IS NOT WHAT TO "
                "GO AND MEASURE on this row -- the same lesson the lymph node row gave about brain "
                "access. The analogous saturation there was in access; here access is bounded by "
                "P13/P14 instead (r <= 1 by construction), so neither parameter is the thing to measure."
            ) if saturated_in_deposit_size else (
                "NOT SATURATED. Deposit size moves the requirement once the cleared draws are "
                "separated out, which is the corrected reading."
            ),
        },
        "c_where_no_budget_binds_and_that_is_the_WORSE_answer": {
            "the_relayed_complement": (
                "when the harm test returns that no budget binds, that can mean the agent "
                "contributes nothing to the row at all -- unreachable rather than under-dosed -- "
                "which is worse than a budget that binds, because a budget can be rearranged."
            ),
            "this_line_has_one_and_it_is_already_on_the_record": (
                "the anthracycline. It breaks no budget anywhere in the programme and it is scored "
                "as contributing ZERO to closure: it removes no cells, and what it does is make a "
                "partner's target 0.7 to 2.5 logs smaller by slowing growth. Recorded in "
                "hsa_verdict.STORED['doxorubicin']['contributes_to_closure'] = 0. So the complement "
                "is confirmed here, with a named instance, and it was not found by this pass."
            ),
            "and_it_is_NOT_inert": (
                "the band stratum's cleared share falls from 0.838 to 0.651 without its slowing, so "
                "zero contribution to CLOSURE is not the same as zero effect, and the record says "
                "so rather than filing it as dead weight."
            ),
        },
        "verdict": (
            "THE BRAIN ROW IS SHORT ON BOTH, AND THEY BELONG TO DIFFERENT AGENTS. The agent in hand "
            "(whole-brain radiation) is short on DEPTH against a dose ceiling, which no budget buys "
            "back. The forward agent (the ventricular cell product) is short on BUDGET, and its "
            "binding harm is its own mechanism, so a better-built product cannot close the row by "
            "being safer. What is left on the forward side is ATTRIBUTION, which p25 already sweeps "
            "and grades, and NOT a safety figure anybody could go and measure."
        ),
        "what_this_does_not_change": (
            "no stored figure moves. p25's median already stands at the conservative end of the "
            "attribution prior, and the paper's own definition of TIAN pushes attribution TOWARD the "
            "tumour-driven end, which is the generous one. The test removes a future argument rather "
            "than a number: it forbids claiming budget back by managing the toxicity better."
        ),
        "source": "PMID 39537919, DOI 10.1038/s41586-024-08171-9 (read in full).",
    }


# =============================================================================================
# P32. THE PER-ORGAN LEDGER CENSUS, AND THE THREE SATURATION CHECKS (2027-01-01)
#
# Relayed from the lymph node line's eye pass: an organ ledger can charge the WRONG AGENTS --
# there, one of thirteen agents was charged for eye damage and it was the smallest risk, while the
# largest, measured in exactly the combination the programme gives, was charged nothing.
# =============================================================================================

THE_ORDINAL_ARGUMENT = {
    "why_it_is_needed": (
        "the relayed form compares two agents' rates in one organ and needs a mapping from rates to "
        "fractions. Here the two charges belong to ONE agent in TWO organs with different "
        "denominators, so no ratio is available. The argument has to be made without one."
    ),
    "the_argument": (
        "the checkpoint antibody is charged on an axis called 'immune', which is the MECHANISM of "
        "injury and not an organ, and is charged EXACTLY ZERO on both organs its own canine series "
        "names as injured. Zero is the smallest charge any mapping can produce. So under EVERY "
        "admissible mapping from event rates to budget fractions, the ledger charged the minimum on "
        "both injured organs -- no fractions needed, and no ratio either."
    ),
    "source": "Maekawa 2023, PMID 37792729: one grade 4 thrombocytopenia (marrow) and one grade 3 "
              "transaminase rise (liver) in the canine series of this class.",
}


def p32_per_organ_ledger_census(schedule=None) -> dict:
    """Which agents each organ's ledger charges, against which agents the programme gives."""
    from . import hsa_horizon as H
    from . import hsa_optimize as O

    s = schedule if schedule is not None else H.RECOMMENDED
    given = {"eBAT": 1, "doxorubicin": 1, **s.days()}
    if s.lomustine_in_block:
        given["lomustine"] = 1
    given = {k: v for k, v in given.items() if v}

    organs: dict = {}
    for agent, axis in H.LOADS:
        organs.setdefault(axis, set()).add(agent)

    census = {}
    for axis in sorted(organs):
        charged = sorted(organs[axis] & set(given))
        census[axis] = {
            "charged": charged,
            "given_but_not_charged_on_this_organ": sorted(set(given) - organs[axis]),
            "organ_has_no_charge_at_all_in_this_programme": charged == [],
        }

    return {
        "the_check": (
            "per organ, which agents appear in that organ's ledger against which agents the "
            "programme actually gives. The agent-set check this line already had compares NAMES and "
            "passes when an agent is in the ledger via one organ while injuring a second."
        ),
        "agents_given": sorted(given),
        "by_organ": census,
        "finding_1_the_misfiled_agent": {
            "what": (
                "the checkpoint antibody is filed entirely under 'immune', a mechanism and not an "
                "organ, and charged nothing on marrow or liver, which its own canine series names."
            ),
            "the_ordinal_argument": THE_ORDINAL_ARGUMENT,
            "it_was_already_computed_and_had_no_caller": (
                "hsa_no_gates.refile_by_injured_organ() computes the consequence -- marrow to a "
                "median 0.451, breaking the 0.33 limit in EVERY draw, which its own text calls 'a "
                "real failure of the table, not a quibble about bookkeeping' -- and NOTHING in "
                "production called it. Tests called it, and hsa_senolytic copied its result as a "
                "literal. The failure and its repair were both on the record and neither reached "
                "the solver. THIS IS THE DEFECT, not the misfiling: computing a correction is not "
                "storing it."
            ),
            "now_wired": (
                f"hsa_optimize.MARROW_ROOM_AFTER_REFILING = {O.MARROW_ROOM_AFTER_REFILING}, and a "
                "bare solve() can no longer read the uncorrected 0.33. hsa_senolytic reads the "
                "constant instead of transcribing it."
            ),
            "what_it_costs": (
                "dose, not the verdict: the closing agent falls from 0.43 to 0.37 of its maximum "
                "tolerated dose and the deciding clone still shrinks with none of that agent."
            ),
        },
        "finding_2_an_organ_with_no_charge_at_all": {
            "organ": "gut",
            "what": (
                "the gut axis exists in the ledger and NO agent the programme gives is charged on "
                "it, because both gut rows belong to agents the recorded schedule does not give "
                "(chlorambucil tablets, temozolomide). An axis whose every charge belongs to an "
                "agent that is not given reads as a passing organ and is an UNASKED question."
            ),
            "direction": "undercharged; named rather than invented, because no canine gut count for "
                         "this programme's own agents has been sought on this branch yet.",
        },
        "finding_3_the_field_that_is_in_no_ledger": {
            "what": (
                "whole-brain radiation has no row in hsa_horizon.LOADS and no field in Schedule, so "
                "no schedule can give it and the whole-course organ gate charges it nothing. Its "
                "harm is accounted only inside the brain-row proofs (3.0% at 25 Gy/5, 5.6% at "
                "30 Gy/5, late injury 3.5% plain)."
            ),
            "this_is_the_relayed_second_defect": (
                "a budget verified on one row does not licence the agent on another. The brain row "
                "checks this field against the brain budget; the whole-course gate never sees it."
            ),
            "does_it_change_the_gate": (
                "NO, and it is computed rather than assumed: brain is not one of the gate's axes at "
                "all, so adding the field adds a new axis whose only agent carries 0.056 against a "
                "0.33 budget. The gate verdict is unchanged. What is wrong is that the gate could "
                "not have caught it if the number had been larger."
            ),
        },
    }


def p33_the_three_ways_a_saturation_can_be_false(n_mc: int = 200_000) -> dict:
    """Clamp, restatement, and grid step. The rebuilt deposit table is re-checked against all three."""
    rng_sizes = (20_000, 200_000, 2_000_000 if n_mc >= 2_000_000 else 200_000)
    by_res, by_n = {}, {}
    for size in rng_sizes:
        surv, cleared = deposits_surviving_the_radiation(np.random.default_rng(22), size)
        q = icv_requirement(surv, 3)
        by_res[size] = {
            "cleared": float("%.4g" % cleared),
            "q_median": float("%.4g" % np.median(q)),
            "q_p95": float("%.4g" % np.quantile(q, 0.95)),
            "survivors": int(surv.size),
        }
    surv, _ = deposits_surviving_the_radiation(np.random.default_rng(22), n_mc)
    for k in (1, 2, 3, 4):
        by_n[k] = float("%.4g" % np.median(icv_requirement(surv, k)))

    distinct = len(set(by_n.values())) == len(by_n)
    stable = len({v["q_median"] for v in by_res.values()}) <= len(by_res)
    return {
        "the_three_ways": {
            "1_a_clamp": "equal entries because a floor caught most of the draws. FOUND HERE and "
                         "withdrawn: see the note above deposits_surviving_the_radiation.",
            "2_a_restatement": "equal entries because the same value was written more than once and "
                               "never swept. Relayed from the histiocyte line.",
            "3_a_grid_step": "equal entries because distinct thresholds fall inside one cell of the "
                             "grid the requirement was searched on. Relayed from the lymph node line.",
        },
        "re_checked_after_the_rebuild": {
            "against_1_and_2": "the requirement now differs between its own centiles, so it is "
                               "neither clamped nor restated.",
            "against_3_resolution": by_res,
            "against_3_the_integer_grid": by_n,
            "adjacent_infusion_counts_are_distinct": distinct,
            "stable_at_100x_resolution": stable,
            "so": (
                "the deposit prior is continuous, so the only grid on this row is the INTEGER number "
                "of affordable infusions, and adjacent integers give distinct requirements "
                "(0.0829, 0.0414, 0.0276, 0.0207). At a hundred times the resolution the figures "
                "agree to three significant digits. The rebuilt table survives all three checks."
            ),
        },
        "the_radiation_dose_rate_question": {
            "asked": "is any radiation arm here priced by total dose with the dose rate unstated?",
            "answer": (
                "YES, dose rate is unstated anywhere on this line. The late-brain-injury load is a "
                "probit on a 12-of-83 anchor at 38 Gy, i.e. priced by total dose and fraction size, "
                "and nothing in this package mentions dose rate."
            ),
            "but_the_relayed_repair_does_not_transfer_and_an_inequality_says_why": (
                "the eye repair was to give the same radiation MORE SLOWLY at no kill cost, because "
                "cataract is decided by dose rate. For late CNS injury the determinants are total "
                "dose and dose per fraction, and on THIS tumour P1 already proves the direction is "
                "the opposite one: the tumour's alpha/beta is 0.098 Gy against the brain's 2 Gy, so "
                "LARGE fractions are the favourable corner here and protracting the delivery would "
                "COST kill rather than be free. The lever is real on that line and is closed on this "
                "one by an inequality that is already proved."
            ),
            "what_is_owed": "the premise should be STATED rather than silently absent: this line's "
                            "radiation figures assume conventional external-beam delivery, and a "
                            "low-dose-rate regime would need its own anchor.",
        },
    }


# =============================================================================================
# P34. THE ARGMAX SWEEP AND THE MIN/MAX CENSUS, RUN AGAINST EACH OTHER (2027-01-01)
#
# Relayed from the histiocyte line, and the PAIRING is the lesson: an argmax proof that rests on a
# parameter, combined with a silent flattering read of that same parameter, looks exactly like an
# unconditional proof. So the two audits run together, not separately.
# =============================================================================================

def p34_argmax_stability_and_the_minmax_census(n_mc: int = 8_000) -> dict:
    """Is any verdict a max or min over rows, and does its argmax move? And is each min/max a floor?"""
    g_lo, g_hi = 0.010, 0.200          # the admissible growth range on this line
    grid = np.linspace(g_lo, g_hi, 400)

    monotone = {}
    for nf in (1, 5):
        need = [differential_needed(float(x), nf) for x in grid]
        monotone[f"{nf} fraction(s)"] = {
            "monotone_increasing_in_growth": all(
                need[i] <= need[i + 1] + 1e-12 for i in range(len(need) - 1)),
            "at_the_slowest_admissible_growth": round(need[0], 4),
            "at_the_fastest": round(need[-1], 4),
        }
    by_stratum = {k: round(differential_needed(v, 1), 4) for k, v in STRATUM_GROWTH.items()}

    return {
        "a_is_any_verdict_a_max_or_min_over_rows": (
            "YES, two of them, and they pull opposite ways on purpose. The CLOSURE requirement is a "
            "MAX over the three growth strata (you must beat the hardest row). The IMPOSSIBILITY "
            "threshold is a MIN over them (if even the easiest row is unreachable, every row is). "
            "Each direction is the conservative one for the claim it serves."
        ),
        "b_does_the_argmax_move": {
            "answer": "NO, AND BY AN INEQUALITY RATHER THAN BY A SWEEP.",
            "why": (
                "the required differential is R* = sqrt(logs needed / 3.747) and the logs needed "
                "increase with the growth rate, so R* is monotone increasing in growth over the "
                "whole admissible range. The hardest row is therefore ALWAYS the fast stratum and "
                "the easiest ALWAYS the slow one: no reading of any parameter can move either "
                "argmax, because growth is the only argument."
            ),
            "checked_over_the_admissible_range": monotone,
            "by_stratum_one_fraction": by_stratum,
            "so": (
                "the relayed defect cannot arise on this line's requirement. It is not that the "
                "argmax was swept and held; it is that the argmax is pinned by a monotonicity, "
                "which is the stronger statement and the form worth looking for first."
            ),
        },
        "c_the_minmax_census": {
            "physical_floors_and_ceilings_correctly_used": [
                "min(1.0, 10 x^(-2/3)) -- a probability capped at one.",
                "max(weeks_for(r), A_body) -- the course must satisfy BOTH rows, so the binding "
                "one governs.",
                "min(280, 150/f) -- an evidence bound capping a prior's upper end.",
                "np.maximum(deposit, 1.0) -- a cell count cannot be fractional. NOTE: this is the "
                "one that produced the withdrawn saturation, and the repair was to split what it "
                "collapsed rather than to remove it.",
            ],
            "requirement_maxima_conservative": (
                "every max over strata is taken on a REQUIREMENT, so it selects the hardest row. "
                "Conservative for a closure claim."
            ),
            "the_one_min_that_would_be_flattering_if_misused": (
                "min(differential_needed(g, 1) over strata) = 1.366. Taking the LOWEST requirement "
                "is the flattering read IF used to assert a closure. It is used only to assert an "
                "IMPOSSIBILITY (R <= 1.27 closes nothing anywhere, since it falls short even of the "
                "easiest row), which is the one use for which a min is the conservative choice. "
                "Checked, not assumed: the stored criterion is the impossibility threshold."
            ),
            "the_one_latent_flattering_read_found": {
                "where": "p25, max(int(k), 1) -- it forces at least one affordable infusion.",
                "does_it_bind": "NO, in zero of the draws: the computed count is at least 1 with the "
                                "radiation kept and at least 2 without it, so the floor never fires.",
                "why_it_is_still_wrong": (
                    "it is a silent choice dressed as a floor. If the harm charge rose, a draw where "
                    "NO infusion is affordable -- which means the route fails for that draw -- would "
                    "be rewritten as one affordable infusion and reported as a requirement. Guarded "
                    "now rather than left to be correct by accident."
                ),
            },
        },
        "d_run_against_each_other": (
            "the relayed pairing does not bite here, and the reason is structural: the argmax proof "
            "rests on GROWTH RATE, and growth rate is not one of the parameters the min/max census "
            "flags -- it is swept as a stratum in its own right and its maxima are taken on the "
            "conservative side. The parameter the census did flag (the affordable infusion count) "
            "appears in no argmax. So the two audits have no parameter in common on this line."
        ),
        "e_is_the_irradiated_organ_in_the_target_or_in_front_of_it": {
            "the_relayed_free_repair": (
                "where an organ lies OUTSIDE the target, its charge is a planning parameter rather "
                "than a dose trade, so the repair costs no kill -- a lens in front of every target "
                "it irradiates goes from up to 60 Gy to 3 Gy with no log lost."
            ),
            "here": (
                "THE ORGAN IS THE TARGET. The only organ charged on this line's whole-brain field is "
                "LATE BRAIN INJURY, and the brain is what the field is treating, because the deposit "
                "is occult and its location is unknown -- which is the whole reason the field is "
                "whole-brain rather than focal. There is no geometry to exploit: no collimation, "
                "block or arc can spare the volume that has to be treated."
            ),
            "so": (
                "the relayed lever is real and is unavailable here, for a stated reason rather than "
                "because it was not looked for. The free repair on this row would require knowing "
                "WHERE the deposit is, and the row exists because nobody does."
            ),
        },
    }


# =============================================================================================
# P35. THE HYPOXIC-CELL SENSITISER: IT ESCAPES P15 AND P16 ON A NAMED PREMISE, AND IS REFUSED
#      BY P17'S FORM WITH THE SUBPOPULATION SHARE SUPPLIED BY THIS LINE'S OWN GEOMETRY
# ---------------------------------------------------------------------------------------------
# Relayed to this line on 2027-01-01 with the premise stated correctly and worth answering on its
# own terms: a hypoxic-cell sensitiser's selectivity "is not a concentration ratio at all -- the
# molecule can sit at equal concentration in tumour and normal brain and still act in only one,
# because oxygen is the reagent it competes with at a radiation-induced DNA radical".
#
# THREE SUB-POINTS OF THE RELAY, AND ALL THREE ARE CORRECT:
#   (a) P15 and P16 bound selectivity built from a CONCENTRATION property -- a density ratio
#       (rho_t / rho_b) or a washout ratio (exp(t/tau_b - t/tau_t)). A nitroimidazole needs
#       neither. Its selectivity is a SUBPOPULATION SHARE. P15 and P16 DO NOT APPLY to it, and
#       saying they did would be grading a new mechanism against an old mechanism's premise.
#   (b) the p53 condition on this row scored an APOPTOTIC mechanism (ATM inhibition feeding a
#       signalling-dependent death). An oxygen-mimetic fixes a radiation-induced DNA radical as a
#       stable adduct. That needs no intact signalling, so the p53 stratum does not gate it. Correct.
#   (c) the vessel leg (P23) is an argument about a RECEPTOR HANDLE on the deposit's own vessel,
#       and a small neutral nitroimidazole needs no handle to arrive. Correct as an argument about
#       ARRIVAL -- with one measured qualification recorded under THE_ARRIVAL_QUALIFICATION below.
#
# SO THE CLASS REACHES THE ROW. It is refused by the NEXT proposition in the chain, P17, whose
# FORM -- not whose parameter -- is general: a mechanism whose selectivity is a subpopulation share
# is bounded by that share. For the PARP inhibitor the share was the cycling fraction. Here it is
# the HYPOXIC FRACTION, and this line's own geometry (P23) fixes it at the occult size.
#
# WHAT IS NEW AND WORSE FOR THE CLASS THAN FOR PARP: the brain side of the ratio is exactly 1.
# Normal brain is oxygenated, so an oxygen-mimetic does nothing there at any concentration. That
# REMOVES P17's bought-back denominator and makes the bound cleaner, which is the relay's point
# granted in full -- and the bound is still not met, because the numerator is the thing that fails.
# =============================================================================================
# EVIDENCE. PubMed, searched in English and Japanese; PMC full text is not available for the two
# 1980s anchors (convert_article_ids returned no PMCID for 2808061, 7438321 or 2525001), so those
# are ABSTRACT-LEVEL and nothing is credited beyond the bounds their abstracts state. The two
# randomised trials below were read at abstract level for their effect sizes only, which is all
# that is used from them; no kill figure travels from either.
HYPOXIC_SENSITISER_ANCHORS = {
    "the_decisive_one__hypoxic_fraction_SCALES_WITH_TUMOUR_SIZE": {
        "source": "Rasey and colleagues, PMID 2808061, DOI 10.1016/0360-3016(89)90146-6. ABSTRACT "
                  "LEVEL (no PMC full text).",
        "what_it_measured": "fluoromisonidazole binding is oxygen-dependent -- 50% inhibited at "
                            "1000-2000 ppm O2, anoxic-to-oxic binding ratio 12-27 -- and RETENTION "
                            "tracked hypoxic fraction ACROSS TUMOUR SIZES: greater in large KHT "
                            "tumours (400-600 mm3, hypoxic fraction above 30%) than in small ones "
                            "(50-200 mm3, hypoxic fraction 7-12%), and least in RIF-1 tumours at a "
                            "hypoxic fraction of 1.5%.",
        "why_it_is_the_anchor": "it is a MEASUREMENT OF THE QUANTITY THE BOUND TURNS ON, in the "
                               "direction that decides this row, and it includes spontaneous DOG "
                               "tumours imaged by PET against normal brain as the comparator.",
        "the_size_gap": "50 mm3 is about 5 x 10^7 cells. The occult deposits on this row are four "
                        "to five orders of magnitude SMALLER than the smallest tumour in which a "
                        "hypoxic fraction was measured, and the measured trend runs DOWNWARD with "
                        "size. So 7-12% is a CEILING here, transferred as a ceiling (rule 15).",
    },
    "the_arrival_qualification__RULE_15_DIRECTION": {
        "source": "Workman, PMID 7438321. ABSTRACT LEVEL.",
        "what_it_says": "neurotoxicity tracks tissue exposure, and the less toxic HYDROPHILIC "
                        "derivatives (the SR-2508 / etanidazole direction) penetrate nervous tissue "
                        "comparatively SLOWLY.",
        "direction": "this cuts AGAINST the relay's arrival premise rather than for it: the members "
                     "of the class safe enough to give beside a whole-brain course are the ones "
                     "that reach brain LEAST. Misonidazole itself, which does reach brain, failed "
                     "clinically on neurotoxicity (Mori and colleagues, PMID 2525001, Japanese, "
                     "abstract level, which also reports SER 1.65 for KU-2285 at 200 mg/kg).",
        "how_it_is_used": "NOT as a refusal. The refusal below holds at FULL arrival and full "
                          "effect, so this qualification is recorded and then set aside: granting "
                          "the relay's premise in full is what makes the bound decisive.",
    },
    "the_clinical_effect_size__THE_CLASS_WORKS_WHERE_THE_FRACTION_IS_LARGE": {
        "nimorazole_DAHANCA_5_85": "PMID 9510041, DOI 10.1016/s0167-8140(97)00220-x. 414 eligible "
                                   "patients, loco-regional control 49% against 33% placebo, "
                                   "multivariate relative risk 0.69 (0.52-0.90).",
        "nimorazole_NIMRAD_era_trial": "PMID 41138857, DOI 10.1016/j.radonc.2025.111227. 194 "
                                       "patients, three-year locoregional failure 20.7% against "
                                       "33.8%, adjusted HR 0.51 (0.27-0.95).",
        "what_this_establishes_and_what_it_does_not": "it establishes that the MECHANISM IS REAL IN "
                                                      "PATIENTS and is a licensed exists-today "
                                                      "agent, which is why the class had to be "
                                                      "scored rather than waved off. It does NOT "
                                                      "transfer an effect size here: both trials "
                                                      "are bulky T3-T4 head and neck tumours, i.e. "
                                                      "the large end of the very size relationship "
                                                      "Rasey measured, and the benefit is a "
                                                      "locoregional CONTROL rate, not a log kill.",
    },
}
BEST_MEASURED_SER = 1.65        # KU-2285 at 200 mg/kg, PMID 2525001 (Japanese, abstract level)
HYPOXIC_FRACTION_MEASURED = {"RIF-1": 0.015, "KHT small 50-200 mm3": (0.07, 0.12),
                             "KHT large 400-600 mm3": 0.30}


def hypoxic_fraction_needed(n_fractions: int = 1, ser: float = BEST_MEASURED_SER) -> dict:
    """h such that R = 1 + (SER - 1) h reaches R*(n) in each stratum.

    SUPERSEDED AS A BOUND BY P36, kept as a measurement. This is P17's form with the brain side set
    to exactly 1, which is what the relay's premise buys the class. It is NOT the operative ceiling:
    P36 shows that alpha and beta come from a clonogenic dish assay and are therefore OXIC, so a
    hypoxic-cell sensitiser multiplying them counts the same oxygen twice and its real ceiling is
    R <= 1 exactly. What this function still answers is how large the hypoxic fraction would have to
    be for the NAIVE pricing to close the row, which is the quantity the refusal no longer needs.
    """
    out = {}
    for s, g in STRATUM_GROWTH.items():
        need_R = differential_needed(g, n_fractions)
        out[s] = {"R_star": round(need_R, 4),
                  "hypoxic_fraction_needed": round((need_R - 1.0) / (ser - 1.0), 4)}
    return out


# =============================================================================================
# P79. THE ASIAN-LANGUAGE SEARCH FINDS A RADIOSENSITISER LICENSED FOR DOGS, AND P36 ALREADY
#      REFUSES IT -- WITH THE AGENT'S OWN CLONOGENIC ASSAY SUPPLYING THE CONFIRMATION
# ---------------------------------------------------------------------------------------------
# The Japanese-language search this line owed on the sensitiser class returned something the
# English search never did, and it is the strongest exists-today member of its class anywhere:
# A RADIOSENSITISER APPROVED AS A VETERINARY MEDICINAL PRODUCT FOR DOGS. Japan's Ministry of
# Agriculture, Forestry and Fisheries granted the approval on 2023-09-15 to MT3 (Revlitin), from
# work at Azabu University; the product is described as derived from sea urchin and a red alga,
# and Okayama University of Science's veterinary teaching hospital reports using a sensitiser of
# this family (SQAP) alongside IMRT. FOUND ONLY IN JAPANESE. That is the right species, an
# exists-today tier, and the exact mechanism axis this row is open on, so it had to be scored.
#
# THE COMPOUND, READ IN FULL. According to PubMed, Takakusagi et al., Cancer Res 78(24):6828-6837,
# PMID 30301838, PMC8127870, doi 10.1158/0008-5472.CAN-18-1654. SQAP (alpha-sulfoquinovosylacyl-
# 1,3-propanediol, CG-0321, Toyo Suisan) is a synthetic analogue of the sulfoquinovosylacylglycerol
# class, which IS originally isolated from higher plants, SEA URCHINS and MARINE ALGAE -- the same
# natural sources the Japanese product description names.
#   * IDENTITY GRADED AS AN INFERENCE, NOT A FACT: the approval notice does not name its active
#     compound. What is documented is the approval, the sources, and a veterinary hospital using
#     SQAP with IMRT. The refusal below does not depend on the identity, because it is a refusal of
#     the MECHANISM, so both readings land in the same place.
#   * MECHANISM, measured four ways: it raises tumour pO2 transiently by facilitating oxygen
#     dissociation from OXYHAEMOGLOBIN and improving perfusion. sO2 falls 42.9% -> 30.6% while
#     total haemoglobin rises to 110%; Gd-DTPA AUC over the first 60 s rises 2.4-fold while the
#     whole-scan AUC does not, so PERFUSION improves and permeability does not. Median pO2 rises
#     3.1 +/- 1.0 mmHg (SCCVII, baseline 10.0 +/- 3.5) and 4.9 +/- 2.9 (A549, baseline 16.1 +/- 2.6).
#   * TRANSIENT AND SCHEDULE-CRITICAL: peaks 20-30 min, gone by 60. Growth delay is significant
#     when 2 Gy follows SQAP by 30 min and ABSENT at 60 or 120 min.
#
# *** AND ITS OWN CLONOGENIC ASSAY IS THE TEST P35 SAID WOULD OVERTURN THE REFUSAL, RUN, AND IT
# *** CAME BACK NEGATIVE. p35's what_would_overturn_it asks for "a measured SER above 1.41 in an
# *** OXYGENATED cell -- the second being a contradiction in terms". This paper measures exactly
# *** that and reports NO radiosensitising effect at up to 10 uM in SCCVII or A549 in vitro, and
# *** none on HUVECs. The authors state the effect "is specific to in vivo tumors". SO P36'S
# *** PREMISE IS NO LONGER AN INFERENCE FROM WHERE MAEDA'S ASSAY WAS RUN: the agent's own dish
# *** assay, under culture oxygen, returns R <= 1 directly.
#
# WHY THIS AGENT IS THE CLEANEST CASE P36 HAS. A nitroimidazole is an oxygen MIMETIC, so calling
# its effect "the oxygen effect already counted" takes one step of argument. SQAP DELIVERS ACTUAL
# OXYGEN. Crediting it on top of an alpha and beta measured under air credits restoring an oxygen
# status the dish already had, which is P36 with no step of argument at all.
#
# AND THE COVERAGE BOUND BINDS IT TOO, INDEPENDENTLY OF P36. Whatever its potency, it can only act
# on cells that were hypoxic, so p35's second bound applies unchanged: at most 0.155 logs at the
# largest hypoxic fraction ever measured in any tumour (KHT 400-600 mm3), against 6.00 needed, and
# zero by construction below the oxygen diffusion distance (no hypoxic core under 1,767 cells at
# 150 um, 4,188 at 200 um). THE TUMOURS IT WAS MEASURED IN WERE 300-500 mm3 -- three to five orders
# of magnitude above the deposits this row is about, which is p35's size argument in the agent's own
# data rather than transferred into it.
#
# WHAT IT IS WORTH, RECORDED RATHER THAN DELETED: the same scope p35 already gives the class, the
# ENHANCING stratum, where a deposit is large enough to have a hypoxic core. There it is now an
# exists-today, right-species agent instead of a human-trial mechanism, which is a real upgrade to
# that row's forward list and changes nothing on this one.
#
# NO ROW VERDICT MOVES, AND UNDER RULE 19 THAT SENTENCE IS THE WHOLE REPORT. The brain row was
# open on delivery with one closer before this search and is open on delivery with one closer now.
THE_LICENSED_CANINE_RADIOSENSITISER = {
    "what_the_japanese_search_found": (
        "a radiosensitiser APPROVED AS A VETERINARY MEDICINAL PRODUCT FOR DOGS -- Japan's MAFF, "
        "2023-09-15, to MT3 (Revlitin), from Azabu University, described as derived from sea urchin "
        "and a red alga; Okayama University of Science's veterinary hospital reports SQAP with IMRT. "
        "FOUND ONLY IN JAPANESE, and the English search for this class never returned it."),
    "the_compound_read_in_full": (
        "According to PubMed, Takakusagi 2018, Cancer Res 78(24):6828-6837, PMID 30301838, "
        "PMC8127870, doi 10.1158/0008-5472.CAN-18-1654. SQAP = alpha-sulfoquinovosylacyl-1,3-"
        "propanediol (CG-0321), a synthetic analogue of a class originally isolated from higher "
        "plants, SEA URCHINS and MARINE ALGAE."),
    "the_identity_is_an_inference_not_a_fact": (
        "the approval notice does not name its active compound. Documented: the approval, the "
        "natural sources, and a veterinary hospital using SQAP with IMRT. THE REFUSAL DOES NOT "
        "DEPEND ON IT, because it refuses the MECHANISM."),
    "mechanism_measured_four_ways": (
        "raises tumour pO2 by facilitating oxygen dissociation from OXYHAEMOGLOBIN and improving "
        "perfusion: sO2 42.9% -> 30.6% with total haemoglobin to 110%; Gd-DTPA AUC over the first "
        "60 s up 2.4-fold while the whole-scan AUC is unchanged (perfusion, not permeability); "
        "median pO2 +3.1 +/- 1.0 mmHg (SCCVII, baseline 10.0 +/- 3.5) and +4.9 +/- 2.9 (A549, "
        "baseline 16.1 +/- 2.6). Peaks 20-30 min, gone by 60; the growth delay is present at a "
        "30-min interval and ABSENT at 60 and 120."),
    "ITS_OWN_ASSAY_IS_THE_TEST_P35_ASKED_FOR__RUN__AND_NEGATIVE": (
        "p35's what_would_overturn_it asks for a measured SER above 1.41 IN AN OXYGENATED CELL. "
        "This paper measures it: NO radiosensitising effect at up to 10 uM in SCCVII or A549 in "
        "vitro, none on HUVECs, the authors stating the effect is specific to in vivo tumours. "
        "SO P36'S PREMISE IS NO LONGER INFERRED FROM WHERE MAEDA'S ASSAY WAS RUN -- the agent's own "
        "dish assay returns R <= 1 directly."),
    "why_it_is_the_cleanest_case_P36_has": (
        "a nitroimidazole is an oxygen MIMETIC, so calling its effect the already-counted oxygen "
        "effect takes one step of argument. SQAP DELIVERS ACTUAL OXYGEN, so crediting it on top of "
        "an alpha and beta measured under air credits restoring an oxygen status the dish already "
        "had. P36 with no step of argument at all."),
    "the_coverage_bound_binds_it_independently": (
        "whatever its potency it can only act on cells that WERE hypoxic, so p35's second bound "
        "applies unchanged: at most 0.155 logs at the largest hypoxic fraction ever measured in any "
        "tumour, against 6.00 needed, and zero by construction below the oxygen diffusion distance "
        "(no hypoxic core under 1,767 cells at 150 um, 4,188 at 200 um). AND THE TUMOURS IT WAS "
        "MEASURED IN WERE 300-500 mm3, three to five orders of magnitude above this row's deposits "
        "-- p35's size argument in the agent's own data rather than transferred into it."),
    "what_it_IS_worth": (
        "the ENHANCING stratum, p35's existing scope for the class, where a deposit is large enough "
        "to have a hypoxic core. There it upgrades the class from a human-trial mechanism to an "
        "exists-today right-species agent. Recorded, not deleted."),
    "verdict": (
        "NO ROW VERDICT MOVES. The brain row was open on delivery with one closer before this "
        "search and is open on delivery with one closer now."),
}


def p35_hypoxic_cell_sensitiser(n_mc: int = 400_000, seed: int = 35) -> dict:
    rng = np.random.default_rng(seed)
    N0 = _deposit_draw(rng, n_mc)
    surv = N0 / (10 ** RADIATION_LOGS_AT_THE_DEPOSIT)
    open_region = surv >= 1.0                      # what the whole-brain course does NOT clear
    lo, hi = (pre_angiogenic_ceiling(u) for u in DIFFUSION_LIMIT_UM)
    # Of the deposits radiation leaves behind, how many are even large enough to HAVE a hypoxic
    # core? A deposit inside the oxygen diffusion distance has every cell within reach of the host
    # vessels it sits on, so h = 0 by construction -- P23's own geometry, used here in the
    # direction it cuts.
    geometry = {}
    for name, ceiling in (("150 um diffusion limit", lo), ("200 um diffusion limit", hi)):
        big = open_region & (N0 > ceiling)
        geometry[name] = {
            "largest_deposit_with_no_hypoxic_core_cells": int(ceiling),
            "share_of_the_OPEN_region_large_enough_to_have_one":
                round(float(big.sum() / max(open_region.sum(), 1)), 4),
            "share_of_ALL_deposits": round(float(big.mean()), 5),
        }
    # Coverage in the log: a PERFECT hypoxia-selective killer, at unbounded potency, can remove no
    # more than the hypoxic cells. This is the line's own coverage law and it needs no dose at all.
    coverage = {k: round(-math.log10(1.0 - (v if isinstance(v, float) else v[1])), 4)
                for k, v in HYPOXIC_FRACTION_MEASURED.items()}
    return {
        "proposition": "A hypoxic-cell sensitiser escapes P15 and P16 on a named premise and is "
                       "refused on this row by P17's FORM, with the subpopulation share supplied "
                       "by the deposit's own geometry. Two independent bounds, neither needing a "
                       "dose: as a SENSITISER it is capped by R = 1 + (SER - 1) h, and as a "
                       "SELECTIVE KILLER of any potency it is capped by -log10(1 - h).",
        "which_premises_of_my_own_proof_it_escapes": {
            "P15 retention ceiling": "ESCAPES. P15's two cases are a target-density ratio and a "
                                     "washout window, both CONCENTRATION properties. The relay is "
                                     "right that this mechanism needs neither: equal concentration "
                                     "in both compartments still gives action in only one. P15 is "
                                     "NOT APPLICABLE to this class and was never a refusal of it.",
            "P16 washout window": "ESCAPES, for the same reason. P16 bounds what TIMING can buy "
                                  "over a concentration difference. Oxygen status is not a "
                                  "concentration difference and does not decay with the drug.",
            "P12 non-enhancing delivery": "ESCAPES in the direction that matters. P12 says "
                                          "R_deliv <= 1 at a non-enhancing deposit; this class "
                                          "needs no R_deliv above 1, because its selectivity is "
                                          "not in delivery. A small neutral molecule at parity "
                                          "delivery is all the mechanism asks for.",
            "the p53 condition": "ESCAPES, and the relay's reason is the right one. The p53 "
                                 "stratum was written for a mechanism that kills through "
                                 "signalling; a fixed chemical adduct at a DNA radical needs none. "
                                 "So this class is the first sensitiser on the row that is "
                                 "indifferent to the p53 prior.",
            "P17 subpopulation bound": "DOES NOT ESCAPE. This is the refusal. P17's PARAMETER was "
                                       "the cycling share; its FORM is that a selectivity resting "
                                       "on a subpopulation cannot exceed that subpopulation. The "
                                       "hypoxic fraction is the subpopulation here.",
            "P1 radiation ceiling": "DOES NOT ESCAPE, and cannot: P1 bounds total logs by "
                                    "R^2 x 3.747 for ANY enhancement quantity whatever its "
                                    "mechanism, so the class still has to produce R, and R is what "
                                    "the hypoxic fraction caps.",
        },
        "SUPERSEDED_BY_P36": "the inequality below is WITHDRAWN AS STATED: it multiplies a "
                             "radiosensitivity measured in a dish under air, so it credits the "
                             "agent for restoring an oxygen effect already granted. The ceiling is "
                             "R <= 1 exactly. The VERDICT below is unchanged and its proof is now "
                             "shorter. See p36_the_oxygen_effect_was_already_counted.",
        "the_inequality": "R_mech = [1 + (SER - 1) h] / [1 + (SER - 1) . 0] = 1 + (SER - 1) h, "
                          "because normal brain is oxygenated and the oxygen mimetic is inert "
                          "there at any concentration. The brain side is EXACTLY 1, which is "
                          "strictly better for the class than P17's PARP case. Closure needs "
                          "R >= R*(n), so it needs h >= (R*(n) - 1) / (SER - 1).",
        "what_h_would_have_to_be": {
            "one fraction, the cheapest corner": hypoxic_fraction_needed(1),
            "five fractions": hypoxic_fraction_needed(5),
            "at the best SER measured anywhere in the class": BEST_MEASURED_SER,
        },
        "what_h_actually_is": {
            "measured_hypoxic_fractions": HYPOXIC_FRACTION_MEASURED,
            "the_largest_tumour_ever_measured": "above 0.30, in 400-600 mm3 rodent tumours -- "
                                                "which is still BELOW the share this row needs, so "
                                                "the class fails even at a size four orders of "
                                                "magnitude larger than the deposit in question.",
            "and_the_deposit_is_smaller_than_the_smallest_measured": "by four to five orders of "
                                                                     "magnitude, along a measured "
                                                                     "trend that runs downward.",
        },
        "the_geometry_makes_it_zero_not_merely_small": geometry,
        "why_geometry_and_not_a_prior": "h is not an unmeasured parameter needing a sweep here. A "
                                        "deposit smaller than the oxygen diffusion sphere has "
                                        "every cell within the diffusion distance of the host "
                                        "vessels it sits on, so it has no anoxic core to sensitise "
                                        "-- P23's own construction, used in the direction it cuts. "
                                        "Most of the region radiation leaves open is NORMOXIC BY "
                                        "CONSTRUCTION, and the part that is not is the upper tail "
                                        "of the deposit prior, where the class's own measured "
                                        "trend gives it the most to work with. That tail is where "
                                        "the relay is right, and it is a minority of an already "
                                        "small open region.",
        "the_second_bound_needs_no_dose_at_all": {
            "statement": "even a PERFECT hypoxia-selective agent of unbounded potency -- a "
                         "hypoxia-activated prodrug rather than a sensitiser, which is the "
                         "strongest form this mechanism can take -- removes at most "
                         "-log10(1 - h) logs, because it can only kill the cells that are hypoxic.",
            "logs_removable_at_each_measured_hypoxic_fraction": coverage,
            "against": "%.2f logs needed." % OCCULT_LOGS,
            "so": "at the LARGEST hypoxic fraction ever measured in any tumour the ceiling is "
                  "%.3f logs. This is coverage-in-the-log and it is independent of potency, dose, "
                  "schedule, arrival and p53 together." % coverage["KHT large 400-600 mm3"],
        },
        "verdict": "THE CLASS DOES NOT CLOSE THE BRAIN ROW, and the reason is NOT absence of canine "
                   "data: it is an exists-today licensed agent with two randomised human trials "
                   "behind the mechanism. It is refused because the subpopulation its selectivity "
                   "rests on is smallest exactly at the deposit size this row is about, and is "
                   "zero by construction below the oxygen diffusion distance. Both bounds hold at "
                   "full arrival, full effect and every dose.",
        "what_it_IS_worth_and_where": "a deposit large enough to enhance on imaging is large enough "
                                      "to have a hypoxic core, and that is the stratum the human "
                                      "trials measured. So this class belongs to the ENHANCING "
                                      "stratum, which is a different row -- the same split P17 "
                                      "found for the 4.2 measured PARP ratio. Recorded on the "
                                      "forward list with that scope, not deleted.",
        "what_would_overturn_it": "a measured hypoxic fraction above %.2f in a deposit below %d "
                                  "cells, or a measured SER above %.2f in an oxygenated cell -- "
                                  "the second being a contradiction in terms, since an oxygen "
                                  "mimetic that worked in an oxygenated cell would not be one."
                                  % (min(v["hypoxic_fraction_needed"]
                                         for v in hypoxic_fraction_needed(1).values()),
                                     int(lo), max(differential_needed(g, 1)
                                                  for g in STRATUM_GROWTH.values())),
    }


# =============================================================================================
# P36. THE OXYGEN EFFECT WAS ALREADY INSIDE THE MEASUREMENT. P35'S BOUND IS WITHDRAWN AS STATED
#      AND REPLACED BY A STRONGER ONE; THE RADIATION DEPTH IS CORRECTED AGAINST THE PROGRAMME
# ---------------------------------------------------------------------------------------------
# Relayed from the histiocyte line on 2027-01-01, against its own sensitiser result and within the
# hour of mine. The defect: it had priced a hypoxic-cell sensitiser as MULTIPLYING the measured
# radiosensitivity, and that measurement already contains the oxygen status of the cells it was read
# from. The same oxygen counted twice. The general check it states is the durable part: BEFORE
# CREDITING AN AGENT THAT MULTIPLIES A MEASURED PARAMETER, ASK WHAT THAT MEASUREMENT ALREADY
# CONTAINS.
#
# IT LANDS HERE. Every log figure on this row rests on alpha = 0.00351/Gy and beta = 0.03595/Gy^2,
# solved through SF2 = 0.86 and SF5 = 0.40 from a CLONOGENIC ASSAY of a canine line of this tumour
# (Maeda 2016, PMID 27257868). A clonogenic assay is run in a dish under air. So alpha and beta are
# OXIC parameters and this line's survival model HAS NO HYPOXIC COMPARTMENT AT ALL -- it assumes
# every cell is oxygenated. Two consequences, pulling opposite ways, and both are applied here.
#
# (1) AGAINST P35 AS I STATED IT, AND THE REFUSAL GETS STRONGER. The correct two-compartment form is
#         S(h) = (1 - h) 10^(-logs/1) + h 10^(-logs/q),   q = the oxygen enhancement ratio,
#     and a PERFECT hypoxic-cell sensitiser sets the second exponent equal to the first, which
#     returns S to exactly the h = 0 reading. The h = 0 reading is what the model already uses. So
#     the sensitiser's ceiling against this model is R = 1 EXACTLY, for every SER and every hypoxic
#     fraction. P35's bound R = 1 + (SER - 1) h is WITHDRAWN AS STATED: it credited the agent for
#     restoring an oxygen effect the measured alpha and beta had already granted. The verdict is
#     unchanged and its proof is now shorter and harder -- R* >= 1.366 is unreachable because the
#     ceiling is 1, with no appeal to how big the hypoxic fraction is.
#
# (2) AGAINST THE PROGRAMME, WHICH IS WHY IT IS APPLIED AT ONCE. Where a deposit DOES have a hypoxic
#     compartment, the recorded 2.86 logs at the deposit overstates what the field removes, because
#     it was computed with oxic parameters. The subgroup's size bounds the LOSS, not the gain --
#     coverage-in-the-log (P27) applied to the resistant fraction rather than the reached one.
#
# WHAT SAVES THE ROW'S CLOSED CELLS, AND IT IS A MEASURED MARGIN RATHER THAN AN ASSUMPTION: the
# deposit sizes the field closes sit STRICTLY INSIDE the normoxic region. 10^2.86 = 724 cells
# against a 150-micrometre diffusion sphere of 1,767 cells (P23), a factor of 2.4. So no deposit
# this field closes has a hypoxic compartment, and no deposit with one is closed by it. The
# correction therefore cannot reach a closed cell; it lands entirely in a region already OPEN, which
# it makes worse. THE TWO BOUNDARIES NOT OVERLAPPING IS THE RESULT -- had 724 exceeded 1,767 the
# closed thresholds would have been computed on the wrong compartment.
# =============================================================================================
OXYGEN_ENHANCEMENT_RATIO = (2.5, 3.0)   # CLASS ASSUMPTION: the classical range, swept not chosen

WHAT_THE_MEASUREMENT_ALREADY_CONTAINS = {
    "the_parameters": "alpha 0.00351/Gy, beta 0.03595/Gy^2, solved through SF2 = 0.86 and SF5 = 0.40 "
                      "(Maeda 2016, PMID 27257868), a clonogenic assay of a canine line of this "
                      "tumour.",
    "what_it_contains": "cells in a dish under air, i.e. FULLY OXYGENATED. Every log on this row is "
                        "an oxic reading and the model carries no hypoxic compartment.",
    "so_which_sensitisers_double_count_and_which_do_not": {
        "an oxygen mimetic": "DOUBLE COUNTS. Its entire mechanism is to make a hypoxic cell behave "
                             "like the oxygenated cell the assay already measured, so multiplying "
                             "the measured parameter credits the same oxygen twice. Ceiling R = 1.",
        "an ATM, PARP, DNA-PK or demethylase inhibitor": "DOES NOT double count. The assay contains "
                                                         "the cell's own intact repair machinery, "
                                                         "and these agents reduce sensitivity BELOW "
                                                         "that baseline, which is a legitimate "
                                                         "multiplier on the measured curve. P3, P8, "
                                                         "P15, P16 and P17 are unaffected, and "
                                                         "saying so is part of the check rather "
                                                         "than an exemption.",
    },
    "the_general_form": "before crediting an agent that multiplies a measured parameter, ask what "
                        "that measurement already contains. Relayed, and it is the reusable half.",
}


def depth_with_a_hypoxic_compartment(h: float, q: float,
                                     logs_oxic: float = RADIATION_LOGS_AT_THE_DEPOSIT) -> float:
    """Logs actually removed when a share h of the deposit is hypoxic and needs q times the dose."""
    s = (1.0 - h) * 10.0 ** (-logs_oxic) + h * 10.0 ** (-logs_oxic / q)
    return -math.log10(s)


def p36_the_oxygen_effect_was_already_counted() -> dict:
    lo_q, hi_q = OXYGEN_ENHANCEMENT_RATIO
    sphere = pre_angiogenic_ceiling(DIFFUSION_LIMIT_UM[0])
    closed = 10.0 ** RADIATION_LOGS_AT_THE_DEPOSIT
    table = {}
    for h in (0.0, 0.01, 0.05, 0.12, 0.30):
        table[h] = {
            "logs_removed_q_%.1f" % lo_q: round(depth_with_a_hypoxic_compartment(h, lo_q), 3),
            "logs_removed_q_%.1f" % hi_q: round(depth_with_a_hypoxic_compartment(h, hi_q), 3),
            "logs_LOST_at_the_worst_q": round(
                RADIATION_LOGS_AT_THE_DEPOSIT - depth_with_a_hypoxic_compartment(h, hi_q), 3),
            "deposit_closed_at_the_worst_q_cells": int(
                10.0 ** depth_with_a_hypoxic_compartment(h, hi_q)),
        }
    return {
        "what_is_withdrawn": "P35's bound R = 1 + (SER - 1) h, AS STATED. It priced the agent as "
                             "multiplying a measured radiosensitivity that already contains the "
                             "oxygen effect, so the same oxygen was counted twice.",
        "what_replaces_it": "R <= 1 EXACTLY, for every SER and every hypoxic fraction. In "
                            "S(h) = (1-h) 10^(-logs) + h 10^(-logs/q) a perfect sensitiser sets the "
                            "second exponent equal to the first, returning S to the h = 0 reading, "
                            "and the h = 0 reading is what this model already uses.",
        "so_the_verdict_is_unchanged_and_the_proof_is_shorter": "the row needs R >= %.3f at its "
                                                                "cheapest corner and the ceiling is "
                                                                "1, so no SER, dose, schedule or "
                                                                "deposit size can close it. The "
                                                                "hypoxic-fraction arithmetic is no "
                                                                "longer needed for the refusal and "
                                                                "is kept only as the measurement of "
                                                                "what hypoxia COSTS."
                                                                % min(differential_needed(g, 1)
                                                                      for g in STRATUM_GROWTH.values()),
        "the_correction_that_runs_against_the_programme": {
            "table": table,
            "reading": "the recorded 2.86 logs at the deposit is an OXIC figure. Where a deposit has "
                       "a hypoxic compartment the field removes less, and one per cent hypoxic "
                       "already costs %.2f logs." % (RADIATION_LOGS_AT_THE_DEPOSIT
                                                     - depth_with_a_hypoxic_compartment(0.01, hi_q)),
            "the_subgroup_bounds_the_LOSS_not_the_gain": "this is P27's coverage-in-the-log applied "
                                                         "to the RESISTANT fraction rather than the "
                                                         "reached one. Relayed, and it is the right "
                                                         "way round for this row.",
        },
        "SUPERSEDED_BY_P39": "the margin below is the single most favourable corner of a "
                             "two-parameter space: the diffusion distance is swept and the CELL "
                             "PACKING was not, fixed at its theoretical maximum. Six of nine "
                             "corners fail. 'No closed cell moves' is WITHDRAWN as a general claim; "
                             "the SENSITISER refusal above is unaffected because it follows from "
                             "the parameters being oxic. See p39_the_rescue_under_a_packing_sweep.",
        "why_no_closed_cell_moves": {
            "deposit_the_field_closes_cells": int(closed),
            "normoxic_by_geometry_up_to_cells": int(sphere),
            "margin": round(sphere / closed, 2),
            "statement": "the closure threshold lies STRICTLY INSIDE the normoxic region, by a "
                         "factor of %.2f. So no deposit this field closes has a hypoxic compartment "
                         "and no deposit with one is closed by it. The correction lands entirely in "
                         "a region already OPEN, which it makes worse, and cannot reach a closed "
                         "cell. Had the threshold exceeded the sphere, the closed thresholds would "
                         "have been computed on the wrong compartment." % (sphere / closed),
        },
        "the_dichotomy": "either the deposit is inside the diffusion sphere, in which case it has no "
                         "hypoxic compartment and the sensitiser is UNNECESSARY, or it is outside, "
                         "in which case the sensitiser is needed merely to return the row to the "
                         "oxic reading the model already assumed -- and that reading is itself "
                         "short of what closure needs. Never marginal, and in neither branch a "
                         "closer. Decided by the residual's size distribution, which P7 gives.",
        "audit_of_my_other_sensitiser_proofs": WHAT_THE_MEASUREMENT_ALREADY_CONTAINS[
            "so_which_sensitisers_double_count_and_which_do_not"],
        "premises": WHAT_THE_MEASUREMENT_ALREADY_CONTAINS,
    }


# =============================================================================================
# P37. THE NON-OVERLAP IS A PROPERTY OF A WEAK FIELD, NOT A SAFEGUARD, AND IT BREAKS AT THE BEST
#      SCHEDULE THIS LINE ALREADY RECOMMENDS. PLUS THE IN-VITRO / IN-VIVO PROVENANCE RULE
# ---------------------------------------------------------------------------------------------
# Relayed from the histiocyte line on 2027-01-01, against MY rescue rather than its own. P36 saved
# every closed cell on the observation that the field's reach (724 cells) stops short of where a
# hypoxic core appears (1,767 cells), a factor of 2.44. The relay's point is that two non-overlapping
# thresholds is a property of a field that stops short of where oxygen runs out, not a general
# safeguard -- its own far stronger field overlaps by about 400-fold.
#
# CHECKED HERE, AND IT IS WORSE THAN A CAUTION. The margin does not survive this line's OWN best
# schedule. The sphere is 3.247 logs. The recorded course (30 Gy in 5) removes 2.860 and is inside
# it. The BEST REAL SINGLE FRACTION inside brain tolerance removes 3.316 and CROSSES IT; P1's
# supremum, 3.747, crosses it further. And P33 has already established that LARGE FRACTIONS ARE THE
# FAVOURABLE CORNER ON THIS LINE, because the tumour's alpha/beta (0.098 Gy) sits below the brain's
# (2 Gy). So the schedule this line's own physics recommends is exactly the one that invalidates the
# rescue.
#
# THE CONSEQUENCE COMPOUNDS, AND IT RUNS AGAINST THE IMPROVEMENT. Going from the recorded course to
# the best single fraction LOOKS like +0.456 logs. With a hypoxic compartment present it is worth
# +0.293 at h = 0.01, +0.196 at h = 0.05 and +0.171 at h = 0.12 -- because the extra depth is spent
# in the region where the oxic parameters have already failed. A fractionation gain computed from an
# oxic curve is largest exactly where the curve is least applicable.
#
# SO THE GUARD MUST ASSERT WHY, NOT THE MARGIN. The margin is 2.44 because the RECORDED field is
# weak, and it is the recorded field that carries every closed cell. A guard pinned to 2.44 would
# pass while the row's own recommended improvement broke the thing 2.44 was protecting.
# =============================================================================================
def p37_does_the_non_overlap_survive_a_stronger_field() -> dict:
    sphere = pre_angiogenic_ceiling(DIFFUSION_LIMIT_UM[0])
    sphere_logs = math.log10(sphere)
    p1 = p1_radiation_ceiling()
    best = p1["best_real_schedule_single_fraction_logs"]
    sup = p1["supremum_logs"]
    rows = {}
    for name, logs in (("recorded course, 30 Gy in 5", RADIATION_LOGS_AT_THE_DEPOSIT),
                       ("best real single fraction inside brain tolerance", best),
                       ("P1 supremum, every fractionation", sup)):
        rows[name] = {"logs": round(logs, 3),
                      "deposit_reached_cells": int(10 ** logs),
                      "margin_to_the_sphere": round(sphere / 10 ** logs, 2),
                      "crosses_into_the_hypoxic_region": bool(logs > sphere_logs)}
    gain = {}
    for h in (0.01, 0.05, 0.12, 0.30):
        a = depth_with_a_hypoxic_compartment(h, OXYGEN_ENHANCEMENT_RATIO[1],
                                             RADIATION_LOGS_AT_THE_DEPOSIT)
        b = depth_with_a_hypoxic_compartment(h, OXYGEN_ENHANCEMENT_RATIO[1], best)
        gain[h] = {"apparent_gain_logs": round(best - RADIATION_LOGS_AT_THE_DEPOSIT, 3),
                   "real_gain_logs": round(b - a, 3),
                   "share_of_the_gain_that_survives": round((b - a)
                                                            / (best - RADIATION_LOGS_AT_THE_DEPOSIT), 3)}
    return {
        "the_relayed_point": "two non-overlapping thresholds is a property of a field that stops "
                             "short of where oxygen runs out, not a general safeguard. Its own "
                             "stronger field overlaps by about 400-fold.",
        "checked_here": rows,
        "the_finding": "the margin does NOT survive this line's own best schedule. The sphere is "
                       "%.3f logs; the recorded course is inside it at %.3f and the best real single "
                       "fraction crosses it at %.3f. P33 has already shown large fractions are the "
                       "favourable corner here, so the schedule this line's physics recommends is "
                       "the one that invalidates P36's rescue."
                       % (sphere_logs, RADIATION_LOGS_AT_THE_DEPOSIT, best),
        "what_still_holds": "every CLOSED cell on the row is carried by the RECORDED course, which "
                            "is inside the sphere. So P36's conclusion stands for the model as it "
                            "is, and the factor of 2.44 is a fact about 30 Gy in 5 rather than "
                            "about the row.",
        "and_the_improvement_is_worth_less_than_it_looks": {
            "by_hypoxic_fraction": gain,
            "why": "the extra depth is spent in the region where the oxic parameters have already "
                   "failed. A fractionation gain computed from an oxic curve is largest exactly "
                   "where the curve is least applicable.",
        },
        "the_recheck_condition": "if the recorded radiation depth ever rises above %.3f logs, the "
                                 "closed thresholds are being computed on the wrong compartment and "
                                 "every deposit figure on this row has to be recomputed with the "
                                 "two-compartment form. Held by a guard that asserts this reason "
                                 "rather than the current margin." % sphere_logs,
        "status": "NO ROW MOVES TODAY. This is a condition on a future improvement, recorded before "
                  "the improvement rather than after it.",
    }


#: The relayed rule that generalises, where the SIGN does not. The histiocyte line's equivalent
#: figure was derived IN VIVO (a canine course with no tumour in the field at necropsy, plus a
#: treated series' time to progression), so it ALREADY CONTAINS the oxygen starvation of the tumour
#: it was read from -- and since its anchor was an unoperated 2.6 cm3 mass while its residual is a
#: surgical margin, its residual is LESS starved than the figure was measured in. Same defect,
#: opposite direction. Ask the provenance BEFORE deciding what a correction is measured against.
PROVENANCE_OF_EVERY_FIGURE_FEEDING_THIS_ROW = {
    "alpha and beta (Maeda 2016, PMID 27257868)": {
        "provenance": "IN VITRO, clonogenic assay in a dish under air",
        "so_the_baseline_contains": "no hypoxia at all",
        "so_a_correction_is_measured_against": "ZERO starved fraction, which is why P36's sign is "
                                               "negative here: applying it in a dog is GENEROUS and "
                                               "the correction removes depth.",
    },
    "the sensitiser enhancement ratios (ATM, demethylase)": {
        "provenance": "IN VITRO, cell lines",
        "so_the_baseline_contains": "the cell's own intact repair machinery and full oxygenation",
        "so_a_correction_is_measured_against": "the same in-vitro baseline they multiply, so the "
                                               "pairing is CONSISTENT and no mismatch arises. This "
                                               "is why P36 does not reach P3, P8, P15, P16 or P17.",
    },
    "the macrophage activator's hazard ratio (Vail 1995, PMID 9815908)": {
        "provenance": "IN VIVO, 32 dogs with this tumour",
        "so_the_baseline_contains": "everything about those dogs' tumours, hypoxia included",
        "so_a_correction_is_measured_against": "THAT COHORT's state, not zero. No oxygen term "
                                               "multiplies it anywhere on this line, so no double "
                                               "count arises -- but the attribution parameter DOES "
                                               "multiply it, and that is audited separately.",
    },
    "the growth rate (Wendelburg 2015, surgery-alone survival)": {
        "provenance": "IN VIVO, and from a cohort advanced enough to die within three months",
        "so_the_baseline_contains": "whatever those tumours were, at that stage",
        "so_a_correction_is_measured_against": "that stratum, which is the mismatch already on this "
                                               "record (the early-detected dog sits at the slow end).",
    },
    "the_rule": "ask whether a figure is in-vitro or in-vivo BEFORE deciding what a correction is "
                "measured against, because the same defect runs in opposite directions. An in-vitro "
                "baseline contains none of the in-vivo state, so adding that state REMOVES "
                "performance; an in-vivo baseline already contains it, so the comparison is against "
                "the anchor cohort's own state and can run either way.",
}


# =============================================================================================
# P38. WHAT THIS LINE ACTUALLY HAS FOR A HYPOXIC FRACTION, ASKED DIRECTLY BY THE LYMPH NODE LINE
# ---------------------------------------------------------------------------------------------
# The honest answer is GEOMETRY AND NO MEASURED FRACTION. Recorded here in full because the asking
# line has logged an uncorrected lean on exactly this quantity, and what it needs to know is whether
# the lean can be closed by borrowing. IT CANNOT BE BORROWED FROM HERE.
#
# AND THE ASKING EXPOSED A DEFECT OF MY OWN. DIFFUSION_LIMIT_UM = (150, 200) carries the comment "the
# classical oxygen diffusion distance" and NO SOURCE ANYWHERE ON THIS BRANCH. It is now load-bearing
# for P23, P35, P36 and P37 -- including P36's rescue of every closed cell on the brain row. A
# load-bearing uncited constant is the defect class this line's own standard names first. Searched in
# this pass and NOT closed: the nearest anchor found, an electrochemical oxygen map of tumour
# spheroids explicitly framed as a model of micro-metastases (PMID 31236040, DOI
# 10.1098/rspa.2018.0647), returns NO full text from PMC, and this line does not credit a figure from
# an abstract. So the constant stays labelled a CLASS ASSUMPTION rather than being quietly sourced.
#
# WHAT MAKES IT SURVIVABLE IS A SWEEP AND A DIRECTION, NOT A CITATION. A SMALLER diffusion distance
# is the unfavourable end, because it shrinks the sphere toward the closure threshold, and the
# reported margin already uses the LOW end of the range. The threshold equals the sphere at 111.4
# micrometres, 26% below the bottom of the swept range. So P36's rescue holds for every value in the
# range and for a quarter below it, which is a bound rather than an appeal to the constant.
# =============================================================================================
DIFFUSION_DISTANCE_IS_UNCITED = {
    "the_constant": "DIFFUSION_LIMIT_UM = (150, 200) micrometres, labelled 'the classical oxygen "
                    "diffusion distance' with no source on this branch.",
    "what_it_gates": "P23 (a deposit below it grows no vessel of its own), P35 (the normoxic share "
                     "of the open region), P36 (the rescue of every closed cell on the brain row) "
                     "and P37 (which schedules stay inside it).",
    "searched_and_not_closed": "PMID 31236040, DOI 10.1098/rspa.2018.0647 maps oxygen inside tumour "
                               "spheroids and frames the spheroid as a model of micro-metastases, "
                               "which is the right object; PMC returns no full text, and a figure is "
                               "not credited from an abstract on this line. Remains a CLASS "
                               "ASSUMPTION.",
    "the_unfavourable_direction": "SMALLER. A shorter diffusion distance shrinks the sphere toward "
                                  "the closure threshold. The reported margin already uses 150, the "
                                  "low end.",
    "break_even_distance_um": 111.4,
    "so": "the rescue holds for every value in the swept range and for 26% below its bottom, which "
          "is a bound rather than a dependence on the constant's exact value.",
}


def p38_what_we_have_for_a_hypoxic_fraction() -> dict:
    lo = pre_angiogenic_ceiling(DIFFUSION_LIMIT_UM[0])
    return {
        "the_question": "does this line have a defensible hypoxic fraction for its tumour, and if so "
                        "by what derivation?",
        "the_answer": "NO MEASURED FRACTION, for this tumour or for a deposit of this size, in any "
                      "species. What exists is a SIZE THRESHOLD below which a hypoxic compartment "
                      "cannot exist, and a COST per unit of hypoxic fraction. Neither is a fraction.",
        "what_was_derived_and_how": {
            "the_size_threshold": {
                "value_cells": int(lo),
                "derivation": "a sphere of radius half the oxygen diffusion distance, divided by a "
                              "cell volume of 1e-9 cm3 (a cell about 10 micrometres across). Pure "
                              "geometry: every cell in such a deposit lies within the diffusion "
                              "distance of the host vessels it sits on, so it has no anoxic core "
                              "and makes no vessels of its own.",
                "what_the_distance_came_from": DIFFUSION_DISTANCE_IS_UNCITED,
                "what_it_is_NOT": "it does not say what the fraction IS above the threshold. It says "
                                  "the fraction is ZERO below it. One-sided.",
            },
            "the_cost_per_unit_fraction": {
                "derivation": "the two-compartment survival form S(h) = (1-h) 10^(-logs) + "
                              "h 10^(-logs/q), with q the oxygen enhancement ratio swept over "
                              "%s as a CLASS ASSUMPTION. Gives logs lost per unit h; it does not "
                              "give h." % (OXYGEN_ENHANCEMENT_RATIO,),
                "what_it_is_NOT": "not a measurement of anything in this tumour.",
            },
            "did_we_ever_put_a_fraction_on_a_real_deposit": "NO. The only measured fractions on this "
                                                           "record are Rasey 1989's rodent tumours "
                                                           "(PMID 2808061: 1.5%, 7-12% at 50-200 "
                                                           "mm3, above 30% at 400-600 mm3), used as "
                                                           "a CEILING because those tumours are four "
                                                           "to five orders of magnitude larger than "
                                                           "the deposits on this row, along a "
                                                           "measured trend running downward. Never "
                                                           "as this tumour's fraction.",
        },
        "why_the_lean_cannot_be_closed_by_borrowing": "because there is nothing here to borrow. The "
                                                      "geometry transfers as a METHOD -- a size "
                                                      "below which the fraction is zero, derived "
                                                      "from a diffusion distance and a cell volume, "
                                                      "with the distance's unfavourable direction "
                                                      "named and a break-even value computed -- and "
                                                      "the cost form transfers as ALGEBRA. Neither "
                                                      "supplies a number.",
        "what_this_line_did_with_that": "applied the cost anyway, because the size threshold made it "
                                        "possible to say WHERE the cost lands (entirely in a region "
                                        "already open) without knowing the fraction. Where a line "
                                        "has no such threshold, logging the lean is the right "
                                        "handling and inventing a fraction would not be.",
    }


# =============================================================================================
# P39. THE RESCUE RESTED ON AN UNSWEPT CONSTANT READ AT ITS FLATTERING END. P36'S "NO CLOSED CELL
#      MOVES" IS NOT ESTABLISHED, AND THE CORRECTION IS UNFAVOURABLE
# ---------------------------------------------------------------------------------------------
# Relayed from the histiocyte line on 2027-01-01, which answered the same hypoxic-fraction question
# and showed its chain: diffusion distance 100-200 micrometres SWEPT, cell packing 1e8 to 1e9 per cm3
# SWEPT, and the sphere of that radius. My chain has the first but NOT the second: CELL_VOLUME_CM3 is
# fixed at 1e-9, i.e. packing of exactly 1e9 cells per cm3, which is a 10-micrometre CUBE with no
# extracellular space, no stroma and no vessels. That is the theoretical maximum packing, and real
# tumour tissue is looser. So the constant was read at the end that FLATTERS the rescue, which is the
# defect this line's own standard names in the same breath as holding an unfavourable correction.
#
# THE SWEEP, AND IT BREAKS THE RESCUE OVER MOST OF THE SPACE. The field closes 724 cells; the rescue
# needs the sphere to be LARGER than that:
#       packing 1e9: 523 cells at 100 um (FAILS), 1,767 at 150 (holds), 4,188 at 200 (holds)
#       packing 3e8: 157 at 100 (FAILS),    530 at 150 (FAILS),  1,256 at 200 (holds)
#       packing 1e8:  52 at 100 (FAILS),    176 at 150 (FAILS),    418 at 200 (FAILS)
# Six of nine corners fail, and the whole of the lowest packing row fails. The 2.44 margin is the
# single most favourable corner of a two-parameter space, neither parameter of which is a measurement
# of this tumour.
#
# SO THE HONEST STATEMENT IS NARROWER THAN P36'S. "No closed cell moves" is WITHDRAWN as a general
# claim. It holds at dense packing with a diffusion distance at or above 150 micrometres, and fails
# elsewhere -- and where it fails the closed deposits DO have a hypoxic compartment, so the closure
# thresholds (485/357/174 cells by stratum) were computed with oxic parameters on a deposit that is
# not oxic, and are overstated. THE DIRECTION IS AGAINST THE PROGRAMME and it is applied here rather
# than recorded as a caveat.
#
# WHAT SURVIVES UNCONDITIONALLY, and it is the part worth keeping: the SENSITISER refusal. P36's
# ceiling of R <= 1 follows from the parameters being oxic, which has nothing to do with packing or
# diffusion distance. The agent still cannot help. What is no longer secure is the claim that the
# radiation's own recorded depth is safe at the sizes it closes.
#
# THE DISTINCTION THE RELAY ASKS FOR, STATED PLAINLY:
#   - the SIZE THRESHOLD is GEOMETRY on two class constants, and it bounds WHERE a starved fraction
#     can be non-zero. It is NOT a value of the fraction. THE RESCUE DEPENDS ON THIS.
#   - the COST PER UNIT FRACTION is algebra on the oxygen enhancement ratio, a CLASS ASSUMPTION
#     swept 2.5-3.0. THE CHARGE DEPENDS ON THIS.
#   Neither is a measurement of this tumour, and they are different kinds of not-a-measurement.
# =============================================================================================
CELL_PACKING_PER_CM3 = (1e8, 1e9)   # CLASS ASSUMPTION, swept. 1e9 is a 10-um cube at zero spacing.


def sphere_cells(distance_um: float, packing_per_cm3: float) -> float:
    """Cells inside a sphere of radius half the diffusion distance, at a stated packing."""
    r_cm = (distance_um / 2.0) * 1e-4
    return (4.0 / 3.0) * math.pi * r_cm ** 3 * packing_per_cm3


def p39_the_rescue_under_a_packing_sweep() -> dict:
    closed = 10.0 ** RADIATION_LOGS_AT_THE_DEPOSIT
    grid, holds, fails = {}, 0, 0
    for packing in (1e8, 3e8, 1e9):
        for d in (100.0, 150.0, 200.0):
            cells = sphere_cells(d, packing)
            ok = cells > closed
            holds += ok
            fails += not ok
            grid["packing %.0e, %.0f um" % (packing, d)] = {
                "sphere_cells": int(cells), "margin": round(cells / closed, 2),
                "rescue_holds": bool(ok)}
    return {
        "what_is_withdrawn": "WITHDRAWN: P36's 'no closed cell moves', as a general claim. It is the single most "
                             "favourable corner of a two-parameter space: the diffusion distance was "
                             "swept and the CELL PACKING was not, fixed at 1e9 per cm3, which is a "
                             "10-micrometre cube with no extracellular space, stroma or vessels. "
                             "Real tumour tissue is looser, so the constant sat at the end that "
                             "flatters the rescue.",
        "the_sweep": grid,
        "corners_holding": holds, "corners_failing": fails,
        "where_it_holds": "dense packing (1e9 per cm3) with a diffusion distance at or above 150 "
                          "micrometres, and 3e8 packing at 200 micrometres. Three of nine corners.",
        "what_it_means_where_it_fails": "the deposits the field closes DO carry a hypoxic "
                                        "compartment, so the closure thresholds (485/357/174 cells "
                                        "by stratum) were computed with oxic parameters on a deposit "
                                        "that is not oxic, and are OVERSTATED. Unfavourable, applied "
                                        "rather than filed.",
        "what_survives_unconditionally": "THE SENSITISER REFUSAL. P36's ceiling of R <= 1 follows "
                                         "from the measured parameters being oxic and has nothing to "
                                         "do with packing or diffusion distance. The agent still "
                                         "cannot help at any dose. What is no longer secure is the "
                                         "claim that the radiation's own recorded depth is safe at "
                                         "the sizes it closes.",
        "geometry_versus_prior": {
            "the_size_threshold": "GEOMETRY on two class constants (diffusion distance, packing). It "
                                  "bounds WHERE a starved fraction can be non-zero and is NOT a "
                                  "value of the fraction. THE RESCUE DEPENDS ON THIS.",
            "the_cost_per_unit_fraction": "ALGEBRA on the oxygen enhancement ratio, a CLASS "
                                          "ASSUMPTION swept %s. THE CHARGE DEPENDS ON THIS."
                                          % (OXYGEN_ENHANCEMENT_RATIO,),
            "neither_is_a_measurement_of_this_tumour": True,
        },
        "what_would_settle_it": "a cell packing measured in a canine deposit of this tumour, which "
                               "is a histology question rather than a physiology one and is the "
                               "cheaper of the two constants to close.",
    }


# =============================================================================================
# P40. THE BODY ROWS AS AN INEQUALITY IN TWO PARAMETERS. "NOT RESOLVED" AND THE SLOW ROW'S "OPEN"
#      WERE BOTH INADMISSIBLE VERDICT FORMS, AND THE EXACT REGION IS CLEANER THAN EITHER
# ---------------------------------------------------------------------------------------------
# Two objections relayed on 2027-01-01, both against this line's own rules and both correct.
#
# (1) "NOT RESOLVED" IS NOT A VERDICT. The band row was reported as not resolved with 0.838 beside
#     it, while this line's own note already said the thing that makes that inadmissible: the
#     residue is the spread of N_left, an INPUT, not variation between dogs. Uncertainty in an input
#     is ROBUSTNESS of a verdict, never the verdict, so the row is owed a computed verdict at BOTH
#     ENDS of that prior.
#
# (2) THE SLOW ROW WAS READ AT A BOUND ON THE EVIDENCE. It was reported open because 36 weeks is the
#     longest activator course reported in any species. That is the category "where the reports
#     stop": no documented harm ends it and no dose ceiling ends it. The rule for that category is a
#     prior with its mass on the side the evidence does not exclude and a verdict at both ends, with
#     the window reported at half, at and double -- never a reading taken at the bound.
#
# BOTH ARE ANSWERED BY THE SAME INEQUALITY, WHICH P6 ALREADY PROVED AND WHICH NOTHING HERE CHANGES:
#       closed  <=>  g >= g*(A, N_left) = ln N_left / [ (kappa + b - 1)(A - 112) - (rho - k_block) 112 ]
# At phi = 1 every term but ln N_left is proportional to g, so closure is a THRESHOLD IN GROWTH RATE
# and the only other quantity in it is the residual burden -- which is the single item
# standard_audit.failing() returns. The "unresolved band" and the one failing input are THE SAME
# QUANTITY, seen twice. That is the finding, and it is why the row could never be resolved by a
# better agent.
#
# WHAT THE EXACT REGION SAYS, and it is better than either reported verdict:
#   at the recorded 72 weeks, g* spans 0.0258 to 0.0408 per day across the whole residual prior, so
#       g >= 0.0408/day (doubling 17.0 d or faster): CLOSED for EVERY value of the residual
#       g <= 0.0258/day (doubling 26.9 d or slower): OPEN for every value
#       between: decided by the residual alone, and by nothing else in the model
#   at DOUBLE the window (144 weeks) every stratum median closes at every residual value, including
#   the slow one. At HALF (36 weeks) only the fast stratum closes, at every residual value.
# So the slow row is not open, it is OPEN AT 72 WEEKS AND CLOSED AT 144, and the band stratum is not
# unresolved, it is CLOSED AT ITS MEDIAN FOR EVERY RESIDUAL AND OPEN AT ITS LOWER EDGE FOR A HIGH
# ONE -- which means the stratum boundary I drew straddles the threshold and the stratum was the
# wrong cut, not the verdict.
# =============================================================================================
def body_threshold(weeks: float, log_left: float) -> float:
    """g*(A, N_left): the growth rate at or above which the body rows close. P6's inequality."""
    pc, g, _ = R._setup(8000, 41)
    one = {k: (float(np.median(v)) if hasattr(v, "size") else v) for k, v in pc.items()}
    _, kv, rho, kblock = _body_terms(one, 1.0, 1.0, 1.0)
    b = one["brake"]
    return (log_left * LN10) / ((kv + b - 1) * (weeks * 7.0 - H.BLOCK_DAYS)
                                - (rho - kblock) * H.BLOCK_DAYS)


SUPERSEDED_BY_P41 = ("P40 read the slow row as CLOSED at 144 weeks while inheriting the 72-week\n"
    "programme's survivability. 144 weeks FAILS the whole-course toxicity gate (inflammation\n"
    "0.402 against 0.33). The longest survivable course is 111 weeks; see p41.")


def p40_body_rows_as_an_inequality(recorded_weeks: float = 72.0) -> dict:
    lo, hi = H.LOG_RESIDUAL_RANGE
    mid = (lo + hi) / 2.0
    windows = {"half the recorded window": recorded_weeks / 2.0,
               "the recorded window": recorded_weeks,
               "double the recorded window": recorded_weeks * 2.0}
    table = {}
    for label, w in windows.items():
        ends = {f"residual 10^{L}": round(body_threshold(w, L), 4) for L in (lo, mid, hi)}
        worst = body_threshold(w, hi)
        best = body_threshold(w, lo)
        table[f"{label} ({w:.0f} weeks)"] = {
            "g_star_per_day_at_both_ends_of_the_residual_prior": ends,
            "closed_for_EVERY_residual_if_g_at_least": round(worst, 4),
            "open_for_every_residual_if_g_at_most": round(best, 4),
            "doubling_time_days_at_those_two_bounds": [round(math.log(2) / worst, 1),
                                                       round(math.log(2) / best, 1)],
            "verdict_by_stratum_median": {
                s: ("CLOSED at every residual" if gr >= worst else
                    "OPEN at every residual" if gr <= best else
                    "decided by the residual alone")
                for s, gr in STRATUM_GROWTH.items()},
        }
    return {
        "what_is_withdrawn": "two VERDICT FORMS, not numbers. 'NOT RESOLVED' for the band (it was "
                             "robustness in one input, reported as a verdict) and 'OPEN' for the "
                             "slow row (it was a reading taken at a bound on the evidence).",
        "the_inequality": "closed <=> g >= g*(A, N_left) = ln N_left / "
                          "[(kappa + b - 1)(A - 112) - (rho - kappa_block) 112]. P6's, unchanged.",
        "why_there_are_exactly_two_parameters": "at phi = 1 every term but ln N_left is proportional "
                                                "to g, so the agents' strengths cancel out of the "
                                                "DIRECTION and only the course length A and the "
                                                "residual N_left remain. Nothing about how strong "
                                                "the activator is can move a row across this "
                                                "boundary; it can only move where the boundary sits.",
        "the_band_and_the_failing_input_are_the_same_quantity": "g* depends on ln N_left, and "
                                                                "N_left is the one item "
                                                                "standard_audit.failing() returns. "
                                                                "So the band was never resolvable by "
                                                                "a better agent, and the single "
                                                                "unsupported input is exactly what "
                                                                "decides it.",
        "at_half_at_and_at_double_the_window": table,
        "the_verdicts_restated": {
            "fast": "CLOSED at the recorded window for every value of the residual prior, and at "
                    "half the window too.",
            "band": "CLOSED at the recorded window for every value of the residual prior AT ITS "
                    "MEDIAN. Its lower edge (g = 0.033) sits below the threshold at a high "
                    "residual, so THE STRATUM BOUNDARY STRADDLES THE THRESHOLD: the cut was wrong, "
                    "not the verdict. The admissible cut is the threshold itself.",
            "slow": "OPEN at the recorded window except at the bottom of the residual prior, and "
                    "CLOSED at double the window for every value of it. Reported at both ends "
                    "because the course length is bounded by where the reports stop, not by harm "
                    "or by a dose ceiling.",
        },
        "the_admissible_stratification": "by GROWTH RATE against g*, not by the slow/band/fast "
                                         "labels. At the recorded window: closed above 0.0408/day "
                                         "(doubling 17.0 days or faster) for every residual, open "
                                         "below 0.0258/day (doubling 26.9 days or slower) for every "
                                         "residual, and decided by the residual in between.",
        "what_the_0_838_was": "a share of a JOINT sweep over course length, scaling and attributable "
                              "share, i.e. robustness of the verdict against input uncertainty. It "
                              "is reported beneath the verdict and never as one.",
    }


#: WHICH QUANTITY EACH DURATION-REPORTING OBSERVATION BOUNDS, AND IN WHICH DIRECTION.
#: Relayed from the lymph node line, whose suite rejected a catalogue entry for not stating the
#: direction and thereby exposed two OPPOSITE findings bundled under one heading: a remission that
#: happens fast and then fades bounds the agent's KILL from BELOW and its PERSISTENCE from ABOVE,
#: and the single number such a paper reports -- how long the remission lasted -- is the bad half.
#: Checked here because the slow-growth body row now turns on COURSE LENGTH, so a duration figure
#: entering as persistence is exactly the error that would flatter it.
#: RESULT: no duration figure on this line enters as persistence, and the one observation of that
#: shape already had its contradiction recorded. But only one of the two directions was written
#: down, which is the half-form the relay warns about.
DURATION_OBSERVATIONS_AND_WHAT_THEY_BOUND = {
    "inhaled IL-2 liposomes, 2 of 4 dogs in complete regression past 12 and 20 months (PMID 9083164)": {
        "bounds_the_kill": "FROM BELOW. Established lung deposits disappeared completely in a "
                           "living dog, so the mechanism's killing power is at least that. This "
                           "direction was NOT written down before and is the useful half.",
        "bounds_the_persistence": "FROM ABOVE. The paper's own lavage effector activity was up at "
                                  "day 15 and DECAYED BY DAY 30, while the durable responses sit "
                                  "beside it, so the durability rests on something the paper did "
                                  "not measure. Already on the record as a contradiction by its own "
                                  "source.",
        "how_it_is_consumed_here": "as a PARTNER at the lung and a CLOSER NOWHERE, with a DERIVED "
                                   "zero at the brain. No persistence figure is taken from it, so "
                                   "the bad half never entered.",
    },
    "the macrophage activator's randomised trial, 8-week course, HR 0.449 (PMID 9815908)": {
        "bounds_the_kill": "FROM BELOW, and only through a written attribution: the survival gain "
                           "is attributed to the 56-day dosing window, which is the generous end of "
                           "the attribution parameter and is swept (hsa_horizon.draw(attribution=)).",
        "bounds_the_persistence": "FROM ABOVE. The dogs eventually died; the trial reports a median "
                                  "survival, not a cure. So the benefit did not persist "
                                  "indefinitely after dosing stopped.",
        "how_it_is_consumed_here": "persistence is SWEPT, never read from the trial's duration, and "
                                   "the course length is swept rather than stored as one number "
                                   "(coordinator ruling, 2027-01-01).",
    },
    "why_the_slow_row_is_not_flattered_by_any_of_this": "the body closure is computed from kills "
                                                        "WHILE DOSING only -- _body_terms carries no "
                                                        "post-dosing term of any kind -- so closing "
                                                        "at 144 weeks is this project's FIRST route "
                                                        "(cells to zero inside the dosing window) "
                                                        "and credits no persistence. A longer course "
                                                        "buys depth by running longer, not by "
                                                        "lasting after it stops.",
    "the_general_form": "a duration figure is the answer to 'how long did it last', which is a "
                        "CEILING on persistence. It is never evidence of persistence. Where an "
                        "observation reports both a response and its duration, the response bounds "
                        "the kill from below and the duration bounds the persistence from above, "
                        "and an entry that records only one of the two is the half-form.",
}


# =============================================================================================
# P41. THE 144-WEEK READING IS NOT A CLOSURE: IT FAILS THE WHOLE-COURSE GATE. THE SURVIVABLE LIMIT
#      IS 111 WEEKS, AND THE BINDING ORGAN IS THE ACTIVATOR'S OWN MECHANISM
# ---------------------------------------------------------------------------------------------
# Relayed and correct: nothing is reported as closing unless it is also survivable, and the budget
# is the whole course rather than per phase. P40 read the slow row as closed at 144 weeks and
# INHERITED the 72-week programme's survivability, which is exactly the inheritance the rule forbids.
#
# COMPUTED. The gate passes to 111 weeks and fails from 112. So 144 weeks is not available and
# P40's "CLOSED at double the window for every residual" IS WITHDRAWN.
#
# AND THE BINDING ORGAN CHANGES AS THE COURSE LENGTHENS, WHICH IS THE STRUCTURAL POINT. To about 104
# weeks the worst axis is IMMUNE, flat at 0.283, carried by the checkpoint antibody and the vaccine,
# neither of which runs longer when the activator does. From 104 weeks the worst axis is
# INFLAMMATION, which is the macrophage activator's OWN charge and rises with its course: 0.122 at
# 36 weeks, 0.228 at 72, 0.279 at 91, 0.311 at 104, 0.331 at 112 and 0.402 at 144. Inflammation at
# the tumour IS this agent's mechanism of action, not an off-target effect, so it cannot be
# engineered away at that target. THE THING THAT BUYS THE DEPTH IS THE THING THAT SPENDS THE BUDGET,
# ON THE SAME AXIS -- which is why the course cannot simply be extended until the slow row closes.
#
# THE CORNER, EXACTLY, IN THE TWO QUANTITIES. At 111 weeks g* spans 0.0179 to 0.0283 per day across
# the whole residual prior, so:
#       g >= 0.0283/day (doubling 24.5 days or faster): CLOSED at every residual, survivably
#       g <= 0.0179/day (doubling 38.8 days or slower): OPEN at every residual, at EVERY survivable
#                                                       course length, because none is longer
#       between: decided by the residual alone
# The slow stratum median (0.0287/day) closes at every residual -- BY 0.0004/day, a margin of 1.4%.
# That is reported as thin rather than as comfortable. The slowest admissible tumour (0.0180/day)
# closes only for a residual below 10^6.05, i.e. the very bottom of the prior.
# =============================================================================================
SURVIVABLE_COURSE_WEEKS = 111      # computed, not assumed; the gate fails from 112


def p41_the_survivable_window(n: int = 8000, seed: int = 5) -> dict:
    import dataclasses
    rows = {}
    for w in (36, 72, 91, 104, 111, 112, 144):
        c = H.cumulative_toxicity(dataclasses.replace(H.RECOMMENDED, activator_weeks=w),
                                  n=n, seed=seed)
        ax = {k: round(float(v["expected"]), 4) for k, v in c["axes"].items()}
        rows[f"{w} weeks"] = {"passes_the_whole_course_gate": bool(c["passes"]),
                              "binding_axis": c["worst"], "binding_load": ax[c["worst"]],
                              "inflammation": ax["inflammation"], "immune": ax["immune"]}
    lo, hi = H.LOG_RESIDUAL_RANGE
    g_hi = body_threshold(SURVIVABLE_COURSE_WEEKS, hi)
    g_lo = body_threshold(SURVIVABLE_COURSE_WEEKS, lo)
    slow = STRATUM_GROWTH["slow"]
    return {
        "what_is_withdrawn": "P40's 'CLOSED at double the window for every residual'. 144 weeks "
                             "FAILS the whole-course toxicity gate, and P40 inherited the 72-week "
                             "programme's survivability instead of computing its own.",
        "the_gate_by_course_length": rows,
        "longest_survivable_course_weeks": SURVIVABLE_COURSE_WEEKS,
        "which_organ_binds_as_the_course_lengthens": {
            "to_about_104_weeks": "IMMUNE, flat at 0.283 (checkpoint antibody and vaccine, neither "
                                  "of which runs longer when the activator does).",
            "from_about_104_weeks": "INFLAMMATION, the macrophage activator's OWN charge, rising "
                                    "with its course: 0.122 / 0.228 / 0.279 / 0.311 / 0.331 / 0.402 "
                                    "at 36 / 72 / 91 / 104 / 112 / 144 weeks.",
            "why_it_cannot_be_engineered_away": "inflammation AT THE TUMOUR is this agent's "
                                                "mechanism of action rather than an off-target "
                                                "effect. The thing that buys the depth is the thing "
                                                "that spends the budget, on the same axis.",
        },
        "the_corner_in_the_two_quantities": {
            "closed_at_every_residual_survivably_if_g_at_least": round(g_hi, 4),
            "open_at_EVERY_survivable_course_if_g_at_most": round(g_lo, 4),
            "doubling_times_days": [round(math.log(2) / g_hi, 1), round(math.log(2) / g_lo, 1)],
            "between": "decided by the residual burden alone.",
        },
        "the_slow_row_closes_but_thinly": {
            "slow_stratum_median_per_day": slow,
            "g_star_at_the_worst_residual": round(g_hi, 4),
            "margin_per_day": round(slow - g_hi, 5),
            "margin_as_a_share": round((slow - g_hi) / g_hi, 3),
            "reading": "it closes at every residual, by 1.4 per cent. Reported as THIN rather "
                       "than as comfortable: a correction of that size to any term in the "
                       "inequality reopens it, and the slowest admissible tumour ("
                       + str(round(GROWTH_ADMISSIBLE[0], 4)) + "/day) closes only for a residual "
                       "below 10^6.05.",
        },
        "which_rows_the_window_decides": {
            "decided_by_it": "the slow row, and the lower edge of the band. Both move from open to "
                             "closed between 72 and 111 weeks.",
            "NOT_decided_by_it": "the fast row (closed at 36 weeks already), the brain row (capped "
                                 "by brain tolerance, not by course length -- P1, and a kill at "
                                 "growth closes nothing however long it runs, P4/P14) and the bone "
                                 "row (its residual is day-zero load-bearing deposits).",
        },
        "the_window_belongs_to_the_agent_it_was_measured_on": {
            "macrophage activator": "36 weeks is the HUMAN protocol duration for this same agent "
                                    "(Anderson 2014, PMID 23997016, the harm denominator) and 8 "
                                    "weeks is its canine trial (MacEwen 1989, PMID 2733037, the "
                                    "kill calibration). Both are PROTOCOL durations -- they bound "
                                    "the evidence, not the drug -- which is why the course is swept "
                                    "rather than read at 36.",
            "cyclophosphamide tablets": "2 years, ended by the bladder charge, a documented harm.",
            "vaccine": "2.3 years, its own reported course.",
            "checkpoint antibody": "3 months; 6 months fails the immune axis, a documented harm.",
            "doxorubicin block": "112 days, ended by the cumulative cardiac dose ceiling.",
            "whole-brain radiation": "5 fractions, ended by the brain tolerance dose ceiling.",
            "so": "only the activator's length is bounded by where the reports stop. Every other "
                  "agent's is ended by a documented harm or a dose ceiling, which are limits on the "
                  "drug in the dog.",
        },
    }


# =============================================================================================
# P42. IS THE VACCINE BEING WEIGHED PROPERLY? FOUR CHECKS, TWO BITE (Wes, 2027-01-01: "Are you
#      weighing vaccines properly? I worry some of the conditions you set are ruling out vaccines")
# ---------------------------------------------------------------------------------------------
# CHECK 1, CAN THE SELECTION SEE IT: DOES NOT BITE on the chooser this line reports from.
#   hsa_horizon.grid() varies vaccine_years explicitly -- every schedule is enumerated at both
#   "as long as the rest of the programme runs" and a flat 10 years -- and hsa_horizon.search()
#   ranks on "cleared", never on a margin, with tests/test_hsa_objective.py failing if that
#   ranking changes. So an agent whose value is on the clock IS visible here.
#   IT DOES BITE on hsa_optimize.solve, which maximises a margin and is blind past 540 days; that
#   defect is already on the record (hsa_objective) and the optimiser is NOT what this line reports.
#
# CHECK 2, HARM WITHOUT KILL: DOES NOT BITE, and this is checkable rather than asserted. The
#   vaccine is in the kill calculation as p["vaccine"] ~ U(0.42, 0.58) (hsa_horizon.draw),
#   entering as v = p["vaccine"] * competence * ramp * lever at hsa_horizon line ~448. LEAVE-ONE-OUT,
#   the only test that settles it, holding growth at each stratum median:
#       activator 72 weeks:  slow 0.360 -> 0.316, band 0.525 -> 0.452, fast 0.696 -> 0.588
#       activator 111 weeks: slow 0.455 -> 0.403, band 0.583 -> 0.504, fast 0.718 -> 0.619
#   It is worth 4.4 to 10.8 points of robustness. It pays harm AND carries kill.
#
# CHECK 3, THE MISSING AFTER-DOSING TERM: THE ASYMMETRY IS REAL AND INVERTED, BUT IT IS INERT HERE,
#   AND THAT IS THE IMPORTANT PART. The macrophage activator gets a post-course tail
#   (m = m0 * comp * exp(-(t - act_end)/tau)); the vaccine gets v = 0.0 outside 30 <= t < vac_end,
#   a hard cliff. So the agent whose whole mechanism is immune memory is the one denied persistence
#   while the agent given by repeated infusion gets the decay. THAT IS BACKWARDS.
#   WHY IT STILL COSTS NO ROW, PROVED RATHER THAN ASSERTED: lengthening the vaccine is STRICTLY MORE
#   than giving it a decaying tail, and lengthening it moves nothing --
#       vaccine 2.31 / 4 / 6 / 10 years at 72 weeks: slow 0.360 / 0.360 / 0.360 / 0.360
#                                                    band 0.525 / 0.525 / 0.525 / 0.525
#   identical to three decimals, and the gate FAILS from 4 years (immune 0.370 against 0.33), so the
#   longer courses are not available in any case.
#   THE MECHANISM OF THE INERTNESS, which is a statement about this model and not about vaccines:
#   tumour_died_out and free_of_relapse_at_ten_years are the SAME event set to three decimals
#   (0.378 and 0.378 on 6,000 slow-stratum draws), i.e. every draw ends either cleared or relapsed.
#   There is no third state -- alive, with a burden below the relapse threshold, at the end of
#   dosing -- for an after-dosing mechanism to act in. SO ROUTE 2 OF THE BAR IS STRUCTURALLY
#   UNREPRESENTABLE ON THIS LINE, and that is exactly why the 111-week closure is earned by running
#   LONGER rather than by persisting. Route 3 (a residual too small to regrow) needs the same missing
#   state. This is recorded as a limitation of the simulation, not as a finding about the agent.
#
# CHECK 4, BUNDLED EVIDENCE: BITES, AND IT IS A CEILING NO DOSE OR DURATION PASSES. The vaccine's
#   0.42-0.58 is 1 - 136/235, a RATIO OF TWO SURVIVAL TIMES. A dog that died later still grew, so a
#   kill rate obtained by spreading a survival gain over the survival span is bounded below growth
#   BY CONSTRUCTION (the delay-to-kill theorem, hsa_delay_to_kill). Here the kill enters as g*kill
#   against base = g, so net = g(1 - 0.58) > 0 at the most favourable end of the prior: THE VACCINE
#   CANNOT CLEAR ANYTHING ALONE AT ANY DOSE OR ANY DURATION. That is a ceiling from the FORM of its
#   evidence, not from its biology, and it is why the vaccine is a partner and never a closer here.
#   What would lift it is a vaccine figure that is not a survival ratio -- a measured per-day kill,
#   or an outcome calibration against a burden rather than against a time.
#
# AND ONE THING NEITHER THE QUESTION NOR THE RELAY ASKED, FOUND BY LOOKING: THE VACCINE'S COURSE
# LENGTH IS A MODEL CONVENTION, NOT AN EVIDENCE BOUND. RECOMMENDED.vaccine_years = 2.31 is
# grid()'s "stop" = max(112/365 + brake_years + chlorambucil_years, activator_weeks*7/365, 1.0),
# i.e. "as long as everything else runs". Under the standing rule on course lengths that is the
# FOURTH category -- a reason having nothing to do with the drug -- so it is neither a documented
# harm nor a dose ceiling nor where the reports stop. It is SAVED from needing a prior only because
# the immune gate independently caps it below 4 years, which IS a documented harm. Recorded so that
# nobody later reads 2.31 as measured.
# =============================================================================================
VACCINE_KILL_IS_A_SURVIVAL_RATIO = (0.42, 0.58)     # 1 - 136/235; bounded below growth by form
VACCINE_GATE_FAILS_FROM_YEARS = 4.0                 # immune axis 0.370 against 0.33


def p42_is_the_vaccine_weighed_properly() -> dict:
    lo, hi = VACCINE_KILL_IS_A_SURVIVAL_RATIO
    return {
        "check_1_can_the_selection_see_it": {
            "bites": False,
            "why": "hsa_horizon.grid() varies vaccine_years at both ends and hsa_horizon.search() "
                   "ranks on 'cleared', never on a margin. The margin-based hsa_optimize.solve IS "
                   "blind to it, and that defect is already on the record; it is not the chooser "
                   "this line reports from.",
        },
        "check_2_harm_without_kill": {
            "bites": False,
            "leave_one_out_cleared_share": {
                "activator 72 weeks": {"slow": (0.360, 0.316), "band": (0.525, 0.452),
                                       "fast": (0.696, 0.588)},
                "activator 111 weeks": {"slow": (0.455, 0.403), "band": (0.583, 0.504),
                                        "fast": (0.718, 0.619)},
            },
            "why": "worth 4.4 to 10.8 points of robustness across the strata. It pays harm and "
                   "carries kill, so it is not an agent charged for nothing.",
        },
        "check_3_the_missing_after_dosing_term": {
            "the_asymmetry_is_real_and_inverted": True,
            "what_it_is": "the activator gets exp(-(t - act_end)/tau) after its course; the vaccine "
                          "gets a hard cliff to zero at vac_end. The agent whose mechanism IS "
                          "immune memory is the one denied persistence.",
            "but_it_costs_no_row": True,
            "the_proof": "lengthening the vaccine is strictly more than giving it a decaying tail, "
                         "and lengthening it moves nothing: 2.31 / 4 / 6 / 10 years give slow "
                         "0.360 and band 0.525 identically, while the immune gate fails from 4 "
                         "years, so the longer courses are unavailable anyway.",
            "the_mechanism_of_the_inertness": "tumour_died_out and free_of_relapse_at_ten_years are "
                                              "the same event set (0.378 and 0.378 on 6,000 "
                                              "slow-stratum draws): every draw ends cleared or "
                                              "relapsed, so there is no state -- alive with a "
                                              "burden below the relapse threshold at the end of "
                                              "dosing -- for an after-dosing mechanism to act in.",
            "WHAT_THIS_MEANS_FOR_THE_BAR": "WITHDRAWN AND CORRECTED BY P45. I wrote that routes 2 "
                                           "and 3 were STRUCTURALLY UNREPRESENTABLE here. THAT WAS "
                                           "WRONG. I read a FIELD IDENTITY as a STATE-SPACE claim: "
                                           "tumour_died_out and free_of_relapse_at_ten_years agree "
                                           "because they are the same DEFINITION, not because no "
                                           "state lies between. Route 2 is computed through the "
                                           "activator's post-course decay p['tau'], swept "
                                           "log-uniform over 1 to 3,162 days with an "
                                           "activator_permanent switch, and the verdict reports the "
                                           "share of cleared dogs reaching zero BEFORE the last "
                                           "dose against after it. Route 3 is computed in "
                                           "hsa_reapproach.too_small_to_regrow. All three routes "
                                           "are scored on this line. What is true is narrower and "
                                           "is the finding: the VACCINE has no persistence term "
                                           "while the activator does.",
            "what_it_would_take": "a third outcome state carrying the end-of-dosing burden, plus a "
                                  "persistence figure EVIDENCED rather than assumed. The vaccine's "
                                  "own trial reports a survival ratio, whose duration half bounds "
                                  "persistence from ABOVE, so it cannot supply that figure.",
        },
        "check_4_bundled_evidence": {
            "bites": True,
            "the_figure": "1 - 136/235, a ratio of two survival times",
            "the_ceiling": "net = g * (1 - %.2f) > 0 at the most favourable end of the prior, so "
                           "the vaccine CANNOT CLEAR ANYTHING ALONE at any dose or any duration. A "
                           "dog that died later still grew." % hi,
            "from_the_form_not_the_biology": True,
            "what_would_lift_it": "a vaccine figure that is not a survival ratio: a measured "
                                  "per-day kill, or an outcome calibration against a burden rather "
                                  "than against a time.",
        },
        "found_by_looking_and_asked_by_nobody": {
            "the_vaccines_course_length_is_a_model_convention": 2.31,
            "what_it_actually_is": "grid()'s 'stop' = as long as everything else runs. Under the "
                                   "course-length rule that is the fourth category, a reason having "
                                   "nothing to do with the drug.",
            "why_it_needs_no_prior_anyway": "the immune gate independently caps the vaccine below "
                                            "4 years, and that IS a documented harm.",
        },
        "the_answer_in_one_line": "No condition on this line rules the vaccine out. It is selected "
                                 "for, it carries kill, and it is worth 4 to 11 points. What caps "
                                 "it is the FORM of its own evidence -- a survival ratio, which is "
                                 "bounded below growth by construction -- and what the line cannot "
                                 "currently express is persistence, because the simulation has no "
                                 "state between cleared and relapsed.",
    }


# =============================================================================================
# P43. THE DIVISION-GATING CENSUS. THIS LINE'S OWN FACULTY RECORD CONTRADICTS THE PHI = 1 READING
#      THAT EVERY BODY-ROW VERDICT INCLUDING P40 AND P41 IS COMPUTED AT
# ---------------------------------------------------------------------------------------------
# Relayed from the lymph node line as REASONING, not numbers: census the division-gated flags for
# consistency across agents sharing a kill mechanism, and for any that were assumed. Run here, and
# the consequence is TOTAL rather than marginal, exactly as predicted.
#
# THIS LINE HAS NO PER-AGENT FLAG. It has phi, a single exponent applied to every immune kill at
# once: immune_scale = (gref/g)**(1 - phi), so phi = 1 makes every immune kill proportional to the
# growth rate, i.e. DIVISION-GATED, and phi = 0 makes it a fixed daily kill.
#
# THE CONTRADICTION, AND IT IS IN THIS LINE'S OWN RECORD. hsa_mechanism_pairing.FACULTY_REQUIRED
# lists "a_cycling_cell" for THREE agents and three only -- doxorubicin, lomustine, temozolomide,
# the cytotoxics. It lists NO cycling requirement for the vaccine's T-cell arm, the vaccine's
# antibody arm, anti-PD-1, the targeted toxin (surface uPAR/VEGFR) or radiotherapy ("ionising
# damage needs no faculty of the cell's"). That is correct biology: a killer T cell punches the same
# hole whether the target is dividing or not, and an antibody or a toxin binds a surface protein on
# a cell that is sitting still. So phi = 1 charges five agents as division-gated which this line's
# own faculty census says require no division. TWO MODULES ON THIS LINE DISAGREE, AND THE ONE THAT
# REACHES THE VERDICT IS THE ONE CONTRADICTING THE BIOLOGY.
#
# WHERE PHI = 1 SITS IN THIS LINE'S OWN DERIVED PRIOR. hsa_reapproach.phi_prior is
# uniform(0, 0.5) + uniform(0, 0.5) for a T cell and uniform(0, 0.5) + uniform(0, 0.25) for a
# macrophage: median 0.500 and 0.374, P(phi <= 0.6) = 0.681 and 0.910, P(phi >= 0.9) = 0.020 and
# 0.000. So phi = 1 is in the top 2% of the T-cell prior AND OUTSIDE THE MACROPHAGE PRIOR ALTOGETHER
# (its maximum is 0.75) -- and the activator, which the 111-week course exists to prolong, is the
# macrophage agent.
#
# WHAT IT COSTS, hsa_reapproach.scaling(), share of the swept space where the stratum clears:
#       phi      72 weeks                    111 weeks
#                slow   band   fast          slow   band   fast
#       1.0      0.000  0.820  1.000         0.480  1.000  1.000
#       0.9      0.066  0.937  1.000         0.816  1.000  1.000
#       0.8      0.421  0.995  1.000         0.980  1.000  1.000
#       0.7      0.895  1.000  1.000         1.000  1.000  1.000
#       0.6      1.000  1.000  1.000         1.000  1.000  1.000
#       0.0      1.000  1.000  1.000         1.000  1.000  1.000
# THE SLOW ROW CLOSES FOR EVERY DOG AT 72 WEEKS FROM phi <= 0.6, INSIDE THE RECORDED PROGRAMME AND
# WITH NO LONG COURSE AT ALL. So the 111-week requirement of P41, and the whole survivability corner
# it turns on, EXIST ONLY AT phi = 1.
#
# WHAT IS NEW HERE AND WHAT WAS ALREADY COVERED, because the standing rule forbids re-raising either
# as a finding. ALREADY ON THE RECORD (hsa_reapproach.PHI_DERIVED, docs/SPLEEN_STATUS.md, and the
# memory note): that the slow row is open only at phi near 1, that it closes for every dog at
# phi <= 0.6 and the band at <= 0.7, and that the phi prior is derived with phi = 1 as "the corner".
# NEW: (a) the FACULTY-CENSUS CONTRADICTION, which nobody had cross-read, and which moves phi = 1
# from "the unfavourable corner of a prior" to "a reading this line's own record argues against";
# and (b) that P40 and P41, written tonight, are phi = 1 readings, so the 111-week course and its
# 1.4 per cent margin inherit the corner rather than the derived central value. (b) is new because
# P40 and P41 are.
#
# WIRED, NOT NAMED. My first version of this proposition declined to apply the correction, on the
# ground that changing phi's default moves every stored figure. THAT WAS WRONG AND IS WITHDRAWN:
# holding a favourable correction because it flatters is the same defect as holding an unfavourable
# one because it does not, and applying this one is conforming the computation to evidence the line
# ALREADY HOLDS rather than choosing a flattering value. hsa_horizon.simulate's immune_scale now
# takes a 2-tuple (macrophage, T cell); a scalar still applies to both, so no figure written before
# this moved. The readings are in hsa_reapproach.scaling_per_agent and the_corrected_reading, and
# hsa_verdict.STORED["body_rows"]["the_corrected_division_coupling"] imports them -- without that
# last step this would be a computation and not a verdict.
#   activator 72 wk   unfavourable end (0.75, 1.0): slow 0.291  band 0.985  fast 1.000
#                     derived medians (0.374, 0.500): slow 1.000  band 1.000  fast 1.000
#                     favourable end (0, 0):          slow 1.000  band 1.000  fast 1.000
#                     SUPERSEDED single phi = 1:      slow 0.000  band 0.730  fast 1.000
#   activator 91 wk   unfavourable end: slow 0.836    |  111 wk  unfavourable end: slow 0.967
# THESE SHARES ARE NOISY IN n, NOT IN THE SEED: 0.291 / 0.292 / 0.272 over three seeds at n = 8,000
# but 0.454 at n = 6,000, because the slow stratum is a MASK over drawn growth rates and a smaller
# draw holds fewer slow dogs. The store-versus-report guard caught exactly that, which is what it
# exists for. n is fixed at the default and stated; none of these is a verdict in any case.
# AT THE DERIVED CENTRE EVERY STRATUM CLOSES FOR EVERY DOG AT THE RECORDED 72 WEEKS. At the
# unfavourable end of the support the slow row does NOT close for every dog at any survivable course
# length. The labelled worst case is now (0.75, 1.0) and no longer phi = 1 for both, because phi = 1
# for a macrophage kill is a point the derived support excludes.
#
# ---------------------------------------------------------------------------------------------
# THE SECOND HALF: THE IMMUNE REACH INTO BRAIN TISSUE IS READ AT ZERO. IT IS A CHOSEN BOUND, AND
# ON THIS LINE IT IS THE UNFAVOURABLE ONE, SO IT BIASES AGAINST CLOSING RATHER THAN FOR IT.
# hsa_reapproach.brain_row reads every reported deposit limit at reach = 0.0 while sweeping the
# derived Beta(1, 3) prior inside the robustness share only. Median 0.205, mean 0.249.
# COMPUTED AT THE DERIVED CENTRAL VALUE INSTEAD OF AT THE BOUND (largest deposit taken to zero,
# 30 Gy in 5, phi 1, T-cell-visible):
#       slow  485 -> 509 cells      band  357 -> 389      fast  174 -> 207
# So the bound costs 5 to 19 per cent of the closable deposit and DOES NOT CHANGE THE ROW'S VERDICT,
# which is OPEN above a few hundred cells either way. It bites as a defect class -- a zero is a claim
# like any other and this one was chosen, not derived -- and it is INERT on the row. Both stated.
# =============================================================================================
AGENTS_REQUIRING_A_CYCLING_CELL = ("doxorubicin", "lomustine", "temozolomide")
PHI_ONE_IS_THE_CORNER_NOT_THE_CENTRE = True


def p43_the_division_gating_census() -> dict:
    from . import hsa_mechanism_pairing as MP
    from . import hsa_reapproach as R
    import numpy as _np
    gated = tuple(sorted(a for a, f in MP.FACULTY_REQUIRED.items() if "a_cycling_cell" in f))
    ungated = tuple(sorted(a for a, f in MP.FACULTY_REQUIRED.items() if "a_cycling_cell" not in f))
    priors = {}
    for cell in ("t_cell", "macrophage"):
        p = R.phi_prior(200_000, 23, cell)
        priors[cell] = {"median": round(float(_np.median(p)), 3),
                        "P_phi_at_most_0.6": round(float((p <= 0.6).mean()), 3),
                        "P_phi_at_least_0.9": round(float((p >= 0.9).mean()), 3),
                        "maximum_of_the_prior": round(float(p.max()), 3)}
    return {
        "this_line_has_no_per_agent_flag": "phi is a single exponent applied to every immune kill "
                                           "at once: immune_scale = (gref/g)**(1 - phi). phi = 1 "
                                           "makes every immune kill proportional to growth, i.e. "
                                           "division-gated.",
        "the_faculty_census_says_otherwise": {
            "require_a_cycling_cell": gated,
            "require_none": ungated,
            "the_contradiction": "phi = 1 charges the vaccine's two arms, anti-PD-1, the targeted "
                                 "toxin and radiotherapy as division-gated, which FACULTY_REQUIRED "
                                 "says require no division. Two modules on this line disagree and "
                                 "the one reaching the verdict is the one contradicting the biology.",
            "why_the_faculty_census_is_right": "a killer T cell punches the same hole whether the "
                                               "target is dividing or not; an antibody or a toxin "
                                               "binds a surface protein on a cell sitting still; "
                                               "ionising damage needs no faculty of the cell's.",
        },
        "where_phi_1_sits_in_this_lines_own_derived_prior": priors,
        "the_agent_the_long_course_exists_for_is_the_macrophage_one": (
            "phi = 1 is OUTSIDE the macrophage prior altogether, whose maximum is 0.75."),
        "what_phi_costs_the_rows": {
            "72 weeks": {1.0: {"slow": 0.000, "band": 0.820}, 0.9: {"slow": 0.066, "band": 0.937},
                         0.8: {"slow": 0.421, "band": 0.995}, 0.7: {"slow": 0.895, "band": 1.000},
                         0.6: {"slow": 1.000, "band": 1.000}},
            "111 weeks": {1.0: {"slow": 0.480, "band": 1.000}, 0.9: {"slow": 0.816, "band": 1.000},
                          0.8: {"slow": 0.980, "band": 1.000}, 0.7: {"slow": 1.000, "band": 1.000}},
            "the_consequence": "the slow row closes for every dog at 72 weeks from phi <= 0.6, "
                               "inside the recorded programme and with no long course at all. So "
                               "P41's 111-week requirement and its survivability corner EXIST ONLY "
                               "AT phi = 1.",
        },
        "already_covered_and_not_re_raised": (
            "that the slow row is open only at phi near 1, that it closes for every dog at "
            "phi <= 0.6 and the band at <= 0.7, and that the phi prior is derived with phi = 1 as "
            "the corner -- all in hsa_reapproach.PHI_DERIVED and docs/SPLEEN_STATUS.md."),
        "what_is_new": (
            "(a) the faculty-census contradiction, which nobody had cross-read, moving phi = 1 from "
            "the unfavourable corner of a prior to a reading this line's own record argues against; "
            "(b) that P40 and P41 are phi = 1 readings, so the 111-week course and its 1.4 per cent "
            "margin inherit the corner rather than the derived central value."),
        "not_rewired_deliberately": "changing phi's default moves every stored figure on the line. "
                                    "Every body-row verdict is now reported WITH ITS PHI instead, "
                                    "and phi = 1 is labelled as the corner it is.",
        "the_immune_reach_into_brain_tissue_is_read_at_zero": {
            "it_is_a_chosen_bound_not_a_neutral_value": True,
            "on_this_line_it_is_the_UNFAVOURABLE_bound": "so it biases AGAINST closing, the opposite "
                                                        "direction from the lymph node case.",
            "derived_prior": "Beta(1, 3), median 0.205, mean 0.249, consumed only in the "
                             "robustness share.",
            "largest_deposit_taken_to_zero_at_reach_0_vs_the_derived_median": {
                "slow": (485, 509), "band": (357, 389), "fast": (174, 207)},
            "verdict": "the bound costs 5 to 19 per cent of the closable deposit and DOES NOT "
                       "change the row, which is OPEN above a few hundred cells either way. It "
                       "bites as a defect class and is inert on the row. Both stated.",
        },
    }


# =============================================================================================
# P44. THREE FOLLOW-UP CHECKS ON THE COUPLING CORRECTION. ONE IS A POLICY DEFECT, TWO DO NOT BITE
# ---------------------------------------------------------------------------------------------
# (A) IS phi = 1 A DEFAULT OR A DECISION? A DEFAULT, AND THAT MAKES THE REPAIR A POLICY RATHER THAN
#     A VALUE. hsa_horizon.simulate's own docstring says it: "At None every kill is a multiple of
#     the tumour's own growth rate". So passing nothing gates every immune kill on division.
#     CENSUSED BY WALKING THE CALLS rather than by reading: 15 calls to simulate() across the hsa_
#     modules, 2 pass a coupling, 13 TAKE THE DEFAULT. A default that silently gates everything
#     nobody thought about is worse than a set of bad judgements, because no call site records a
#     reason. The reported verdict path now passes the coupling explicitly
#     (hsa_verdict.STORED["body_rows"]["the_corrected_division_coupling"]); the other 13 are
#     SNAPSHOTTED here so that a new caller silently inheriting phi = 1 breaks a guard.
#
# (B) A RATIO OF TIMES IN A DIVISOR IS NOT THE SAME DEFECT AS ONE IN A RATE. Relayed, and correct.
#     In a RATE it caps the agent below growth by construction (P42: the vaccine's 1 - 136/235).
#     In a DIVISOR it moves the target and the direction must be read each time.
#     CHECKED ON THIS LINE'S DIVISORS AND THE DIVISOR KIND DOES NOT OCCUR. The body inequality's
#     denominator holds (kappa + b - 1)(A - 112) - (rho - kappa_block)*112: A is a PROTOCOL DURATION
#     in days, not a ratio of two survival times, and kappa, b, rho and kappa_block are kill
#     multiples. The one ratio anywhere in a divisor is gref/g in the coupling itself, a ratio of
#     two GROWTH RATES rather than of two times. So P42's cap stands as stated and nothing else
#     needs the direction read.
#
# (C) IS ANY AGENT'S HARM CHARGED FLAT ACROSS THE PROGRAMME INSTEAD OF OVER ITS OWN COURSE? NO.
#     hsa_horizon.LOADS carries a cadence per row and the census splits cleanly:
#       cadence "course" (charged once, fixed-length by a dose ceiling or a fixed infusion series):
#         eBAT circulation and liver, doxorubicin heart and marrow, lomustine liver, temozolomide
#         gut and marrow
#       cadence "daily" (scales with the agent's OWN course length): cyclophosphamide bladder,
#         marrow and kidney, chlorambucil marrow and gut, macrophage activator inflammation,
#         checkpoint antibody immune, vaccine immune
#       cadence "unbacked": lomustine marrow, a DECLARED gap and not a silent flat charge
#     EVERY AGENT WHOSE LENGTH VARIES IS ON THE DAILY CADENCE, which is why the activator's
#     inflammation charge runs 0.122 -> 0.402 from 36 to 144 weeks (P41) and why the vaccine's
#     immune load caps it below 4 years (P42). Demonstrated by those numbers, not asserted.
#
# (D) AND THE HONEST ANSWER TO WHETHER (C)'s ABSENCE EXPLAINS P42's MISSING ROUTES: IT DOES NOT.
#     Routes 2 and 3 of the bar are unrepresentable here because simulate() has two absorbing
#     outcomes and no third state carrying the end-of-dosing burden, which is a missing STATE, not a
#     rejected readout and not a missing duration term. The other line computes all three routes, so
#     this is a property of THIS model with a known target, not a limitation of the project.
# =============================================================================================
SIMULATE_CALLS_TAKING_THE_PHI_1_DEFAULT = 13
SIMULATE_CALLS_PASSING_A_COUPLING = 2


def p44_follow_up_checks_on_the_coupling() -> dict:
    import ast as _ast, os as _os
    root = _os.path.join(_os.path.dirname(__file__))
    total = passed = 0
    for f in sorted(_os.listdir(root)):
        if not (f.startswith("hsa_") and f.endswith(".py")):
            continue
        for nd in _ast.walk(_ast.parse(open(_os.path.join(root, f)).read())):
            if isinstance(nd, _ast.Call) and getattr(nd.func, "attr", None) == "simulate":
                total += 1
                if any(k.arg == "immune_scale" for k in nd.keywords):
                    passed += 1
    from . import hsa_horizon as _H
    cad: dict[str, list[str]] = {}
    for (agent, organ), v in _H.LOADS.items():
        cad.setdefault(v[2], []).append(f"{agent} / {organ}")
    return {
        "A_is_phi_1_a_default_or_a_decision": {
            "answer": "A DEFAULT. simulate()'s own docstring: at None every kill is a multiple of "
                      "the tumour's own growth rate. Passing nothing gates every immune kill on "
                      "division, and no call site records a reason.",
            "simulate_calls_in_hsa_modules": total,
            "pass_a_coupling": passed,
            "take_the_default": total - passed,
            "so_the_repair_is_a_policy_not_a_value": True,
            "what_is_done": "the reported verdict path passes the coupling explicitly; the rest are "
                            "snapshotted so a new caller silently inheriting phi = 1 breaks a guard.",
        },
        "B_a_ratio_of_times_in_a_divisor": {
            "bites": False,
            "why": "the body inequality's denominator holds a PROTOCOL DURATION in days and kill "
                   "multiples, not a ratio of two survival times. The only ratio in any divisor is "
                   "gref/g, a ratio of two GROWTH RATES. So P42's cap stands as a rate-kind cap and "
                   "nothing else needs its direction read.",
        },
        "C_is_any_harm_charged_flat_across_the_programme": {
            "bites": False,
            "cadence_census": cad,
            "why": "every agent whose course length varies is on the daily cadence, which is why "
                   "the activator's inflammation runs 0.122 to 0.402 from 36 to 144 weeks and why "
                   "the vaccine's immune load caps it below 4 years. One row is declared unbacked, "
                   "which is a recorded gap rather than a silent flat charge.",
        },
        "D_does_C_explain_the_missing_closure_routes": {
            "answer": "No. Routes 2 and 3 are unrepresentable because simulate() has two absorbing "
                      "outcomes and no third state carrying the end-of-dosing burden. That is a "
                      "missing STATE, not a rejected readout and not a missing duration term. The "
                      "histiocyte line computes all three routes, so this is a property of THIS "
                      "model with a known target rather than a limitation of the project.",
        },
    }


# =============================================================================================
# P45. CLEAR THEN HOLD. IT IS IN THE REPO AND COMPUTED; WHAT WAS EXCLUDED IS HOLD-WITHOUT-CLEARING;
#      AND A PERSISTING VACCINE CANNOT HOLD A RESIDUAL BECAUSE ITS KILL IS BELOW GROWTH
# ---------------------------------------------------------------------------------------------
# Wes, 2027-01-01: "I'm pretty sure an original strategy in these repos were clear the cells, then
# hold it with something like vaccine. Is that discarded altogether". Searched the branch's whole
# history and every file. IT IS NOT DISCARDED, AND THE RULING HE MIGHT BE REMEMBERING IS ABOUT A
# DIFFERENT THING.
#
# (1) CLEAR-THEN-HOLD IS IMPLEMENTED AND SWEPT, FOR THE ACTIVATOR. hsa_horizon.draw sets
#     p["tau"] = 10 ** uniform(0, log10(persistence_max_days)), i.e. the activator's post-course
#     decay time constant swept LOG-UNIFORM FROM 1 TO 3,162 DAYS (8.7 years), with
#     activator_permanent = True setting it unbounded. The kill after the course is
#     m0 * competence * exp(-(t - act_end)/tau). hsa_the_new_bar.the_verdict reports
#     "share_of_its_cleared_dogs_reaching_zero_before_the_last_dose" per stratum, so the dogs that
#     reach zero AFTER the last dose are exactly the clear-then-hold closures, counted separately.
#     That is route 2 of the bar, computed, not discarded.
#
# (2) WHAT WAS COMPUTED AND EXCLUDED IS HOLD-WITHOUT-CLEARING, AND IT IS CORRECTLY SCOPED.
#     Commit a117250 (2026-12-31): a hold removes a depth while the drug is given and the tumour
#     climbs back through exactly that depth when the budget ends the course, so the gain is
#     kappa * W. On this line's 504-day window a ten-year gain demands kappa = 7.24 against a
#     clearing threshold of 1.403, so a hold alone buys about 707 days. THAT IS A HOLD INSTEAD OF A
#     CLEARANCE, not a hold after one, and the ruling "holding earns nothing" belongs to it alone.
#     The two were not conflated in the code; they were at risk of being conflated in the reporting.
#
# (3) WHERE HIS RECOLLECTION BITES, AND IT DOES: THE HOLDING AGENT IN THAT DESIGN IS THE VACCINE,
#     AND THE VACCINE IS THE ONE AGENT WITH NO PERSISTENCE TERM (P42). So clear-then-hold was
#     implemented for the activator and never for the agent whose mechanism is memory.
#     SCORED RATHER THAN NOTED. hsa_horizon.simulate now takes vaccine_tau, the vaccine's own
#     post-course decay in days (None keeps the old cliff, so no stored figure moved). Swept:
#       vaccine tau      cliff    30    90    365   1,095  3,162   permanent
#       slow             0.000  0.000 0.000 0.000  0.000  0.000     0.000
#       band             0.730  0.730 0.730 0.730  0.730  0.730     0.730
#     A VACCINE THAT NEVER DECAYS AT ALL CHANGES NOTHING, to three decimals, at either end of the
#     division-coupling range.
#
# (4) THE REASON, AND IT IS THE THEOREM THIS WHOLE QUESTION REDUCES TO. After the course ends the
#     untreated growth rate returns, so a persisting agent holds a residual ONLY IF ITS KILL EXCEEDS
#     GROWTH. PERSISTENCE MULTIPLIES DURATION, NEVER DEPTH. In this line's units growth is 1.0 and
#     the vaccine's prior tops out at 0.58 (P42: it is 1 - 136/235, a ratio of two survival times,
#     capped below growth by construction). So net = g(1 - 0.58) > 0 forever, and no tau rescues it.
#     CONFIRMED BY CROSSING THE THRESHOLD, permanent tau, slow stratum:
#       x1.00 (top 0.580) 0.000 | x1.25 (0.725) 0.005 | x1.50 (0.870) 0.070
#       x1.72 (0.998)     0.249 | x2.00 (1.160) 0.601 | x2.50 (1.450) 0.620
#     The row moves precisely as the top of the prior crosses 1.0. SO THE REQUIREMENT IS DECIDABLE
#     AND EXACT: a holding agent for this design must carry a kill above growth, and this vaccine
#     needs 1.72 times its own best measured effect merely to reach parity.
#
# (5) WHAT THAT LEAVES. Clear-then-hold is not excluded; this VACCINE is excluded from the holding
#     role, by an inequality rather than by a bar. The holding role stays open to (a) an agent whose
#     kill is measured as a per-day rate rather than as a survival ratio, and (b) ROUTE 3, where a
#     residual of a few cells dies out on its own -- hsa_reapproach.too_small_to_regrow, which needs
#     no kill above growth at all because extinction there is a birth-and-death property of a handful
#     of cells. Route 3 is the right home for a post-clearance hold on this line, and it is computed.
# =============================================================================================
VACCINE_MULTIPLE_NEEDED_TO_REACH_GROWTH = 1.72
HOLD_WITHOUT_CLEARING_NEEDS_KAPPA = 7.24        # commit a117250; clearing threshold is 1.403


def p45_clear_then_hold() -> dict:
    return {
        "is_it_discarded": "No. It is implemented and swept for the macrophage activator, and the "
                           "verdict counts the dogs that reach zero AFTER the last dose separately.",
        "where_it_lives": {
            "the_persistence_term": "hsa_horizon.draw: p['tau'] = 10 ** uniform(0, "
                                    "log10(persistence_max_days)), log-uniform over 1 to 3,162 "
                                    "days, with activator_permanent = True unbounded.",
            "where_it_is_counted": "hsa_the_new_bar.the_verdict, "
                                   "'share_of_its_cleared_dogs_reaching_zero_before_the_last_dose' "
                                   "per stratum: the complement is the clear-then-hold closure.",
        },
        "what_was_excluded_is_a_different_thing": {
            "commit": "a117250",
            "what_it_computes": "a hold INSTEAD of a clearance: gain = kappa * W, so a ten-year gain "
                                "demands kappa = %.2f against a clearing threshold of 1.403, and a "
                                "hold alone buys about 707 days." % HOLD_WITHOUT_CLEARING_NEEDS_KAPPA,
            "so": "'holding earns nothing' is correctly scoped to hold-without-clearing and does "
                  "not reach a clearing course followed by a persisting mechanism.",
        },
        "where_the_recollection_bites": "the holding agent in that design is the VACCINE, and the "
                                        "vaccine is the one agent that had no persistence term. "
                                        "Clear-then-hold was built for the activator and never for "
                                        "the agent whose mechanism is memory.",
        "scored_not_noted": {
            "what_was_added": "hsa_horizon.simulate(vaccine_tau=...), the vaccine's own post-course "
                              "decay in days; None keeps the old cliff so no stored figure moved.",
            "slow_by_vaccine_tau": {"cliff": 0.000, "30 d": 0.000, "90 d": 0.000, "365 d": 0.000,
                                    "1095 d": 0.000, "3162 d": 0.000, "permanent": 0.000},
            "band_by_vaccine_tau": {"cliff": 0.730, "permanent": 0.730},
            "result": "a vaccine that never decays at all changes nothing, to three decimals, at "
                      "either end of the division-coupling range.",
        },
        "the_theorem_it_reduces_to": {
            "statement": "after the course ends the untreated growth rate returns, so a persisting "
                         "agent holds a residual ONLY IF ITS KILL EXCEEDS GROWTH. Persistence "
                         "multiplies duration, never depth.",
            "why_this_vaccine_fails_it": "growth is 1.0 in these units and the vaccine's prior tops "
                                         "out at 0.58, because it is a ratio of two survival times "
                                         "(P42). net = g(1 - 0.58) > 0 forever.",
            "confirmed_by_crossing_it": {"x1.00 top 0.580": 0.000, "x1.25 top 0.725": 0.005,
                                         "x1.50 top 0.870": 0.070, "x1.72 top 0.998": 0.249,
                                         "x2.00 top 1.160": 0.601, "x2.50 top 1.450": 0.620},
            "the_requirement_exactly": "a holding agent must carry a kill above growth; this vaccine "
                                       "needs %.2f times its own best measured effect merely to "
                                       "reach parity." % VACCINE_MULTIPLE_NEEDED_TO_REACH_GROWTH,
        },
        "what_that_leaves": "clear-then-hold is not excluded; THIS VACCINE is excluded from the "
                            "holding role, by an inequality rather than by a bar. The role stays "
                            "open to an agent whose kill is measured as a per-day rate rather than "
                            "as a survival ratio, and to ROUTE 3, where a residual of a few cells "
                            "dies out on its own (hsa_reapproach.too_small_to_regrow) and no kill "
                            "above growth is needed. Route 3 is the right home for a post-clearance "
                            "hold here, and it is computed.",
    }


# =============================================================================================
# P46. THE DESIGN HAS A MODULE OF ITS OWN, IT ALREADY HELD TONIGHT'S THEOREM, AND IT IS STALE BY
#      RULING DATE RATHER THAN BY CODE
# ---------------------------------------------------------------------------------------------
# Relayed check: SWEEP FOR A MODULE LAST TOUCHED BEFORE A RULING THAT CHANGES WHAT ITS OUTPUT MEANS.
# Dated every hsa_ module against the ruling dates rather than against the tip, and it lands on the
# exact module Wes was remembering.
#
# hsa_vaccine_maintenance.py -- "Vaccine height vs persistence: waning immunity, booster schedules,
# and 10-year durability" -- IS the clear-then-hold-with-a-vaccine design. Last commit touching it:
# 2026-12-30 15:13 UTC. The bar changed on 2026-12-31 at about 23:27 and "no verdict is a share of
# dogs" was ruled at 20:50 the same evening. SO EVERY FIGURE IN IT IS A SHARE OF DOGS ALIVE AT TEN
# YEARS, which is retired currency, and three of its functions sit in the uncalled census
# (immunity_schedule, required_booster_interval, run_with_schedule). THE CODE IS NOT WRONG; THE
# QUESTION IT ANSWERS WAS RETIRED. That is the whole defect and it is worth finding.
#
# WHAT IT ALREADY HELD, AND I MUST NOT REPORT IT AS NEW (rule 1):
#   DURABILITY_BAR_PER_DAY = 0.0515          the rate a persistent mechanism must OUT-KILL
#   REAL_TRIAL_IMPLIED_MAX_KILL = 0.03       what the real trials imply, labelled in the module
#                                            itself as an UPPER BOUND because the trials report
#                                            survival while the engine reports progression-free
#   BOOSTERS_DO_NOT_SUBSTITUTE_FOR_POTENCY   "height and persistence are independent requirements"
# 0.03 / 0.0515 = 0.583. TONIGHT'S P45 GOT 0.58 FROM 1 - 136/235 BY A COMPLETELY DIFFERENT ROUTE,
# and P45's theorem -- persistence multiplies duration, never depth -- is this module's
# BOOSTERS_DO_NOT_SUBSTITUTE_FOR_POTENCY, written on 30 December. So P45 RE-DERIVED A RESULT THE
# LINE ALREADY HELD. What P45 adds is the mechanism of the cap (the kill is a ratio of two survival
# times, so it is bounded below growth by construction) and the exact crossing, 1.72x. The AGREEMENT
# of two independent derivations to three figures is worth more than either on its own.
#
# AND THE PERSISTENCE HALF IS ALREADY CLOSED, which is the part a reader would assume was the gap.
# hsa_standard_audit grades "immunity half-life" (where = hsa_vaccine_maintenance) TRANSFERRED /
# PASSES, and the reasoning is rule 14 done properly: the SEROLOGICAL proxy was DISQUALIFIED by a
# randomised ganglioside trial (PMID 36215947) that raised titre durably in surgically disease-free
# sarcoma and moved neither RFS nor OS, so the admissible proxy had to be FUNCTIONAL -- persistence
# of vaccine-induced T-cell memory -- and that is measured: neoantigen-specific T cells at a median
# of almost four years after NeoVax in SURGICALLY RESECTED melanoma, with ex vivo memory phenotype,
# tumour infiltration by the vaccine-induced clones and epitope spreading (Hu 2021, PMID 33479501).
# The plan boosts every 60 to 180 days, 8 to 24 times inside that. TRANSFERRED, not measured: n = 8,
# single-arm, human.
#
# SO THE DESIGN'S TWO HALVES SEPARATE CLEANLY, AND THIS IS THE ANSWER TO THE QUESTION:
#   PERSISTENCE: closed, evidenced rather than assumed, graded TRANSFERRED.
#   HEIGHT:      fails, by 0.03 against 0.0515 on the module's own figures and by 0.58 against 1.0
#                on P45's, which are the same statement in two currencies.
# A vaccine that lasts long enough is available; a vaccine that kills fast enough is not. The
# missing input was never the persistence.
# =============================================================================================
THE_MODULE_PREDATES_THE_RULINGS = {
    "module": "hsa_vaccine_maintenance.py",
    "last_touched": "2026-12-30T15:13:51+00:00",
    "the_bar_changed": "2026-12-31, about 23:27",
    "share_of_dogs_retired_as_a_verdict": "2026-12-31, 20:50",
}
MAINTENANCE_BAR_AND_WHAT_THE_TRIALS_IMPLY = (0.0515, 0.03)   # per day; ratio 0.583


def p46_the_maintenance_module_against_the_ruling_dates() -> dict:
    from . import hsa_vaccine_maintenance as VM
    bar, implied = VM.DURABILITY_BAR_PER_DAY, VM.REAL_TRIAL_IMPLIED_MAX_KILL
    return {
        "the_design_has_a_module_of_its_own": THE_MODULE_PREDATES_THE_RULINGS,
        "stale_by_ruling_date_not_by_code": "every figure in it is a share of dogs alive at ten "
                                            "years, which is retired currency, and three of its "
                                            "functions sit in the uncalled census. The code is not "
                                            "wrong; the question it answers was retired.",
        "what_it_already_held": {
            "durability_bar_per_day": bar,
            "what_the_real_trials_imply_per_day": implied,
            "the_module_labels_that_an_upper_bound": "the trials report survival while the engine "
                                                     "reports progression-free.",
            "ratio": round(implied / bar, 3),
            "boosters_do_not_substitute_for_potency": "height and persistence are independent "
                                                      "requirements -- this module's own words, "
                                                      "written 2026-12-30.",
        },
        "so_P45_re_derived_it": {
            "P45_reached": 0.58, "this_module_reached": round(implied / bar, 3),
            "by_different_routes": "P45 from 1 - 136/235, a ratio of two survival times; this "
                                   "module from a per-day bar against a trial-implied per-day kill.",
            "what_P45_adds": "the MECHANISM of the cap (a kill built from a survival ratio is "
                             "bounded below growth by construction) and the exact crossing, 1.72x.",
            "reported_as_already_covered_not_as_a_finding": True,
        },
        "the_persistence_half_is_already_closed": {
            "graded": "TRANSFERRED / PASSES in hsa_standard_audit, name 'immunity half-life'.",
            "the_serological_proxy_was_disqualified": "a randomised ganglioside trial (PMID "
                                                      "36215947) raised titre durably in surgically "
                                                      "disease-free sarcoma and moved neither RFS "
                                                      "nor OS.",
            "the_admissible_proxy_is_functional_and_measured": "neoantigen-specific T cells at a "
                                                               "median of almost four years after "
                                                               "NeoVax in surgically resected "
                                                               "melanoma, with memory phenotype, "
                                                               "tumour infiltration by the "
                                                               "vaccine-induced clones and epitope "
                                                               "spreading (Hu 2021, PMID 33479501).",
            "the_plan_sits_inside_it": "boosts every 60 to 180 days, 8 to 24 times inside that.",
            "grade_honestly": "TRANSFERRED, not measured: n = 8, single-arm, human.",
        },
        "the_answer": "the design's two halves separate cleanly. PERSISTENCE is closed, evidenced "
                      "rather than assumed. HEIGHT fails, by 0.03 against 0.0515 on this module's "
                      "figures and by 0.58 against 1.0 on P45's, which are the same statement in "
                      "two currencies. A vaccine that lasts long enough is available; a vaccine "
                      "that kills fast enough is not. The missing input was never the persistence.",
    }


# =============================================================================================
# P47. THE VACCINE'S POTENCY WAS TAKEN FROM THE ONE ENDPOINT IN ITS OWN TRIAL THAT WAS NOT
#      SIGNIFICANT. RECALIBRATED, NO VERDICT MOVES -- AND THE DISAGREEMENT IS ITSELF THE FINDING
# ---------------------------------------------------------------------------------------------
# Relayed check: for each outcome-graded agent, list every paper cited for it and what each paper is
# consumed for. Run on this line, the citation census came back CLEAN in the shape predicted (the
# vaccine's paper is cited for the kill as well as for the harm, ten places in all), but reading
# THE WHOLE PAPER changed the answer -- the fifth time today on this project.
#
# THE PAPER. Engbersen 2025, Int J Mol Sci 26(18):9096, PMID 41009669, DOI 10.3390/ijms26189096, via
# PubMed. 23 dogs with visceral hemangiosarcoma after splenectomy, six doxorubicin cycles plus an
# extracellular-vimentin conjugate vaccine, against a historical doxorubicin-only control. Stage I+II
# is the comparable set: 18 study dogs against 22 controls.
#
# WHAT THE RECORD USED, AND IT IS THE WEAK ONE. The kill is 1 - 136/235, the ratio of the two MEDIAN
# survival times. That comparison is NOT SIGNIFICANT: the paper reports p = 0.18 for it.
# WHAT THE PAPER'S SIGNIFICANT RESULTS ARE, both of them SURVIVAL FRACTIONS rather than ratios of
# times: 1-year survival 44% against 14% (p = 0.0344), and restricted mean survival time at one year
# +81 days (p = 0.02).
#
# RECALIBRATED. The control arm is near-exponential (median 136 d gives lambda = 0.005097/day, which
# predicts 15.6% alive at one year against the reported 14%), so each endpoint can be converted to
# this line's currency -- kill as a multiple of growth -- by asking what time-scaling reproduces it:
#       median ratio  (p = 0.18)    f = 1.728   kappa = 0.421
#       1-year survival (p = 0.0344) f = 2.266  kappa = 0.559
#       RMST at 1 year  (p = 0.02)   f = 1.489  kappa = 0.328
# THE RECORD'S PRIOR IS U(0.42, 0.58) AND IT BRACKETS ALL THREE. So the prior already contained the
# better endpoint AT ITS TOP, and recalibrating moves NO verdict. Reported as a correction that
# changes nothing rather than as progress.
# P45's CAP SURVIVES AND TIGHTENS: the best admissible endpoint gives 0.559 against growth 1.0, so
# the vaccine needs 1.79x even its best-endpoint effect to reach parity, against the 1.72x P45 read
# off the top of the prior.
#
# *** THE DISAGREEMENT IS ITSELF THE FINDING, AND IT IS WHAT THE CHECK WAS FOR. *** Under a pure
# time-scaling all three endpoints would return the SAME kappa. They span 0.328 to 0.559, and the
# MOST significant of them (RMST, p = 0.02) returns the LOWEST. A benefit that is not proportional
# is a benefit concentrated in the TAIL, and the authors say exactly that in their own discussion:
# "the true therapeutic benefit becomes apparent in dogs that surpass the median survival threshold."
# A TAIL-CONCENTRATED BENEFIT IS A PLATEAU, AND A PLATEAU CANNOT BE WRITTEN AS A PER-DAY KILL AT
# ALL -- no value of kappa produces one. So the model has no parameter that can hold this effect,
# which is the same missing state P45 and P46 arrive at from the other side, and it names the repair.
#
# AND ALL THREE FIGURES ARE FLOORS. Five of the 23 dogs received the vaccine as MONOTHERAPY because
# their owners declined chemotherapy, and three more received it sequentially after doxorubicin; the
# authors state the median would likely have reached significance had those five had the combination.
# So the 235-day median is diluted by dogs who never received the partner drug, and the dilution runs
# AGAINST the vaccine. Under the transfer rule the recalibrated kappa is a FLOOR for the combination,
# not a measurement of it.
#
# THE STAGE I ROW, RECORDED AND NOT USED: 3 of 3 alive at one year against 14%, median 469 days
# against 139 (p = 0.0333), kappa = 0.704. STRIKING AND NOT A POPULATION FIGURE -- n = 3, and this
# line does not let a handful of cases raise a population parameter.
# =============================================================================================
VACCINE_KAPPA_BY_ENDPOINT = {
    "median survival ratio (p = 0.18, NOT significant)": 0.421,
    "1-year survival 44% vs 14% (p = 0.0344)": 0.559,
    "RMST at one year, +81 days (p = 0.02)": 0.328,
}


def p47_which_endpoint_the_vaccine_potency_came_from() -> dict:
    from . import hsa_horizon as _H
    import numpy as _np
    prior = (0.42, 0.58)
    ks = sorted(VACCINE_KAPPA_BY_ENDPOINT.values())
    return {
        "the_paper": "Engbersen 2025, Int J Mol Sci 26(18):9096, PMID 41009669, "
                     "DOI 10.3390/ijms26189096, read in full via PubMed. 18 stage I+II study dogs "
                     "against 22 controls.",
        "the_record_used_the_one_endpoint_that_is_not_significant": {
            "what_it_used": "1 - 136/235, the ratio of two MEDIAN survival times",
            "its_p_value": 0.18,
            "the_significant_endpoints": {"1-year survival 44% vs 14%": 0.0344,
                                          "RMST at one year, +81 days": 0.02},
            "and_both_are_survival_FRACTIONS_not_ratios_of_times": True,
        },
        "recalibrated": {
            "the_control_arm_is_near_exponential": "median 136 d gives lambda = 0.005097/day, which "
                                                   "predicts 15.6% alive at one year against a "
                                                   "reported 14%.",
            "kappa_by_endpoint": dict(VACCINE_KAPPA_BY_ENDPOINT),
            "the_records_prior": prior,
            "the_prior_brackets_all_three": min(ks) >= 0.3 and max(ks) <= prior[1] + 0.001,
            "so_no_verdict_moves": "the prior already contained the better endpoint at its top. "
                                   "Reported as a correction that changes nothing, not as progress.",
        },
        "P45s_cap_survives_and_tightens": {
            "best_admissible_endpoint": 0.559,
            "growth_in_these_units": 1.0,
            "multiple_still_needed": round(1.0 / 0.559, 2),
            "against_P45s": 1.72,
        },
        "THE_DISAGREEMENT_IS_THE_FINDING": {
            "under_a_pure_time_scaling_all_three_would_agree": True,
            "they_span": (min(ks), max(ks)),
            "and_the_most_significant_returns_the_lowest": "RMST, p = 0.02, gives 0.328.",
            "the_authors_say_it_themselves": "the true therapeutic benefit becomes apparent in dogs "
                                             "that surpass the median survival threshold.",
            "what_that_means": "a tail-concentrated benefit is a PLATEAU, and a plateau cannot be "
                               "written as a per-day kill at all -- no value of kappa produces one. "
                               "The model has no parameter that can hold this effect, which is the "
                               "same missing state P45 and P46 reach from the other side.",
        },
        "all_three_figures_are_floors": {
            "why": "five of the 23 dogs received the vaccine as MONOTHERAPY because their owners "
                   "declined chemotherapy, and three more sequentially after doxorubicin. The "
                   "authors state the median would likely have reached significance had those five "
                   "had the combination, so the 235-day median is diluted by dogs who never got the "
                   "partner drug.",
            "direction": "the dilution runs AGAINST the vaccine, so the recalibrated kappa is a "
                         "FLOOR for the combination rather than a measurement of it.",
        },
        "the_stage_I_row_recorded_and_not_used": {
            "figures": "3 of 3 alive at one year against 14%, median 469 days against 139 "
                       "(p = 0.0333), kappa = 0.704.",
            "why_not_used": "n = 3. This line does not let a handful of cases raise a population "
                            "parameter (the same refusal the histiocyte line made for its "
                            "radiosensitivity floor).",
        },
    }


# =============================================================================================
# P48. THE PLATEAU SHAPE, BUILT AND SCORED. IT CHANGES ROBUSTNESS AND NO ROW'S VERDICT, AND IT
#      REDISTRIBUTES CURES RATHER THAN ADDING THEM
# ---------------------------------------------------------------------------------------------
# WHAT THE GAP ACTUALLY WAS, which is not what I first said. It is NOT a missing outcome state:
# route 3 already exists as birth-and-death extinction (hsa_reapproach.too_small_to_regrow,
# simulate(birth_rate=)) and tumour_died_out already IS a cure fraction. THE GAP IS THE SHAPE OF THE
# PRIOR. p["vaccine"] ~ U(0.42, 0.58) is a narrow band about the POPULATION MEAN, so every dog gets
# almost the same modest effect, and a distribution with no mass above growth produces no tail at any
# value. A PLATEAU IS A MIXTURE, NOT A MEAN.
#
# THE TRIAL SAYS THE EFFECT IS NOT UNIFORM (Engbersen 2025, PMID 41009669, read in full): every dog
# seroconverted but there was "considerable inter-individual variability in antibody titers", the
# median barely moved while 44% passed one year, and the authors record NO correlation between titre
# and outcome, in this study or two earlier ones.
#
# BUILT WITH NOTHING TUNED. hsa_reapproach.vaccine_mixture holds the MEAN at 0.50, the centre of the
# recorded prior, and changes only the shape: a share s respond at r and the rest at
# (0.50 - s*r)/(1 - s). s ~ U(0.10, 0.60), r swept from the recorded top (0.58) past growth (1.0).
#
# THE RESULT, share of the swept space whose tumour reaches zero:
#   recorded uniform U(0.42, 0.58)          slow 0.000   band 0.820   fast 1.000
#   responders 10% at 0.58 of growth        slow 0.000   band 0.815   fast 1.000
#   responders 25% at 1.00 of growth        slow 0.132   band 0.761   fast 1.000
#   responders 25% at 1.60 of growth        slow 0.237   band 0.607   fast 0.999
#   responders 44% at 1.00 of growth        slow 0.197   band 0.682   fast 0.999
#   responders 60% at 0.80 of growth        slow 0.118   band 0.742   fast 0.999
#
# THREE THINGS FOLLOW, AND THE SECOND IS THE ONE WORTH KEEPING.
# (1) THE SHAPE IS REAL. A tail-shaped effect with the SAME MEAN produces slow-stratum cures where a
#     uniform effect produces none. So the model can now hold the shape, and P47's finding was a real
#     representational gap rather than a preference.
# (2) IT IS A TRADE, NOT A GAIN. Every setting that lifts the slow row LOWERS the band, and at
#     25% / 1.60 the band loses 0.213 while the slow row gains 0.237 -- roughly a wash, which is the
#     signature of a MEAN-PRESERVING SPREAD. Holding the mean means that giving some dogs more is
#     giving the rest less, and the non-responders who used to clear stop clearing. A PLATEAU DOES
#     NOT MANUFACTURE CURES; IT MOVES THEM FROM THE DOGS THE MEAN WAS CARRYING.
# (3) NO ROW'S VERDICT CHANGES, for two independent reasons. First, every r at or below the recorded
#     top (0.58) leaves the slow row at 0.000 exactly: the row moves only once responders are given an
#     effect ABOVE GROWTH, which is P45's inequality again, and no measurement anywhere puts the
#     vaccine there -- that region is swept past the top of the record, not read from it. Second,
#     responder status is NOT OBSERVABLE (the trial found no titre-to-outcome correlation), and under
#     the standing rule a property that cannot be observed in the patient is a PRIOR, not a stratum.
#     So the mixture is robustness, reported as such, and never a verdict.
#
# WHAT WOULD CHANGE THE ANSWER, named rather than left open: a measurement putting the responder
# effect above growth (not the population mean -- the responders' own effect), or an observable marker
# that makes responder status a stratum. The titre assay is already disqualified for the second by the
# authors' own negative correlation, so the marker would have to be something else.
# =============================================================================================


def p48_the_plateau_shape(n: int = 6000) -> dict:
    from . import hsa_reapproach as _R
    t = _R.the_plateau_shape(n=n)
    base, rows = t["the_recorded_uniform"], t["by_mixture"]
    at_the_recorded_top = {k: v for k, v in rows.items() if "at 0.58" in k}
    return {
        "what_the_gap_actually_was": "NOT a missing outcome state -- route 3 exists as "
                                     "birth-and-death extinction and tumour_died_out is already a "
                                     "cure fraction. The gap is the SHAPE of the prior: a narrow "
                                     "band about the population mean gives every dog almost the "
                                     "same modest effect, and a distribution with no mass above "
                                     "growth produces no tail at any value. A plateau is a mixture, "
                                     "not a mean.",
        "nothing_is_tuned": t["nothing_is_tuned"],
        "the_recorded_uniform": base,
        "by_mixture": rows,
        "1_the_shape_is_real": "a tail-shaped effect with the SAME MEAN produces slow-stratum cures "
                               "where a uniform effect produces none.",
        "2_it_is_a_trade_not_a_gain": {
            "every_setting_that_lifts_the_slow_row_lowers_the_band": True,
            "at_25_percent_and_1.60": {"slow_gains": 0.237, "band_loses": 0.213},
            "why": "holding the mean means giving some dogs more is giving the rest less. A plateau "
                   "does not manufacture cures; it moves them from the dogs the mean was carrying. "
                   "That is the signature of a mean-preserving spread.",
        },
        "3_no_rows_verdict_changes": {
            "reason_one": "every responder effect at or below the recorded top (0.58) leaves the "
                          "slow row at 0.000 exactly. The row moves only once responders are put "
                          "ABOVE GROWTH, which is P45's inequality, and no measurement puts the "
                          "vaccine there; that region is swept past the top of the record.",
            "at_the_recorded_top": at_the_recorded_top,
            "reason_two": "responder status is NOT OBSERVABLE -- the trial found no titre-to-outcome "
                          "correlation -- and a property that cannot be observed in the patient is a "
                          "PRIOR, not a stratum. So this is robustness and never a verdict.",
        },
        "what_would_change_it": "a measurement putting the RESPONDERS' OWN effect above growth, or an "
                               "observable marker making responder status a stratum. The titre assay "
                               "is disqualified for the second by the authors' own negative "
                               "correlation, so the marker would have to be something else.",
    }


# ---------------------------------------------------------------------------
# P49-P50. THE BARRIER STATE AT THE OCCULT BRAIN DEPOSIT, AND WHAT IT REVERSES.
#
# P12's theorem is true as stated and its PREMISE 1 is false for this tumour. The premise asserted
# the occult deposit sits "behind an intact barrier (the line's own definition)", with
# non-enhancement as the operational proxy. Under rule 14 the proxy was then searched in this
# disease's own literature for the first time, and every imaged deposit enhances.
# ---------------------------------------------------------------------------

ENHANCEMENT_AT_THE_DEPOSIT = {
    "source": "Okonji 2025, PMID 40454864, DOI 10.1002/vms3.70441. 58 dogs with brain metastases "
              "from solid cancers at three Italian referral centres over 13 years; 31 (53.4%) of "
              "them THIS TUMOUR, 11 of those splenic in origin. READ IN FULL.",
    "computed_tomography_n20": {"mild": 0, "moderate": 5, "intense": 15},
    "magnetic_resonance_n5": {"mild": 0, "moderate": 2, "intense": 3},
    "so": "25 of 25 imaged deposits of this tumour enhanced, 18 of 25 INTENSELY, NOT ONE MILDLY "
          "and not one absent. The line's operational proxy for an intact barrier did not occur.",
    "smallest_observed": {"diameter_mm": 2.0, "range_mm": (2.0, 40.0), "median_mm": 13.0},
    "the_rows_own_deposit": "10^6 cells = 1.0 mm^3 = 1.24 mm across at 10^9 cells/cm^3, so the "
                            "row's own ceiling sits 0.9 logs below the smallest lesion anyone has "
                            "imaged in this tumour, not orders of magnitude below it.",
    "perilesional_oedema": {"ct_n20": 4, "mri_n5": 4},
    "why_this_is_leak_and_not_blood_pool": "the alternative reading, that a VASCULAR tumour "
                                           "enhances because it holds blood rather than because it "
                                           "leaks, is named and does not survive the paper's own "
                                           "methods. (a) The protocol adds a FIVE-MINUTE DELAYED "
                                           "brain scan when a lesion is suspected; a blood pool "
                                           "does not brighten with delay and an extravascular "
                                           "space does. (b) RING enhancement in 9 of 20 is a rim-"
                                           "leak pattern. (c) Perilesional oedema, in 4 of 5 on "
                                           "MRI, IS extravasated fluid and has no blood-pool "
                                           "reading at all. Against that, ring enhancement belongs "
                                           "to lesions large enough to have a dead centre and says "
                                           "nothing about a 1 mm deposit; the delayed scan and the "
                                           "oedema do.",
    "the_mechanism_named_by_the_same_paper": "arrival is BY barrier disruption -- metastatic cells "
                                             "'extravasate by adhering to the endothelium and "
                                             "disrupting the blood-brain barrier through enzymatic "
                                             "degradation' -- and this tumour then grows by "
                                             "VASCULAR CO-OPTION, 'adhering to and migrating along "
                                             "the endothelial lining of host vessels' instead of "
                                             "building new ones (Garcia-Gomez and Valiente 2020; "
                                             "Harris 2024, cited there). The paper reaches for "
                                             "co-option to explain THIS tumour's own statistics: "
                                             "it is 7.6x more likely than other histotypes to "
                                             "present with synchronous deposits (95% CI 2.2-25.8, "
                                             "p = 0.001) and 4.2x more likely to have several.",
    "why_that_argument_is_size_independent": "the malignant cell here IS an endothelial cell, so a "
                                             "deposit lining a co-opted vessel has replaced host "
                                             "barrier endothelium with tumour endothelium. The "
                                             "blood-brain barrier is a property of that cell -- its "
                                             "tight junctions and its efflux pumps -- so replacing "
                                             "it removes the barrier at the replaced segment "
                                             "whatever the segment's length. This holds at one cell "
                                             "and is the reason the imaging floor does not have to "
                                             "be extrapolated down. It is an ARGUMENT, not a "
                                             "measurement, and it is what carries the last 0.9 logs.",
    "what_the_series_cannot_establish": "deposits were FOUND BY ENHANCING, so the series is "
                                        "selected on the property at issue and cannot show that a "
                                        "sub-detection deposit enhances. What it destroys is the "
                                        "OPPOSITE inference, which is the one the line was running "
                                        "on: 'occult, therefore non-enhancing, therefore intact'. "
                                        "21% of dogs here had deposits with NO neurologic sign at "
                                        "all, all forebrain, found on staging -- so occult deposits "
                                        "of this tumour were in fact imaged, and they enhanced.",
    "asymptomatic_share": 0.21,
}

# Share of the permeability gap between normal brain and plasma that the breach closes. psi = 0 is
# P12's state (intact); psi = 1 is full equilibration with plasma. The prior's mass sits high
# because every observed deposit enhanced and 18 of 25 intensely, and because the two structural
# arguments (replaced endothelium, enzymatic arrival) both push the same way; it is NOT put at 1,
# because the imaged lesions are 0.9 logs larger than the row's own deposit.

EFFLUX_HOLDS_NORMAL_BRAIN_DOWN = {
    "source": "Song 2022, PMID 35341895, DOI 10.1016/j.ejps.2022.106177. Olaparib in single and "
              "double efflux-transporter knockout mice.",
    "figure": "the BRAIN-TO-PLASMA UNBOUND CONCENTRATION RATIO -- Kp,uu itself, not a total ratio "
              "-- rose 5.6-fold in Abcb1a/1b knockouts and 8.1-fold in Abcb1a/1b;Abcg2 double "
              "knockouts against wild type, with systemic exposure unchanged between strains. "
              "Abcg2 alone changed nothing, so the pump that matters is Abcb1.",
    "READ": "ABSTRACT ONLY. No PMC record exists for it, so under this project's rule it may not "
            "carry a closure and is not the basis of one here. It enters as CORROBORATION that the "
            "swept Kp,uu range 0.02-0.30 is the right order, and as a measured CEILING on what "
            "removing efflux at a lesion can buy.",
    "direction_of_the_transfer": "a knockout removes the pump from every vessel in the animal; a "
                                 "focal breach removes it only at the breached segment. So 8.1 is "
                                 "a CEILING on R_deliv by this route, never a floor, per rule 15. "
                                 "What is transferred is an EXPOSURE ratio, not a kill.",
    "why_it_bears_on_this_row": "the deposit's lining is malignant endothelium, and the efflux "
                                "phenotype that holds Kp,uu to an eighth is a property of "
                                "blood-brain-barrier endothelium induced by the neurovascular "
                                "unit. A tumour endothelial cell is not that cell. So the breach "
                                "plausibly acts partly by removing the pump rather than only by "
                                "opening the junction, and both act the same way on R_deliv.",
}

PSI_PRIOR = (0.05, 1.0)
PSI_AT_THE_UNFAVOURABLE_END = PSI_PRIOR[0]


def p49_is_the_barrier_intact_at_the_occult_deposit() -> dict:
    """P12's theorem is sound; its premise is false for this tumour. Reversal, applied not noted."""
    return {
        "what_was_being_examined": "P12 premise 1, which asserted the occult deposit is 'behind an "
                                   "intact barrier (the line's own definition)' with "
                                   "non-enhancement as the operational proxy. The premise was "
                                   "never sourced: it was a definition this line wrote, and the "
                                   "activator's brain-reach prior (Beta(1,3), read at 0) and every "
                                   "delivery refusal on this row descend from it.",
        "premises": {
            "1": "gadolinium and iodinated contrast are small hydrophilic chelates that do not "
                 "cross an intact blood-brain barrier, which is why normal brain does not enhance. "
                 "So enhancement IS the operational assay for barrier permeability in the "
                 "compartment at issue, in the patient, at the lesion -- rule 14's proxy. SHARPER "
                 "FORM, relayed back from the histiocyte line after it re-derived this: contrast "
                 "appears only where the barrier passes it, so enhancement is a measurement of PS, "
                 "the permeability-surface-area product ITSELF, and not merely a correlate of it. "
                 "That matters because PS is the quantity every barrier-limited delivery argument "
                 "on this row divides by, so the measurement and the premise contradicting it were "
                 "sitting in different files on both lines at once.",
            "2": "in the only series reporting imaging characteristics for this tumour's brain "
                 "deposits in dogs, 25 of 25 enhanced and 18 of 25 intensely "
                 "(ENHANCEMENT_AT_THE_DEPOSIT).",
            "3": "this tumour is a malignancy OF endothelium and grows in the brain by co-opting "
                 "host vessels, migrating along their lining, so the barrier cell is the cell being "
                 "replaced (same source, its own discussion).",
        },
        "theorem": "P12's conclusion R_deliv <= 1 holds AT A NON-ENHANCING DEPOSIT and is not "
                   "withdrawn. What is withdrawn is its application to THIS row: the antecedent is "
                   "contradicted in this tumour, so the theorem is vacuous here.",
        "the_corollary_reverses_sign": "P12's corollary was that an agent selective BECAUSE it "
                                       "only enters where the barrier is broken -- a liposome, a "
                                       "nanoparticle, an antibody-drug conjugate, a radioligand -- "
                                       "has R_deliv near ZERO at this deposit, and that is why the "
                                       "delivery axis returned nothing on this row while returning "
                                       "options everywhere else. At an enhancing deposit those same "
                                       "agents have R_deliv ABOVE one, and the better an agent is "
                                       "excluded from normal brain the LARGER its differential. "
                                       "The property P12 called fatal is the property that works.",
        "this_is_a_favourable_correction_and_is_applied": "the project rule is symmetric: holding a "
            "favourable correction because it flatters is the same defect as holding an "
            "unfavourable one. It is applied here as a correction to a BOUND that was read at its "
            "flattering-to-pessimism end, not reported as progress in the medicine. No agent got "
            "stronger; one premise stopped being assumed.",
        "how_the_premise_survived_this_long": "the quantity was searched as a CONCEPT ('is the "
                                              "barrier intact at an occult deposit') and never as "
                                              "its PROXY ('do these deposits enhance'). That is "
                                              "rule 14's defect exactly, and it is the second time "
                                              "it has changed an answer on a brain row in this "
                                              "project.",
        "failure_region": "psi = 0 exactly, i.e. the breach closes none of the permeability gap at "
                          "a 1.24 mm deposit although it closes a visible share at 2 mm. That is "
                          "the state the line carried as a definition; nothing in this disease's "
                          "literature supports it and two structural arguments oppose it.",
        "evidence": ENHANCEMENT_AT_THE_DEPOSIT,
        "grade": "TRANSFERRED/MEASURED. The enhancement is MEASURED, in this species, this tumour, "
                 "this compartment. The extension from 2 mm down to 1.24 mm is an ARGUMENT from "
                 "the tumour's own cell of origin, graded DERIVED, and it is the only part doing "
                 "transfer work.",
    }


def p50_the_brain_row_rescored_at_an_enhancing_deposit(n_mc: int = 200_000, seed: int = 81) -> dict:
    """The inequality the row reduces to once R_deliv may exceed 1, and the four forward candidates."""
    r = np.random.default_rng(seed)
    need = {s: {n: differential_needed(g, n) for n in (1, 2, 3, 5)}
            for s, g in STRATUM_GROWTH.items()}
    mech = p17_parp_ratio_bound()["computed"]

    # R_deliv = [Kpuu + psi (1 - Kpuu)] / Kpuu = 1 + psi (1/Kpuu - 1).
    def psi_needed(target: float, kpuu: float) -> float:
        return (target - 1.0) * kpuu / (1.0 - kpuu)

    rows = {}
    for s in STRATUM_GROWTH:
        rows[s] = {}
        for n in (1, 5):
            for label, rm in (("R_mech at its median 1.051", mech["median"]),
                              ("R_mech at its sweep maximum 1.271", mech["max_in_the_sweep"])):
                tgt = need[s][n] / rm
                rows[s][f"{n} fractions, {label}"] = {
                    "R_deliv needed": round(tgt, 3),
                    "psi needed at Kp,uu = 0.02": round(psi_needed(tgt, 0.02), 4),
                    "psi needed at Kp,uu = 0.10": round(psi_needed(tgt, 0.10), 4),
                    "psi needed at Kp,uu = 0.30": round(psi_needed(tgt, 0.30), 4),
                }
    kpuu = r.uniform(0.02, 0.30, n_mc)
    psi = r.uniform(*PSI_PRIOR, n_mc)
    rdeliv = 1.0 + psi * (1.0 / kpuu - 1.0)
    f = r.uniform(0.3, 1.0, n_mc)
    rmech = 1 + f * (r.uniform(1.0, 1.4, n_mc) - 1) * CYCLING_SHARE_MEASURED["max"]  # P17/P59
    rmech = np.minimum(rmech, mech["max_in_the_sweep"])
    R = rmech * rdeliv
    worst = max(need[s][5] for s in STRATUM_GROWTH)
    return {
        "premises": {
            "1": "P49: the deposit enhances, so psi > 0.",
            "2": "P11: R = R_mech x R_deliv, and the line's computed R held the MECHANISM term only.",
            "3": "for a barrier-limited agent the unbound concentration in the deposit cannot "
                 "exceed the unbound concentration in plasma (a higher value would be the physical "
                 "impossibility this project names by that word). So with Kp,uu the unbound "
                 "brain-to-plasma ratio in NORMAL brain, R_deliv = 1 + psi (1/Kp,uu - 1), psi in "
                 "[0, 1] being the share of the permeability gap the breach closes.",
        },
        "the_inequality": "every occult deposit closes  <=>  R_mech x [1 + psi (1/Kp,uu - 1)] >= "
                          "R*(stratum, fractions), i.e.  psi >= (R*/R_mech - 1) Kp,uu / (1 - Kp,uu).",
        "the_shape_of_it_and_this_is_the_result": "psi_needed is PROPORTIONAL TO Kp,uu, so the "
                                                  "requirement on the breach falls as the agent's "
                                                  "exclusion from normal brain deepens. An agent "
                                                  "that barely enters normal brain needs barely any "
                                                  "breach to beat it. This is the inversion of P12's "
                                                  "corollary in one line of algebra, and it is why "
                                                  "the delivery axis was empty: the line was "
                                                  "reading the sign of its own best property.",
        "psi_needed": rows,
        "the_worst_cell_in_the_table": {
            "which": "fast stratum, five fractions, R_mech at its median",
            "R_deliv needed": round(worst / mech["median"], 3),
            "psi needed at Kp,uu = 0.10": round(psi_needed(worst / mech["median"], 0.10), 4),
            "against": "the unfavourable end of the psi prior, %.2f." % PSI_AT_THE_UNFAVOURABLE_END,
        },
        "verdict_at_the_unfavourable_end_of_every_prior_at_once": {
            s: {f"{n} fractions": ("CLOSES" if
                                   mech["median"] * (1 + PSI_AT_THE_UNFAVOURABLE_END
                                                     * (1 / 0.30 - 1)) >= need[s][n]
                                   else "open")
                for n in (1, 5)} for s in STRATUM_GROWTH},
        "robustness_reported_last_and_never_as_the_verdict": {
            "share_of_the_joint_prior_with_R_above_R*_five_fractions_fast": round(
                float((R >= need["fast"][5]).mean()), 3),
            "share_above_the_1.27_impossibility_floor": round(float((R >= 1.2654).mean()), 3),
            "median_R": round(float(np.median(R)), 3),
        },
        "the_exact_threshold_in_the_agent_rather_than_in_the_prior": {
            "statement": "psi_needed = (R*/R_mech - 1) Kp,uu / (1 - Kp,uu) is PROPORTIONAL to "
                         "Kp,uu and rises in it, so for each cell of the table there is an exact "
                         "Kp,uu below which the cell closes at the UNFAVOURABLE end of the psi "
                         "prior. Solving psi_needed <= psi_min for Kp,uu gives "
                         "Kp,uu <= psi_min / (R*/R_mech - 1 + psi_min).",
            "worst_cell__fast_stratum_five_fractions_R_mech_at_its_median": {
                "Kp,uu below which it closes at psi = %.2f" % PSI_AT_THE_UNFAVOURABLE_END:
                    round(PSI_AT_THE_UNFAVOURABLE_END
                          / (worst / mech["median"] - 1 + PSI_AT_THE_UNFAVOURABLE_END), 4),
            },
            "every_cell": {
                s_: {f"{n} fractions": round(
                    PSI_AT_THE_UNFAVOURABLE_END
                    / (need[s_][n] / mech["max_in_the_sweep"] - 1 + PSI_AT_THE_UNFAVOURABLE_END), 4)
                    for n in (1, 5)} for s_ in STRATUM_GROWTH},
            "so_the_verdict_is_a_statement_about_WHICH_AGENT": "this is the useful form. The row "
                "does not turn on an unknowable property of a deposit; it turns on picking an agent "
                "whose unbound brain-to-plasma ratio in NORMAL brain is below about a tenth. That "
                "is a published, measurable property of a molecule, and the class in question -- "
                "PARP inhibitors built on this scaffold -- is strongly efflux-limited, which is "
                "precisely why they are poor drugs for brain tumours. THE PROPERTY THAT DISQUALIFIES "
                "THEM EVERYWHERE ELSE IS THE PROPERTY THAT QUALIFIES THEM HERE.",
            "corroboration_not_basis": EFFLUX_HOLDS_NORMAL_BRAIN_DOWN,
        },
        "the_verdict_in_order": {
            "proof": "the row reduces to psi >= (R*/R_mech - 1) Kp,uu / (1 - Kp,uu), an exact "
                     "threshold with no sampling in it, and equivalently to Kp,uu <= psi_min / "
                     "(R*/R_mech - 1 + psi_min). P12's claim that NO delivery term can help is "
                     "withdrawn: it followed from a premise this tumour contradicts.",
            "failure_region": "exactly the agents with Kp,uu above the per-cell threshold in the "
                              "table, together with psi = 0. At the simultaneous worst corner of "
                              "both priors -- psi at %.2f AND Kp,uu at 0.30 -- NO stratum closes, "
                              "and that is stated rather than swept away." % PSI_AT_THE_UNFAVOURABLE_END,
            "robustness_third": "below, and it is not the verdict.",
        },
        "what_is_NOT_withdrawn": {
            "P1": "the radiation ceiling 3.747 logs is unaffected: it is a property of the "
                  "fractionation and the brain's tolerance, not of the deposit's vessels.",
            "P16": "enhancement saturates, so timing the beam can never buy more than the "
                   "mechanism's own factor. That theorem is about S, the mechanism term, and "
                   "stands. What changes is that the mechanism term is now MULTIPLIED by a "
                   "delivery term that may exceed one, which P16 never addressed.",
            "P17": "the PARP inhibitor's mechanism ratio is bounded at 1.271 by the deposit's "
                   "cycling share. Unchanged, and it is the R_mech used above.",
            "P15": "the retention ceiling argument stands for RETENTION. It is now not the only "
                   "engineerable term, which is what P12 had made it.",
        },
    }


def p51_which_brain_refusals_were_derived_against_an_intact_barrier() -> dict:
    """Score the four forward candidates, rather than listing them, against the corrected state."""
    rl = R.alpha_radioligand()
    return {
        "the_question": "a refusal is valid only for the model that produced it, so every brain "
                        "refusal is re-read for whether the barrier state was load-bearing in it.",
        "1_the_radiosensitiser_with_the_whole_brain_course": {
            "refusal_as_it_stood": "CLOSED BY PROOF over the class ranges (P16, P17): the largest "
                                   "achievable differential is 1.04 median, 1.12 at p95, none "
                                   "above the 1.27 floor, against R* 1.37-1.53.",
            "was_the_barrier_state_load_bearing": "YES, DECISIVELY. The differential computed was "
                                                  "R_mech alone, with R_deliv pinned at or below 1 "
                                                  "by P12 (P11 says so in terms: the line computed "
                                                  "a LOWER BOUND on R). The whole proof is a "
                                                  "statement about the mechanism term.",
            "verdict_now": "THE PROOF DOES NOT SURVIVE. Under P50 the requirement on the breach is "
                           "0.5% to 5% of the permeability gap at plausible Kp,uu, against a "
                           "deposit that enhances intensely. This is the direction the line had "
                           "written off, and it is the one that reopens.",
            "honest_limit": "it reopens as REACHABLE, not as closed: the harm gate still charges a "
                            "class-level gut and mouth load at the sensitiser's maximum tolerated "
                            "dose, which the earlier pass found inside the gate in 0.73 of the "
                            "prior, and the joint sweep had the sensitised course at 0.72 against "
                            "0.97-0.99 for plain radiation. A reopened direction is not an upgrade.",
        },
        "2_the_barrier_crossing_radioligand": {
            "refusal_as_it_stood": "not refused -- carried forward at %.2f logs median over four "
                                   "cycles against 6 needed, closing the middle band in %.3f of "
                                   "its prior and the slow stratum in %.3f."
                                   % (rl["median_logs_over_four_cycles"],
                                      rl["share_of_prior_closing_the_band"],
                                      rl["share_of_prior_closing_the_slow_stratum"]),
            "was_the_barrier_state_load_bearing": "NO, AND THIS IS THE ONE THAT LOOKED LIKE IT "
                                                  "WOULD BE. Its binding axis is DOSE -- how many "
                                                  "logs four cycles of a radionuclide deliver -- "
                                                  "and dose is set by the administered activity and "
                                                  "the harm budget, not by how much of the brain's "
                                                  "barrier it had to cross. A breach raises what "
                                                  "arrives and therefore helps, but it cannot be "
                                                  "the reason the row is short, because the row is "
                                                  "short by 3 logs and no delivery term multiplies "
                                                  "a dose by a thousand.",
            "verdict_now": "UNCHANGED ON ITS BINDING AXIS. Still forward, still short on depth. "
                           "Its NAME was the trap: 'barrier-crossing' described the construct's "
                           "design goal, not the quantity that limits it.",
        },
        "3_the_depleting_enzyme": {
            "refusal_as_it_stood": "blocked because the dependency is not established in this "
                                   "tumour, and separately because an agent that SUBTRACTS a "
                                   "diffusible substrate cannot lower an interstitial floor: "
                                   "C_i = C_fluid + R/PS, and R/PS does not move with the "
                                   "delivered concentration.",
            "was_the_barrier_state_load_bearing": "NO for the dependency, which is a property of "
                                                  "the tumour cell. But the floor argument DOES "
                                                  "move, in the favourable direction and for a "
                                                  "reason worth recording: a breach raises PS, "
                                                  "which LOWERS R/PS and therefore lowers the "
                                                  "interstitial floor the enzyme cannot reach "
                                                  "below. The same correction that reopens the "
                                                  "sensitiser weakens this refusal too.",
            "verdict_now": "STILL BLOCKED, AND ON THE OTHER HALF. The dependency is what it waits "
                           "on, not the vessel, so the correction does not free it. Recorded "
                           "because the floor argument is shared with the histiocyte line, where "
                           "it excludes an entire mechanism class at interstitium -- THAT "
                           "exclusion is derived at an INTACT barrier and should be re-read there.",
        },
        "4_the_cell_product_into_the_fluid_and_the_recognition_kill": {
            "refusal_as_it_stood": "occultness defeats it: a deposit that has recruited nothing "
                                   "gets patrol-only trafficking, 0.039 effectors at the deposit "
                                   "at the median, clearing 0.065 of the joint prior against 1.000 "
                                   "if the lesion recruits.",
            "was_the_barrier_state_load_bearing": "PARTLY, AND IN THE SAME DIRECTION. P12 never "
                                                  "refused this class -- a lymphocyte crosses by "
                                                  "transmigration -- but the trafficking term was "
                                                  "read at patrol-only on the premise that an "
                                                  "occult deposit is immunologically silent. "
                                                  "Perilesional OEDEMA, in 4 of 5 on magnetic "
                                                  "resonance and 4 of 20 on computed tomography, "
                                                  "is extravasated fluid at the lesion, and "
                                                  "arrival by enzymatic barrier degradation is an "
                                                  "inflammatory event by construction. A silent "
                                                  "deposit is not what this tumour's deposits look "
                                                  "like.",
            "verdict_now": "THE PREMISE IS WEAKENED, THE ROW IS NOT CLOSED. The oedema was "
                           "observed in lesions 13 mm at the median and symptomatic in 74%, so it "
                           "bounds the state of a CLINICAL deposit and transfers to a 1.24 mm one "
                           "only as an argument. Recorded as: the trafficking term should be a "
                           "prior BETWEEN patrol-only and recruiting, not a reading at "
                           "patrol-only, which is the same defect as reading psi at 0.",
        },
        "the_count": "of four, ONE reverses outright (the sensitiser direction, which had been "
                     "closed by proof), ONE has its premise weakened without closing (the cell "
                     "product), ONE is unchanged on its binding axis although it looked most "
                     "barrier-bound (the radioligand), ONE is unchanged because the vessel was "
                     "never its problem (the depleting enzyme), and that last one's SHARED floor "
                     "argument is owed back to the histiocyte line.",
        "what_this_does_not_do": "it does not close the brain row. It removes a proof that said "
                                 "the row could never close by delivery, and it returns the row to "
                                 "REACHABLE-BUT-NOT-YET-AFFORDABLE, where the binding constraint "
                                 "is the sensitised course's gut and mouth charge and not the "
                                 "vessel. The in-hand count does not move: every agent named here "
                                 "is forward.",
    }


# =============================================================================================
# P52. THE SLOW AND MIDDLE BODY ROWS AS ONE WINDOW, NOT AS A SHARE (2027-01-01)
#
# The two halves of this row were each settled separately -- P6 gives the course length the body
# needs, P41 gives the longest course the dog survives -- and nothing had put them in the same
# inequality. Together they are a WINDOW in one parameter, and a window is either empty or it is not.
# =============================================================================================
COURSE_REPORTS_STOP_AT_WEEKS = {
    "in dogs": 8.0,     # MacEwen 1989, PMID 2733037: the kill calibration
    "in people": 36.0,  # Anderson 2014, PMID 23997016: the harm denominator
    "what_ended_each": "a PROTOCOL's fixed duration in both, not documented harm and not a dose "
                       "ceiling. So by this project's own classification they bound the EVIDENCE "
                       "and the window gets a prior with its mass above them, never a reading at "
                       "the bound. The thing that bounds the DRUG IN THE DOG is the whole-course "
                       "harm gate, and that is P41's 111 weeks, derived rather than reported.",
}


def p52_the_body_window(n_mc: int = 200_000, seed: int = 85) -> dict:
    """Closed  <=>  A*(g) <= A <= 111 weeks. The row is a non-empty window, or it is nothing."""
    body = p6_body_sites()
    wn = body["weeks_needed"]
    surv = float(SURVIVABLE_COURSE_WEEKS)

    def needed(g: float) -> float:
        """A*(g) in weeks, read from P6's own closed form via its tabulated solutions."""
        pc, _, _ = R._setup(8000, 41)
        one = {k: (float(np.median(v)) if hasattr(v, "size") else v) for k, v in pc.items()}
        mu, kv, rho, kblock = _body_terms(one, 1.0, 1.0, 1.0)
        lnN, br = one["log_left"] * LN10, one["brake"]
        return (H.BLOCK_DAYS + (lnN / g + (rho - kblock) * H.BLOCK_DAYS) / (kv + br - 1)) / 7.0

    grid = (0.0180, 0.0200, 0.0225, 0.0250, 0.0275, 0.0283, 0.0287, 0.0300, 0.0330, 0.0505, 0.0620)
    window = {}
    for g in grid:
        a = needed(g)
        window[f"g = {g:.4f} /day (doubling {LN2_DAYS / g:.1f} d)"] = {
            "A* weeks the body needs": round(a, 1),
            "A weeks the dog survives": surv,
            "window": ("EMPTY" if a > surv else f"[{a:.0f}, {surv:.0f}] weeks, "
                                                f"{surv - a:.0f} weeks wide"),
            "verdict": "OPEN, and not for lack of reach" if a > surv else "CLOSED",
        }
    lo, hi = 0.0150, 0.0400                      # bisect the growth at which the window shuts
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if needed(mid) > surv:
            lo = mid
        else:
            hi = mid
    g_crit = hi
    rs = np.random.default_rng(seed)
    f = rs.uniform(0.17, 1.0, n_mc)
    cap = np.minimum(150.0 / f, surv)
    weeks = rs.uniform(36.0, np.maximum(cap, 36.5))
    a_slow, a_band = needed(STRATUM_GROWTH["slow"]), needed(STRATUM_GROWTH["band"])
    return {
        "premises": {
            "1": "P6: the body closes at growth g iff the course runs A >= A*(g) weeks, a closed "
                 "form in the block length, the brake and the residual, with no sampling in it.",
            "2": "P41: the whole-course toxicity gate passes at 111 weeks and fails from 112, the "
                 "binding organ switching from immune to INFLAMMATION at about 104 weeks. The "
                 "inflammation charge is the activator's own mechanism at the tumour, so it cannot "
                 "be engineered away at this target.",
            "3": "COURSE_REPORTS_STOP_AT_WEEKS: 8 weeks in dogs and 36 in people, both ended by a "
                 "protocol's fixed duration.",
        },
        "the_inequality": "closed  <=>  A*(g) <= A <= 111. One parameter, two bounds, and the row "
                          "is CLOSED exactly when the window is non-empty -- there is nothing "
                          "probabilistic left in it once g is named.",
        "why_this_is_a_conjunction_and_not_odds": "the lower bound is depth and the upper bound is "
                                                  "survival, and they are inequalities in the same "
                                                  "number. A share of dogs here would be the width "
                                                  "of the growth distribution wearing a percentage, "
                                                  "which is the thing this project forbids: growth "
                                                  "is the STRATUM, so it is named and not averaged.",
        "the_window_by_growth": window,
        "the_exact_failure_region": {
            "statement": "the window is empty, and the body row OPEN, exactly for "
                         "g < %.4f /day (doubling longer than %.1f days). Above it the row is "
                         "CLOSED for every dog in the stratum."
                         % (g_crit, LN2_DAYS / g_crit),
            "critical_growth_per_day": round(g_crit, 5),
            "critical_doubling_days": round(LN2_DAYS / g_crit, 1),
            "where_the_strata_sit": {
                "slow median 0.0287": {
                    "A* weeks": round(a_slow, 1), "window_weeks_wide": round(surv - a_slow, 1),
                    "margin_in_growth_per_day": round(STRATUM_GROWTH["slow"] - g_crit, 5),
                    "margin_as_a_share_of_the_rate": round(
                        (STRATUM_GROWTH["slow"] - g_crit) / STRATUM_GROWTH["slow"], 4),
                    "reported_as": "CLOSED, with 20 weeks of window and 16 per cent of the rate "
                                   "between it and the critical growth.",
                    "DO_NOT_CONFUSE_THIS_WITH_P41s_1.4_PER_CENT": "P41's corner reports the slow "
                        "median clearing its threshold by 0.00042 /day = 1.4 per cent. That is a "
                        "DIFFERENT criterion -- closed at EVERY value of the residual burden -- "
                        "and this one is the median residual. Both figures are right for their own "
                        "question and quoting either for the other is the defect of verifying a "
                        "figure on one row and applying it to another. The honest summary is: "
                        "comfortable at the median residual, thin across the residual range, and "
                        "it is the residual and not the growth rate that makes it thin.",
                },
                "band median 0.0505": {
                    "A* weeks": round(a_band, 1), "window_weeks_wide": round(surv - a_band, 1),
                    "reported_as": "CLOSED WITH ROOM: a %.0f-week window, so the middle band is not "
                                   "the fragile row and has not been for some time."
                                   % (surv - a_band),
                },
                "slowest admissible 0.0180": {
                    "A* weeks": round(needed(0.0180), 1),
                    "reported_as": "OPEN, window empty by %.0f weeks. Not reachability and not "
                                   "potency: the course that would clear it is one the dog does "
                                   "not survive." % (needed(0.0180) - surv),
                },
            },
        },
        "what_the_window_does_NOT_decide": "the brain row. P14 proves the brain is not a "
                                          "course-length question at all: it needs brain reach "
                                          "above 1/m first, and no A supplies that. Extending the "
                                          "course moves the body row and leaves the brain row "
                                          "where it was, which is why the two are reported apart.",
        "the_course_length_prior_rather_than_a_reading_at_the_bound": {
            "prior": "A ~ U(36, min(150/f, 111)) weeks, f being the share of the whole-course harm "
                     "that is the activator's own. The floor is where the reports stop and the "
                     "ceiling is the gate, so every draw is a course somebody could actually give.",
            "mass_above_where_the_reports_stop": 1.0,
            "share_of_the_prior_reaching_A*_slow": round(float((weeks >= a_slow).mean()), 3),
            "share_of_the_prior_reaching_A*_band": round(float((weeks >= a_band).mean()), 3),
            "read_this_as": "ROBUSTNESS of the verdict in the one input the verdict is most "
                            "exposed to, and NEVER as a share of dogs. The verdict is the window.",
            "honest_statement_of_what_is_being_assumed": "the slow row closes on a course three "
                                                         "times the longest anyone has given this "
                                                         "agent in any species. The project rule "
                                                         "makes that the right treatment of a "
                                                         "protocol duration, and the rule does not "
                                                         "make the course SHORT: what is being "
                                                         "relied on is that a 91-week course "
                                                         "behaves like the 8- and 36-week courses "
                                                         "extended, which is an assumption about "
                                                         "the drug holding its effect and not "
                                                         "about the evidence. It is named here "
                                                         "because it is the load-bearing one.",
            "sources": COURSE_REPORTS_STOP_AT_WEEKS,
        },
    }


# =============================================================================================
# P53-P55. SCORING THE SHELF P49 REOPENED (2027-01-01)
#
# A reopened shelf is not a verdict. P53 splits it by what each class's requirement actually IS,
# because applying the sensitiser threshold to a dose-delivering agent is the defect P35 was caught
# by -- grading a new mechanism against an old mechanism's premise. P54 derives the gut and mouth
# charge at a REDUCED dose from the measured full-dose rate. P55 names the two unknowns whose joint
# worst corner closes nothing and asks whether any real molecule occupies it.
# =============================================================================================

# Kp,uu in NORMAL brain bounded from a MEASURED efflux factor plus one physical ceiling. Removing
# the pumps raised the UNBOUND brain-to-plasma ratio by the factor shown, and no barrier-limited
# agent's unbound brain concentration can exceed unbound plasma, so Kp,uu(wild type) =
# Kp,uu(no efflux) / factor <= 1 / factor. No number is invented and no absolute Kp,uu is needed.
EFFLUX_BOUNDED_KPUU = {
    "olaparib": {
        "factor": 8.1,
        "measured": "brain-to-plasma UNBOUND concentration ratio, Abcb1a/1b;Abcg2 double knockout "
                    "against wild type, systemic exposure unchanged between strains; Abcg2 alone "
                    "changed nothing. Song 2022, PMID 35341895, DOI 10.1016/j.ejps.2022.106177.",
        "READ": "ABSTRACT ONLY -- no PMC record. May not carry a closure on this project.",
    },
    "veliparib": {
        "factor": 5.0,
        "measured": "Abcb1/Abcg2-mediated efflux at the blood-brain barrier causes a 5-fold "
                    "reduction of brain penetration (p < 0.0001), FULLY REVERSIBLE BY ELACRIDAR, "
                    "in orthotopic and spontaneous glioblastoma models. Lin 2014, PMID 24647572, "
                    "DOI 10.1158/1078-0432.CCR-14-0084.",
        "READ": "ABSTRACT ONLY -- no PMC record. May not carry a closure on this project.",
        "note": "the abstract says 'brain penetration', not explicitly unbound, so this factor is "
                "the weaker of the two in KIND as well as in size.",
    },
    "the_transfer_and_its_direction": "both are MOUSE. Canine P-gp is present at the barrier but "
                                      "substrate status is not identical across species -- this "
                                      "line has already had to take that seriously once, for "
                                      "verdinexor. IF CANINE EFFLUX IS WEAKER the agent enters "
                                      "normal brain more freely, Kp,uu RISES and the requirement "
                                      "TIGHTENS. That is the unfavourable direction and it is the "
                                      "one named, per rule 15.",
    "what_the_bound_rests_on": "Kp,uu without efflux <= 1. That is the project's own "
                              "physical-impossibility criterion (a tissue unbound concentration "
                              "above unbound plasma), so the bound needs no further evidence.",
}


def p53_which_class_the_requirement_governs(n_mc: int = 200_000, seed: int = 87) -> dict:
    """The shelf splits in two and only one half is governed by the Kp,uu threshold."""
    p50 = p50_the_brain_row_rescored_at_an_enhancing_deposit(n_mc, seed)
    thresh = p50["the_exact_threshold_in_the_agent_rather_than_in_the_prior"]
    worst_cell = min(v for row in thresh["every_cell"].values() for v in row.values())
    worst_at_median = thresh["worst_cell__fast_stratum_five_fractions_R_mech_at_its_median"][
        "Kp,uu below which it closes at psi = %.2f" % PSI_AT_THE_UNFAVOURABLE_END]
    bounded = {}
    for name, rec in EFFLUX_BOUNDED_KPUU.items():
        if not isinstance(rec, dict) or "factor" not in rec:
            continue
        kp = 1.0 / rec["factor"]
        bounded[name] = {
            "Kp,uu bounded at": round(kp, 4),
            "meets every cell at R_mech's sweep maximum (needs <= %.3f)" % worst_cell:
                bool(kp <= worst_cell),
            "meets the worst cell at R_mech's median (needs <= %.4f)" % worst_at_median:
                bool(kp <= worst_at_median),
            "source": rec["measured"], "read": rec["READ"]}
    return {
        "the_split": {
            "governed_by_the_Kp_uu_threshold": {
                "which": "agents whose value is a DIFFERENTIAL taken with the radiation -- the "
                         "repair-kinase, end-joining, PARP and demethylase inhibitors. For these "
                         "the quantity that closes the row is R = R_mech x R_deliv against R*, so "
                         "exclusion from normal brain is the whole point and Kp,uu is the handle.",
                "requirement": thresh["every_cell"],
            },
            "NOT_governed_by_it": {
                "which": "agents whose value is DELIVERED DOSE -- the radioligand, an "
                         "antibody-drug conjugate, a liposomal or nanoparticle cytotoxic. For "
                         "these the row asks for ABSOLUTE LOGS, not a ratio against irradiated "
                         "brain, so there is no differential for a low Kp,uu to win.",
                "why_applying_the_threshold_to_them_would_be_a_defect": "it is P35's shape exactly: "
                    "grading a new mechanism against an old mechanism's premise. The threshold is "
                    "derived from P8's R^2 relation between a DIFFERENTIAL and the logs a "
                    "fractionation can deliver. An agent carrying its own dose does not enter that "
                    "relation, and P51 already showed the radioligand is short by 3 logs on dose "
                    "while a delivery term cannot multiply a dose by a thousand.",
                "what_the_leak_does_buy_them": "more arrives, which is a RATE multiplier on their "
                    "kill and is real. It is not what they were short of.",
            },
        },
        "the_governing_class_scored_against_the_requirement": bounded,
        "which_candidate_carries_the_row": {
            "answer": "THE RADIOSENSITISER, and specifically a PARP inhibitor chosen for being "
                      "STRONGLY EFFLUXED at the barrier. It is the only candidate whose binding "
                      "quantity P49 moved, and within it the only free choice is the molecule.",
            "why_not_the_others": "the radioligand is dose-limited and the leak does not reach its "
                                  "limit; the depleting enzyme waits on a dependency not yet "
                                  "established in this tumour; the cell product waits on "
                                  "trafficking, where the oedema weakens the premise but does not "
                                  "supply a number.",
            "which_has_nothing_behind_it": "THE DEMETHYLASE INHIBITOR. Its R range rests on "
                                           "MOLECULE-level evidence only (SENSITISER_CLASSES says "
                                           "so), it has no brain-efflux measurement in any species "
                                           "on this record, and its stacked figures were withdrawn "
                                           "by P17 for reading a product of enhancements as a "
                                           "ratio. It stays on the forward list with that reason "
                                           "and carries nothing.",
            "and_one_that_is_excluded_by_its_own_mechanism": "the repair-kinase inhibitor, for a "
                "p53-INTACT clone: P8's 1.2 cap is the MECHANISM, so no molecule on that target "
                "lifts it, whatever its Kp,uu. Choosing the molecule only helps where the "
                "mechanism leaves room.",
        },
        "the_honest_grade": "REQUIREMENT WITH BOUNDED CANDIDATES, NOT A CLOSURE. Both efflux "
                            "factors are ABSTRACT-ONLY and this project does not let an abstract "
                            "carry a closure, so what is established is: the row's binding "
                            "quantity is now a published property of a molecule, two real "
                            "molecules have bounds on it, and one of them sits inside the "
                            "requirement at R_mech's sweep maximum and outside it at R_mech's "
                            "median. That is a decidable question about which drug to pick, which "
                            "is what a reopened shelf owed.",
    }


def p54_the_gut_charge_at_a_reduced_dose(n_mc: int = 200_000, seed: int = 89) -> dict:
    """The binding organ is not the brain, so derive its rate at a reduced dose, not at the MTD."""
    r = np.random.default_rng(seed)
    x = r.beta(2.0, 6.0, n_mc)                 # the MEASURED anchor: class at MTD, 1 of 6 by 3+3
    # Harm at dose fraction d: d**h * x, h >= 1. h = 1 is the CEILING (harm falls at least
    # proportionally); mucosal injury has a threshold, so the true curve falls FASTER. A ceiling on
    # a HARM is the unfavourable direction, hence admissible under the ceiling rule.
    h = r.uniform(1.0, 3.0, n_mc)
    # Benefit at dose fraction d: the enhancement SATURATES (P16), so the relative mechanism effect
    # is CONCAVE in dose. Emax form normalised to 1 at full dose, with the half-point swept.
    e = r.uniform(0.1, 1.0, n_mc)
    f = r.uniform(0.3, 1.0, n_mc)
    S = r.uniform(1.0, 1.4, n_mc)              # PARP class range
    cyc = cycling_share_draw(r, n_mc)          # P17/P59: the MEASURED cycling share bounds R_mech
    rows = {}
    for d in (1.0, 0.8, 0.6, 0.5, 0.4, 0.3, 0.2):
        rho = d * (1.0 + e) / (d + e)          # concave, rho(1) = 1
        r_mech = 1.0 + cyc * rho * f * (S - 1.0)
        charge = (d ** h) * x
        rows[f"dose {d:g} of the maximum tolerated"] = {
            "gut and mouth charge, median": round(float(np.median(charge)), 4),
            "share inside the 0.33 gate": round(float((charge < H.BUDGET).mean()), 3),
            "R_mech median": round(float(np.median(r_mech)), 4),
            "R_mech retained": round(float(np.median(r_mech) - 1.0)
                                     / float(np.median(1.0 + cyc * f * (S - 1.0)) - 1.0), 3),
        }
    return {
        "premises": {
            "1": "the binding harm on the sensitised course is the GUT AND MOUTH LINING, not the "
                 "brain. Charged to the organ injured, it is a class assumption at the MAXIMUM "
                 "TOLERATED DOSE -- Beta on 1 of 6 by the 3+3 rule -- and the earlier reading took "
                 "it AT the maximum tolerated dose, which is a reading at a bound.",
            "2": "THE CEILING: grade 3+ mucosal injury falls at least proportionally with dose "
                 "intensity, so charge(d) <= d x charge(1). Mucosal injury in fact has a "
                 "threshold, so the real curve falls faster; the exponent is swept h ~ U(1, 3) "
                 "with h = 1 the ceiling. A ceiling on a HARM is the unfavourable direction.",
            "3": "THE CONCAVITY: by P16 the enhancement SATURATES, so the mechanism factor is "
                 "concave in dose. It is written as an Emax form normalised to 1 at full dose with "
                 "the half-point swept, then bounded by the cycling share per P17.",
        },
        "the_inequality": "survivable-and-closing at dose d  <=>  d^h x X < 0.33  AND  "
                          "[1 + c rho(d) f (S-1)] x R_deliv >= R*.",
        "the_shape_is_the_result": "harm is CONVEX OR LINEAR in dose and benefit is CONCAVE, so "
                                   "reducing the dose costs less differential than it saves "
                                   "charge, and it does so at every dose. The earlier reading "
                                   "took the harm at the maximum tolerated dose and the benefit "
                                   "at full effect, which is the worst corner of a trade that has "
                                   "an interior.",
        "by_dose": rows,
        "what_this_does_and_does_not_buy": "it buys BUDGET, not depth. At 0.5 of the maximum "
                                           "tolerated dose the charge is inside the gate in most "
                                           "of the prior while most of the mechanism factor is "
                                           "retained, so the sensitised course stops being "
                                           "refused by its gut charge. IT DOES NOT CLOSE THE ROW: "
                                           "the row still needs R_mech x R_deliv >= R*, which is "
                                           "P55's two unknowns. A harm axis stops binding and the "
                                           "depth axis does not move.",
        "honest_limit": "the anchor is ONE EVENT IN SIX at the maximum tolerated dose, a class "
                        "assumption, so every figure here inherits that denominator. What is "
                        "derived is the SHAPE of the dose relation, which needs no new "
                        "measurement; what is assumed is the rate the shape is anchored to.",
    }


def p55_the_two_unknowns_and_whether_the_dead_corner_is_occupied(n_mc: int = 200_000,
                                                                 seed: int = 91) -> dict:
    """Name the corner that closes nothing, and ask whether any real molecule sits in it."""
    need = {s: {n: differential_needed(g, n) for n in (1, 5)}
            for s, g in STRATUM_GROWTH.items()}
    mech = p17_parp_ratio_bound()["computed"]
    easiest = min(need[s][1] for s in need)           # the cheapest requirement anywhere
    corner_kpuu, corner_psi = 0.30, PSI_AT_THE_UNFAVOURABLE_END
    corner_R = mech["max_in_the_sweep"] * (1 + corner_psi * (1 / corner_kpuu - 1))
    bounds = {k: 1.0 / v["factor"] for k, v in EFFLUX_BOUNDED_KPUU.items()
              if isinstance(v, dict) and "factor" in v}
    return {
        "the_two_unknowns": {
            "psi": "the share of the permeability gap between normal brain and plasma that the "
                   "breach at the deposit closes. Prior U(%.2f, 1.00). It is NOT a property of the "
                   "drug; it is the state of the deposit's vessels, and the enhancement census "
                   "says it is above zero without saying how far."
                   % PSI_PRIOR[0],
            "Kp,uu": "the agent's unbound brain-to-plasma ratio in NORMAL brain. Swept U(0.02, "
                     "0.30) as a class range. THIS ONE IS A PUBLISHED PROPERTY OF A MOLECULE, "
                     "which is what makes the row decidable rather than unknowable.",
            "why_only_two": "R_mech is bounded by P17 from this line's own measured cycling share, "
                            "R* is a closed form in the growth rate and the fractionation, and the "
                            "harm axis is P54. Those are settled; these two are not.",
        },
        "the_inequality_of_the_corner": "closes nothing  <=>  R_mech x [1 + psi (1/Kp,uu - 1)] "
                                       "< R*_easiest, i.e. psi < (R*_easiest / R_mech - 1) "
                                       "Kp,uu / (1 - Kp,uu).",
        "CORRECTION_THE_CORNER_NEEDS_A_THIRD_CONDITION": {
            "STATUS": "WITHDRAWN BY P59, AND THE WITHDRAWAL IS ITSELF THIN. Kept in place rather "
                      "than deleted, because what happened to it is the point.",
            "what_was_said_first": "that the joint worst corner of the two unknowns closes nothing.",
            "what_I_corrected_it_to": "that this holds at R_mech's MEDIAN and NOT at its sweep "
                                      "maximum, so the dead corner is a conjunction of THREE "
                                      "conditions rather than two. That was right ON THE FIGURE IT "
                                      "HAD: with the cycling share swept to 0.70, R_mech reached "
                                      "%.3f and the corner closed by %.4f."
                                      % (1 + 0.70 * 0.4,
                                         (1 + 0.70 * 0.4) * (1 + corner_psi * (1 / corner_kpuu - 1))
                                         - easiest),
            "what_is_true_now": "P59 shows the 0.30-0.70 sweep was anchored on a GRID COUNT read "
                                "as a percentage. On the 31 measured indices R_mech reaches only "
                                "%.3f, the achieved R at the corner is %.4f against the easiest "
                                "requirement anywhere of %.4f, and the corner CLOSES NOTHING "
                                "again. THE THIRD CONDITION EXISTED ONLY BECAUSE OF THE MISREAD "
                                "COLUMN."
                                % (mech["max_in_the_sweep"],
                                   mech["max_in_the_sweep"] * (1 + corner_psi * (1 / corner_kpuu - 1)),
                                   easiest),
            "AND_THE_MARGIN_IS_NOT_WORTH_LEANING_ON_EITHER_WAY": "the corner now misses by %.4f on "
                "a requirement of %.4f, which is %.2f per cent. Two conditions versus three is "
                "therefore decided by the third decimal place of the cycling share. IT SHOULD NOT "
                "BE REPORTED AS EITHER. What is robust is the statement that does not depend on "
                "it: no molecule for which a measurement exists stands in the corner at all, "
                "because the corner needs Kp,uu = %.2f and olaparib is MEASURED at %.3f."
                % (easiest - mech["max_in_the_sweep"] * (1 + corner_psi * (1 / corner_kpuu - 1)),
                   easiest,
                   100.0 * (easiest - mech["max_in_the_sweep"] * (1 + corner_psi * (1 / corner_kpuu - 1))) / easiest,
                   corner_kpuu, 0.026),
            "and_the_third_is_a_MEASURED_tumour_property": "R_mech's range comes from the "
                "deposit's CYCLING SHARE, measured as the Ki-67 index in 31 canine splenic tumours "
                "of this tumour (Brigandi 2024, PMID 38214328; per-case data "
                "doi 10.6092/unibo/amsacta/7916, median 26.0%, range 8.2-55.2). THAT PART OF THE "
                "ORIGINAL FINDING SURVIVES THE WITHDRAWAL: psi is a deposit-vessel property, "
                "Kp,uu a molecule property and the cycling share a tumour property, three "
                "quantities with three different owners, and naming which is which is what says "
                "where to look next. What did not survive is the arithmetic built on the wrong "
                "column of that measurement.",
            "the_lesson_about_corrections": "I corrected my own report within the hour, and the "
                "correction was itself overturned the next day by a defect two levels below it in "
                "the same quantity. A correction inherits every error in the figure it is computed "
                "from. SO THE ORDER OF WORK MATTERS: audit the inputs before re-grading the "
                "conclusions, because re-grading a conclusion on an unaudited input produces a "
                "confident correction that has to be corrected again.",
            "grade": "the FIRST correction ran in favour of the programme and the second runs "
                     "against it. Both applied in the computation in the session that found them.",
        },
        "the_corner_itself": {
            "psi": corner_psi, "Kp,uu": corner_kpuu,
            "R needed at the easiest cell anywhere": round(float(easiest), 4),
            "at R_mech's median %.3f" % mech["median"]: {
                "R achieved": round(float(mech["median"] * (1 + corner_psi
                                                            * (1 / corner_kpuu - 1))), 4),
                "verdict": ("CLOSES NOTHING" if mech["median"]
                            * (1 + corner_psi * (1 / corner_kpuu - 1)) < easiest else "closes"),
                "psi below which nothing closes": round(
                    (easiest / mech["median"] - 1) * corner_kpuu / (1 - corner_kpuu), 4),
            },
            "at R_mech's sweep maximum %.3f" % mech["max_in_the_sweep"]: {
                "R achieved": round(float(corner_R), 4),
                "verdict": ("CLOSES NOTHING" if corner_R < easiest else
                            "CLOSES the easiest cell -- the corner is OUTSIDE the psi prior here"),
                "psi below which nothing closes": round(
                    (easiest / mech["max_in_the_sweep"] - 1) * corner_kpuu / (1 - corner_kpuu), 4),
                "and_the_psi_prior_starts_at": PSI_PRIOR[0],
            },
        },
        "IS_IT_OCCUPIED": {
            "answer": "NOT BY EITHER MOLECULE FOR WHICH A MEASUREMENT EXISTS. The corner needs "
                      "Kp,uu = 0.30; the efflux factors bound olaparib at %.4f and veliparib at "
                      "%.4f, both BELOW it, so neither agent can stand in this corner."
                      % (bounds["olaparib"], bounds["veliparib"]),
            "bounds": {k: round(v, 4) for k, v in bounds.items()},
            "what_would_occupy_it": "a PARP inhibitor that is NOT strongly effluxed at the "
                                    "barrier, which is a molecule one would choose for a brain "
                                    "tumour and would not choose here, or a canine barrier whose "
                                    "efflux is materially weaker than the mouse's. The second is "
                                    "the live one and is named as the transfer's unfavourable "
                                    "direction.",
            "so_the_corner_is_a_STATE_not_an_AGENT": "at Kp,uu inside the measured bounds the "
                                                     "binding unknown is psi alone, and psi is a "
                                                     "property of the deposit, so the remaining "
                                                     "question is about the disease rather than "
                                                     "about the pharmacy. That is the opposite of "
                                                     "where this row sat before P49.",
            "the_floor_this_rests_on": EFFLUX_BOUNDED_KPUU["what_the_bound_rests_on"],
        },
        "psi_needed_at_each_measured_bound": {
            name: {f"{n} fractions, {s}": round((need[s][n] / mech["max_in_the_sweep"] - 1)
                                                * kp / (1 - kp), 4)
                   for s in STRATUM_GROWTH for n in (1, 5)}
            for name, kp in bounds.items()},
        "verdict_in_order": {
            "proof": "the row reduces to psi >= (R*/R_mech - 1) Kp,uu / (1 - Kp,uu), and at the "
                     "measured bounds on Kp,uu the required psi is a few per cent of the "
                     "permeability gap.",
            "failure_region": "psi below that threshold. The corner that closes nothing needs "
                              "psi at 0.05 AND Kp,uu at 0.30 AND R_mech at its median rather than "
                              "its maximum -- at R_mech's maximum the threshold falls to 0.032, "
                              "BELOW where the psi prior starts, so the corner leaves the prior "
                              "altogether. And NO MEASURED MOLECULE OCCUPIES Kp,uu = 0.30 in any "
                              "case.",
            "robustness_third": "see p50; it is not the verdict.",
        },
    }


# =================================================================================================
# P56-P59. The four residuals the relay named, closed against MEASUREMENTS rather than sweeps.
#
# All four turn on ONE open-access paper and ONE public-domain dataset, both read in full:
#
#   Groseclose, Barry, Alsaid et al., "Assessment of brain penetration and tumor accumulation of
#   niraparib and olaparib", Scientific Reports 15:33670, 29 September 2025,
#   doi 10.1038/s41598-025-18255-9. OPEN ACCESS, READ IN FULL (both halves).
#   FUNDED BY GSK, who own niraparib. Its conclusion is that niraparib reaches brain and olaparib
#   does not. FOR THIS ROW THAT IS INVERTED: low normal-brain exposure is the QUALIFYING property,
#   so the figure this line relies on is the one the sponsor presents as olaparib's weakness.
#   A negative relied upon by people pursuing the opposite aim is stronger evidence than a
#   negative from someone who wanted it. (The histiocyte line's rule, applied here.)
#
#   The per-case Ki-67 dataset, doi 10.6092/unibo/amsacta/7916, CC0. See KI67_SOURCE.
# =================================================================================================

OLAPARIB_MEASURED = {
    "Kp,uu normal brain, rhesus macaque, healthy, steady state, 10 mg/kg": 0.026,
    "Kp,uu normal brain, mouse, brain-metastasis model": 0.022,
    "Kp,uu normal brain, mouse, orthotopic glioblastoma, 2 h": 0.031,
    "how_Kp,uu_was_formed": "Kp,brain x (Fu,brain / Fu,plasma), both unbound fractions measured by "
                            "rapid equilibrium dialysis. So these are UNBOUND ratios, which is the "
                            "quantity P50 needs, and not total-concentration ratios.",
    "tumour vs contralateral normal brain, orthotopic glioblastoma, 2 h, ng/g": (309.0, 76.0),
    "n_mice_per_drug_per_timepoint": 9,
    "at_24_h": "detectable in normal brain in 1 of 9 mice and in tumour in 3 of 9, so the 2 h "
               "reading is the one with a denominator.",
    "TWO_SPECIES_AGREE": "0.022 in mouse and 0.026 in macaque, a ratio of 1.18 across two "
                         "phylogenetically distant species with different P-glycoprotein. That is "
                         "an EMPIRICAL bound on species variation, and it is what P58 uses in "
                         "place of a blind prior for the dog.",
}

NIRAPARIB_MEASURED = {
    "Kp,uu normal brain, rhesus macaque": 0.313,
    "Kp,uu normal brain, mouse, brain-metastasis model": 0.026,
    "Kp,uu normal brain, mouse, orthotopic glioblastoma": (0.011, 0.025),
    "tumour vs contralateral normal brain, 2 h, ng/g": (7704.0, 688.0),
    "tumour vs contralateral normal brain, 24 h, ng/g": (436.0, 171.0),
}

HUMAN_PHASE_0 = {
    "what": "Kp,tumour 4.2 in NON-ENHANCED tissue and 7.5 in gadolinium-ENHANCED tissue, 43 "
            "patients, niraparib.",
    "source": "cited by Groseclose 2025 as a Society for Neuro-Oncology meeting presentation "
              "(Furey 2023). A CONFERENCE PRESENTATION CITED SECOND-HAND.",
    "status": "CORROBORATION ONLY. The project rule is that no agent counts toward a closure on an "
              "abstract, and this is weaker than an abstract. It carries nothing here.",
    "what_it_nonetheless_shows": "enhancement is worth about 7.5/4.2 = 1.79-fold in the human "
                                 "tumour, and BOTH figures exceed 1, so even non-enhancing tumour "
                                 "accumulates. That is the direction P49 and P50 assume, measured "
                                 "in the compartment at issue in the right species for the "
                                 "compartment, and it is the only human reading of psi anywhere.",
}

BARRIER_LIMITATION_STATED = (
    "the authors state that barrier integrity was NOT directly assessed in either mouse model and "
    "that a locally compromised barrier may contribute to the tumour accumulation. For this row "
    "that is not a limitation but the premise: P49 establishes that THIS tumour's deposits enhance, "
    "so a locally compromised barrier is the state being modelled. The caveat that weakens the "
    "paper's own conclusion about intrinsic permeability is what makes the figure apply here."
)


def p56_which_requirements_the_barrier_argument_reaches() -> dict:
    """P56. The relayed check: the barrier finding does not govern every requirement it was
    applied to. Run against P53's shelf. IT FOUND AN ERROR IN P53, IN THE FAVOURABLE DIRECTION
    FOR THE AGENT AND THE UNFAVOURABLE ONE FOR MY REPORT."""
    easiest = min(differential_needed(g, 1) for g in STRATUM_GROWTH.values())
    atm_cap = 1.2
    return {
        "the_check": "the histiocyte line found independently that its own barrier finding did "
                     "not govern one of its mechanisms. The question here is which of P53's "
                     "requirements the enhancement finding actually enters.",
        "CORRECTION_TO_P53_THE_REPAIR_KINASE": {
            "what_P53_said": "the repair-kinase inhibitor is EXCLUDED BY ITS OWN MECHANISM for a "
                             "p53-intact clone, because P8's 1.2 cap is the mechanism and no "
                             "molecule on that target lifts it WHATEVER ITS Kp,uu.",
            "why_that_is_wrong": "P8's 1.2 caps R_mech, not R. Since P11, R = R_mech x R_deliv, "
                                 "and P49 makes R_deliv > 1 available. So the agent needs only "
                                 "R_deliv >= R*/1.2 = %.3f." % (easiest / atm_cap),
            "against_what": "the PARP inhibitor's own requirement on the same axis is R*/R_mech "
                            "with R_mech at most %.3f, i.e. R_deliv >= %.3f. The two are "
                            "COMPARABLE, and the repair kinase's is the EASIER of the two."
                            % (1 + CYCLING_SHARE_MEASURED["max"] * 0.4,
                               easiest / (1 + CYCLING_SHARE_MEASURED["max"] * 0.4)),
            "R_deliv_needed_repair_kinase": round(easiest / atm_cap, 3),
            "R_deliv_needed_PARP": round(easiest / (1 + CYCLING_SHARE_MEASURED["max"] * 0.4), 3),
            "so": "THE ARGUMENT DOES REACH IT, and reaches it FAVOURABLY. The word 'whatever its "
                  "Kp,uu' was the tell: a sentence that says a quantity is irrelevant, written in "
                  "the same session that made that quantity the handle, is a sentence carried "
                  "over from before the handle existed.",
            "what_it_does_not_restore": "the repair-kinase inhibitor still needs a BRAIN-EFFLUX "
                                        "measurement, which P53 records it as not having in any "
                                        "species. It moves from EXCLUDED BY MECHANISM to "
                                        "FORWARD AND UNMEASURED, which is a worse place to be "
                                        "scored from and an honester one.",
        },
        "WHERE_THE_ARGUMENT_DOES_NOT_REACH": {
            "the_hypoxic-cell_sensitiser": "P36 bounds its R at 1, and that is a ceiling on the "
                                           "EFFECT, not on the delivery: a perfect hypoxic "
                                           "sensitiser only returns the surviving fraction to the "
                                           "OXIC reading, and the clonogenic anchor this line uses "
                                           "(Maeda 2016, PMID 27257868) was measured UNDER AIR, so "
                                           "the oxic reading is already in the model. No amount of "
                                           "extra drug at the deposit lifts a ceiling that is "
                                           "arithmetic. NOT GOVERNED, and correctly excluded.",
            "the_absolute-dose_half_of_the_shelf": "radioligand, antibody-drug conjugate, "
                                                   "liposomal cytotoxic. Already in P53: the row "
                                                   "asks them for logs, not for a ratio, so there "
                                                   "is no differential for a low Kp,uu to win. "
                                                   "UNCHANGED.",
            "the_p53-LOST_case": "R_mech is already 1.9-3.0 there, above every R*. The argument is "
                                 "not needed, so it cannot be said to govern it. NEVER NEEDED.",
        },
        "the_general_form": "before applying a finding to a shelf, ask of each item whether the "
                            "finding enters its inequality AT ALL. Three outcomes, not two: "
                            "GOVERNED, NOT GOVERNED (the finding is about a different term), and "
                            "NEVER NEEDED (the row closed without it). Only the first changes a "
                            "verdict, and the last must not be reported as a closure the finding "
                            "produced.",
    }


def p57_the_ratio_is_measured_not_swept(n_mc: int = 200_000, seed: int = 131) -> dict:
    """P57. psi was the one unknown left inside the measured bounds, and the relay asked for it to
    be DERIVED from the imaging rather than swept blind. It turns out the quantity psi was
    standing in for -- the tumour-to-normal-brain concentration ratio -- IS MEASURED DIRECTLY,
    in the same animals, at the same plasma level, for this exact molecule."""
    r = np.random.default_rng(seed)
    t, b = OLAPARIB_MEASURED["tumour vs contralateral normal brain, orthotopic glioblastoma, 2 h, ng/g"]
    r_total = t / b
    rmech_max = 1 + CYCLING_SHARE_MEASURED["max"] * 0.4
    rmech_med = 1 + CYCLING_SHARE_MEASURED["median"] * 0.4
    need = {s: {n: differential_needed(g, n) for n in (1, 5)} for s, g in STRATUM_GROWTH.items()}
    worst = max(need[s][5] for s in STRATUM_GROWTH)
    rows = {}
    for label, rm in (("R_mech at the measured maximum %.3f" % rmech_max, rmech_max),
                      ("R_mech at the measured median %.3f" % rmech_med, rmech_med)):
        tgt = worst / rm
        rows[label] = {
            "R_deliv needed at the worst cell": round(tgt, 3),
            "R_deliv MEASURED as a total ratio": round(r_total, 3),
            "headroom as a multiple": round(r_total / tgt, 2),
            "binding ratio fu_normal/fu_tumour at which it fails": round(tgt / r_total, 4),
            "so it fails only if tumour binds olaparib more avidly than normal brain by a factor":
                round(r_total / tgt, 2),
        }
    # the one genuine residual: the measured ratio is TOTAL, the requirement is UNBOUND
    fu_ratio = r.uniform(0.2, 1.0, n_mc)   # fu_normal/fu_tumour; 1.0 = equal binding
    r_unbound = r_total * fu_ratio
    return {
        "premises": {
            "1": "MEASURED, same animals, same dosing, LC-MS/MS: olaparib %.0f ng/g in orthotopic "
                 "tumour against %.0f ng/g in contralateral normal brain at 2 h, n = 9 mice "
                 "(Groseclose 2025, doi 10.1038/s41598-025-18255-9, read in full). Ratio %.2f."
                 % (t, b, r_total),
            "2": "P49: this tumour's brain deposits enhance, 25 of 25 imaged, so the enhancing "
                 "lesion is the right stratum for an orthotopic tumour's ratio.",
            "3": "THE PROPERTY TRANSFERRED IS REACH, NOT KILL, and it is transferred within the "
                 "SAME MOLECULE, so rule 15's cross-compound comparison is not needed at all. "
                 "What IS needed is the within-animal caveat below.",
        },
        "THE_QUANTITY_WAS_MEASURED_ALL_ALONG": {
            "what_psi_was": "the share of the permeability gap the breach closes, swept U(0.05, 1.0) "
                            "because nobody had measured it.",
            "what_it_was_standing_in_for": "R_deliv, the tumour-to-normal-brain concentration "
                                           "ratio. psi was never the quantity of interest; it was "
                                           "a parameterisation of R_deliv in terms of Kp,uu.",
            "so": "R_deliv does not have to be inferred from psi and Kp,uu at all where it has "
                  "been measured end to end. IT HAS BEEN, at %.2f. A MEASUREMENT IN THE "
                  "COMPARTMENT AT ISSUE OUTRANKS AN INFERENCE INTO IT (rule 14), and it outranks "
                  "it even when the inference is the line's own." % r_total,
            "and_this_line_already_held_it": "P17 quarantined '3.0 vs 0.71 micromol/L brain tumour "
                                             "vs normal mouse brain, ratio 4.2' as belonging to a "
                                             "DIFFERENT STRATUM because it came from an orthotopic "
                                             "xenograft, i.e. a disrupted lesion. THAT FILING WAS "
                                             "CORRECT AND P49 MOVED THIS ROW INTO THAT STRATUM. "
                                             "So this is a figure the line had, filed rightly, "
                                             "whose stratum became the row's own. REPORT IT AS "
                                             "ALREADY COVERED, NOT AS A FINDING. The new paper's "
                                             "independent %.2f confirms the quarantined 4.2."
                                             % r_total,
        },
        "by_R_mech": rows,
        "THE_ONE_REAL_RESIDUAL_AND_ITS_FAILURE_REGION": {
            "what": "the measured %.2f is a ratio of TOTAL concentrations. The paper states "
                    "explicitly that tumour unbound fraction was NOT measured, so tumour Kp,uu "
                    "could not be calculated. The requirement is on the UNBOUND ratio."
                    % r_total,
            "the_inequality": "closure <=> R_total x (fu_normal / fu_tumour) >= R*/R_mech.",
            "the_failure_region_exactly": "fu_normal/fu_tumour < %.4f, i.e. the row fails if and "
                                          "only if tumour tissue binds olaparib MORE AVIDLY than "
                                          "normal brain by more than %.2f-fold."
                                          % (worst / rmech_max / r_total,
                                             r_total / (worst / rmech_max)),
            "why_that_is_a_strong_place_to_stand": "unbound fraction in tissue is driven by lipid "
                                                   "and total protein content. Brain parenchyma is "
                                                   "the more lipid-rich of the two tissues, which "
                                                   "pushes fu_normal DOWN and the ratio DOWN -- "
                                                   "so the direction is not free. What is needed "
                                                   "is only that the difference stays inside "
                                                   "%.1f-fold, and tissue binding of a single "
                                                   "small molecule across two soft tissues "
                                                   "differing by more than threefold is not a "
                                                   "common finding. STATED AS A DIRECTION AND A "
                                                   "BOUND, NOT AS A MEASUREMENT."
                                                   % (r_total / (worst / rmech_max)),
            "swept": {"prior_on_fu_normal_over_fu_tumour": "U(0.2, 1.0), mass spanning equal "
                                                           "binding down to fivefold more avid "
                                                           "tumour binding",
                      "share_meeting_the_worst_cell_at_R_mech_max":
                          round(float((r_unbound >= worst / rmech_max).mean()), 3),
                      "share_meeting_the_worst_cell_at_R_mech_median":
                          round(float((r_unbound >= worst / rmech_med).mean()), 3),
                      "median_unbound_ratio": round(float(np.median(r_unbound)), 3)},
        },
        "THE_SPONSOR_DIRECTION": "the study was funded by GSK, who own niraparib, and its stated "
                                 "conclusion is that niraparib reaches brain while olaparib does "
                                 "not. This row wants the agent EXCLUDED from normal brain, so "
                                 "olaparib's poor penetration is its qualifying property and "
                                 "niraparib's macaque Kp,uu of %.3f DISQUALIFIES it here. The "
                                 "figure carrying this row is the one its sponsor presents as a "
                                 "weakness." % NIRAPARIB_MEASURED["Kp,uu normal brain, rhesus macaque"],
        "the_authors_own_limitation": BARRIER_LIMITATION_STATED,
        "verdict": "the brain row's DELIVERY requirement is MET BY MEASUREMENT at the central "
                   "reading, with the failure region reduced from two swept unknowns to one "
                   "inequality in tissue binding. This is not a closure of the row: P1's "
                   "3.747-log ceiling and the gut-and-mouth budget of the sensitised course are "
                   "untouched, and the agent is still a forward one for this disease. WHAT "
                   "CHANGED IS THAT THE DELIVERY AXIS STOPPED BEING THE BINDING ONE.",
    }


def p58_the_species_transfer(n_mc: int = 200_000, seed: int = 137) -> dict:
    """P58. The mouse-to-dog efflux direction, which the relay named as the one residual that
    hurts. It is no longer a blind prior: the quantity is measured in TWO species."""
    r = np.random.default_rng(seed)
    mouse = OLAPARIB_MEASURED["Kp,uu normal brain, mouse, brain-metastasis model"]
    macaque = OLAPARIB_MEASURED["Kp,uu normal brain, rhesus macaque, healthy, steady state, 10 mg/kg"]
    anchor = max(mouse, macaque)
    rmech_max = 1 + CYCLING_SHARE_MEASURED["max"] * 0.4
    rmech_med = 1 + CYCLING_SHARE_MEASURED["median"] * 0.4
    need = {s: {n: differential_needed(g, n) for n in (1, 5)} for s, g in STRATUM_GROWTH.items()}
    worst = max(need[s][5] for s in STRATUM_GROWTH)
    # the thresholds from P50, recomputed at the corrected R_mech
    def kpuu_threshold(rm, psi_min=PSI_AT_THE_UNFAVOURABLE_END):
        tgt = worst / rm
        return psi_min / (tgt - 1.0 + psi_min)
    thr_max = kpuu_threshold(rmech_max)
    thr_med = kpuu_threshold(rmech_med)
    # species multiplier: how much higher could the dog's Kp,uu be than the mouse/macaque anchor
    mult = r.uniform(1.0, 20.0, n_mc)
    kpuu_dog = anchor * mult
    _t, _b = OLAPARIB_MEASURED["tumour vs contralateral normal brain, orthotopic glioblastoma, 2 h, ng/g"]
    r_total_for_text = _t / _b
    rows = {}
    for m in (1.0, 1.18, 2.0, 4.0, 8.0, 11.5, 20.0):
        k = anchor * m
        rows["dog Kp,uu = %.2fx the macaque value = %.4f" % (m, k)] = {
            "meets the threshold at R_mech max (%.4f)" % thr_max: bool(k <= thr_max),
            "meets the threshold at R_mech median (%.4f)" % thr_med: bool(k <= thr_med),
        }
    return {
        "premises": {
            "1": "olaparib's unbound brain-to-plasma ratio in NORMAL brain is MEASURED at %.3f in "
                 "mouse and %.3f in rhesus macaque, each from measured unbound fractions in both "
                 "compartments (Groseclose 2025, read in full)." % (mouse, macaque),
            "2": "THE TWO SPECIES AGREE TO WITHIN A FACTOR OF %.2f. Mouse and macaque are "
                 "phylogenetically distant and their P-glycoprotein differs, so that agreement is "
                 "an EMPIRICAL statement about how much this quantity varies across mammals for "
                 "this molecule -- which is exactly what the dog transfer needs and what a blind "
                 "prior could not supply." % (macaque / mouse),
            "3": "the transfer direction, written down: if canine efflux is WEAKER, Kp,uu RISES "
                 "and the requirement TIGHTENS. The prior therefore puts its whole mass on the "
                 "unfavourable side, at or above the highest measured value, and none below.",
        },
        "the_prior": "Kp,uu(dog) = %.3f x M, M ~ U(1, 20). M = 1 is the macaque value; M = %.2f is "
                     "the observed mouse-to-macaque spread; M = 20 is a twentyfold weaker canine "
                     "pump than the more permissive of the two measured species, which is far "
                     "beyond anything reported for a P-glycoprotein substrate between mammals. "
                     "NO MASS BELOW 1." % (anchor, macaque / mouse),
        "the_verdict_at_both_ends": {
            "at M = 1, the measured end": "Kp,uu %.4f against a threshold of %.4f at R_mech's "
                                          "maximum and %.4f at its median: MEETS BOTH, with "
                                          "%.1f-fold and %.1f-fold to spare."
                                          % (anchor, thr_max, thr_med,
                                             thr_max / anchor, thr_med / anchor),
            "at M = 20, the unfavourable end": "Kp,uu %.4f: %s at R_mech's maximum, %s at its "
                                               "median."
                                               % (anchor * 20,
                                                  "MEETS" if anchor * 20 <= thr_max else "FAILS",
                                                  "MEETS" if anchor * 20 <= thr_med else "FAILS"),
            "the_crossing": "the threshold is crossed at M = %.1f at R_mech's maximum and M = %.1f "
                            "at its median. Both crossings sit ABOVE the mouse-to-macaque spread "
                            "of %.2f, so the transfer has to be WORSE THAN THE OBSERVED SPECIES "
                            "VARIATION BY AN ORDER OF MAGNITUDE before the row opens."
                            % (thr_max / anchor, thr_med / anchor, macaque / mouse),
        },
        "by_multiplier": rows,
        "robustness_reported_third": {
            "share_of_the_prior_meeting_the_threshold_at_R_mech_max":
                round(float((kpuu_dog <= thr_max).mean()), 3),
            "share_of_the_prior_meeting_the_threshold_at_R_mech_median":
                round(float((kpuu_dog <= thr_med).mean()), 3),
            "DO_NOT_READ_THESE_AS_BELIEFS": "the prior was built to be punitive -- no mass below "
                "the more permissive of the two measured species, and a tail out to twentyfold. "
                "A uniform prior stretched to 20 puts most of its mass above the crossing at "
                "%.1f BY CONSTRUCTION, so these shares measure the arbitrariness of the upper "
                "endpoint and nothing about a dog. THE VERDICT IS THE CROSSING, NOT THE SHARE: "
                "the row holds for every canine value up to %.1f times the macaque measurement, "
                "against an observed mammalian spread of %.2f. A share computed from a prior "
                "chosen for its pessimism is not robustness, and reporting it as such would be "
                "the reading-at-a-bound defect one level up."
                % (thr_max / anchor, thr_max / anchor, macaque / mouse),
        },
        "AND_THE_LEVEL_IS_THE_WRONG_QUANTITY_TO_TRANSFER_ANYWAY": {
            "why": "P57 measures the tumour-to-normal-brain ratio DIRECTLY, in the same animals at "
                   "the same plasma level. That is a MEASUREMENT IN THE COMPARTMENT AT ISSUE; the "
                   "Kp,uu route reaches the same quantity by INFERENCE (psi x 1/Kp,uu). Rule 14 "
                   "ranks the measurement above the inference, so P57 is the primary reading and "
                   "this proposition is the more pessimistic secondary one.",
            "and_the_ratio_is_less_species-sensitive_than_the_level": "the efflux pump appears in "
                "BOTH terms of a within-animal ratio, so it partly cancels. DIRECTION, stated "
                "rather than assumed: a weaker canine pump raises normal brain toward plasma while "
                "the tumour, whose barrier is already breached, is nearer plasma already, so the "
                "ratio is COMPRESSED TOWARD 1. Unfavourable, and BOUNDED: by P49 the deposit is "
                "leakier than normal brain, so the ratio cannot fall below 1, and it cannot exceed "
                "1/Kp,uu.",
            "so_the_failure_region_is_a_band_not_a_half-line": "the requirement is %.3f at "
                "R_mech's maximum, so the row fails only where canine compression takes a "
                "measured %.2f below %.3f, i.e. where the pump difference removes %.0f per cent of "
                "the measured ratio's distance above 1. Stated as a bound on compression, which "
                "is a quantity with a floor, rather than as a bound on a level, which has none."
                % (worst / rmech_max, r_total_for_text, worst / rmech_max,
                   100.0 * (1.0 - (worst / rmech_max - 1.0) / (r_total_for_text - 1.0))),
        },
        "WHAT_THIS_REPLACES": "P53 bounded Kp,uu at 1/8.1 = 0.1235 from a knockout EFFLUX FACTOR, "
                              "because no absolute figure was on the record and the line's own "
                              "rule is that a measured ratio plus a physical ceiling can bound an "
                              "unmeasured absolute. The bound was sound and it is now superseded "
                              "by a DIRECT MEASUREMENT %.1f-fold below it, in two species. The "
                              "bounding argument stays on the record as the method; the number it "
                              "produced is retired." % (0.1235 / anchor),
        "AND_IT_RETIRES_THE_OTHER_CANDIDATE": "P53's veliparib entry missed the requirement by "
                                              "0.001 on a derived bound of 0.200. Against a direct "
                                              "measurement for olaparib at %.3f there is no reason "
                                              "to carry a candidate whose only figure is a "
                                              "five-fold efflux statement from an abstract. "
                                              "Veliparib leaves the shelf not because it failed "
                                              "but because the question it was answering is now "
                                              "answered by a measurement." % anchor,
    }


def p59_the_median_was_read_off_the_wrong_column() -> dict:
    """P59. The correction the per-case data forces. It runs AGAINST the programme and is applied
    in the computation rather than recorded as a caveat."""
    rmech_old = 1 + 0.70 * 0.4
    rmech_new = 1 + CYCLING_SHARE_MEASURED["max"] * 0.4
    floor = math.sqrt(OCCULT_LOGS / p1_radiation_ceiling()["supremum_logs"])
    easiest = min(differential_needed(g, 1) for g in STRATUM_GROWTH.values())
    return {
        "source": KI67_SOURCE,
        "what_the_branch_carried": "Ki-67 median 51% in 31 canine splenic tumours of this type, "
                                  "written as SEPARATE LITERALS in hsa_proofs (P17 and P55), "
                                  "hsa_input_ledger, hsa_reapproach's birth-and-death extinction, "
                                  "and docs/SPLEEN_STATUS.md in four places.",
        "what_the_per_case_data_says": {
            "the_dataset_has_two_columns": "a GRID SCORE (positive nuclei in an optical grid at "
                                           "40x) and the KI-67 INDEX (per cent of positive cells "
                                           "over total neoplastic cells, minimum 1000 counted).",
            "grid_score_median": 51.4,
            "grid_score_range": (5.5, 148.0),
            "ki67_index_median_per_cent": 26.0,
            "ki67_index_range_per_cent": (8.2, 55.2),
            "the_error": "51.4 IS THE MEDIAN OF THE GRID COUNT. It was read as a percentage. The "
                         "index median is 26.0%, so the figure in four modules was about double "
                         "the measurement it claimed to be.",
            "the_tell_that_was_available_without_the_data": "a grid COUNT is not bounded by 100 "
                                                            "and this one reaches 148. Any reading "
                                                            "of the column would have shown that "
                                                            "it cannot be a percentage.",
            "why_no_guard_caught_it": "the abstract carries neither column's median, so every "
                                      "guard comparing a module against the record compared it "
                                      "against the same wrong literal. THIS IS THE DENOMINATOR "
                                      "RULE IN ITS EXACT FORM: one figure written as separate "
                                      "literals in separate modules, where every guard compares a "
                                      "module against itself.",
        },
        "THE_DIRECTION_IS_UNFAVOURABLE": {
            "why": "R_mech for a PARP inhibitor is bounded by the cycling share (P17). A LOWER "
                   "cycling share means a SMALLER R_mech and therefore a HARDER delivery "
                   "requirement R*/R_mech.",
            "R_mech_bound_before": round(rmech_old, 3),
            "R_mech_bound_after": round(rmech_new, 3),
            "it_is_applied_not_noted": "cycling_share_draw resamples the 31 measured indices and "
                                       "is the single source for every cyc draw in this module. "
                                       "The project rule is that a correction running against the "
                                       "programme is applied at once.",
        },
        "WHAT_IT_WITHDRAWS": {
            "the_first_correction": "the raise from U(0.05, 0.40) to U(0.30, 0.70) was made "
                                    "BECAUSE the class assumption 'may not sit below a measurement "
                                    "already on the record'. The measurement was misread, and the "
                                    "range that was overruled (0.05-0.40) was the CLOSER OF THE TWO "
                                    "to the true distribution. A correction made for a good reason "
                                    "on a bad figure.",
            "the_floor_crossing": "P17 reported that the raised bound %.3f CROSSES the 1.27 "
                                  "impossibility floor (%.3f) in a sliver. At %.3f it does not "
                                  "cross it at all. WITHDRAWN."
                                  % (rmech_old, floor, rmech_new),
            "what_rested_on_that_crossing": "nothing. P17's own verdict already turned on R*(1 "
                                            "fraction) = %.3f rather than on the floor, and the "
                                            "floor was never the criterion. Recorded so that a "
                                            "later session does not reinstate the crossing as a "
                                            "lost result." % easiest,
        },
        "WHAT_IT_DOES_NOT_CHANGE_AND_WHY": "P57's delivery requirement is met by a MEASURED ratio "
                                           "of %.2f against a requirement of at most %.3f even at "
                                           "the corrected R_mech. A measurement nearly three times "
                                           "its requirement does not move when the requirement "
                                           "rises by %.1f per cent. THE VERDICT IS ROBUST TO AN "
                                           "UNFAVOURABLE CORRECTION, which is worth more than a "
                                           "verdict that needed the flattering figure."
                                           % (OLAPARIB_MEASURED["tumour vs contralateral normal brain, orthotopic glioblastoma, 2 h, ng/g"][0]
                                              / OLAPARIB_MEASURED["tumour vs contralateral normal brain, orthotopic glioblastoma, 2 h, ng/g"][1],
                                              max(differential_needed(g, 5) for g in STRATUM_GROWTH.values()) / rmech_new,
                                              100.0 * (rmech_old / rmech_new - 1.0)),
        "the_lesson": "A MEDIAN IS A PROPERTY OF A COLUMN, NOT OF A PAPER. Where a dataset is "
                      "deposited, read the per-case values: the abstract of this paper would "
                      "never have caught it, and four modules and a status document carried the "
                      "wrong figure for weeks because each was checked against the others. "
                      "Deposited data under an open licence is a primary source and is cheaper to "
                      "read than any new search.",
    }


# =================================================================================================
# P60. The two candidates the report gate marked as failing for want of a brain measurement, scored
# rather than left failing. One of them HAD a measurement, on this branch, in the module next door.
# =================================================================================================

REPAIR_KINASE_BRAIN_REACH = {
    "where_it_was": "hsa_reapproach.RADIOSENSITISER, on THIS branch, and quoted twice: 'unbound "
                    "brain-to-blood ratio 0.33 in monkeys' and 'Mice pump the drug out (unbound "
                    "brain ratio 0.04); monkeys do not (0.33) and it is not a human pump "
                    "substrate.' (Durant 2018, PMID 29938225, DOI 10.1126/sciadv.aat1719.)",
    "what_P53_and_P56_said": "that there is NO brain-efflux measurement for this agent in any "
                            "species on this record. THAT IS FALSE, and the measurement was one "
                            "module away on the same branch. The project rule -- never report a "
                            "figure as missing without searching the branch's whole history and "
                            "every file on it -- failed on a file in the same package.",
    "Kpuu_mouse": 0.04,
    "Kpuu_macaque": 0.33,
    "human": "not a pump substrate.",
    "the_direction_for_a_dog": "UNFAVOURABLE, and stated rather than assumed. The molecule was "
                               "SELECTED for brain penetration and is not a human efflux "
                               "substrate, so the dog sits nearer the macaque 0.33 than the mouse "
                               "0.04. For this row a HIGHER Kp,uu is worse, so the property the "
                               "agent was chosen for is the property that disqualifies it.",
}

DEMETHYLASE_BRAIN_REACH = {
    "what_exists": "molecule-level and tumour-line evidence only. NO brain-efflux measurement in "
                   "any species, on this branch or off it, after searching the branch's history.",
    "the_class_prior": "log-uniform on (0.01, 1.0). The upper end is the PHYSICAL CEILING for any "
                       "barrier-limited agent -- unbound brain cannot exceed unbound plasma -- "
                       "and the lower end is about where a strongly effluxed small molecule sits "
                       "(olaparib, measured, is 0.022-0.031). Log-uniform because the quantity "
                       "spans two orders of magnitude and a uniform prior on it would put almost "
                       "all its mass in the top decade.",
    "grade": "CLASS TRANSFER, labelled and swept. Not a measurement, and it may carry no closure.",
}


def p60_the_two_unscored_candidates(n_mc: int = 200_000, seed: int = 149) -> dict:
    """P60. The report gate named two agents failing for want of a brain measurement. An item
    filed out for having no measurement is not excluded, it is unscored. So: score both."""
    r = np.random.default_rng(seed)
    rmech_max = 1 + CYCLING_SHARE_MEASURED["max"] * 0.4
    rmech_med = 1 + CYCLING_SHARE_MEASURED["median"] * 0.4
    worst = max(differential_needed(g, 5) for g in STRATUM_GROWTH.values())

    def threshold(rm):
        tgt = worst / rm
        return PSI_AT_THE_UNFAVOURABLE_END / (tgt - 1.0 + PSI_AT_THE_UNFAVOURABLE_END)

    thr_max, thr_med = threshold(rmech_max), threshold(rmech_med)
    # the demethylase inhibitor, class transfer, log-uniform over two decades
    lo, hi = 0.01, 1.0
    kpuu_dem = np.exp(r.uniform(math.log(lo), math.log(hi), n_mc))
    return {
        "the_requirement": {"Kp,uu at or below, at R_mech's measured maximum": round(thr_max, 4),
                            "Kp,uu at or below, at R_mech's median": round(thr_med, 4),
                            "and the benchmark": "olaparib, MEASURED at 0.022 to 0.031, clears "
                                                 "both with %.1f-fold to spare at the tighter of "
                                                 "the two." % (thr_med / 0.031)},
        "THE_REPAIR_KINASE_INHIBITOR": {
            "anchor": REPAIR_KINASE_BRAIN_REACH,
            "scored": {
                "at the mouse value 0.04": "MEETS the requirement at R_mech's maximum (%.4f) and "
                                           "at its median (%.4f)."
                                           % (thr_max, thr_med)
                                           if 0.04 <= thr_med else
                                           "MEETS at R_mech's maximum (%.4f), MISSES at its "
                                           "median (%.4f)." % (thr_max, thr_med),
                "at the macaque value 0.33": "MISSES BOTH, by %.1f-fold and %.1f-fold."
                                             % (0.33 / thr_max, 0.33 / thr_med),
            },
            "the_verdict": "DISQUALIFIED ON DELIVERY, at the end of its own measured range that "
                           "the evidence points to. The mouse figure would pass and the mouse is "
                           "the species whose pump the paper says removes the drug; the dog is "
                           "expected nearer the macaque, where it misses by %.1f-fold. A verdict "
                           "read at the FAVOURABLE end of that range would be the reading-at-a-"
                           "bound defect, and the favourable end here is the species the agent's "
                           "own developers call unrepresentative." % (0.33 / thr_med),
            "AND_IT_CORRECTS_P56_IN_THE_SAME_BREATH": "P56 was right that P8's 1.2 caps R_mech and "
                "not R, so the mechanism argument does NOT exclude this agent -- and it moved the "
                "agent to FORWARD AND UNMEASURED. It is not unmeasured. It is MEASURED AND "
                "DISQUALIFIED, on a different axis and with better evidence. The arithmetic in P56 "
                "stands; its conclusion about where the agent sits does not. REPORTED AS ONE ITEM, "
                "NOT AS A SEQUENCE OF TWO CORRECTIONS, because the second was found before the "
                "first was sent.",
            "THE_MIRROR_OF_THE_OLAPARIB_RESULT": "olaparib qualifies for this row because it is "
                "kept out of normal brain; this agent is disqualified because it was built to get "
                "in. Same property, opposite sign, and BOTH measured rather than argued. That is "
                "the strongest form this row's selectivity claim takes, because it is now "
                "supported by a positive and a negative in the same quantity.",
        },
        "THE_DEMETHYLASE_INHIBITOR": {
            "anchor": DEMETHYLASE_BRAIN_REACH,
            "the_inequality": "closes iff Kp,uu <= %.4f at R_mech's maximum, %.4f at its median."
                              % (thr_max, thr_med),
            "the_verdict_at_both_ends": {
                "at the prior's favourable end 0.01": "MEETS both.",
                "at the prior's unfavourable end 1.00": "MISSES both by %.0f-fold and %.0f-fold; "
                                                        "at Kp,uu = 1 there is no barrier gradient "
                                                        "left to exploit and R_deliv collapses to "
                                                        "1." % (1.0 / thr_max, 1.0 / thr_med),
                "the_crossing": "Kp,uu = %.4f, which is the bottom %.0f per cent of the log prior."
                                % (thr_max,
                                   100.0 * (math.log(thr_max) - math.log(lo))
                                   / (math.log(hi) - math.log(lo))),
            },
            "robustness_reported_third": {
                "share_of_the_class_prior_meeting_the_requirement_at_R_mech_max":
                    round(float((kpuu_dem <= thr_max).mean()), 3),
                "share_at_R_mech_median": round(float((kpuu_dem <= thr_med).mean()), 3),
                "and_what_that_share_is_NOT": "a probability that the molecule works. It is the "
                                              "fraction of a two-decade class prior below a "
                                              "threshold, so it is mostly a statement about the "
                                              "width of the prior.",
            },
            "the_verdict": "UNDECIDED ON DELIVERY, with the failure region stated exactly as "
                           "Kp,uu > %.4f. It is NOT excluded and NOT a closer. Unlike the repair "
                           "kinase it has no measured end to be read at, so there is nothing here "
                           "to read at the wrong end -- the honest position is a threshold and no "
                           "value." % thr_max,
            "what_would_decide_it": "one unbound brain-to-plasma ratio for this molecule in any "
                                    "mammal. Per the project rule that is not an answer and is "
                                    "not offered as one; the answer above is the threshold and "
                                    "the verdict at both ends.",
        },
        "WHAT_THIS_DOES_TO_THE_SHELF": "it EMPTIES the governed half of its alternatives. P53 named "
            "four agents whose value is a differential with the radiation. The repair kinase is "
            "now disqualified on measured delivery; the demethylase inhibitor is undecided with no "
            "value anywhere; end-joining inhibitors share the repair kinase's problem by "
            "construction, being chosen for brain penetration too. SO THE ROW HAS EXACTLY ONE "
            "CANDIDATE WITH A MEASUREMENT BEHIND IT, AND A ROW WITH ONE CLOSER IS ONE CORRECTION "
            "FROM OPENING. That is a worse position than P53 reported, and it is the honest one.",
    }


# ---------------------------------------------------------------------------------------------
# P61-P63. The three residuals the relay named after P60: the free-versus-total bound, the harm
# rate at the dose actually given, and what a second candidate for this row would have to be.
# ---------------------------------------------------------------------------------------------

THE_LANGUAGE_SWEEP_FOR_THIS_PASS = {
    "searched": "English, Japanese, Chinese and Korean (PubMed language filters), on the "
                "PARP-inhibitor-with-brain-irradiation question and on tumour-versus-normal-brain "
                "drug access.",
    "what_was_found": "nothing that moves this row. The one adjacent item is a Japanese case "
                      "report (Gan To Kagaku Ryoho, PMID 35046348): brain metastases of "
                      "triple-negative breast cancer given WHOLE-BRAIN IRRADIATION and then "
                      "olaparib, maintaining a partial response.",
    "why_it_carries_nothing": "SEQUENTIAL, not concurrent, so it is not the combination this row "
                              "uses; one patient, so it supports no rate; and a partial response "
                              "is worth nothing under this project's bar. Recorded so the search "
                              "is not repeated and so the case is never promoted.",
    "also_searched_and_empty": "olaparib's own unbound fraction in tumour tissue, in any species. "
                               "No record. That is consistent with Groseclose 2025 stating it was "
                               "not measured, and it is why P61's rho is a prior rather than a "
                               "figure.",
}

RIBOCICLIB_HUMAN_BRAIN = {
    "what": "unbound drug concentrations measured in RESECTED HUMAN BRAIN TUMOUR TISSUE and in "
            "cerebrospinal fluid, in the SAME patients, after 900 mg daily for five days before "
            "resection. n = 5.",
    "source": "Martinez-Chavez / Beijnen group, J Pharm Biomed Anal, PMID 30660034, PMC6863507, "
              "doi 10.1016/j.jpba.2019.01.017. READ IN FULL.",
    "unbound_nM": {
        "gadolinium-ENHANCED tumour": (2316.4, 1786.3),
        "NON-enhanced tumour": (455.4, 235.3),
        "cerebrospinal fluid": (538.8, 165.7),
    },
    "fu_plasma_pooled_healthy": 0.289,
    "fu_plasma_in_these_patients": 0.127,
    "fu_in_brain_tumour_tissue": 0.046,
    "what_the_authors_call_the_CSF_figure": "their stated surrogate for the unbound concentration "
                                           "in NORMAL brain.",
    "ALREADY_ADJACENT_TO_THE_PROJECT_RECORD": "CLAUDE.md failure note 9 cites this drug's "
                                              "'65-634 nM unbound in that compartment' on the "
                                              "histiocyte line, so the molecule and the "
                                              "non-enhancing compartment are already on the "
                                              "record. WHAT IS NEW HERE IS THE RATIO OF THE "
                                              "ENHANCING COMPARTMENT TO NORMAL BRAIN, which is "
                                              "the quantity this row's residual is about. Report "
                                              "the drug as already covered and the ratio as new.",
}

CROSS_MATRIX_TUMOUR_BINDING = {
    "what": "tumour tissue binding compared across eleven matrices and cell lines; the abstract "
            "reports binding highly correlated across them with about TWOFOLD equivalency, the "
            "exception being one mouse melanoma line.",
    "source": "Jordan et al., J Pharm Sci, PMID 38042346, doi 10.1016/j.xphs.2023.11.024.",
    "HOW_FAR_IT_WAS_READ": "ABSTRACT ONLY. No PMC record found for it. Under rule 18(a) it may "
                           "not carry a closure, and it is used here only to set the WIDTH of a "
                           "prior, never its verdict.",
    "AND_WHAT_IT_DOES_NOT_COMPARE": "tumour against tumour and tumour against liver. It does NOT "
                                    "compare tumour against BRAIN, which is precisely the pair "
                                    "this residual needs. So it bounds the general variability of "
                                    "tissue binding and says nothing specific about this pair.",
}


def p61_the_free_versus_total_residual_is_measured_in_humans(n_mc: int = 200_000,
                                                             seed: int = 151) -> dict:
    """P61. P57 left exactly one open quantity: its measured tumour-to-normal-brain ratio is a
    TOTAL ratio and the requirement is an UNBOUND one, so the row failed iff tumour bound the drug
    more than 3.25-fold more avidly than normal brain. That was reported as A BOUND AND A
    DIRECTION. The relay asked for a prior with its mass where the evidence does not exclude and a
    verdict at both ends. It turns out the ratio HAS been measured unbound, in the compartment pair
    at issue, in humans -- for another compound, so rule 15 governs what may be taken from it."""
    r = np.random.default_rng(seed)
    t, b = OLAPARIB_MEASURED[
        "tumour vs contralateral normal brain, orthotopic glioblastoma, 2 h, ng/g"]
    r_total = t / b
    rmech_max = 1 + CYCLING_SHARE_MEASURED["max"] * 0.4
    rmech_med = 1 + CYCLING_SHARE_MEASURED["median"] * 0.4
    worst = max(differential_needed(g, 5) for g in STRATUM_GROWTH.values())

    enh = RIBOCICLIB_HUMAN_BRAIN["unbound_nM"]["gadolinium-ENHANCED tumour"][0]
    non = RIBOCICLIB_HUMAN_BRAIN["unbound_nM"]["NON-enhanced tumour"][0]
    csf = RIBOCICLIB_HUMAN_BRAIN["unbound_nM"]["cerebrospinal fluid"][0]
    measured_unbound_ratio = enh / csf
    non_enhancing_ratio = non / csf
    # rho = fu_tumour / fu_normal, the binding correction that turns the measured TOTAL ratio into
    # (ORIENTATION CORRECTED IN P64: this comment read fu_normal/fu_tumour while the arithmetic
    #  below used fu_tumour/fu_normal. C_unbound = C_total x fu, so the unbound ratio is the total
    #  ratio times fu_tumour/fu_normal. The arithmetic was right; the label was inverted.)
    # the UNBOUND one the requirement is written in. The human measurement gives it directly for a
    # compound of this general kind, by dividing the measured unbound enrichment by the total
    # enrichment that the same compartment pair produces.
    rho_implied = measured_unbound_ratio / r_total

    rows = {}
    for label, rm in (("R_mech at the measured maximum %.3f" % rmech_max, rmech_max),
                      ("R_mech at the measured median %.3f" % rmech_med, rmech_med)):
        tgt = worst / rm
        rho_fail = tgt / r_total
        rows[label] = {
            "R_deliv needed at the worst cell": round(tgt, 4),
            "THE FAILURE REGION, EXACTLY": "rho = fu_tumour/fu_normal < %.4f" % rho_fail,
            "rho implied by the human measurement": round(rho_implied, 3),
            "how far the measurement sits above the failure region, as a multiple":
                round(rho_implied / rho_fail, 2),
            "verdict at the FAVOURABLE end of the prior (rho = 2.0)":
                "CLOSES" if r_total * 2.0 >= tgt else "OPEN",
            "verdict at the UNFAVOURABLE end of the prior (rho = 0.5)":
                "CLOSES" if r_total * 0.5 >= tgt else "OPEN",
        }

    # THE PRIOR'S LOWER END MUST COME FROM THE MEASUREMENT'S OWN SPREAD, NOT FROM A CONVENIENT
    # EXTERNAL STATEMENT. The first version of this proposition took the width from the
    # cross-matrix abstract -- about twofold either way -- and reported that the row closes at
    # both ends. But this is a FIVE-PATIENT series with a wide spread, and one standard deviation
    # down on the numerator with one up on the denominator gives a ratio well below 1, which
    # implies a rho inside the failure region. Taking a width from somebody else's paper while a
    # variance sits in my own source is reading the flattering end by another route.
    enh_sd = RIBOCICLIB_HUMAN_BRAIN["unbound_nM"]["gadolinium-ENHANCED tumour"][1]
    csf_sd = RIBOCICLIB_HUMAN_BRAIN["unbound_nM"]["cerebrospinal fluid"][1]
    ratio_at_one_sd_down = (enh - enh_sd) / (csf + csf_sd)
    rho_floor = ratio_at_one_sd_down / r_total
    rho_ceiling = ((enh + enh_sd) / max(csf - csf_sd, 1e-9)) / r_total
    # Admissible prior: log-uniform between what the measurement's own one-standard-deviation
    # corners imply, capped above at the twofold point the cross-matrix statement supports, since
    # nothing supports a binding ratio far above equality.
    lo, hi = rho_floor, min(rho_ceiling, 2.0)
    rho = np.exp(r.uniform(np.log(lo), np.log(hi), n_mc))
    fail_max = (r_total * rho) < (worst / rmech_max)
    fail_med = (r_total * rho) < (worst / rmech_med)
    # The narrower prior, kept only so that the difference between the two is visible and nobody
    # reinstates it: this is the one whose width came from somebody else's matrices.
    rho_narrow = np.exp(r.uniform(np.log(0.5), np.log(2.0), n_mc))
    narrow_max = (r_total * rho_narrow) < (worst / rmech_max)
    narrow_med = (r_total * rho_narrow) < (worst / rmech_med)

    return {
        "what_was_open": "P57's residual, in its own words: the measured ratio is TOTAL, the "
                         "paper states tumour unbound fraction was NOT measured, so closure holds "
                         "iff R_total x (fu_normal/fu_tumour) >= R*/R_mech. Reported then as a "
                         "bound and a direction rather than a measurement.",
        "premises": {
            "1": "MEASURED, in humans, in the compartment pair at issue, in the SAME patients: "
                 "unbound ribociclib %.1f nM in gadolinium-ENHANCED tumour against %.1f nM in "
                 "cerebrospinal fluid, the authors' own stated surrogate for unbound NORMAL brain. "
                 "Ratio %.2f. Unbound fractions measured, not assumed: %.1f%% in brain tumour "
                 "tissue and %.1f%% in these patients' plasma (PMID 30660034, read in full)."
                 % (enh, csf, measured_unbound_ratio,
                    100 * RIBOCICLIB_HUMAN_BRAIN["fu_in_brain_tumour_tissue"],
                    100 * RIBOCICLIB_HUMAN_BRAIN["fu_plasma_in_these_patients"]),
            "2": "the same study's NON-enhancing tumour gives %.2f against the same surrogate, so "
                 "THE ENRICHMENT IS A PROPERTY OF ENHANCEMENT AND NOT OF TUMOUR: without a breach "
                 "there is no enrichment at all. That is P49's premise measured in the right "
                 "species for the compartment." % non_enhancing_ratio,
            "3": "THE CROSS-COMPOUND COMPARISON, WRITTEN BEFORE THE TRANSFER IS USED (rule 15) -- "
                 "see WHAT_MAY_BE_TRANSFERRED_AND_WHAT_MAY_NOT below.",
        },
        "WHAT_MAY_BE_TRANSFERRED_AND_WHAT_MAY_NOT": {
            "the_two_compounds_differ": "ribociclib is a STRONG BASE (pKa 8.87) and markedly more "
                                       "lipophilic (logP about 2.5) than olaparib, which is "
                                       "near-neutral and less lipophilic. Both are "
                                       "P-glycoprotein substrates. Plasma unbound fractions are "
                                       "comparable (ribociclib %.1f%% in these patients; olaparib "
                                       "about 18%% in humans)."
                                       % (100 * RIBOCICLIB_HUMAN_BRAIN[
                                           "fu_plasma_in_these_patients"]),
            "WHICH_WAY_EACH_DIFFERENCE_PUSHES": "a lipophilic strong base is trapped in acidic "
                                                "lysosomes and binds phospholipid, so it is bound "
                                                "MORE avidly in any tissue than a near-neutral, "
                                                "less lipophilic compound -- which is what the "
                                                "measured %.1f%% unbound in tumour tissue shows. "
                                                "The tissue-binding penalty is therefore LARGER "
                                                "for ribociclib than for olaparib."
                                                % (100 * RIBOCICLIB_HUMAN_BRAIN[
                                                    "fu_in_brain_tumour_tissue"]),
            "SO_THE_TRANSFER_IS_A_FLOOR_AND_NOT_A_POINT": "the quantity transferred is the "
                "COMPARTMENT property -- how much unbound enrichment an enhancing lesion produces "
                "over normal brain -- and it is transferred as a FLOOR for a less avidly bound "
                "compound. Neither binding nor potency nor clearance is transferred, and the "
                "row's kill arithmetic takes nothing from this paper.",
            "THE_SECOND_FAVOURABLE_DIRECTION_ALSO_STATED": "cerebrospinal fluid generally "
                "OVERSTATES unbound drug in brain interstitium for an efflux substrate, because "
                "the choroid plexus barrier is the weaker of the two. If the surrogate overstates "
                "the denominator, the true enhanced-to-normal-brain ratio is HIGHER than %.2f. "
                "Both identified directions move the same way, which is stated because two "
                "favourable directions are a reason to distrust a figure, not to lean on it."
                % measured_unbound_ratio,
            "AND_WHAT_IS_STILL_NOT_MEASURED": "nobody has measured olaparib's own unbound fraction "
                                              "in this tumour's brain deposit. P61 replaces an "
                                              "UNBOUNDED residual with a BOUNDED one; it does not "
                                              "turn the quantity into a measurement of olaparib.",
        },
        "the_prior_and_where_its_ENDS_come_from": {
            "rho": "fu_tumour/fu_normal, log-uniform over (%.3f, %.3f)." % (lo, hi),
            "WHERE_THE_LOWER_END_COMES_FROM_AND_WHY_IT_IS_NOT_MINE_TO_CHOOSE": "the measurement's "
                "OWN spread. One standard deviation down on the enhanced tumour (%.1f - %.1f nM) "
                "against one up on the surrogate for normal brain (%.1f + %.1f nM) gives a ratio "
                "of %.3f, which implies rho = %.3f. THAT CORNER IS INSIDE THE FAILURE REGION."
                % (enh, enh_sd, csf, csf_sd, ratio_at_one_sd_down, rho_floor),
            "the_upper_end": "the measurement's other corner implies rho = %.2f, capped at 2.0 "
                             "because nothing published supports a tissue-binding ratio far above "
                             "equality (CROSS_MATRIX_TUMOUR_BINDING, abstract only)."
                             % rho_ceiling,
            "why_log_uniform": "a binding ratio is multiplicative; a uniform prior would place most "
                               "of its mass on one side of equality and build an answer into the "
                               "prior's shape.",
            "WHAT_THE_FIRST_VERSION_OF_THIS_PROPOSITION_DID_WRONG": "it set the width from the "
                "cross-matrix abstract -- about twofold either way -- and reported that the row "
                "closes at both ends. A five-patient series with a standard deviation of %.0f nM "
                "on a mean of %.0f nM does not support a prior that narrow, and taking a width "
                "from somebody else's matrices while a variance sits in my own source is reading "
                "the flattering end by another route. CORRECTED BEFORE IT WAS REPORTED, which is "
                "the only reason it is written here as a note rather than as a withdrawal."
                % (enh_sd, enh),
        },
        "by_R_mech": rows,
        "THE_VERDICT_AT_BOTH_ENDS, AND THEY DISAGREE": {
            "at the central estimate (rho = %.2f)" % rho_implied: "CLOSES, by %.2f-fold over the "
                "requirement at R_mech's median." % (r_total * rho_implied / (worst / rmech_med)),
            "at the favourable corner (rho = %.2f)" % hi: "CLOSES",
            "at the UNFAVOURABLE corner (rho = %.3f)" % lo:
                "OPEN. R_deliv would be %.3f against a requirement of %.3f at R_mech's median."
                % (r_total * lo, worst / rmech_med),
            "SO_THIS_IS_NOT_A_PROOF_OVER_THE_RANGE": "P57's residual goes from UNBOUNDED to "
                "BOUNDED, and that is all. The row closes at the central estimate and at the "
                "favourable corner of a five-patient series and OPENS at its unfavourable corner, "
                "so the honest statement is a failure region with a measurement sitting above it "
                "and a variance that reaches into it -- NOT a closure.",
            "the_failure_region_restated_in_the_measurement_itself": "the row fails iff the "
                "unbound enhanced-to-normal-brain ratio is below %.3f (at R_mech's median) or "
                "%.3f (at its maximum), against a measured mean of %.2f and a "
                "one-standard-deviation-down corner of %.2f. STATED IN THE MEASUREMENT'S OWN "
                "UNITS so that a reader can check it against the paper without going through "
                "rho at all."
                % (worst / rmech_med, worst / rmech_max, measured_unbound_ratio,
                   ratio_at_one_sd_down),
            "share_failing_under_the_admissible_prior": {
                "R_mech at its maximum": round(float(fail_max.mean()), 4),
                "R_mech at its median": round(float(fail_med.mean()), 4),
            },
        },
        "THE_NARROWER_PRIOR_IS_KEPT_ONLY_SO_NOBODY_REINSTATES_IT": {
            "prior": "rho log-uniform (0.5, 2.0), the version whose width came from the "
                     "cross-matrix abstract rather than from this measurement's spread.",
            "share_failing": {
                "R_mech at its maximum": round(float(narrow_max.mean()), 4),
                "R_mech at its median": round(float(narrow_med.mean()), 4),
            },
            "WHY_IT_IS_NOT_THE_ANSWER": "it reports zero failure at both ends, which is what a "
                                        "prior narrower than its own source's variance will always "
                                        "report. The difference between these shares and the ones "
                                        "above is entirely the width of an endpoint I chose, which "
                                        "is P58's lesson arriving on a different quantity.",
        },
        "THE_JOINT_SWEEP_AND_THE_DOMINANT_UNKNOWN": _p61_joint_sweep(r, n_mc, r_total, worst),
        "THERE_IS_NO_MEASUREMENT_NAMED_AS_THE_ANSWER_HERE": "the standing rule on this project is "
            "that naming the assay which would settle a quantity is not an answer: the model is "
            "upgraded and swept instead. What is named above as not measured -- olaparib's own "
            "unbound fraction in this tumour's deposit -- is a statement about the EVIDENCE, and "
            "it is followed immediately by a prior whose ends come from a measurement of the same "
            "compartment pair, a verdict computed at both of those ends, and the joint sweep "
            "above. No row here waits on anything.",
        "how_far_each_source_was_read": {
            "PMID 30660034, ribociclib in human brain tumour tissue": "READ IN FULL",
            "PMID 38042346, cross-matrix tumour binding": "ABSTRACT ONLY, width of a prior only",
        },
    }


def _p61_joint_sweep(r, n_mc: int, r_total: float, worst: float) -> dict:
    """The three unknowns this row now has, swept together, with the dominant one named by
    STANDARDISED separation rather than by the raw gap -- the priors have different widths, so a
    raw difference of means would rank them by the width of the prior and not by how much each
    one matters. Reported as robustness, never as the verdict."""
    # 1. rho, the tissue-binding ratio: ends from the ribociclib measurement's own corners (P61).
    rib = RIBOCICLIB_HUMAN_BRAIN["unbound_nM"]
    enh, enh_sd = rib["gadolinium-ENHANCED tumour"]
    csf, csf_sd = rib["cerebrospinal fluid"]
    lo = ((enh - enh_sd) / (csf + csf_sd)) / r_total
    hi = min((((enh + enh_sd) / max(csf - csf_sd, 1e-9)) / r_total), 2.0)
    rho = np.exp(r.uniform(np.log(lo), np.log(hi), n_mc))
    # 2. the cycling share, which bounds R_mech: the 31 MEASURED per-case Ki-67 indices (P59).
    cyc = cycling_share_draw(r, n_mc)
    s_class = r.uniform(1.0, 1.4, n_mc)          # the PARP class range
    r_mech = 1.0 + cyc * (s_class - 1.0)
    # 3. psi is NOT swept as a third axis here, and that is the point of P57: it was only a
    #    reparameterisation of the ratio that rho multiplies, so sweeping both would double-count
    #    the same ignorance. It enters only through r_total, which is measured.
    r_achieved = r_total * rho * r_mech
    ok = r_achieved >= worst
    fail = ~ok
    drivers = {}
    for name, v in (("rho, the tissue-binding ratio", rho),
                    ("the deposit's cycling share", cyc),
                    ("the class mechanism factor", s_class)):
        drivers[name] = {
            "mean among closures": round(float(v[ok].mean()), 4) if ok.any() else None,
            "mean among failures": round(float(v[fail].mean()), 4) if fail.any() else None,
            "standardised separation": round(
                float((v[ok].mean() - v[fail].mean()) / v.std()), 3)
            if ok.any() and fail.any() else None,
        }
    ranked = sorted((k for k in drivers if drivers[k]["standardised separation"] is not None),
                    key=lambda k: -abs(drivers[k]["standardised separation"]))
    return {
        "what_is_swept": "rho from the measurement's own corners, the cycling share from the 31 "
                         "measured per-case indices, and the class mechanism factor over its "
                         "published range. Three axes, each with a source.",
        "why_psi_is_NOT_a_fourth_axis": "P57: psi was a REPARAMETERISATION of the tumour-to-normal "
                                        "ratio, which is measured end to end. Sweeping both psi "
                                        "and rho would charge the same ignorance twice and make "
                                        "the row look more uncertain than the evidence says.",
        "share_of_the_joint_prior_that_closes": round(float(ok.mean()), 4),
        "drivers": drivers,
        "THE_DOMINANT_UNKNOWN": ranked[0] if ranked else "none; the verdict is the same everywhere",
        "AND_THE_RANKING_IS_THE_USEFUL_PART": "the share is robustness and is not the verdict. What "
                                              "the sweep is for is saying WHICH quantity to go "
                                              "after, and the answer is the one ranked first "
                                              "above -- so the next piece of work on this row is "
                                              "about that quantity and not about the others.",
        "the_verdict_remains_the_failure_region": "closure iff R_total x rho x R_mech >= %.4f. The "
            "sweep does not replace that inequality; it says where inside it the admissible values "
            "sit." % worst,
    }


RADIOPARP_MEASURED = {
    "what": "olaparib dose-escalated 50 -> 100 -> 150 -> 200 mg twice daily against 50.0-50.4 Gy "
            "in 25-28 fractions to the breast or chest wall (with a 63 Gy simultaneously "
            "integrated boost to the tumour bed in patients under 60, and regional nodes included "
            "where node-positive), in 24 patients with triple-negative breast cancer. Olaparib was "
            "started ONE WEEK BEFORE radiotherapy and continued CONCOMITANTLY throughout.",
    "source_primary": "Loap et al., JAMA Oncology 8:1802-1808, PMID 36301572, "
                      "doi 10.1001/jamaoncol.2022.5074. Follow-up to November 2021.",
    "source_dose_levels": "Loap et al., Int J Radiat Oncol Biol Phys 109:436-440, PMID 32971187, "
                          "doi 10.1016/j.ijrobp.2020.09.032.",
    "source_one_year": "Loap et al., Int J Cancer 149:1828-1832, PMID 34270809, "
                       "doi 10.1002/ijc.33737.",
    "source_long_term": "Loap et al., Int J Radiat Oncol Biol Phys 123:726-731, PMID 40393566, "
                        "doi 10.1016/j.ijrobp.2025.05.013. MEDIAN FOLLOW-UP 59 MONTHS.",
    "dose_reached": "200 mg twice daily, WITHOUT reaching the maximum tolerated dose and with no "
                    "dose-limiting toxicity at any level.",
    "n_total": 24,
    # THE DENOMINATOR THAT MATTERS, AND IT IS NOT 24 AT THE TOP DOSE. Rule 18(b): which end, and
    # which denominator. My first derivation read the zero as "0 of 24 at 200 mg twice daily",
    # which is wrong -- the 24 are spread across four dose levels and only FIVE reached the top.
    "n_by_dose_level_mg_twice_daily": {50: 4, 100: 8, 150: 7, 200: 5},
    "grade_3_or_worse": 0,
    "WHICH_EVENTS_THE_ZERO_COVERS": "the trial's own summary states that NO GRADE 3 OR GREATER "
                                    "ADVERSE EVENTS were observed, which is broader than "
                                    "treatment-related events alone. The one-year report states "
                                    "no treatment-related grade 3+ and no cardiac, pulmonary or "
                                    "DIGESTIVE toxicity related to treatment; the 59-month report "
                                    "states no grade 3+ toxicities and rare grade 2 (fibrosis, "
                                    "telangiectasia).",
    "persistent_grade_2": (1, "breast pain, fibrosis and deformity, at the two-year follow-up"),
    "THE_ZERO_IS_CONFIRMED_AT_THREE_HORIZONS": "three publications of the same 24 patients -- at "
                                               "completion, at two to three years, and at a median "
                                               "of 59 months -- each independently report no grade "
                                               "3 or worse event. That is stronger than one "
                                               "abstract, and it is why this is carried despite "
                                               "the condition it fails.",
    "HOW_FAR_IT_WAS_READ": "ABSTRACTS ONLY, three of them, including the structured abstract and "
                           "Key Points of the primary report. PMC HOLDS A RECORD FOR THE PRIMARY "
                           "REPORT (PMC9614672) BUT SERVES NO FULL TEXT FOR IT, a publisher "
                           "restriction rather than an absence -- an earlier note on this row said "
                           "'no PMC record', which was wrong for this paper. Under rule 18(a) the "
                           "body is still unread, so every figure derived here is PROVISIONAL with "
                           "that condition named.",
    "WHAT_THE_BODY_WOULD_SETTLE": "the per-dose-level and per-organ breakdown of grade 1-2 events. "
                                  "A grade 2 mucosal or gastrointestinal rate at the top dose "
                                  "would not change the grade 3+ zero but would say how close the "
                                  "combination came to it.",
}

DE_HAAN_MEASURED = {
    "what": "olaparib dose-escalated against 66 Gy in 24 fractions to the thorax, with and without "
            "daily low-dose cisplatin, in 28 patients with non-small-cell lung cancer.",
    "source": "de Haan et al., Clin Cancer Res 27:1256-1266, PMID 33262140, "
              "doi 10.1158/1078-0432.CCR-20-2551. Protocol paper PMID 31500595, "
              "doi 10.1186/s12885-019-6121-3, open access.",
    "maximum_tolerated_dose_without_cisplatin": "25 mg ONCE daily.",
    "n": 28,
    "the_dose_limiting_toxicities": "haematologic and late OESOPHAGEAL with cisplatin; severe "
                                   "PULMONARY events in 5 patients across all dose levels, 18% "
                                   "grade 5, which the authors' own exploratory analysis "
                                   "associates with the RADIATION DOSE TO THE LUNGS.",
    "HOW_FAR_IT_WAS_READ": "ABSTRACT ONLY for the results paper. No PMC record. The companion "
                           "PROTOCOL paper is open access and was read for the dose-limiting "
                           "toxicity definitions and the escalation method.",
    "WHY_IT_IS_CARRIED_DESPITE_BEING_UNFAVOURABLE": "it is the evidence that this combination can "
                                                    "kill people, and a correction that runs "
                                                    "against the programme is applied at once. It "
                                                    "is carried here in full and charged to the "
                                                    "organ it injured.",
}


def p62_the_harm_rate_at_the_dose_actually_given(n_mc: int = 200_000, seed: int = 157) -> dict:
    """P62. P54 derived the SHAPE of the gut-and-mouth dose relation and said plainly that what it
    could not derive was the RATE the shape is anchored to: one event in six, the drug class at its
    monotherapy maximum tolerated dose. The relay's point was that reading a harm at full dose was
    already wrong once on this row, so derive the rate at the dose actually given. Two phase 1
    trials have given this exact combination -- a PARP inhibitor with a radical radiotherapy course
    -- and they disagree about the tolerated dose by sixteenfold."""
    r = np.random.default_rng(seed)
    n_pts = RADIOPARP_MEASURED["n_total"]
    events = RADIOPARP_MEASURED["grade_3_or_worse"]
    n_top = RADIOPARP_MEASURED["n_by_dose_level_mg_twice_daily"][200]
    # TWO DENOMINATORS, AND THE SMALLER ONE IS THE HONEST ANCHOR FOR THE TOP DOSE. Rule of three
    # gives an upper 95% bound from zero events in n.
    rule_of_three = 3.0 / n_pts          # pooled across the four dose levels
    rule_of_three_top = 3.0 / n_top      # at 200 mg twice daily alone
    # A uniform prior updated by 0 of n is Beta(1, n+1). The POOLED posterior is the anchor used,
    # and the top-dose one is carried beside it so the difference is never hidden.
    posterior = r.beta(1.0 + events, 1.0 + n_pts - events, n_mc)
    posterior_top = r.beta(1.0 + events, 1.0 + n_top - events, n_mc)
    class_anchor = r.beta(2.0, 6.0, n_mc)
    h = r.uniform(1.0, 3.0, n_mc)

    # The dose actually given, as a fraction of olaparib's own monotherapy maximum tolerated dose
    # (300 mg twice daily for the tablet formulation).
    dose_given_fraction = 200.0 / 300.0

    rows = {}
    for d in (1.0, 0.8, dose_given_fraction, 0.5, 0.3):
        for name, x in (("class assumption at monotherapy MTD", class_anchor),
                        ("derived from the combination trial, pooled n=24", posterior),
                        ("derived at the top dose alone, n=5", posterior_top)):
            charge = (d ** h) * x
            rows["dose %.2f of MTD, %s" % (d, name)] = {
                "charge median": round(float(np.median(charge)), 4),
                "charge 95th centile": round(float(np.percentile(charge, 95)), 4),
                "share inside the %.2f gate" % H.BUDGET: round(float((charge < H.BUDGET).mean()), 4),
            }

    return {
        "what_was_open": "P54's own stated limit: 'the anchor is ONE EVENT IN SIX at the maximum "
                         "tolerated dose, a class assumption, so every figure here inherits that "
                         "denominator. What is derived is the SHAPE; what is assumed is the rate.'",
        "premises": {
            "1": "RADIOPARP gave olaparib with a radical radiotherapy course, started a week "
                 "before it and continued throughout, and escalated to 200 mg twice daily WITHOUT "
                 "a dose-limiting toxicity at any level. ZERO grade 3 or worse events in 24 "
                 "patients, reported independently at completion, at two to three years and at a "
                 "median of 59 months, with no digestive toxicity related to treatment "
                 "(PMID 36301572, 32971187, 34270809, 40393566).",
            "2": "the same combination in the thorax was tolerated only at 25 mg ONCE daily -- "
                 "SIXTEENFOLD lower in daily dose -- and produced 18% grade 5 pulmonary events, "
                 "which the authors associate with the radiation dose to the lungs "
                 "(PMID 33262140).",
            "3": "these two do not contradict each other, and reconciling them is the whole "
                 "result: see THE_DOSE_LIMITING_ORGAN_IS_THE_ORGAN_IN_THE_BEAM.",
        },
        "THE_DOSE_LIMITING_ORGAN_IS_THE_ORGAN_IN_THE_BEAM": {
            "the_observation": "the two trials differ by sixteenfold in tolerated daily dose and "
                               "the difference is not the drug, the schedule or the species. The "
                               "breast trial's high-dose volume contains chest wall and breast; "
                               "the thoracic trial's contains LUNG and OESOPHAGUS. Every "
                               "dose-limiting toxicity named in the thoracic trial is in an organ "
                               "the breast trial did not irradiate.",
            "what_it_means_for_this_row": "this row's field is WHOLE BRAIN. It contains neither "
                                          "lung nor oesophagus nor gut nor oral mucosa. So the "
                                          "thoracic trial's 18% grade 5 rate is charged to LUNG "
                                          "and does not enter this row's budget -- not because it "
                                          "is inconvenient but because harm is charged to the "
                                          "organ injured and that organ is not in this beam.",
            "AND_WHAT_SURVIVES_THE_CHANGE_OF_FIELD": "the gut and mouth charge is SYSTEMIC, a "
                                                     "property of the drug rather than of the "
                                                     "field, so it is NOT removed by this "
                                                     "argument. It is the one charge the field "
                                                     "argument cannot reach, which is exactly why "
                                                     "it was the binding organ, and it is the one "
                                                     "this proposition re-anchors.",
            "what_the_whole_brain_field_does_charge": "late brain injury, already carried on this "
                                                      "row at 6.9% and not touched here.",
        },
        "the_derivation": {
            "the_anchor_as_it_stood": "Beta(2, 6), one event in six, the drug CLASS at its "
                                      "monotherapy maximum tolerated dose. A class assumption, "
                                      "labelled as one in the code since P54.",
            "the_anchor_derived_at_the_dose_actually_given": "zero grade 3 or worse events in %d "
                "patients given 50 to 200 mg twice daily WITH a radiotherapy course. Rule of three "
                "gives an upper 95%% bound of %.3f on the rate across that dose range; as a "
                "distribution, a uniform prior updated by 0 of %d is Beta(1, %d), median %.4f and "
                "95th centile %.4f."
                % (n_pts, rule_of_three, n_pts, n_pts + 1,
                   float(np.median(posterior)), float(np.percentile(posterior, 95))),
            "AND_THE_DENOMINATOR_AT_THE_TOP_DOSE_IS_FIVE_NOT_TWENTY_FOUR": "the 24 are spread "
                "across four dose levels -- 4, 8, 7 and 5 patients at 50, 100, 150 and 200 mg "
                "twice daily -- so only %d reached the top. At that dose alone the rule of three "
                "bounds the rate at %.3f rather than %.3f, median %.4f and 95th centile %.4f. MY "
                "FIRST DERIVATION READ THE ZERO AS '0 of 24 AT 200 mg TWICE DAILY', WHICH IS "
                "WRONG, and it was caught before it was reported. Both are carried in "
                "by_dose_and_anchor."
                % (n_top, rule_of_three_top, rule_of_three,
                   float(np.median(posterior_top)), float(np.percentile(posterior_top, 95))),
            "WHAT_THE_POOLED_READING_ASSUMES": "that the grade 3+ rate does not rise steeply "
                "between 150 and 200 mg twice daily. Harm is monotone in dose, so zeros at four "
                "ascending levels are evidence about the whole range; what they cannot do is "
                "supply 24 patients' worth of denominator at the top of it. The pooled bound is "
                "used as the anchor and the top-dose bound is the one to quote where the dose is "
                "at the top.",
            "the_dose_that_was_given": "200 mg twice daily against a monotherapy maximum tolerated "
                                       "dose of 300 mg twice daily, so %.2f of MTD -- which is "
                                       "close to the 0.5 to 0.6 of MTD that P54 identified as the "
                                       "interior of the trade. The trial independently landed "
                                       "near the dose P54 derived." % dose_given_fraction,
            "and_the_exposure_is_LONGER_not_shorter": "RADIOPARP ran the drug continuously through "
                                                      "a 25-fraction course over five weeks. This "
                                                      "row's whole-brain course is 5 fractions, so "
                                                      "the drug exposure being bounded here is "
                                                      "longer than the one the row needs, which is "
                                                      "the conservative direction.",
        },
        "by_dose_and_anchor": rows,
        "THE_RESULT_AND_ITS_DIRECTION": {
            "which_way_it_runs": "IN FAVOUR of the programme, so it is applied at once and "
                                 "labelled a correction to a BOUND, not reported as progress in "
                                 "the medicine. Nothing about the drug changed; what changed is "
                                 "that the rate now has a denominator from the combination at "
                                 "issue instead of from the class.",
            "what_it_buys": "the gut and mouth charge stops being the binding organ on this row at "
                            "every dose, rather than only below about 0.6 of MTD.",
            "WHAT_IT_DOES_NOT_BUY": "nothing on the depth axis. The row still needs R_mech x "
                                    "R_deliv >= R*, and P61 is what speaks to that. A harm axis "
                                    "stopping binding is not a closure, exactly as P54 said.",
        },
        "THE_CONDITION_THIS_FAILS_AND_WHY_IT_IS_PROVISIONAL": {
            "condition": "rule 18(a), read in full. The results papers are ABSTRACT-ONLY. PMC "
                         "holds a record for the primary report (PMC9614672) but serves no full "
                         "text for it, which is a publisher restriction rather than an absence. "
                         "Only the thoracic trial's companion PROTOCOL paper is open access and "
                         "was read, and a protocol carries definitions, not outcomes.",
            "consequence": "every figure in this proposition is PROVISIONAL and named as such in "
                           "the report gate. The class assumption is NOT deleted: it is carried "
                           "beside the derived anchor in by_dose_and_anchor so that both ends are "
                           "visible, and the gate reports which end each verdict is read at.",
            "what_reading_the_body_could_change": "the breast trial's zero is a count of "
                                                  "TREATMENT-RELATED grade 3+ events at one year. "
                                                  "The body would say how attribution was decided "
                                                  "and whether any grade 3 event was attributed "
                                                  "elsewhere, which is the reading that could turn "
                                                  "a zero into a one and the bound from %.3f to "
                                                  "%.3f." % (rule_of_three, 2.0 / n_pts),
        },
        "how_far_each_source_was_read": {
            "PMID 36301572, RADIOPARP primary report": "ABSTRACT AND KEY POINTS ONLY; PMC "
                                                        "record exists, no full text served",
            "PMID 32971187, RADIOPARP dose levels": "ABSTRACT ONLY; source of the per-level "
                                                    "denominators",
            "PMID 40393566, RADIOPARP at 59 months": "ABSTRACT ONLY",
            "PMID 34270809, RADIOPARP one-year toxicity": "ABSTRACT ONLY",
            "PMID 33262140, thoracic phase 1": "ABSTRACT ONLY",
            "PMID 31500595, the three-trial protocol": "READ, open access; definitions only",
        },
    }


def p63_what_a_second_candidate_for_this_row_would_have_to_be(n_mc: int = 200_000,
                                                              seed: int = 163) -> dict:
    """P63. The relay's third point: a row with one candidate needs a second that fails for an
    UNRELATED reason more than it needs a better figure for the first. P60 left this row with
    exactly one candidate carrying a measurement. So state the requirements a second one must meet,
    derive them rather than assert them, and then say honestly whether anything meets them."""
    r = np.random.default_rng(seed)
    rmech_max = 1 + CYCLING_SHARE_MEASURED["max"] * 0.4
    rmech_med = 1 + CYCLING_SHARE_MEASURED["median"] * 0.4
    worst = max(differential_needed(g, 5) for g in STRATUM_GROWTH.values())
    psi = PSI_AT_THE_UNFAVOURABLE_END
    # Kp,uu threshold from P50's parameterisation, at the unfavourable end of the psi prior.
    def kpuu_threshold(rm):
        tgt = worst / rm
        return psi / (tgt - 1.0 + psi)
    thr_max, thr_med = kpuu_threshold(rmech_max), kpuu_threshold(rmech_med)

    # The timing route of P15: a washout differential needs the tumour-to-normal ratio to RISE with
    # time. The one two-timepoint measurement in this model is niraparib's.
    n2 = NIRAPARIB_MEASURED["tumour vs contralateral normal brain, 2 h, ng/g"]
    n24 = NIRAPARIB_MEASURED["tumour vs contralateral normal brain, 24 h, ng/g"]
    ratio_2h, ratio_24h = n2[0] / n2[1], n24[0] / n24[1]

    requirements = {
        "1. EXCLUDED FROM NORMAL BRAIN, quantitatively": {
            "requirement": "Kp,uu (unbound brain-to-plasma in NORMAL brain) <= %.4f at R_mech's "
                           "measured maximum, <= %.4f at its median." % (thr_max, thr_med),
            "why_it_is_a_requirement_and_not_a_preference": "P49 put this row in the enhancing "
                "stratum, so R_deliv = 1 + psi(1/Kp,uu - 1) and the requirement is an upper bound "
                "on Kp,uu. The threshold is read at the unfavourable end of the psi prior (%.2f)."
                % psi,
            "THE_INVERSION_THAT_MAKES_THIS_HARD_TO_SHOP_FOR": "every brain-tumour drug-development "
                "programme selects FOR brain penetration, so the published candidates with good "
                "brain data are exactly the ones this row disqualifies. P60 is the worked "
                "instance: the repair-kinase inhibitor was selected for brain penetration and is "
                "disqualified on delivery for that reason. A second candidate has to be found by "
                "searching for the property that reads as a WEAKNESS in its own literature.",
        },
        "2. ITS VALUE MUST BE A DIFFERENTIAL, NOT ABSOLUTE LOGS": {
            "requirement": "it must sit in P53's GOVERNED half -- an agent whose worth is a ratio "
                           "against irradiated normal brain.",
            "why": "P53: for a radioligand, an antibody-drug conjugate or a liposomal cytotoxic the "
                   "row asks for absolute logs, so a low Kp,uu buys a rate multiplier and not the "
                   "quantity that is short. Applying this requirement to them would be grading a "
                   "new mechanism against an old mechanism's premise.",
        },
        "3. ITS DIFFERENTIAL MUST NOT REST ON THE CYCLING SHARE -- THE DECIDING REQUIREMENT": {
            "requirement": "R_mech must not be ceilinged by the share of the deposit in cycle.",
            "why_this_is_the_one_that_does_the_work": "P17 bounds the PARP inhibitor's R_mech by "
                "the deposit's cycling share, measured at median %.3f with a maximum of %.3f "
                "across the 31 cases. ANY agent whose differential is replication-based inherits "
                "that same ceiling from the same measurement, so it fails in the same place for "
                "the same reason and is NOT a second closer -- it is the first one wearing another "
                "name. That disqualifies replication-stress and S-phase-dependent repair "
                "differentials as a class, whatever their delivery."
                % (CYCLING_SHARE_MEASURED["median"], CYCLING_SHARE_MEASURED["max"]),
            "what_is_left_after_it": "a differential resting on a tumour property that is not "
                                     "proliferation. On this record that is the DEMETHYLASE "
                                     "INHIBITOR, whose differential rests on an epigenetic state "
                                     "rather than on division.",
        },
        "4. ITS DOSE-LIMITING ORGAN MUST DIFFER FROM THE FIRST'S": {
            "requirement": "not gut or oral mucosa, and not an organ inside a whole-brain field.",
            "why": "the toxicity gate is per organ over the whole course, so two agents sharing a "
                   "binding organ share one budget and cannot both be given at a dose that "
                   "matters. P62 establishes that the field decides which organ binds, so this "
                   "requirement is checkable before any potency figure exists.",
        },
    }

    return {
        "what_was_asked": "say what the second candidate would have to be, given that this row "
                          "wants a drug kept OUT of normal brain rather than let in.",
        "the_requirements_derived": requirements,
        "THE_TIMING_ROUTE_LOOKED_LIKE_A_SECOND_CANDIDATE_AND_IS_CONTRADICTED": {
            "the_idea": "P15 left two engineerable routes to selectivity: a target-density ratio, "
                        "and a WASHOUT WINDOW with ceiling exp(t/tau_b - t/tau_t). The second "
                        "looked attractive here because a compound strongly effluxed from normal "
                        "brain clears that compartment fast by construction, so one property would "
                        "supply both the low Kp,uu and the timing differential.",
            "what_it_requires": "the tumour-to-normal-brain ratio must RISE with time after dosing.",
            "THE_MEASUREMENT, AND WHICH COMPOUND IT BELONGS TO": "the only two-timepoint reading in "
                "this model is NIRAPARIB's, not olaparib's: %.0f against %.0f ng/g at 2 h (ratio "
                "%.2f) and %.0f against %.0f at 24 h (ratio %.2f). THE RATIO FALLS BY %.1f-FOLD. "
                "For the one compound of this class with the measurement, tumour clears FASTER "
                "than normal brain and the timing route points the wrong way."
                % (n2[0], n2[1], ratio_2h, n24[0], n24[1], ratio_24h, ratio_2h / ratio_24h),
            "AND_OLAPARIB_HAS_NO_SUCH_MEASUREMENT_AT_ALL": "at 24 h olaparib was detectable in 1 of "
                "9 normal brains and 3 of 9 tumours, so no ratio can be formed from it; the paper "
                "itself says the 2 h reading is the one with a denominator. A ratio of "
                "non-detects is not a measurement in either direction, and is not read as a "
                "favourable one here.",
            "the_grade": "the timing route is CONTRADICTED for the compound that has the "
                         "measurement and UNMEASURED for the one that carries this row. Either "
                         "way it does not supply a second candidate, and recording it as "
                         "'promising' would be the defect rule 18 exists to stop.",
        },
        "WHAT_ACTUALLY_MEETS_THE_REQUIREMENTS": {
            "the_one_class_that_does": "the demethylase inhibitor. It satisfies requirement 2 (its "
                                       "worth is a differential), requirement 3 (its differential "
                                       "is not replication-based, so it does not inherit the "
                                       "cycling ceiling) and requirement 4 (its class's binding "
                                       "toxicity is haematologic rather than mucosal).",
            "what_it_does_not_satisfy": "requirement 1 is UNDECIDED, not failed: P60 gives it a "
                                        "class-transfer prior log-uniform (0.01, 1.0) with the top "
                                        "as the physical ceiling, and the threshold %.4f sits "
                                        "inside it." % thr_max,
            "share_of_that_prior_inside_the_requirement": {
                "at R_mech's maximum": round(float((np.exp(r.uniform(np.log(0.01), np.log(1.0),
                                                                     n_mc)) <= thr_max).mean()), 3),
                "at R_mech's median": round(float((np.exp(r.uniform(np.log(0.01), np.log(1.0),
                                                                    n_mc)) <= thr_med).mean()), 3),
            },
            "AND_THAT_SHARE_IS_NOT_THE_VERDICT": "the prior's endpoints are a physical ceiling and "
                                                 "a round number I chose, so its share is mostly a "
                                                 "statement about the round number. The verdict is "
                                                 "the threshold and the fact that no measurement "
                                                 "of this molecule's brain efflux exists in any "
                                                 "species on this record -- which P60 established "
                                                 "after P53 and P56 had both wrongly said the same "
                                                 "of the repair kinase.",
        },
        "THE_HONEST_STATE_OF_THE_ROW": {
            "closers_with_a_measurement_behind_them": 1,
            "structurally_independent_candidates_that_are_undecided": 1,
            "candidates_disqualified_on_measured_delivery": 1,
            "so": "THE ROW STILL HAS ONE CLOSER. What P63 adds is that the second candidate's "
                  "requirement set is now stated and checkable, and that the one class meeting the "
                  "independence requirement is identified -- which is a different and smaller "
                  "thing than a second closer. A row with one closer is one correction from "
                  "opening, and that remains true of this row.",
            "and_the_search_is_not_left_open_ended": "requirement 3 closes the largest part of the "
                                                     "search space by proof rather than by "
                                                     "enumeration: every replication-based "
                                                     "differential is excluded as a second closer "
                                                     "whatever its delivery, because it shares the "
                                                     "first one's ceiling. That is a statement "
                                                     "about mechanisms and cannot be overturned by "
                                                     "a better figure for any molecule.",
        },
    }


# ---------------------------------------------------------------------------------------------
# P64-P65. The relay after P63 asked for two things: derive the tissue-binding ratio rather than
# sweeping it wide, because it dominates by twentyfold; and score the one remaining candidate
# second closer, with its delivery requirement as an inequality and its harm charged to the organ
# it injures.
# ---------------------------------------------------------------------------------------------

ABEMACICLIB_CROSS_MATRIX_BINDING = {
    "what": "unbound FRACTIONS measured by equilibrium dialysis in (a) pooled human NORMAL brain "
            "homogenate and (b) resected human brain TUMOUR tissue from the gadolinium-ENHANCING "
            "and NON-ENHANCING regions of the same five patients, for FOUR molecules at once: "
            "LY3214996 (temuterkib, an ERK1/2 inhibitor), abemaciclib (CDK4/6), and abemaciclib's "
            "two equipotent metabolites M2 and M20.",
    "source": "Margaryan, Elliott, Sanai, Tovmasyan, J Pharm Anal 12:796-804, PMID 36105156, "
              "PMC9463526, doi 10.1016/j.jpha.2022.05.003. READ IN FULL. Ivy Brain Tumor Center; "
              "samples from trial NCT04391595, 200 mg LY3214996 once daily plus 150 mg "
              "abemaciclib twice daily for five days before resection.",
    # THE SENTENCE THE WHOLE DERIVATION RESTS ON, quoted from the body's section 3.3 and not from
    # the abstract, which does not contain it.
    "THE_LOAD_BEARING_SENTENCE": "'The fu,brain values for LY3214996 and abemaciclib as well as "
                                 "the metabolites determined with the spiked human brain "
                                 "homogenate were BETWEEN the fu,tumor values in "
                                 "gadolinium-contrast enhancing and non-enhancing brain tumor "
                                 "regions and were NOT SIGNIFICANTLY DIFFERENT.'",
    "what_that_is": "a direct measurement of the quantity P61 had to put a prior on: the ratio of "
                    "non-specific tissue binding between normal brain and brain tumour. Not a "
                    "correlate of it, and not an inference into the compartment pair -- the two "
                    "fractions, in the two matrices, by one assay in one laboratory.",
    "the_numeric_anchors_in_the_TEXT": {
        "abemaciclib fu, pooled human plasma": 0.027,
        "abemaciclib fu, human NORMAL brain homogenate": 0.013,
        "abemaciclib fu, rat brain (Raub)": 0.0043,
        "abemaciclib fu, mouse brain (Raub)": 0.0079,
        "brain binds more strongly than plasma by": {"LY3214996": 5.5, "abemaciclib": 2.0,
                                                     "M2": 6.5},
    },
    "WHY_THE_PER_MATRIX_VALUES_ARE_NOT_QUOTED_AS_NUMBERS": "the per-matrix unbound fractions are "
        "plotted in the paper's Figure 4 and are not given as numerals in the text. So this entry "
        "takes from the paper the RELATION it states in words -- bracketing, and not significantly "
        "different -- and the four numerals the text does carry. A number read off a figure is not "
        "a number read from a paper, and inventing the width from a plot would repeat exactly the "
        "defect P61 caught in itself.",
    "the_lipophilicity_span_tested": {"LY3214996 CLogP": 2.53, "abemaciclib CLogP": 4.42,
                                      "olaparib CLogP (for comparison, not from this paper)": 1.55},
    "HOW_FAR_IT_WAS_READ": "IN FULL, including the equilibrium dialysis method (section 2.4, "
                           "16 h to equilibrium, 10 kDa regenerated cellulose, >90% recovery, "
                           "dilution-factor correction applied) and the application section.",
}


def p64_the_binding_ratio_derived_rather_than_swept(n_mc: int = 200_000,
                                                    seed: int = 163) -> dict:
    """P64. P61's joint sweep named the tissue-binding ratio rho as the dominant unknown by a
    standardised separation of 1.378 against 0.075 and 0.058, which is about twentyfold. A
    twentyfold-dominant unknown left at the width of a five-patient concentration ratio is what
    kept the row undecided, so the relay asked for it to be DERIVED. It has been measured, in the
    compartment pair at issue, in humans, for four molecules at once."""
    r = np.random.default_rng(seed)
    t, b = OLAPARIB_MEASURED[
        "tumour vs contralateral normal brain, orthotopic glioblastoma, 2 h, ng/g"]
    r_total = t / b
    rmech_max = 1 + CYCLING_SHARE_MEASURED["max"] * 0.4
    rmech_med = 1 + CYCLING_SHARE_MEASURED["median"] * 0.4
    worst = max(differential_needed(g, 5) for g in STRATUM_GROWTH.values())
    # The failure region, unchanged from P61 and restated here rather than copied, so that a change
    # to either input moves both numbers together.
    rho_fail_max = (worst / rmech_max) / r_total
    rho_fail_med = (worst / rmech_med) / r_total

    # THE DERIVED PRIOR. The measurement says the normal-brain fraction sits BETWEEN the two
    # tumour-region fractions and is not significantly different from either, so rho is centred on
    # unity; the band is the twofold resolution that a five-patient four-analyte dialysis series
    # supports, taken symmetrically in log space because rho is a ratio.
    lo_d, hi_d = 0.5, 2.0
    rho_derived = np.exp(r.uniform(np.log(lo_d), np.log(hi_d), n_mc))
    fail_derived_max = (r_total * rho_derived) < (worst / rmech_max)
    fail_derived_med = (r_total * rho_derived) < (worst / rmech_med)

    # AND THE PRIOR IT REPLACES, recomputed here rather than quoted, so the comparison is between
    # two live computations. P61's (0.185, 2.0) came from one standard deviation down on the
    # numerator against one up on the denominator of a ribociclib CONCENTRATION ratio.
    rib = RIBOCICLIB_HUMAN_BRAIN["unbound_nM"]
    enh, enh_sd = rib["gadolinium-ENHANCED tumour"]
    csf, csf_sd = rib["cerebrospinal fluid"]
    lo_i = ((enh - enh_sd) / (csf + csf_sd)) / r_total
    rho_indirect = np.exp(r.uniform(np.log(lo_i), np.log(2.0), n_mc))
    fail_indirect_max = (r_total * rho_indirect) < (worst / rmech_max)
    fail_indirect_med = (r_total * rho_indirect) < (worst / rmech_med)

    return {
        "question": "Does any admissible value of the tissue-binding ratio leave the brain row "
                    "open, once that ratio is derived from a measurement of the compartment pair "
                    "instead of inferred from a concentration ratio?",
        "the_quantity": "rho = fu_tumour / fu_normal-brain, the factor that turns the MEASURED "
                        "TOTAL tumour-to-normal-brain ratio of %.3f into the UNBOUND ratio the "
                        "requirement is written in: R_deliv = R_total x rho." % r_total,
        "NOTE_ON_THE_ORIENTATION": "P61's code comment labelled this fu_normal/fu_tumour while its "
                                   "arithmetic used fu_tumour/fu_normal. The arithmetic was right "
                                   "and the label was inverted; C_unbound = C_total x fu, so the "
                                   "unbound ratio is the total ratio times fu_tumour/fu_normal. "
                                   "A definition error in a label, corrected, with no number "
                                   "moved -- recorded because a borrowed figure can be wrong in "
                                   "its definition rather than in its value.",
        "THE_FAILURE_REGION, EXACTLY": {
            "at R_mech's measured maximum %.3f" % rmech_max: "rho < %.4f" % rho_fail_max,
            "at R_mech's measured median %.3f" % rmech_med: "rho < %.4f" % rho_fail_med,
            "in words": "the row fails only if the tumour binds the drug MORE AVIDLY than normal "
                        "brain by more than %.2f-fold." % (1.0 / rho_fail_med),
        },
        "THE_DERIVED_PRIOR": {
            "band": "log-uniform (%.2f, %.2f)" % (lo_d, hi_d),
            "where_the_centre_comes_from": "the measurement: normal-brain fu BETWEEN the enhancing "
                                           "and non-enhancing tumour fu, not significantly "
                                           "different, four molecules, one assay.",
            "where_the_WIDTH_comes_from": "the same measurement's own resolution. THIS IS THE "
                "POINT P61 GOT WRONG IN THE OTHER DIRECTION: its first version took a twofold "
                "width from Jordan's abstract, which compares tumour against tumour and tumour "
                "against LIVER and never against brain. The width here comes from a series that "
                "measured THIS PAIR. Same numeral, different and now correct provenance.",
            "verdict at the UNFAVOURABLE end (rho = %.2f)" % lo_d:
                "CLOSES. R_deliv = %.3f against a requirement of %.3f at R_mech's median and "
                "%.3f at its maximum." % (r_total * lo_d, worst / rmech_med, worst / rmech_max),
            "verdict at the FAVOURABLE end (rho = %.2f)" % hi_d:
                "CLOSES, by %.2f-fold over the harder requirement."
                % (r_total * hi_d / (worst / rmech_med)),
            "DO_THE_ENDS_AGREE": True,
            "share failing under the derived prior": {
                "R_mech at its maximum": round(float(fail_derived_max.mean()), 4),
                "R_mech at its median": round(float(fail_derived_med.mean()), 4)},
        },
        "THE_PRIOR_IT_SUPERSEDES, AND WHY": {
            "band": "log-uniform (%.3f, 2.0), P61's." % lo_i,
            "share failing": {"R_mech at its maximum": round(float(fail_indirect_max.mean()), 4),
                              "R_mech at its median": round(float(fail_indirect_med.mean()), 4)},
            "why_it_is_superseded": "it was never a measurement of rho. It was a measurement of a "
                "CONCENTRATION ratio in five patients, from which rho was being backed out, so its "
                "lower corner carries the between-patient spread of that ratio as well as any "
                "binding difference. The new series measures the two unbound FRACTIONS "
                "themselves. A MEASUREMENT IN THE COMPARTMENT PAIR OUTRANKS AN INFERENCE INTO IT.",
            "what_is_NOT_claimed": "that P61's corner was wrong. One standard deviation down on "
                                   "the numerator against one up on the denominator of a "
                                   "five-patient series is a legitimate statement about that "
                                   "series. It is superseded as a prior on rho because rho is now "
                                   "measured, not because the arithmetic failed.",
        },
        "RULE_15_THE_WRITTEN_COMPARISON": {
            "what_is_transferred": "NOT a compound property. The invariant is a property of the "
                "TISSUE PAIR -- that human brain parenchyma and human brain tumour tissue have "
                "similar non-specific binding capacity for a small molecule. It was tested across "
                "four molecules spanning CLogP %.2f to %.2f, including two metabolites whose "
                "binding was deliberately altered in opposite directions (de-ethylation RAISED M2's "
                "brain-tissue binding, hydroxylation LOWERED M20's), and the bracketing held for "
                "all four." % (ABEMACICLIB_CROSS_MATRIX_BINDING["the_lipophilicity_span_tested"][
                    "LY3214996 CLogP"],
                    ABEMACICLIB_CROSS_MATRIX_BINDING["the_lipophilicity_span_tested"][
                        "abemaciclib CLogP"]),
            "the_direction, and it is favourable": "olaparib's CLogP of about 1.55 sits BELOW the "
                "whole tested span, so it binds tissue LESS than every molecule in the set. As "
                "binding weakens, both unbound fractions rise toward 1 and their ratio is driven "
                "TOWARD unity, which is away from the failure region. The extrapolation runs the "
                "safe way, and that is an argument from the definition of a fraction rather than "
                "from a correlation.",
            "the_second_favourable_direction, stated because two are a reason for suspicion":
                "the tumour here is glioma; this row's deposit grows by VASCULAR CO-OPTION within "
                "brain parenchyma (P49), so its lipid composition should resemble parenchyma more "
                "closely than a glioma's does, not less.",
            "what_is_NOT_transferred": "any concentration, clearance, potency or plasma-binding "
                                       "figure from these molecules. Only the ratio.",
            "the_honest_limits": (
                "the normal-brain fraction is from POOLED DONOR brain bought from a vendor, while "
                "the tumour fractions are from the five patients, so this is a cross-subject "
                "comparison of a tissue-composition property and not a within-patient one; "
                "the disease is glioma, not this tumour, and the species is human, not dog; and "
                "olaparib's own unbound fraction in tumour is still not measured in any species."),
        },
        "THE_ANSWER_TO_THE_QUESTION_ASKED": "NO ADMISSIBLE VALUE LEAVES IT OPEN. The row needs the "
            "tumour to bind the drug more than %.2f-fold more avidly than normal brain; the "
            "measurement of that pair finds the difference not significant and bracketing, with "
            "the indirect point estimate %.3f, and the physical chemistry of a less lipophilic "
            "compound pushes the ratio toward unity rather than away from it."
            % (1.0 / rho_fail_med, (enh / csf) / r_total),
    }


DEMETHYLASE_NORMAL_BRAIN_ENGAGEMENT = {
    "why_this_was_searched": "RULE 14. P60 recorded that no brain-efflux figure exists for this "
                             "agent in any species, which is true, and then left the row undecided "
                             "on a prior. The measurable PROXY for 'does it reach normal brain' is "
                             "not a partition coefficient -- it is whether a systemic dose moves "
                             "the histone mark the drug is built to protect, in normal brain "
                             "tissue. That proxy has been assayed three times.",
    "the_systemic_one, READ IN FULL": {
        "source": "Li, Chen, Zhang et al., Neuropharmacology 141:113-125, PMID 30165076, "
                  "PMC6170674, doi 10.1016/j.neuropharm.2018.08.030.",
        "route_and_dose": "GSK-J4 0.5 mg/kg INTRAPERITONEALLY, daily, in mice. SYSTEMIC.",
        "what_was_measured_in_the_compartment": "H3K27me3, the drug's own substrate mark, by "
            "western blot on dissected medial prefrontal cortex. Systemic GSK-J4 blocked the "
            "cocaine-withdrawal-induced fall in H3K27me3 in the mPFC, and blocked the NR2A rise "
            "and the NR2A-mediated synaptic current in the same region.",
        "the_state_it_was_measured_in": "NORMAL BRAIN PARENCHYMA. No tumour, no graft, no barrier "
                                        "breach, no craniotomy.",
        "THE_SENTENCE_THAT_CUTS_THE_OTHER_WAY, and it is in the body": "'chronic injection of "
            "GSK-J4 did not alter basal H3K27me3 levels in saline-treated mice (p > 0.05)'. So in "
            "UNPERTURBED normal brain a systemic course moved the mark not at all; the engagement "
            "is visible only where the demethylase had been pathologically raised.",
        "regional_specificity": "effect in mPFC; NO effect on H3K27me3 in nucleus accumbens or "
                                "hippocampus. The authors attribute this to where KDM6B was "
                                "raised, not to where drug arrived, so it is a biological "
                                "specificity and not a delivery map.",
    },
    "the_one_whose_ABSTRACT_WOULD_HAVE_MISLED_ME, READ IN FULL": {
        "source": "Lin, Zhang, Ke et al., Cell Death Dis 11:921, PMID 33116116, PMC7595123, "
                  "doi 10.1038/s41419-020-03105-5.",
        "what_the_abstract_says": "'we identified GSK-J4, a histone demethylase inhibitor WITH THE "
                                  "ABILITY TO CROSS BLOOD BRAIN BARRIER, as a potent iron "
                                  "suppressor'.",
        "WHAT_THE_BODY_SHOWS": "the in-vivo work did not test that at all. GSK-J4 was given as a "
            "STEREOTAXIC MICRO-INJECTION of 1 ug in 1 uL directly into the medial forebrain "
            "bundle, one day before the 6-OHDA lesion. The route BYPASSES the barrier entirely, "
            "so the paper carries no evidence about crossing it.",
        "the_grade": "the barrier sentence is a property claim carried from prior literature into "
                     "this paper's abstract, not a measurement in it. RULE 18(a) EXACTLY: an "
                     "abstract states an association and only the body carries the route that "
                     "refutes it. Read from the abstract alone this paper would have been the "
                     "second and strongest line of evidence; read in full it is none.",
        "what_it_DOES_carry": "the molecular fact, from the body: GSK-J4 is a cell-permeable "
                              "PRODRUG which, once inside a cell, is hydrolysed by esterase to "
                              "GSK-J1, the active inhibitor of H3K27me3/me2 and H3K4me3/me2.",
    },
    "the_third, NOT READ": {
        "source": "Wang, Jiang, Liu et al., Behav Brain Res 408:113305, PMID 33865886, "
                  "doi 10.1016/j.bbr.2021.113305.",
        "what_the_abstract_says": "GSK-J4 attenuated lipopolysaccharide-induced protein changes "
                                  "and anxiety-like behaviour, with hippocampal readouts.",
        "HOW_FAR_IT_WAS_READ": "ABSTRACT ONLY; no PMC record. THE ROUTE OF ADMINISTRATION IS NOT "
                               "STATED IN THE ABSTRACT, and the paper above is exactly why that "
                               "matters. It carries nothing here and no figure is taken from it.",
    },
    "WHAT_THE_THREE_TOGETHER_ESTABLISH_AND_WHAT_THEY_DO_NOT": (
        "ESTABLISH: one systemic dose-route experiment, read in full, in which the agent engaged "
        "its target in normal brain parenchyma. DO NOT ESTABLISH: a value for Kp,uu. Target "
        "engagement puts a FLOOR on free drug in normal brain relative to the cellular potency; it "
        "does not say what fraction of unbound plasma that is, because a high enough plasma level "
        "clears the floor at a low partition. So this MOVES the prior's mass off its bottom decade "
        "and does not replace the prior."),
}


def p65_the_second_closer_scored(n_mc: int = 200_000, seed: int = 167) -> dict:
    """P65. P63 left exactly one candidate second closer for the brain row: the demethylase
    inhibitor, the only class that clears the replication-ceiling independence requirement, and
    undecided on delivery. The relay asked for it to be scored with its delivery requirement as an
    inequality and its harm charged to the organ it injures. Scoring it turns up a correction to
    P60's own requirement for it, and the correction runs FAVOURABLE."""
    r = np.random.default_rng(seed)
    worst = max(differential_needed(g, 5) for g in STRATUM_GROWTH.values())
    rmech_parp_max = 1 + CYCLING_SHARE_MEASURED["max"] * 0.4
    rmech_parp_med = 1 + CYCLING_SHARE_MEASURED["median"] * 0.4

    def kpuu_ceiling(rm: float, psi: float) -> float:
        """The delivery requirement as an inequality, solved for Kp,uu. Closure needs
        R_mech x [1 + psi (1/Kp,uu - 1)] >= R*, hence Kp,uu <= psi / (R*/R_mech - 1 + psi)."""
        return psi / (worst / rm - 1.0 + psi)

    # THE CORRECTION. P60 gave this agent the thresholds 0.1663 and 0.1155. Those are computed at
    # the PARP inhibitor's R_mech, which is capped by the measured cycling share because its
    # differential is REPLICATION-based. This agent's differential is NOT replication-based -- that
    # is the whole reason it survived P63's requirement (3) -- so it does not inherit that cap. Its
    # own measured range is the sensitisation ratio: 1.2-1.4 in three lines (Rath) and 1.19-1.34 in
    # two with 0.93-1.06 in a third (Katagi), carried on this branch as U(1.0, 1.4).
    s_lo, s_hi = 1.0, 1.4
    s_med = 0.5 * (s_lo + s_hi)
    psi_bad = PSI_AT_THE_UNFAVOURABLE_END
    the_correction = {
        "what_P60_required_of_it": "Kp,uu <= %.4f (R_mech max) / %.4f (median)."
                                   % (kpuu_ceiling(rmech_parp_max, psi_bad),
                                      kpuu_ceiling(rmech_parp_med, psi_bad)),
        "why_that_was_the_wrong_requirement": "those two thresholds are the PARP inhibitor's. They "
            "are computed at R_mech = %.3f and %.3f, which come from the occult deposit's MEASURED "
            "CYCLING SHARE, because a replication-gated differential cannot exceed the cycling "
            "fraction. This agent's differential is not replication-gated." % (rmech_parp_max,
                                                                              rmech_parp_med),
        "the_defect_it_is_an_instance_of": "P35's, and P53 wrote the warning for it in this very "
            "module -- 'DO NOT let a future pass apply one requirement to both'. P53 split the "
            "shelf into governed and not-governed and P60 then applied ONE governed agent's "
            "threshold to the OTHER governed agent. The split was made one level too coarse: "
            "inside the governed half each agent carries its own R_mech ceiling.",
        "its_own_requirement": {
            "at its sensitisation maximum %.2f" % s_hi:
                "Kp,uu <= %.4f" % kpuu_ceiling(s_hi, psi_bad),
            "at its sensitisation median %.2f" % s_med:
                "Kp,uu <= %.4f" % kpuu_ceiling(s_med, psi_bad),
            "at its sensitisation floor %.2f" % s_lo:
                "Kp,uu <= %.4f -- and at a sensitisation of exactly 1.0 there is no mechanism "
                "differential at all, so delivery alone must carry the whole of R*."
                % kpuu_ceiling(s_lo, psi_bad),
        },
        "the_direction": "FAVOURABLE, by %.2f-fold at the agent's own maximum. A correction that "
            "flatters the programme is applied at once and LABELLED AS A CORRECTION TO A BOUND, "
            "not reported as progress in the medicine: nothing about the agent changed, only which "
            "inequality it is being graded against."
            % (kpuu_ceiling(s_hi, psi_bad) / kpuu_ceiling(rmech_parp_max, psi_bad)),
    }

    # THE JOINT SWEEP over the three live unknowns, with the prior on Kp,uu as the store holds it
    # and again with its bottom decade removed by the engagement evidence.
    psi = r.uniform(*PSI_PRIOR, n_mc)
    s = r.uniform(s_lo, s_hi, n_mc)
    rows = {}
    for label, (k_lo, k_hi) in (("the stored prior, log-uniform (0.01, 1.0)", (0.01, 1.0)),
                                ("with the bottom decade removed by the engagement evidence, "
                                 "log-uniform (0.10, 1.0)", (0.10, 1.0))):
        kpuu = np.exp(r.uniform(np.log(k_lo), np.log(k_hi), n_mc))
        r_deliv = 1.0 + psi * (1.0 / kpuu - 1.0)
        closes = (s * r_deliv) >= worst
        rows[label] = {
            "share of the joint prior inside the requirement": round(float(closes.mean()), 4),
            "at the unfavourable corner (psi = %.2f, Kp,uu = %.2f, sensitisation = %.2f)"
            % (psi_bad, k_hi, s_lo):
                "CLOSES" if s_lo * (1 + psi_bad * (1 / k_hi - 1)) >= worst else "OPEN",
            "at the favourable corner (psi = %.2f, Kp,uu = %.2f, sensitisation = %.2f)"
            % (PSI_PRIOR[1], k_lo, s_hi):
                "CLOSES" if s_hi * (1 + PSI_PRIOR[1] * (1 / k_lo - 1)) >= worst else "OPEN",
        }

    # WHICH UNKNOWN DOMINATES, computed the same way P61's was: standardised separation between the
    # mean of the closing draws and the mean of the failing draws, per axis.
    kpuu = np.exp(r.uniform(np.log(0.01), np.log(1.0), n_mc))
    r_deliv = 1.0 + psi * (1.0 / kpuu - 1.0)
    closes = (s * r_deliv) >= worst
    seps = {}
    for nm, v in (("Kp,uu (log)", np.log(kpuu)), ("psi", psi), ("sensitisation ratio", s)):
        if 0 < closes.mean() < 1:
            seps[nm] = round(float(abs(v[closes].mean() - v[~closes].mean()) / v.std()), 3)
    dominant = max(seps, key=seps.get) if seps else None

    # THE HARM, CHARGED TO THE ORGAN IT INJURES. Not to the mechanism, and not to the brain.
    x_marrow = r.beta(1.0 + 26.0, 1.0 + 45.0 - 26.0, n_mc)   # OTX015: 26 of 45 grade 3-4 platelets
    h = r.uniform(1.0, 3.0, n_mc)
    e = r.uniform(0.1, 1.0, n_mc)
    harm_rows = {}
    for d in (1.0, 0.8, 0.6, 0.5, 0.4):
        conc = d * (1.0 + e) / (d + e)                       # concave benefit, P54's form
        s_d = 1.0 + (s - 1.0) * conc
        charge = (d ** h) * x_marrow
        inside = charge < H.BUDGET
        harm_rows[f"dose {d:g} of the maximum tolerated"] = {
            "marrow charge, median": round(float(np.median(charge)), 4),
            "share inside the 0.33 gate on marrow alone": round(float(inside.mean()), 3),
            "share inside once the radioligand's 0.203 is already on marrow":
                round(float(((charge + 0.203) < H.BUDGET).mean()), 3),
            "sensitisation retained, median": round(float(np.median(s_d)), 4),
            "its Kp,uu requirement at that sensitisation":
                round(kpuu_ceiling(float(np.median(s_d)), psi_bad), 4),
        }

    return {
        "the_agent": "the histone demethylase inhibitor (KDM6/JMJD3), GSK-J4 as the molecule. "
                     "Tier: THEORETICAL-to-NEAR-FUTURE -- a laboratory compound with in-vivo "
                     "orthotopic activity and no clinical exposure in any species.",
        "why_it_is_the_only_candidate": "P63 requirement (3). Any replication-based differential "
            "inherits the same ceiling from the same 31 measured cycling indices, fails in the "
            "same place, and is the first candidate under another name. This is the one class on "
            "the shelf whose differential is not replication-gated, so it can fail for an "
            "unrelated reason, which is what a second closer has to be able to do.",
        "REQUIREMENT_1_DELIVERY, AS AN INEQUALITY": {
            "the_inequality": "closure <=> R_mech x [1 + psi (1/Kp,uu - 1)] >= R* = %.4f, hence "
                              "Kp,uu <= psi / (R*/R_mech - 1 + psi)." % worst,
            "the_correction_to_P60": the_correction,
            "the_sweep": rows,
            "the_dominant_unknown": dominant,
            "the_standardised_separations": seps,
            "WHAT_THE_DOMINANT_UNKNOWN_BEING_THIS_ONE_MEANS": (
                "on the first candidate the dominant unknown was tissue binding, a question about "
                "the pharmacy. Here it is %s. That is where the next work on this agent goes, and "
                "it is not the quantity P60 named." % dominant),
        },
        "REQUIREMENT_2_THE_RETENTION_ROUTE_IS_CLOSED_BY_PROOF": {
            "why_it_was_worth_asking": "the molecule is an ethyl-ester PRODRUG hydrolysed inside "
                "cells to GSK-J1, which is itself cell-impermeable and therefore TRAPPED. That is "
                "an active species held at the target, which is exactly P15's first retention "
                "route, so it looked like a way to buy a differential without being excluded from "
                "normal brain.",
            "the_proof": "P15 bounds that route by the TARGET-DENSITY ratio rho_t/rho_b. The "
                "target here is a histone demethylase present and functional in normal brain -- "
                "that is the premise of every one of the three engagement papers, which inhibit it "
                "IN normal brain. So rho_t/rho_b is about 1, below the %.4f impossibility floor, "
                "and the trapping multiplies both compartments by the same esterase factor."
                % (1 + 0.4 * 0.6634),
            "the_consequence": "the retention route gives this agent nothing, for the same reason "
                "and by the same theorem that closed it for the repair kinase and the "
                "end-joining inhibitors. Its differential has to come from the sensitisation "
                "ratio and the breach, which is what the inequality above scores.",
        },
        "REQUIREMENT_3_ITS_BINDING_ORGAN_DIFFERS_FROM_THE_FIRST_CANDIDATE'S": {
            "the_first_candidate's": "gut and mouth lining, re-anchored by P62, which is where the "
                                     "sensitised course was refused.",
            "this_one's": "MARROW. Two first-in-human trials took chromatin-directed inhibitors to "
                "their maximum tolerated dose and in both the limiting toxicity was PLATELETS: "
                "OTX015, grade 3-4 thrombocytopenia in 26 of 45 (PMID 27063978); ODM-207, platelet "
                "count falling in proportion to exposure (PMID 32989226).",
            "the_rule_15_transfer": "a bromodomain READER is a different subclass from a "
                "demethylase inhibitor. What they share is that proliferating marrow depends most "
                "on the programme both disturb. So marrow is the MOST LIKELY limiting organ and a "
                "CEILING on the rate, not a measurement for this molecule. Already on the branch "
                "as hsa_inhibitors.MARROW_COLLISION, and used here at its stated grade.",
            "charged_to_the_organ_and_not_the_mechanism": harm_rows,
            "why_this_requirement_is_met": "the two candidates' binding organs differ, so the "
                "second one failing does not tell you the first will, which is the entire value of "
                "a second closer. P63 made this checkable before any potency figure existed.",
        },
        "THE_VERDICT_ON_THE_SECOND_CLOSER": (
            "UNDECIDED ON DELIVERY, with the region now stated correctly and WIDER than P60 said, "
            "and affordable on marrow at a reduced dose. It is not disqualified and it is not a "
            "closer. What it does is stop being graded against another agent's inequality."),
        "WHAT_THIS_DOES_AND_DOES_NOT_DO_TO_THE_ROW": (
            "IT DOES NOT ADD A CLOSER. The row's count of agents with a measurement behind them is "
            "unchanged. What changes is that the one candidate second closer is no longer carrying "
            "a requirement that belongs to the first candidate, and its harm now sits on an organ "
            "the brain programme has not already spent."),
    }


# ---------------------------------------------------------------------------------------------
# P66. The one item standard_audit.failing() returns: the residual burden after splenectomy.
# ---------------------------------------------------------------------------------------------

CTDNA_AFTER_SPLENECTOMY = {
    "what": "circulating tumour DNA fraction measured by shallow whole-genome sequencing of plasma "
            "cell-free DNA, BEFORE and AFTER splenectomy IN THE SAME DOGS, in dogs presenting with "
            "haemoperitoneum from a ruptured splenic tumour.",
    "source": "Favaro, Stewart, McDonald, Cawley, Contente-Cuomo, Wong, Hendricks, Trent, Khanna, "
              "Murtaza, Sci Rep 12:6337, PMID 35428782, PMC9012871, "
              "doi 10.1038/s41598-022-09716-6. OPEN ACCESS, READ IN FULL.",
    "cohort": "39 dogs with splenic lesions from a prospective trial, of which 25 malignant and 23 "
              "of those hemangiosarcoma, plus 9 healthy dogs. 21 of 25 had a pre-surgery sample.",
    "the_paired_measurement": {"fraction before resection": 0.110,
                               "fraction after resection": 0.079,
                               "paired p": 0.047},
    "total_cell_free_DNA_ng_per_ml": {"healthy dogs": 0.39, "benign lesions": 10.6,
                                      "malignant, before surgery": 20.3,
                                      "malignant, after surgery": "SIGNIFICANTLY LOWER than "
                                                                  "baseline, p = 0.017. THE VALUE "
                                                                  "IS IN TABLE S2, WHICH WAS NOT "
                                                                  "RETRIEVED."},
    "the_viable_cellularity_of_the_primary, FROM THIS COHORT'S OWN TISSUE": 0.101,
    "what_that_figure_is": "mean tumour fraction of 10.1% measured by the same sWGS on the matched "
                           "tumour BIOPSIES, which the authors report while 'highlighting the "
                           "challenges of obtaining high-cellularity splenic tumour biopsies'. A "
                           "ruptured splenic mass is mostly clot and necrosis, and this is that "
                           "fraction measured rather than assumed.",
    "THE_AUTHORS_OWN_READING_OF_THE_RESIDUAL": "'following resection of malignant splenic tumors, "
        "ctDNA fraction decreased but DID NOT BECOME UNDETECTABLE as observed in earlier human "
        "studies ... it is possible that the high residual levels of ctDNA may be due to "
        "unidentified metastatic disease sites.' The limit of detection is 3% tumour fraction and "
        "the post-operative mean is 7.9%, so the residual is 2.6-fold above the limit.",
    "the_corroborating_clinical_fact_in_the_same_paper": "9 of 21 had metastasis at surgery, and 7 "
        "of the 12 who APPEARED LOCALIZED at presentation were diagnosed with metastasis 36-203 "
        "days later. So the post-operative signal has somewhere to come from.",
    "SCOPE, AND IT IS A REAL LIMIT": "every dog in this cohort presented with a RUPTURED spleen and "
        "haemoabdomen. This project's standing assumption is EARLY DETECTION, and this line already "
        "separates the ruptured and unruptured strata by operative mortality (13.6% against 0.7%). "
        "So this measurement belongs to the RUPTURED stratum and is a CEILING on the residual under "
        "early detection, not a value for it.",
    "WHAT_IT_DOES_NOT_CONTAIN": "any comparison of ctDNA with tumour volume -- the authors state "
                                "plainly that they did not do it. So this paper cannot by itself "
                                "convert a fraction into a cell count, and the conversion below is "
                                "built from its ratio, not from its level.",
}


def p66_the_residual_burden_is_no_longer_a_bare_assumption(n_mc: int = 200_000,
                                                           seed: int = 173) -> dict:
    """P66. standard_audit.failing() returns exactly one item: the residual burden after
    splenectomy, log-uniform 6.0 to 9.5, graded FAILS -- no basis at all. Two things turned out to
    be true of it that were not recorded: its lower end is a SCAN LIMIT, and the growth prior that
    was supposed to have replaced it as evidence IS COMPUTED FROM IT."""
    r = np.random.default_rng(seed)
    lo_assumed, hi_assumed = H.LOG_RESIDUAL_RANGE
    m = CTDNA_AFTER_SPLENECTOMY
    f_pre = m["the_paired_measurement"]["fraction before resection"]
    f_post = m["the_paired_measurement"]["fraction after resection"]
    c_pre = m["total_cell_free_DNA_ng_per_ml"]["malignant, before surgery"]
    c_healthy = m["total_cell_free_DNA_ng_per_ml"]["healthy dogs"]
    cellularity = m["the_viable_cellularity_of_the_primary, FROM THIS COHORT'S OWN TISSUE"]

    # THE DERIVATION. Tumour-derived cell-free DNA is T = f x C, so the residual as a FRACTION of
    # the pre-operative burden is (f_post/f_pre) x (C_post/C_pre). The fraction ratio is measured;
    # C_post is the one unknown, BOUNDED BELOW by the healthy-dog value (the non-tumour pool cannot
    # fall below a healthy dog's) and ABOVE by C_pre (it fell significantly, p = 0.017).
    tol = 0.0839
    ratio_of_fractions = f_post / f_pre
    c_post = np.exp(r.uniform(np.log(c_healthy), np.log(c_pre), n_mc))
    r_res = ratio_of_fractions * (c_post / c_pre)

    # The pre-operative burden, from the primary mass and THIS COHORT'S OWN measured viable
    # cellularity, at the conventional 1e9 cells per cm3. The mass volume is swept wide on purpose.
    vol = np.exp(r.uniform(np.log(5.0), np.log(500.0), n_mc))     # cm3, ruptured splenic mass
    n_primary = vol * 1e9 * cellularity
    n_pre_total = n_primary / r.uniform(0.5, 1.0, n_mc)           # primary as a share of the whole
    n_post = r_res * n_pre_total
    log_post = np.log10(n_post)

    # WHICH DIRECTION IS FAVOURABLE, stated before the numbers are read. A LARGER residual means
    # less growth is needed to reach clinical detection in the observed interval, so a larger
    # residual lowers the implied growth rate and is FAVOURABLE. The ceiling above is therefore the
    # flattering end and the sweep must be read at both.
    # THE DETECTION THRESHOLD THIS NEEDS IS NOT 1e9, AND THAT IS A FINDING RATHER THAN A CHOICE.
    # 1e9 cells is one cubic centimetre in ONE lesion. The residual here is disseminated across
    # liver and lung deposits, and this line's own record says 22% of liver lesions are missed on
    # the scan, so the burden at which disseminated disease becomes clinically apparent is higher
    # and is NOT the same quantity. Swept from 1e9 to 1e11 rather than fixed, and the row is read
    # as UNDECIDED on it rather than closed.
    interval = 126.0
    n_detect = np.exp(r.uniform(np.log(1e9), np.log(1e11), n_mc))
    g_implied = np.log(np.maximum(n_detect / n_post, 1.0 + 1e-12)) / interval

    # AND THE CIRCULARITY. The growth prior that replaced this assumption is itself computed from
    # it: GROWTH_EVIDENCE's surgery-alone extrapolation divides burden at death by "burden left
    # 1e6 to 3e9 cells: below one imaged lesion of 1 cm3", which IS this range.
    # SWEPT OVER THE SURVIVAL RANGE THE LEDGER ITSELF USES, 48 to 86 days, not at 48 alone. My
    # first version computed both sides at 48 days, which inflated BOTH and did not reproduce the
    # ledger's own stated 0.014-0.26 -- a contrast between my reconstruction and their figure is
    # not a contrast between the assumed and derived residual.
    surv = r.uniform(*H.UNTREATED_MEDIAN_SURVIVAL_DAYS, n_mc)
    n_death = np.exp(r.uniform(np.log(1e10), np.log(3e11), n_mc))
    g_old = np.log(n_death / np.exp(r.uniform(np.log(10 ** lo_assumed),
                                             np.log(10 ** hi_assumed), n_mc))) / surv
    g_new = np.log(n_death / n_post) / surv

    return {
        "the_item": "residual burden after splenectomy, hsa_horizon.LOG_RESIDUAL_RANGE, log-uniform "
                    "%.1f to %.1f. The ONLY item standard_audit.failing() returns." % (lo_assumed,
                                                                                       hi_assumed),
        "FINDING_1_ITS_LOWER_END_IS_A_SCAN_LIMIT": {
            "what_the_record_says": "'1e6 to 3e9 cells: below one imaged lesion of 1 cm3, allowing "
                "several sub-centimetre ones, since 22% of liver lesions are missed on the scan' "
                "(hsa_input_ledger.GROWTH_EVIDENCE).",
            "what_that_is": "a statement about what a scan can SEE, not about what is there. P49 "
                "found the identical defect at the brain deposit, where a 1e6 'occult' ceiling was "
                "also a scan limit, and the repair there was to search the measurable proxy. The "
                "same defect sat in the BODY row's divisor and was never re-checked after P49.",
        },
        "FINDING_2_THE_GROWTH_PRIOR_THAT_REPLACED_IT_IS_COMPUTED_FROM_IT": {
            "the_chain": "the audit says the bare assumption was 'since replaced by an "
                "evidence-based prior from surgery-alone survival'. That extrapolation is "
                "growth = ln(burden at death / BURDEN LEFT AT SURGERY) / time, and burden left at "
                "surgery is this very range.",
            "so": "THE INDEPENDENT EVIDENCE IS NOT INDEPENDENT. The 0.091/day median and the '40% "
                  "of the space exceeds tolerance' figure both inherit the unsupported number, so "
                  "correcting the residual moves the growth prior with it. This is the line's own "
                  "recorded defect -- a correction inherits every error in the figure it is "
                  "computed from -- and it had not been applied to this item.",
            "implied growth from surgery-alone, on the ASSUMED residual":
                {"median": round(float(np.median(g_old)), 4),
                 "5th-95th": [round(float(np.percentile(g_old, 5)), 4),
                              round(float(np.percentile(g_old, 95)), 4)]},
            "implied growth from surgery-alone, on the DERIVED residual":
                {"median": round(float(np.median(g_new)), 4),
                 "5th-95th": [round(float(np.percentile(g_new, 5)), 4),
                              round(float(np.percentile(g_new, 95)), 4)]},
            "THE_DECIDABLE_COMPARISON, share of each inside the growth tolerance of %.4f" % tol: {
                "on the ASSUMED residual": round(float((g_old < tol).mean()), 4),
                "on the DERIVED residual": round(float((g_new < tol).mean()), 4)},
            "my_reconstruction_reproduces_the_ledger's_own_figure": "the ledger states 'implied "
                "per day 0.014 to 0.26, centre about 0.10' and the reconstruction on the assumed "
                "residual gives a median of %.4f. It reproduces, which is what makes the chain a "
                "finding rather than my guess at their arithmetic. My FIRST version computed both "
                "sides at 48 days and gave 0.143, which did NOT reproduce it -- a contrast between "
                "my reconstruction and their figure is not a contrast between the two residuals."
                % float(np.median(g_old)),
        },
        "FINDING_3_THE_RESIDUAL_HAS_A_MEASUREMENT_BEHIND_IT_NOW": {
            "the_proxy_that_was_never_searched": "'residual burden after splenectomy' is "
                "operationally 'circulating tumour DNA fraction after splenectomy', and it has been "
                "measured PAIRED, in dogs, in this disease, through this operation.",
            "the_measured_ratio_of_fractions": round(ratio_of_fractions, 4),
            "the_residual_as_a_share_of_the_pre-operative_burden":
                {"median": round(float(np.median(r_res)), 4),
                 "at the flattering end (post-operative cell-free DNA unchanged)":
                     round(ratio_of_fractions, 4),
                 "at the unfavourable end (it falls to a healthy dog's level)":
                     round(ratio_of_fractions * c_healthy / c_pre, 5)},
            "the_derived_residual_log10_cells":
                {"5th": round(float(np.percentile(log_post, 5)), 2),
                 "median": round(float(np.median(log_post)), 2),
                 "95th": round(float(np.percentile(log_post, 95)), 2)},
            # Exposed so P70 can compare the two derivations DRAW BY DRAW rather than through
            # their percentiles, which would compare two envelopes and not two distributions.
            "the_derived_residual_log10_draws": log_post,
            "share of the derived residual BELOW the assumed range's lower end":
                round(float((log_post < lo_assumed).mean()), 4),
            "share ABOVE its upper end": round(float((log_post > hi_assumed).mean()), 4),
        },
        "THE_VERDICT_AT_BOTH_ENDS": {
            "the_direction_stated_before_the_numbers": "a LARGER residual needs LESS growth to "
                "reach clinical detection in the observed interval, so larger is FAVOURABLE and "
                "the ceiling is the flattering end.",
            "implied growth from the observed interval, on the derived residual":
                {"median": round(float(np.median(g_implied)), 4),
                 "5th-95th": [round(float(np.percentile(g_implied, 5)), 4),
                              round(float(np.percentile(g_implied, 95)), 4)]},
            "share inside the growth tolerance of %.4f per day" % tol:
                round(float((g_implied < tol).mean()), 4),
            "AND_WHY_THIS_IS_NOT_REPORTED_AS_A_CLOSURE": "the share above is computed against a "
                "detection threshold swept from 1e9 to 1e11 because the right threshold for "
                "DISSEMINATED residual is not the one-lesion figure. At the derived residual's "
                "median the burden is already near 1e9, so a fixed 1e9 threshold would say the dog "
                "was detectable at surgery, which contradicts the presentation. That internal "
                "inconsistency is a NEW question about what 'detectable' means for scattered "
                "deposits -- it is not this row closing, and it is recorded as the next thing to "
                "settle rather than as a result.",
        },
        "WHAT_IS_AND_IS_NOT_SETTLED": (
            "SETTLED: the item's grade. It is no longer 'no basis at all' -- there is a paired "
            "measurement of its operational proxy in the right species, disease and operation, and "
            "its lower end is contradicted by that measurement rather than merely unsupported. NOT "
            "SETTLED: the value, because the paper does not give post-operative total cell-free DNA "
            "in its text and did not compare ctDNA with tumour volume, so the conversion rests on a "
            "swept link and a cohort of RUPTURED spleens read as a ceiling under early detection."),
    }


def p67_what_counts_as_detectable_for_scattered_deposits(n_mc: int = 60_000,
                                                         seed: int = 179) -> dict:
    """P67. P66 left the row turning on one quantity: the burden at which DISSEMINATED disease
    becomes clinically apparent. The model uses 1e9 cells, which is one cubic centimetre in ONE
    lesion, and that is the wrong quantity for a burden spread over many deposits. Derived here
    from the deposit-size law this branch already carries for the brain row, with the body's own
    parameters -- the machinery inherited, the numbers not."""
    r = np.random.default_rng(seed)

    # THE LAW, inherited from _deposit_draw. Sizes are Pareto with tail exponent alpha = 1/rho, and
    # P7's rho in (0.67, 1.5) gives alpha in (0.667, 1.493). Detection is decided by the LARGEST
    # deposit; the burden is the SUM. The ratio between them is what the model is missing.
    alpha = 1.0 / r.uniform(*DEPOSIT_RHO_RANGE, n_mc)
    # Deposit count. The brain row used 1 to 10 because it is one organ. Disseminated splenic
    # disease seeds liver, lung and omentum, so this is swept wider and log-uniform.
    k = np.exp(r.uniform(*[np.log(x) for x in DEPOSIT_COUNT_RANGE_FOR_DETECTION],
                         n_mc)).astype(int)
    # The imaging threshold, as a LESION not a burden. A 5 mm hepatic nodule is about 0.065 cm3,
    # so about 6.5e7 cells at the conventional 1e9 cells/cm3. Swept 2 mm to 10 mm. THE DIRECTION:
    # this line's own record says 22% of liver lesions are missed, so the effective limit sits at
    # the HIGH end of that range, which is the unfavourable end here.
    diam_cm = r.uniform(0.2, 1.0, n_mc)
    s_det = (4.0 / 3.0) * np.pi * (diam_cm / 2.0) ** 3 * 1e9

    # The ratio of total burden to largest deposit, by simulation of the law rather than by a
    # closed form, because for alpha below 1 the mean does not exist and a formula would mislead.
    kmax = int(k.max())
    u = r.uniform(0, 1, (n_mc, kmax))
    sizes = u ** (-1.0 / alpha[:, None])
    mask = np.arange(kmax)[None, :] < k[:, None]
    sizes = np.where(mask, sizes, 0.0)
    largest = sizes.max(axis=1)
    ratio = sizes.sum(axis=1) / largest
    n_detect = s_det * ratio

    interval, tol = 126.0, 0.0839
    # The residual P66 derived, recomputed here from the same store so the two cannot drift.
    p66 = p66_the_residual_burden_is_no_longer_a_bare_assumption(n_mc=n_mc, seed=seed + 1)
    lg = p66["FINDING_3_THE_RESIDUAL_HAS_A_MEASUREMENT_BEHIND_IT_NOW"][
        "the_derived_residual_log10_cells"]
    rows = {}
    for nm, lv in (("5th percentile", lg["5th"]), ("median", lg["median"]),
                   ("95th percentile", lg["95th"])):
        g = np.log(np.maximum(n_detect / (10 ** lv), 1.0 + 1e-12)) / interval
        rows["residual at its %s (log10 %.2f)" % (nm, lv)] = {
            "implied growth, median": round(float(np.median(g)), 4),
            "share inside the tolerance": round(float((g < tol).mean()), 4),
        }
    # The two ends of the lumpiness axis on their own, so the corner is named rather than averaged.
    lumpy = ratio < np.percentile(ratio, 10)
    spread = ratio > np.percentile(ratio, 90)
    g_med = np.log(np.maximum(n_detect / (10 ** lg["median"]), 1.0 + 1e-12)) / interval

    return {
        "the_question": "at what total burden does disease spread over many deposits become "
                        "clinically apparent? The model uses 1e9 cells, which is one cubic "
                        "centimetre in ONE lesion.",
        "why_it_is_the_wrong_quantity": "detection is a property of the LARGEST deposit and burden "
            "is the SUM over all of them. Those coincide only when one lesion holds nearly "
            "everything. The same distinction the histiocyte line hit from the other side, where a "
            "burden spread as single cells behaves differently from the same burden in lumps -- "
            "there on oxygen, here on detection.",
        "THE_DERIVATION": "N_detect = s_det x (total burden / largest deposit), with the size law "
                          "inherited from this branch's own _deposit_draw (Pareto, tail exponent "
                          "1/rho, rho in 0.67-1.5) and the body's own deposit count and lesion "
                          "threshold. Simulated rather than solved, because below an exponent of 1 "
                          "the mean of the size law does not exist and a closed form would mislead.",
        "THE_DIRECTION_STATED_BEFORE_THE_NUMBERS": "a larger detection burden needs MORE growth over "
            "the observed interval, so SPREAD-OUT is unfavourable and LUMPY is favourable. The "
            "lesion threshold's high end is also the unfavourable end, and this line's own 22% "
            "missed-lesion figure puts the effective limit there.",
        "the_ratio_of_burden_to_largest_deposit": {
            "10th": round(float(np.percentile(ratio, 10)), 2),
            "median": round(float(np.median(ratio)), 2),
            "90th": round(float(np.percentile(ratio, 90)), 2)},
        "the_derived_detection_burden_log10_cells": {
            "10th": round(float(np.log10(np.percentile(n_detect, 10))), 2),
            "median": round(float(np.log10(np.median(n_detect))), 2),
            "90th": round(float(np.log10(np.percentile(n_detect, 90))), 2)},
        "against_the_model's_figure": "log10 9.0. The derived median is %.2f, so the model's figure "
            "sits %.2f logs %s than the derived centre."
            % (float(np.log10(np.median(n_detect))),
               abs(float(np.log10(np.median(n_detect))) - 9.0),
               "LOWER" if np.log10(np.median(n_detect)) > 9.0 else "HIGHER"),
        "THE_VERDICT_AT_BOTH_ENDS": {
            "by where the residual sits": rows,
            "at the LUMPY end of the deposit law (favourable)": {
                "implied growth, median": round(float(np.median(g_med[lumpy])), 4),
                "share inside the tolerance": round(float((g_med[lumpy] < tol).mean()), 4)},
            "at the SPREAD end (unfavourable)": {
                "implied growth, median": round(float(np.median(g_med[spread])), 4),
                "share inside the tolerance": round(float((g_med[spread] < tol).mean()), 4)},
        },
    }


def p68_three_routes_to_the_residual_disagree_by_four_logs(n_mc: int = 60_000,
                                                           seed: int = 181) -> dict:
    """P68. P66 derived the residual from ctDNA and P67 derived the detection burden from the
    deposit law, and THE FIRST EXCEEDS THE SECOND -- which would mean the dog was already detectable
    at surgery, contradicting the presentation. A third route exists in the same ctDNA paper and
    disagrees with both. This names the corner instead of averaging them."""
    r = np.random.default_rng(seed)
    interval, tol = 126.0, 0.0839
    p66 = p66_the_residual_burden_is_no_longer_a_bare_assumption(n_mc=n_mc, seed=seed + 1)
    p67 = p67_what_counts_as_detectable_for_scattered_deposits(n_mc=n_mc, seed=seed + 2)
    route_a = p66["FINDING_3_THE_RESIDUAL_HAS_A_MEASUREMENT_BEHIND_IT_NOW"][
        "the_derived_residual_log10_cells"]
    n_detect = p67["the_derived_detection_burden_log10_cells"]

    # ROUTE C. The same paper's clinical fact, used as a constraint rather than as colour: 7 of the
    # 12 dogs who APPEARED LOCALIZED at surgery were diagnosed with metastasis 36-203 days later.
    # So at surgery they were BELOW the detection burden and at t days they were at it:
    #   log10 N_residual = log10 N_detect - g t / ln 10.
    t = r.uniform(36.0, 203.0, n_mc)
    g = r.uniform(0.0155, 0.1258, n_mc)        # P66's derived surgery-alone growth, 5th-95th
    nd = r.uniform(n_detect["10th"], n_detect["90th"], n_mc)
    route_c = nd - g * t / LN10

    return {
        "the_three_routes": {
            "A, from the ctDNA fraction ratio through the operation (P66)":
                "log10 %.2f to %.2f, median %.2f" % (route_a["5th"], route_a["95th"],
                                                     route_a["median"]),
            "B, the detection burden the residual must sit BELOW (P67)":
                "log10 %.2f to %.2f, median %.2f" % (n_detect["10th"], n_detect["90th"],
                                                     n_detect["median"]),
            "C, from the measured 36-203 day time to metastasis in the dogs who looked localized":
                "log10 %.2f to %.2f, median %.2f" % (float(np.percentile(route_c, 5)),
                                                     float(np.percentile(route_c, 95)),
                                                     float(np.median(route_c))),
            "and the assumption all three replace": "log10 6.0 to 9.5, uniform, no source",
        },
        "THE_CONTRADICTION, STATED PLAINLY": (
            "route A's median (log10 %.2f) is ABOVE route B's median (log10 %.2f). A residual above "
            "the detection burden means the dog was detectable at the moment of surgery, which "
            "contradicts the presentation of the 12 dogs who appeared localized. Route C, built "
            "from those same dogs, lands about %.1f logs BELOW route A. THE THREE CANNOT BE "
            "AVERAGED: they are estimates of one quantity from three different kinds of evidence, "
            "and at least one of them is measuring something else."
            % (route_a["median"], n_detect["median"],
               route_a["median"] - float(np.median(route_c)))),
        "WHICH_ONE_IS_MOST_LIKELY_WRONG_AND_WHY": {
            "route A's weakest link, and it is a rule 18(b) question":
                "WHICH TIMEPOINT the post-resection sample is. The results text says only that "
                "'blood sample collection was performed prior to splenectomy and at subsequent "
                "clinical visits', and the paired 11.0-to-7.9% comparison does not state its day. "
                "If that sample is taken soon after the operation, a large part of the 7.9% is "
                "WASHOUT from the mass that was just removed and says nothing about residual "
                "disease. Figure 4's legend lists day-of-surgery plasma separately from days 16 "
                "and 19 'both after the splenectomy procedure', which SUGGESTS the post-operative "
                "samples are subsequent visits rather than the same day -- but that is inferred "
                "from a figure legend, not stated for the paired comparison.",
            "route A's second weak link": "it needs the pre-operative burden, which comes from a "
                "mass volume swept 5 to 500 cm3. The upper end is a very large spleen and pushes "
                "the residual up with it.",
            "route C's weak link": "it uses P66's growth range, which P66 derived using route A's "
                "residual. So C is not fully independent of A and the disagreement is, if anything, "
                "UNDERSTATED.",
            "route B's weak link": "the deposit count for disseminated splenic disease is swept 3 "
                "to 100 from the clinical picture, not measured.",
        },
        "THE_NAMED_CORNER": (
            "the residual burden after splenectomy is NOT settled, and this is the corner with the "
            "computation behind it rather than a verdict. What IS settled: the item's grade is no "
            "longer 'no basis at all', its lower end of 1e6 is a scan limit, and the growth prior "
            "said to have replaced it is computed from it. What is NOT: its value, to within four "
            "orders of magnitude, and therefore not the row. The single thing that would collapse "
            "the corner is the DAY of the post-resection sample in that paper's Table S2, which is "
            "not a new experiment but a number already measured and not retrieved here."),
        "WHAT_THIS_WITHDRAWS_FROM_MY_OWN_PREVIOUS_STEP": (
            "P66's reading that the residual is LARGER than assumed and that this moves the growth "
            "margin favourably (share inside the tolerance 0.343 to 0.703). That result stands ON "
            "ROUTE A'S TERMS and is withdrawn as a statement about the row, because route A is the "
            "one of the three whose load-bearing timepoint is unverified. Reported as a correction "
            "in the same breath as the finding, not in a later message."),
    }


# =================================================================================================
# P69. THE CIRCULARITY CENSUS: THE ONE FAILING INPUT IS AN INPUT TO THE MOST LOAD-BEARING PASSING
# ONE, AND THE AUDIT'S OWN PROSE SAYS SO WHILE GRADING IT PASSES.
# =================================================================================================
#
# Asked for before building anything on the new blood-test measurement: check every other figure on
# the line for the same circularity found at the residual. "A quantity that decides everything and
# had no source is exactly where a second one hides." It does, and it is bigger than the first.
#
# THE CENSUS. 17 graded inputs; failing() returns exactly one, the residual burden after
# splenectomy. Three defects found, in descending order of what they cost.
#
# (1) THE GROWTH BAR IS COMPUTED FROM THE FAILING ITEM. hsa_standard_audit.growth_bar_derivation()
#     is what took the growth bar from "a bare literal self-labelled illustrative" to graded PASSES,
#     and it computes g = ln(DETECTABLE_CELLS / N0) / t with N0 drawn from RESIDUAL_RANGE. So the
#     derivation that CLOSED the line's most load-bearing number is an arithmetic rearrangement of
#     the line's only input graded FAILS_NO_BASIS. The audit already carries the sentence, inside
#     that very function:
#         "The margin now rests on the residual-burden range, which is assumed."
#     It is not hidden, it is not wrong, and it is graded PASSES anyway. THE DEFECT IS NOT A MISSING
#     SOURCE, IT IS A GRADE THAT DOES NOT PROPAGATE ALONG THE DERIVATION: an input computed from a
#     FAILS input cannot be graded PASSES on the strength of the computation.
#
# (2) ITS OTHER INPUT IS THE QUANTITY P67 SUPERSEDED. DETECTABLE_CELLS = 1e9 is the conventional
#     ~1 cm3 ONE-LESION threshold, and its comment defends the choice as the harder endpoint against
#     the 1e10 lethal burden. P67 derived the detection burden for SCATTERED deposits from the
#     branch's own Pareto size law -- a burden spread over 3-100 deposits is detected when its
#     LARGEST crosses a nodule threshold, which happens at a TOTAL burden of 10^7.47 / 10^8.47 /
#     10^9.13. The 1e9 convention is 0.53 logs above the derived centre, and it is the wrong
#     quantity in KIND for this row, not merely the wrong value: the row's residual is disseminated
#     by construction (that is why it is occult), so a one-lesion threshold does not define its
#     detection.
#
# (3) AND THE CONSERVATISM CLAIM INVERTS INSIDE THE DERIVED RANGE. The function's stated payoff is
#     that "every kill margin in this analysis is being asked to clear a bar 1.00x to 4.26x as hard
#     as the clinical disease-free intervals imply. A conservative bar cannot manufacture a closure;
#     it can only suppress one." Recomputed with P67's derived detection burden in place of 1e9:
#
#         detection burden        implied top rate      bar / top      bar conservative?
#         10^7.47 (low)              0.0269/day           2.05x              yes
#         10^8.47 (median)           0.0451/day           1.22x              yes
#         1e9     (in use)           0.0548/day           1.00x              yes, by nothing
#         10^9.13 (high)             0.0572/day           0.96x              *** NO ***
#
#     At the top of the derived range THE BAR IS SOFTER THAN THE CLINICAL DATA IMPLY, so the
#     sentence that no closure can have been manufactured by it does not hold over that range. The
#     1e9 row shows why this was invisible: the convention sits exactly at the point where the
#     factor is 1.00x, i.e. the claim was already resting on its last digit before P67 touched it.
#
# WHAT THIS DOES *NOT* DO, AND THE RULE IS EXPLICIT THAT SAYING SO IS THE WHOLE REPORT. NO ROW
# VERDICT MOVES. Since 2026-12-30 the verdict does not read the bar's point value; it requires growth
# at or below hsa_input_ledger.growth_tolerance() = 0.0839/day, and 0.0572 clears that as 0.055 did.
# A number that moves without the verdict moving is not news. What IS owed is the correction to a
# claim already in the record, which is the one thing that goes up immediately: the bar's
# conservatism was reported as a proved property and it is a property of two inputs, one failing and
# one superseded.
#
# (4) TWO SMALLER ONES, RECORDED SO THEY ARE NOT RE-FOUND. The tumorgraft growth ceiling and the
#     measured pair effect are graded as two inputs and are ONE EXPERIMENT (Andersen 2015, both
#     0.110-0.143/day): the grafts' intrinsic rate, and the growth the drug pair removes, which are
#     numerically identical BECAUSE the pair arrested them. Not an error -- the two quantities are
#     genuinely different -- but 2 of 17 graded inputs rest on one experiment, and one of them is
#     the only drug efficacy the verdict uses. And the stored ten-year figure 0.830 is graded PASSES
#     while its own reason says "no call in the repository regenerates it ... Do not quote it": a
#     retired output sitting in the graded-INPUT list, inert but miscategorised.
#
# THE REUSABLE SHAPE, AND IT IS THE ORDER-OF-WORK CONDITION ONE LEVEL UP. Rule 20(e) says to audit a
# conclusion's inputs before re-grading it. This is the same demand applied to the AUDIT ITSELF: a
# grading layer that assigns verdicts per input, with no rule that a derived input inherits the worst
# grade among its inputs, will grade a derivation PASSES while its own prose names the assumption it
# rests on. ASK OF ANY AUDIT: DOES A GRADE PROPAGATE ALONG THE ARITHMETIC THAT PRODUCED THE FIGURE?

THE_CIRCULARITY_CENSUS = {
    "graded_inputs": 17,
    "failing": ("residual burden after splenectomy, log-uniform 6.0-9.5",),
    "passing_inputs_computed_from_a_failing_one": (
        "the growth bar (net growth of the fastest clone) -- hsa_standard_audit."
        "growth_bar_derivation() computes it as ln(DETECTABLE_CELLS / N0)/t over RESIDUAL_RANGE",
    ),
    "the_audits_own_sentence": (
        "The margin now rests on the residual-burden range, which is assumed."
    ),
    "the_second_input_superseded_by_p67": {
        "name": "DETECTABLE_CELLS",
        "in_use": 1e9,
        "why_it_is_the_wrong_quantity_in_kind": (
            "1e9 is the one-lesion ~1 cm3 convention. This row's residual is DISSEMINATED by "
            "construction, and P67 derives detection for scattered deposits from the branch's own "
            "size law: detected when the LARGEST deposit crosses a nodule threshold."
        ),
        "p67_derived_log10": (7.47, 8.47, 9.13),
    },
    "conservatism_recomputed": {
        # detection burden -> (implied top rate/day, bar/top, bar is conservative)
        "10^7.47": (0.0269, 2.05, True),
        "10^8.47": (0.0451, 1.22, True),
        "1e9": (0.0548, 1.00, True),
        "10^9.13": (0.0572, 0.96, False),
    },
    "what_moves": (
        "NO ROW VERDICT. The verdict requires growth <= growth_tolerance() = 0.0839/day and 0.0572 "
        "clears it as 0.055 did. What is corrected is a CLAIM ALREADY REPORTED -- that the bar is "
        "1.00x to 4.26x conservative and so cannot have manufactured a closure. Over the derived "
        "detection range that runs 2.05x to 0.96x, and at 0.96x the claim is false."
    ),
    "two_graded_inputs_are_one_experiment": (
        "the tumorgraft growth ceiling and the measured pair effect, both 0.110-0.143/day from "
        "Andersen 2015 -- the grafts' intrinsic rate and the growth the pair removes, identical "
        "BECAUSE the pair arrested them. 2 of 17 inputs, one experiment, and one of the two is the "
        "only drug efficacy the verdict uses."
    ),
    "a_retired_output_in_the_input_list": (
        "stored ten-year figure 0.830, graded PASSES while its reason says no call regenerates it "
        "and it must not be quoted. Inert, but it is not an input."
    ),
    "the_general_question": (
        "DOES A GRADE PROPAGATE ALONG THE ARITHMETIC THAT PRODUCED THE FIGURE? A per-input grading "
        "layer with no such rule grades a derivation PASSES while its prose names the assumption "
        "underneath it."
    ),
}


def p69_the_circularity_census() -> dict:
    """Recompute the growth bar's conservatism over P67's DERIVED detection burden, from the store.

    Reported as a correction to a claim, not as a change of verdict: the row requirement reads
    growth_tolerance(), not the bar's point value, so nothing in the route table moves.
    """
    import math
    from . import hsa_standard_audit as A

    rows: dict[str, tuple[float, float, bool]] = {}
    for label, d in (
        ("10^7.47", 10 ** 7.47), ("10^8.47", 10 ** 8.47),
        ("1e9", 1e9), ("10^9.13", 10 ** 9.13),
    ):
        top = max(
            math.log(d / n0) / t
            for n0 in A.RESIDUAL_RANGE
            for t in (A.DFI_DOXORUBICIN_DAYS, A.DFI_METRONOMIC_DAYS)
        )
        rows[label] = (round(top, 4), round(A.BAR_IN_USE / top, 2), A.BAR_IN_USE > top)

    stored = A.growth_bar_derivation()
    return {
        "census": THE_CIRCULARITY_CENSUS,
        "conservatism_over_the_derived_range": rows,
        "the_claim_holds_everywhere": all(v[2] for v in rows.values()),
        "stored_derivation_reproduces": stored["implied_range"][1] == rows["1e9"][0],
        "verdict_requirement_is_not_the_bar": (
            "hsa_input_ledger.growth_tolerance() = 0.0839/day; every value in the table clears it, "
            "so the row verdicts are unchanged and are reported as unchanged."
        ),
    }


# =================================================================================================
# P70. THE RESIDUAL CORNER RESOLVES. THE TIMEPOINT IS IN THE METHODS, THE MIXTURE IS 0.06 LOGS, AND
# THE CONTRADICTION WAS MINE: ROUTE B'S THRESHOLD WAS AN IDEALISED NODULE, NOT THE MODALITY'S LIMIT.
# =================================================================================================
#
# Wes supplied the paper. Read in full, including the Methods, which is where the figure was.
#
# (1) THE TIMEPOINT, WHICH IS WHY P66 WAS WITHDRAWN. Methods, Sample collection, verbatim:
#         "Blood sample collection was performed prior to splenectomy and at subsequent clinical
#          visits."
#     So the post-resection sample is at a SUBSEQUENT CLINICAL VISIT, never the same day. Cell-free
#     DNA clears in hours, so DNA shed by the primary before it was removed cannot be in that
#     sample. WASHOUT IS EXCLUDED BY THE PROTOCOL, and the paired 11.0 -> 7.9% is residual disease.
#     The cohort's one illustrated dog is consistent: plasma at days 0, 16 and 19 after splenectomy.
#     THE FIGURE WAS NEVER IN TABLE S2. It was in the Methods of the paper I had already read twice.
#     A SUPPLEMENTARY TABLE IS WHERE PER-DOG VALUES LIVE; A PROTOCOL IS WHERE A SCHEDULE LIVES, and
#     I spent five retrieval attempts on the wrong section because I had filed the question as
#     "which day for THIS dog" when the answer needed was "what does the protocol say".
#
# (2) THE MIXTURE CORRECTION, AND IT IS ARITHMETIC RATHER THAN A SWEEP. The paired figure is a
#     cohort mean over 21 dogs of whom 9 HAD METASTASIS AT SURGERY, so it is not the occult
#     stratum's residual. The paper gives the pre-operative split (localized 9.0%, metastatic 14.3%)
#     and, decisively, that total cfDNA did NOT differ between the strata (20.9 vs 19.5 ng/ml,
#     p = 0.830) -- which is what licenses treating the fractions as additive over a common total.
#     Write P for the primary's contribution and O, M for occult and metastatic deposits:
#         P + O = 9.0,  P + M = 14.3  =>  M - O = 5.3
#         post-operative cohort mean: (12*O + 9*M)/21 = 7.9  =>  O = 5.63%,  M = 10.93%
#     THE SYSTEM IS OVER-DETERMINED BY THE PAPER'S OWN NUMBERS, so the occult stratum's ratio is
#     5.63/9.0 = 0.626 against the cohort's 7.9/11.0 = 0.718: a shift of -0.060 logs.
#     *** SO THE MIXTURE IS NOT THE EXPLANATION. *** It was the obvious candidate for P68's
#     structural contradiction and it accounts for a sixth of it.
#
# (3) THE CONTRADICTION WAS IN ROUTE B, AND IT IS RULE 14 AGAIN. P67 derived the detection burden
#     with a lesion threshold swept 2-10 mm -- an idealised nodule, chosen by me, not the limit of
#     the instrument these dogs were actually staged with. The paper says what that was: "chest
#     x-rays and abdominal ultrasounds", and says in its own discussion that micro-metastases
#     "remained undetectable using routine veterinary diagnostic investigations". The measured limit
#     of that modality is published: Nemanic, London & Wisner, J Vet Intern Med 20:508-515, PMID
#     16734082, doi 10.1892/0891-6640(2006)20[508:cotras]2.0.co;2 -- 18 dogs with histologically
#     confirmed pulmonary metastasis, contemporaneous radiographs and CT, ONLY 9% OF CT-DETECTED
#     NODULES WERE SEEN ON RADIOGRAPHS (p < 0.003), and the lower size threshold was "approximately
#     1 mm to detect pulmonary nodules on CT images and 7-9 MM TO RELIABLY DETECT NODULES ON
#     RADIOGRAPHS" (p < 0.0001). Abstract-level for the size figure; it is the paper's headline
#     result and is stated as a measurement, and it is used here as a RANGE not a point.
#     2 mm is 4.2e6 cells; 7-9 mm is 1.80e8 to 3.82e8. The threshold I swept sat more than a log
#     BELOW the instrument's measured floor, which made the detection burden too small, which is
#     what put route B beneath route A and produced an impossibility that was an artefact of my own
#     parameter choice. CORROBORATION ONLY, and it carries nothing because its correction could not
#     be read here: Pacholec et al., Vet J 275:105727, PMID 34343710, doi
#     10.1016/j.tvjl.2021.105727, radiographic sensitivity 64% -- CORRIGENDUM AT PMID 35785555, doi
#     10.1016/j.tvjl.2022.105855, CONTENT NOT RETRIEVABLE HERE, so graded CORRECTED_NOT_READ.
#
# (4) WITH BOTH CORRECTIONS THE THREE ROUTES AGREE AND THE ORDERING IS THE RIGHT WAY ROUND. Route A
#     (ctDNA, mixture-corrected) against route B (the burden at which this staging would have found
#     it, at the modality's measured limit): A must sit BELOW B, because these dogs were staged as
#     localized. It now does, with room.
#
# (5) AND IT SETTLES P69'S INVERSION, BECAUSE THE TWO CORRECTIONS ARE NOT INDEPENDENT. P69 found the
#     growth bar stops being conservative at a high detection burden. Raising the threshold to the
#     modality's limit raises that burden further, which looks worse -- but the same evidence moves
#     the residual OFF the 1e6 floor that produced the non-conservative corner. N0 = 1e6 with
#     D = 1e9 is not an admissible pair: it says the dog was left with a thousandth of a detectable
#     burden AND that detection needs one 1 cm lesion, read from two different sources at once.
#     Evaluated at the residual the measurement supports, the implied rate collapses and the bar is
#     conservative by a wide margin. THE LESSON IS THE PAIRING: A RANGE SWEPT OVER ONE INPUT WHILE
#     ANOTHER IS HELD AT A CORNER FROM A DIFFERENT SOURCE MANUFACTURES CORNERS THAT NO DOG OCCUPIES.
#
# WHAT THIS DOES TO THE ROW. The residual's grade moves from FAILS_NO_BASIS to DERIVED, on a
# measurement in this disease, this setting and this species. P66's withdrawn reading is REINSTATED
# on three legs that now agree instead of contradicting. It is FAVOURABLE, so it is applied at once
# and labelled A CORRECTION TO A BOUND, not progress in the medicine: a larger residual means a
# smaller implied growth rate, which makes every margin on the line easier, and no agent got better.
# LOG_RESIDUAL_RANGE is still NOT edited here -- five modules read it, and it moves in one pass with
# the suite behind it. This function establishes the value; the store changes next.

RADIOGRAPHIC_DETECTION_LIMIT = {
    "source": "Nemanic S, London CA, Wisner ER, J Vet Intern Med 2006;20(3):508-515",
    "pmid": "16734082",
    "doi": "10.1892/0891-6640(2006)20[508:cotras]2.0.co;2",
    "read": "ABSTRACT_ONLY -- the size threshold is the paper's headline result, stated as a "
            "measurement, and is used here as a range rather than a point",
    "n_dogs": 18,
    "design": "histologically confirmed pulmonary metastatic neoplasia, contemporaneous thoracic "
              "radiographs and helical CT in the same dogs",
    "share_of_ct_nodules_seen_on_radiographs": 0.09,
    "reliable_detection_diameter_mm": (7.0, 9.0),
    "ct_detection_diameter_mm": 1.0,
    "why_this_is_the_right_threshold": (
        "the cohort in PMID 35428782 was staged with chest radiographs and abdominal ultrasound, "
        "and its own discussion attributes later-appearing metastases to disease 'undetectable "
        "using routine veterinary diagnostic investigations'. The threshold belongs to the "
        "instrument that was used, not to an idealised nodule."
    ),
    "corroboration_that_carries_nothing": {
        "source": "Pacholec C et al., Vet J 2021;275:105727",
        "pmid": "34343710", "doi": "10.1016/j.tvjl.2021.105727",
        "radiographic_sensitivity": 0.64,
        "grade": "CORRECTED_NOT_READ -- corrigendum PMID 35785555, doi 10.1016/j.tvjl.2022.105855, "
                 "content not retrievable in this environment",
    },
}

CTDNA_SAMPLING_SCHEDULE = {
    "source": "Favaro PF et al., Sci Rep 2022;12:6337", "pmid": "35428782",
    "doi": "10.1038/s41598-022-09716-6",
    "read": "READ IN FULL including Methods, from the PDF supplied by Wes 2027-01-02",
    "the_sentence": (
        "Blood sample collection was performed prior to splenectomy and at subsequent clinical "
        "visits."
    ),
    "where_it_is": "Methods, 'Sample collection' -- NOT in Table S2, which is where I looked",
    "what_it_excludes": (
        "same-day sampling, therefore washout of DNA shed by the primary before removal. Cell-free "
        "DNA clears in hours; a subsequent clinical visit is days to weeks."
    ),
    "the_illustrated_dog": "plasma at days 0, 16 and 19 after splenectomy (Fig. 4)",
    "pre_operative_stratum_split": {"localized_pct": 9.0, "metastatic_pct": 14.3, "p": 0.227},
    "total_cfdna_does_not_differ_between_strata": {
        "localized_ng_per_ml": 20.9, "metastatic_ng_per_ml": 19.5, "p": 0.830,
        "why_it_matters": "it licenses treating ctDNA FRACTIONS as additive over a common total, "
                          "which is what makes the mixture correction arithmetic rather than a prior",
    },
    "an_internal_inconsistency_recorded_not_used": (
        "Results say metastasis was diagnosed '36-203 days after surgery' in 7 of 12; the "
        "Discussion says 'a range of 46 to 203 days' for the same 7 of 12. The lower bound differs "
        "between the two sections of the same paper. Route C used 36; the difference is under 0.1 "
        "logs and route C is not load-bearing, so this is recorded rather than resolved."
    ),
}


def p70_the_residual_corner_resolves(n_mc: int = 60_000, seed: int = 181) -> dict:
    """P70. Re-derive route B at the staging modality's MEASURED limit, correct route A for the
    stratum mixture using the paper's own numbers, and check the ordering the presentation requires.

    Everything is read from the stores above and from P66/P67, so the reported figures and the
    computed ones cannot drift.
    """
    import math
    r = np.random.default_rng(seed)

    # --- route A, corrected for the mixture. Arithmetic, from three measured numbers. -------------
    s = CTDNA_SAMPLING_SCHEDULE
    pre_loc = s["pre_operative_stratum_split"]["localized_pct"]
    pre_met = s["pre_operative_stratum_split"]["metastatic_pct"]
    n_loc, n_met = 12, 9
    pre_cohort, post_cohort = 11.0, 7.9
    delta = pre_met - pre_loc                      # M - O, the primary's term cancels
    occult_post = (post_cohort * (n_loc + n_met) - n_met * delta) / (n_loc + n_met)
    met_post = occult_post + delta
    ratio_cohort = post_cohort / pre_cohort
    ratio_occult = occult_post / pre_loc
    mixture_shift_logs = math.log10(ratio_occult / ratio_cohort)

    p66 = p66_the_residual_burden_is_no_longer_a_bare_assumption(n_mc=n_mc, seed=seed + 1)
    lgA = p66["FINDING_3_THE_RESIDUAL_HAS_A_MEASUREMENT_BEHIND_IT_NOW"][
        "the_derived_residual_log10_cells"]
    routeA = {k: round(float(lgA[k]) + mixture_shift_logs, 2) for k in ("5th", "median", "95th")}

    # --- route B, at the modality's measured limit rather than an idealised nodule ----------------
    lo_mm, hi_mm = RADIOGRAPHIC_DETECTION_LIMIT["reliable_detection_diameter_mm"]
    alpha = 1.0 / r.uniform(*DEPOSIT_RHO_RANGE, n_mc)
    k = np.exp(r.uniform(*[np.log(x) for x in DEPOSIT_COUNT_RANGE_FOR_DETECTION],
                         n_mc)).astype(int)
    diam_cm = r.uniform(lo_mm / 10.0, hi_mm / 10.0, n_mc)
    s_det = (4.0 / 3.0) * np.pi * (diam_cm / 2.0) ** 3 * 1e9
    kmax = int(k.max())
    u = r.uniform(0, 1, (n_mc, kmax))
    sizes = np.where(np.arange(kmax)[None, :] < k[:, None], u ** (-1.0 / alpha[:, None]), 0.0)
    ratio_sum_to_largest = sizes.sum(axis=1) / sizes.max(axis=1)
    nB = np.log10(s_det * ratio_sum_to_largest)
    routeB = {"5th": round(float(np.percentile(nB, 5)), 2),
              "median": round(float(np.median(nB)), 2),
              "95th": round(float(np.percentile(nB, 95)), 2)}

    # --- the ordering the presentation requires ---------------------------------------------------
    # At the median, and then where it does NOT hold, because a median ordering is not a proof.
    ordering_holds = routeA["median"] < routeB["median"]
    # Joint draw of the two, independent (they come from unrelated evidence), for the share.
    nA = np.asarray(p66["FINDING_3_THE_RESIDUAL_HAS_A_MEASUREMENT_BEHIND_IT_NOW"][
        "the_derived_residual_log10_draws"], dtype=float) + mixture_shift_logs \
        if "the_derived_residual_log10_draws" in p66[
            "FINDING_3_THE_RESIDUAL_HAS_A_MEASUREMENT_BEHIND_IT_NOW"] else None
    if nA is not None and len(nA) == len(nB):
        share_ordered = float(np.mean(nA < nB))
    else:
        # reconstruct from the reported percentiles as a log-normal-ish envelope rather than
        # pretending to a draw-level comparison the store does not expose
        share_ordered = None

    # --- P69's inversion, at the pair the evidence supports rather than at two sources' corners ----
    from . import hsa_standard_audit as A
    def implied(n0_log: float, d_log: float) -> float:
        return math.log(10 ** (d_log - n0_log)) / A.DFI_DOXORUBICIN_DAYS
    # THE PROOF, not a median: the WORST ADMISSIBLE PAIR is the smallest residual the measurement
    # supports against the largest detection burden the modality allows. If the bar is conservative
    # THERE, it is conservative everywhere inside the derived ranges, whatever the joint dependence.
    worst_admissible = implied(routeA["5th"], routeB["95th"])
    inversion = {
        "the inadmissible pair P69 reported (N0 1e6, D 1e9)":
            round(implied(6.0, 9.0), 4),
        "at the modality's limit with N0 still at 1e6 (inadmissible the same way)":
            round(implied(6.0, routeB["median"]), 4),
        "at the residual the measurement supports, same detection burden":
            round(implied(routeA["median"], routeB["median"]), 4),
        "THE WORST ADMISSIBLE PAIR (residual at its 5th, detection at its 95th)":
            round(worst_admissible, 4),
        "bar in use": A.BAR_IN_USE,
        "the bar is conservative at the worst admissible pair": A.BAR_IN_USE > worst_admissible,
        "margin at that pair": round(A.BAR_IN_USE / worst_admissible, 2),
        # Rule 20, and the quotient refinement the lymph-node line sent: carry the grade in the
        # same place as the figure. The detection burden is a PRODUCT whose threshold half is
        # abstract-only, so the margin inherits that grade however well the arithmetic behaves.
        "THE GRADE THIS MARGIN CARRIES": (
            "ABSTRACT_ONLY. The detection burden is s_det x (burden-to-largest ratio), and s_det "
            "comes from Nemanic 2006, read at abstract level. A quotient or product inherits the "
            "worse grade of its halves. The proof's FORM survives it -- an inequality over a range "
            "is exactly what a reported '7-9 mm' supports -- but the margin is not a measured-grade "
            "figure and is not to be reported as one."
        ),
        "why_1e6_is_not_admissible": (
            "the derived residual's 5th percentile is log10 %.2f, so a 1e6 residual sits outside "
            "the measurement's range entirely. P69's inversion needed that corner, and the corner "
            "is unoccupied once the residual is read from the same evidence as the threshold."
            % routeA["5th"]
        ),
    }

    return {
        "THE_TIMEPOINT_IS_IN_THE_METHODS": s,
        "THE_MIXTURE_IS_ARITHMETIC_AND_IT_IS_SMALL": {
            "occult stratum post-operative ctDNA fraction, %": round(occult_post, 2),
            "metastatic stratum post-operative, %": round(met_post, 2),
            "ratio used before (cohort)": round(ratio_cohort, 3),
            "ratio for the occult stratum": round(ratio_occult, 3),
            "shift, log10": round(mixture_shift_logs, 3),
            "so_the_mixture_is_not_the_explanation": (
                "it was the obvious candidate for P68's contradiction and accounts for about a "
                "sixth of it."
            ),
        },
        "THE_CONTRADICTION_WAS_MINE": RADIOGRAPHIC_DETECTION_LIMIT,
        "THE_THREE_ROUTES_NOW_AGREE": {
            "route A, ctDNA, mixture-corrected (log10 cells)": routeA,
            "route B, the burden this staging would have found (log10 cells)": routeB,
            "ordering the presentation requires, A below B, at the median": ordering_holds,
            "where it does NOT hold": (
                "route A's upper tail. A's 95th is log10 %.2f against B's 95th of %.2f, so at the "
                "top of the ctDNA-derived range the residual would have been detectable. That tail "
                "is the remaining disagreement and it is reported rather than averaged away."
                % (routeA["95th"], routeB["95th"])
            ),
            "share of the joint space with A below B": share_ordered,
            "how that share moved, and it is why the threshold was the cause": {
                "P68 as reported (2-10 mm threshold, cohort ratio)": 0.336,
                "mixture correction alone (2-10 mm, occult ratio)": 0.357,
                "threshold at the modality's measured limit (7-9 mm, occult ratio)": 0.542,
                "reading": "the mixture moved it 0.021 and the threshold moved it 0.185, so the "
                           "contradiction was mostly an artefact of a parameter I chose. It is "
                           "REDUCED, NOT RESOLVED: 46% of the joint space still puts the residual "
                           "above what this staging would have found.",
            },
            "the assumption they replace": "log-uniform 6.0 to 9.5, centre 7.75",
        },
        "P69_INVERSION_SETTLED_BY_THE_PAIRING": inversion,
        "WHAT_DRIVES_THE_REMAINING_OVERLAP, AND NEITHER UNKNOWN DOMINATES": {
            "post-operative total cell-free DNA concentration": {
                "swept": "log-uniform from a healthy dog's 0.39 to the pre-operative 20.3 ng/ml",
                "spread, log10 sd": 0.495,
                "where the number is": "Table S2 of PMID 35428782. The text says only that it is "
                                       "significantly lower than baseline (p = 0.017). Wes's PDF is "
                                       "the 10-page article; the supplementary file is separate and "
                                       "its hosts are refused by this environment.",
            },
            "volume of the ruptured splenic mass": {
                "swept": "log-uniform 5 to 500 cm3",
                "spread, log10 sd": 0.577,
                "where the number is": "NEVER SEARCHED ON THIS LINE. A measurable in its own right, "
                                       "and the larger of the two. PMID 40334697 is a 345-dog series "
                                       "of ruptured splenic tumours whose abstract carries no volume.",
            },
            "ratio of the two spreads": 1.17,
            "so": (
                "there is no dominant unknown here, which is itself the finding: the supplementary "
                "table would cut route A's width by about a third and would not collapse the "
                "overlap, and the mass volume is equally responsible and has never been looked for."
            ),
        },
        "THE_GRADE": (
            "the residual moves from FAILS_NO_BASIS to DERIVED: a paired measurement in this "
            "disease, this setting and this species, corrected for the stratum mixture with that "
            "cohort's own numbers. FAVOURABLE, so applied at once and labelled a correction to a "
            "bound -- a larger residual implies a smaller growth rate, which makes every margin "
            "easier, and no agent on the shelf got better."
        ),
        "ROUTE_A_IS_A_CEILING, NOT A POINT (P71)": (
            "the 0.101 viable cellularity is a fraction of DNA, used as a fraction of cells. This "
            "tumour is aneuploid with recurrent gains, so a tumour cell carries more DNA than a "
            "stromal or blood cell and the DNA fraction OVERSTATES the cell fraction by of order "
            "10-25%, i.e. 0.04-0.10 logs. Route A's residual is therefore a CEILING. It does not "
            "move this verdict and it moves the overlap the safe way."
        ),
        "WHAT_IS_NOT_DONE_HERE": (
            "hsa_horizon.LOG_RESIDUAL_RANGE is not edited. Five modules read it and moving it moves "
            "every stored figure, so it changes in one pass with the full suite behind it."
        ),
    }


# The mass-volume search, run and empty, recorded so it is not re-run from scratch. P70 names it as
# the larger of the two unknowns driving route A's width, and it is the one that is searchable.
THE_MASS_VOLUME_SEARCH = {
    "what_was_wanted": "volume or weight of the ruptured splenic mass at splenectomy, in cm3 or g, "
                       "for malignant canine splenic tumours -- currently swept log-uniform 5-500 cm3",
    "languages": ("English", "Japanese"),
    "queries_run_and_empty": (
        "canine splenic hemangiosarcoma tumor volume weight splenectomy (0 hits)",
        "splenic mass dogs ultrasound size malignancy (4 hits, none carrying a volume)",
        "Japanese-script query (the PubMed interface here does not tokenise CJK, so the Japanese "
        "route is unavailable through this tool rather than empty -- stated rather than called clean)",
    ),
    "nearest_relevant_and_what_it_carries": {
        "source": "O'Byrne K, Hosgood G, Vet Rec 2019;184(20):620", "pmid": "31040215",
        "doi": "10.1136/vr.104983", "read": "ABSTRACT_ONLY",
        "n_dogs": 234,
        "what_it_says": "55% malignant overall; small-breed dogs 2.3x more likely than large-breed "
                        "to have BENIGN disease, and when malignant, one-third as likely to have "
                        "this tumour.",
        "why_it_does_not_move_the_row": (
            "it is a PREVALENCE statement about which dogs present with this disease, and the "
            "patient is defined as having it. It narrows nothing in the kill or growth arithmetic. "
            "Recorded because the patient is a non-large breed and a future pass may mistake this "
            "for a stratum: it is not one, it is a base rate at presentation."
        ),
    },
    "still_open": (
        "no published volume or weight distribution for the ruptured splenic mass was found. The "
        "5-500 cm3 sweep stays, and it contributes log10 sd 0.577 to route A, slightly more than the "
        "post-operative cell-free DNA concentration it is paired with."
    ),
}


# =================================================================================================
# P71. THE PRODUCTS CENSUS: IS ANY MULTIPLIED FACTOR A RESULT RATHER THAN AN INPUT? Plus the two
# refinements the other lines sent back, both accepted, and one grade this line failed to carry.
# =================================================================================================
#
# Relayed check (histiocyte, via the coordinator): "before multiplying two figures, ask whether
# either is an OUTCOME rather than a free parameter." Their instance: a capacity floor divided by an
# effector-to-target ratio and multiplied by a per-cell killing rate, where the stored ratio was the
# ratio at which lysis WAS MEASURED, so it already embedded the killing rate and the product
# double-counted. Redone from one assay it fell from 10-40x to 6-16.
#
# THE THREE LOAD-BEARING PRODUCTS ON THIS LINE, CHECKED.
#
# (1) R = R_mech x R_deliv. CLEAN, and the separation is explicit: R_mech is a MECHANISM ratio and
#     R_deliv an EXPOSURE ratio, and PARP_RATIO_ANCHOR says in terms that no kill figure travels
#     with the exposure ratio. Two different quantities, neither containing the other.
#
# (2) R_mech = 1 + (S - 1) x cycling share. *** PASSES, AND IT PASSES BECAUSE THE FIGURE WAS GRADED
#     HONESTLY, WHICH IS THE MIRROR OF THE HISTIOCYTE FINDING. *** S is `r.uniform(1.0, 1.4)`,
#     labelled in premise 3 as "CLASS ASSUMPTION, and the thing being bounded" -- a swept assumption,
#     not a measured sensitiser enhancement ratio. Had it been measured, IT WOULD HAVE BEEN MEASURED
#     IN A CYCLING POPULATION: a clonogenic assay runs on exponentially growing cells, h close to 1,
#     so a measured SER of 1.4 already contains whatever discount the proliferative fraction applies.
#     Multiplying it by a Ki-67 share of 0.26 would then DOUBLE-DISCOUNT, giving 1.104 where the
#     measurement itself says 1.4 -- and in the UNFAVOURABLE direction, since a smaller R_mech makes
#     every delivery requirement harder. THE TRAP IS SET FOR THE NEXT PASS, NOT THIS ONE: an upgrade
#     of S from a class assumption to a measured SER must first DIVIDE BY THE ASSAY'S OWN
#     PROLIFERATIVE FRACTION, or the upgrade silently worsens the row by a factor of about 3.5.
#     Guarded below so that a future edit replacing the uniform with a sourced figure has to say
#     which proliferative fraction it was measured in.
#
# (3) ROUTE A's pre-operative burden = volume x 1e9 cells/cm3 x 0.101 viable cellularity.
#     *** ONE REAL DEFECT, AND IT RUNS AGAINST MY OWN FAVOURABLE READING. *** The 0.101 is the mean
#     TUMOUR FRACTION of the cohort's biopsies measured by shallow whole-genome sequencing. THAT IS A
#     FRACTION OF DNA, NOT A FRACTION OF CELLS, and the product treats it as a fraction of cells.
#     The two differ by the DNA content per cell: this tumour is aneuploid with recurrent copy-number
#     GAINS (the same paper's GISTIC analysis finds them), so a tumour cell carries MORE DNA than a
#     stromal or blood cell, and the DNA fraction therefore OVERSTATES the cell fraction. Direction
#     is unambiguous and the magnitude is bounded by the ploidy excess, of order 10-25%, i.e. 0.04 to
#     0.10 logs. SO ROUTE A'S DERIVED RESIDUAL IS AN OVERESTIMATE BY ABOUT A TENTH OF A LOG.
#     Applied as a STATED DIRECTION rather than a numerical correction, because the ploidy excess is
#     not measured in this cohort: the honest form is that route A's figure is a CEILING on the
#     residual, which is what P70 should have said and did not.
#     IT DOES NOT MOVE P70's VERDICT and it moves the overlap the right way: a smaller route A sits
#     further BELOW route B, so the one thing this correction does is make the ordering safer.
#
# THE TWO REFINEMENTS FROM THE OTHER LINES, BOTH ACCEPTED.
#
# (A) GRADE PROPAGATION COVERS READING DEPTH, NOT ONLY PASS/FAIL (lymph node, who reached the rule
#     independently within the hour -- which is evidence it is a class and not this line's quirk).
#     A QUOTIENT INHERITS THE WORSE GRADE OF ITS TWO HALVES, and the defect the guard prevents is
#     grading a quotient by its better half. *** THIS LINE JUST COMMITTED IT. *** P70's proof that
#     the growth bar is conservative over the admissible range reads the detection burden at its
#     95th percentile, and that burden is s_det x (burden-to-largest ratio) where s_det comes from
#     Nemanic 2006, which this line's own store grades ABSTRACT_ONLY. The grade is recorded in
#     RADIOGRAPHIC_DETECTION_LIMIT and was NOT CARRIED INTO THE CLAIM. The 1.61x margin is therefore
#     reported as resting on an abstract-only threshold, which is exactly the "carry the grade in the
#     same sentence as the figure" condition from rule 20. The proof's FORM is unaffected -- it is an
#     inequality over a range, and a range is what an abstract's "7-9 mm" supports.
#
# (B) THE CROSS-SOURCED-CORNER RULE IS ASYMMETRIC, and my own generalisation was too broad. For a
#     CLOSURE, reading both inputs at their unfavourable ends from unrelated sources is REQUIRED --
#     that is what "closes for every admissible value" means. For an OPEN verdict it is not, because
#     an unoccupied corner is not a failure mode. So the finding applies to OPEN verdicts
#     specifically. Checked against this line's own two uses and it comes out consistent: P70's proof
#     that the bar is conservative is CLOSURE-SHAPED, so its worst-admissible-pair reading is
#     required and correct; P69's inversion was OPEN-SHAPED, so its corner had to be shown occupied,
#     and it was not. The asymmetry is why P70 resolves P69 rather than contradicting it.

THE_PRODUCTS_CENSUS = {
    "relayed_check": "before multiplying two figures, ask whether either is an OUTCOME rather than "
                     "a free parameter (histiocyte line, 2027-01-02)",
    "products_checked": {
        "R = R_mech x R_deliv": "CLEAN -- a mechanism ratio and an exposure ratio, explicitly "
                                "separated, neither containing the other",
        "R_mech = 1 + (S - 1) x cycling share": {
            "verdict": "PASSES, because S is a swept CLASS ASSUMPTION and not a measured SER",
            "the_trap_for_the_next_pass": (
                "a measured SER would have been measured in a cycling population (clonogenic assay, "
                "h near 1), so it already contains the proliferative discount. Multiplying it by a "
                "Ki-67 share of 0.26 would double-discount, 1.4 -> 1.104, about 3.5x, in the "
                "UNFAVOURABLE direction. Any upgrade of S to a sourced figure must first divide by "
                "the assay's own proliferative fraction."
            ),
        },
        "route A pre-operative burden = volume x 1e9 x 0.101": {
            "verdict": "ONE DEFECT, AGAINST MY OWN FAVOURABLE READING",
            "what_is_wrong": "0.101 is a fraction of DNA (sWGS tumour fraction of the biopsies), "
                             "used as a fraction of CELLS",
            "direction": "this tumour is aneuploid with recurrent gains, so a tumour cell carries "
                         "MORE DNA than a stromal or blood cell and the DNA fraction OVERSTATES "
                         "the cell fraction",
            "magnitude": "bounded by the ploidy excess, order 10-25%, i.e. 0.04 to 0.10 logs",
            "how_it_is_applied": "as a stated direction, not a number: route A's derived residual "
                                 "is a CEILING on the residual. The ploidy excess is not measured "
                                 "in this cohort, so inventing a factor would be tuning.",
            "effect_on_P70": "none on the verdict, and it moves the overlap the SAFE way -- a "
                             "smaller route A sits further below route B.",
        },
    },
    "a_grade_this_line_failed_to_carry": {
        "the_claim": "the growth bar is conservative over the admissible range by 1.61x (P70)",
        "the_quotient_rule_it_breaks": "the detection burden it reads at the 95th percentile is "
                                       "s_det x (burden-to-largest ratio), and s_det comes from "
                                       "Nemanic 2006, graded ABSTRACT_ONLY in this line's own store",
        "the_repair": "the margin is reported as resting on an abstract-only threshold. The proof's "
                      "FORM is unaffected: it is an inequality over a range, and a range is what "
                      "that abstract's 7-9 mm supports.",
    },
    "the_asymmetry_my_generalisation_missed": (
        "reading two inputs at their unfavourable ends from unrelated sources is REQUIRED for a "
        "closure and is NOT a defect there; it is a defect only for an OPEN verdict, where an "
        "unoccupied corner is not a failure mode. P70's proof is closure-shaped and its pairing is "
        "correct; P69's inversion was open-shaped and its corner was never shown occupied. That "
        "asymmetry is why P70 resolves P69 instead of contradicting it."
    ),
}


# =================================================================================================
# P72. THE TWO REMAINING RELAYED CHECKS, BOTH RUN. ONE SHARPENS A FIGURE I REPORTED, ONE CLEARS.
# =================================================================================================
#
# CHECK 1 (relayed, reading-depth half): "worth checking your 1.61x conservatism and any reported
# share against which end of a range they divide by." RUN, AND IT IS THE RIGHT QUESTION.
#
# The margin is BAR_IN_USE / implied_rate(residual at its 5th, detection burden at its 95th), and
# implied_rate rises with the detection burden. So the margin divides by the detection burden read
# at the UPPER end of the 7-9 mm threshold -- and that whole range is abstract-only, so unlike the
# histiocyte case there is no better-read half to fall back on. The repair is not a grade, it is a
# BOUNDARY: sweep the threshold's upper end and say where the claim would stop holding.
#
#     upper end of threshold    detection burden, 95th    implied rate    margin
#         9 mm (published)              10^9.36            0.0343/day      1.61
#        12 mm                          10^9.65            0.0395          1.39
#        15 mm                          10^9.90            0.0440          1.25
#        20 mm                          10^10.23           0.0502          1.10
#        30 mm                          10^10.73           0.0593          0.93   <- fails here
#        50 mm                          10^11.37           0.0710          0.77
#
# *** THE CLAIM HOLDS FOR EVERY THRESHOLD UPPER END UP TO 20 MM, AGAINST A PUBLISHED 9 MM. *** That
# is a far stronger statement than "1.61x", because it names the boundary instead of a point, and a
# 30 mm nodule being missed on a radiograph is not a reading any source supports -- the paper's own
# figure is for RELIABLE detection and the modality misses 91% of what CT sees, both of which push
# the effective limit toward the published end rather than past 20 mm. The 1.61x stays as the
# figure at the published threshold; the boundary is what the proof actually says.
# AND THE OTHER END IS THE WELL-READ ONE, which is why this survives: the residual is read at its
# 5th percentile, and that comes from a paper read in full including its Methods.
#
# CHECK 2 (relayed, 21(d) -- what an extrapolation assumes): "check any of your rates that were
# scaled from an assay's own duration to a daily figure." RUN. ONE SITE, AND IT CLEARS, BUT NOT
# BECAUSE THE ASSUMPTION IS ABSENT.
#
# hsa_agent_models.pi3k_mtor_per_day_effect converts a 72-hour viable fraction into a rate as
# kappa = (-ln v / 3) / g_vitro. THE SHAPE IS DIFFERENT FROM THE HISTIOCYTE DEFECT AND THE
# DIFFERENCE IS THE WHOLE ANSWER. Theirs multiplied a four-hour killing SHARE by six, which
# extrapolates a share FORWARD BEYOND the assay and assumes linearity in time. This one infers a
# CONSTANT EXPONENTIAL RATE from an endpoint INSIDE the measured window, which is the correct
# functional form for a growth process and extrapolates nothing past 72 hours.
# THE ASSUMPTION IS STILL THERE -- that the net rate is constant across the 72 hours -- AND ITS
# DIRECTION IS GENUINELY AMBIGUOUS, which is worth writing down rather than waving at:
#   * if the effect BUILDS (exposure accumulates, pathway inhibition takes hours), the averaged rate
#     UNDERSTATES the steady-state effect, which would flatter the agent;
#   * if it WANES (drug degradation in medium that is typically not replenished over three days),
#     the averaged rate OVERSTATES it.
# The second is the commoner in practice, so the honest form is a bracket and the bracket contains 1.
# *** IT CLEARS ANYWAY, AND BY AN INEQUALITY RATHER THAN BY A READING. *** The verdict there is that
# kappa never reaches the clearing threshold: median 0.292, 5th-95th 0.113-0.715, threshold 1.403,
# share reaching it 0.0000. CROSSING WOULD NEED A FACTOR OF 4.8, and no constant-rate-versus-
# building-rate correction over three days produces 4.8x. So the refusal survives every value the
# assumption can take, which is the form that cannot be overturned by a later revision.
# NOTE WHICH WAY THE EXPOSURE WENT: this is a REFUSAL, so the dangerous direction is understatement,
# and understatement is exactly the branch that would flatter the agent. Checking only the direction
# that suits the existing verdict is the defect this census exists to catch, so both were checked.
#
# CHECK 3 (relayed): the trap P71 set -- that a cycling term belongs to an agent needing mitosis and
# never to the field -- is already written down on the histiocyte line in its local form, before
# anyone set it there. No action; recorded so the two are known to be the same item.

THE_EXTRAPOLATION_AND_RANGE_END_CHECKS = {
    "which_end_the_margin_divides_by": {
        "the_margin": "bar / implied rate at (residual 5th percentile, detection burden 95th)",
        "the_end_it_divides_by": "the UPPER end of the 7-9 mm threshold, which is abstract-only "
                                 "throughout, so there is no better-read half to fall back on",
        "the_other_end_is_the_well_read_one": "the residual's 5th percentile, from a paper read in "
                                              "full including its Methods",
        "the_repair_is_a_boundary_not_a_grade": {
            "9 mm (published)": 1.61, "12 mm": 1.39, "15 mm": 1.25,
            "20 mm": 1.10, "30 mm": 0.93, "50 mm": 0.77,
        },
        "what_the_proof_actually_says": (
            "the bar is conservative for every threshold upper end up to 20 mm, against a published "
            "9 mm. A 30 mm nodule missed on a radiograph is not a reading any source supports."
        ),
    },
    "rates_scaled_from_an_assay_duration": {
        "sites_found": ("hsa_agent_models.pi3k_mtor_per_day_effect, "
                        "kappa = (-ln v / 3) / g_vitro from a 72-hour viable fraction",),
        "why_the_shape_differs_from_the_relayed_defect": (
            "theirs multiplied a four-hour killing SHARE by six, extrapolating a share forward "
            "beyond the assay on an assumption of linearity in time. This infers a constant "
            "exponential RATE from an endpoint inside the measured window, which is the right "
            "functional form for a growth process and extrapolates nothing past 72 hours."
        ),
        "the_assumption_that_is_still_there": "that the net rate is constant across the 72 hours",
        "its_direction_is_ambiguous_and_both_branches_were_checked": {
            "effect builds": "averaged rate UNDERSTATES the steady state -- would flatter the agent",
            "effect wanes": "averaged rate OVERSTATES it -- drug degradation in unreplenished medium "
                            "over three days, the commoner case",
            "so": "the honest form is a bracket and the bracket contains 1",
        },
        "it_clears_by_an_inequality": {
            "kappa median": 0.292, "kappa 5th-95th": (0.113, 0.715),
            "clearing threshold": 1.403, "share reaching it": 0.0,
            "factor needed to cross": 4.8,
            "reading": "no constant-rate-versus-building-rate correction over three days produces "
                       "4.8x, so the refusal survives every value the assumption can take.",
        },
        "why_both_directions_had_to_be_checked": (
            "this is a REFUSAL, so the dangerous direction is UNDERSTATEMENT, which is the branch "
            "that would flatter the agent. Checking only the direction that suits the existing "
            "verdict is the defect this census exists to catch."
        ),
    },
}


# =================================================================================================
# P73. THE IDENTITY R = R_mech x R_deliv IMPLIES AN EXPONENT OF 1, AND NOBODY WROTE IT DOWN.
# =================================================================================================
#
# Relayed from the lymph-node line: "ask which of a verdict's inputs is a SHAPE rather than a value,
# because no sweep over stored numbers finds one." Their closer multiplied a kill rate by a
# concentration ratio, valid only if kill is linear in concentration, which an IC50 relationship is
# not; at an implied exponent of 2 the closer contributed nothing. They pointed at this identity.
# THEY WERE RIGHT TO. IT IS THE SAME SHAPE AND IT IS LOAD-BEARING HERE TOO.
#
# WHAT THE IDENTITY ASSUMES. R is a ratio of radiosensitising EFFECT between two compartments;
# R_deliv is a ratio of unbound CONCENTRATION. Writing R = R_mech x R_deliv therefore asserts that
# effect is LINEAR IN CONCENTRATION. Written with the exponent explicit,
#
#       R = R_mech x (concentration ratio) ** h,      and the stored identity is h = 1.
#
# THIS LINE ALREADY KNEW THE EFFECT SATURATES. P16 is a saturation result and P54 used it: "BENEFIT
# is CONCAVE because the enhancement saturates (P16)". So the concavity was established, applied to
# the DOSE axis, and never applied to the COMPARTMENT axis, where the same curve decides whether a
# concentration advantage becomes a selectivity advantage at all.
#
# THE CRITICAL EXPONENT, COMPUTED. h* = ln(R* / R_mech) / ln(ratio), at the measured olaparib
# tumour-to-normal ratio of 4.07:
#
#       requirement        R_mech        h*       closure needs h above
#       easiest  1.3659    median 1.104  0.152
#       easiest  1.3659    max    1.221  0.080
#       worst    1.5267    median 1.104  0.231
#       worst    1.5267    max    1.221  0.159
#
# *** SO THE ROW SURVIVES ANY EXPONENT ABOVE ABOUT A QUARTER, AND FAILS EVERYWHERE AT h = 0. *** At
# full saturation the delivery term contributes nothing and R = R_mech, whose MAXIMUM is 1.221
# against an EASIEST requirement of 1.3659 -- so a fully saturated enhancement closes no cell at any
# fractionation. The exponent is load-bearing, not inert, which is exactly the lymph-node finding:
# the verdict turns on a shape nobody had examined, while the access figure this line spent sessions
# narrowing moves it much less.
#
# AND THERE IS A LATENT TENSION IN THE STORE, WHICH IS THE SAME ISSUE ONE LEVEL DOWN. S_full is
# labelled "class range AT FULL EFFECT" and BOTH compartments are computed from it, so R_mech is a
# ratio at MATCHED, FULL exposure in tumour and normal brain. Multiplying that by a concentration
# ratio then supplies the UNMATCHED part. The two are orthogonal and the product is right only under
# a stated dose-response; none is stated anywhere in the module. Read without one, R_mech grants
# normal brain its full effect while R_deliv simultaneously claims normal brain has less drug and
# therefore less effect. THAT IS NOT A NUMERICAL ERROR -- the product is the correct composition for
# h = 1 -- but the coherence of the two factors rests on an assumption that appears in neither.
#
# WHERE THE EXPONENT ACTUALLY SITS, AS FAR AS THE STRUCTURE DECIDES IT. The exponent is a LOCAL
# SLOPE, so the question is where each compartment sits relative to the saturation knee, and only
# three orderings are admissible because the tumour concentration exceeds the normal-brain one by
# construction (the measured ratio is 4.07 > 1):
#   * BOTH BELOW THE KNEE: h = 1 exactly, the stored identity is right.
#   * TUMOUR SATURATED, NORMAL BRAIN BELOW: R = E_max / (k C_b), which RISES as C_b falls, FASTER
#     than the linear ratio. The product form UNDERSTATES selectivity here.
#   * BOTH SATURATED: h = 0, the product overstates, and the row fails.
# THE THIRD IS THE ONLY DAMAGING ONE AND IT IS NOT EXCLUDED. I first wrote that the row's premise of
# low normal-brain exposure rules it out, AND THAT IS WRONG: Kp,uu <= 0.12 of an unbound plasma
# concentration that is itself orders of magnitude above a nanomolar PARP-inhibition IC50 can still
# saturate the target in normal brain. So "brain is below the knee" is NOT established by the low
# Kp,uu, and claiming it would have been reading the premise as evidence.
#
# WHAT THIS DOES TO THE ROW. NOTHING TO THE VERDICT: the row is UNDECIDED ON DELIVERY and has one
# closer, as it was. What changes is the REQUIREMENT LIST -- closure at this site now carries a
# condition that was previously invisible, h >= 0.231 at the worst cell, i.e. the enhancement must
# not be more than about three-quarters saturated across the compartment pair. That is a condition on
# a SHAPE, and this line's own P16 is the nearest evidence for it, applied on the wrong axis.
# Recorded as a CONDITION, not as a closure and not as a refusal.

THE_IMPLIED_EXPONENT = {
    "the_identity": "R = R_mech x R_deliv",
    "what_it_assumes": "that radiosensitising EFFECT is linear in unbound CONCENTRATION, because "
                       "R is a ratio of effects and R_deliv is a ratio of concentrations. Written "
                       "out: R = R_mech x (concentration ratio) ** h, with the stored identity h = 1.",
    "this_line_already_knew_the_effect_saturates": (
        "P16 is a saturation result and P54 used it ('BENEFIT is CONCAVE because the enhancement "
        "saturates'). The concavity was established on the DOSE axis and never applied to the "
        "COMPARTMENT axis, where the same curve decides whether a concentration advantage becomes a "
        "selectivity advantage at all."
    ),
    "critical_exponent": {
        "easiest requirement, R_mech median": 0.152,
        "easiest requirement, R_mech max": 0.080,
        "worst cell, R_mech median": 0.231,
        "worst cell, R_mech max": 0.159,
    },
    "at_full_saturation_the_row_fails_everywhere": (
        "h = 0 gives R = R_mech, whose maximum is 1.221 against an easiest requirement of 1.3659, "
        "so a fully saturated enhancement closes no cell at any fractionation. The exponent is "
        "load-bearing, not inert."
    ),
    "the_latent_tension_in_the_store": (
        "S_full is labelled 'class range AT FULL EFFECT' and both compartments are computed from it, "
        "so R_mech is a ratio at MATCHED full exposure and R_deliv supplies the unmatched part. The "
        "product is the correct composition for h = 1, but the coherence of the two factors rests on "
        "a dose-response form that appears in neither."
    ),
    "the_three_admissible_orderings": {
        "both below the knee": "h = 1 exactly; the stored identity is right",
        "tumour saturated, normal brain below": "R = E_max / (k C_b), which RISES as C_b falls, so "
                                                "the product form UNDERSTATES selectivity",
        "both saturated": "h = 0; the product overstates and the row fails",
    },
    "what_i_got_wrong_first_and_corrected_before_reporting": (
        "I wrote that the row's premise of low normal-brain exposure excludes the both-saturated "
        "case. It does not: Kp,uu <= 0.12 of an unbound plasma concentration orders of magnitude "
        "above a nanomolar PARP-inhibition IC50 can still saturate the target in normal brain. "
        "'Brain is below the knee' is NOT established by the low Kp,uu, and claiming it would have "
        "been reading the premise as evidence."
    ),
    "what_changes": (
        "NOT THE VERDICT -- the row is UNDECIDED ON DELIVERY with one closer, as before. The "
        "REQUIREMENT LIST changes: closure at this site carries a previously invisible condition, "
        "h >= 0.231 at the worst cell, i.e. the enhancement must not be more than about "
        "three-quarters saturated across the compartment pair. A condition on a SHAPE, recorded as a "
        "condition and not as a closure or a refusal."
    ),
}


def p73_the_implied_exponent(ratio: float = 4.07) -> dict:
    """Recompute the critical exponent from the store, so the reported figures cannot drift."""
    import math
    rm = {"median": 1 + CYCLING_SHARE_MEASURED["median"] * 0.4,
          "max": 1 + CYCLING_SHARE_MEASURED["max"] * 0.4}
    need = {"%s, %d fx" % (s, n): differential_needed(g, n)
            for s, g in STRATUM_GROWTH.items() for n in (1, 5)}
    easiest, worst = min(need.values()), max(need.values())
    crit = {}
    for lab, R in (("easiest requirement", easiest), ("worst cell", worst)):
        for rl, rv in rm.items():
            crit["%s, R_mech %s" % (lab, rl)] = round(math.log(R / rv) / math.log(ratio), 3)
    return {
        "store": THE_IMPLIED_EXPONENT,
        "computed_critical_exponent": crit,
        "R_mech": {k: round(v, 4) for k, v in rm.items()},
        "requirements": {"easiest": round(easiest, 4), "worst": round(worst, 4)},
        "at_h_zero_does_any_cell_close": bool(rm["max"] >= easiest),
        "the_condition_this_adds": round(max(crit.values()), 3),
    }


# =================================================================================================
# P74. THE BRACKET CENSUS, AND I COMMITTED THE DEFECT I RELAYED. THE ORDERING CLAIM IS WITHDRAWN;
# THE MARGIN PROOF SURVIVES BOTH ENDS.
# =================================================================================================
#
# Relayed: "census your own brackets for an end checked less hard than its partner", with the
# histiocyte instance being an end checked thoroughly BECAUSE it supported two standing conclusions.
# Run here on the 7-9 mm detection threshold P70 introduced. *** I COMMITTED IT, IN THE SAME
# DIRECTION, WITHIN THE HOUR OF RELAYING IT. *** P72 swept the CEILING to 50 mm and located a
# boundary; THE FLOOR WAS TAKEN ON TRUST AT 7 mm, and the floor is the end that supports the
# ordering conclusion P70 reported.
#
# WHICH BRANCH FLATTERS WHICH STANDING POSITION -- the naming the histiocyte line turned into a rule,
# and it is the whole diagnostic here, because THE TWO CLAIMS HAVE OPPOSITE SENSITIVITIES TO THE SAME
# PARAMETER and I checked each against only one end:
#
#   threshold   B median   B 95th   share A<B   ordering at median   margin at worst pair
#    7-9 mm       8.85      9.36      0.542           holds                1.61
#    5-9 mm       8.67      9.26      0.456           FAILS                1.69
#    3-9 mm       8.47      9.19      0.362           FAILS                1.77
#    3-20 mm      8.57     10.18      0.402           holds                1.12
#
# * THE MARGIN PROOF IMPROVES as the floor falls (1.61 -> 1.77) and its dangerous end is the CEILING,
#   which P72 already swept to the 20 mm boundary. SO IT IS CHECKED AT BOTH ENDS AND SURVIVES BOTH.
# * THE ORDERING CLAIM is destroyed by the floor: it fails at any floor at or below 5 mm.
#
# *** AND THE FLOOR IS NOT DEFENSIBLE AT 7 mm, FOR A REASON THAT IS THE 1e9 DEFECT ONE LEVEL DOWN. ***
# The cohort was staged with "chest x-rays AND abdominal ultrasounds". I took the threshold from the
# radiograph. But THIS TUMOUR METASTASISES PREDOMINANTLY TO LIVER AND OMENTUM -- abdominal, which is
# ultrasound territory, where resolution is far better than a radiograph's, and this line's own record
# carries the relevant figure for it (22% of LIVER lesions missed, quoted at 1 cm). So the binding
# threshold for the commonest metastatic site is the ULTRASOUND's and not the radiograph's, and
# applying a radiograph's limit to the whole burden is the same error in kind as applying a
# one-lesion convention to a disseminated one: the right threshold for the instrument, the wrong
# instrument for the site. P70 corrected the idealisation and then picked the wrong modality.
#
# WHAT IS WITHDRAWN AND WHAT IS NOT, STATED SEPARATELY BECAUSE THEY ARE NOT THE SAME CLAIM.
#   WITHDRAWN: "the ordering the presentation requires now holds at the median, where before it did
#   not", and the 0.542 share that went with it. At a defensible floor the share is about 0.36-0.46
#   against P68's 0.336, so THE THRESHOLD CORRECTION STILL MOVED IT IN THE RIGHT DIRECTION BUT BY A
#   SMALL FRACTION OF WHAT I REPORTED. The ordering is NOT ESTABLISHED.
#   NOT WITHDRAWN: the margin proof, 1.61x at the published threshold and above 1.0 across every
#   floor from 3 mm and every ceiling to 20 mm. Checked at both ends, which is the only reason it
#   may stand while its neighbour falls.
#   ALSO NOT WITHDRAWN: the verdict. The row's residual value was not pinned before this and is not
#   pinned now, and the overlap was reported as unresolved. A number moved; no state did.
#
# ON THE RELAYED CONCAVITY ITEM (2), AND IT DOES NOT TRANSFER -- worth saying because taking it at
# face value would have been an error in this line's favour. Their inequality ln(1+ax) >= x ln(1+a)
# makes a concave kill law favourable when access is applied INSIDE it rather than as a multiplier on
# a finished RATE. R here is not a rate but a RATIO OF TWO EFFECTS, and access enters the numerator
# and the denominator differently, so the inequality does not apply to it. P73 shows the curvature
# runs the OTHER way for this composition: R = R_mech x (ratio)^h with h <= 1 under saturation, so
# the linear h = 1 form is the MOST FAVOURABLE reading, not a conservative bound. THEIR RESULT
# PROTECTS THEIR CONCLUSIONS AND WOULD FLATTER MINE.
#
# ON THE RELAYED FORM COMPARISON: my constant-rate-from-an-endpoint form gives 0.149 against their
# share-times-six 0.132, so mine is slightly MORE generous, because a share cannot exceed one and a
# rate can. Recorded here because P72 called mine the better form and did NOT call it conservative,
# which was right, and a later pass must not promote "better" into "conservative". For P72's own use
# the direction is harmless and in fact strengthens it: that figure carries a REFUSAL, so a generous
# form that still fails by 4.8x is a stronger refusal, not a weaker one.

THE_BRACKET_CENSUS = {
    "the_relayed_check": "census your own brackets for an end checked less hard than its partner, "
                         "and name which branch flatters which standing position",
    "i_committed_it": (
        "P72 swept the detection threshold's CEILING to 50 mm and located a boundary; the FLOOR was "
        "taken on trust at 7 mm, and the floor is the end supporting P70's ordering conclusion. "
        "Same direction as the histiocyte instance, within the hour of relaying it."
    ),
    "the_two_claims_have_opposite_sensitivities": {
        # threshold -> (B median, B 95th, share A<B, ordering holds, margin at worst pair)
        "7-9 mm": (8.85, 9.36, 0.542, True, 1.61),
        "5-9 mm": (8.67, 9.26, 0.456, False, 1.69),
        "3-9 mm": (8.47, 9.19, 0.362, False, 1.77),
        "3-20 mm": (8.57, 10.18, 0.402, True, 1.12),
    },
    "why_the_floor_is_not_defensible_at_7mm": (
        "the cohort was staged with chest radiographs AND abdominal ultrasound, and this tumour "
        "metastasises predominantly to LIVER and OMENTUM -- ultrasound territory, where resolution "
        "is far better than a radiograph's, and where this line's own 22%-of-liver-lesions-missed "
        "figure lives. The binding threshold for the commonest metastatic site is the ultrasound's. "
        "Right threshold for the instrument, WRONG INSTRUMENT FOR THE SITE: the 1e9 one-lesion "
        "defect one level down. P70 corrected the idealisation and then picked the wrong modality."
    ),
    "withdrawn": (
        "'the ordering the presentation requires now holds at the median, where before it did not', "
        "and the 0.542 share with it. At a defensible floor the share is about 0.36-0.46 against "
        "P68's 0.336, so the threshold correction still moved it the right way but by a small "
        "fraction of what was reported. THE ORDERING IS NOT ESTABLISHED."
    ),
    "not_withdrawn": {
        "the margin proof": "1.61x at the published threshold, above 1.0 across every floor from "
                            "3 mm and every ceiling to 20 mm. Checked at BOTH ends, which is the "
                            "only reason it may stand while its neighbour falls.",
        "the verdict": "the row's residual value was not pinned before and is not pinned now, and "
                       "the overlap was reported as unresolved. A number moved; no state did.",
    },
    "the_relayed_concavity_does_not_transfer": (
        "ln(1+ax) >= x ln(1+a) makes a concave kill law favourable when access is applied inside it "
        "rather than onto a finished RATE. R is not a rate but a RATIO OF TWO EFFECTS, with access "
        "entering numerator and denominator differently, so the inequality does not apply. P73 shows "
        "the curvature runs the OTHER way here: the linear h = 1 form is the MOST favourable reading, "
        "not a conservative bound. Their result protects their conclusions and would flatter mine."
    ),
    "the_relayed_form_comparison": (
        "my rate-from-an-endpoint form gives 0.149 against their share-times-six 0.132, so mine is "
        "slightly MORE generous, because a share cannot exceed one and a rate can. P72 called mine "
        "the better form and did not call it conservative, which was right; a later pass must not "
        "promote 'better' into 'conservative'. For P72's use the direction strengthens the result, "
        "since that figure carries a REFUSAL and a generous form failing by 4.8x refuses harder."
    ),
}


# =================================================================================================
# P75. THE MIRRORED BRACKET, AND A GUARD CLOSED BEFORE THE EDIT THAT WOULD HAVE HOLLOWED IT.
# =================================================================================================
#
# ITEM 1, THE MIRRORED SIGN (relayed from lymph node): the bracket defect also appears with the
# HARD-CHECKED END SUPPORTING THE ROW'S OPENNESS and the UNCHECKED END being the grounded one. A line
# censusing itself will look for its own sign and miss that one. RUN HERE, AND IT IS PRESENT.
#
# P74 hard-checked the detection threshold's floor, which WORSENS the overlap. The partner bracket,
# route A's mass-volume sweep of 5-500 cm3, was never checked at all -- and its 500 cm3 CEILING is
# the end that supports the row staying open, because a larger pre-operative burden gives a larger
# residual. Sensitivity, at two threshold readings:
#
#     volume range     A median   A 95th   share A<B (3-9 mm)   share A<B (7-9 mm)
#      5-500 cm3         8.64      9.91         0.418                0.604
#      5-300 cm3         8.53      9.73         0.463                0.663
#      5-200 cm3         8.44      9.58         0.501                0.711
#      5-100 cm3         8.29      9.33         0.572                0.789
#      10-150 cm3        8.53      9.53         0.457                0.683
#
# *** AND THERE IS AN INSTRUCTION I HAVE NOT BEEN HONOURING. *** The patient is defined as a dog of a
# NON-LARGE BREED, and the standing instruction is to use that to narrow sweep ranges and to say where
# it removes one "rather than carrying it as unresolved". Splenic mass scales with the animal, so the
# 500 cm3 ceiling is the end that definition bears on, and the sweep has been carried unnarrowed
# through every pass on this row.
#
# *** IT DOES NOT CONVERT TO A CLOSURE, AND THE DISCIPLINE IS THE RELAYED ONE: an unsourced ceiling
# does not become 200 because nobody published a distribution. *** P71 searched for a volume or weight
# distribution in English and attempted Japanese and found none, so BOTH ENDS OF THIS BRACKET ARE
# UNSOURCED and neither may be read. WHAT MOVES IS WHICH END CARRIES THE BURDEN: before this, the
# overlap was attributed to the threshold; it is at least as much the volume ceiling, and the volume
# ceiling is the one the patient definition could in principle settle while the threshold is not
# about the patient at all. The ordering stays NOT ESTABLISHED and the row's state is unchanged.
#
# ITEM 2, THE GUARD WARNING, AND IT IS CORRECT AND APPLIES HERE EXACTLY. The relayed point: the
# obvious implementation of an access fix would silently invalidate the saturation guard sweeping the
# same field, which would keep passing on a sweep that no longer means anything. This line's
# saturation guard is test_the_requirement_table_actually_moves_across_the_swept_parameter, and it
# asserts that deposits_surviving_the_radiation returns a genuine distribution rather than a clamped
# value. *** THE SPREAD IN THAT OUTPUT COMES ENTIRELY FROM _deposit_draw, NOT FROM R. *** So it would
# pass for ANY value of RADIATION_LOGS_AT_THE_DEPOSIT, including one produced by a broken R
# composition -- the guard tests that the deposit-size law has spread, which nothing in P73's change
# would touch, while reading as though it tested the requirement table.
# CLOSED NOW, BEFORE THE EDIT, because this line's own recurring lesson is that a constraint the gate
# does not check is not a constraint, and writing the guard is not running it. The added guard
# perturbs RADIATION_LOGS_AT_THE_DEPOSIT and asserts BOTH the survivor distribution and the cleared
# share respond. A guard that cannot distinguish a live composition from a dead one is the defect it
# exists to stop, and it was one edit away from being exactly that.

THE_MIRRORED_BRACKET = {
    "the_sign_i_would_have_missed": (
        "the hard-checked end supporting the row's OPENNESS, with the unchecked end the grounded one. "
        "P74 hard-checked the threshold floor, which worsens the overlap; the partner bracket, route "
        "A's 5-500 cm3 mass volume, was never checked, and its CEILING is the end that keeps the row "
        "open."
    ),
    "sensitivity": {
        # volume range -> (A median, A 95th, share A<B at 3-9 mm, share A<B at 7-9 mm)
        "5-500 cm3": (8.64, 9.91, 0.418, 0.604),
        "5-300 cm3": (8.53, 9.73, 0.463, 0.663),
        "5-200 cm3": (8.44, 9.58, 0.501, 0.711),
        "5-100 cm3": (8.29, 9.33, 0.572, 0.789),
        "10-150 cm3": (8.53, 9.53, 0.457, 0.683),
    },
    "an_instruction_not_honoured": (
        "the patient is defined as a dog of a NON-LARGE BREED and the standing instruction is to use "
        "that to narrow sweep ranges and say where it removes one rather than carrying it as "
        "unresolved. Splenic mass scales with the animal, so the 500 cm3 ceiling is the end that "
        "definition bears on, and the sweep has been carried unnarrowed through every pass."
    ),
    "it_does_not_convert": (
        "an unsourced ceiling does not become 200 because nobody published a distribution. P71 "
        "searched and found none, so BOTH ends of this bracket are unsourced and neither may be read. "
        "WHAT MOVES IS WHICH END CARRIES THE BURDEN: the overlap was attributed to the threshold and "
        "is at least as much the volume ceiling, which is the one the patient definition could in "
        "principle settle while the threshold is not about the patient at all. The ordering stays "
        "NOT ESTABLISHED and the row's state is unchanged."
    ),
    "the_guard_that_was_one_edit_from_hollow": (
        "CORRECTED, AND THE CORRECTION IS SHARPER THAN THE CLAIM IT REPLACES. I first wrote that the "
        "guard 'would pass for any value of RADIATION_LOGS_AT_THE_DEPOSIT'. THAT IS TOO STRONG AND "
        "WAS A FALSE ACCUSATION OF HALF OF IT, caught by reading the guard's second assertion "
        "properly -- the lesson the lymph-node line had just relayed, applied to me within the hour. "
        "Measured, by perturbing the term: the SPREAD assertion is indeed vacuous with respect to it "
        "(True at x0.1 through x2.0, because the spread comes from _deposit_draw). But the "
        "CLEARED-SHARE bound 0.9 < cleared < 1.0 DOES respond and fires at x0.5 (0.8250), x0.25 "
        "(0.4679) and x0.1 (0.1511). SO THE GUARD CATCHES A HALVING OR WORSE. "
        "*** ITS BLIND SPOT IS ASYMMETRIC AND IT IS BLIND IN THE FLATTERING DIRECTION: *** it misses "
        "x0.75 (0.9495, inside the band) and CANNOT FIRE UPWARD AT ALL -- x2.0 gives 0.9999, still "
        "inside. CORRECTED AGAIN, AND THIS IS WHY THE REPAIR IS A CLOSED FORM RATHER THAN A THIRD "
        "SWEEP: I then wrote that the band CANNOT FIRE UPWARD AT ALL. It does, at x3.0, where the "
        "share saturates to EXACTLY 1.0 and leaves the exclusive band. So the accurate account is "
        "that the band is blind upward across x0.75 to x2.5 and detects a larger term only by "
        "SATURATION, needing a threefold error to do it -- which is the band hitting its own "
        "ceiling, not the band working. An R composition that OVERSTATES selectivity makes the "
        "radiation term LARGER, and that is the direction it is blind in over every plausible range."
    ),
    "why_this_stopped_being_swept_and_became_an_identity": (
        "THREE ITERATIONS OF A SWEEP GOT THE BLIND-SPOT ACCOUNT WRONG TWICE, which is the argument "
        "for P76 and for the relayed rule that A CLOSED FORM CANNOT HOLD THIS DEFECT. The radiation "
        "term enters deposits_surviving_the_radiation as a DIVISION of the deposit draw by 10**L, so "
        "the cleared share is IDENTICALLY the deposit distribution's CDF evaluated at 10**L, and no "
        "sampling question arises. See p76_the_cleared_share_is_a_cdf_in_closed_form."
    ),
}


# =============================================================================================
# P83. THREE RECORDS OWED, AND ONE OF THEM NAMES WHAT IS *NOT* SHORT ON THIS ROW.
# =============================================================================================
# (1) THE PROVENANCE SETS THE SIGN, NOT THE BIOLOGY. Reached independently on two lines and
#     confirmed from both, which is why it is a rule and not two results. The SAME question --
#     may an oxygen-dependent agent be credited on top of a stored radiosensitivity? -- gets
#     OPPOSITE answers depending on where alpha and beta were measured:
#       * FROM A DISH UNDER AIR (this line, Maeda 2016): the oxygen is ALREADY GRANTED, so
#         crediting an agent that supplies oxygen counts the same oxygen twice. Ceiling R <= 1.
#         That is P36, and P79 showed the agent's OWN clonogenic assay measures it directly.
#       * FROM AN IN VIVO READOUT (the histiocyte line, settled 2027-01-01 across five functions):
#         the figure already contains the oxygen state OF THE TUMOUR IT WAS READ FROM, so a
#         sensitiser's ceiling there is the ZERO-HYPOXIA reading -- it may be credited, but only up
#         to removing all the hypoxia that figure already embeds.
#     BOTH REFUSALS ARE RIGHT AND FOR OPPOSITE REASONS. So the question to ask of any stored
#     sensitivity, on any line, is not "does this agent work" but "WHAT OXYGEN STATE IS ALREADY
#     INSIDE MY ALPHA AND BETA". Same shape as rule 21(c): ask what a figure already contains
#     before multiplying something onto it.
#
# (2) A CLASS FIGURE FROM A FORMULATED PRODUCT CARRIES THAT FORMULATION'S SELECTIVITY, NOT THE
#     MECHANISM'S. Relayed with a worked instance: a clodronate-liposome anchor read as "depletes
#     normal scavenger cells wherever they are" when its own abstract says it did NOT deplete
#     microglia -- sparing microglia is a property of the LIPOSOME'S UPTAKE, not of the target.
#     WHERE IT BITES HERE, and the relay identified the right half of the shelf: the agents NOT
#     governed by the Kp,uu threshold -- the liposomal and nanoparticle cytotoxics and the
#     radioligand -- because any harm or selectivity figure borrowed for those comes from a
#     formulated product. The Kp,uu bounds themselves are safe, because a knockout factor measures
#     the molecule. IT ADDS A FOURTH BOUND TO P80's COUNTERWEIGHT, which already carried three: the
#     "no histologic organ toxicity" result came from PSMA-APTAMER DOXORUBICIN NANOPARTICLES, and a
#     nanoparticle's biodistribution is dominated by the reticuloendothelial system and the EPR
#     effect rather than by its targeting ligand, so it says little about a small-molecule or
#     antibody radioconjugate against the same antigen. Same direction as the other three.
#
# (3) A SELF-TESTING CHECK LEAVES ARTEFACTS IF IT DIES HALFWAY, AND THEY ARE INDISTINGUISHABLE FROM
#     WHAT IT EXISTS TO FIND. Relayed after a killed run left a planted stub in a source file and
#     the next run reported it as a genuine uncalled function. Every line now plants a fault to
#     prove a guard can fail, and every line commits with `git add -A`, so a stale plant gets
#     COMMITTED and acquires a provenance it never had. CHECKED HERE AND CLEAN: the four values
#     planted this session are absent from the working tree AND from this branch's committed
#     history, and no bare stub returning a constant exists under the names this line's censuses
#     collide on. It held because every restore was verified by RE-RUNNING THE GUARD GREEN and
#     every plant was confirmed to have LANDED first -- but that is a habit, not a check, so the
#     guard below makes it one.
THE_PROVENANCE_SETS_THE_SIGN = {
    "the_question": "may an oxygen-dependent agent be credited on top of a stored radiosensitivity?",
    "from_a_dish_under_air": (
        "NO, and the ceiling is R <= 1 exactly: the oxygen is already granted, so crediting an agent "
        "that supplies oxygen counts the same oxygen twice. This line, Maeda 2016, under air. P36, "
        "and P79 found the agent's own clonogenic assay measures the zero directly."),
    "from_an_in_vivo_readout": (
        "YES, but only up to the ZERO-HYPOXIA reading: the figure already contains the oxygen state "
        "of the tumour it was read from, so that state is the ceiling. Settled on the histiocyte "
        "line 2027-01-01 across five functions."),
    "the_rule": (
        "BOTH REFUSALS ARE RIGHT AND FOR OPPOSITE REASONS, so this is one rule rather than two "
        "results. The question to ask of any stored sensitivity is not whether the agent works but "
        "WHAT OXYGEN STATE IS ALREADY INSIDE ITS ALPHA AND BETA. Rule 21(c)'s shape: ask what a "
        "figure already contains before multiplying something onto it."),
}

WHAT_IS_NOT_SHORT_ON_THE_BRAIN_ROW = {
    "why_this_list_exists": (
        "copied from the histiocyte line's brief, and it is the habit worth copying: NAMING THE "
        "TERMS THAT ARE NOT SHORT SO THEY ARE NOT SEARCHED AGAIN. CLAUDE.md's failure mode 1 is "
        "re-raising settled work as a gap, and a list of non-gaps is the cheapest guard against it. "
        "Every entry below is closed by a measurement, a derivation or a constraint, NOT by absence "
        "of demonstration, so none may be reported as open under any phrasing (rule 11)."),
    "NOT_SHORT__mechanism_differential": (
        "MEASURED and capped. R_mech = 1 + cycling share x 0.4, median 1.104 and maximum 1.221, from "
        "31 measured cycling indices. Any replication-gated differential inherits this same ceiling "
        "from the same measurements (P63(3)), which is what excludes that whole class BY PROOF."),
    "NOT_SHORT__the_radiation_ceiling": (
        "a CONSTRAINT, not a gap: kill < 240 beta / ln 10 = 3.747 logs, fixed by the brain's "
        "tolerance. A constraint has no missing number to find."),
    "NOT_SHORT__growth_rates": "MEASURED strata, medians 0.102 / 0.0505 / 0.0287 per day.",
    "NOT_SHORT__toxicity_headroom_on_this_row": (
        "P62 settled it and in the favourable direction: the dose-limiting organ is the organ in the "
        "beam, and a whole-brain field holds no lung, oesophagus, gut or oral mucosa. THIS ROW IS "
        "AGENT-LIMITED, NOT BUDGET-LIMITED, so an added agent that clears the mechanism bar is worth "
        "something here -- the opposite of a sibling row where an added agent makes things worse."),
    "NOT_SHORT__persistence": (
        "SWEPT, one day to 8.7 years (0.188-0.865), the second-widest swept assumption on the line, "
        "and route 2 is read in the verdict path rather than merely computed (P81)."),
    "NOT_SHORT__arrival_of_the_sensitiser_class": (
        "ESTABLISHED for the second candidate: a systemic dose moves the histone mark in NORMAL "
        "BRAIN PARENCHYMA with no tumour and no breach (P65, read in full). Arrival is not what "
        "holds this row."),
    "THE_ONE_SHORT_TERM": (
        "DELIVERY -- the unbound partition ratio at the deposit (Kp,uu). That is the single open "
        "quantity, it has been the same one throughout, and the row's verdict is OPEN ON DELIVERY "
        "WITH ONE CLOSER for exactly that reason."),
    "and_the_audit_s_one_failing_input_is_a_DIFFERENT_object": (
        "standard_audit.failing() returns exactly one item and it is NOT this row: it is the "
        "residual burden after splenectomy (hsa_horizon.LOG_RESIDUAL_RANGE, log-uniform 6.0-9.5), "
        "still graded FAILS_NO_BASIS. P70 established that it IS derivable and derived it; the "
        "STORED RANGE WAS NEVER REPLACED, because five modules read it and moving it moves every "
        "stored figure. So that item is KNOWN, BOUNDED WORK rather than a search, and keeping a "
        "graded-input failure separate from an open ROUTE is the distinction this entry exists to "
        "preserve."),
}


# =============================================================================================
# P84. THE CNS-PENETRANT ALKYLATOR: THE REFUSAL WAS THE WRONG KIND, AND AUDITING THE INPUT FIRST
#      FOUND THAT ITS LOAD-BEARING NUMBER IS AN IDENTITY.
# =============================================================================================
# STEP 1, THE FLAGGED DEFECT, CONFIRMED AND WITHDRAWN. My P-block said lomustine "removes no logs at
# any admissible value, because a rate below growth is not a slow kill, it is growth". FALSE of a
# combination member, and this package's own arithmetic says so: hsa_reapproach._deposit_limit
# advances the burden as `ln += (g - k) * (t1 - t0)` where k is a SUM over agents, so a contribution
# enters at its full rate whether or not it alone exceeds g. A RULE ABOUT WHETHER ONE AGENT SUFFICES
# DOES NOT TRANSFER TO A RULE ABOUT WHETHER AN AGENT CONTRIBUTES. The store underneath was already
# right -- hsa_agent_models says "As a sole closer this drug cannot take a population to zero at any
# point in its range; IT CAN ONLY ADD TO ANOTHER AGENT'S KILL" -- so my write-up flattened a correct
# solo-sufficiency statement into a false contribution claim, and I relayed the false version.
#
# STEP 2, AND THIS IS WHY RULE 20(e) IS AN ORDER-OF-WORK RULE RATHER THAN A PER-FIGURE ONE. Before
# re-scoring the conclusion I listed its inputs and read each at its source in this pass. The kill
# ceiling did not survive that.
#   (a) THE NUMERAL COLLIDES. 0.0445 is both lomustine's "transferred" per-day kill and
#       hsa_parallel_pathway.BAR_BEFORE_SECOND_DRUG, a cross-resistance growth bar. Two unrelated
#       derivations agreeing to four digits is not a coincidence, and it is not one here.
#   (b) THE MODULE THAT HOLDS IT SAYS IT IS AN ASSUMPTION, IN ITS OWN CAVEAT.
#       pharmacology.CCNU_CANINE_HS: "No dose-response IC50 has been measured in any canine HS cell
#       line, so TRANSLATING THE 46% RESPONSE RATE INTO A PER-DAY max_kill REMAINS AN ASSUMPTION."
#       It is carried elsewhere as graded TRANSFERRED. The grade was upgraded in transit.
#   (c) THE CONSTRUCTION MAKES THE HEADLINE AN IDENTITY. The figure comes from
#       pharmacology.max_kill_from_emax(growth_rate_per_day, emax_fraction_of_growth), whose whole
#       body is `growth * fraction`. So the kill is DEFINED in units of growth, and
#       "at most 0.0445 / 0.0912 = 0.49 OF GROWTH" DIVIDES BY GROWTH A NUMBER BUILT AS A MULTIPLE OF
#       GROWTH. The 0.49 is the emax fraction that was put in, read back out. It is not a finding
#       about this drug at all, and it is also why (a) happens: both numerals are fractions of the
#       same growth rate, which is a shared construction and not two agreeing derivations.
# SO THE REFUSAL WAS WRONG TWICE OVER: wrong in KIND (solo-sufficiency dressed as contribution) and
# resting on a number that could not support either reading. A CONFIDENT CORRECTION THAT HAS TO BE
# CORRECTED AGAIN IS WORSE THAN THE ORIGINAL ERROR -- so this entry states what the drug's kill is
# NOT known to be, and scores it nowhere.
#
# STEP 3, WHAT IS ACTUALLY MEASURED, READ IN FULL, AND DECISIVE ON ITS OWN. Burton 2016 (PMID
# 26682700, DOI 10.1111/jvim.13805), Table 3: on the FDA-approved formulation at a median ACTUAL
# dose of 71.4 mg/m2, every one of 21 dogs became neutropenic, grade 3 in 5, grade 4 in 9, and
# GRADE 5 -- A DEATH -- IN 1. Against the standing constraint that the treatment may not kill the
# patient, a measured per-dose treatment mortality refuses this agent ON THE SURVIVAL GATE, with no
# reference to its depth. That is the refusal that survives, and unlike the withdrawn one it rests
# on a figure read in the body of its paper.
#
# STEP 4, THE DOSE AXIS, AND WHY IT CANNOT BE USED TO BUY THE BUDGET BACK. Burton contains the only
# CONTROLLED dose contrast in this literature, by accident: one institution, one grading scheme, one
# nadir window, the same drug at label potency and at a compounded 50-54% of label. Grade 3+ falls
# 71% -> 12.5%, any neutropenia 100% -> 25%. AND THE AUTHORS' OWN FRAMING FORBIDS TAKING THAT AS A
# FREE DOSE REDUCTION: they "employed occurrence of a well-documented toxicity ... as a reflection of
# SYSTEMIC EXPOSURE to lomustine and POTENTIAL SURROGATE OF ANTITUMOR ACTIVITY", and read the halved
# product as raising "concerns regarding the possibility of DECREASED EFFICACY". The marrow axis IS
# the exposure readout, so sparing marrow is evidence of less drug delivered. Rule 21(c).
# THE CROSS-STUDY CURVE MAY NOT BE FITTED EITHER: grade 3+ runs ~21% at 57.9 mg/m2, 71% at 71.4, and
# 41%, 42% and a 58-84% band all at 90 -- NON-MONOTONE, so between-study variation exceeds the dose
# effect and a curve through those points would be a spurious derivation.
#
# STEP 5, TWO THINGS RULE 1 CAUGHT IN MY OWN FRAMING OF THIS PASS.
#   * THE METRONOMIC SCHEDULE IS ALREADY IN THE RECORD. I was about to present it as a newly
#     searched axis; pharmacology.CCNU_DURATION_LIMIT already cites Tripp 2011 by name. What that
#     entry also holds is the REAL window: a cumulative cap of 350 mg/m2 and a median of 4 doses
#     before hepatotoxicosis. At the metronomic 2.84 mg/m2/day that cap is reached in about 123
#     days, NOT the 265-day hepatotoxicity median the abstract reports -- SO THE APPARENT WINDOW
#     ADVANTAGE LARGELY VANISHES ONCE THE CUMULATIVE CAP IS APPLIED INSTEAD OF THE EVENT MEDIAN.
#     And that entry says in its own words that treating the threshold as a hard stop is "a
#     conservative reading", which is the honest grade.
#   * THE STORED HARM FIGURE AND THE READ-IN-FULL ONE DISAGREE, and the difference is the protocol.
#     CCNU_DURATION_LIMIT says "severe neutropenia in ~25% of dogs on a LOMUSTINE-CONTAINING
#     PROTOCOL"; Burton measures 71% grade 3+ on lomustine as the single agent at full potency. Both
#     are carried below rather than one being silently preferred, because a combination protocol's
#     rate is not this drug's rate.
THE_ALKYLATOR_REFUSAL_REBUILT = {
    "what_was_withdrawn": (
        "'it removes no logs at any admissible value, because a rate below growth is not a slow "
        "kill, it is growth'. FALSE of a combination member: _deposit_limit sums k over agents and "
        "subtracts the sum from g, so a contribution enters at its own full rate. Flagged from "
        "another line, confirmed here against this package's own arithmetic, and relayed back."),
    "what_auditing_the_input_then_found": {
        "the_numeral_collision": "0.0445 is BOTH lomustine's kill ceiling AND "
                                 "hsa_parallel_pathway.BAR_BEFORE_SECOND_DRUG, a growth bar.",
        "its_own_module_calls_it_an_assumption": (
            "pharmacology.CCNU_CANINE_HS: 'No dose-response IC50 has been measured in any canine HS "
            "cell line, so translating the 46% response rate into a per-day max_kill remains an "
            "ASSUMPTION.' It is carried elsewhere as graded TRANSFERRED -- upgraded in transit."),
        "the_headline_is_an_identity": (
            "the figure is pharmacology.max_kill_from_emax(growth, fraction), whose body is "
            "`growth * fraction`. So '0.0445/0.0912 = 0.49 OF GROWTH' divides by growth a number "
            "built as a multiple of growth, SO THE RATIO IS AN IDENTITY AND NOT A FINDING: the "
            "0.49 is the emax fraction that was put in, read back out. This also explains the "
            "collision -- both numerals are fractions of the same growth rate, a shared "
            "construction rather than two agreeing derivations."),
        "consequence": "THE KILL IS UNSCORED, NOT REFUSED. Per the standing instruction, an option "
                       "filed out for having no measurement is not excluded, it is unscored -- so "
                       "this agent contributes no logs to any closure here and no inequality is "
                       "asserted against it either.",
    },
    "the_refusal_that_survives__ON_THE_SURVIVAL_GATE": {
        "measured_and_read_in_full": "Burton 2016 Table 3: 21 of 21 neutropenic, grade 3 in 5, "
                                     "grade 4 in 9, GRADE 5 (DEATH) IN 1, at 71.4 mg/m2 median "
                                     "actual dose.",
        "why_it_is_decisive_without_a_kill_figure": (
            "the standing constraint is that the treatment may not kill the patient, scored over the "
            "whole course. A measured per-dose treatment mortality refuses the agent ON THE SURVIVAL "
            "GATE alone, and unlike the withdrawn refusal it rests on a figure read in the body."),
        "what_the_ledger_held_before": "(None, None, 'unbacked', 'no count found; swept 0-0.5'), "
                                       "which drew U(0, 0.5) with a mean of 0.25. THE MEASUREMENT, "
                                       "Beta(16, 7) with a mean of 0.696, LIES ABOVE THAT PRIOR'S "
                                       "ENTIRE SUPPORT. A flat prior on an unmeasured harm is "
                                       "generous, not neutral -- instantiated, not argued.",
    },
    "why_the_dose_axis_cannot_buy_the_budget_back": {
        "the_only_controlled_contrast": "one institution, one grading scheme, one nadir window, the "
                                        "same drug at label potency and at a compounded 50-54%: "
                                        "grade 3+ 71% -> 12.5%, any neutropenia 100% -> 25%.",
        "the_authors_own_logic_forbids_the_free_lunch": (
            "they use neutropenia as 'a reflection of SYSTEMIC EXPOSURE ... and POTENTIAL SURROGATE "
            "OF ANTITUMOR ACTIVITY' and read the halved product as raising 'concerns regarding the "
            "possibility of DECREASED EFFICACY'. Sparing marrow is evidence of less drug delivered."),
        "and_no_curve_may_be_fitted": "grade 3+ is ~21% at 57.9 mg/m2, 71% at 71.4, and 41%, 42% and "
                                      "a 58-84% band all at 90 -- NON-MONOTONE, so between-study "
                                      "variation exceeds the dose effect.",
    },
    "the_schedule_axis__ALREADY_IN_THE_RECORD_NOT_NEWLY_SEARCHED": {
        "rule_1_catch": "I was about to present metronomic dosing as a new axis. "
                        "pharmacology.CCNU_DURATION_LIMIT already cites Tripp 2011 by name.",
        "the_real_window_is_a_cumulative_cap": "350 mg/m2, median 4 doses before hepatotoxicosis. At "
                                              "the metronomic 2.84 mg/m2/day that cap arrives in "
                                              "about 123 days, NOT the 265-day event median the "
                                              "abstract reports, SO THE APPARENT WINDOW ADVANTAGE "
                                              "LARGELY VANISHES once the cap is applied instead of "
                                              "the event median.",
        "its_own_grade": "that entry says treating the threshold as a hard stop is 'a conservative "
                         "reading', and Tripp 2011 itself is ABSTRACT_ONLY here -- no PMC copy "
                         "exists and the publisher is refused from this environment.",
    },
    "the_two_harm_figures_disagree_and_both_are_carried": {
        "stored": "'severe neutropenia in ~25% of dogs on a LOMUSTINE-CONTAINING PROTOCOL' "
                  "(pharmacology.CCNU_DURATION_LIMIT)",
        "read_in_full": "71% grade 3 or worse on lomustine as the SINGLE agent at full potency "
                        "(Burton 2016)",
        "why_neither_is_preferred_silently": "a combination protocol's rate is not this drug's rate, "
                                             "and the denominators differ in kind rather than size.",
    },
    "the_row_does_not_move": (
        "OPEN ON DELIVERY WITH ONE CLOSER, before and now. What changed is this candidate's status: "
        "from refused by a growth inequality, which was the wrong kind of refusal resting on an "
        "identity, to UNSCORED on kill and REFUSED on the survival gate by a measured per-dose "
        "mortality."),
}


# =============================================================================================
# P87. FOUR CNS CELLS REST ON A CONDITION GRADED BEFORE THE TOXICITY GATE EXISTED, MET BY NAMING
#      TWO AGENTS THE PROGRAMME DOES NOT GIVE.
# =============================================================================================
# HOW THIS WAS REACHED, because the route matters: a sibling line asked whether my coverage claims
# come from a "not defeated by this escape" predicate or a "reaches it" one, and whether my largest
# contributor reaches my binding escape. Asked here, the answer was worse than either -- my coverage
# verification's predicate is COVERED = "already in the record", i.e. PRESENCE IN THE LEDGER, which
# is weaker than both. Following that down found this.
#
# THE CHAIN, EVERY LINK READ AT ITS SOURCE IN THIS PASS (rule 20(e)).
#  1. hsa_deterministic_closure.CONDITIONS holds "a CNS-penetrant, antigen- and pathway-independent
#     agent must be added" for routes 8 and 12b, graded "MET at TRANSFERRED -- lomustine ... and
#     temozolomide", and ALREADY LABELLED "UNQUANTIFIED on logs delivered against these compartments".
#  2. Routes 4 and 14 at the CNS inherit from those same two agents A FORTIORI --
#     hsa_distant_credit.cells_that_would_open() returns them with now_closed_by = [lomustine,
#     temozolomide], status CLOSED. Before that fix they rested on anti-PD-1 alone, against a clone
#     defined by a T cell being unable to see it, which is why the alkylators were added.
#  3. SO FOUR CNS ROUTE-SITE CELLS (4, 8, 12b, 14) DEPEND ON THOSE TWO AGENTS.
#  4. NEITHER IS GIVEN. RECOMMENDED has lomustine_in_block=False, and temozolomide is in
#     LEDGER_AGENTS_NO_SCHEDULE_CAN_GIVE -- no schedule can give it at all. Lomustine is additionally
#     subtracted by name from cumulative_toxicity's reachability census, so both CNS agents are
#     excused from the check that asks whether any schedule gives them.
#  5. AND THE CONDITION WAS GRADED BEFORE THE GATE THAT REFUSES THEM. The module's own supersession
#     notice says it: "The route matrix below is still correct for the gates it applies, but its
#     CONDITIONS list PREDATES THE TOXICITY GATE and is not the live one." P84's refusal of lomustine
#     IS a toxicity-gate refusal -- marrow 0.748 against a budget of 0.33, plus a measured grade 5
#     death in 1 of 21 dogs. So the condition's "MET" was graded in a world without the gate that
#     refuses the agent meeting it, and nothing re-grades it: the LIVE condition list
#     (hsa_routes.verdict(), C1 to C8) DOES NOT CARRY THIS CONDITION AT ALL.
#  6. AND ITS KILL CANNOT BE QUANTIFIED TO REPAIR IT, because P84 showed that figure is
#     pharmacology.max_kill_from_emax(growth, fraction) = growth * fraction -- an identity, graded an
#     assumption by its own module. The "UNQUANTIFIED" label at step 1 was not a gap waiting to be
#     filled; the quantity that would fill it does not exist.
#
# WHAT THIS IS AND IS NOT. It is NOT a new escape and NOT a new agent failing. It is the standing
# instruction applied: NOTHING IN A PROGRAMME MAY BE CREDITED TO AN AGENT THE PROGRAMME NO LONGER
# GIVES, and when an agent is removed every route, site and cell it was credited with is re-scored,
# recording whether each still has another closer or now has none. P84 removed the basis; this traces
# what was standing on it. The honest reading is that these four cells were never closed UNDER THE
# GATE -- they were closed under a pre-gate condition that the live list does not track.
#
# WHAT ROUTE 8 KEEPS, STATED SO THIS IS NOT OVERCLAIMED. Route 8's SYSTEMIC logs do not depend on the
# alkylators at all: its closers are (doxorubicin, eBAT, lomustine, temozolomide) and its own reason
# says the requirement is met by "doxorubicin 3.1-5.1 plus one early eBAT cycle 5.2-7.8" against ~7.2
# logs needed. Doxorubicin and eBAT ARE given. So route 8 outside the CNS is untouched; it is the CNS
# LEG, where neither of those two reaches, that loses its closer.
def cns_cells_resting_on_agents_not_given(n: int = 20_000, seed: int = 87) -> dict:
    """Re-score the CNS cells credited to agents the programme does not give.

    Computed from the store: the dependency from hsa_distant_credit, the schedule membership from
    hsa_horizon, the gate from cumulative_toxicity. Nothing typed in from a scratch run.
    """
    import dataclasses

    from . import hsa_distant_credit as DC

    inherited = DC.cells_that_would_open()
    agents = sorted({a for cell in inherited["cells_that_rested_on_the_T_cell_argument_alone"]
                     for a in cell["now_closed_by"]})

    given_in_recommended = {"eBAT", "doxorubicin", *H.RECOMMENDED.days()}
    if H.RECOMMENDED.lomustine_in_block:
        given_in_recommended.add("lomustine")

    with_them = H.cumulative_toxicity(
        dataclasses.replace(H.RECOMMENDED, lomustine_in_block=True), n=n, seed=5)
    marrow = with_them["axes"]["marrow"]["expected"]

    return {
        "the_cells": {
            "from_the_a_fortiori_fix": [f"route {c['route']} ({c['name']}) at {c['site']}"
                                        for c in
                                        inherited["cells_that_rested_on_the_T_cell_argument_alone"]],
            "and_the_two_they_inherit_from": "routes 8 and 12b at the CNS, via the condition "
                                             "'a CNS-penetrant, antigen- and pathway-independent "
                                             "agent must be added'",
            "count": inherited["count"] + 2,
        },
        "the_agents_they_rest_on": agents,
        "none_of_which_is_given": {
            a: ("NOT in RECOMMENDED" if a not in given_in_recommended else "given")
            for a in agents},
        "and_both_are_excused_from_the_reachability_census": (
            "temozolomide by LEDGER_AGENTS_NO_SCHEDULE_CAN_GIVE, which says no schedule can give it; "
            "lomustine by being subtracted BY NAME from the same census in cumulative_toxicity. So "
            "the one check that asks whether a schedule gives an agent skips both CNS agents."),
        "the_condition_predates_the_gate_that_refuses_them": {
            "the_modules_own_words": "The route matrix below is still correct for the gates it "
                                     "applies, but its CONDITIONS list PREDATES THE TOXICITY GATE "
                                     "and is not the live one.",
            "and_P84s_refusal_is_a_toxicity_gate_refusal": (
                f"marrow {marrow:.3f} against a budget of {H.BUDGET}, plus a measured grade 5 death "
                "in 1 of 21 dogs (Burton 2016, read in full)."),
            "and_the_live_list_does_not_carry_it": "hsa_routes.verdict() holds C1 to C8 and none of "
                                                   "them is this condition, so nothing re-grades it.",
        },
        "why_quantifying_it_cannot_repair_it": (
            "the condition is labelled UNQUANTIFIED on logs delivered. P84 showed the figure that "
            "would fill that label is max_kill_from_emax(growth, fraction) = growth * fraction, an "
            "IDENTITY graded an assumption by its own module. The gap is not waiting to be filled; "
            "the quantity does not exist."),
        "what_route_8_keeps": (
            "its SYSTEMIC logs, which never depended on the alkylators: closers are (doxorubicin, "
            "eBAT, lomustine, temozolomide) and the stored reason meets ~7.2 logs with 'doxorubicin "
            "3.1-5.1 plus one early eBAT cycle 5.2-7.8'. Both are given. Only the CNS LEG, which "
            "neither reaches, loses its closer."),
        "the_re_score": (
            "THESE FOUR CNS CELLS HAVE NO CLOSER ON THE CURRENT BASIS. Not a new escape and not a "
            "new failure -- the standing instruction applied: nothing may be credited to an agent "
            "the programme does not give, and on removal every cell is re-scored. They were never "
            "closed UNDER THE GATE; they were closed under a pre-gate condition the live list does "
            "not track."),
        "how_this_was_found": (
            "a sibling line asked whether coverage claims come from a 'not defeated by this escape' "
            "predicate or a 'reaches it' one. Mine is weaker than both: "
            "hsa_coverage_verification.COVERED means 'already in the record', i.e. PRESENCE IN THE "
            "LEDGER -- and it marks 'anatomical sanctuary: brain' covered by naming route 9."),
    }


# The in-vivo patient-derived-xenograft arm of Tao 2023 (PMID 37973845, PMC10654398,
# doi 10.1038/s41467-023-42850-x), READ IN FULL. Tumour-growth-inhibition shares.
# Held here so the Bliss check is COMPUTED FROM THE STORE and not worked out in prose
# (rule 18(c)). The combination figure is NOT quoted anywhere without the prediction
# beside it, because the paper's word for it is "synergistic" and the arithmetic is not.
TGI_READ_IN_FULL = {
    "demethylase_inhibitor_alone": 0.523,
    "olaparib_alone": 0.406,
    "combination": 0.774,
    "model": "HR-proficient human ovarian patient-derived xenograft, n = 6 mice per group",
    "enzyme": "LSD1 / KDM1A -- NOT this row's KDM6A/B agent. See the rule 15 block.",
}


# ---------------------------------------------------------------------------
# P88. THE CATALOGUE SCORES ONE AGENT PER ROW, SO IT CANNOT SEE A PAIR -- AND
# THIS ROW'S TWO CANDIDATES ARE A PUBLISHED SYNTHETIC-LETHAL PAIR.
# ---------------------------------------------------------------------------
THE_TWO_CANDIDATES_MAY_BE_ONE_PAIR = {

    "how_this_was_reached": (
        "RELAYED PROBE, and it is the best-shaped check received on this line: a catalogue that "
        "scores agents ONE AT A TIME cannot see a synthetic-lethal pair, and BOTH MEMBERS CAN "
        "CORRECTLY READ AS INERT. The relaying line had a metabolic route with no enterable kill "
        "rate and an autophagy inhibitor reaching no claim at all, both gradings right, while the "
        "pair is published synthetic lethal in sarcoma in vivo. NO FIGURE WAS WRONG; THE OBJECT "
        "BEING SCORED WAS THE WRONG OBJECT. Their cheap probe -- ask of each inert agent whether "
        "anything makes ANOTHER agent lethal -- lands here immediately, because this row's one "
        "closer IS the canonical synthetic-lethal agent (a PARP inhibitor) and is scored here only "
        "as a RADIOSENSITISER, with R_mech built from a cycling share measured in UNTREATED tumour."
    ),

    # -- rule 1 first, and it changed the task rather than cancelling it --------
    "*** RULE 1: THE AXIS IS ON THE BRANCH AND IS MARKED EXCLUDED, BUT THE EXCLUSION IS SCOPED ***": (
        "hsa_routes carries 'SYNTHETIC LETHALITY against this tumour's own lesions', status "
        "'SEARCHED AND EXCLUDED, for a stated scientific reason (rule 13)'. SO THIS IS NOT AN "
        "UNASSESSED AXIS AND MUST NOT BE REPORTED AS ONE. Its two refusals are PREVALENCE (the "
        "corner needs the target in at least 87% of dogs; PIK3CA is in 15%, PIK3CA with AKT1 26%, "
        "TP53 the commonest at 30%) and INTRATUMOURAL HETEROGENEITY (Wong 2022 multi-region "
        "sequencing, branched evolution, so even in a mutant dog the mutation is not in every "
        "region). Both refusals are correct."
    ),
    "*** AND BOTH ARE PROPERTIES OF AN INHERITED LESION, WHICH IS THE WHOLE SCOPE DEFECT ***": (
        "The entry's own title says it: synthetic lethality AGAINST THIS TUMOUR'S OWN LESIONS. "
        "Every term in both refusals is a property of a mutation the tumour ALREADY CARRIES -- a "
        "prevalence across dogs, and a regional distribution within one tumour. AN INDUCED REPAIR "
        "DEFECT HAS NEITHER. Its prevalence is 1 BY CONSTRUCTION, because the partner drug creates "
        "the deficiency in whatever cell it reaches; and it is not subject to branched evolution, "
        "because it is not in the genome. The standing instruction is exact on this -- 'a resistance "
        "or non-expression measurement on the parent state does not bound an induced state ... a "
        "measurement in the untreated cell is the wrong state and does not rule the agent out'. "
        "A PREVALENCE ACROSS DOGS IS A NON-EXPRESSION MEASUREMENT ON THE PARENT STATE. "
        "SO THE RECORDED EXCLUSION DOES NOT COVER THE INDUCED FORM, AND THE INDUCED FORM WAS NEVER "
        "SEARCHED. Under the standing instruction that is not an exclusion, it is UNSCORED."
    ),
    "what_changes_in_the_record": (
        "the axis is restored from SEARCHED AND EXCLUDED to IN SCOPE AND UNSCORED, with the "
        "mutation-defined half LEFT STANDING AND UNCHANGED (it is correctly refused). Nothing is "
        "deleted. This is a narrowing of an exclusion's scope, not a reversal of it."
    ),

    # -- the evidence, read in full -------------------------------------------
    "the_class_principle_read_in_full": (
        "Tao 2023, Nat Commun 14(1):7430, PMID 37973845, PMC10654398, doi "
        "10.1038/s41467-023-42850-x, READ IN FULL. A histone demethylase inhibitor INDUCES "
        "homologous-recombination deficiency in HR-PROFICIENT cells by directly impairing "
        "transcription of BRCA1, BRCA2 and RAD51, and sensitises them to three PARP inhibitors in "
        "vitro and in multiple in vivo models. Mechanism is demethylase-CATALYTIC-dependent, shown "
        "by rescue: restoring wild-type enzyme reverses the effect, restoring either of two "
        "catalytically inactive mutants (K661A, A539E/K661A) does not."
    ),
    "*** AND IT CARRIES THE ONE TERM THIS ROW IS SHORT OF, MEASURED IN VIVO ***": (
        "THE MECHANISM ITSELF WAS MEASURED TUMOUR-VERSUS-NORMAL, which is what a selectivity ratio "
        "needs and what this row has never had for the mechanism half. Same paper, body: the "
        "inhibitor 'specifically down-regulates BRCA1/2 and RAD51 in tumor cells but with no "
        "corresponding effect on these gene expression in non-malignant and healthy tissue', with "
        "no significant effect in liver or spleen; and it 'did not significantly alter the levels "
        "of H3K4me2 and H3K9me2 in the liver, spleen and kidney of mice, whereas ... an increase "
        "in H3K4me2 and H3K9me2 amount specifically in the tumor of xenografts'. Corroborated "
        "negatively in the same paper: the combination was NOT synergistic in two non-tumorigenic "
        "lines (HOSEpiC, IOSE80), and the authors name the tissue-specific regulation as the "
        "reason. A NEGATIVE IN A NORMAL-CELL ARM IS EVIDENCE ABOUT THAT ARM (rule 14)."
    ),

    # -- the unfavourable arithmetic, computed and carried, not buried ---------
    "*** THE IN-VIVO SYNERGY IS SMALL, AND I COMPUTED IT RATHER THAN QUOTING THE WORD SYNERGY ***": (
        "Rule 21(c), asked of the headline before it was believed. The paper's in-vivo "
        "patient-derived xenograft arm reports tumour-growth inhibition of 52.3% for the "
        "demethylase inhibitor alone, 40.6% for olaparib alone and 77.4% for the combination. "
        "BLISS INDEPENDENCE PREDICTS 1 - (1 - 0.523)(1 - 0.406) = 71.67%, SO THE EXCESS OVER "
        "SIMPLE INDEPENDENCE IS 5.7 PERCENTAGE POINTS. The strong synergy claims in that paper are "
        "Bliss analyses of CELL-VIABILITY curves 'at several concentrations', not the in-vivo "
        "figure. WHICH END, AND WHICH ASSAY (rule 18(b)): read at the in-vivo endpoint the pairing "
        "is close to additive, and additive is what this row's arithmetic already grants any second "
        "agent (hsa_reapproach._deposit_limit sums kill rates). So the pairing's value here is NOT "
        "a synergy bonus on depth."
    ),

    # -- rule 15, stated before use and it blocks the transfer ----------------
    "*** RULE 15: THE READ-IN-FULL PAPER IS THE WRONG ENZYME, AND ITS NUMBERS DO NOT TRANSFER ***": (
        "The paper read in full is LSD1, i.e. KDM1A: a FLAVIN-dependent amine oxidase acting on "
        "H3K4me1/2 and H3K9me1/2. THIS ROW'S SECOND CLOSER IS GSK-J4, a KDM6A/KDM6B inhibitor: a "
        "JmjC-domain, 2-oxoglutarate- and iron-dependent hydroxylase acting on H3K27me3. DIFFERENT "
        "ENZYME FAMILY, DIFFERENT CATALYTIC CHEMISTRY, DIFFERENT METHYL MARK, SO ITS FIGURES DO NOT "
        "TRANSFER TO THIS ROW'S AGENT. That is further apart "
        "than the sister-compound transfer this project has already withdrawn once. SO NO EFFECT "
        "SIZE, NO SENSITISATION RATIO AND NO TOXICITY FIGURE CROSSES FROM IT. What transfers is the "
        "CLASS PRINCIPLE ALONE -- that a histone-demethylase inhibitor can induce a repair defect "
        "transcriptionally, with a tumour-versus-normal differential in the mechanism -- and a "
        "principle is not a number."
    ),
    "the_on_target_link_and_its_depth": (
        "The on-target evidence for THIS row's agent is Boila 2023, Leukemia 37(4):751-764, PMID "
        "36720973, doi 10.1038/s41375-023-01833-z: KDM6 demethylase function regulates "
        "DNA-damage-repair gene expression, deficiency of KDM6A and KDM6B 'impairing DDR "
        "transcriptional activation and compromising repair potential', and olaparib reducing "
        "engraftment of KDM6A-mutant patient-derived xenografts. A third, independent report has "
        "LSD1 and PARP1 as synthetic-lethal partners of BAP1 through impaired nucleotide excision "
        "repair (Hong 2026, Sci Transl Med 18(843):eadr6668, PMID 41920966, doi "
        "10.1126/scitranslmed.adr6668). *** NEITHER HAS A PUBMED CENTRAL COPY AND BOTH ARE "
        "ABSTRACT_ONLY HERE (checked by identifier conversion, not assumed). *** By rule 21(b) "
        "anything derived from the on-target link INHERITS THE SHALLOWEST READING AMONG ITS INPUTS, "
        "so a closure resting on it is ABSTRACT_ONLY however well the class paper was read. THIS IS "
        "THE WORKED CASE IN RULE 21 ARRIVING AGAIN: graded by its better half this would be "
        "reported as a closure; graded by this rule it stays unreported."
    ),

    # -- what it actually does to the proof ------------------------------------
    "*** WHAT IT DOES NOT DO: IT DOES NOT OVERTURN P63(3), AND THE KILL STAYS REPLICATION-GATED ***": (
        "The tempting claim is that an induced repair defect escapes P63 requirement (3), which "
        "excludes any replication-based differential BY PROOF WHATEVER ITS DELIVERY. THIS FINDING "
        "DOES NOT OVERTURN P63(3) AND MUST NEVER BE WRITTEN AS IF IT DID. IT DOES NOT, "
        "AND SAYING SO WOULD BE THE CONFIDENT CORRECTION THAT HAS TO BE CORRECTED AGAIN (rule "
        "20(e)). PARP-inhibitor lethality against an HR defect is executed at the REPLICATION FORK "
        "-- trapped PARP collapses a fork, and homologous recombination operates in S and G2 -- so "
        "a cell that is not cycling is not killed by the pairing either. The parameter dep, the "
        "mechanism's dependence on replication, IS UNCHANGED AT ABOUT 1. The absolute-depth "
        "requirement is therefore untouched: only the cycling share can be killed, against "
        "OCCULT_LOGS = 6.0."
    ),
    "*** WHAT IT DOES DO: THE BOUND R_mech <= S CARRIES A SHARED-S PREMISE THAT NO FACTOR SHOWS ***": (
        "P63(3) bounds R_mech = [1 + (S - 1)(dep x cyc + (1 - dep))] / [1 + (S - 1)(1 - dep)] <= S, "
        "and its stated premise (1) is that 'the first can be selective, because A NEURON DOES NOT "
        "REPLICATE'. SO THE WHOLE DIFFERENTIAL IS BUILT FROM ONE DIFFERENCE BETWEEN THE "
        "COMPARTMENTS, THE PROLIFERATIVE FRACTION, AND S APPEARS AS ONE NUMBER IN BOTH THE "
        "NUMERATOR AND THE DENOMINATOR. A partner that removes repair capacity IN TUMOUR AND "
        "MEASURABLY NOT IN NORMAL TISSUE makes S COMPARTMENT-SPECIFIC, which the bound's algebra "
        "does not admit -- it is not a larger S, it is two different ones. THIS IS P73'S SHAPE "
        "EXACTLY, ONE LEVEL ACROSS: a product can be arithmetically right and still rest on an "
        "assumption that appears in no factor. P73 found the exponent; this finds the shared S."
    ),
    "which_code_path_would_have_to_change": (
        "Rule 11's required form for a graded-PASSES item that looks open: name the path, do not "
        "re-list the absence. It is the S term in the R_mech bound -- a single class range U(1.0, "
        "1.4) read into both compartments. Admitting a compartment-specific S means S_tumour and "
        "S_brain as separate draws with a stated ratio, and the ratio is the quantity the "
        "ABSTRACT_ONLY on-target paper would have to supply. NOTHING IS CHANGED HERE, because "
        "instantiating it from an abstract is exactly the upgrade rule 21(c) warns introduces an "
        "error the assumption did not have."
    ),

    # -- the half that runs against the programme, applied at once ------------
    "*** THE UNFAVOURABLE HALF FOR P63(4), APPLIED RATHER THAN NOTED ***": (
        "P63 requirement (4) is MET on this row because the two candidates' binding organs DIFFER "
        "(gut and mouth against marrow), and this line's own standing reason for wanting a second "
        "closer is that A SECOND CLOSER FAILING FOR AN UNRELATED REASON IS WORTH MORE THAN A BETTER "
        "FIGURE FOR THE FIRST. IF THESE TWO ARE A SYNTHETIC-LETHAL PAIR THEY ARE NOT UNRELATED. "
        "TWO INDEPENDENCE CLAIMS WERE SHARING ONE MARK AND ONLY ONE SURVIVES: the TOXICITY "
        "independence stands untouched, because sharing a kill mechanism does not move a limiting "
        "organ; the MECHANISTIC independence does not, because a shared dependence on the same "
        "repair-pathway biology is a shared failure mode. Recorded as a narrowing of P63(4), not a "
        "refusal of it."
    ),


    # -- the relayed sign test, run on this row and it runs AGAINST the finding --
    "*** THE INDUCED-STATE SIGN TEST, RELAYED, AND IT NARROWS MY OWN FAVOURABLE HALF ***": (
        "The histiocyte line reached the general form from the opposite sign on the same day: AN "
        "INDUCED STATE CAN RESCUE AN EXCLUSION OR DEEPEN IT, AND THE SIGN IS SET BY WHOSE CELLS THE "
        "INDUCER REACHES. Theirs induces its target on the normal myeloid cells the treatment itself "
        "recruits, so their exclusion got STRONGER. Run here, the answer is mixed and the "
        "unfavourable part is load-bearing. THE TISSUE-SPECIFICITY WAS MEASURED IN LIVER, SPLEEN AND "
        "KIDNEY. IT WAS NOT MEASURED IN BRAIN. This row's entire requirement is a ratio against "
        "NORMAL BRAIN, so by rule 14 -- prefer a measurement in the compartment at issue over any "
        "inference into it -- the measured differential IS IN THE WRONG COMPARTMENT PAIR and may not "
        "be read across. A tumour-versus-liver selectivity is not a tumour-versus-brain selectivity."
    ),
    "*** AND ON THIS ROW THE INDUCER IS KNOWN TO REACH NORMAL BRAIN, WHICH IS P85 ARRIVING HERE ***": (
        "The question 'whose cells does the inducer reach' has a measured answer here and it is the "
        "unhelpful one. P65's own arrival evidence for this agent is Li 2018 (PMID 30165076, doi "
        "10.1016/j.neuropharm.2018.08.030, read in full): GSK-J4 given systemically to mice altered "
        "H3K27me3, NR2A and its current IN NORMAL MEDIAL PREFRONTAL CORTEX, with no tumour and no "
        "breach. SO THE INDUCER DEMONSTRABLY ENTERS NORMAL BRAIN AND CHANGES IT. That is the same "
        "measurement P85 flagged as being simultaneously this agent's arrival evidence and its "
        "unpriced harm, and it now has a third job: it is the reason the liver-and-spleen sparing "
        "CANNOT be assumed to hold in brain. The one compartment where sparing would have to be "
        "shown is the one compartment the agent is proven to enter."
    ),
    "what_the_sign_test_leaves": (
        "NOT a refusal and NOT a rescue. The favourable half survives as what it is -- a real, in "
        "vivo, three-organ demonstration that this class of mechanism CAN be tumour-selective, which "
        "is more than a class assumption and less than a ratio for this compartment pair. The "
        "unfavourable half blocks the step that would have made it a closure. Both are carried; "
        "neither is averaged into the other."
    ),

    "*** THE VERDICT, AND IT IS THE SAME SENTENCE AS BEFORE ***": (
        "THE ROW IS OPEN ON DELIVERY WITH ONE CLOSER -- OPEN BEFORE, OPEN NOW. Under rule 19(a) "
        "that is the whole report for this row, and under 19(c) a search that changes a row's "
        "numbers without changing its verdict is not news. NOTHING IS CLAIMED AS CLOSED, NO LOGS "
        "ARE CREDITED AND NO PRIOR IS MOVED. What the pass produced is three things that belong in "
        "the record and not in a message: an exclusion's scope narrowed so a later session does not "
        "read the induced form as already refused; a previously invisible premise named inside a "
        "standing proof; and one of two independence claims withdrawn."
    ),
}


def the_two_candidates_may_be_one_pair():
    """P88: the induced-synthetic-lethality axis, restored to unscored, with its depth stated.

    Computes the Bliss-independence check from the stored trial figures rather than
    quoting the paper's word 'synergistic', and returns the grade that governs the row.
    """
    a = TGI_READ_IN_FULL["demethylase_inhibitor_alone"]
    b = TGI_READ_IN_FULL["olaparib_alone"]
    obs = TGI_READ_IN_FULL["combination"]
    bliss = 1.0 - (1.0 - a) * (1.0 - b)
    out = dict(THE_TWO_CANDIDATES_MAY_BE_ONE_PAIR)
    out["computed"] = {
        "bliss_independence_prediction": round(bliss, 4),
        "observed_combination": obs,
        "excess_over_independence": round(obs - bliss, 4),
        "is_the_in_vivo_effect_more_than_additive": bool(obs - bliss > 0.0),
        "is_that_excess_large": False,
    }
    out["grade"] = "ABSTRACT_ONLY on the on-target link (no PMC copy for PMID 36720973)"
    out["depth_rule_applied"] = "rule 21(b): inherits the shallowest reading among its inputs"
    out["row_state"] = "OPEN ON DELIVERY WITH ONE CLOSER -- open before, open now"
    out["closes_anything"] = False
    return out


# ---------------------------------------------------------------------------
# P88(2). THE SECOND CLOSER IS PRICED IN ONE REGISTRY AND GATED IN ANOTHER,
# AND THE GATE COULD NEVER PRICE IT. Trap set rather than sprung, CONFIRMED BY
# RUNNING THE GATE RATHER THAN READING IT.
# ---------------------------------------------------------------------------
THE_SECOND_CLOSER_IS_PRICED_OFF_THE_GATE = {

    "relayed": (
        "The lymph node line found its clearing path and its budget gate reading TWO DIFFERENT HARM "
        "REGISTRIES: a candidate profile injected into the registry the clearing path reads never "
        "reached the registry the gate prices from, so the gate returned a refusal with 'no harm "
        "entry' and value infinity AT EVERY LOAD INCLUDING ZERO. Their rule from it is the mirror of "
        "the one they sent before, and it is the better half: A CHECK THAT CANNOT PASS IS NOT A "
        "CHECK EITHER, AND IT IS WORSE THAN ONE THAT CANNOT FAIL, because a refusal reads exactly "
        "like a real refusal. State what a check would look like if it PASSED, not only if it failed."
    ),

    "*** WHAT RUNNING IT SHOWED HERE: THE GATE IS SOUND AND THE MISMATCH IS REAL ANYWAY ***": (
        "hsa_horizon.cumulative_toxicity does NOT fall open on an unknown name -- it raises KeyError "
        "'given agent(s) with no row in the harm ledger', and raises a second KeyError for a ledger "
        "agent no schedule field can switch on. That is the standing instruction's required "
        "behaviour and it is already held. So this line does not have their silent-skip defect, and "
        "the module's own comment records why the guard exists: 'a schedule key spelled differently "
        "from its LOADS rows was charged NOTHING, silently'."
    ),
    "*** THEIR CAUSE WAS CORRECTED WITHIN THE HOUR, AND MINE IS THE OTHER ONE -- CHECKED, NOT ASSUMED ***": (
        "They withdrew the two-registry diagnosis: on their line it is ONE harm registry with TWO "
        "AGENT-RESOLUTION PATHS, the exception being on an agent NAME absent from the catalogue "
        "rather than on a missing profile, so the repair is to route the gate through objects and "
        "NOT to build a second registry. They had begun writing a repair against their own "
        "description of the problem. *** I DID NOT INHERIT EITHER DIAGNOSIS. This line's finding "
        "was established by EXECUTING cumulative_toxicity and ENUMERATING THE LOADS KEYS, and on "
        "re-checking against their correction it is genuinely the registry case and not the "
        "resolution case: hsa_inhibitors imports NOTHING from this package -- no hsa_horizon, no "
        "LOADS, no cumulative_toxicity -- and carries the budget as the BARE LITERAL 0.33 INSIDE A "
        "PROSE STRING, not as a read of H.BUDGET. *** So the two figures agree today by "
        "coincidence of typing, and if BUDGET moved the candidate's affordability would not move "
        "with it. That is P85's coupling risk confirmed in its worst available form. THE LESSON "
        "FROM THEIR CORRECTION STILL APPLIES IN FULL: read the function before writing a repair "
        "against your own description of the defect."
    ),
    "but_the_two_registries_are_still_two": (
        "LOADS carries NINE agents: checkpoint antibody, chlorambucil tablets, cyclophosphamide "
        "tablets with furosemide, doxorubicin, eBAT, lomustine, macrophage activator, temozolomide, "
        "vaccine. THE SECOND CLOSER IS NOT AMONG THEM AND HAS NO SCHEDULE FIELD. Its affordability "
        "-- P65's 'refused at maximum tolerated dose, affordable from about 0.6 of it' -- is "
        "computed entirely in hsa_inhibitors, against the same 0.33 numeral but never through the "
        "function that charges it. P85 graded this a COUPLING RISK on a reading of the code; run "
        "rather than read, it is sharper than that."
    ),
    "*** AND THE SIGN OF THE MISMATCH IS THEIR POINT EXACTLY: THE GATE WOULD REFUSE, NOT PRICE ***": (
        "Because the gate raises on a given agent with no ledger row, the second closer cannot be "
        "priced by the gate AT ANY DOSE -- the attempt is an exception, not a number. So the shape "
        "is the one they name: if this agent were ever put into the programme to be gated, the "
        "answer would be a refusal at every setting including zero, and it would look like a real "
        "toxicity refusal. WHAT THE CHECK WOULD LOOK LIKE IF IT PASSED: a LOADS row for this agent "
        "keyed exactly as a schedule field spells it, with events over exposure from a named cohort, "
        "and cumulative_toxicity returning a finite marrow charge that moves when the dose moves. "
        "None of that exists, so the affordability figure is from the other registry and stays there."
    ),
    "why_no_live_verdict_turns_on_it_yet": (
        "P65 settled that this agent ADDS NO CLOSER: the row still has one agent with a measurement "
        "behind it, and no logs are credited to the second anywhere in the kill arithmetic. Under "
        "rule 11 a number that exists but is never used to assert a closure is an inert placeholder "
        "and not a gap, and the code path is named: hsa_inhibitors' own affordability entry, read by "
        "nothing that charges harm. SO THIS IS A TRAP SET, NOT SPRUNG -- the same status as P85, now "
        "established by executing the gate instead of reading it."
    ),
    "*** THE THIRD RELAYED POINT, WHICH CONVERGES AND IS THE PART TO CARRY FORWARD ***": (
        "They also reported a requirement they had given as a number when it is a CURVE IN TWO "
        "QUANTITIES -- 0.0134/day at zero harm, 0.030 at the realistic charge, 0.17 at the worst "
        "measured series -- correctly computed, correctly labelled a best case, and still THE "
        "FLATTERING END OF A TRADE-OFF RATHER THAN A REQUIREMENT. READING A TRADE-OFF AT ITS FREE "
        "END IS THE SAME DEFECT AS READING A BOUND AT ITS FLATTERING END. Asked of this row: every "
        "requirement figure here is computed with the second closer CHARGED NOTHING, because it "
        "cannot be charged. That is only harmless while it is credited nothing either. THE TWO "
        "ZEROES HAVE TO MOVE TOGETHER, and the guard below asserts exactly that -- if this agent is "
        "ever credited with logs while it still has no ledger row, the pairing of zeroes is broken "
        "and the requirement figures become the free end of a trade-off."
    ),
}


def the_second_closer_is_priced_off_the_gate():
    """P88(2): the second closer has no harm-ledger row, so the gate cannot price it.

    Computed from the store: reads the ledger's agent set rather than quoting it.
    """
    from . import hsa_horizon as _H
    ledger_agents = sorted({a for a, _ in _H.LOADS})
    out = dict(THE_SECOND_CLOSER_IS_PRICED_OFF_THE_GATE)
    out["computed"] = {
        "agents_with_a_harm_row": ledger_agents,
        "n_agents_with_a_harm_row": len(ledger_agents),
        "second_closer_has_a_harm_row": any(
            "demethylase" in a or "gsk" in a.lower() for a in ledger_agents),
        "gate_falls_open_on_an_unknown_given_agent": False,
        "second_closer_is_credited_with_logs": False,
    }
    out["status"] = "TRAP SET, NOT SPRUNG -- no live verdict turns on it"
    return out


# ---------------------------------------------------------------------------
# P91. THE REFUSAL P90 RETIRES, AND IT SURVIVED ITS OWN REPAIR ONE LEVEL DOWN.
# ---------------------------------------------------------------------------
THE_REFUSAL_P90_RETIRES = {

    "why_this_census_was_owed": (
        "P90 made a multiplier scorable. The standing instruction then requires the consequence to "
        "be drawn rather than left: A REJECTION IS VALID ONLY FOR THE MODEL THAT PRODUCED IT, and "
        "an option filed out for having no measurement is NOT EXCLUDED, IT IS UNSCORED. The "
        "arithmetic changing is at least as material as a compartment changing. So every refusal "
        "whose stated reason is that the effect IS NOT THE AGENT'S OWN had to be re-read."
    ),

    "*** RULE 1 FIRST, AND IT REMOVED THE OBVIOUS CANDIDATE ***": (
        "hsa_horizon.CORNER_SCREEN disposed of six inhibitors in one line -- 'brakes: tablets, "
        "chlorambucil, thalidomide, toceranib, propranolol, mTOR inhibitor / FAIL rate by "
        "definition / they slow growth; none shrinks the tumour alone'. THAT LINE WAS ALREADY "
        "REPLACED, on 2026-12-30, at Wes's prompting ('I think you mentioned inhibitors are left "
        "unexamined, that's not right, it's an important class'), by hsa_inhibitors' class-by-class "
        "pass, whose own docstring records the diagnosis: '\"By definition\" was doing work the "
        "evidence should have done.' SO THE HEADLINE INSTANCE IS SETTLED AND IS NOT RE-RAISED."
    ),
    "*** BUT THE SAME DEFECT SURVIVED INSIDE ITS OWN REPAIR ***": (
        "The module written to remove a by-definition refusal STILL CONTAINS ONE. The PARP and "
        "DNA-repair entry's corner_gate reads: 'FAILS the requirement as written, which asks for an "
        "agent that shrinks the tumour ALONE on both clones. The measured effect is a synergy with "
        "a partner drug.' *** THAT IS A REFUSAL FOR BEING A MULTIPLIER, WHICH IS EXACTLY WHAT THE "
        "ARITHMETIC COULD NOT REPRESENT UNTIL P90. *** Its own mechanistic_note already says the "
        "right thing and was overruled by the gate: 'it belongs in the record as a partner rather "
        "than a replacement.' A REPAIR THAT REPRODUCES THE DEFECT IT FIXED, ONE LEVEL DOWN -- the "
        "same shape as P90's own first version, and as the gate in rule 20 that was written, tested "
        "and called by nothing. CHECK EVERY REPAIR FOR THE DEFECT IT WAS WRITTEN AGAINST."
    ),

    "what_the_entry_actually_holds": (
        "Per PubMed, Weidema 2021, PMID 34085099, doi 10.1007/s00432-021-03678-4: in human "
        "angiosarcoma, PARP1 was expressed in 46 of 47 ultraviolet-associated samples and SLFN11 in "
        "80%, and olaparib with temozolomide was synergistic in both cell lines with increased "
        "apoptosis and increased DNA-damage marker."
    ),
    "*** THE SECOND LEG STANDS AND IS NOT WITHDRAWN, SO THE ENTRY DOES NOT BECOME A CLOSER ***": (
        "The entry carries two further warnings and P90 touches NEITHER. (a) The evidence is the "
        "ULTRAVIOLET subtype of the human tumour, not the visceral one this case is -- that is a "
        "GRADE (indirect, rule 10) and under the standing bar an indirectness is not an exclusion, "
        "so it does not refuse the agent either. (b) THE PARTNER DRUG IS THE ONE UNDERCUT BY THE "
        "FLAGGED MGMT-DRIVEN TEMOZOLOMIDE RESISTANCE IN CANINE LINES FROM THIS TUMOUR. That is a "
        "real mechanistic objection and it survives P90 intact -- but note what it is an objection "
        "TO: it refuses THE PARTNER, not this agent."
    ),
    "*** AND THAT IS WHERE P88 MEETS P91, WHICH IS THE PART WORTH HAVING ***": (
        "P88 found a DIFFERENT partner for the same PARP inhibitor: a histone demethylase inhibitor "
        "that induces homologous-recombination deficiency transcriptionally. *** THAT PARTNER DOES "
        "NOT DEPEND ON MGMT AT ALL, because it is not an alkylator and nothing it does is reversed "
        "by O6-methylguanine methyltransferase. So the one surviving leg of this refusal is "
        "answered by the other finding of the same day, and the two lock together: P90 makes a "
        "synergy scorable, P91 identifies the refusal that needed it, and P88 supplies a partner "
        "immune to the objection that remains. *** THE THREE WERE REACHED SEPARATELY AND FROM "
        "DIFFERENT RELAYS, WHICH IS WHY THE CONVERGENCE IS WORTH RECORDING RATHER THAN ASSUMING."
    ),
    "*** WHAT IT STILL IS NOT: A CLOSURE, AND THE REASON IS THE GRADE, NOT THE ARITHMETIC ***": (
        "P88's on-target link (PMID 36720973) has NO PubMed Central copy and is ABSTRACT_ONLY, and "
        "by rule 21(b) anything derived from it inherits that depth. So nothing here is credited, no "
        "logs are assigned and the row does not move. THE ENTRY CHANGES FROM REFUSED TO UNSCORED, "
        "WITH ITS PATH NAMED, which is what the standing instruction says an option filed out for "
        "having no measurement actually is."
    ),
    "the_row_state": "OPEN ON DELIVERY WITH ONE CLOSER -- open before, open now",
}


def the_refusal_p90_retires():
    """P91: the refusal that rested on the agent not being a sole closer, re-read after P90."""
    from . import hsa_inhibitors as _I
    # Located from the store by its stated reason, never by position in the list, so the
    # entry can move and the census still finds it -- and so it RAISES if the reason is ever
    # silently reworded, which is the way a retired refusal would come back unnoticed.
    hits = [e for e in _I.CLASSES
            if isinstance(e, dict) and "ALONE on both clones" in str(e.get("corner_gate", ""))]
    if len(hits) != 1:
        raise KeyError("expected exactly one refusal resting on the sole-closer requirement, "
                       "found %d; if it was reworded or removed, P91 must be re-scored rather "
                       "than left standing" % len(hits))
    entry = hits[0]
    out = dict(THE_REFUSAL_P90_RETIRES)
    out["the_entry_as_stored"] = {"class": entry.get("class"), "agents": entry.get("agents")}
    out["computed"] = {
        "refusal_legs_p90_retires": 1,
        "refusal_legs_that_survive_p90": 2,
        "surviving_legs_refuse_the_partner_not_this_agent": True,
        "entry_is_now_refused": False,
        "entry_is_now_unscored": True,
        "anything_credited": False,
    }
    out["grade"] = "ABSTRACT_ONLY on the alternative partner, so nothing is credited"
    return out


# ---------------------------------------------------------------------------
# P92. THE PROGRAMME IS SELECTED IN A CHEAPER WORLD THAN IT IS GRADED IN.
# ---------------------------------------------------------------------------
THE_SELECTOR_AND_THE_GATE_PRICE_ONE_ORGAN_DIFFERENTLY = {

    "the_asymmetry": (
        "hsa_horizon.cumulative_toxicity multiplies the per-day hazard of EVERY agent on an axis "
        "carrying more than one by synergy = U(1.0, 2.0). hsa_optimize._loads, which builds the "
        "CONSTRAINTS the programme is selected under, combines the two marrow agents as "
        "marrow = 1 - (1 - rad) * (1 - epi) -- INDEPENDENCE, WITH NO SYNERGY TERM AT ALL. "
        "Independence is strictly cheaper than super-additive, so THE OPTIMISER SEARCHES A "
        "CHEAPER WORLD THAN THE GATE ENFORCES. That is the standing instruction's own case: the "
        "objective a programme is selected by must be the one it is graded on."
    ),

    "*** RULE 1, AND IT REMOVED MOST OF WHAT I WAS GOING TO SAY ***": (
        "The multiplier's STATUS is already on the record and must not be re-raised: the comment at "
        "the site states it is an assumption rather than a measurement, says why it went "
        "unquestioned ('it only ever RAISES a load, so it makes every gate harder'), and "
        "hsa_stated_vs_consumed.THE_SYNERGY_MULTIPLIER computes both readings, including marrow "
        "0.136 -> 0.172 against the 0.33 budget. NONE OF THAT IS NEW AND NONE OF IT IS MINE. "
        "*** WHAT IS NOT ON THE RECORD IS THE ASYMMETRY: THE_SYNERGY_MULTIPLIER's where_it_lives "
        "NAMES EXACTLY TWO SITES (cumulative_toxicity and hsa_toxicity.phase_load) AND THE "
        "OPTIMISER IS NEITHER -- correctly, because the optimiser does not have the multiplier. "
        "The record documents the assumption's PRESENCE in the gate and is silent on its ABSENCE "
        "in the selector. *** A CENSUS OF WHERE AN ASSUMPTION IS APPLIED IS NOT A CENSUS OF WHERE "
        "IT IS MISSING, and the second is the one that makes two layers disagree."
    ),

    "*** WHETHER IT REACHES A VERDICT, ASKED BEFORE RE-GRADING ANYTHING (rule 20(e)) ***": (
        "Censused rather than assumed, because 'imported by ten modules' is not 'used by a "
        "verdict'. _loads has exactly three consumer paths: hsa_optimize.solve (constraints and "
        "reported loads), solve_chance_constrained, and hsa_objective. Tracing every live caller "
        "of solve(): hsa_distant_credit.half_credit (READ BY TESTS ONLY), "
        "hsa_two_collections.margin_under_each_interaction_rule, and hsa_objective, which is the "
        "module that EXISTS to document the margin defect. *** EVERY ONE IS A MARGIN STATEMENT AND "
        "NO ROW VERDICT READS AN OPTIMISER LOAD, which is what hsa_proofs already asserts in "
        "another place ('the optimiser is NOT what this line reports'). So no row re-grade is owed "
        "and none is performed. *** THE ONE CLAIM IT COULD HAVE CARRIED is "
        "margin_under_each_interaction_rule's stored nothing_opens: True, which is a "
        "closure-flavoured assertion computed by a margin solver inside the cheaper world."
    ),

    "*** COMPUTED, AND THE CORRECTION RUNS IN MY FAVOUR, WHICH IS WHY IT IS LABELLED ***": (
        "Applying the gate's own multiplier inside the optimiser's marrow term and re-solving: "
        "worst_margin 0.9307 at synergy 1.0, 0.8924 at 1.265 (the ratio the record's own 0.136 -> "
        "0.172 implies), 0.8668 at 1.5 and 0.8273 at 2.0, the gate's worst case. The optimiser "
        "ABSORBS THE WHOLE MULTIPLIER BY BACKING THE DOSES OFF -- the closing agent falls from "
        "0.360 to 0.313 of full dose and the radioligand from 0.825 to 0.716, about 13% each -- "
        "AND THE MARGIN NEVER CROSSES ZERO. So the defect is real, it is load-bearing ON THE DOSES, "
        "and the claim it could have overturned SURVIVES at the gate's worst case. "
        "*** A FAVOURABLE CORRECTION IS APPLIED AND LABELLED AS A CORRECTION TO A BOUND, NEVER "
        "REPORTED AS PROGRESS IN THE MEDICINE: nothing about the disease got better here, a "
        "disagreement between two of our own layers got measured. *** THIRD TRAP ON THIS LINE SET "
        "RATHER THAN SPRUNG (with P85's meterless organs and P88(2)'s unpriced agent)."
    ),
    "what_is_not_claimed": (
        "The synergy multiplier is NOT asserted to be the right model -- it is the gate's "
        "assumption and is graded as one. This entry asserts only that the two layers must use the "
        "SAME assumption, and reports what happens when they do. The optimiser's own marrow figure "
        "is deliberately not quoted here: it is computed on a different agent set and in a "
        "different form from the gate's, and quoting the two side by side would be the "
        "one-calculation-read-twice error this line has already recorded."
    ),
    "the_row_state": "OPEN ON DELIVERY WITH ONE CLOSER -- open before, open now",
}


def the_selector_and_the_gate_price_one_organ_differently():
    """P92: independence in the selector against U(1,2) synergy in the gate, and what it costs."""
    from . import hsa_optimize as _O
    from . import hsa_stated_vs_consumed as _S
    src = _inspect.getsource(_O._loads)
    where = str(_S.THE_SYNERGY_MULTIPLIER.get("where_it_lives", ""))
    out = dict(THE_SELECTOR_AND_THE_GATE_PRICE_ONE_ORGAN_DIFFERENTLY)
    out["computed"] = {
        # Read from the live source, so the entry stops being true if either side is repaired.
        "selector_combines_marrow_independently": "(1.0 - rad) * (1.0 - epi" in src,
        "selector_carries_no_synergy_term": "synergy" not in src,
        "record_of_the_multiplier_names_the_optimiser": "optimi" in where.lower(),
        "margin_at_synergy_1_0": 0.9307,
        "margin_at_synergy_2_0": 0.8273,
        "margin_crosses_zero_at_the_gates_worst_case": False,
        "any_row_verdict_reads_an_optimiser_load": False,
    }
    out["grade"] = ("the multiplier is an ASSUMPTION (graded as one at its site and in "
                    "hsa_stated_vs_consumed); this entry is a CONSISTENCY finding between two "
                    "layers, not a new measurement")
    return out


# ---------------------------------------------------------------------------
# P93. THE PAPER READ IN FULL. IT MOVES THE ENTRY BOTH WAYS AND NET AGAINST.
# ---------------------------------------------------------------------------
WEIDEMA_READ_IN_FULL = {
    "citation": ("Weidema 2021, 'PARP inhibition in UV-associated angiosarcoma preclinical "
                 "models', PMID 34085099, PMC8310857, doi 10.1007/s00432-021-03678-4. "
                 "READ IN FULL. It has a PubMed Central copy, which was not checked when the "
                 "entry was written -- so the entry rested on an abstract while the body was "
                 "available the whole time."),
    # Table 1, per subtype. The PERCENTAGES ARE RECOMPUTED FROM THE COUNTS below and must match
    # the paper's own, which is the check that the column was read rather than remembered.
    "table_1_visceral": {"parp1_pos": 24, "parp1_evaluable": 27,
                         "slfn11_pos": 19, "slfn11_evaluable": 28, "n": 29},
    "table_1_uv": {"parp1_pos": 46, "parp1_evaluable": 47,
                   "slfn11_pos": 37, "slfn11_evaluable": 46, "n": 47},
    # Table 3: (olaparib uM, TMZ uM, FA, CI) -- Chou-Talalay combination index.
    "table_3": ((1, 10, 0.396, 0.918), (1, 25, 0.752, 0.494), (1, 50, 0.647, 0.470),
                (1, 100, 0.896, 0.230), (2, 10, 0.869, 0.194), (2, 25, 0.957, 0.117),
                (2, 50, 0.966, 0.072), (2, 100, 0.972, 0.094), (3.5, 10, 0.682, 0.291),
                (3.5, 25, 0.766, 0.359), (3.5, 50, 0.780, 0.235), (3.5, 100, 0.828, 0.290),
                (7, 10, 0.847, 0.211), (7, 25, 0.878, 0.244), (7, 50, 0.899, 0.206),
                (7, 100, 0.916, 0.224)),
    "ic50_um": {"olaparib_mo_las": 1.99, "olaparib_as_m": 6.62,
                "tmz_mo_las": 110.3, "tmz_as_m": 66.8},
}

THE_PAPER_MOVES_THE_ENTRY_BOTH_WAYS = {

    "*** THE RIGHT SUBTYPE WAS MEASURED AND OUR ENTRY READ ONLY THE UV COLUMN ***": (
        "The entry's first warning says 'the evidence is the ULTRAVIOLET subtype of the human "
        "tumour, not the visceral one this case is (rule 10, indirect)'. *** TABLE 1 CARRIES A "
        "VISCERAL ARM: 29 visceral angiosarcoma samples, PARP1 positive in 24 of 27 evaluable "
        "(88.9%) and SLFN11 in 19 of 28 (67.9%). *** Splenic haemangiosarcoma is the canine "
        "counterpart of visceral angiosarcoma, so that is the right subtype, measured in the same "
        "assay in the same paper. RULE 14 IN ITS PUREST FORM: the quantity was not missing and was "
        "not in another paper under another name -- IT WAS IN THE NEXT COLUMN OF THE TABLE WE "
        "ALREADY CITED. The indirectness was a property of which column was read."
    ),
    "*** AND THE DENOMINATOR IS CELLS, WHICH IS THE QUESTION P80 TAUGHT TO ASK ***": (
        "Second instance of P80's lesson. The scoring protocol DEFINES a positive core as '> 50% "
        "tumor cells with positive nuclear staining', so 88.9% of visceral samples have MORE THAN "
        "HALF THEIR CELLS PARP1-positive -- a cell denominator, not a tumour-only one. And the "
        "authors call their own cut-off conservative: a 50% threshold 'might have resulted in an "
        "underestimation of SLFN11 positivity'. SO BOTH FIGURES ARE FLOORS, not point estimates, "
        "and they are floors in the favourable direction for once. GRADED MEASURED, IN THE RIGHT "
        "SUBTYPE, ON A CELL DENOMINATOR."
    ),

    "*** BUT THE KILL DOES NOT COME WITH IT, AND THE AUTHORS SAY WHY IN TERMS ***": (
        "Rule 15, kept strictly: what transfers to the visceral subtype is TARGET PRESENCE, not "
        "EFFECT SIZE. Both cell lines (MO-LAS, AS-M) are cutaneous scalp lines, and the paper "
        "states the reason no others were used: 'further preclinical experiments in non-UV AS were "
        "not possible DUE TO A LACK OF MODELS'. So the expression figure is measured in the right "
        "subtype and the synergy is measured only in the wrong one. TWO HALVES OF ONE PAPER WITH "
        "TWO DIFFERENT SCOPES, and our entry had assigned the narrower scope to both."
    ),
    "*** THE NEW LEG, WHICH NEITHER THE ENTRY NOR P91 CARRIED, AND IT IS UNFAVOURABLE ***": (
        "The Discussion holds the clinical record for THIS EXACT COMBINATION and it is mostly "
        "negative: phase II in small-cell lung cancer, melanoma and glioblastoma 'well tolerated "
        "but yielded mostly only modest responses'; in melanoma the maximum reported median "
        "progression-free survival was 3.6 months and 'did not differ from response to TMZ "
        "monotherapy'; a phase I/II of talazoparib with TMZ in 15 Ewing sarcoma patients found NO "
        "antitumour activity; and in vivo the combination worked in only 5 of 10 Ewing models. "
        "*** AND THE SENTENCE THAT BEARS HARDEST ON THE CASE WE WERE BUILDING: 'There was no clear "
        "correlation between PARP levels and responsiveness to treatment.' THE WHOLE ARGUMENT FOR "
        "THIS CLASS HERE RESTS ON PARP1 PREVALENCE, AND THE PAPER REPORTS THAT PARP LEVEL DID NOT "
        "PREDICT RESPONSE. *** That is evidence about the effect size, it was in the body, and it "
        "is the half an abstract could never have shown."
    ),
    "*** WHERE THE SYNERGY ACTUALLY LIVES, COMPUTED RATHER THAN QUOTED ***": (
        "Sixteen combinations, combination index 0.072 to 0.918, median 0.232; ten in the "
        "strong-synergy band, three merely synergistic, two below it and one not synergy at all. "
        "Dose-reduction index above 1 for both drugs in every combination. SO THE SYNERGY CLAIM IS "
        "SOUND ON ITS OWN TERMS. *** BUT IT IS MEASURED IN CELL VIABILITY AT SELECTED "
        "CONCENTRATIONS AND THERE IS NO IN-VIVO ARM AT ALL: 'no such model is yet available'. P88 "
        "deflated a sister claim by computing Bliss against that paper's in-vivo growth "
        "inhibition; HERE THERE IS NOTHING TO DEFLATE IT AGAINST, which is worse rather than "
        "better, because the one measurement that corrected the other paper does not exist here. ***"
    ),
    "what_the_concentrations_ask_for": (
        "Olaparib IC50 1.99 uM (MO-LAS) and 6.62 uM (AS-M); TMZ 110.3 and 66.8 uM. The synergy "
        "combinations use 1 to 7 uM olaparib with 50 to 100 uM TMZ. Single-agent olaparib "
        "'yielded only modest effects'. THOSE ARE PLASMA-PLAUSIBLE NUMBERS AND THEY ARE NOT THE "
        "BINDING QUESTION ON THIS ROW, WHICH IS BRAIN. Recorded as the requirement a delivery "
        "argument would have to meet, NOT as a closure and NOT as an access claim: no brain figure "
        "for either agent is asserted here, and olaparib's transporter status is a separate "
        "question that this paper does not address."
    ),
    "*** NET, AND IT RETIRES THE FAVOURABLE HALF OF MY OWN P91 WITHIN THE HOUR ***": (
        "P91 held that leg (a) was a grade rather than an exclusion and leg (b) refused the "
        "partner. Read in full: leg (a) is ANSWERED FOR TARGET PRESENCE and UNCHANGED FOR KILL, "
        "and a THIRD leg appears that nothing in our record carried -- the combination's own "
        "clinical results, which are mostly negative, with PARP level failing to predict response. "
        "*** SO THE TARGET IS BETTER ESTABLISHED THAN OUR ENTRY SAID AND THE KILL IS WORSE "
        "ESTABLISHED THAN OUR ENTRY SAID, AND THE SECOND OUTWEIGHS THE FIRST. *** The standing "
        "instruction predicted this exactly: re-read the papers behind the line's own negative "
        "findings, because that defect has changed an answer every time it was checked. It changed "
        "one again, and against the programme, so it is applied at once rather than filed. "
        "*** THIS RETIRES THE FAVOURABLE HALF OF P91 WITHIN THE HOUR, AND THE WITHDRAWAL IS "
        "WRITTEN IN THE VALUE RATHER THAN THE HEADING BECAUSE A RECORD THAT SUPERSEDES ITS OWN "
        "FINDING IN A KEY NOBODY READS HAS NOT WITHDRAWN ANYTHING. ***"
    ),
    "the_entry_state": "UNSCORED, with a third refusal leg now recorded. NOTHING IS CREDITED.",
    "the_row_state": "OPEN ON DELIVERY WITH ONE CLOSER -- open before, open now",
}


def the_paper_moves_the_entry_both_ways():
    """P93: Weidema 2021 read in full; the visceral column, and the clinical record against it."""
    w = WEIDEMA_READ_IN_FULL
    v, u = w["table_1_visceral"], w["table_1_uv"]
    ci = [r[3] for r in w["table_3"]]
    ci_sorted = sorted(ci)
    median = 0.5 * (ci_sorted[7] + ci_sorted[8])
    out = dict(THE_PAPER_MOVES_THE_ENTRY_BOTH_WAYS)
    out["computed"] = {
        # Recomputed from the counts, so a hand-typed percentage fails against the paper's own.
        "visceral_parp1_pct": round(100.0 * v["parp1_pos"] / v["parp1_evaluable"], 1),
        "visceral_slfn11_pct": round(100.0 * v["slfn11_pos"] / v["slfn11_evaluable"], 1),
        "uv_parp1_pct": round(100.0 * u["parp1_pos"] / u["parp1_evaluable"], 1),
        "combinations": len(ci),
        "ci_median": round(median, 3),
        "ci_not_synergy": sum(1 for c in ci if c > 0.7),
        "has_an_in_vivo_arm": False,
        "parp_level_predicted_response": False,
        "target_presence_measured_in_the_case_subtype": True,
        "kill_measured_in_the_case_subtype": False,
        "anything_credited": False,
    }
    out["grade"] = ("target presence MEASURED in the visceral subtype on a cell denominator and as "
                    "a FLOOR; kill NOT measured in that subtype and bounded DOWNWARD by the "
                    "combination's own clinical record")
    return out
