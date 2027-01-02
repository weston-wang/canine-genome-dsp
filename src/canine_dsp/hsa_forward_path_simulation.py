"""Ten-year clone simulation for the forward path (programme D of hsa_toxicity).

The engine was built around the kinase pair. This maps the new path onto it and sweeps every
preset input that has no source instead of carrying it over.

MAPPING
  * no kinase drug, so no first-drug kill and no drug-resistance advantage for any clone;
  * low-dose oral chemotherapy = a proportional brake on every clone's growth, for the whole run;
  * vaccine = a kill on the four clones it can see, ramping from day 30, as a share of growth;
  * macrophage activator = a kill on ALL clones, including the vaccine-invisible one, carried in the
    engine's second-drug slot so it can be switched off after a stated number of days;
  * starting burden = tumour left at surgery over lethal burden, drawn JOINTLY with the growth rate
    (the same draw that produced the growth prior), not the engine's default 0.3.

SWEPT, because unsourced: seeding rate (x0.25-4), immune-escape seeding rate (x0.1-10),
pre-existing-clone probability (0.3-1.0). The vaccine-invisible clone gets no growth discount.

The toxicity gate is applied first: the programme is run only because hsa_toxicity passes it.
"""
from __future__ import annotations

from dataclasses import replace

import numpy as np

from .hsa_horizon import UNTREATED_MEDIAN_SURVIVAL_DAYS

from .hsa_horizon import LOG_RESIDUAL_RANGE as _LOG_RESIDUAL_RANGE

from . import hsa_scenarios as hs
from . import hsa_toxicity as tox
from .hsa_input_ledger import CLONES, conservative_model
from .mapk_resistance import run_monte_carlo_with_vaccine


def draw(n: int, seed: int = 31) -> dict:
    rng = np.random.default_rng(seed)
    keep = {k: np.empty(0) for k in ("growth", "burden", "detect", "one_cell")}
    while keep["growth"].size < n:
        days = rng.uniform(*UNTREATED_MEDIAN_SURVIVAL_DAYS, 4 * n)
        log_death = rng.uniform(10.0, 11.5, 4 * n)
        log_left = rng.uniform(*_LOG_RESIDUAL_RANGE, 4 * n)   # one definition, hsa_horizon
        g = (log_death - log_left) * np.log(10.0) / days
        ok = (g > 0) & (g <= 0.143)
        keep["growth"] = np.concatenate([keep["growth"], g[ok]])
        keep["burden"] = np.concatenate([keep["burden"], 10.0 ** (log_left - log_death)[ok]])
        keep["detect"] = np.concatenate([keep["detect"], 10.0 ** (9.0 - log_death)[ok]])
        keep["one_cell"] = np.concatenate([keep["one_cell"], 10.0 ** (-log_death)[ok]])
    d = {k: v[:n] for k, v in keep.items()}
    d["brake"] = rng.uniform(0.52, 0.66, n)
    d["vaccine"] = rng.uniform(0.42, 0.58, n) * rng.uniform(1.0, 1.3, n)
    d["mtp"] = np.clip(1.0 - np.exp(rng.normal(-0.80, 0.37, n)), 0.0, 0.95)
    d["mix"] = rng.uniform(0.0, 1.0, n)
    d["seeding"] = 10.0 ** rng.uniform(np.log10(0.25), np.log10(4.0), n)
    d["escape_seeding"] = 10.0 ** rng.uniform(-1.0, 1.0, n)
    d["preexisting"] = rng.uniform(0.3, 1.0, n)
    return d


