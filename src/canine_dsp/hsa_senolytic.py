"""Arrest, then a senolytic: scored as a new axis (2026-12-31).

Wes, verbatim: "Can't you stop it then give a senolytic".

THE PUBLISHED FORM is the "one-two punch": a drug drives tumour cells into senescence (a durable
arrest in which the cell comes to depend on the survival protein BCL-xL), then a BCL-xL blocker
kills the arrested cells. NO RATE FROM THIS MODULE ENTERS THE CATALOGUE OR THE MATRIX: both
unknowns are priors, swept, and the result is reported against the depth each stratum needs.

WHY IT WAS WORTH SCORING HERE. The slow-tumour stratum is open because every kill on this line is
carried as a multiple of growth. A senolytic kill is a FRACTION OF THE ARRESTED CELLS PER COURSE,
whatever the growth rate, so it is independent of that modelling choice.

WHAT THE EVIDENCE SAYS, before any number.
 * In this tumour type (human angiosarcoma lines; species transfer, indirect): cisplatin and
   paclitaxel induce senescence and ABT-263 (navitoclax) then removes the senescent cells by
   apoptosis -- Wang 2024, PMID 38570028, DOI 10.1016/j.jid.2024.03.026 (Hokkaido / Kobe).
 * Doxorubicin, which this programme already gives, is a senescence inducer; in mice navitoclax
   AFTER doxorubicin "decreased tumor volume and delayed proliferative recovery" -- Saleh 2020,
   PMID 32652830, DOI 10.1002/1878-0261.12761. The same paper states the four limits that decide
   this score:
     (1) navitoclax ALONE did nothing to a growing tumour: it kills arrested cells only;
     (2) the cells that survive it "are likely not senescent": the never-arrested fraction is
         untouched;
     (3) "a single exposure ... does not eliminate the entire senescent population";
     (4) senescent tumour cells RECOVER and re-form tumours, and the senolytic stops working as
         they recover, so the window is days after the inducer.
   Its readouts are tumour volume and viable-cell counts, not clonogenic survival, so NO DEPTH IS
   LICENSED from it (the forbidden-readout rule). Depth is therefore a prior.
 * The dependency is on BCL-xL, not BCL-2 (same paper: the BCL-2-only drug had minimal effect).
   That is why the platelet-sparing BCL-2 drug cannot be substituted: PLATELETS LIVE ON BCL-xL
   TOO, so the harm is the mechanism (Souers 2013, PMID 23291630, DOI 10.1038/nm.3048).

IS THIS PROGRAMME'S ARREST THE STATE A SENOLYTIC TARGETS? Three different things were being
called "stopped", and only one is senescence:
   - the doxorubicin block: YES in part (DNA-damage senescence);
   - the low-dose-tablet brake: mostly NO. Its action is on vessels and regulatory T cells; a
     tumour held that way is balanced growth and death or quiescence, not the BCL-xL-dependent
     state. Prior U(0, 0.2);
   - a slow tumour: NO. Slow is cycling slowly, not arrested, and limit (1) applies.
So the senolytic cannot simply be added at the end of the course to mop up what the brake held.
It has to follow a deliberate senescence inducer, cycle by cycle.

CANINE EXPOSURE AND TOLERABILITY (searched in English, Japanese, Chinese, Korean; nothing
canine in the three Asian languages; no senolytic has been given to a dog with a tumour):
 * navitoclax in dogs: oral bioavailability 56.5% fed, half-life 22.2 h, clearance 0.673
   mL/min/kg -- Choo 2014, PMID 24212376, DOI 10.1124/dmd.113.055053. Exposure is not the problem.
 * the platelet effect is MEASURED IN DOGS for the parent compound: platelets fall for as long as
   drug is given and recover within days of stopping; cleared by the liver -- Zhang 2007,
   PMID 17205078, DOI 10.1038/sj.cdd.4402081. It is peripheral destruction, not marrow kill, so
   A MARROW GRAFT DOES NOT RESCUE IT. Charged to the marrow axis because that is the organ system
   whose function is lost.
 * human rate with chemotherapy: dose-limiting grade 4 platelet loss in 2 of 46, cycle 1 --
   Cleary 2014, PMID 24916770, DOI 10.1007/s10637-014-0110-9. A FLOOR: first-cycle
   dose-limiting events only, most patients below the top dose.
 * direction for THIS tumour: against. It bleeds (ruptured spleen, consumption of platelets is
   common at presentation), so the same platelet count is more dangerous here.
"""
from __future__ import annotations

