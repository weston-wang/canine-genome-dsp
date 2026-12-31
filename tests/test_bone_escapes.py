"""The escape ledger of the Bone line: three enumeration passes, each proved to bind."""

import dataclasses
import re

import pytest

from canine_dsp.bone import candidates as cu
from canine_dsp.bone import escapes as el
from canine_dsp.bone import sites as st
from canine_dsp.bone.sites import Site


def _replace(key, **changes):
    return tuple(dataclasses.replace(e, **changes) if e.key == key else e for e in el.ESCAPES)


def test_the_ledger_is_valid_and_its_counts_are_computed():
    assert el.validate() == {"escapes": len(el.ESCAPES)}
    h = el.headline()
    assert h["entries"] == len(el.ESCAPES)
    assert h["cell_routes"] + h["new_tumour_entries"] + h["death_modes"] == h["entries"]
    assert sum(h["by_strongest_evidence"].values()) == h["entries"]
    assert len({e.key for e in el.ESCAPES}) == len(el.ESCAPES)


def test_nothing_is_closed_and_the_headline_says_so():
    c = el.conjunction()
    assert c["verdict"] == "NOT CLOSED: nothing has been scored yet"
    assert c["cells_by_mark"][el.CLOSED] == 0
    assert c["cells_by_mark"][el.NOT_YET_SCORED] == c["cells"] == len(el.cells())
    assert el.claims_closed() == ()
    assert el.CELL_STATUS == {}
    assert all(e.status == el.NOT_YET_SCORED for e in el.ESCAPES)


def test_the_grid_is_every_route_at_every_site_where_it_operates():
    routes = el.of_kind(el.CELL_ROUTE)
    assert len(el.cells()) == sum(len(el.applies_at(e)) for e in routes)
    assert el.applies_at(el.by_key("many_clones")) == st.occupied_sites()
    outside = el.applies_at(el.by_key("spread_before_treatment"))
    assert Site.LUNG in outside and Site.PRIMARY not in outside and Site.KEPT_LIMB not in outside
    assert el.applies_at(el.by_key("cells_in_blood")) == (Site.BLOOD,)


def test_one_cell_that_is_not_closed_keeps_the_verdict_not_closed():
    everything = {cell: el.CLOSED for cell in el.cells()}
    assert el.conjunction(everything)["cells_by_mark"][el.CLOSED] == len(el.cells())
    # every cell closed is still not enough: the new-tumour entries and death modes are unanswered
    assert el.conjunction(everything)["verdict"] == "NOT CLOSED"
    one_open = dict(everything)
    one_open[("bone_shelter", Site.MARROW)] = el.OPEN
    assert el.conjunction(one_open)["verdict"] == "NOT CLOSED"
    one_partial = dict(everything)
    one_partial[("barrier_sanctuary", Site.EYE)] = el.PARTIALLY_CLOSED
    assert el.conjunction(one_partial)["verdict"] == "NOT CLOSED"
    assert len(el.claims_closed(one_open)) == len(el.cells()) - 1


def test_a_verdict_typed_for_a_cell_that_does_not_exist_raises():
    with pytest.raises(el.UnknownName, match="not a cell"):
        el.validate_cell_status({("cells_in_blood", Site.LUNG): el.CLOSED})
    with pytest.raises(el.UnknownName, match="not a cell"):
        el.conjunction({("no_such_escape", Site.LUNG): el.CLOSED})
    with pytest.raises(el.UnknownName, match="not a cell"):
        el.conjunction({("many_clones", Site.GONADS): el.CLOSED})


def test_an_unrecognised_mark_raises():
    with pytest.raises(el.UnknownName, match="unknown mark"):
        el.conjunction({("many_clones", Site.LUNG): "MOSTLY CLOSED"})


def test_unknown_names_raise():
    with pytest.raises(el.UnknownName):
        el.by_key("no_such_escape")
    with pytest.raises(el.UnknownName):
        el.of_kind("a hunch")


