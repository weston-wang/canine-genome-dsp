"""The programme of record, and the alternative that was computed and not taken."""

from canine_dsp.core import chosen_programme as cp


def test_the_chosen_programme_is_the_higher_confidence_one():
    assert cp.CHOSEN.survivable_share > cp.ALTERNATIVE.survivable_share
    assert cp.CHOSEN.worst_margin_per_day < cp.ALTERNATIVE.worst_margin_per_day


def test_the_chosen_programme_still_closes_with_room_to_spare():
    assert cp.margin_over_the_growth_bar(cp.CHOSEN) > 2.0


def test_the_alternative_is_kept_not_deleted():
    rows = cp.comparison()
    assert [r["status"] for r in rows] == ["CHOSEN", "computed, not taken"]
    assert cp.DECISION["the_alternative_is_not_discarded"]


def test_the_decision_records_who_made_it_and_what_it_costs():
    d = cp.DECISION
    assert d["decided_on"] == "2026-12-31"
    assert "/day of worst-route margin" in d["what_it_costs"]
    assert "99.7% against 90%" in d["what_it_buys"]


def test_both_programmes_use_one_sonication_per_drug_cycle():
    from canine_dsp.core import optimise as op
    for p in (cp.CHOSEN, cp.ALTERNATIVE):
        assert p.sessions == op.CYCLES
        assert op.effective_gain(p.delivery_gain, p.sessions) == p.delivery_gain