import dataclasses

import numpy as np

from . import hsa_horizon as H
from . import hsa_strata as S

# PRIORS. Neither is a measured rate; neither enters any catalogue.
SENESCENT_SHARE_OF_REGROWTH_POOL = (0.10, 0.90)   # after one doxorubicin dose; DOMINANT UNKNOWN
SENOLYTIC_KILL_OF_SENESCENT = (0.50, 0.95)        # per short course; limit (3) keeps it below 1
BRAKE_SENESCENT_SHARE = (0.0, 0.20)
DOXORUBICIN_CYCLES_IN_THE_BLOCK = 5

# HARM. Grade 4 platelet loss per cycle, human, as a floor; multiplied for overlap with the
# anthracycline's own platelet nadir (a labelled assumption: 1x none, 3x full overlap).
PLATELET_EVENTS = (2, 46)
OVERLAP_MULTIPLIER_ASSUMPTION = (1.0, 3.0)
MARROW_LIMIT_NOW = 0.183          # hsa_no_gates.refile_by_injured_organ
MARROW_LIMIT_BEFORE_REFILING = 0.33
MARROW_LOAD_NOW = 0.172           # hsa_horizon STORED whole_course_loads

DEPTH_NEEDED = {"middle band": 3.0, "slow stratum": 6.0}   # hsa_marrow_graft


def logs_per_cycle(s, k):
    return -np.log10(1.0 - np.asarray(s) * np.asarray(k))


def _draw(n, seed):
    r = np.random.default_rng(seed)
    s = r.uniform(*SENESCENT_SHARE_OF_REGROWTH_POOL, n)
    k = r.uniform(*SENOLYTIC_KILL_OF_SENESCENT, n)
    ev, m = PLATELET_EVENTS
    rate = np.clip(r.beta(ev + 0.5, m - ev + 0.5, n) * r.uniform(*OVERLAP_MULTIPLIER_ASSUMPTION, n),
                   0, 1)
    return s, k, rate


def cycles_the_marrow_budget_allows(n: int = 200_000, seed: int = 11) -> dict:
    """How many senolytic courses fit beside the recorded programme, whole course."""
    _, _, rate = _draw(n, seed)
    out = {}
    for label, limit in (("limit_now_0.183", MARROW_LIMIT_NOW),
                         ("limit_before_refiling_0.33", MARROW_LIMIT_BEFORE_REFILING)):
        keep = (1.0 - limit) / (1.0 - MARROW_LOAD_NOW)          # survival still to spend
        fit = np.floor(np.log(keep) / np.log(1.0 - rate)).clip(0, DOXORUBICIN_CYCLES_IN_THE_BLOCK)
        out[label] = {"median_cycles": int(np.median(fit)),
                      "share_of_prior_with_zero": round(float((fit == 0).mean()), 3),
                      "share_with_all_five": round(float((fit == 5).mean()), 3),
                      "_fit": fit}
    out["per_cycle_rate_median"] = round(float(np.median(rate)), 3)
    return out