@pytest.mark.parametrize("changes", [
    {"kind": "a hunch"}, {"cls": "bad luck"}, {"status": "FINE"}, {"where": "somewhere"},
    {"where": ("LUNG",)}, {"classes_to_test": ("magic",)}, {"evidence": ()},
])
def test_an_entry_with_an_unrecognised_name_raises(monkeypatch, changes):
    monkeypatch.setattr(el, "ESCAPES", _replace("many_clones", **changes))
    with pytest.raises(el.UnknownName):
        el.validate()


def test_an_escape_cannot_name_a_site_that_is_not_occupied(monkeypatch):
    for site in (Site.GONADS, Site.AMPUTATION_BED, Site.AXIAL_PRIMARY):
        monkeypatch.setattr(el, "ESCAPES", _replace("barrier_sanctuary", where=(site,)))
        with pytest.raises(el.UnknownName, match="not an occupied site"):
            el.validate()


def test_a_cell_route_needs_a_site_and_a_treatment_class_to_test(monkeypatch):
    no_site = _replace("cells_in_blood", where=())
    no_class = _replace("cells_in_blood", classes_to_test=())
    monkeypatch.setattr(el, "ESCAPES", no_site)
    with pytest.raises(el.UnknownName, match="no site"):
        el.validate()
    monkeypatch.setattr(el, "ESCAPES", no_class)
    with pytest.raises(el.UnknownName, match="no treatment class"):
        el.validate()


# ---- pass 1: by class of mechanism ----------------------------------------------------------

def test_pass_1_every_class_of_failure_has_an_entry():
    audit = el.universe_audit()
    assert set(audit["by_class"]) == set(el.ESCAPE_CLASSES)
    assert all(audit["by_class"].values())


def test_pass_1_a_class_with_no_entry_and_no_recorded_search_raises(monkeypatch):
    classes = dict(el.ESCAPE_CLASSES)
    classes["a class nobody looked at"] = "invented for this test"
    monkeypatch.setattr(el, "ESCAPE_CLASSES", classes)
    with pytest.raises(el.EscapeUniverseIncomplete, match="nobody looked at"):
        el.universe_audit()
    monkeypatch.setattr(el, "CLASSES_SEARCHED_AND_EMPTY",
                        {"a class nobody looked at": "searched, nothing found"})
    assert el.universe_audit()["by_class"]["a class nobody looked at"] == ()


def test_pass_1_the_empty_class_record_cannot_name_an_unknown_class(monkeypatch):
    monkeypatch.setattr(el, "CLASSES_SEARCHED_AND_EMPTY", {"not a class": "x"})
    with pytest.raises(el.UnknownName):
        el.universe_audit()


# ---- pass 2: by occupied site ---------------------------------------------------------------

def test_pass_2_every_occupied_site_is_reached_by_a_cell_route():
    reached = el.every_occupied_site_has_a_route()
    assert set(reached) == {s.name for s in st.occupied_sites()}
    assert min(reached.values()) >= 1


def test_pass_2_an_occupied_site_no_route_reaches_raises(monkeypatch):
    only_local = tuple(e for e in el.ESCAPES
                       if e.kind != el.CELL_ROUTE or not isinstance(e.where, str))
    monkeypatch.setattr(el, "ESCAPES", only_local)
    with pytest.raises(el.EscapeUniverseIncomplete, match="ADRENAL"):
        el.every_occupied_site_has_a_route()


# ---- pass 3: by what each failed trial teaches ----------------------------------------------

def test_pass_3_every_negative_result_points_at_an_escape():
    assert el.every_negative_teaches_something() == {
        "negatives": len(cu.measured_negatives())}
    assert set(el.WHAT_EACH_NEGATIVE_TEACHES) == {c.name for c in cu.measured_negatives()}


