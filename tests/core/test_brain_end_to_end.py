from canine_dsp.core import brain_end_to_end as b
from canine_dsp.core import net_survival as ns
from canine_dsp.core import the_marrow_graft_restored as graft


def test_every_one_time_cost_is_in_the_ledger_and_changes_the_answer():
    r = b.the_whole_programme()
    by = r["by_whole_brain_sessions"]
    # the brain dose is priced: above the threshold the same programme has more treatment death
    assert by[10]["above_the_threshold"] and not by[5]["above_the_threshold"]
    assert by[10]["without_the_graft"][365]["treatment_death"] > by[5]["without_the_graft"][365]["treatment_death"]
    # the graft is charged from its own cohort, so adding it can only raise treatment death
    for k in by:
        for h in by[k]["without_the_graft"]:
            assert by[k]["with_the_graft"][h]["treatment_death"] > by[k]["without_the_graft"][h]["treatment_death"]
    assert graft.BY_DISEASE_STATE["in remission at transplant"] not in ns.PROGRAMME_OF_RECORD


def test_more_whole_brain_sessions_clear_more_and_the_split_is_what_keeps_the_brain_under_the_threshold():
    r = b.the_whole_programme()
    by = r["by_whole_brain_sessions"]
    for s in (1.0, 0.82, 0.58):
        c = [by[k]["fluid_inside_the_skull_clears_up_to_logs_by_cells_lost_reading"][s] for k in (5, 6, 10)]
        assert c == sorted(c)
    # ten sessions to the whole brain is the whole axis at the bed dose: no split, no saving
    assert b.whole_brain_equivalent_dose(10, 0.1) == 40.0
    assert b.whole_brain_equivalent_dose(6, 0.15) < b.WHOLE_BRAIN_GEUD_THRESHOLD_GY < b.whole_brain_equivalent_dose(7, 0.15)


def test_the_graft_is_needed_only_above_a_marrow_fraction_and_that_fraction_is_what_is_reported():
    m = b.the_whole_programme()["marrow"]
    room = m["largest_fraction_of_marrow_in_the_spinal_field_that_fits"]
    assert abs(room - (1.0 - m["load_from_the_drugs"])) < 1e-3
    assert m["fits_at_each_swept_marrow_fraction"] == {f: f <= room for f in m["fits_at_each_swept_marrow_fraction"]}


def test_a_modality_that_buys_no_kill_is_not_left_in_the_harm_ledger():
    d = b.where_the_treatment_death_comes_from(n=4_000)
    # the sessions are still in the programme of record, and dropping them can only lower the death
    for name in b.NO_LONGER_GIVEN:
        assert name in d["each_source"] and not d["each_source"][name]["still_given"]
    assert d["without_the_ultrasound_sessions"] < d["programme_of_record"]
    assert d["without_the_ultrasound_sessions_or_the_operation"] < d["without_the_ultrasound_sessions"]
    # the operation is the largest single source
    alone = {k: v["alone"] for k, v in d["each_source"].items()}
    assert max(alone, key=alone.get).startswith("craniotomy")


def test_skipping_the_operation_is_paid_for_in_margin_not_hidden():
    w = b.without_the_operation()
    op_ = w["after the operation; tablets killing"]
    none = w["no operation, a mass the size of the anchoring case; tablets killing"]
    assert none["alpha_needed_per_gy"] > op_["alpha_needed_per_gy"]
    assert none["robustness_in_the_class_prior"] < op_["robustness_in_the_class_prior"]


def test_the_unseen_burden_is_read_as_a_bound_and_more_tablets_cost_marrow_room():
    f = b.the_fluid_inside_the_skull_cheaper_than_ten_sessions()
    assert b.UNSEEN_BURDEN_LOGS[0] == 0.0
    rooms = [f[f"tablets {mg} mg/kg"]["largest_fraction_of_marrow_in_the_spinal_field_that_fits"] for mg in (100, 125, 150)]
    assert rooms == sorted(rooms, reverse=True)
    cover = [f[f"tablets {mg} mg/kg"]["by_cells_lost_reading"][1.0]["robustness_in_the_unseen_burden_prior"] for mg in (100, 125, 150)]
    assert cover == sorted(cover)


def test_the_operation_is_decided_by_who_is_alive_and_cleared_per_presentation():
    o = b.the_operation_decided_by_net_survival()
    p = o["by_presentation"]
    # with nothing to remove the operation can only cost
    assert p["disease in the fluid only, no mass"]["winner"] == "not operated"
    # a bigger unoperated mass asks more of the radiation, so the no-operation arm can only get worse
    e = [p[k]["alive_and_cleared_over_the_prior"]["not operated"]
         for k in ("a mass 5 mm across", "a mass 10 mm across", "a mass the size of the anchoring case")]
    assert e == sorted(e, reverse=True)
    assert "One animal" in b.the_operation_decided_by_net_survival.__doc__


def test_the_senolytic_row_is_forward_and_its_harm_competes_with_the_spinal_field():
    s = b.the_senolytic_on_the_fluid_row()
    assert s["track"].startswith("FORWARD")
    for k, row in s.items():
        if isinstance(row, dict) and row.get("closes_at_this_axis_ceiling"):
            room = list(row["marrow_room_left_for_its_platelet_harm"].values())
            assert room == sorted(room, reverse=True)
            need = row["in_dish_effect_needed_in_the_fluid"]
            assert need[0.58] >= need[0.82]


def test_the_no_operation_ruling_covers_fluid_only_disease_and_nothing_wider():
    r = b.THE_OPERATION_BY_PRESENTATION
    assert r["disease in the fluid only, no mass"] == "not operated"
    assert r["a mass of any size"] == "operated"
    # the ruling agrees with the computed winner for the presentation it covers
    assert b.the_operation_decided_by_net_survival()["by_presentation"][
        "disease in the fluid only, no mass"]["winner"] == "not operated"
