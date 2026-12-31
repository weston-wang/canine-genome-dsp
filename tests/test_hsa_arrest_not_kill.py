"""The arrest-versus-kill relays, and the checks they left behind."""

import ast
import inspect
import pathlib

import pytest

from canine_dsp import hsa_arrest_not_kill as A
from canine_dsp import hsa_horizon as H


def test_no_handler_on_this_line_writes_a_substantive_value():
    found = A.handlers_write_no_substantive_value()
    assert found["count"] == A.HANDLER_CENSUS["count"]
    for handler in found["handlers"]:
        assert handler["where"] in A.HANDLER_CENSUS, (
            f"a new except-handler appeared at {handler['where']}: audit what it writes and "
            "declare it, because a caught failure may set a flag and never a parameter")
        assert A.HANDLER_CENSUS[handler["where"]]["substantive"] is False


def test_a_failed_solve_cannot_return_a_margin():
    """The latent form of the same fault, repaired: both optimisers must refuse `r.x`."""
    source = pathlib.Path(H.__file__).parent.joinpath("hsa_optimize.py").read_text()
    assert source.count("if not r.success:") == 2
    assert source.count("refusing to") == 2


def test_every_arm_has_a_harm_row():
    assert A.arms_all_have_a_harm_row()["passes"]


def test_the_kill_and_the_bar_come_from_one_draw():
    """Both sides of the net rate must use the same draw's growth rate."""
    source = inspect.getsource(H.simulate)
    assert "g = p[\"g\"]" in source
    for line in ("base = g * (1.0 - p[\"brake\"])",
                 "net_v, net_i = base - g * kill_v, base - g * m"):
        assert line in source, "the kill is no longer scaled by the same draw's growth rate"
    # and no second growth rate is drawn anywhere in the loop
    tree = ast.parse(source.lstrip())
    assigns = [ast.unparse(n.targets[0]) for n in ast.walk(tree) if isinstance(n, ast.Assign)]
    assert assigns.count("g") == 1


def test_the_collapse_is_a_cliff_at_zero_not_a_slope():
    s = A.EFFECT_KIND_SWEEP
    assert s[0.0] < 0.10                      # an arrest alone cannot clear anything
    assert s[0.25] > 0.45                     # one quarter a kill restores most of it
    assert s[1.00] - s[0.25] < s[0.25] - s[0.0]


def test_the_arrest_question_is_larger_than_the_additivity_question():
    out = A.audit()
    assert out["arrest_is_the_larger_question"]
    assert A.ADDITIVITY_IS_THE_SMALLER_QUESTION["winner-takes-all (mix 0)"] > 0.5, (
        "the closure does not depend on partial additivity: it survives winner-takes-all")


def test_both_readings_of_the_effect_kind_are_recorded_with_their_compartments():
    assays = A.THE_AGENT_S_OWN_ASSAYS
    assert "7529085" in assays["cytostatic reading (ARREST)"]["source"]
    assert "10850295" in assays["cytotoxic reading (KILL)"]["source"]
    assert "10632367" in assays["the_direction_that_cuts_the_other_way_and_is_not_hidden"]
    for key in ("cytostatic reading (ARREST)", "cytotoxic reading (KILL)"):
        assert assays[key]["effector_compartment"]


def test_the_bar_derivation_kind_is_stated_and_its_consequence_measured():
    k = A.WHICH_KIND_OF_BAR_DERIVATION
    assert k["so_the_derivation_is_the_mammary_kind"] is True
    assert k["corr_log_left_g"] == pytest.approx(-0.794, abs=1e-3)


def test_the_fourth_assumption_is_on_the_face_of_the_result():
    f = H.STORED["recommended"]["the_ten_year_figure_is_a_function_of_four_assumptions"]
    assert f["independent_assumptions"] == 4
    assert any("arrest" in key for key in f)


def test_the_comparator_reproduces_the_one_measured_far_end_point():
    t = A.THE_COMPARATOR_AT_THE_FAR_END["the_back_test"]
    assert 0.5 ** (365 / 86) == pytest.approx(t["predicted"], abs=5e-4)
    assert abs(t["measured"] - t["predicted"]) < 0.02
    assert "9728473" in t["source"]


def test_the_stratum_correction_is_recorded_against_my_own_finding():
    c = A.A_CORRECTION_TO_TONIGHT_S_OWN_FINDING
    assert "WRONG" in c["and_the_derivation_I_said_could_not_be_done_can_be"]
    assert "9728473" in c["what_the_comparator_search_turned_up"]


def test_the_arrest_sweep_is_qualified_in_the_same_module():
    q = A.WHY_THE_ARREST_SWEEP_OVERSTATES_ITS_CASE
    assert "artefact" in q["so_what_is_the_0_0342"]
    assert "d(lnN)/dt = g(1 - brake - kappa)" in q["this_line_IS_that_form"]


def test_the_cap_falls_out_of_the_span_attribution_rather_than_being_imposed():
    c = A.THE_CEILING_IS_THE_PART_THAT_BINDS
    assert "LENGTHENED SURVIVAL TIME" in c["which_derivation_this_line_s_decisive_input_comes_from"]
    assert "0.92" in c["so_the_cap_should_bind_and_here_is_why_it_binds_on_ONE_attribution_only"]