def test_pass_3_a_negative_result_that_points_nowhere_raises(monkeypatch):
    fewer = dict(el.WHAT_EACH_NEGATIVE_TEACHES)
    fewer.pop("toceranib")
    monkeypatch.setattr(el, "WHAT_EACH_NEGATIVE_TEACHES", fewer)
    with pytest.raises(el.EscapeUniverseIncomplete, match="toceranib"):
        el.every_negative_teaches_something()


def test_pass_3_the_mapping_cannot_name_things_that_do_not_exist(monkeypatch):
    bad = dict(el.WHAT_EACH_NEGATIVE_TEACHES)
    bad["a treatment nobody tried"] = ("many_clones",)
    monkeypatch.setattr(el, "WHAT_EACH_NEGATIVE_TEACHES", bad)
    with pytest.raises(el.UnknownName):
        el.every_negative_teaches_something()
    bad = dict(el.WHAT_EACH_NEGATIVE_TEACHES)
    bad["toceranib"] = ("no_such_escape",)
    monkeypatch.setattr(el, "WHAT_EACH_NEGATIVE_TEACHES", bad)
    with pytest.raises(el.UnknownName):
        el.every_negative_teaches_something()
    bad["toceranib"] = ()
    with pytest.raises(el.EscapeUniverseIncomplete):
        el.every_negative_teaches_something()


# ---- strength of evidence is computed, and the flag that feeds it is consumed -----------------

def test_strength_is_the_strongest_kind_of_evidence_that_shows_the_escape_exists():
    assert el.strength(el.by_key("spread_before_treatment")) == el.IN_DOGS
    assert el.strength(el.by_key("acquired_resistance")) == el.IN_DOG_CELLS
    hidden = el.by_key("hidden_flags")
    assert el.strength(hidden) == el.IN_PEOPLE
    assert el.rests_only_on_a_transfer(hidden)
    assert "hidden_flags" in el.headline()["resting_only_on_a_transfer"]


def test_a_context_line_cannot_lend_its_strength_to_a_transfer():
    hidden = el.by_key("hidden_flags")
    context = [ev for ev in hidden.evidence if not ev.shows_it_exists]
    assert context and context[0].measured_in == el.IN_DOG_CELLS
    promoted = dataclasses.replace(hidden, evidence=tuple(
        dataclasses.replace(ev, shows_it_exists=True) for ev in hidden.evidence))
    # flipping the flag changes the output, so the flag is read by the function
    assert el.strength(promoted) == el.IN_DOG_CELLS != el.strength(hidden)


def test_an_entry_with_only_context_evidence_raises(monkeypatch):
    hidden = el.by_key("hidden_flags")
    only_context = tuple(dataclasses.replace(ev, shows_it_exists=False) for ev in hidden.evidence)
    monkeypatch.setattr(el, "ESCAPES", _replace("hidden_flags", evidence=only_context))
    with pytest.raises(el.UnknownName, match="no evidence that it exists"):
        el.validate()


def test_every_evidence_line_names_its_source():
    ident = re.compile(r"PMID \d+|doi 10\.\d{4,9}/\S+")
    for e in el.ESCAPES:
        for ev in e.evidence:
            assert ident.search(ev.source), (e.key, ev.source)
            assert ev.measured_in in el.STRENGTHS


def test_the_three_kinds_are_kept_apart():
    assert {e.key for e in el.of_kind(el.NEW_TUMOUR)} == {"second_bone_primary", "second_cancer"}
    assert "natural_lifespan" in {e.key for e in el.of_kind(el.DEATH_MODE)}
    assert all(e.cls not in ("harm from the disease", "harm from the treatment", "the clock",
                             "a new tumour") for e in el.of_kind(el.CELL_ROUTE))


def test_the_eye_cannot_be_answered_by_removing_it():
    eye = el.by_key("painful_eye")
    assert eye.where == (Site.EYE,)
    assert "not accepted" in eye.defeats
    assert "surgery" not in eye.classes_to_test


