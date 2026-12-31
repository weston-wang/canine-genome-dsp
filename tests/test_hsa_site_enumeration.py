"""The sites this model enumerates, and the guard against an absent site reading as closed."""

import pytest

from canine_dsp import hsa_deterministic_closure as dc
from canine_dsp import hsa_site_enumeration as se


def test_the_two_missing_sites_are_now_enumerated():
    # Added as two rows on 2026-12-31, then SPLIT the same day because a row bundling two
    # compartments with different access arguments is wrong the same way an absent row is.
    assert "skeletal muscle (intramuscular deposit)" in se.ENUMERATED_NOW
    assert "mineralised bone (the lytic lesion)" in se.ENUMERATED_NOW
    assert len(se.ENUMERATED_NOW) == 12


def test_they_were_absent_not_rejected():
    absent = se.findings()["sites_that_were_ABSENT_not_closed"]
    assert set(absent) == {"skeletal muscle / subcutis", "bone and marrow"}   # the pre-split names


def test_every_mechanism_declares_every_site():
    r = dc.validate_reach_is_explicit()
    assert r["cells"] == len(dc.REACH) * len(dc.Site)
    for m in dc.REACH:
        assert set(dc.REACH[m]) == set(dc.Site), m


def test_the_guard_fires_when_a_site_is_granted_without_an_argument():
    """This is the whole point: a dict comprehension must not be able to close a new site."""
    saved = dc.REACH["losartan"]
    try:
        dc.REACH["losartan"] = {**saved, dc.Site.MINERALISED_BONE: True}
        saved_basis = dc.REACH_BASIS["_added_sites_bone"]
        dc.REACH_BASIS["_added_sites_bone"] = "no argument here"
        with pytest.raises(dc.SiteNotDeclared):
            dc.validate_reach_is_explicit()
    finally:
        dc.REACH["losartan"] = saved
        dc.REACH_BASIS["_added_sites_bone"] = saved_basis
    dc.validate_reach_is_explicit()


def test_the_guard_fires_when_a_site_is_not_declared_at_all():
    saved = dc.REACH["surgery"]
    try:
        dc.REACH["surgery"] = {k: v for k, v in saved.items() if k is not dc.Site.MUSCLE}
        with pytest.raises(dc.SiteNotDeclared):
            dc.validate_reach_is_explicit()
    finally:
        dc.REACH["surgery"] = saved


def test_nothing_is_open_but_the_partial_count_went_from_two_to_four():
    f = se.findings()
    assert f["open_cells"] == []
    assert f["partials_before"] == 2
    assert f["partials_now"] == 5    # the heart row split into the deposit and the cavity
    names = {(c[0], c[2]) for c in f["partially_closed_cells"]}
    assert ("16", "mineralised bone (the lytic lesion)") in names
    assert ("5", "skeletal muscle (intramuscular deposit)") in names


def test_the_skeletal_event_is_not_claimed_closed():
    assert dc.route_status(
        next(r for r in dc.ROUTES if r.number == "16"),
        dc.Site.MINERALISED_BONE) == dc.PARTIALLY_CLOSED
    # and it is not applicable anywhere else -- the event is a property of bone
    for site in dc.Site:
        if site is not dc.Site.MINERALISED_BONE:
            assert dc.route_status(
                next(r for r in dc.ROUTES if r.number == "16"), site) in (
                    dc.NOT_APPLICABLE, dc.NOT_SHOWN_OCCUPIED)


def test_the_bone_agent_is_credited_for_reach_and_not_for_the_event():
    basis = dc.REACH_BASIS["bone_seeking_agent"]
    assert "MEASURED NEGATIVE" in basis
    assert "19175734" in basis           # the randomised placebo-controlled canine trial
    assert "NOT for preventing the skeletal event" in basis


def test_the_antibody_is_credited_on_the_event_endpoint_and_only_as_a_delay():
    basis = dc.REACH_BASIS["anti_RANKL"]
    assert "22975218" in basis and "0.83" in basis
    assert "DELAYS the event, it does not abolish it" in basis
    assert "NEAR-FUTURE" in basis
    # reaches bone and nothing else
    # after the split it reaches MINERALISED BONE and explicitly NOT marrow parenchyma
    assert dc.REACH["anti_RANKL"][dc.Site.MINERALISED_BONE] is True
    assert dc.REACH["anti_RANKL"][dc.Site.MARROW] is False
    assert not any(v for s, v in dc.REACH["anti_RANKL"].items()
                   if s is not dc.Site.MINERALISED_BONE)


def test_the_ratio_check_is_recorded_as_clean_with_its_direction():
    r = se.THE_RATIO_CHECK
    assert r["verdict"].startswith("NO DEFECT")
    # correcting the asymmetry makes access BETTER, which is the direction that matters
    assert r["ratio_if_corrected"] > 0.62


def test_the_margin_model_is_recorded_as_having_no_site_dimension():
    assert se.findings()["the_margin_model_enumerates_no_sites_at_all"] is True


def test_the_bundled_rows_were_split_and_each_split_says_what_it_hid():
    assert len(se.BUNDLED_ROWS_SPLIT) == 4
    for row in se.BUNDLED_ROWS_SPLIT:
        assert len(row["now"]) == 2
        assert row["different_access_argument"] and row["what_the_bundling_hid"]


def test_two_sites_are_marked_not_shown_occupied_rather_than_closed():
    f = se.findings()
    assert set(f["sites_not_shown_occupied"]) == {
        "subcutis (palpable deposit)", "marrow (the dose-limiting organ)"}
    # and those cells are NOT counted as closures
    assert f["marks"][dc.NOT_SHOWN_OCCUPIED] == 30
    assert f["marks"][dc.OPEN] == 0


def test_the_marrow_is_in_the_enumeration_as_a_budget_not_as_a_place_the_tumour_is():
    occupied, why = dc.SITE_OCCUPANCY[dc.Site.MARROW]
    assert occupied is False
    assert "DOSE-LIMITING ORGAN" in why


def test_the_neutered_assumption_changes_no_row_and_says_why():
    n = se.NEUTERED_ASSUMPTION
    assert n["what_it_changes_in_the_site_table"].startswith("NOTHING")
    assert "NOT APPLICABLE" in n["where_it_WOULD_have_mattered"]
    # and it is recorded as running against the programme, not for it
    assert "HIGHER risk" in n["what_it_DOES_change_and_it_runs_against_us"]


def test_the_mark_sweep_reports_the_counts_and_keeps_the_margin_visible():
    m = se.MARK_SWEEP
    assert "143 CLOSED" in m["result"]
    assert "0.931" in m["the_mark_hides_nothing"]
