from canine_dsp import hsa_objective as J


def test_the_margin_solver_gives_a_time_buying_agent_zero_dose():
    r = J.the_margin_solver_cannot_see_a_time_buying_agent()
    assert r["dose_given_to_the_time_buying_agent"] < 1e-3
    assert abs(r["margin_with_it_offered"] - r["margin_without_it"]) < 1e-3
    assert len(set(r["margin_by_activator_weeks"].values())) == 1     # blind past 540 days


def test_the_clearing_objective_prefers_the_longest_course_the_gate_allows():
    rows = J.reach_zero_inside_the_limits(n=3000)
    ok = [r for r in rows if r["toxicity_passes"]]
    best = min(ok, key=lambda r: r["every_dog_clears_above_growth"])
    assert best["activator_weeks"] == max(r["activator_weeks"] for r in ok)
    assert any(not r["toxicity_passes"] for r in rows)                # the gate bites
    base = next(r for r in ok if r["activator_weeks"] == 72 and r["brake_years"] == 2)
    assert best["every_dog_clears_above_growth"] < base["every_dog_clears_above_growth"]


def test_the_stored_recommendation_is_not_silently_changed():
    from canine_dsp import hsa_horizon as H
    assert H.RECOMMENDED.activator_weeks == 72
    assert "not_wired_in_and_why" in J.WHAT_THE_CLEARING_OBJECTIVE_RECOMMENDS
