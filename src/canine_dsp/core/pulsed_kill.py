"""A rate model for a drug that acts IRREVERSIBLY IN PULSES, which the Emax model does not fit.

WHY THIS EXISTS

Section 0d scored a proteasome inhibitor with `ln(1 + C/IC50) / assay_days`. That formula assumes
a reversible drug held at a steady concentration: effect tracks concentration, and removing the
drug removes the effect. An irreversible inhibitor given as a brief infusion breaks both halves.
Its plasma concentration is gone within hours while its effect persists until the target is
REMADE, so what matters is not concentration but how much target is occupied, and for how long.

THE MODEL

Three steps, each with its own uncertainty.

  1. OCCUPANCY AFTER A DOSE. One infusion knocks out a fraction of the target. Measured in brain
     tissue of non-human primates: more than 30% of baseline chymotrypsin-like activity
     (PMID 26681765). Swept from 0.30 to 0.60, since only a lower bound is reported.

  2. RECOVERY BETWEEN DOSES. Occupancy decays as the cell makes new target:
     occupancy(t) = peak x 2^(-t / half_life). No half-life for proteasome resynthesis could be
     sourced from this container, so it is SWEPT from 0.5 to 3 days rather than asserted.

  3. AVERAGE OCCUPANCY OVER THE CYCLE, then kill. Kill is taken as proportional to the
     time-averaged occupancy, scaled so that the drug's own cytotoxic assay is reproduced: at its
     IC50 it halves viability over the assay, which is a rate of ln(2) / assay_days at whatever
     occupancy the IC50 produced. That reference occupancy is not measured either, so it is swept
     from 0.3 to 0.8. Proportionality is a judgement; the true relation may be steeper.

     THE DIVISOR IS assay_days AND IT IS LOAD-BEARING, so it is stated here rather than left in
     the constant: the cytotoxic source read viability by MTT and by intracellular ATP at 24 AND
     48 hours and tabulates one IC50 per line (PMID 39204194), so the model sweeps the divisor
     over BOTH timepoints, 1.0 to 2.0 days. It had no record of any kind until 2026-12-31, which
     is how a factor of two sat in the kill rate with nothing saying where it came from.

WHAT THIS CHANGES

It makes the SCHEDULE a variable rather than an assumption. The trial's weekly infusions are
tested against denser ones, and the comparison is the point: with a target that regrows in about
a day, a weekly pulse spends most of the cycle at nearly full target activity.
"""

from __future__ import annotations

import math
import random

PEAK_OCCUPANCY = (0.30, 0.60)
RECOVERY_HALF_LIFE_DAYS = (0.5, 3.0)
REFERENCE_OCCUPANCY_AT_IC50 = (0.3, 0.8)
#: The assay length the IC50 is read over, which divides the kill rate. SOURCED, not assumed:
#: viability was measured at 24 and 48 hours in both lines and one IC50 is tabulated per line
#: (PMID 39204194), so both timepoints are swept rather than one being picked.
CYTOTOXIC_ASSAY_DAYS = (1.0, 2.0)

#: Dosing day patterns within a 28-day cycle.
SCHEDULES = {
    "weekly, as given in the trial": (0, 7, 14),
    "weekly, every week of the cycle": (0, 7, 14, 21),
    "twice weekly": tuple(d for w in range(4) for d in (7 * w, 7 * w + 3)),
    "every other day": tuple(range(0, 28, 2)),
    "daily": tuple(range(28)),
}


def average_occupancy(days_dosed, peak: float, half_life: float, cycle_days: int = 28,
                      steps_per_day: int = 8) -> float:
    """Mean occupancy over one cycle. Occupancy adds at each dose and cannot exceed 1."""
    total = 0.0
    n = cycle_days * steps_per_day
    occ = 0.0
    dose_steps = {int(d * steps_per_day) for d in days_dosed}
    decay = 2 ** (-1.0 / (half_life * steps_per_day))
    for i in range(n):
        if i in dose_steps:
            occ = occ + peak * (1.0 - occ)      # a dose takes a share of what is still free
        total += occ
        occ *= decay
    return total / n


def kill_rate(days_dosed, peak: float, half_life: float, reference_occupancy: float,
              assay_days: float) -> float:
    """Per-day kill from the time-averaged occupancy, scaled to the drug's own cytotoxic assay."""
    occ = average_occupancy(days_dosed, peak, half_life)
    return math.log(2.0) / assay_days * (occ / reference_occupancy)


def draw_kill_rate(schedule: str, rng: random.Random) -> float:
    return kill_rate(SCHEDULES[schedule],
                     rng.uniform(*PEAK_OCCUPANCY),
                     rng.uniform(*RECOVERY_HALF_LIFE_DAYS),
                     rng.uniform(*REFERENCE_OCCUPANCY_AT_IC50),
                     rng.uniform(*CYTOTOXIC_ASSAY_DAYS))


def schedule_table(n: int = 20_000, seed: int = 20261230) -> dict:
    """Kill rate by schedule, with the three unmeasured quantities swept."""
    out = {}
    for name in SCHEDULES:
        rng = random.Random(seed)
        ks = sorted(draw_kill_rate(name, rng) for _ in range(n))
        q = lambda f: round(ks[int(f * len(ks))], 3)  # noqa: E731
        out[name] = {"doses_per_28_days": len(SCHEDULES[name]),
                     "mean_occupancy_at_mid_priors": round(average_occupancy(
                         SCHEDULES[name], 0.45, 1.75), 3),
                     "kill_per_day": {"p05": q(0.05), "median": q(0.5), "p95": q(0.95)},
                     "share_of_draws_above_0.054": round(sum(k > 0.054 for k in ks) / len(ks), 3),
                     "share_of_draws_above_0.12": round(sum(k > 0.12 for k in ks) / len(ks), 3)}
    return out


WHAT_THIS_DOES_NOT_FIX = (
    "Kill is taken as proportional to average occupancy. A threshold relation, where nothing dies "
    "until occupancy passes some level, would make dense dosing matter even more and sparse "
    "dosing worth even less.",
    "Toxicity is charged at the trial's weekly schedule. A denser schedule would raise the "
    "neurological load, and by how much is not known, so any denser schedule here is a "
    "calculation and not a proposal.",
    "Occupancy in brain comes from one primate study reporting a lower bound, in normal brain "
    "rather than tumour.",
)
