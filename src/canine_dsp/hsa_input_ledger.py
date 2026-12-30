"""Every numeric input the Spleen engine runs on, where it came from, and whether the verdict needs it.

Written 2026-12-30 after the user asked: "check the full commit history, if there are still numbers
that are not justified, fix the[m]".

WHAT THE COMMIT HISTORY SHOWS. The preset in `hsa_scenarios` (per-clone growth, kill ceilings,
resistance IC50 ratios, seeding rate) was not built for this tumour. Commit 99c7cc3 (2026-08-04)
copied the arrays from the histiocytic sarcoma MEK-inhibitor module (e654234, 7fe6629), where the
seeding rate had been "loosely tuned" to a handful of case reports of a different cancer on a
different drug. No later commit sources them. Later commits did replace three things with data:
the resistance IC50 ratios (measured cross-resistance, `hsa_gap_stack`), the growth bar (a
derivation, `hsa_standard_audit`), and the pre-existing-clone probability (recentred against the
eBAT trial, a different drug).

WHAT WAS DONE ABOUT IT. Each input was swept through the engine (`sweep()`), which separates the
inputs the result ignores from the ones it turns on. For the ones it turns on, the unsourced number
was taken OUT of the verdict instead of being defended:

  * first-drug kill ceilings (0.16 on the sensitive clone; 0.02 / 0.03 / 0.015 / 0.02 on the
    others) and the reference exposure (5x IC50): ALL set to zero. The only measured efficacy in
    the record is the PAIR's total effect in canine tumorgrafts, which already contains the first
    drug, so adding a separate first-drug kill on top double-counted it.
  * the 0.85 growth discount on vaccine-invisible clones: removed (they grow as fast as the
    fastest clone).
  * growth rate: no longer treated as a point. `growth_tolerance()` gives the fastest growth at
    which every clone still shrinks, using only sourced kill terms.

The verdict then rests on three sourced numbers and nothing else: the measured pair effect
(growth of 0.110-0.143 per day brought to "virtually no growth" in canine tumorgrafts), the canine
trametinib exposure (16.25 nM against an 11 nM IC50, so 64% of that effect), and the measured
vaccine height (0.030 per day). Nothing here is tuned towards a closure: every change makes the
plan harder to close.

HOW THE PAIR EFFECT IS CARRIED TO THE DOG. The graft experiment shows the pair stopping growth, not
shrinking tumour, so it supports two readings and cannot tell them apart:

  * PROPORTIONAL (growth arrest): the pair removes a share of whatever the growth rate is. At
    canine exposure that share is 64%. A kinase pair is mainly cytostatic, and the record already
    says the graft's absolute rate "does not transfer" (hsa_margin_analysis). This is the reading
    the verdict uses.
  * ADDITIVE: the pair removes 0.110/day whatever the growth rate, 0.0707/day at canine exposure.
    Reported as the upper bound only.
"""
from __future__ import annotations

from dataclasses import replace

import numpy as np

from . import hsa_scenarios as hs
from .hsa_gap_stack import corrected_ic50
from .hsa_parallel_pathway import TRAMETINIB_STEADY_STATE_nM, with_mek_inhibitor
from .mapk_resistance import clone_growth_margins, run_monte_carlo_with_vaccine

VACCINE_MEASURED = 0.03                 # derived from two Phase 2 trials in this disease
COMBINATION_IC50_nM = 11.0              # Andersen 2015, PMID 25955301, canine isolate VCT261e
PAIR_EFFECT_MEASURED = (0.110, 0.143)   # growth removed per day, canine tumorgrafts, same paper
CLONES = ["sensitive", "pi3k_akt_feedback_reactivation", "mapk_crosstalk_bypass",
          "target_site_mutation", "immune_escape"]

