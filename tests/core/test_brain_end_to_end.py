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
