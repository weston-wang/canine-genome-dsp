from canine_dsp import hsa_marrow_graft as G


def test_the_graft_is_scored_not_prohibited():
    assert G.OBTAINABLE["autologous"].startswith("YES")
    assert "not on a prohibition" in G.THE_VERDICT["result"]


def test_the_conditioning_dose_is_shallow_in_this_tumour():
    d = G.conditioning_depth()
    assert d["10 Gy as two 5 Gy fractions"] < 1.0
    assert d["10 Gy as one fraction (extrapolated to twice the measured dose)"] < 2.0


def test_the_depth_delivered_closes_no_stratum_and_six_logs_would():
    r = G.what_depth_each_stratum_needs(n=3000)["activator_72_weeks"]
    assert r[1.58]["slow"] < 0.2 and r[1.58]["band"] < 1.0
    assert r[6.0]["band"] == 1.0 and r[6.0]["slow"] > 0.9
    assert r[0.8]["band"] > r[0.0]["band"]            # it does help; it does not close


def test_the_default_simulation_is_unchanged_by_the_pulse_argument():
    from canine_dsp import hsa_horizon as H
    a = H.simulate(H.RECOMMENDED, n=1500, seed=5)["tumour_died_out"]
    b = H.simulate(H.RECOMMENDED, n=1500, seed=5, pulse=None)["tumour_died_out"]
    assert a == b


def test_procedure_mortality_is_a_posterior_and_never_zero():
    m = G.mortality(n=20_000)
    assert 0.10 < m["posterior_mean"] < 0.20
