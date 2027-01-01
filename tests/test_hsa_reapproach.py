import numpy as np

from canine_dsp import hsa_horizon as H
from canine_dsp import hsa_reapproach as R


def test_new_simulate_arguments_change_nothing_by_default():
    a = H.simulate(H.RECOMMENDED, n=600, seed=3)["_cleared"]
    b = H.simulate(H.RECOMMENDED, n=600, seed=3, birth_rate=None, pulses=(), immune_scale=None)["_cleared"]
    assert (a == b).all()


def test_the_kill_set_is_the_programmes_own_set():
    assert R.the_kill_set_is_the_programmes_own_set()["same"]
    zero = [k for k, v in R.MODALITIES.items() if v.startswith(("ZERO", "NOT"))]
    assert all("ON PURPOSE" in R.MODALITIES[k] or "Assessed" in R.MODALITIES[k] for k in zero)


def test_every_window_says_what_ends_it():
    for w, rec in R.WHAT_ENDS_EACH_WINDOW.items():
        assert rec["ended_by"] and isinstance(rec["bounds_the_drug_in_the_dog"], bool), w
    assert not R.WHAT_ENDS_EACH_WINDOW["macrophage activator, 72 weeks"]["bounds_the_drug_in_the_dog"]


def test_the_activator_ceiling_moves_with_the_denominator_and_is_restored():
    before = H.LOADS[("macrophage activator", "inflammation")]
    c = R.activator_ceiling()
    assert H.LOADS[("macrophage activator", "inflammation")] == before
    assert c[104]["as consumed (204 x 200)"] > c[104]["source's own course (204 x 252)"]
    assert c[140]["source's own course (204 x 252)"] <= c["limit"] < c[140]["as consumed (204 x 200)"]


def test_the_slow_stratum_is_open_only_under_full_growth_scaling():
    s = R.scaling(n=3000, weeks=(72,))[72]
    assert s[1.0]["slow"] < 0.05 and s[1.0]["fast"] > 0.98
    assert s[0.5]["slow"] > 0.95 and s[0.5]["fast"] > 0.98
    assert s[0.0]["fast"] > 0.98            # the fast stratum does not reopen


def test_recorded_programme_is_not_changed_by_this_module():
    assert H.RECOMMENDED.activator_weeks == 72


def test_forward_radioligand_is_a_prior_not_a_closure():
    a = R.alpha_radioligand(n=50_000)
    assert 0.2 < a["share_of_prior_closing_the_band"] < 0.7
    assert a["share_of_prior_closing_the_slow_stratum"] < a["share_of_prior_closing_the_band"]


def test_the_36_weeks_is_a_protocol_duration_and_the_course_is_swept():
    assert "PROTOCOL" in R.WHAT_ENDS_THE_36_WEEKS["category"]
    assert R.WHAT_ENDS_THE_36_WEEKS["is_it_the_agents_own_mechanism"].startswith("YES")
    t = np.ones((len(R.WEEKS), len(R.PHIS), 3)); t[:, -1, 0] = 0.0
    j = R.joint_sweep(t, n=20_000)
    assert j["band"]["share_of_joint_prior_where_every_dog_clears"] == 1.0
    assert j["slow"]["share_of_joint_prior_where_every_dog_clears"] < 1.0
    assert "NOT decided" in j["what_the_window_decides"]["brain deposit"]


def test_the_anthracycline_block_counts_toward_no_closure():
    d = R.anthracycline_block_depth(n=5000)
    assert d["logs_removed_over_the_block_median"] < 0
    assert "no closure" in d["grade"]
