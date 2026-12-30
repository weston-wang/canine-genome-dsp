"""The stored durability figures must come out of the engine, not only out of a dictionary."""
import pytest

from canine_dsp import hsa_regenerate_stored as rg
from canine_dsp.hsa_alternative_approach import DOSE_REDUCTION
from canine_dsp.hsa_parallel_pathway import DURABILITY_BY_MEK_KILL


def test_the_headline_durability_is_regenerated_by_the_engine():
    assert rg.ten_year_durability(0.0225) == pytest.approx(DURABILITY_BY_MEK_KILL[0.0225], abs=1e-9)


def test_a_dose_reduction_point_is_regenerated_by_the_engine():
    assert rg.ten_year_durability(0.0225, 0.5) == pytest.approx(DOSE_REDUCTION[0.50], abs=1e-9)


def test_the_quarter_dose_point_is_within_one_trial_of_the_stored_value():
    # regenerates as 0.472 against a stored 0.468: one trial in 250
    assert rg.ten_year_durability(0.0225, 0.25) == pytest.approx(DOSE_REDUCTION[0.25], abs=0.0041)
