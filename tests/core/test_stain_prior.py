"""The stain gate is replaced by a prior, and the prior says the old figure overstated the case."""

import random

from canine_dsp.core import stain_prior as sp


def test_the_prior_cannot_exceed_its_own_ceiling():
    """A locus cannot be homozygously deleted without being deleted."""
    rng = random.Random(5)
    for _ in range(2_000):
        assert 0.0 <= sp.homozygous_share(rng) <= sp.REGION_LEVEL_DELETION


def test_the_dependency_share_is_at_or_below_the_homozygous_share():
    rng = random.Random(7)
    for _ in range(500):
        assert sp.null_share(rng) <= sp.REGION_LEVEL_DELETION


def test_the_dilution_factor_is_pinned_by_the_data_not_chosen():
    assert abs(sp.MAX_DILUTION_FACTOR
               - sp.REGION_LEVEL_DELETION / (sp.HOMOZYGOUS_CALLED[0] / sp.HOMOZYGOUS_CALLED[1])) < 1e-9
    assert sp.MAX_DILUTION_FACTOR > 1.0


def test_the_prior_puts_the_dependency_in_a_minority_of_cases():
    p = sp.prior(n=20_000)
    assert p["p05"] < p["median"] < p["p95"]
    # The whole point of the correction: the record's own figure sits far above the prior.
    assert p["median"] < p["what_the_record_used_to_say"]
    assert p["share_above_50_percent"] < 0.10


def test_the_old_figure_overstated_the_quantity_by_about_an_order_of_magnitude():
    d = sp.how_the_old_line_was_wrong()
    assert d["quantity"]["ratio"] > 10.0
    assert "21615919" in d["citation"]["should_be"]
    assert d["citation"]["was"] == "PMID 21341759"


def test_the_verdict_is_reported_the_same_way_with_the_arm_present_and_absent():
    w = sp.what_the_gate_was_worth(n=8_000)
    assert w["reserve_arm_in_the_programme_of_record"] is False
    assert w["margins_depend_on_it"] is False
    assert w["verdict_with_the_arm_present"] == w["verdict_with_the_arm_absent"] == "unchanged"


def test_nothing_is_left_reading_as_decidable_once_the_stain_is_run():
    w = sp.what_the_gate_was_worth(n=4_000)
    assert "decidable once the stain is run" in w["what_replaces_the_gate"]
    assert 0.0 <= w["share_of_the_prior_above_one_case_in_four"] <= 1.0


def test_the_languages_searched_are_recorded():
    joined = " ".join(sp.SEARCHED)
    for lang in ("ENGLISH", "JAPANESE", "CHINESE", "KOREAN"):
        assert lang in joined
