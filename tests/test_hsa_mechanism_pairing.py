"""A route closed by an agent whose mechanism the escape itself disables."""
from canine_dsp import hsa_mechanism_pairing as M
from canine_dsp import hsa_deterministic_closure as D


def test_no_closure_rests_on_a_mechanism_the_escape_disables():
    a = M.audit()
    assert a["defects"] == []
    assert a["uncensused"] == []
    assert a["pairs_checked"] == a["no_clash"] + a["clash_exempted_and_written"]


def test_every_route_and_closer_is_censused():
    for r in D.ROUTES:
        assert r.number in M.FACULTY_REMOVED, r.number
        for c in r.closed_by:
            assert c in M.FACULTY_REQUIRED, c


def test_the_checkpoint_antibody_closes_no_route_defined_by_loss_of_what_a_t_cell_reads():
    """The repair the check forced, and it is not site-scoped.

    The morning's fix added two brain-penetrant alkylators at the CNS and left anti_PD_1 in
    closed_by. A pairing defect has no site: the agent acts through a T cell, so it cannot close
    MHC-I loss or B2M/TAP loss anywhere.
    """
    for number in ("4", "14"):
        route = [r for r in D.ROUTES if r.number == number][0]
        assert "anti_PD_1" not in route.closed_by
        assert "ANTI_PD_1 IS NOW REMOVED" in route.note
        # and it still has closers that need no MHC
        assert "vaccine_antibody_arm" in route.closed_by


def test_the_clashes_that_stand_each_carry_a_written_exemption():
    written = [p for p in M.pairs() if p["exemption_is_written_in_the_note"]]
    assert len(written) == 6   # routes 6, 8 x3, 10, 15; routes 4 and 14 no longer clash at all
    for p in written:
        assert p["faculty_clash"]


def test_route_15_is_not_allowed_to_rest_on_the_checkpoint_antibody_alone():
    route = [r for r in D.ROUTES if r.number == "15"][0]
    assert "anti_PD_1" in route.closed_by
    assert len([c for c in route.closed_by if c != "anti_PD_1"]) >= 2
    assert "not acceptable" in route.note


def test_route_8s_exemption_names_the_case_where_it_does_not_hold():
    route = [r for r in D.ROUTES if r.number == "8"][0]
    assert "MGMT" in route.note and "does NOT hold" in route.note


def test_the_headline_did_not_move():
    h = D._headline()
    assert "143 CLOSED" in h and "0 OPEN" in h


def test_the_guard_bites_on_a_planted_fault():
    """A guard that passes everything looks like one that works.

    Relayed from the mammary line after four of its new guards inferred a mechanism or a unit from
    wording and one matched nothing at all. This case plants a closure by an agent the escape
    disables, and a route absent from the faculty census, and asserts each is reported.
    """
    r = M.planted_fault_is_caught()
    assert r["caught_as_a_defect"] == ["P1"]
    assert r["caught_as_uncensused"] == ["P2"]
    assert r["the_guard_bites"] is True
    assert M.audit()["the_guard_bites_on_a_planted_fault"] is True


def test_the_uncensused_sentinel_is_not_detected_by_intersection():
    """The defect the planted case found in this module within a minute of its being written.

    Putting "UNCENSUSED" into the removed set and looking for it in the clash let an uncensused
    route whose closer required none of the censused faculties read as NO CLASH.
    """
    import inspect
    src = inspect.getsource(M.pairs)
    assert "route_uncensused = r.number not in FACULTY_REMOVED" in src
    assert "closer_uncensused = closer not in FACULTY_REQUIRED" in src


def test_an_exemption_is_a_declared_record_not_a_phrase_found_in_prose():
    """The gate is the reason field; whether the prose also says it is reported, never decisive."""
    for key, ex in M.EXEMPTIONS.items():
        assert ex["reason"], key
    # a reworded note must not disarm the check
    route = [r for r in D.ROUTES if r.number == "6"][0]
    stripped = D.Route(route.number, route.name, route.closed_by, route.grade, "reworded")
    ps = M.pairs([stripped])
    assert all(p["verdict"] == "EXEMPT, DECLARED" or not p["faculty_clash"] for p in ps)
    assert not M.defects([stripped])
