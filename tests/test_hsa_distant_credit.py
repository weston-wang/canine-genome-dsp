"""A kill measured at the primary and credited at a distant site."""
from canine_dsp import hsa_deterministic_closure as D
from canine_dsp import hsa_distant_credit as C


def test_every_rate_declares_where_it_was_measured():
    for row in C.WHERE_THE_RATES_WERE_MEASURED:
        assert row["readout"].startswith(("DISTANT", "PRIMARY")), row["input"]
        assert row["trial"]
        assert isinstance(row["discounted_at_distant_sites"], bool)


def test_exactly_one_rate_is_primary_measured():
    primary = [r for r in C.WHERE_THE_RATES_WERE_MEASURED if r["discounted_at_distant_sites"]]
    assert len(primary) == 1
    assert "closing agent" in primary[0]["input"]
    assert primary[0]["readout"].startswith("PRIMARY")


def test_the_verdict_survives_half_and_zero_distant_credit():
    m = C.half_credit()
    whole = m["whole_credit"]["worst_clone_margin"]
    half = m["half_credit"]["worst_clone_margin"]
    none = m["no_credit"]["worst_clone_margin"]
    assert whole > half > none > 0.0, (whole, half, none)
    assert m["half_credit"]["radioligand_dose_fraction"] >= \
        m["whole_credit"]["radioligand_dose_fraction"]


def test_the_discount_does_not_leak_into_the_module_state():
    before = C.O.EPI_KILL_AT_FULL_DOSE
    C.half_credit()
    assert C.O.EPI_KILL_AT_FULL_DOSE == before


def test_the_two_cells_that_rested_on_the_T_cell_argument_are_named_and_now_closed_otherwise():
    r = C.cells_that_would_open()
    assert r["count"] == 2
    sites = {row["site"] for row in r["cells_that_rested_on_the_T_cell_argument_alone"]}
    assert sites == {D.Site.CNS.value}
    for row in r["cells_that_rested_on_the_T_cell_argument_alone"]:
        assert row["now_closed_by"], row
        assert "anti_PD_1" not in row["now_closed_by"]


def test_routes_4_and_14_no_longer_depend_on_a_T_cell_anywhere():
    """The escape is loss of what a T cell reads, so a T-cell closer cannot carry either route."""
    for number in ("4", "14"):
        route = [r for r in D.ROUTES if r.number == number][0]
        for site in D.Site:
            if not D.occupied(site):
                continue
            sound = [m for m in route.closed_by if m != "anti_PD_1" and D.reaches(m, site)]
            assert sound, f"route {number} at {site.value} rests on the T-cell argument alone"


def test_the_headline_counts_did_not_move():
    h = D._headline()
    assert "0 OPEN" in h and "143 CLOSED" in h and "5 PARTIALLY CLOSED" in h


def test_the_dormant_flag_is_recorded_as_now_load_bearing():
    t = C.THE_BETTER_ACCESSED_MECHANISM_WAS_SPEAKING_FOR_BOTH
    assert "MGMT" in t["and_it_made_a_dormant_flag_load_bearing"]
    assert "nitrosourea" in t["and_it_made_a_dormant_flag_load_bearing"]


def test_the_per_agent_form_of_the_check_is_what_was_run():
    t = C.THE_CORRECTION_AND_WHAT_IT_LEFT_OPEN
    assert "per agent" in t["the_correction"]
    # the claim that the test was already per agent has to be true of the data, not just asserted
    for row in C.WHERE_THE_RATES_WERE_MEASURED:
        assert row["readout"].startswith("PRIMARY") == row["discounted_at_distant_sites"], row


def test_no_route_cell_credits_either_corner_carrying_agent():
    c = C.cell_counts_under_the_discount()
    assert c["corner_carrying_agents_among_them"] == []
    assert c["so_a_rate_discount_moves"] == 0
    marks = c["counts_before_and_after_the_discount"]["marks"]
    assert marks.get("OPEN", 0) == 0
    assert marks["CLOSED"] == 143 and marks["PARTIALLY CLOSED"] == 5
