"""Regenerate stored Monte Carlo figures from the engine, so they are outputs and not typed-in numbers.

Added 2026-12-30 after the reference check. `hsa_parallel_pathway.DURABILITY_BY_MEK_KILL` and
`hsa_alternative_approach.DOSE_REDUCTION` had no generator anywhere in the repository; the calls
below reproduce them (250 trials, seed 7, ten-year horizon, corrected IC50, measured vaccine kill
0.030/day, trametinib 16.25 nM against an 11 nM combination IC50, central pre-existing probability).

NOT regenerated here: `hsa_route8_alternatives.CLOSURE_BY_WHAT_THEY_ALREADY_GET` (the 0.830 figure).
No call that reproduces it has been found, so it remains a stored result of a past run.
"""
from __future__ import annotations

from dataclasses import replace

import numpy as np

from . import hsa_scenarios as hs
from .hsa_gap_stack import corrected_ic50
from .hsa_parallel_pathway import TRAMETINIB_STEADY_STATE_nM, with_mek_inhibitor
from .mapk_resistance import run_monte_carlo_with_vaccine

VACCINE_MEASURED = 0.03
HORIZON_DAYS = 3650
CLONES = ["sensitive", "pi3k_akt_feedback_reactivation", "mapk_crosstalk_bypass",
          "target_site_mutation", "immune_escape"]


def ten_year_durability(mek_kill: float, dose_fraction: float = 1.0, trials: int = 250,
                        seed: int = 7) -> float:
    """Fraction of simulated dogs with no regrowth at ten years."""
    m5, css, seeding, _ = hs.hsa_vaccine_followon_scenarios(
        vaccine_max_kill_values=[VACCINE_MEASURED])[VACCINE_MEASURED]
    model = replace(m5, ic50_nM=corrected_ic50(m5.ic50_nM[0]))
    css2 = None
    if mek_kill:
        model = with_mek_inhibitor(model, np.full(5, mek_kill), ic50_nM_2=11.0)
        css2 = TRAMETINIB_STEADY_STATE_nM * dose_fraction
    out = run_monte_carlo_with_vaccine(
        model, css, HORIZON_DAYS, seeding, hs.HSA_VACCINE_START_DAY, hs.HSA_VACCINE_RAMP_DAYS,
        VACCINE_MEASURED, hs.HSA_IMMUNE_ESCAPE_SEEDING_RATE, CLONES, trials=trials,
        preexisting_prob=hs._PREEXISTING_PROB_CENTRAL, css_reference_2=css2, seed=seed)
    return float(1 - out.progressed.mean())


def durability_by_mek_kill() -> dict[float, float]:
    return {k: round(ten_year_durability(k), 3) for k in (0.0, 0.01, 0.0225, 0.03, 0.04)}


def dose_reduction() -> dict[float, float]:
    return {f: round(ten_year_durability(0.0225, f), 3) for f in (1.0, 0.75, 0.5, 0.25)}


if __name__ == "__main__":
    print("DURABILITY_BY_MEK_KILL", durability_by_mek_kill())
    print("DOSE_REDUCTION", dose_reduction())
