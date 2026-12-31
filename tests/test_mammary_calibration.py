"""The model against this disease's own measured results."""
from __future__ import annotations

import numpy as np
import pytest

from canine_dsp.mammary_evidence import LEDGER

from canine_dsp import mammary_calibration as ca
from canine_dsp import mammary_closure as cl
from canine_dsp import mammary_model as mm
from canine_dsp import mammary_net_survival as ns


def test_every_measured_result_is_read_as_the_range_its_denominator_supports():
    """Never as a point. Two events in 26 dogs support 1.6% to 22.5%, and a model judged against
    7.7% would be judged against a precision the count does not have."""
    for r in ca.ranges():
        lo, hi = r["range the count supports"]
        assert lo <= r["point"] <= hi
        assert hi > lo, "a count must produce an interval, not a point"
    wide = [r for r in ca.ranges() if r["dogs"] < 30][0]
    narrow = [r for r in ca.ranges() if r["dogs"] > 300][0]
    w = wide["range the count supports"]
    n_ = narrow["range the count supports"]
    assert (w[1] - w[0]) > (n_[1] - n_[0]), "a smaller denominator must give a wider range"


def test_the_two_halves_of_the_model_no_longer_contradict_each_other():
    """The survival half fits a cure fraction; the clearing half used to charge every dog a
    residual burden of at least a thousand cells, with no mass at zero. A dog cannot be both."""
    d = mm.draw_shared(np.random.default_rng(7), 6000)
    for stage in ("stage 0", "stage IIIB"):
        p = mm.burden_path(cl.RECORDED, "operated field", np.random.default_rng(7), d, (), stage)
        fitted = float(ns.SURGERY_ALONE[stage].cure_fraction)
        assert abs(p["share the operation already cured"] - fitted) < 0.03


def test_a_prediction_is_never_compared_with_a_measurement_from_another_arm():
    """The fault that made entry 9's first two tests pass on a coincidence. The guard raises."""
    anchor = [a for a in ca.MEASURED if a["adjuvant"]][0]
    with pytest.raises(ca.ArmMismatch, match="adjuvant"):
        ca._check_same_arm(anchor, None, adjuvant=False)
    stage_specific = {**anchor, "stage": "stage 0"}
    with pytest.raises(ca.ArmMismatch, match="stage-match"):
        ca._check_same_arm(stage_specific, "stage IIIB", adjuvant=True)


def test_a_mixed_anchor_is_met_by_a_prediction_mixed_over_the_same_strata():
    w = ca._stage_weights()
    assert abs(sum(w.values()) - 1.0) < 1e-9
    assert set(w) == set(ns.SURGERY_ALONE), "every stratum must carry a weight or the mix is wrong"
    # and the weights are measured, not invented
    for stage, key in ca.STAGE_PREVALENCE.items():
        assert LEDGER.get(f"prevalence.{key}", "test").grade == "MEASURED"


def test_three_calibration_tests_fail_and_the_cause_is_one_named_input():
    """Arm-matched, the model predicts 78% local recurrence against a measured 18-26%. It is left
    failing, with the cause named, because this line's rule is that a fix goes to the input that is
    wrong with the reason written down, or the failure stands. The cause is a cure fraction of
    zero in three strata -- the worst possible value of an unmeasured quantity, set because a
    two-parameter mixture would not fit, which is not evidence that the plateau is zero."""
    failing = ca.failing(n=6000)
    assert len(failing) == 3, [f["test"] for f in failing]
    assert all(f["model says"] > 0.5 or "DIFFERENCE" in f["test"] for f in failing)
    # the named cause, asserted rather than described
    zeros = [s for s in ns.SURGERY_ALONE if ns.SURGERY_ALONE[s].cure_fraction == 0.0]
    assert set(zeros) == {"stage I", "stage II", "stage IIIA"}
    w = ca._stage_weights()
    assert sum(w[s] for s in zeros) > 0.5, (
        "those strata carry more than half the predicted recurrence, which is why they are the "
        "cause rather than a contributor")


def test_the_comparator_curve_itself_is_correct_and_that_was_checked():
    """An error can understate STANDARD CARE, flattering nothing and so escaping every check that
    hunts for programme-flattering inputs. This line's whole stage argument is a comparison against
    surgery alone, so the comparator gets the same scrutiny as the programme."""
    for stage, at_one_year, median in (("stage I", 0.86, 1720), ("stage II", 0.76, 1181),
                                       ("stage IIIA", 0.45, 348)):
        c = ns.SURGERY_ALONE[stage]
        assert abs(float(c.cancer_survival(365)) - at_one_year) < 0.06
        hit = [t for t in range(1, 4000) if float(c.cancer_survival(t)) <= 0.5][:1]
        assert hit and abs(hit[0] - median) <= 2, (
            f"{stage}: the fitted curve must still reproduce its own published median")


def test_nothing_was_tuned_to_make_a_test_pass():
    """The shortfall is the quantity a tuner would have reached for. It must be untouched."""
    need = cl.kill_required()["kappa needed"]
    have = cl.what_the_catalogue_supplies()["kappa delivered"]
    assert abs(need - 1.3301) < 0.01 and abs(have - 0.4302) < 0.01, (
        "the calibration work must not have moved the arithmetic it was checking")
