"""Every enumerated route, not only the ten in the margin model."""

from canine_dsp.core import full_ledger as fl
from canine_dsp.core.catalogue import LEPTOMENINGEAL, PARENCHYMA


def test_the_margin_holds_through_moderate_resistance_but_not_to_the_reachable_ceiling():
    """REVERSED on 2026-12-31 and this is the point of the change.

    The row used to close out to 20x because marizomib's brain access was read off paxalisib's
    Kp,uu range at its midpoint, 0.655. Marizomib's own reported figure is about 0.30, and
    `brain_access` now centres a prior there, pinned by two independent anchors. At that median the
    row OPENS. Nothing else in the ledger moves.
    """
    for fold in (1, 4):
        assert fl.margin_with_potency_penalty(fold, PARENCHYMA) > 0, fold
        assert fl.margin_with_potency_penalty(fold, LEPTOMENINGEAL) > 0, fold
    assert fl.margin_with_potency_penalty(20, PARENCHYMA) < 0
    assert fl.margin_with_potency_penalty(20, LEPTOMENINGEAL) < 0


def test_the_row_closes_only_above_a_brain_access_the_evidence_does_not_reach():
    """It still asymptotes; the asymptote is just below zero rather than just above it."""
    from canine_dsp.core import brain_access as ba
    assert fl.margin_with_potency_penalty(20, PARENCHYMA, ba.WHAT_THE_OLD_CODE_USED) > 0
    assert fl.margin_with_potency_penalty(20, PARENCHYMA, ba.median()) < 0
    far = fl.margin_with_potency_penalty(100.0, PARENCHYMA)
    assert far < fl.margin_with_potency_penalty(20.0, PARENCHYMA)
    assert far > -0.05   # asymptotes rather than falling away


def test_every_ledger_row_states_its_kind_and_its_basis():
    for r in fl.ledger():
        assert r.kind in {"COMPUTED", "COMPUTED HERE", "INAPPLICABLE", "CONDITIONAL",
                          "NOT A MARGIN"}
        assert len(r.basis) > 40, r.name


def test_two_rows_remain_open_and_the_tubulin_row_is_one_of_them():
    s = fl.summary()
    assert s["still_open"] == ["tubulin-side resistance to the induction backbone",
                               "second primary of a DIFFERENT genotype from the first"]


def test_inapplicable_is_not_reported_as_closed():
    for r in fl.ledger():
        if r.kind == "INAPPLICABLE":
            assert r.verdict == "NOT OPEN"


def test_the_two_gated_rows_are_gated_on_the_same_single_test():
    assert len(fl.summary()["gated_on_one_test"]) == 2
    assert "immunohistochemical stain" in fl.WHAT_THE_MTAP_STAIN_GATES["the test"]


def test_the_stain_does_not_gate_the_main_programme():
    assert "without the reserve" in fl.WHAT_THE_MTAP_STAIN_GATES["what it does NOT gate"]
