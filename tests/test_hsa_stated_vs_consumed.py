"""Does the value a record states match the value the code consumes?

No wrong numbers here, which is the point: a citation check and a pointer test both pass on every
record below. These tests fail if a transformation stops being stated beside the figure it changes.
"""
import pathlib
import re

import pytest

from canine_dsp import hsa_horizon as H
from canine_dsp import hsa_stated_vs_consumed as sv

SRC = pathlib.Path(H.__file__).resolve().parent


def test_the_interaction_multiplier_really_does_move_the_quoted_loads():
    got = sv.synergy_contribution(n=8_000)
    axes = got["axes_where_the_multiplier_moves_the_load"]
    assert "immune" in axes and "marrow" in axes, axes
    immune = axes["immune"]
    assert immune["as_consumed"] > immune["from_the_trials_alone"], immune
    # the most-quoted figure on the line is materially above what the trials alone give
    assert immune["as_consumed"] / immune["from_the_trials_alone"] > 1.2, immune
    assert got["both_runs_pass_the_budget"], "the gate verdict must not depend on the multiplier"


def test_the_multiplier_is_stated_where_it_is_applied():
    """It was applied in two modules and described in neither."""
    for name in ("hsa_horizon.py", "hsa_toxicity.py"):
        text = (SRC / name).read_text()
        i = text.index("uniform(1.0, 2.0")
        near = text[max(0, i - 1200):i]
        assert "ASSUMPTION" in near or "assumption" in near, (
            f"{name}: the interaction factor is applied without being named as an assumption")
        assert "stated_vs_consumed" in near, f"{name}: no pointer to where it is quantified"


def test_the_activator_denominator_is_not_the_sources_own_course_and_says_so():
    got = sv.activator_denominator_effect(n=8_000)
    as_consumed = got["as consumed, 200 day-units"]
    from_source = got["the source's 36 weeks"]
    assert as_consumed > from_source, got
    events, exposure, _, source = H.LOADS[("macrophage activator", "inflammation")]
    assert exposure == 204 * 200
    assert "36-week" in source and "NOT THE" in source, (
        "the record must say that the exposure consumed is not the source's own course")
    assert "0.185" in source, "the record must give the figure the source's own course implies"


def test_the_brake_is_consumed_two_ways_and_every_consumer_says_so():
    horizon = (SRC / "hsa_horizon.py").read_text()
    i = horizon.index('p["brake"] = rng.uniform(0.52, 0.66')
    assert "Matsuyama" in horizon[max(0, i - 1200):i]
    assert "two ways" in horizon[max(0, i - 1200):i] or "consumed two ways" in horizon[:i][-1200:]

    optimize = (SRC / "hsa_optimize.py").read_text()
    j = optimize.index("BRAKE_ARREST = 0.59")
    assert "UNDISCOUNTED" in optimize[j:j + 600], (
        "hsa_optimize consumes the undiscounted midpoint while hsa_horizon sweeps it to zero; "
        "the constant must say so")

    rec = sv.THE_BRAKE_IS_CONSUMED_TWO_WAYS
    assert "dangerous shape" in rec["direction"], (
        "a kill consumed above what its evidence supports is the dangerous direction and must be "
        "labelled as such")
    assert "does_it_move_the_verdict" in rec


def test_the_flat_sweep_is_named_as_inert_and_the_code_path_is_given():
    rec = sv.THE_FLAT_SWEEP_THAT_IS_NOT_CONSUMED
    assert "NEVER CONSUMED" in rec["why_it_is_not_a_live_defect"]
    assert "lomustine_in_block" in rec["why_it_is_not_a_live_defect"], (
        "rule 11: name the code path, do not list it as an open gap")
    assert H.RECOMMENDED.lomustine_in_block is False, (
        "lomustine is back in the routine block, so its flat-swept marrow load is now live and "
        "must be derived rather than swept")


def test_the_check_names_the_transformations_that_are_clean():
    """An audit that reports only failures cannot be told from one that found nothing."""
    clean = sv.divergences()["transformations_that_ARE_stated_in_their_own_record"]
    for expected in ("probit on log dose", "1-(1-rate)^(days/28)", "1 - 1/ratio",
                     "overlap discount", "Beta posterior"):
        assert expected in clean, expected


def test_the_guard_would_catch_a_transformation_going_undeclared_again(tmp_path):
    fake = tmp_path / "hsa_fake.py"
    fake.write_text("x = rng.uniform(1.0, 2.0, n)\n")
    text = fake.read_text()
    i = text.index("uniform(1.0, 2.0")
    near = text[max(0, i - 1200):i]
    assert "assumption" not in near.lower(), "the guard's own premise is broken"
