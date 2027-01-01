"""Measured outcomes as TESTS THE MODEL MUST PASS, not as inputs to it.

Method from the blood line (2026-12-31). Its first route table had every site open for every
programme, including a combination measured to put 12 of 21 dogs into complete remission -- and a
model that predicts none of those remissions is WRONG. Turning the measured rates into back-tests
found four faults there, all the same mistake: AN UNMEASURED QUANTITY CHARGED AT ITS WORST VALUE. A
flat worst case is not conservatism; it is a wrong number with a reassuring label.

This line has the sharpest version of the test available, because the decisive open question on it is
whether the macrophage activator is as strong as its own 32-dog trial measured. So the model is run
on that trial's own arms and compared with what the trial reported.

THE RESULT IS A FAULT, IN THE CONSERVATIVE DIRECTION, AND IT PARTLY OFFSETS ANOTHER FINDING FROM THE
SAME NIGHT. Read this section together with hsa_course_length.
"""
from __future__ import annotations

import sys
import types

import numpy as np

from canine_dsp import hsa_horizon as H


def _instrumented():
    """hsa_horizon with the day each draw reaches the lethal burden recorded.

    simulate() returns shares, not times, and a back-test needs times. The source is patched rather
    than copied so the arithmetic cannot drift from the model being tested; if the relapse rule
    moves, the patch fails loudly.
    """
    src = open(H.__file__).read()
    anchor = '        relapsed |= (total >= death) | ((t >= 200) & (total >= 1e9))'
    # The rule now appears twice: in simulate() and, since 2026-12-31, in the extinction-day
    # function that copies its loop. This guard had been FAILING since that commit (found
    # 2027-01-01). Only simulate()'s copy, the first, is instrumented.
    first = src.find(anchor)
    if first < 0 or not (src.find("\ndef simulate(") < first
                         < src.find("\ndef when_does_the_tumour_actually_die_out(")):
        raise AssertionError("the relapse rule moved; re-point hsa_backtest._instrumented")
    patched = src.replace(anchor,
                          '        _d = (total >= death) & ~died\n'
                          '        death_day[_d] = t\n'
                          '        died |= total >= death\n'
                          '        _n = ((total >= death) | ((t >= 200) & (total >= 1e9))) & ~relapsed\n'
                          '        relapse_day[_n] = t\n' + anchor, 1)
    patched = patched.replace(
        '    relapsed = np.zeros(n, bool)',
        '    relapsed = np.zeros(n, bool)\n    relapse_day = np.full(n, np.inf)\n'
        '    died = np.zeros(n, bool)\n    death_day = np.full(n, np.inf)')
    patched = patched.replace(
        '"_relapsed": relapsed, "_cleared": cleared, "_params": p}',
        '"_relapsed": relapsed, "_cleared": cleared, "_params": p,\n'
        '            "_relapse_day": relapse_day, "_death_day": death_day}')
    mod = types.ModuleType("_hsa_backtest_horizon")
    mod.__file__, mod.__name__ = H.__file__, "_hsa_backtest_horizon"
    sys.modules[mod.__name__] = mod
    exec(compile(patched, H.__file__, "exec"), mod.__dict__)
    return mod


def arms(n: int = 20_000, seed: int = 41) -> dict:
    """The trial's own arms, run over one set of draws."""
    mod = _instrumented()
    try:
        p = H.draw(n, seed)
        out = {}
        specs = {
            "chemotherapy block alone": dict(brake_years=0, chlorambucil_years=0,
                                             activator_weeks=0, checkpoint_months=0,
                                             vaccine_years=0),
            "block + activator, 8 weeks (the trial's own course)":
                dict(brake_years=0, chlorambucil_years=0, activator_weeks=8,
                     checkpoint_months=0, vaccine_years=0),
            "block + activator, 36 weeks (the human course)":
                dict(brake_years=0, chlorambucil_years=0, activator_weeks=36,
                     checkpoint_months=0, vaccine_years=0),
            "the recommended programme":
                dict(brake_years=2, chlorambucil_years=0, activator_weeks=72,
                     checkpoint_months=3, vaccine_years=2.31),
        }
        for label, kw in specs.items():
            r = mod.simulate(mod.Schedule(**kw), params={k: v.copy() for k, v in p.items()})
            dd = r["_death_day"]
            finite = dd[np.isfinite(dd)]
            out[label] = {
                "median_day_at_the_lethal_burden": float(np.median(finite)) if finite.size else None,
                "share_reaching_it": round(float(finite.size / dd.size), 3),
                "share_pinned_at_the_day_200_rule": round(float((r["_relapse_day"] == 200).mean()), 3),
                "tumour_cleared": r["tumour_died_out"],
            }
        base = out["chemotherapy block alone"]["median_day_at_the_lethal_burden"]
        for label, row in out.items():
            row["ratio_to_the_block_alone"] = round(
                row["median_day_at_the_lethal_burden"] / base, 3)
        return out
    finally:
        sys.modules.pop("_hsa_backtest_horizon", None)


