from canine_dsp import hsa_forward_path_simulation as f


def test_a_small_run_of_the_forward_path_is_mostly_relapse_free_at_ten_years():
    r = f.simulate(draws=16, trials_per_draw=1)
    assert r["ten_year_free_of_relapse"] >= 0.85
    assert r["activator_days"] == 56


def test_stored_results_say_held_not_cleared():
    s = f.STORED["D, activator for 8 weeks as trialled"]
    assert s["ten_year_free_of_relapse"] > 0.95 and s["under_one_cell"] < 0.2
    assert "0.57" in f.WHAT_THE_RUN_EXPOSES["ten_years_of_the_brake"]
