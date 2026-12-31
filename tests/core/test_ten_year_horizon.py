"""Wes's bar read literally: alive at ten years, and what a hold can reach."""

from canine_dsp.core import net_survival as ns
from canine_dsp.core import ten_year_horizon as t


def test_the_requirement_is_a_fixed_multiple_of_each_site_s_own_bar():
    """So no choice of site and no revision of a growth bar can make holding reach ten years: the
    multiple is a property of the DOSING WINDOW against the HORIZON, not of the drugs or the tissue."""
    r = t.can_any_site_reach_ten_years_by_holding()
    multiples = {row["multiple_of_the_bar"] for row in r["rows"]}
    assert multiples == {12.1}
    assert "NO SITE REACHES TEN YEARS BY HOLDING" in r["verdict"]


def test_no_holding_row_on_this_line_reaches_ten_years_and_the_best_one_reaches_eight():
    r = t.holding_rows_against_the_ten_year_bar()
    assert r["holding_rows_examined"] == 22
    assert r["rows_reaching_ten_years_by_holding"] == 0
    assert 8.0 < r["best_row"]["years_alive_if_it_only_holds"] < 8.3, (
        "the answer is NOT uniformly far away, and saying 'nothing comes close' would be wrong: the "
        "best row reaches eight years, at the site with the lowest bar")
    assert not r["best_row"]["REACHES_TEN_YEARS"]


def test_the_ten_year_column_is_read_by_the_live_holding_path():
    """A correction a live path does not read is not a correction. This line made that mistake in its
    own tail module earlier the same day, so the column is asserted where the counts are produced."""
    from canine_dsp.core import holding_against_clearing as hac

    table = hac.side_by_side(t.DOSING_WINDOW_DAYS, after_debulking=False)
    assert table["reaches_ten_years_by_holding"] == 0
    assert table["holds"] == 22
    row = next(iter(table["detail"].values()))
    assert "REACHES_TEN_YEARS_BY_HOLDING" in row and "years_alive_if_it_only_holds" in row


def test_six_rows_meet_the_bar_by_clearing_and_every_one_of_them_is_a_responder():
    """A hold cannot reach ten years here; a CLEARANCE can, and by the only proof form that counts --
    the burden goes below one cell BEFORE the dosing stops, which is what the clearing test computes
    rather than a flat curve asserted after the fact."""
    r = t.which_rows_meet_wes_s_bar()
    assert r["endpoint_admissible"]
    assert r["rows_meeting_the_bar_by_HOLDING"] == 0
    assert r["rows_meeting_the_bar_by_CLEARING"] == 6
    assert all("responds" in row and "does_not_respond" not in row for row in r["the_clearing_rows"])
    assert "20.0" not in " ".join(r["the_clearing_rows"]), "nothing clears at twentyfold resistance"
    assert "OPEN" in r["what_does_not_meet_it_at_all"]


def test_the_whole_distance_to_the_bar_is_the_endpoint_question_and_none_of_it_is_potency():
    r = ns.holding_against_clearing_at_wes_s_bar(n=2000)
    assert r["alive_at_ten_years_if_the_programme_only_HOLDS"] == 0.0
    assert not r["holding_passes_the_gate_at_ten_years"]
    assert r["clearing_passes_the_gate_at_ten_years"]
    # One minus the whole-course treatment mortality: once the disease is gone the only thing left
    # to kill the dog is the treatment.
    assert 0.6 < r["alive_at_ten_years_if_the_programme_CLEARS"] < 0.75
    assert "I had written the opposite here before running it" in r["note"]


def test_each_way_out_is_priced_rather_than_gestured_at():
    w = t.what_would_have_to_be_true()
    assert set(w) == {"a_longer_dosing_window",
                      "a_cytotoxic_readout_for_an_agent_already_in_the_programme",
                      "a_disease_free_tail_measured_in_dogs"}
    assert w["a_longer_dosing_window"]["window_needed_at_a_margin_of_0_1_per_day"] > 1000
    assert "budget forbids" in w["a_longer_dosing_window"]["why_it_fails"]


def test_the_bar_as_wes_reset_it_is_answered_with_extinction_days_not_horizons():
    """Wes, 2026-12-31: remove the disease as a failure mode, permanently, dog survives the treatment.
    The form of evidence is the spleen and lymph node lines': an extinction day inside the dosing
    window, with the day recorded. A flat survival curve is not that."""
    r = t.against_the_bar_as_wes_reset_it()
    assert r["rows_removing_the_disease_as_a_failure_mode"] == 6
    assert r["rows_merely_holding_it_off"] == 16
    assert r["every_extinction_day_is_inside_the_window"]
    days = [row["extinction_day"] for row in r["extinction_days"]]
    assert min(days) == 155 and max(days) == 276
    assert "two days" in r["the_one_row_that_is_not_robust"], (
        "the row clearing with two days to spare is named, not counted silently with the other five")
    assert 0.6 < r["and_the_dog_survives_the_treatment"] < 0.75
    assert "POSTPONES the" in r["why_holding_earns_nothing_now"]