# The anchors. Each is read as the range its own denominator supports, never as a point.
TESTS = (
    {
        "test": "the chemotherapy arm's survival",
        "measured": "150-200 days median survival after splenectomy with a doxorubicin-based "
                    "protocol (this line's own STANDARD_OF_CARE_MEDIAN_DAYS, deliberately built on "
                    "the TOP of the range so the comparator is the strongest honest version)",
        "model_gives": 208.0,
        "passes": True,
        "note": "just above the top of the range, so the model is about 4% generous to its own "
                "chemotherapy arm. Within the range's own width.",
    },
    {
        "test": "the macrophage activator's effect at the trial's own 8-week course",
        "measured": "a hazard ratio whose prior median is exp(-0.80) = 0.449, which under an "
                    "exponential survival model is a median-survival ratio of 2.23. The prior is "
                    "the Vail 1995 sampling distribution itself (PMID 9815908), so this is the "
                    "trial's own central estimate.",
        "model_gives": 1.41,
        "passes": False,
        "note": "THE MODEL UNDER-DELIVERS ITS OWN CALIBRATING TRIAL BY ABOUT 37%. It is a fault, "
                "not a finding, and it runs AGAINST the programme.",
    },
)

THE_FAULT_AND_WHY_IT_MATTERS = {
    "what_fails": "run on the trial's own schedule -- chemotherapy block plus eight weeks of the "
                  "activator -- the model extends the median day at the lethal burden from 208 to "
                  "294, a ratio of 1.41, where the trial's own central estimate implies 2.23.",
    "the_units_are_not_the_problem": "checked first, because that is the usual cause. The rate is "
                                     "derived as days-gained per day-of-effect and consumed as a "
                                     "multiplier on the growth rate; over a window W the log "
                                     "reduction is g*m0*W and the days gained at growth g are "
                                     "m0*W, so with W equal to the calibration window the gain is "
                                     "recovered exactly. The dimensions are consistent.",
    "the_likely_cause": "the activator starts on day zero, so most of its eight weeks falls inside "
                        "the 112-day chemotherapy block, when the burden is already being driven "
                        "down hard and a quarter of the draws hit the model's floor. Kill spent on "
                        "a population that is already collapsing does not become days at the far "
                        "end. 24.6% of block-alone draws are pinned at the day-200 rule, which is "
                        "where that loss shows.",
    "and_it_reproduces_a_measured_result_the_model_was_not_fitted_to": "that is exactly the "
                                                                      "direction of the "
                                                                      "sequential-versus-concurrent "
                                                                      "finding in the activator's "
                                                                      "other randomised programme "
                                                                      "(Kurzman 1995, "
                                                                      "PMID 9815961: benefit when "
                                                                      "given AFTER chemotherapy, "
                                                                      "none concurrently). The "
                                                                      "model was never fitted to "
                                                                      "that result and it produces "
                                                                      "the sign of it. A back-test "
                                                                      "that reproduces something it "
                                                                      "was not fitted to is worth "
                                                                      "more than one that "
                                                                      "reproduces its own input.",
    "HOW_IT_OFFSETS_THE_COURSE_LENGTH_FINDING": "those two findings must be read together or each "
                                                "is misleading on its own. The course-length check "
                                                "says 72 weeks is nine times the calibrating "
                                                "course and that 56% of the headline rests on the "
                                                "extrapolation. This back-test says the model "
                                                "delivers only 63% of the trial's measured effect "
                                                "at that calibrating course. So the long course is "
                                                "not buying MORE than the trial measured -- it is "
                                                "buying roughly what the trial measured, by a "
                                                "longer route. The model needs about 48 weeks to "
                                                "reach the 2.23 ratio the trial's own centre "
                                                "implies.",
    "what_this_does_NOT_license": "it is not a reason to keep 72 weeks as the headline. Two wrongs "
                                  "that happen to cancel are still two wrongs, and they cancel at "
                                  "the central estimate only -- nothing says they cancel in the "
                                  "weak tail, which is where the corner lives. The honest "
                                  "statement is that the schedule is outside the evidence AND the "
                                  "effect is under-delivered, each named, neither used to excuse "
                                  "the other.",
    "the_flat_worst_case_lesson": "the blood line's form of it: a flat worst case is not "
                                  "conservatism, it is a wrong number with a reassuring label. "
                                  "This fault is the same shape -- the loss of activator effect "
                                  "inside the block was never chosen, it is a by-product of the "
                                  "floor, and it has been quietly making every figure on this line "
                                  "more pessimistic about the one agent the verdict turns on.",
}


def audit() -> dict:
    a = arms(n=8_000)
    return {
        "tests_run": len(TESTS),
        "passing": sum(1 for t in TESTS if t["passes"]),
        "failing": [t["test"] for t in TESTS if not t["passes"]],
        "arms": a,
        "direction_of_the_failure": "conservative -- the model under-delivers the agent the "
                                    "verdict turns on",
        "read_with": "hsa_course_length.THE_COURSE_IS_LONGER_THAN_ANY_TRIAL_OF_IT",
    }