def test_splits_that_may_not_become_gates_each_carry_what_is_known():
    assert len(el.MAY_NOT_BECOME_A_GATE) >= 5
    for what, known in el.MAY_NOT_BECOME_A_GATE:
        assert what and known


def test_findings_run_all_five_passes():
    f = el.findings()
    assert set(f) == {"headline", "pass_1_classes", "pass_2_sites", "pass_3_negatives",
                      "pass_4_effectors", "pass_5_where_the_kill_fails"}


# ---- pass 4: by the way a treatment kills a cell --------------------------------------------

def test_pass_4_every_way_of_killing_is_audited_against_the_ledger():
    p4 = el.every_effector_has_a_route()
    assert p4["ways_of_killing"] == len(el.EFFECTORS) >= 15
    assert set(el.EFFECTOR_ROUTES) == set(el.EFFECTORS)
    assert p4["with_no_route_against_them"] == ()
    assert p4["routes_no_effector_reaches"] == ()


def test_pass_4_a_way_of_killing_that_was_never_audited_raises(monkeypatch):
    monkeypatch.setattr(el, "EFFECTORS", dict(el.EFFECTORS, **{
        "a way nobody checked": "invented for this test"}))
    with pytest.raises(el.EscapeUniverseIncomplete, match="nobody checked"):
        el.every_effector_has_a_route()


def test_pass_4_the_mapping_cannot_name_things_that_do_not_exist(monkeypatch):
    monkeypatch.setattr(el, "EFFECTOR_ROUTES",
                        dict(el.EFFECTOR_ROUTES, **{"not a way of killing": ()}))
    with pytest.raises(el.UnknownName, match="not a listed way"):
        el.every_effector_has_a_route()
    monkeypatch.setattr(el, "EFFECTOR_ROUTES",
                        dict(el.EFFECTOR_ROUTES, complement=("no_such_escape",)))
    with pytest.raises(el.UnknownName):
        el.every_effector_has_a_route()


def test_pass_4_an_effector_with_no_route_is_reported_as_a_lead_not_hidden(monkeypatch):
    monkeypatch.setattr(el, "EFFECTOR_ROUTES", dict(el.EFFECTOR_ROUTES, complement=()))
    out = el.every_effector_has_a_route()
    assert out["with_no_route_against_them"] == ("complement",)
    assert "complement" not in out["routes_against_each"]


def test_pass_4_a_route_no_way_of_killing_reaches_is_reported(monkeypatch):
    thinner = {k: tuple(x for x in v if x != "fuel_switch")
               for k, v in el.EFFECTOR_ROUTES.items()}
    monkeypatch.setattr(el, "EFFECTOR_ROUTES", thinner)
    assert el.every_effector_has_a_route()["routes_no_effector_reaches"] == ("fuel_switch",)


def test_the_killer_cell_route_is_separate_from_the_t_cell_route():
    nk, t_cell = el.by_key("nk_trigger_missing"), el.by_key("hidden_flags")
    assert el.strength(nk) == el.IN_DOGS            # measured in dogs with this tumour
    assert not el.rests_only_on_a_transfer(nk)
    assert "natural killer" in t_cell.defeats       # the T-cell row says it does not defeat them
    assert "MORE visible" in nk.defeats             # and the killer-cell row says why
    assert el.EFFECTOR_ROUTES["natural killer cell"][0] == "nk_trigger_missing"


# ---- pass 5: where in the kill each route acts ----------------------------------------------
# The fourth pass asks whether a way of killing has ANY route against it; this one asks whether
# it has a route that beats it WITH THE TARGET DISPLAYED, which is the kind a catalogue built
# from papers misses. Three rows on this line came from it.

def test_pass_5_every_route_is_placed_against_a_step_of_the_kill():
    p5 = el.where_each_way_of_killing_fails()
    counts = p5["routes_by_where_the_failure_sits"]
    assert sum(counts.values()) == len(el.of_kind(el.CELL_ROUTE))
    assert all(v > 0 for v in counts.values())


