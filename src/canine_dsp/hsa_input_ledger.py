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

from .hsa_horizon import UNTREATED_MEDIAN_SURVIVAL_DAYS

from .hsa_horizon import LOG_RESIDUAL_RANGE as _LOG_RESIDUAL_RANGE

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
                                     "closed in the ledger by the antibody arm and the "
                                     "doxorubicin and eBAT log-kills -- none of which the "
                                     "engine simulates. So the engine does not show them closed. "
                                     "NATURAL KILLER CELLS WERE IN THIS LIST AND ARE WITHDRAWN "
                                     "(2026-12-31): an uncalibrated mechanism argument, now with a "
                                     "measured escape against it; see hsa_effector_escapes.",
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


# =================================================================================================
# Joint Monte Carlo over the unknowns (2026-12-30).
# The user: "when i hear measurement, to me that means finite outcomes which should be just a
# computational model and monte carlo". So the unknowns are swept, not waited on.
# =================================================================================================

PRIORS = {
    "growth_per_day": {
        "shape": "uniform 0.018-0.143 (equivalently: residual burden log-uniform, 15 to 1e8 cells)",
        "why_these_bounds": "growth = ln(1e9 / residual) / 126 days (Lana 2007 relapse time). Upper "
                            "residual 1e8 cells is a tenth of a gram, the most that escapes staging. "
                            "Lower residual 15 cells is where the implied growth reaches the fastest "
                            "this tumour has been measured growing anywhere (0.143/day, tumorgrafts). "
                            "Log-uniform because nothing favours one order of magnitude over another.",
    },
    "combination_ic50_nM": {
        "shape": "normal, mean 11, sd 6, truncated to 2-30",
        "why_these_bounds": "the measured value and its reported spread (Andersen 2015: 11 +/- 6 nM).",
    },
    "pair_reading": {
        "shape": "uniform 0-1 blend between growth arrest (0) and absolute kill (1)",
        "why_these_bounds": "the graft experiment supports both readings and nothing between them is "
                            "excluded; the truth cannot lie outside the two.",
    },
    "vaccine_per_day": {
        "shape": "uniform 0.030-0.042",
        "why_these_bounds": "0.030 is what two dog trials imply; 0.042 is that plus the 0.012 the "
                            "four add-on levers are graded as delivering (transferred).",
    },
}

NO_DEFENSIBLE_RANGE = {
    "how much the kinase pair blunts the vaccine during the year they overlap":
        "suppression is shown in a dish and in mice; nothing bounds its size in a dog between none "
        "and total. Run as a separate what-if, not folded into the headline.",
    "trametinib potency relative to the MEK drug the graft study used (PD0325901)":
        "a different compound; the record holds a written comparison but no ratio with a range.",
    "dog-to-dog spread in trametinib blood level":
        "only the mean (10 ng/mL) is in the record.",
}


def draw_priors(n: int, seed: int = 11) -> dict:
    rng = np.random.default_rng(seed)
    ic50 = rng.normal(11.0, 6.0, size=4 * n)
    ic50 = ic50[(ic50 >= 2.0) & (ic50 <= 30.0)][:n]
    return {
        "growth": rng.uniform(0.018, 0.143, n),
        "ic50": ic50,
        "blend": rng.uniform(0.0, 1.0, n),
        "vaccine": rng.uniform(0.030, 0.042, n),
    }


def margin(growth, ic50, blend, vaccine, vaccine_retained=1.0):
    """Net growth per day of the fastest vaccine-visible clone. Negative means it shrinks."""
    f = TRAMETINIB_STEADY_STATE_nM / (TRAMETINIB_STEADY_STATE_nM + ic50)
    removed = f * ((1.0 - blend) * growth + blend * PAIR_EFFECT_MEASURED[0])
    return growth - removed - vaccine * vaccine_retained


