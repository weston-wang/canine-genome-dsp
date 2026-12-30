from canine_dsp import hsa_horizon as h


def test_ten_years_of_the_holding_programme_fails_the_whole_course_limit():
    t = h.cumulative_toxicity(h.Schedule(9.7, 0, 8, 117, 10, True))
    assert not t["passes"] and t["axes"]["bladder"]["expected"] > h.BUDGET


def test_recommended_schedule_passes_every_axis():
    t = h.cumulative_toxicity(h.RECOMMENDED)
    assert t["passes"] and max(a["expected"] for a in t["axes"].values()) < 0.30


def test_simulation_can_clear_and_can_fail():
    r = h.simulate(h.RECOMMENDED, n=1500)
    assert 0.5 < r["tumour_died_out"] < 0.8
    short = h.simulate(h.Schedule(2, 0, 8, 0, 2.31), n=1500)
    assert short["tumour_died_out"] < r["tumour_died_out"]


def test_stored_record_names_the_open_corner_and_the_correction():
    assert "no other real agent" in h.STORED["open_corner"]
    assert h.STORED["programme_D_run_for_ten_years"]["free_of_relapse_in_this_simulation"] < 0.5


def test_corner_screen_finds_nothing_and_says_so():
    assert h.CORNER_VERDICT.startswith("Nothing real qualifies")
    assert len(h.CORNER_SCREEN) == 15
    assert not any(v.startswith("PASSES") for _, v, _ in h.CORNER_SCREEN)
    assert h.RECOMMENDED.checkpoint_months == 3 and not h.RECOMMENDED.lomustine_in_block


def test_oncolytic_virus_is_bounded_and_fails_the_corner():
    r = h.oncolytic_virus_bound(n=20000)
    assert r["toxicity"]["passes"] and r["chance_it_meets_that"] == 0.0
    assert 0.05 < r["extra_fraction_moved_to_long_term"]["median"] < 0.2
    assert not any("NO DEFENSIBLE" in v for _, v, _ in h.CORNER_SCREEN)
