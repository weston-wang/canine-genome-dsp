from canine_dsp.core import all_sites as a
from canine_dsp.core import sites
from canine_dsp.core import the_dose_lever as lever


def test_a_field_is_credited_only_where_a_lesion_has_an_address():
    r = a.every_site()
    for key in (sites.PERFUSED_SOFT_TISSUE, sites.MARROW_SITE):
        assert r[key]["field"] == "none"
        assert all(not c["reaches_zero_with_the_field"] for d in r[key]["by_dose"].values() for c in d.values())
    for key in (sites.SYNOVIAL, sites.BONE, sites.UVEAL):
        assert r[key]["logs_the_field_removes_at_the_central_radiosensitivity"] > 0
    # the eye closes by irradiating it, never by removing it
    assert "removal is barred" in a.FIELD_BY_SITE[sites.UVEAL][1]


def test_more_tablets_never_remove_fewer_cells_at_any_site():
    r = a.every_site()
    for row in r.values():
        for s in (1.0, 0.82, 0.58):
            logs = [row["by_dose"][mg][s]["logs_from_the_drugs"] for mg in a.DOSES_MG_PER_KG]
            assert logs == sorted(logs)


def test_the_fluid_level_is_never_read_above_the_free_level_in_blood_without_saying_so():
    low, measured = lever.level_multiple_bounds(1.0)
    assert 1.0 <= low < measured
    f = a.the_fluid_rows_at_both_ends_of_the_dose_reading()
    for mg, row in f.items():
        c, m = (row[k]["clears_up_to_logs_by_cells_lost_reading"][1.0]
                for k in ("capped at the free level in blood", "as measured in the fluid"))
        assert c <= m
