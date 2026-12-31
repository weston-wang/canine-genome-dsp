"""Deriving a reduced-dose event rate instead of sweeping it flat."""

import pytest

from canine_dsp.core import derived_rates as dr


def test_the_probit_reproduces_the_reference_rate_at_the_reference_dose():
    assert dr.rate_at_dose(0.267, 1.0, 1.3) == pytest.approx(0.267, abs=1e-9)


def test_halving_the_dose_lowers_the_rate_and_a_steeper_slope_lowers_it_further():
    shallow = dr.rate_at_dose(0.267, 0.5, 0.5)
    steep = dr.rate_at_dose(0.267, 0.5, 2.0)
    assert steep < shallow < 0.267


def test_a_rejected_dose_ratio_is_not_silently_accepted():
    with pytest.raises(ValueError):
        dr.rate_at_dose(0.267, 0.0, 1.0)
    with pytest.raises(ValueError):
        dr.rate_at_dose(0.0, 0.5, 1.0)


def test_the_derived_median_is_well_below_the_flat_sweep_for_the_halved_dose():
    s = dr.MEBENDAZOLE_LIVER.summary(n=4000)
    assert s["derived_median"] < s["flat_sweep_mean"] / 2


def test_the_class_assumption_takes_no_dose_reduction_credit():
    assert dr.RGN3067_MARROW_CLASS.dose_ratio == 1.0
    assert "CLASS ASSUMPTION" in dr.RGN3067_MARROW_CLASS.source


def test_a_load_carries_rates_not_loads_so_the_conversion_is_applied_once():
    ld = dr.MEBENDAZOLE_LIVER.loads(n=2000)
    assert 0.0 < ld.low < ld.high < 1.0


def test_deriving_no_longer_lifts_that_programme_because_both_its_rates_are_derived_now():
    """It used to lift it, when the marrow row beside the liver row was still swept flat from zero.

    On 2026-12-31 that marrow row was derived too, at the microtubule class MTD rate, because a flat
    sweep from zero was charging the agent with no marrow data LESS than the agent with data. Both
    rows now come through the same probit, so the two arms of this comparison coincide.
    """
    r = dr.regate("kill phase, today, lower mebendazole dose", n=2000)
    assert r["survivable_with_derived_rates"] >= r["survivable_with_flat_sweeps"]


def test_deriving_sinks_the_programme_whose_rate_is_only_a_class_assumption():
    r = dr.regate("kill phase, forward-looking", n=2000)
    assert r["survivable_with_derived_rates"] < 0.2
    assert next(iter(r["what_binds_now"])) == "myelosuppression"


def test_both_gates_improve_for_the_best_programme():
    assert (dr.best_programme_joint(n=2500)["closes_and_survivable"]
            > dr.best_programme_joint(n=2500, derived=False)["closes_and_survivable"])