def joint_margin_monte_carlo(n: int = 200_000, seed: int = 11) -> dict:
    """Share of the joint prior in which the vaccine-visible margin is negative, and what drives it."""
    d = draw_priors(n, seed)
    m = margin(d["growth"], d["ic50"], d["blend"], d["vaccine"])
    holds = m < 0
    total_var = float(np.var(holds))
    share = {}
    for k, v in d.items():       # first-order share: variance of the conditional mean over 40 bins
        edges = np.quantile(v, np.linspace(0, 1, 41))
        idx = np.clip(np.searchsorted(edges, v, side="right") - 1, 0, 39)
        means = np.array([holds[idx == i].mean() for i in range(40)])
        share[k] = round(float(np.var(means)) / total_var, 3)
    by_growth = {}
    for lo, hi in ((0.018, 0.055), (0.055, 0.084), (0.084, 0.110), (0.110, 0.143)):
        sel = (d["growth"] >= lo) & (d["growth"] < hi)
        by_growth[f"{lo:.3f}-{hi:.3f}"] = round(float(holds[sel].mean()), 3)
    rng = np.random.default_rng(seed + 1)
    retained = rng.uniform(0.0, 1.0, n)
    blunted = margin(d["growth"], d["ic50"], d["blend"], d["vaccine"], retained) < 0
    lower_bound = {}
    for cells in (15.0, 1e3, 1e5, 1e6):
        top = min(0.143, float(np.log(1e9 / cells) / 126.0))
        sel = d["growth"] <= top
        lower_bound[f"residual >= {cells:.0e} cells"] = round(float(holds[sel].mean()), 3)
    return {
        "n": n,
        "share_of_prior_where_plan_holds": round(float(holds.mean()), 3),
        "variance_share_by_unknown": share,
        "holds_by_growth_band_per_day": by_growth,
        "if_residual_floor_is_raised": lower_bound,
        "what_if_pair_blunts_vaccine_uniform_0_to_1": round(float(blunted.mean()), 3),
        "scope": "vaccine-visible clones. A vaccine-invisible clone is closed by agents the engine "
                 "does not contain, so it is not in this figure.",
    }


def joint_engine_monte_carlo(draws: int = 300, trials_per_draw: int = 4, seed: int = 11) -> dict:
    """The same priors pushed through the ten-year clone simulation. About eight minutes."""
    d = draw_priors(draws, seed)
    base, css, seeding = conservative_model()
    durable = np.zeros(draws)
    for i in range(draws):
        scale = d["growth"][i] / base.growth.max()
        model = replace(base, growth=base.growth * scale)
        ceiling = (1.0 - d["blend"][i]) * model.growth + d["blend"][i] * PAIR_EFFECT_MEASURED[0]
        m = with_mek_inhibitor(model, ceiling, float(d["ic50"][i]))
        out = run_monte_carlo_with_vaccine(
            m, css, 3650, seeding, hs.HSA_VACCINE_START_DAY, hs.HSA_VACCINE_RAMP_DAYS,
            float(d["vaccine"][i]), hs.HSA_IMMUNE_ESCAPE_SEEDING_RATE, CLONES,
            trials=trials_per_draw, preexisting_prob=hs._PREEXISTING_PROB_CENTRAL,
            css_reference_2=TRAMETINIB_STEADY_STATE_nM, seed=seed + i)
        durable[i] = 1 - out.progressed.mean()
    m = margin(d["growth"], d["ic50"], d["blend"], d["vaccine"])
    return {
        "draws": draws, "trials_per_draw": trials_per_draw,
        "ten_year_durable_over_the_prior": round(float(durable.mean()), 3),
        "durable_where_margin_negative": round(float(durable[m < 0].mean()), 3),
        "durable_where_margin_positive": round(float(durable[m >= 0].mean()), 3),
        "share_with_negative_margin": round(float((m < 0).mean()), 3),
    }


# Stored 2026-12-30 from joint_engine_monte_carlo() at its defaults.
JOINT_ENGINE_RESULT = {"ten_year_durable_over_the_prior": 0.907, "durable_where_margin_negative": 0.995,
                       "durable_where_margin_positive": 0.752, "share_with_negative_margin": 0.64}


# =================================================================================================
# Evidence-based growth prior, and the alternative path it forces (2026-12-30, later the same day).
# The user: "im sure theres data on the growth rate, or at least enough for it to be extrapolated
# ... if it doesnt close then look for alternative forward path".
# =================================================================================================