def depth(n: int = 200_000, seed: int = 11) -> dict:
    """Logs removed, on two tracks that cannot move each other's totals."""
    s, k, _ = _draw(n, seed)
    per = logs_per_cycle(s, k)
    fits = cycles_the_marrow_budget_allows(n, seed)
    tracks = {
        "IN HAND: navitoclax, at the marrow limit as it stands": per * fits["limit_now_0.183"]["_fit"],
        "IN HAND: navitoclax, if the whole 0.33 were marrow's": per * fits["limit_before_refiling_0.33"]["_fit"],
        "FORWARD: a platelet-sparing BCL-xL degrader, all five cycles": per * DOXORUBICIN_CYCLES_IN_THE_BLOCK,
    }
    central = float(logs_per_cycle(0.5, 0.725))
    out = {"central_logs_per_cycle": round(central, 3),
           "best_corner_logs_per_cycle": round(float(logs_per_cycle(0.9, 0.95)), 3),
           "cycles_needed_at_the_centre": {k_: int(np.ceil(v / central))
                                           for k_, v in DEPTH_NEEDED.items()}}
    for name, logs in tracks.items():
        out[name] = {"median_logs": round(float(np.median(logs)), 2),
                     "share_of_prior_closing_the_band": round(float((logs >= 3.0).mean()), 3),
                     "share_of_prior_closing_the_slow_stratum": round(float((logs >= 6.0).mean()), 3)}
    # which unknown dominates: rank correlation of total forward logs with each prior
    fw = tracks["FORWARD: a platelet-sparing BCL-xL degrader, all five cycles"]
    rk = lambda a: np.argsort(np.argsort(a))
    out["dominant_unknown"] = {"senescent_share": round(float(np.corrcoef(rk(s), rk(fw))[0, 1]), 2),
                               "senolytic_kill": round(float(np.corrcoef(rk(k), rk(fw))[0, 1]), 2)}
    return out


def what_it_does_to_each_stratum(n: int = 8000, seed: int = 41) -> dict:
    """Central estimate through the cells-to-zero simulation, fixed patient, 72-week programme."""
    pc = S._central(S._patient(H.draw(n, seed), seed + 7))
    g = pc["g"]
    lo, hi = S.BOUNDARIES[72]
    slow, band, fast = g < lo, (g >= lo) & (g < hi), g >= hi
    central = float(logs_per_cycle(0.5, 0.725))
    rows = {}
    for label, cycles in (("no senolytic", 0), ("in hand, limit as it stands (0 cycles)", 0),
                          ("in hand, whole 0.33 (2 cycles)", 2), ("forward, 5 cycles", 5)):
        c = H.simulate(H.RECOMMENDED, params={k: v.copy() for k, v in pc.items()}, seed=seed,
                       pulse=None if cycles == 0 else (112, central * cycles))["_cleared"]
        rows[label] = {"logs": round(central * cycles, 2),
                       "slow": round(float(c[slow].mean()), 3),
                       "band": round(float(c[band].mean()), 3),
                       "fast": round(float(c[fast].mean()), 3)}
    return rows


THE_VERDICT = {
    "what_it_is": "a real, growth-independent kill, and the right SHAPE for the slow stratum. "
                  "A partner. It closes nothing.",
    "why_not_a_closer": "it removes a FRACTION per cycle, capped by the share of cells the inducer "
                        "arrests. The never-arrested cells are untouched and the arrested ones "
                        "recover. About 0.2 logs a cycle at the centre against 3 needed for the "
                        "band and 6 for the slow stratum.",
    "in_hand": "navitoclax is obtainable and reaches dog blood, and FAILS THE TOXICITY GATE: the "
               "marrow axis is already at 0.172 of a 0.183 limit, so no course fits in most of "
               "the prior. A graft does not help (peripheral platelet destruction).",
    "forward": "a BCL-xL degrader that spares platelets (reported as selective for tumour cells "
               "over platelets, cited in Saleh 2020; its clinical stage and any canine data were "
               "NOT verified here). Removes the marrow charge, leaves the per-cycle ceiling. "
               "Stays on the forward list as a PARTNER; reason it is not a closer is the "
               "per-cycle fraction, not canine data.",
    "brain": "no brain figure was found for navitoclax; a large lipophilic molecule of this class "
             "is assumed not to cross (CLASS ASSUMPTION, not a measurement). The "
             "brain cells stay as they were.",
    "the_brake_is_not_senescence": "so 'stop it with the tablets, then clear' is not available; "
                                   "the senolytic must follow a DNA-damage inducer within days.",
    "what_would_change_it": "an inducer that arrests nearly every cell (per-cycle depth is "
                            "-log10(1 - share x kill), so 99% x 99% is 1.7 logs a cycle, four "
                            "cycles for the slow stratum). The share after doxorubicin is the "
                            "dominant unknown.",
}


