"""The radiation course is paid for in the mortality ledger and was credited with no depth."""

from canine_dsp.core import catalogue as cat
from canine_dsp.core import net_survival as ns
from canine_dsp.core import radiation_depth as rd
from canine_dsp.core import the_marrow_graft_restored as graft


def test_the_course_being_credited_is_the_one_the_programme_already_pays_for():
    paid = [e for e in ns.PROGRAMME_OF_RECORD if "radiation" in e.name]
    # one anaesthetic per fraction, over every field the programme gives, not the bed alone
    expected = ns.FRACTIONS_BY_PART["lesion bed"] + ns.FRACTIONS_BY_PART["whole brain"]
    if not ns.SPINE_SHARES_THE_SESSION:
        expected += ns.FRACTIONS_BY_PART["spine"]
    assert any(e.times == expected for e in paid), (
        "the anaesthetic count must follow the radiation plan: bed, whole brain and spine")
    assert rd.COURSE_OF_RECORD == ((10, 4.0),)
    # and the catalogue carries it as a rate over a short duty, the form a one-time depth vanishes in
    radiation = next(a for a in cat.agents_in(cat.LOCAL) if a.name == "radiation")
    assert radiation.duty < 0.1


def test_the_one_canine_case_is_a_lower_bound_inside_the_class_prior_and_not_a_rate():
    c = rd.what_the_case_bounds()
    lo, hi = c["alpha_at_least_range"]
    assert graft.ALPHA_PER_GY[0] * 0.75 < lo < hi < graft.ALPHA_PER_GY[1]
    assert "one dog" in c["what_it_is"] and "prednisolone" in c["what_it_is"]
    # the course the case received is harsher on normal brain than the one proposed, and is not proposed
    late = lambda course: sum(n * d * (1 + d / 2.0) for n, d in course)       # noqa: E731
    assert late(rd.COURSE_IN_THE_CASE) > late(rd.COURSE_OF_RECORD)


def test_brain_tissue_reaches_zero_at_the_central_radiosensitivity_and_the_crossover_is_solved():
    """Asserted as the mechanism: a drug that does not hold adds nothing to what radiation leaves,
    so at the programme's dose the row rests on radiation alone and its crossover is one number;
    a drug that holds lowers the crossover, and the more of its effect is cell death the lower."""
    b = rd.brain_tissue()
    rows = b["rows"]
    at_100 = [v for k, v in rows.items() if k.startswith("100")]
    assert all(v["logs_the_drugs_remove"] == 0.0 for v in at_100)
    assert len({v["alpha_needed_per_gy"] for v in at_100}) == 1
    lo, hi = graft.ALPHA_PER_GY
    assert lo < at_100[0]["alpha_needed_per_gy"] < (lo + hi) / 2
    assert all(v["reaches_zero_at_the_central_radiosensitivity"] for v in rows.values())
    at_200 = [v["alpha_needed_per_gy"] for k, v in rows.items() if k.startswith("200")]
    # WHY, rather than what: a higher tablet dose can never ASK MORE of the radiation, and it asks
    # strictly less wherever the drug's effect is cell death. At the least favourable reading, with
    # the fluid level read off the flattering end of its bracket, it buys nothing and the two rows
    # coincide - that is the honest consequence of moving that default, not a regression.
    assert at_200 == sorted(at_200)
    assert all(a <= at_100[0]["alpha_needed_per_gy"] for a in at_200)
    assert at_200[0] < at_100[0]["alpha_needed_per_gy"], "the higher dose must help at share 1.0"
    assert at_200[-1] == at_100[0]["alpha_needed_per_gy"], (
        "at the least favourable cells-lost reading the tablets remove nothing at either dose, so "
        "the two rows must coincide rather than differ")
    assert 0.5 < at_100[0]["robustness_in_the_class_prior"] < 1.0      # not robust on radiation alone
    assert "radiosensitivity" in b["dominant_unknown"]


def test_the_spinal_fluid_is_not_closed_by_a_field_over_the_resection_bed():
    f = rd.the_spinal_fluid()
    assert "not yet scored" in f["why_open"]
    assert "ventricles" in f["evidence_it_is_the_failure"]
    hand, forward = f["in_hand_tablets_only"], f["forward_with_an_injectable_form_of_the_first_drug"]
    assert hand["logs_the_field_must_remove"] > forward["logs_the_field_must_remove"] > 0


def test_the_bar_and_the_strict_reading_agree_through_the_other_two_ways():
    w = rd.the_other_two_ways_to_meet_the_bar()
    assert not w["b_keeps_killing_after_dosing"]["meets_it"]
    for v in w["c_a_residual_too_small_to_regrow"]["by_cell_loss"].values():
        assert v["survivors_allowed_for_a_95_percent_chance_of_no_regrowth"] < 1.0


def test_the_whole_brain_field_is_scored_by_what_imaging_shows_and_never_reaches_the_spine():
    r = rd.the_fluid_inside_the_skull_with_a_whole_brain_field()
    # the field is half of the course already paid for, so it cannot remove more than that course
    assert r["bed_gy"] == rd.biologically_effective_dose(rd.COURSE_OF_RECORD) / 2
    assert "DOES NOT COVER THE SPINE" in r["how_it_fits"]
    rows = r["rows"]
    # more tablets or a smaller burden can only lower what the field must do
    for share in (1.0, 0.82, 0.58):
        need = [rows[f"nothing visible in the fluid spaces on imaging, {b:g} logs; tablets 150 mg/kg, "
                     f"cells-lost share {share}"]["alpha_needed_per_gy"] for b in (8.0, 6.0, 4.0)]
        assert need == sorted(need, reverse=True)
    # the strata are named by an observable, and the visible-deposit stratum is the harder one
    v = rows["visible deposits in the fluid spaces, 9 logs; tablets 150 mg/kg, cells-lost share 1.0"]
    n = rows["nothing visible in the fluid spaces on imaging, 8 logs; tablets 150 mg/kg, cells-lost share 1.0"]
    assert v["alpha_needed_per_gy"] > n["alpha_needed_per_gy"]


def test_no_axis_is_credited_on_an_abstract_and_the_unsearched_axes_are_named():
    a = rd.AXES_SEARCHED_FOR_THE_FLUID
    assert a["intrathecal injectable agent"].startswith("NOT CREDITED")
    assert "abstract only" in a["intrathecal injectable agent"]
    assert "no death readout" in a["another agent class"]
    assert "still to search" in a and "spinal field" in a


def test_the_spine_is_scored_on_tablets_alone_as_a_threshold_burden():
    s = rd.the_spine_on_the_tablets_alone()
    # more drug or a larger cells-lost share can only raise the burden the tablets clear
    for share in (1.0, 0.82, 0.58):
        b = [s[f"tablets {mg} mg/kg, cells-lost share {share}"]["largest_burden_taken_to_zero_logs"]
             for mg in (100, 150, 200)]
        assert b == sorted(b)
    assert "NO CANINE SERIES" in rd.AXES_SEARCHED_FOR_THE_FLUID["spinal field"]


def test_the_spinal_field_is_charged_to_the_marrow_and_never_scored_free():
    s = rd.the_spinal_field()
    for name in rd.SPINAL_COURSES:
        assert s[name]["below_the_lowest_cord_dose_tested"]
        for row in s[name]["rows"].values():
            with_field = row["marrow_load_with_the_field"]
            # the field can only add to the marrow load, and a larger share of marrow adds more
            assert all(v > row["marrow_load_from_the_drugs"] for v in with_field.values())
            assert list(with_field.values()) == sorted(with_field.values())
    assert "paid" in s["with_the_marrow_graft"]
