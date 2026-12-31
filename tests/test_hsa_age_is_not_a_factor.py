from canine_dsp import hsa_age_is_not_a_factor as A
from canine_dsp import hsa_escape_audit as E
from canine_dsp import hsa_horizon_and_guards as G


def test_every_barred_row_is_actually_struck_in_the_module_it_names():
    assert "ROUTE_11" in " ".join(A.barred_rows())
    assert "SUPERSEDED" in E.ROUTE_11_THE_DOG_RUNS_OUT_OF_LIFE
    assert any("SUPERSEDED" in k for k in G.THE_HORIZON_IS_NOT_A_LIVE_ASSUMPTION)


def test_the_survivability_constraints_are_not_struck():
    """The therapy still cannot kill the patient; that is not an age argument."""
    rows = [v for v in A.THE_AUDIT.values()]
    assert any(v.get("verdict") == A.STANDS_AS_A_SURVIVABILITY_CONSTRAINT for v in rows)
    from canine_dsp import hsa_horizon as H
    r = H.can_this_budget_price_a_ten_year_course(n=4_000)
    assert r["the_budget_answers_differently"]


def test_the_reported_consequence_is_kept_and_its_barred_use_is_written_down():
    from canine_dsp import hsa_cause_deleted_lifespan as L
    assert "BARRED" in L.__doc__
    assert "may NOT feed back into the search" in L.__doc__
    assert L.cause_deleted_gain(n=20_000)["the_median_shift"] > 0


def test_the_one_remaining_age_derived_input_is_named_not_hidden():
    row = A.THE_AUDIT["hsa_horizon.draw p['immune_competence']"]
    assert row["verdict"] == A.KEPT_AS_A_MECHANISM
    assert "BETTER" in row["why_it_is_not_what_Wes_barred"]
    assert "FLATTERS US IS EXACTLY THE TERM TO" in row["DELIBERATELY KEPT, NOT AN OVERSIGHT"]
    assert "what_striking_it_would_cost" in row


def test_the_guard_census_records_the_four_tests_that_enforced_the_barred_reasoning():
    g = A.THE_GUARDS_WERE_ENFORCING_THE_BARRED_REASONING
    assert len(g["what_they_asserted"]) == 4
    assert "GREP THE GUARDS" in g["the_reusable_rule"]


def test_no_guard_asserts_the_goal_is_easier_any_more():
    import pathlib
    t = pathlib.Path(__file__).parent / "test_hsa_escape_audit.py"
    src = t.read_text()
    assert 'assert "EASIER" in does' not in src
    assert "test_the_route_is_superseded_and_no_guard_asserts_the_goal_is_easier" in src


def test_the_1_9_years_is_the_per_killed_dog_quantity_not_the_population_one():
    from canine_dsp import hsa_cause_deleted_lifespan as L
    r = L.cause_deleted_gain(n=40_000)
    assert r["median_years_returned_per_dog_it_would_have_killed"] > r[
        "mean_years_returned_per_DOG_in_the_breed"]
    assert 1.5 < r["median_years_returned_per_dog_it_would_have_killed"] < 3.0
