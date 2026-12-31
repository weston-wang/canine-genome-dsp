"""Every enumerated route, not only the ten in the margin model."""

from canine_dsp.core import full_ledger as fl
from canine_dsp.core.catalogue import LEPTOMENINGEAL, PARENCHYMA


def test_the_margin_survives_the_whole_reachable_resistance_range():
    """Restored on 2026-12-31 after tracing the branch history, and now with MORE headroom.

    It briefly read as open, because an access ratio borrowed from another agent was being applied
    to a kill rate already built from an occupancy MEASURED IN BRAIN. That charged the barrier twice
    and had been understating this agent since commit fb154e9. See core/brain_access.py.
    """
    for fold in (1, 4, 10, 20, 40, 100):
        assert fl.margin_with_potency_penalty(fold, PARENCHYMA) > 0, fold
        assert fl.margin_with_potency_penalty(fold, LEPTOMENINGEAL) > 0, fold


def test_the_margin_asymptotes_rather_than_crossing_because_a_second_mechanism_carries_it():
    far = fl.margin_with_potency_penalty(100.0, PARENCHYMA)
    assert far > 0
    assert far < fl.margin_with_potency_penalty(20.0, PARENCHYMA)


def test_every_ledger_row_states_its_kind_and_its_basis():
    for r in fl.ledger():
        assert r.kind in {"COMPUTED", "COMPUTED HERE", "INAPPLICABLE", "CONDITIONAL",
                          "NOT A MARGIN"}
        assert len(r.basis) > 40, r.name


def test_only_the_second_primary_remains_open():
    s = fl.summary()
    assert s["still_open"] == ["second primary of a DIFFERENT genotype from the first"]


def test_inapplicable_is_not_reported_as_closed():
    for r in fl.ledger():
        if r.kind == "INAPPLICABLE":
            assert r.verdict == "NOT OPEN"


def test_the_two_gated_rows_are_gated_on_the_same_single_test():
    assert len(fl.summary()["conditional_on_a_prior_not_a_test"]) == 2
    # Wes banned test gates: no row may defer to an assay being run.
    assert not any(r.verdict == "GATED" for r in fl.ledger())
    assert "immunohistochemical stain" in fl.WHAT_THE_MTAP_STAIN_GATES["the test"]


def test_the_stain_does_not_gate_the_main_programme():
    assert "without the reserve" in fl.WHAT_THE_MTAP_STAIN_GATES["what it does NOT gate"]