def test_pass_5_a_route_with_no_place_in_the_kill_raises(monkeypatch):
    extra = el.of_kind(el.CELL_ROUTE)[0]
    monkeypatch.setattr(el, "ESCAPES", el.ESCAPES + (
        type(extra)("a_new_route", "An unplaced route", el.CELL_ROUTE, "not killed",
                    extra.where, extra.evidence, "nothing", ("cytotoxic",)),))
    with pytest.raises(el.EscapeUniverseIncomplete, match="never placed against a step"):
        el.where_each_way_of_killing_fails()


def test_pass_5_a_route_cannot_be_placed_somewhere_that_is_not_a_step(monkeypatch):
    monkeypatch.setattr(el, "ROUTE_FAILS_AT",
                        dict(el.ROUTE_FAILS_AT, target_missing="somewhere else"))
    with pytest.raises(el.UnknownName, match="not one of the three places"):
        el.where_each_way_of_killing_fails()


def test_pass_5_the_three_routes_it_found_are_displayed_target_failures():
    for key in ("do_not_eat_me", "complement_regulators", "decoy_ligands"):
        assert el.ROUTE_FAILS_AT[key] == "the kill itself fails"
        row = el.by_key(key)
        assert row.cls == "the kill itself fails"
        assert row.evidence, key


def test_pass_5_each_of_the_three_names_the_way_of_killing_it_defeats():
    p5 = el.where_each_way_of_killing_fails()["by_way_of_killing"]
    assert "do_not_eat_me" in p5["scavenger cell eating the cell"]["the kill itself fails"]
    assert "complement_regulators" in p5["complement"]["the kill itself fails"]
    for effector in ("natural killer cell", "antibody calling in killer cells"):
        assert "decoy_ligands" in p5[effector]["the kill itself fails"]


def test_pass_5_an_effector_with_no_displayed_target_failure_is_a_lead_not_an_error(monkeypatch):
    monkeypatch.setattr(el, "EFFECTOR_ROUTES",
                        dict(el.EFFECTOR_ROUTES, complement=("target_missing",)))
    p5 = el.where_each_way_of_killing_fails()
    assert "complement" in p5["ways_of_killing_with_no_displayed_target_failure"]


def test_pass_5_a_way_of_killing_that_reads_no_target_is_not_counted_as_a_lead():
    p5 = el.where_each_way_of_killing_fails()
    leads = p5["ways_of_killing_with_no_displayed_target_failure"]
    for name in el.NO_TARGET_TO_DISPLAY:
        assert name not in leads
    # and the distinction is not empty: the leads that remain are ways of killing that DO read a
    # target and have no recorded displayed-target failure, which is where an agent may work.
    assert leads


def test_pass_5_the_not_applicable_list_cannot_name_an_unknown_way_of_killing(monkeypatch):
    monkeypatch.setattr(el, "NO_TARGET_TO_DISPLAY", ("sawing the dog in half",))
    with pytest.raises(el.UnknownName, match="not a listed way of killing"):
        el.where_each_way_of_killing_fails()


def test_the_do_not_eat_me_row_records_that_our_own_first_drug_raises_it():
    row = el.by_key("do_not_eat_me")
    assert any("CHEMOTHERAPY RAISES IT" in e.what for e in row.evidence)
    # and the species bridge is carried as context, not as evidence that this tumour does it
    bridge = [e for e in row.evidence if "Weiskopf" in e.source]
    assert bridge and not bridge[0].shows_it_exists
    assert el.strength(row) == el.IN_PEOPLE


def test_a_human_cell_line_is_not_graded_as_a_patient():
    assert el.IN_HUMAN_CELLS in el.STRENGTHS
    assert el.STRENGTHS.index(el.IN_HUMAN_CELLS) > el.STRENGTHS.index(el.IN_PEOPLE)
    assert el.strength(el.by_key("decoy_ligands")) == el.IN_DOGS_GENERAL
