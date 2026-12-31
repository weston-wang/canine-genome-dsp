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

import numpy as np

from . import closure, harm, mortality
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


def sweep_the_dominant_unknown(programme: dict, draws: int = 4000, seed: int = 20261231) -> dict:
    """The one input the net-survival verdict rests on, swept over its own stated prior.

    THE INNATE ARM CARRIES THE RESULT, and its depth is derived from a comparator that is a PRIOR, not a
    measurement: no matched arm for metastasis-free survival on palliative radiation alone in canine appendicular
    osteosarcoma was findable, so the comparator is carried as 2-15% with its range stated. That range moves the
    innate kill from about 0.44 to about 0.75 logs, and the whole programme's pass depends on where in it the truth
    sits. Reporting a verdict without sweeping it would be reporting one draw of the deciding input.
    """
    f = fact("metastasis_free_six_months_on_radiation_alone")
    lo, hi = f.lo, f.hi
    treated = value("metastasis_free_six_months_radiation_and_natural_killer_cells")
    # EVERY ZERO-COUNT DEATH RATE IN THE PROGRAMME, not just one. Charging each at its own 90th percentile charges
    # their tails together: with two agents that is near the joint 99th, priced as if it were the 90th, so a
    # programme is penalised for the NUMBER of small denominators it carries rather than for its risk. The sweep
    # draws them independently, which is the only reading of "no death in ten dogs and none in thirteen" that does
    # not assume both unlucky at once.
    deaths = {h.fact_name: fact(h.fact_name) for h in harm._LEDGER
              if h.organ == "life" and h.owner == "treatment" and h.agent in closure._episodes(programme)}
    rng = np.random.default_rng(seed)
    passes = 0
    worsts = []
    drawn_comparator, drawn_death, passed, mortalities = [], [], [], []
    original = closure._SCALE_CACHE.get("innate")
    for _ in range(draws):
        comparator = float(rng.uniform(lo, hi))
        # THE SECOND UNKNOWN, AND SINCE 2026-12-31 THE DECIDING ONE: no death was attributed to the transfer in
        # ten dogs, which is a posterior and not a zero. Drawn from the same Jeffreys posterior the ledger reads
        # its quantile from, so the sweep and the point estimate cannot disagree about what the evidence is.
        drawn = {k: float(rng.beta(f.k + 0.5, f.n - f.k + 0.5)) for k, f in deaths.items()}
        logs = math.log10(-math.log(comparator) / -math.log(treated))
        closure._SCALE_CACHE["innate"] = logs
        o = closure.objective(programme)
        net = mortality.across_the_comparators(programme, cleared=o[2], swap=drawn)
        worsts.append(o[2])
        drawn_comparator.append(comparator)
        rate = max(drawn.values()) if drawn else 0.0
        drawn_death.append(rate)
        mortalities.append(mortality.net_survival(
            programme, swap=drawn)["whole_course_treatment_mortality"])
        passed.append(1.0 if net["passes_everywhere"] else 0.0)
        if net["passes_everywhere"]:
            passes += 1
    if original is None:
        closure._SCALE_CACHE.pop("innate", None)
    else:
        closure._SCALE_CACHE["innate"] = original
    # WHICH UNKNOWN DOMINATES, answered by how much each one separates a passing draw from a failing one rather
    # than asserted. A point-biserial correlation on each input against the pass flag.
    dominance = {}
    if 0 < passes < draws:
        for name, xs in (("comparator for radiation alone", drawn_comparator),
                         ("the largest treatment-death rate drawn", drawn_death)):
            dominance[name] = round(float(abs(np.corrcoef(np.array(xs), np.array(passed))[0, 1])), 4)
    # WHAT THE POINT ESTIMATE IS DOING, measured rather than argued: the share of the joint space in which the
    # programme's treatment mortality is as high as the figure the ledger reports.
    stated = mortality.net_survival(programme)["whole_course_treatment_mortality"]
    m = np.array(mortalities)
    worsts.sort()
    return {"prior": "%s to %s" % (lo, hi), "draws": draws,
            "zero_count_death_rates_swept": {k: "%s of %s" % (f.k, f.n) for k, f in deaths.items()},
            "treatment_mortality_the_ledger_reports": round(float(stated), 4),
            "treatment_mortality_median_of_the_joint_space": round(float(np.median(m)), 4),
            "share_of_the_space_at_or_above_the_reported_mortality": round(float((m >= stated).mean()), 4),
            "dominant_unknown": max(dominance, key=dominance.get) if dominance else None,
            "how_much_each_unknown_separates_a_pass": dominance,
            "share_passing_every_gate": round(passes / draws, 4),
            "worst_cell_5th": round(worsts[int(0.05 * draws)], 4),
            "worst_cell_median": round(worsts[draws // 2], 4),
            "worst_cell_95th": round(worsts[int(0.95 * draws) - 1], 4),
            "what_this_says": "The share is a statement about THIS INPUT, never about a dog. The verdict is the "
                              "route-by-site table at the central estimate; this says how much of the comparator's "
                              "stated range leaves that table standing."}


def the_programme_level_chance_constraint(programme: dict, draws: int = 600, seed: int = 20261231) -> dict:
    """The quantile the convention actually names, against the one the gate computes.

    WHY THESE DIFFER, and it is arithmetic rather than judgement. `chance_constraint_quantile` is 0.90 and it names
    a confidence about THE PROGRAMME. The gate reads each death charge at the 90th percentile of that charge's OWN
    posterior and then combines them, and two independent 90th percentiles do not make a joint 90th percentile --
    they make something stricter. With this programme's two zero-count death charges the reported figure lands
    around the 93rd to 94th percentile of the joint space, so the mortality gate has been running roughly three
    points harsher than the convention says, on every horizon, since the charges were first priced.

    THE PRECISION HERE IS WORSE THAN A SINGLE RUN SUGGESTS, AND AN EARLIER VERSION OF THIS DOCSTRING OVERSTATED IT.
    Every figure below is a Monte Carlo estimate of a tail quantile, and the tail is where a sample is thinnest.
    Measured across seeds at 2,000 draws and once at 8,000: the gate's own figure sits at the 92.6th, 92.9th,
    94.1st and 93.6th percentile; the convention's joint 90th comes out at 0.1835 to 0.1908; the difference runs
    0.0237 to 0.0310 against a per-charge figure of 0.2145 that does not move at all, being arithmetic. So the
    honest statement is "about three points", never a tenth of a point, and a reader quoting one run's 93.8 or
    94.1 is quoting sampling noise. THIS IS WHY THE TESTS ASSERT A DIRECTION AND A BOUND RATHER THAN A VALUE: the
    gate exceeds the convention, the difference is positive, and it is smaller than the shortfall it would have to
    cover. All three survive the spread; no stated value does.

    THIS CORRECTION RUNS FOR THE PROGRAMME, which is the reason to be careful with it rather than pleased by it. A
    sibling line put the point sharply: an over-conservative input is as wrong as a flattering one and far less
    likely to be challenged, because nobody audits a number that makes the answer harder. Every other correction on
    this line tonight has run the other way, and that asymmetry is itself a signal.

    BOTH FIGURES ARE REPORTED AND NEITHER REPLACES THE OTHER. The per-charge figure is what a reader who audits one
    charge at a time will reconstruct; the joint figure is what the stated convention means. The gate is not
    silently moved here, because which one it should use is a modelling decision and not a bug fix.
    """
    from . import closure, harm, mortality
    from .evidence import fact, value
    level = value("chance_constraint_quantile")
    eps = closure._episodes(programme)
    deaths = {h.fact_name: fact(h.fact_name) for h in harm._LEDGER
              if h.organ == "life" and h.owner == "treatment" and h.agent in eps}
    per_charge = mortality.net_survival(programme)["whole_course_treatment_mortality"]
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(draws):
        drawn = {k: float(rng.beta(f.k + 0.5, f.n - f.k + 0.5)) for k, f in deaths.items()}
        out.append(mortality.net_survival(programme, swap=drawn)["whole_course_treatment_mortality"])
    a = np.array(out)
    return {
        "charges_drawn_together": sorted(deaths),
        "convention": level,
        "what_the_gate_computes_per_charge": round(float(per_charge), 4),
        "what_the_convention_names_jointly": round(float(np.quantile(a, level)), 4),
        "joint_median": round(float(np.median(a)), 4),
        "where_the_gate_s_figure_sits_jointly": round(float((a <= per_charge).mean()), 4),
        "the_gate_is_stricter_than_the_convention_by": round(
            float(per_charge - np.quantile(a, level)), 4),
        "reading": ("Each charge read at its own %.0fth percentile gives %.4f, which is about the %.0fth percentile "
                    "of the joint space; the convention's %.0fth percentile of that space is %.4f. The difference is "
                    "%.4f and it runs FOR the programme. Both are reported; the gate is not moved here, because "
                    "which one it should use is a modelling decision."
                    % (100 * level, per_charge, 100 * (a <= per_charge).mean(), 100 * level,
                       np.quantile(a, level), per_charge - np.quantile(a, level))),
    }
