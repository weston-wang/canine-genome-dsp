"""Every ledger row has a plain-language then-and-now entry, and the counts are computed."""

from canine_dsp.core import escape_by_escape as x
from canine_dsp.core import full_ledger as fl


def test_every_ledger_row_is_spoken_for_exactly_once():
    named = [n for e in x.entries() for n in e.ledger_rows]
    assert sorted(named) == sorted(r.name for r in fl.ledger())


def test_every_entry_answers_all_four_questions():
    for e in x.entries():
        for field in (e.what, e.then, e.rested_on, e.now_says, e.why, e.gap, e.kind):
            assert field.strip(), e.name
        assert e.cause.split("; ")[0] in (x.BAR, x.SHARE, x.ROUTE, x.DROPPED, x.RESPONSE, x.RULING,
                                          x.RELABEL, x.UNCHANGED)


def test_an_unchanged_row_says_so_and_a_changed_row_names_its_cause():
    s = x.summary()
    assert s["rows_changed"] + s["rows_unchanged"] == s["ledger_rows"] == 46
    assert sum(s["by_cause"].values()) == s["rows_changed"]
    assert sum(s["what_the_rows_read_now"].values()) == 46


def test_the_brain_at_no_resistance_reaches_zero_and_the_body_does_not():
    """The count of open rows outside the skull had been reported without the brain beside it."""
    places = {p["place"]: p["rows"] for p in x.by_place()}
    assert all(r["zero"] for r in places["Fluid around the brain and spine"])
    tissue = places["Brain tissue around the removed mass"]
    assert tissue[0]["zero"] and not tissue[-1]["zero"]          # shown both ways
    assert 0.58 < x.crossover_share() < 0.82
    for place, rows in places.items():
        if "rain" not in place:
            assert not any(r["zero"] for r in rows), place


def test_nothing_that_does_not_apply_is_counted_as_a_closure():
    for e in x.entries():
        if e.now in (x.NOT_A_CLOSURE, x.NOT_SHOWN, x.CONDITIONAL):
            assert "REACHES ZERO" not in e.now
