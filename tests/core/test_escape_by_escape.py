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
        assert e.cause.split("; ")[0] in (x.BAR, x.SHARE, x.ROUTE, x.DELIVERY, x.DROPPED, x.RESPONSE, x.RULING,
                                          x.RELABEL, x.UNCHANGED)


def test_an_unchanged_row_says_so_and_a_changed_row_names_its_cause():
    s = x.summary()
    assert s["rows_changed"] + s["rows_unchanged"] == s["ledger_rows"] == 46
    assert sum(s["by_cause"].values()) == s["rows_changed"]
    assert sum(s["what_the_rows_read_now"].values()) == 46


def test_the_brain_is_reported_beside_the_body_and_reads_zero_only_as_first_scored():
    """The count of open rows outside the skull had been reported without the brain beside it, and
    the brain then read as reaching zero. The brain-row audit (commit 1161dd8) found that reading
    rested on a delivery gain credited every day to an oral daily drug. Both readings are computed
    here so that neither can be quoted without the other, and the reason is what is asserted."""
    from canine_dsp.core import delivery_budget as db

    places = {p["place"]: p["rows"] for p in x.by_place()}
    assert not any(r["zero"] for rows in places.values() for r in rows)
    was = x.brain("tissue", 1.0, 1.0, as_first_scored=True)
    now = x.brain("tissue", 1.0, 1.0)
    assert was["zero"] and not now["zero"] and now["margin"] < 0 < was["margin"]
    # why: the barrier is open for a fraction of a percent of the course
    assert db.share_of_the_course_the_barrier_is_open() < 0.01
    # and even open all the time, tissue cannot exceed the spinal-fluid (unbound plasma) level
    route = db.ROUTES_BY_NAME[x.pcr.PARENCHYMAL_ROUTE]
    always_open = db.time_averaged_log_effect(route, 8.0, 40.0, False, 0.655, 4.95,
                                              hours=24.0 * 278 / 6)
    assert always_open <= __import__("math").log(1 + 8.0 / 40.0) + 1e-12
    assert x.crossover_share() > 1.0                 # no cells-lost share is enough
    fluid_was = x.brain("fluid", 1.0, 1.0, as_first_scored=True)
    fluid_now = x.brain("fluid", 1.0, 1.0)
    assert fluid_was["zero"] and not fluid_now["zero"] and fluid_now["margin"] > 0   # pushed back


def test_nothing_that_does_not_apply_is_counted_as_a_closure():
    for e in x.entries():
        if e.now in (x.NOT_A_CLOSURE, x.NOT_SHOWN, x.CONDITIONAL):
            assert "REACHES ZERO" not in e.now
