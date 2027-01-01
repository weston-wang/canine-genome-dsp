from canine_dsp.core import derived_not_blank as d


def test_the_free_fraction_cancels_so_binding_is_not_what_the_row_turns_on():
    r = d.second_drug_in_the_fluid(n=6_000)
    assert r["free_fraction_cancels"]
    assert r["dominant_term"] in r["variance_explained_by"]
    p = r["achieved_fraction_percentiles"]
    assert 0.0 <= p[5] <= p[50] <= p[95] <= 1.0
    # the physical ceiling: entry to the fluid never exceeds the free level in blood
    assert d.ENTRY_TO_THE_FLUID[1] == 1.0


def test_the_fluid_row_is_read_across_the_derivation_and_a_harder_requirement_holds_in_less_of_it():
    rows = d.the_fluid_row_across_the_derivation()["rows"]
    for dose, row in rows.items():
        if "robustness" in row:
            continue
        by_need = sorted((v["needed_fraction_of_in_dish_effect"], v["robustness_across_the_derivation"])
                         for v in row.values())
        assert [r for _, r in by_need] == sorted((r for _, r in by_need), reverse=True)


def test_the_donor_effect_is_a_rate_against_growth_and_is_not_credited_at_its_floor():
    g = d.donor_immune_effect_on_the_marrow_row()
    assert g["route_to_the_bar"].startswith("a mechanism that keeps killing")
    assert not g["beats_growth_at_the_floor"] and g["beats_growth_at_the_top"]
    assert 0.0 < g["robustness_across_the_derived_range"] < 1.0
    assert d.GENUINELY_NOT_DERIVABLE


def test_the_cleared_mice_are_a_back_test_and_nothing_is_credited_from_them():
    r = d.the_split_back_tested_on_the_cleared_mice()
    # more radiosensitivity or more drug can only lower the reading the observation demands
    rows = r["rows"]
    lo_a, hi_a = sorted({float(k.split()[1].split("/")[0]) for k in rows})
    for ratio in d.MOUSE_FREE_LEVEL_OVER_IC50:
        assert (rows[f"radiosensitivity {hi_a}/Gy, free level {ratio} x IC50"]["cells_lost_reading_needed"]
                <= rows[f"radiosensitivity {lo_a}/Gy, free level {ratio} x IC50"]["cells_lost_reading_needed"])
    assert "neither is credited" in r["what_it_settles"]


def test_the_donor_effect_is_all_or_nothing_by_a_named_stratum_and_its_harm_is_carried():
    g = d.donor_effect_by_whether_the_donor_is_primed()
    assert g["donor cells not primed to the recipient"]["rate_per_day"] == 0.0
    p = g["donor cells primed to the recipient"]
    assert p["beats_growth_at_the_fast_end"] and not p["beats_growth_at_the_slow_end"]
    assert set(p["harm"]) == {"graft-versus-host disease", "marrow aplasia"}
    assert g["track"].startswith("FORWARD")