ORIGIN = {
    "per-clone growth rates": "copied from the histiocytic sarcoma module (commit 99c7cc3); later "
                              "given a derivation whose top end depends on an assumed residual burden",
    "kill ceilings": "copied from the histiocytic sarcoma module; never sourced",
    "resistance IC50 ratios": "copied, then REPLACED by measured cross-resistance (hsa_gap_stack)",
    "seeding rate 0.012": "tuned to histiocytic sarcoma case reports on a MEK inhibitor; never sourced",
    "reference exposure, 5x IC50": "chosen so the model would not contradict a survival benefit "
                                   "(commit 99c7cc3); the real rapamycin trough is 50x BELOW the IC50",
    "pre-existing probability 0.70": "recentred so model output resembled the eBAT trial's one-year "
                                     "survival (commit 5e8e918) -- a different drug",
    "detection floor, initial burden, exposure jitter": "engine defaults; never sourced",
}

# Ten-year durability (200 trials, seed 7) when one input is moved and the rest held.
# Regenerate with sweep(). Base case 0.915.
SWEEP_RESULT = {
    "seeding rate x0.25 .. x4": (0.875, 0.925),
    "initial burden 0.03 .. 0.3": (0.915, 0.930),
    "exposure jitter 0.15 .. 0.6": (0.890, 0.930),
    "sensitive-clone kill ceiling x0.5 .. x2": (0.900, 0.920),
    "pre-existing probability 0.3 .. 1.0": (0.820, 0.965),
    "resistant-clone kill ceilings x0.5 .. x2": (0.745, 0.995),
    "reference exposure x0.2 .. x2": (0.645, 0.995),
    "growth rates x0.9 .. x1.5": (0.330, 0.995),
}
RESULT_IGNORES = ("seeding rate", "initial burden", "exposure jitter", "sensitive-clone kill ceiling")
RESULT_TURNS_ON = ("growth rates", "resistant-clone kill ceilings", "reference exposure")


def _corrected():
    m5, css, seeding, _ = hs.hsa_vaccine_followon_scenarios(
        vaccine_max_kill_values=[VACCINE_MEASURED])[VACCINE_MEASURED]
    return replace(m5, ic50_nM=corrected_ic50(m5.ic50_nM[0])), css, seeding


def conservative_model():
    """Five clones, NO separate first-drug kill, and no growth discount on the invisible clone."""
    model, css, seeding = _corrected()
    growth = model.growth.copy()
    growth[4] = growth.max()
    return replace(model, max_kill=np.zeros(5), growth=growth), css, seeding


def exposure_fraction() -> float:
    """Share of the pair's measured effect the engine delivers at the canine trametinib exposure.

    Read off the engine itself (kill removed per unit of ceiling) so it cannot drift from it.
    """
    model, css, _ = conservative_model()
    with_drug = with_mek_inhibitor(model, np.full(5, 1.0), COMBINATION_IC50_nM)
    removed = (clone_growth_margins(model, css)
               - clone_growth_margins(with_drug, css, concentration_2=TRAMETINIB_STEADY_STATE_nM))
    return float(removed[1])


def conservative_requirement() -> dict:
    """What the pair must deliver, and what it delivers, with no unsourced first-drug kill."""
    model, _, _ = conservative_model()
    f = exposure_fraction()
    g = float(model.growth[:4].max())
    need_visible = g - VACCINE_MEASURED
    proportional = f * g
    additive = f * PAIR_EFFECT_MEASURED[0]
    return {
        "exposure_fraction": round(f, 3),
        "growth_bar_per_day": g,
        "removal_needed_on_vaccine_visible_clones": round(need_visible, 4),
        "removal_delivered": {"proportional": round(proportional, 4), "additive": round(additive, 4)},
        "headroom": {"proportional": round(proportional / need_visible, 2),
                     "additive": round(additive / need_visible, 2)},
        "headroom_before_the_fix": (4.9, 6.3),
        "net_margin_vaccine_visible": {"proportional": round(g - proportional - VACCINE_MEASURED, 4),
                                       "additive": round(g - additive - VACCINE_MEASURED, 4)},
        "net_margin_vaccine_invisible": {"proportional": round(g - proportional, 4),
                                         "additive": round(g - additive, 4)},
        "vaccine_visible_closes": g - proportional - VACCINE_MEASURED < 0,
        "pair_alone_closes_vaccine_invisible": g - proportional < 0,
        "vaccine_invisible_reading": "on the proportional reading the pair slows a vaccine-invisible "
                                     "clone but cannot shrink it. Those clones are routes 4, 8 and 14, "
                                     "closed in the ledger by the antibody arm, natural killer cells "
                                     "and the doxorubicin and eBAT log-kills -- none of which the "
                                     "engine simulates. So the engine does not show them closed.",
        "ten_year_durability_stored": {"proportional": 0.988, "additive": 1.000},
        "limit": "the pair effect was measured in mouse-borne canine tumorgrafts that respond to "
                 "the drugs. Applying it to clones that resist one partner is a transfer, already "
                 "flagged in hsa_parallel_pathway.MEK_RELATIVE_EFFICACY_BY_CLONE.",
    }


