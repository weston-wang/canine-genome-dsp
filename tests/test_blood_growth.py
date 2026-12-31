"""The growth bar has to be computed, and its inputs have to be read for what they are.

A growth bar multiplies into every margin, and this project has already shipped one as a bare
literal. These tests hold three things: the bar is derived from this disease's own canine
kinetics, the two kinds of range are read differently and that distinction CHANGES A NUMBER
(the project's own test of whether a caveat is live or decoration), and the fast corner that the
two inputs produce when drawn independently is reported and not used.
"""

import math

import pytest

from canine_dsp import blood_growth as G
from canine_dsp.blood_ledger import LEDGER, Kind, Role, Spread
from canine_dsp.core.blood_regimen import Compartment, Stratum


def test_the_bar_is_arithmetic_on_two_ledger_entries_and_nothing_else():
    for stratum in Stratum:
        expected = math.log(1.0 / LEDGER.entry(G.DEPTH).lo) / LEDGER.for_a_verdict(
            G.INTERVAL[stratum])
        assert G.reported_bar(stratum) == pytest.approx(expected)


def test_both_inputs_of_the_bar_come_from_this_disease_in_dogs():
    for key in {G.DEPTH, *G.INTERVAL.values()}:
        e = LEDGER.entry(key)
        assert e.role in (Role.REMISSION_DEPTH, Role.REGROWTH_INTERVAL)
        assert e.kind is not Kind.MEASURED or e.population.measured_here


def test_the_interval_the_verdict_uses_is_measured_in_dogs_with_this_disease():
    e = LEDGER.entry(G.INTERVAL[Stratum.B_ALL])
    assert e.kind is Kind.MEASURED and e.population.measured_here


def test_a_range_must_say_which_of_the_two_things_it_is():
    for key in LEDGER.keys():
        e = LEDGER.entry(key)
        assert (e.lo is None) == (e.spread is None), key


def test_the_distinction_between_the_two_kinds_of_range_changes_a_number():
    """Not 'is the caveat recorded' but 'does the caveat move the verdict'. Flip the myeloid
    interval to read as a spread between dogs and its bar falls by a factor of two and a half."""
    before = G.reported_bar(Stratum.AML)
    e = LEDGER.entry(G.INTERVAL[Stratum.AML])
    object.__setattr__(e, "spread", Spread.BETWEEN_INDIVIDUALS)
    try:
        after = G.reported_bar(Stratum.AML)
    finally:
        object.__setattr__(e, "spread", Spread.UNCERTAIN_CENTRE)
    assert after < before / 2
    assert G.reported_bar(Stratum.AML) == pytest.approx(before)


def test_the_myeloid_bar_is_not_softer_than_the_lymphoid_one():
    """The myeloid cohort's own upper anchor comes from a series mixing in the pre-malignant
    syndrome, so reading it at face value would hand every myeloid margin a slower bar than the
    lymphoid one for no reason in this disease."""
    assert G.reported_bar(Stratum.AML) == pytest.approx(G.reported_bar(Stratum.B_ALL))


def test_the_joint_fast_corner_is_reported_and_is_not_the_bar():
    for stratum in Stratum:
        corner = G.fast_corner_is_not_shown_to_be_occupiable(stratum)
        assert corner.unit == "hours"
        implied = math.log(2.0) / (corner.value / 24)
        if corner.excluded:
            assert corner.value < 24, "an excluded corner is faster than a cell can divide"
            assert G.reported_bar(stratum) < implied
        else:
            assert G.reported_bar(stratum) == pytest.approx(implied)


def test_the_lymphoid_corner_is_excluded_and_the_myeloid_one_does_not_arise():
    assert G.fast_corner_is_not_shown_to_be_occupiable(Stratum.B_ALL).excluded
    assert not G.fast_corner_is_not_shown_to_be_occupiable(Stratum.AML).excluded


def test_the_bar_rises_as_the_remission_deepens_and_falls_as_the_interval_lengthens():
    assert G.bar(1e-4, 56) > G.bar(1e-1, 56)
    assert G.bar(1e-3, 200) < G.bar(1e-3, 20)


def test_the_bar_refuses_impossible_inputs():
    for depth in (0.0, 1.0, -0.5, 2.0):
        with pytest.raises(ValueError):
            G.bar(depth, 56)
    with pytest.raises(ValueError):
        G.bar(1e-3, 0)


def test_the_reported_bar_is_the_unflattering_end_of_the_depth_prior():
    for stratum in Stratum:
        across = G.across_depth(stratum)
        assert G.reported_bar(stratum) == pytest.approx(max(across.values()))


def test_every_compartment_states_which_bar_it_takes():
    assert set(G.SITE_BAR) == set(Compartment)
    assert all("systemic" in v for v in G.SITE_BAR.values())


def test_the_cross_checks_are_checks_and_not_sources():
    """A cross-check may never be the thing the bar is computed from."""
    checks = G.cross_checks(Stratum.B_ALL)
    assert len(checks) >= 4
    assert all(c.what_it_shows for c in checks)
    doublings = next(c for c in checks if "untreated" in c.name)
    assert 0.3 < doublings.value < 5, "order one: these dogs die of marrow failure, not of bulk"
    allowed = next(c for c in checks if "ten-year remission allows" in c.name)
    assert allowed.value < 1.0, "a ten-year claim on this line is a claim about eradication"


def test_the_sanctuary_relapse_is_a_sensitivity_and_not_the_systemic_bar():
    slow = next(c for c in G.cross_checks(Stratum.T_ALL) if "nervous-system" in c.name)
    assert slow.value < G.reported_bar(Stratum.T_ALL) / 3


def test_the_growth_bar_is_harder_than_the_figures_the_other_lines_carry():
    """Carried as a characterisation, not as a target: the other lines' bars are 0.09 to 0.12 per
    day. This line derives its own and it is faster, so nothing here is inheriting theirs."""
    assert G.reported_bar(Stratum.B_ALL) > 0.12