def simulate(draws: int = 300, trials_per_draw: int = 2, activator_days: int | None = 56,
             with_activator: bool = True, seed: int = 31) -> dict:
    gate = tox.toxicity_gate(tox.PROGRAMMES[3 if with_activator else 2])
    if not gate["passes"]:
        raise RuntimeError("programme fails the toxicity gate; not simulated")
    d = draw(draws, seed)
    base, css, seeding = conservative_model()
    durable = np.zeros(draws)
    escaped_by_invisible = np.zeros(draws)
    clear_day = np.full(draws, np.nan)
    for i in range(draws):
        g = d["growth"][i]
        growth = np.full(5, g * (1.0 - d["brake"][i]))
        v, m = d["vaccine"][i] * g, (d["mtp"][i] * g if with_activator else 0.0)
        visible_extra = max(v, m) + d["mix"][i] * min(v, m) - v
        kill2 = np.array([visible_extra] * 4 + [m])
        model = replace(base, growth=growth, max_kill=np.zeros(5), ic50_nM_2=1e-6, max_kill_2=kill2)
        out = run_monte_carlo_with_vaccine(
            model, css, 3650, seeding * d["seeding"][i], hs.HSA_VACCINE_START_DAY,
            hs.HSA_VACCINE_RAMP_DAYS, float(v),
            hs.HSA_IMMUNE_ESCAPE_SEEDING_RATE * d["escape_seeding"][i], CLONES,
            trials=trials_per_draw, preexisting_prob=float(d["preexisting"][i]),
            initial_burden=float(d["burden"][i]),
            detection_floor_fraction=float(min(d["detect"][i], 0.5)),
            css_reference_2=1.0, exposure_scale_2=0.0,
            css_reference_2_duration_days=activator_days, seed=seed + i)
        durable[i] = 1 - out.progressed.mean()
        escaped_by_invisible[i] = np.mean([m_ == "immune_escape" for m_ in out.dominant_mechanism])
        total = out.trajectories.sum(axis=2).mean(axis=0)
        below = np.flatnonzero(total < d["one_cell"][i])
        if below.size:
            clear_day[i] = below[0]
    lo = d["growth"] <= np.median(d["growth"])
    return {
        "draws": draws, "trials_per_draw": trials_per_draw,
        "activator_days": activator_days if with_activator else 0,
        "ten_year_free_of_relapse": round(float(durable.mean()), 3),
        "by_growth_half": {"slower": round(float(durable[lo].mean()), 3),
                           "faster": round(float(durable[~lo].mean()), 3)},
        "relapse_through_vaccine_invisible_clone": round(float(escaped_by_invisible.mean()), 3),
        "share_reaching_under_one_cell": round(float(np.isfinite(clear_day).mean()), 3),
        "median_days_to_under_one_cell": (None if not np.isfinite(clear_day).any()
                                          else int(np.nanmedian(clear_day))),
    }


# SUPERSEDED the same day by hsa_horizon: these runs took the brake at full strength after
# doxorubicin (Matsuyama 2017 says otherwise) and ran the tablets for ten years, which fails the
# whole-course toxicity limit. Do not quote 0.978.
# Stored 2026-12-30 from simulate(draws=300, trials_per_draw=2, seed=31). About a minute each.
STORED = {
    "D, activator for 8 weeks as trialled": {"ten_year_free_of_relapse": 0.978, "slower_half": 0.983,
                                             "faster_half": 0.973, "under_one_cell": 0.113,
                                             "relapse_via_invisible_clone": 0.005},
    "D, activator effect sustained": {"ten_year_free_of_relapse": 0.995, "slower_half": 0.997,
                                      "faster_half": 0.993, "under_one_cell": 0.72,
                                      "median_days_to_under_one_cell": 516},
    "C, no activator": {"ten_year_free_of_relapse": 0.973, "slower_half": 0.980,
                        "faster_half": 0.967, "under_one_cell": 0.123},
}

WHAT_THE_RUN_EXPOSES = {
    "held_not_cleared": "with the activator given for 8 weeks the tumour falls below one cell "
                        "within ten years in only 11% of cases. In the rest it is held and "
                        "shrinking slowly, so the low-dose brake has to keep running.",
    "ten_years_of_the_brake": "the toxicity gate passes per year (bladder 0.10, marrow 0.05). Run "
                              "for ten years the same hazard cumulates to about 0.57 for a serious "
                              "bladder event and 0.34 for marrow. Survivable events, but the "
                              "regimen was trialled for six months.",
    "engine_limit": "the engine cannot stop the brake part-way, so 'stop after N years' is not "
                    "simulated; and it has no extinction, so a cleared tumour is read off the "
                    "trajectory, not enforced.",
}
