"""Why no access ratio belongs on the marizomib kill term."""

import random

from canine_dsp.core import brain_access as ba
from canine_dsp.core import full_ledger as fl
from canine_dsp.core import independent_mechanism as im
from canine_dsp.core import pulsed_kill as pk
from canine_dsp.core.catalogue import GROWTH_PER_DAY, LEPTOMENINGEAL, PARENCHYMA


def test_the_kill_term_is_built_from_an_occupancy_measured_in_brain():
    """THE WHOLE ARGUMENT. If this stops being true, the discount has to come back."""
    assert ba.OCCUPANCY_IS_ALREADY_BRAIN_REFERENCED
    assert "Measured in brain" in pk.__doc__ and "non-human primates" in pk.__doc__
    assert pk.PEAK_OCCUPANCY[0] == 0.30


def test_the_two_thirty_percent_figures_are_one_paper_not_two_anchors():
    """The error in the previous answer, kept visible so it is not made again."""
    assert im.MARIZOMIB_BRAIN_TO_BLOOD == pk.PEAK_OCCUPANCY[0]
    assert ba.THE_PAPER_BEHIND_BOTH_THIRTY_PERCENT_FIGURES == "PMID 26681765"
    assert "same paper" in ba.THE_CORRECTION["my_own_error"].lower()


def test_the_borrowed_range_belonged_to_a_different_agent_and_a_different_question():
    assert ba.THE_RANGE_IT_WAS_BORROWED_FROM == (0.31, 1.0)
    assert "paxalisib" in ba.THE_AGENT_THAT_RANGE_WAS_BUILT_FOR
    assert ba.WHAT_THE_OLD_CODE_USED == sum(ba.THE_RANGE_IT_WAS_BORROWED_FROM) / 2


def test_the_transfer_factor_is_bounded_above_for_a_reason_not_by_convention():
    """Normal brain is the conservative compartment: tumour vasculature is leakier."""
    assert ba.SPECIES_AND_TUMOUR_TRANSFER[1] == 1.0
    assert ba.central() == 1.0
    rng = random.Random(4)
    for _ in range(1000):
        assert 0.5 <= ba.transfer(rng) <= 1.0


def test_removing_the_double_charge_raises_every_margin_and_closes_the_hardest_row():
    for site in (PARENCHYMA, LEPTOMENINGEAL):
        for fold in (1, 4, 10, 20, 40, 100):
            now = fl.margin_with_potency_penalty(fold, site)
            then = fl.margin_with_potency_penalty(fold, site, ba.WHAT_THE_OLD_CODE_USED)
            assert now > then, (site, fold)
    # The second half of this test asserted `now > 0` at every fold. That part was removed on
    # 2026-12-31: it was true only because the proteasome inhibitor's kill rested on an unsourced
    # recovery half-life of 0.5 to 3 days, now measured at 1.9 to 4.0 hours (PMID 38619391). The
    # double charge was still real and removing it still raises every margin, which is what this
    # test is for; whether the raised margin clears zero is `full_ledger`'s question, not this
    # module's.


def test_it_asymptotes_BELOW_zero_once_the_recovery_rate_is_measured():
    """Asserted `0 < far` and `far > 0.9 x the growth bar` until 2026-12-31.

    Both followed from the second mechanism's kill rate, which rested on a recovery half-life that
    had never been sourced. Measured, that kill falls about fivefold and the asymptote lands below
    the bar: the brain programme alone does NOT carry an unbounded resistance fold. It still
    asymptotes rather than falling away, which is the structural point this test was written for.
    """
    far = fl.margin_with_potency_penalty(100.0, PARENCHYMA)
    assert far < fl.margin_with_potency_penalty(20.0, PARENCHYMA)
    assert far > -GROWTH_PER_DAY, "it must approach a floor, not fall through it"
