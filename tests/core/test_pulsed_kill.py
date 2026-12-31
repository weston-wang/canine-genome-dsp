"""The rate model for an irreversible, pulsed drug."""

import random

from canine_dsp.core import pulsed_kill as pk


def test_occupancy_rises_with_dose_density():
    occ = [pk.average_occupancy(pk.SCHEDULES[s], 0.45, 1.75) for s in
           ("weekly, as given in the trial", "twice weekly", "every other day", "daily")]
    assert occ == sorted(occ)
    assert 0.0 < occ[0] < occ[-1] < 1.0


def test_occupancy_falls_as_the_target_regrows_faster():
    fast = pk.average_occupancy(pk.SCHEDULES["twice weekly"], 0.45, 0.5)
    slow = pk.average_occupancy(pk.SCHEDULES["twice weekly"], 0.45, 3.0)
    assert fast < slow


def test_every_unmeasured_quantity_is_a_range_not_a_point():
    for rng_ in (pk.PEAK_OCCUPANCY, pk.RECOVERY_HALF_LIFE_DAYS,
                 pk.REFERENCE_OCCUPANCY_AT_IC50, pk.CYTOTOXIC_ASSAY_DAYS):
        assert rng_[0] < rng_[1]


def test_the_trial_schedule_does_NOT_clear_the_required_rate():
    """This test asserted the opposite until 2026-12-31, and the opposite was an artifact.

    It read `0.5 < share_above_0.054 < 1.0` because the recovery half-life was swept from 0.5 to 3
    days with no source. It is measured at 1.9 to 4.0 hours (PMID 38619391), and on the trial's own
    schedule the drug clears the required rate in well under a tenth of draws. The assertion is
    kept and inverted rather than deleted, so the correction cannot be quietly undone.
    """
    t = pk.schedule_table(n=3000)["weekly, as given in the trial"]
    assert t["share_of_draws_above_0.054"] < 0.15
    assert t["kill_per_day"]["p05"] < t["kill_per_day"]["median"] < t["kill_per_day"]["p95"]


def test_draw_is_reproducible():
    a = pk.draw_kill_rate("twice weekly", random.Random(5))
    b = pk.draw_kill_rate("twice weekly", random.Random(5))
    assert a == b