GROWTH_EVIDENCE = {
    "in_the_dog_surgery_alone": {
        "what": "median survival after splenectomy with no other treatment: 1.6 months (48 days), "
                "154 dogs, all stages (Wendelburg 2015, PMID 26225611). The record's splenic series "
                "gives 60 days, and 86 days was its upper figure for stage II.",
        "extrapolation": "growth = ln(burden at death / burden left at surgery) / time. Burden at "
                         "death 1e10 to 3e11 cells (10 to 300 g; these dogs die of bleeding from "
                         "lesions a few cm across, or are euthanised at gross spread). Burden left "
                         "1e6 to 3e9 cells: below one imaged lesion of 1 cm3, allowing several "
                         "sub-centimetre ones, since 22% of liver lesions are missed on the scan.",
        "implied_per_day": "0.014 to 0.26, centre about 0.10",
    },
    "in_the_dog_proliferation_index": {
        "what": "Ki-67 labelling index in 31 canine splenic tumours of this type: median 26.0%, "
                "range 8.2-55.2, n = 31 (Brigandi 2024, PMID 38214328; per-case data "
                "doi 10.6092/unibo/amsacta/7916, CC0, READ PER CASE).",
        "CORRECTED": "this entry read 'median 51%' until P59. 51.4 is the median of the dataset's "
                     "GRID COUNT column (positive nuclei in an optical grid at 40x, range 5.5-148, "
                     "so not a percentage at all), not of the Ki-67 INDEX. The index median is "
                     "26.0%. Single-sourced now at hsa_proofs.KI67_INDEX_PER_CASE; this entry is "
                     "prose and must agree with it.",
        "extrapolation": "about a quarter of the cells are in cycle. Gross birth rate = "
                         "ln(1 + 0.26) / cycle time, so 0.058 to 0.116 per day for a 2 to 4 day "
                         "cycle, before cell loss. An upper limit on net growth. NOTE THE "
                         "DIRECTION: the corrected figure makes this tumour LESS fast on this "
                         "anchor than the branch had it, which is an unfavourable correction to "
                         "every row whose kill scales with division.",
    },
    "dog_tumour_in_mice": {
        "what": "canine tumorgrafts: 50-100 to 1000 mm3 in 21 days, 0.110-0.143/day (Andersen 2015, "
                "PMID 25955301).",
        "extrapolation": "the least restrained setting, so used as the ceiling.",
    },
    "other_species": {
        "what": "rat induced tumours of this type: doubling 17 days, 0.041/day (Klein 1977, PMID "
                "269099). Human liver case followed on scans: doubling 42-108 days, 0.006-0.017/day "
                "(Murawaki 2011, PMID 21737978).",
        "extrapolation": "cross-checks only. The human disease runs several-fold slower than the "
                         "canine one clinically, so the human figure is a floor, not a centre.",
    },
    "what_this_overturns": "the record's claim that 0.055/day 'independently reproduces the 48-day "
                           "surgery-alone median' (hsa_escape_audit). It does so only at the engine's "
                           "default starting burden, which puts the tumour left behind at 7% of the "
                           "lethal burden. At any occult residual the same 48 days implies faster "
                           "growth.",
}

ALTERNATIVE_PATH = {
    "agent": "continuous low-dose oral cyclophosphamide-based chemotherapy, added to the kinase pair "
             "for the induction year",
    "tier": "exists today; trialled in dogs with this disease",
    "evidence": "nine dogs, stage II, splenectomy then six months of low-dose cyclophosphamide, "
                "etoposide and piroxicam: median disease-free interval 178 days (Lana 2007, PMID "
                "17708397). In 208 dogs, conventional plus metronomic chemotherapy had a hazard "
                "ratio of 0.4 in the first four months (Wendelburg 2015).",
    "derivation": "time to an event is inversely proportional to net growth at a fixed burden "
                  "ratio. Untreated stage II takes 60-86 days to DEATH; on this regimen it takes 178 "
                  "days to RELAPSE, an earlier event. So net growth on treatment is at most 34-48% "
                  "of untreated: growth arrest of 0.52 to 0.66. Measured in the dog, no residual "
                  "burden needed (it cancels).",
    "how_it_combines": "unknown, so swept: from no added benefit over the pair to fully independent "
                       "(arrests multiply).",
    "why_the_record_set_it_aside": "hsa_gap_closure treated it as an absolute kill rate and found no "
                                   "rate reproduces 178 days. As a proportional arrest it does.",
    "conditions": (
        "the low-dose regimen and the kinase pair have never been given together to a dog; both "
        "suppress marrow",
        "piroxicam is the same class as meloxicam, which the plan pauses during the pair year for "
        "the kidneys; how much of the arrest survives without it is not separable from the trial",
        "low-dose cyclophosphamide lowers regulatory T cells in dogs, which helps the vaccine, but "
        "the vaccine response on it is not measured",
    ),
}


