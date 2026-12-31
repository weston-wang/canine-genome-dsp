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


def test_two_calibration_tests_fail_and_the_cause_is_narrowed_to_one_candidate():
    """Entry 10 blamed the cure fraction and was wrong: pi=0 is a fit that SUCCEEDED, since a pure
    exponential through stage I's one-year point predicts its published median almost exactly. The
    faulty input was the growth rate. Two tests still fail and the remaining candidate is named."""
    failing = ca.failing(n=8000)
    assert len(failing) == 2, [f["test"] for f in failing]
    assert all(("any progression" in f["test"]) or ("local recurrence" in f["test"])
               for f in failing)
    # the diagnosis entry 10 got wrong, asserted so it cannot be re-adopted
    for stage, at_one_year, median in (("stage I", 0.86, 1720), ("stage II", 0.76, 1181)):
        lam = -np.log(at_one_year) / 365.0
        pure = float(np.exp(-lam * median))
        assert abs(pure - 0.5) < 0.1, (
            f"{stage}: a pure exponential through its one-year point lands at {pure:.3f} against a "
            f"published 0.500, so the zero plateau is a fit that succeeded, not a default taken")


def test_the_horizon_is_part_of_the_arm():
    """The third kind of mismatch, found after stage and adjuvant. A lifetime state is not a
    two-year event, and every cohort here reports a two-year outcome."""
    anchor = ca.MEASURED[0]
    assert anchor["days"] == 730
    with pytest.raises(ca.ArmMismatch, match="two-year event"):
        ca._check_same_arm(anchor, None, False, 3650)
    # and the prediction is now time-bounded, so the growth rate reaches it
    short = ca.recurrence_predicted(stage="stage I", n=4000, treated=False,
                                    days=730)["predicted recurrence"]
    long = ca.recurrence_predicted(stage="stage I", n=4000, treated=False,
                                   days=3650)["predicted recurrence"]
    assert long > short, "a longer horizon must find more recurrences, or the clock is not wired in"


def test_the_difference_between_the_arms_is_now_reproduced():
    """Entry 9 called this failure structural -- 'the clearing half asks a binary question'. Half
    of it was the horizon: once recurrence is a timed event, a programme that delays detection
    registers."""
    t = [x for x in ca.tests(n=8000) if "DIFFERENCE" in x["test"]][0]
    assert t["inside"], f"model says {t['model says']:.3f}, needs {t['measured range']}"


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
    """The delivered kill is what a tuner would have reached for. It is untouched. The REQUIREMENT
    moved, and only because growth was made per stratum on its own evidence -- which made the
    verdict worse in four strata of five, so it is a correction and not a tune."""
    assert abs(cl.what_the_catalogue_supplies()["kappa delivered"] - 0.4800) < 0.01
    by_stage = cl.the_requirement_by_stage()
    assert by_stage["stage IIIB"]["kappa needed"] < 1.3301, (
        "stage IIIB is where the old single rate came from, so its requirement should be close to "
        "the old one")
    for stage in ("stage 0", "stage I", "stage II", "stage IIIA"):
        assert by_stage[stage]["kappa needed"] > 1.3301, (
            f"{stage}: the correction must make the requirement HARDER than the figure taken from "
            f"the fastest stratum, or the direction is wrong")
    assert by_stage["stage 0"]["how many times stronger the programme would have to be"] > 8.5


def test_the_burden_enters_from_both_ends_and_is_coupled():
    """ONE UNKNOWN ENTERING THE ARITHMETIC FROM BOTH ENDS, from the histiocyte line. The residual
    burden is the numerator of the requirement AND the term each stratum's growth rate is derived
    from, so drawing it twice independently gets the spread wrong. Coupled, kappa = 1 + B*T_med /
    ((lethal - B) * T) and the ln(10) cancels. Checked against the uncoupled form at both ends."""
    import math
    for stage in ("stage 0", "stage I", "stage II", "stage IIIA", "stage IIIB"):
        t_med = math.log(2.0) / ns.SURGERY_ALONE[stage].hazard_per_day
        for b in (3.0, 6.0, 9.0):
            want = 1.0 + b * t_med / ((11.25 - b) * 540.0)
            got = cl.requirement_with_the_burden_coupled(b, stage=stage)
            assert abs(got - want) < 1e-9, f"{stage} at 10^{b:.0f}"
    # the two forms must AGREE at the burden the growth rate was centred on, and diverge away from it
    centre = cl.requirement_with_the_burden_coupled(6.0, stage="stage I")
    assert abs(centre - cl.kill_required(6.0, stage="stage I")["kappa needed"]) < 0.01
    assert cl.requirement_with_the_burden_coupled(9.0, stage="stage I") > 2.0 * cl.kill_required(
        9.0, stage="stage I")["kappa needed"] * 0.9, "the high end must diverge, and upward"


def test_nothing_clears_anywhere_in_the_burden_band():
    """Report across the band, not at one end. The verdict must not depend on where in the burden
    prior the residual sits -- if it did, the headline would be a statement about that prior."""
    delivered = cl.what_the_catalogue_supplies()["kappa delivered"]
    for stage in ("stage 0", "stage I", "stage II", "stage IIIA", "stage IIIB"):
        easiest = cl.requirement_with_the_burden_coupled(3.0, stage=stage)
        assert easiest > delivered, (
            f"{stage}: clears at the most favourable corner of the band, so the headline would be "
            f"a statement about the burden prior rather than about the programme")


def test_earlier_detection_does_not_rescue_the_early_strata():
    """Wes's standing assumption is "assuming early detection", so it is computed, not assumed. Two
    logs of screening benefit is what the histiocyte line measured for its own surveillance."""
    r = cl.does_earlier_detection_rescue_the_early_strata()
    delivered = cl.what_the_catalogue_supplies()["kappa delivered"]
    assert r["screening is worth about two logs"]["to"] > delivered, (
        "if screening closed the gap the verdict would have to say so")
    assert r["screening is worth about two logs"]["to"] < r["screening is worth about two logs"][
        "from"], "screening must make the requirement easier, or the sign is wrong"


def test_no_credited_agent_shares_the_growth_bars_cohort():
    """When a growth bar's cohort also had an agent that is credited separately, the same effect is
    counted twice. The five bars come from chocteau2019; no agent's kill may cite it."""
    from canine_dsp import mammary_catalogue as cat
    bars = set()
    for k in LEDGER.keys():
        if k.startswith("nh.cancer_death_1y") or k.startswith("nh.median_css_days"):
            bars |= set(LEDGER.get(k, "the double-entry check").sources)
    assert bars, "the check must find the bars, or it passes vacuously"
    for a in cat.AGENTS:
        kk = getattr(a, "kill_key", None)
        if kk and kk in LEDGER.keys():
            shared = set(LEDGER.get(kk, "the double-entry check").sources) & bars
            assert not shared, (
                f"{a.key}: its kill and the growth bars both rest on {sorted(shared)}, so the "
                f"operation's or the drug's effect is counted on both sides")
