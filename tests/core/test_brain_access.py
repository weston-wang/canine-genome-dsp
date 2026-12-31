"""The transfer prior that replaced a borrowed brain-access figure."""

import random

from canine_dsp.core import brain_access as ba
from canine_dsp.core import full_ledger as fl
from canine_dsp.core.catalogue import PARENCHYMA


def test_the_median_is_pinned_by_the_anchors_rather_than_chosen():
    """Both anchors sit at about 0.30 and the log-uniform median lands on them."""
    for v in ba.ANCHORS.values():
        assert abs(ba.median() - v) < 0.02
    assert ba.RANGE[0] < min(ba.ANCHORS.values()) < max(ba.ANCHORS.values()) < ba.RANGE[1]


def test_the_old_figure_was_above_the_whole_evidence_base():
    assert ba.WHAT_THE_OLD_CODE_USED > max(ba.ANCHORS.values()) * 2


def test_draws_stay_inside_the_physical_ceiling():
    rng = random.Random(3)
    for _ in range(2000):
        v = ba.draw(rng)
        assert ba.RANGE[0] <= v <= ba.RANGE[1]


def test_the_hardest_row_turns_over_inside_the_prior():
    """It is not open everywhere and not closed everywhere: that is why it needs a sweep."""
    assert fl.margin_with_potency_penalty(20, PARENCHYMA, ba.RANGE[1]) > 0
    assert fl.margin_with_potency_penalty(20, PARENCHYMA, ba.RANGE[0]) < 0
    assert fl.margin_with_potency_penalty(20, PARENCHYMA, ba.median()) < 0


def test_the_correction_records_what_was_NOT_wrong_as_well():
    """The CSF-to-parenchyma factor is a different transfer and is deliberately kept."""
    assert "NOT_wrong" in " ".join(ba.THE_CORRECTION)
    assert "CSF-to-parenchyma" in ba.THE_CORRECTION["what_was_NOT_wrong"]
