"""Monte Carlo over the joint space, and which unknown decides the answer.

Wes's standing rule for every line: a bounded unknown gets a stated prior and a sweep, never a bare statement
that something is unmeasured. The verdict stays the discrete route-by-site conjunction; this says how much of the
space that verdict survives, and names the input that moves it.

THE TWO COHORTS THIS LINE LEANS ON ARE SMALL, AND THEY ARE DIFFERENT COHORTS. The founder counts come from 49
high-grade dogs cut out completely with no drug after (14 of 20 of them died of the tumour), and the calibration
of every drug's depth comes from 12 high-grade dogs given the operation, vinblastine and a steroid (46% alive at
one year). Both are drawn here from their own posteriors, independently, because they are independent series.
"""

from __future__ import annotations

import math

from . import closure
from .evidence import fact, value


def _beta(rng, k, n, size):
    """Jeffreys posterior for a share, which is what every count in this line carries."""
    return rng.beta(k + 0.5, n - k + 0.5, size=size)


def joint(programme: dict, draws: int = 20000, seed: int = 20261231) -> dict:
    """Does the body close, across the space the evidence allows? Reported per compartment."""
    import numpy as np

    rng = np.random.default_rng(seed)

    # the founder counts, from their own cohorts
    f_body = fact("standard_care_tumour_death_high_grade_stage_one")
    f_bed = fact("local_recurrence_high_grade_stage_one")
    f_node = fact("nodal_relapse_high_grade_stage_one")
    n_body = -np.log(1.0 - np.clip(_beta(rng, f_body.k, f_body.n, draws), 0.0, 1.0 - 1e-9))
    n_bed = -np.log(1.0 - np.clip(_beta(rng, f_bed.k, f_bed.n, draws), 0.0, 1.0 - 1e-9))
    n_node = -np.log(1.0 - np.clip(_beta(rng, f_node.k, f_node.n, draws), 0.0, 1.0 - 1e-9))

    # the calibration cohort: 46% of twelve, carried as a count so it has a posterior of its own
    surv = fact("standard_care_one_year_survival_high_grade")
    k_surv = round(surv.value * surv.n)
    alive = np.clip(_beta(rng, k_surv, surv.n, draws), 1e-6, 1.0 - 1e-6)

    # the swept inputs
    bar = fact("durability_bar_chance_of_no_survivor").draw(rng, draws)
    q = rng.uniform(1.0, 3.0, size=draws)                      # additivity, 1 adds fully, 3 is nearly winner-takes-all
    cr = fact("logs_of_kill_for_a_complete_response").draw(rng, draws)
    pr = fact("logs_of_kill_for_a_partial_response").draw(rng, draws)

    # the modelled depth of this programme, before calibration, per compartment
    reach_body = closure._reaching(programme, "spleen", set())
    reach_bed = closure._reaching(programme, "surgical_bed", set())
    reach_node = closure._reaching(programme, "sentinel_node", set())

    def depth(reaching, compartment, cr_logs, pr_logs, scale, q_):
        by_class: dict = {}
        for a in reaching:
            dose = programme.get(a.key, 0.0)
            if a.key == "excision":
                k = dose * (value("burden_at_presentation_log10_cells")
                            - value("residual_burden_after_complete_excision_log10_cells"))
            elif a.treatment_class == "radiation":
                from .kinetics import radiation_log_kill_on_a_bed
                k = dose * radiation_log_kill_on_a_bed()["log_kill"]
            else:
                k = dose * a.log_kill(cr_logs=cr_logs, pr_logs=pr_logs) * scale
            k *= a.reach_fraction(compartment)
            by_class[a.treatment_class] = max(by_class.get(a.treatment_class, 0.0), k)
        if not by_class:
            return 0.0
        return sum(x ** q_ for x in by_class.values()) ** (1.0 / q_)

    closes_body = np.zeros(draws, dtype=bool)
    closes_bed = np.zeros(draws, dtype=bool)
    closes_node = np.zeros(draws, dtype=bool)
    scales = np.zeros(draws)
    for i in range(draws):
        # the calibration, redone inside the draw so it moves with the cohort it comes from
        modelled = depth(reach_body, "blood_borne", cr[i], pr[i], 1.0, 1.0)
        supported = -math.log10(max(-math.log(alive[i]) / max(n_body[i], 1e-9), 1e-12))
        scale = max(min(supported / modelled, 1.0), 0.0) if modelled > 0 else 1.0
        scales[i] = scale
        closes_body[i] = math.exp(-n_body[i] * 10.0 ** -depth(reach_body, "blood_borne", cr[i], pr[i], scale, q[i])) >= bar[i]
        closes_bed[i] = math.exp(-n_bed[i] * 10.0 ** -depth(reach_bed, "bed", cr[i], pr[i], scale, q[i])) >= bar[i]
        closes_node[i] = math.exp(-n_node[i] * 10.0 ** -depth(reach_node, "node", cr[i], pr[i], scale, q[i])) >= bar[i]

    def corr(x, y):
        x = np.asarray(x, dtype=float)
        y = np.asarray(y, dtype=float)
        if x.std() == 0 or y.std() == 0:
            return 0.0
        return float(np.corrcoef(x, y)[0, 1])

    return {"draws": draws,
            "share_body_closes": float(closes_body.mean()),
            "share_bed_closes": float(closes_bed.mean()),
            "share_node_closes": float(closes_node.mean()),
            "calibration_scale": {"median": float(np.median(scales)),
                                  "5th": float(np.percentile(scales, 5)),
                                  "95th": float(np.percentile(scales, 95))},
            "what_moves_the_body_verdict": {
                "founder count in the body": corr(n_body, closes_body),
                "survival in the calibration cohort": corr(alive, closes_body),
                "how the kills add": corr(q, closes_body),
                "the durability bar": corr(bar, closes_body),
                "what a complete response is worth": corr(cr, closes_body)},
            "reading": "The share is a statement about the inputs, never about a dog. The verdict is the "
                       "route-by-site table; this says how much of the evidence's own range that table survives."}