def draw_growth_evidence_based(n: int, seed: int = 21) -> np.ndarray:
    """Growth implied by surgery-alone survival, truncated at the tumorgraft ceiling."""
    rng = np.random.default_rng(seed)
    out = np.empty(0)
    while out.size < n:
        days = rng.uniform(*UNTREATED_MEDIAN_SURVIVAL_DAYS, 4 * n)
        log_death = rng.uniform(10.0, 11.5, 4 * n)
        log_left = rng.uniform(*_LOG_RESIDUAL_RANGE, 4 * n)   # one definition, hsa_horizon
        g = (log_death - log_left) * np.log(10.0) / days
        out = np.concatenate([out, g[(g > 0) & (g <= PAIR_EFFECT_MEASURED[1])]])
    return out[:n]


def evidence_based_monte_carlo(n: int = 200_000, seed: int = 21) -> dict:
    """Re-run of the joint sweep with the evidence-based growth prior, with and without the
    alternative path."""
    d = draw_priors(n, seed)
    g = draw_growth_evidence_based(n, seed)
    rng = np.random.default_rng(seed + 5)
    f = TRAMETINIB_STEADY_STATE_nM / (TRAMETINIB_STEADY_STATE_nM + d["ic50"])
    pair_removed = f * ((1.0 - d["blend"]) * g + d["blend"] * PAIR_EFFECT_MEASURED[0])
    plan = g - pair_removed - d["vaccine"]
    arrest = rng.uniform(0.52, 0.66, n)
    interaction = rng.uniform(0.0, 1.0, n)
    after_pair = np.maximum(g - pair_removed, 0.0)
    independent = after_pair * (1.0 - arrest)
    no_gain = np.minimum(after_pair, g * (1.0 - arrest))
    alt = interaction * independent + (1.0 - interaction) * no_gain - d["vaccine"]
    alt_holds = alt < 0
    var = float(np.var(alt_holds))
    share = {}
    for k, v in {"growth": g, "ic50": d["ic50"], "blend": d["blend"], "vaccine": d["vaccine"],
                 "low_dose_arrest": arrest, "how_the_two_combine": interaction}.items():
        edges = np.quantile(v, np.linspace(0, 1, 41))
        idx = np.clip(np.searchsorted(edges, v, side="right") - 1, 0, 39)
        share[k] = round(float(np.var([alt_holds[idx == i].mean() for i in range(40)])) / var, 3)
    q = np.quantile(g, [0.05, 0.25, 0.5, 0.75, 0.95])
    return {
        "growth_prior_quantiles_5_25_50_75_95": [round(float(x), 3) for x in q],
        "share_of_growth_prior_at_or_below_old_bar_0.055": round(float((g <= 0.055).mean()), 3),
        "plan_as_it_stood_holds": round(float((plan < 0).mean()), 3),
        "with_low_dose_chemo_added_holds": round(float(alt_holds.mean()), 3),
        "with_low_dose_chemo_if_fully_independent": round(float((independent - d["vaccine"] < 0).mean()), 3),
        "with_low_dose_chemo_if_no_added_benefit": round(float((no_gain - d["vaccine"] < 0).mean()), 3),
        "variance_share_alternative": share,
        "invisible_clone_net_per_day_median": {
            "plan": round(float(np.median(g - pair_removed)), 4),
            "alternative_independent": round(float(np.median(independent)), 4)},
    }