# ---------------------------------------------------------------------------------------------
# THREE CHECKS RELAYED FROM THE LYMPH NODE LINE (2026-12-31)
# ---------------------------------------------------------------------------------------------
PARENT_STATE_CHECK = {
    "rule": "a resistance or non-expression measurement on the PARENT state does not bound an "
            "INDUCED state: senescence is what creates the BCL-xL dependency.",
    "does_any_figure_here_rest_on_the_parent_state": "NO. The per-cycle kill is a prior on cells "
        "ALREADY driven into senescence, 0.50-0.95. The one parent-state finding used (navitoclax "
        "alone did nothing to a growing tumour) is used only for the claim it supports: a tumour "
        "that was never arrested is not a target. It is not used to bound the induced state.",
    "canine_parent_state_data_not_used_as_a_bound": "canine BH3-mimetic sensitivity exists only "
        "for blood cancers and one melanoma line (PMIDs 36433867, 22214861), all parent state, "
        "none in this tumour. Deliberately NOT used to bound anything here.",
}

WHOLE_PAPER_CHECK = {
    "Saleh 2020 (PMID 32652830)": "READ WHOLE. Nothing moves; one thing is added, below (p53).",
    "Wang 2024 (PMID 38570028)": "ABSTRACT ONLY -- no open full text. This is the one paper in "
        "this tumour type and it says cisplatin and paclitaxel 'efficiently induce senescence' "
        "and that a LOW dose suffices. That bears directly on the dominant unknown (arrested "
        "share), whose prior here, 0.10-0.90, is wide rather than read from it. The verdict does "
        "not rest on its unread part: even at the top of the prior the per-cycle depth is 0.84 "
        "logs. But the inducer here could be low-dose platinum instead of doxorubicin, which "
        "would lift the five-cycle cap set by the anthracycline's heart limit.",
    "Cleary 2014, Zhang 2007, Souers 2013, Choo 2014": "abstracts only; each used for the one "
        "figure its abstract states. The platelet rate is carried as a FLOOR for that reason.",
}

P53_STRATUM = {
    "does_the_line_carry_it": "YES: TP53 mutated in about 30% (Wong 2022, PMID 35867969, in "
                              "hsa_routes), recorded there with BRANCHED heterogeneity inside one "
                              "tumour -- so it is a property of a clone, not cleanly of a dog.",
    "is_induction_p53_gated": "NOT AS A HARD GATE on the evidence read. Saleh 2020 states that "
        "p53-MUTATED ovarian and breast cells entered senescence under olaparib and were then "
        "cleared by ABT-263 (its ref. 60), and describes that senescence as REVERSIBLE. So loss "
        "of p53 shifts the state toward a shallower, more escapable arrest; it does not abolish "
        "it. Carried as two priors on the arrested share, not as works / fails.",
    "priors": {"p53 intact": (0.30, 0.90), "p53 lost": (0.10, 0.60)},
}


def by_p53_stratum(n: int = 200_000, seed: int = 11) -> dict:
    """Forward track, five cycles, scored inside each p53 stratum."""
    r = np.random.default_rng(seed)
    k = r.uniform(*SENOLYTIC_KILL_OF_SENESCENT, n)
    out = {}
    for name, rng_ in P53_STRATUM["priors"].items():
        logs = logs_per_cycle(r.uniform(*rng_, n), k) * DOXORUBICIN_CYCLES_IN_THE_BLOCK
        out[name] = {"median_logs": round(float(np.median(logs)), 2),
                     "share_of_prior_closing_the_band": round(float((logs >= 3.0).mean()), 3),
                     "share_of_prior_closing_the_slow_stratum": round(float((logs >= 6.0).mean()), 3)}
    out["verdict"] = "OPEN in both, reachable but not deep enough. The stratum moves the depth, " \
                     "not the verdict."
    return out
