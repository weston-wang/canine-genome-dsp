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