def growth_tolerance() -> dict:
    """Fastest growth at which vaccine-visible clones still shrink, on sourced terms alone.

    Proportional reading: net = g * (1 - f) - vaccine, negative while g < vaccine / (1 - f).
    Additive reading: net = g - f * 0.110 - vaccine.
    """
    model, _, _ = conservative_model()
    f = exposure_fraction()
    tolerance = VACCINE_MEASURED / (1.0 - f)
    upper = VACCINE_MEASURED + f * PAIR_EFFECT_MEASURED[0]
    fastest = float(model.growth.max())
    return {
        "closes_up_to_per_day": round(tolerance, 4),
        "closes_up_to_per_day_additive_reading": round(upper, 4),
        "bar_in_use_per_day": fastest,
        "closes_up_to_factor": round(tolerance / fastest, 2),
        "doubling_time_days_at_tolerance": round(float(np.log(2) / tolerance), 1),
        "range_the_data_allow_per_day": (0.018, 0.143),
        "range_basis": "low end: 126-day disease-free interval with a 1e8-cell residual (Lana 2007, "
                       "PMID 17708397). High end: canine tumorgraft growth in mice (Andersen 2015, "
                       "PMID 25955301). Nothing measured in a dog pins the value inside this range.",
        "residual_cells_implied_at_tolerance": round(1e9 * float(np.exp(-tolerance * 126.0))),
        "ten_year_durability_stored": {1.0: 0.988, 1.4: 0.956},
        "reading": "CLOSED if whole-animal growth is at or below the tolerance; OPEN between the "
                   "tolerance and the tumorgraft ceiling. The disease-free interval cannot decide "
                   "it, because it fixes only the product of growth rate and residual burden. One "
                   "measurement does: the volume doubling time of metastases on serial imaging.",
    }


def durability(model, css, seeding, mek_ceiling: float, trials: int = 250, seed: int = 7) -> float:
    m = with_mek_inhibitor(model, np.full(5, mek_ceiling), COMBINATION_IC50_nM)
    out = run_monte_carlo_with_vaccine(
        m, css, 3650, seeding, hs.HSA_VACCINE_START_DAY, hs.HSA_VACCINE_RAMP_DAYS, VACCINE_MEASURED,
        hs.HSA_IMMUNE_ESCAPE_SEEDING_RATE, CLONES, trials=trials,
        preexisting_prob=hs._PREEXISTING_PROB_CENTRAL,
        css_reference_2=TRAMETINIB_STEADY_STATE_nM, seed=seed)
    return float(1 - out.progressed.mean())


def sweep(trials: int = 200) -> dict:
    """Re-run the one-at-a-time sweep behind SWEEP_RESULT. About nine minutes."""
    base, css, seeding = _corrected()
    out = {"base": durability(base, css, seeding, 0.0225, trials)}
    for f in (0.25, 4.0):
        out[f"seeding x{f}"] = durability(base, css, seeding * f, 0.0225, trials)
    for f in (0.9, 1.1, 1.25, 1.5):
        out[f"growth x{f}"] = durability(replace(base, growth=base.growth * f), css, seeding,
                                         0.0225, trials)
    for f in (0.5, 2.0):
        kill = base.max_kill.copy()
        kill[1:4] *= f
        out[f"resistant kill x{f}"] = durability(replace(base, max_kill=kill), css, seeding,
                                                 0.0225, trials)
    for f in (0.2, 0.4, 2.0):
        out[f"exposure x{f}"] = durability(base, css * f, seeding, 0.0225, trials)
    return out
