"""Every enumerated route, not only the ten in the margin model."""

from canine_dsp.core import full_ledger as fl
from canine_dsp.core.catalogue import LEPTOMENINGEAL, PARENCHYMA


def test_the_margin_survives_only_the_LOW_resistance_range_on_the_measured_recovery_rate():
    """Narrowed on 2026-12-31. It asserted every fold out to 100 closed, and that was an artifact.

    The second mechanism carrying the far end of the range is the proteasome inhibitor, whose kill
    was computed from a recovery half-life SWEPT from 0.5 to 3 days because none had been sourced.
    It is measured at 1.9 to 4.0 hours (PMID 38619391), which cuts that kill about fivefold and
    with it the asymptote the old test checked. What closes the far end now is the standard drug at
    a reduced dose in the dogs that respond to it, which is a state of the dog and not a parameter,
    so it belongs in `target_resynthesis` rather than here.
    """
    for fold in (1, 2):
        assert fl.margin_with_potency_penalty(fold, PARENCHYMA) > 0, fold
        assert fl.margin_with_potency_penalty(fold, LEPTOMENINGEAL) > 0, fold
    assert fl.margin_with_potency_penalty(20.0, PARENCHYMA) < 0, (
        "if this closes again on the brain programme alone, something has put the flattering "
        "half-life back")


def test_the_margin_still_falls_monotonically_with_resistance():
    margins = [fl.margin_with_potency_penalty(f, PARENCHYMA) for f in (1, 4, 10, 20, 40, 100)]
    assert margins == sorted(margins, reverse=True)


def test_every_ledger_row_states_its_kind_and_its_basis():
    for r in fl.ledger():
        assert r.kind in {"COMPUTED", "COMPUTED HERE", "INAPPLICABLE", "CONDITIONAL",
                          "NOT A MARGIN"}
        assert len(r.basis) > 40, r.name


def test_what_is_open_is_stated_rather_than_assumed_to_be_nothing():
    """Was `== ["second primary ..."]` until 2026-12-31. Four rows are open now, and the three new
    ones all follow from one measured parameter: the proteasome recovery half-life."""
    s = fl.summary()
    assert set(s["still_open"]) == {
        "mitotic slippage / apoptotic-threshold shift",
        "tubulin-side resistance to the induction backbone",
        "second primary of a DIFFERENT genotype from the first",
        "marrow as a tumour site, on the measured recovery rate",
    }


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
