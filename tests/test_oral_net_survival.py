"""The net-survival gate: a programme fails when it kills more dogs than it saves."""

from __future__ import annotations

import numpy as np
import pytest

from canine_dsp import oral_evidence as ev
from canine_dsp import oral_net_survival as ns


def _programme(**kw):
    base = dict(
        name="surgery, radiation and the CSPG4 vaccine", built_on_arm="standard_of_care",
        components=("staging_and_biopsy", "oral_resection", "radiotherapy_6gy_x6",
                    "cspg4_electrovaccination"),
        time_ratio_against_the_arm=1.40)
    base.update(kw)
    return ns.Programme(**base)


# ---------------------------------------------------------------------------
# The arms.
# ---------------------------------------------------------------------------

def test_the_gate_is_standard_care_and_not_the_untreated_floor():
    # A weak comparator waves a programme through on a sixth of the benefit.
    assert ns.ARMS["no_local_treatment"].median_days.central == 93.0
    assert ns.ARMS["standard_of_care"].median_days.central > 400.0
    assert "THE GATE" in ns.ARMS["standard_of_care"].note
    assert "FLOOR, NOT THE GATE" in ns.ARMS["no_local_treatment"].note


def test_every_arm_says_what_its_number_counted_and_cites_it():
    for arm in ns.ARMS.values():
        assert arm.readout and arm.sources


def test_an_arm_with_no_source_raises():
    with pytest.raises(ns.NetSurvivalError, match="no source"):
        ns.Arm("planted", "planted", ns.ARMS["standard_of_care"].median_days, (), "survival")


def test_the_shape_is_fitted_where_two_points_exist():
    # Kosovsky 1991: median 301 days AND 21% one-year survival. An exponential with that median
    # would leave 43% alive at a year, twice what was counted.
    assert 4.0 < ns.MEASURED_SHAPE < 4.5
    assert abs(float(ns.survival(365.0, 301.0, ns.MEASURED_SHAPE)) - 0.21) < 0.005
    assert abs(float(ns.survival(301.0, 301.0, ns.MEASURED_SHAPE)) - 0.5) < 1e-9


def test_a_second_point_before_the_median_is_refused():
    with pytest.raises(ns.NetSurvivalError):
        ns.weibull_shape_from_two_points(301.0, 0.6, 365.0)
    with pytest.raises(ns.NetSurvivalError, match="after the median"):
        ns.weibull_shape_from_two_points(301.0, 0.21, 200.0)


def test_the_shape_divergence_is_named_rather_than_unified():
    assert ns.SHAPE_SWEEP == (1.0, ns.MEASURED_SHAPE)


# ---------------------------------------------------------------------------
# Per-episode mortality with its own denominator.
# ---------------------------------------------------------------------------

def test_the_anaesthetic_rate_is_stratified_and_not_a_cohort_average():
    # CEPSAF: 0.05% healthy, 1.33% sick, 0.17% overall. The overall figure is the one this project
    # keeps correcting, and it is used nowhere.
    healthy = ns.ANAESTHETIC_DEATH_HEALTHY.central
    sick = ns.ANAESTHETIC_DEATH_SICK.central
    assert sick / healthy > 20.0
    assert not (0.0015 < healthy < 0.0019), "that is the pooled rate, not a stratum"


def test_the_disease_s_own_cohort_is_consistent_with_the_healthy_stratum():
    # Baja 2022: about 593 episodes, no anaesthetic death. Expected 0.3 at the healthy rate and
    # 7.9 at the sick rate.
    assert 593 * ns.ANAESTHETIC_DEATH_HEALTHY.central < 1.0
    assert 593 * ns.ANAESTHETIC_DEATH_SICK.central > 5.0


def test_a_zero_count_enters_above_zero():
    rng = np.random.default_rng(0)
    d = ns.jeffreys_posterior(0, 750, rng, 40000)
    assert d.min() > 0.0
    assert 0.0002 < float(np.median(d)) < 0.0010


def test_a_derived_episode_rate_must_state_its_count_and_denominator():
    with pytest.raises(ns.NetSurvivalError, match="count and denominator"):
        ns.Episode("planted", ns.Kind.OPERATION, ns.RESECTION_DEATH)


def test_the_bone_cutting_divergence_is_named_with_a_direction():
    d = ns.BONE_CUTTING_DIVERGENCE
    assert d["oscillating_saw_or_bur"] / d["piezoelectric_unit"] > 20.0
    assert "specification, not an uncertainty" in d["named_not_unified"]


def test_the_schedule_constraint_comes_from_measured_odds():
    # Radiation before surgery triples the odds of dehiscence or fistula.
    lo, hi = ns.RADIATION_PRECEDING_SURGERY_ODDS_RATIO.dist.interval(0.999)
    assert lo >= 1.3 - 1e-9 and hi <= 7.2 + 1e-9


# ---------------------------------------------------------------------------
# The two counting faults a programme invites.
# ---------------------------------------------------------------------------

def test_the_anaesthetic_count_comes_from_the_protocol_being_costed():
    # Six fractions, because this disease's canine protocol is hypofractionated. Taking a
    # conventional course's count, or charging one episode for a whole course, is the fault.
    assert ns.ANAESTHETICS_BY_COMPONENT["radiotherapy_6gy_x6"][0] == 6
    assert ns.ANAESTHETICS_BY_COMPONENT["cspg4_electrovaccination"][0] == 25
    assert _programme().anaesthetic_episodes() == 33


def test_shared_episodes_are_netted_out_of_both_sides():
    # Standard care already contains the operation, the staging and a radiation course, so the
    # programme is charged only for what it adds.
    assert _programme().episodes_charged_over_and_above_the_arm() == 25


def test_an_unrecognised_component_raises_rather_than_costing_nothing():
    with pytest.raises(ns.NetSurvivalError, match="no anaesthetic count is recorded"):
        _programme(components=("staging_and_biopsy", "a_component_nobody_costed"))


def test_a_programme_cannot_be_worse_than_the_arm_it_is_built_on():
    with pytest.raises(ns.NetSurvivalError, match="worse than the arm"):
        _programme(time_ratio_against_the_arm=0.8)


def test_a_programme_built_on_an_unknown_arm_raises():
    with pytest.raises(ns.NetSurvivalError, match="not a published arm"):
        _programme(built_on_arm="something_unpublished")


def test_a_derived_stage_ratio_is_computed_and_never_read_as_a_central_value():
    with pytest.raises(ev.GradeViolation):
        _ = ns.STAGE_TIME_RATIO[ns.Stage.II].central
    assert abs(ns.stage_ratio(ns.Stage.II) - (1.0 * ns.STAGE_TIME_RATIO[ns.Stage.III].central) ** 0.5) < 1e-9
    assert ns.stage_ratio(ns.Stage.I) == 1.0


def test_the_operation_cannot_contribute_a_second_log_kill():
    # The components are episode counts; the kill is the arm's own curve times the programme's
    # ratio against that arm, so an operation inside the arm cannot be added again.
    p = _programme()
    assert "oral_resection" in ns.ARMS[p.built_on_arm].episodes
    r = ns.net_survival(p, ns.MEASURED_SHAPE, np.random.default_rng(0), 2000)
    expected = ns.ARMS["standard_of_care"].median_days.central * \
        ns.stage_ratio(ns.Stage.II) * 1.40
    assert abs(r["programme_median_days"] - expected) < 1e-6


# ---------------------------------------------------------------------------
# The curve, the whole curve, and every state.
# ---------------------------------------------------------------------------

def test_the_curve_is_evaluated_at_six_points_not_one():
    assert ns.EVALUATED_AT_DAYS == (30, 60, 90, 180, 365, 730)
    r = ns.net_survival(_programme(), ns.MEASURED_SHAPE, np.random.default_rng(0), 2000)
    assert [x["day"] for x in r["curve"]] == list(ns.EVALUATED_AT_DAYS)


def test_the_programme_is_behind_early_and_ahead_late():
    # The structural result: treatment mortality is front-loaded and the benefit accrues over years.
    r = ns.net_survival(_programme(), ns.MEASURED_SHAPE, np.random.default_rng(3), 20000)
    assert r["days_where_it_is_behind"], "a front-loaded programme that is never behind is suspect"
    assert max(x["net"] for x in r["curve"]) > 0.05


def test_the_gate_reports_every_stage_and_both_shapes():
    g = ns.gate(_programme(), n=4000, seed=3)
    assert len(g["by_state"]) == len(ns.Stage) * len(ns.SHAPE_SWEEP)


def test_the_open_point_count_is_compared_across_states_not_just_the_binding_cell():
    # A mixture can hide a difference in how many points fail while the worst one barely moves.
    g = ns.gate(_programme(), n=8000, seed=3)
    assert len(g["open_point_counts"]) > 1
    behind = [e for e in g["by_state"] if not e["passes"]]
    assert len({e["points_behind"] for e in behind}) > 1


def test_a_net_between_two_dead_arms_is_not_a_benefit_statement():
    g = ns.gate(_programme(), n=8000, seed=3)
    degenerate = [e for e in g["by_state"] if e["net_at_730_is_degenerate"]]
    assert degenerate, "late stage at the measured shape should hit this"
    for e in degenerate:
        assert e["stage"] in ("STAGE_III", "STAGE_IV", "III", "IV")


def test_the_gate_bites():
    r = ns.verify_the_gate_bites()
    assert r["rejected"] is True
    assert r["points_behind"] == len(ns.EVALUATED_AT_DAYS)
    assert r["treatment_death_by_two_years"] > 0.2


def test_the_vaccine_schedule_constraint_falls_out_of_the_episode_ledger():
    r = ns.the_vaccine_schedule_is_admissible_only_in_the_healthy_stratum()
    early = r["stage I-II, healthy stratum"]["over_25_episodes"]
    late = r["stage III-IV, sick stratum"]["over_25_episodes"]
    assert early < 0.02 and late > 0.25
    assert late / early > 15.0


def test_every_registered_input_here_states_a_population_or_is_derived():
    for name, inp in ev.registry().items():
        if not name.startswith(("anaesthetic_", "perioperative_", "no_treatment_", "surgery_alone_",
                                "standard_of_care_", "stage_", "fistula_")):
            continue
        if inp.grade in (ev.Grade.DERIVED, ev.Grade.CLASS_ASSUMPTION):
            continue
        assert inp.population, name


def test_a_cure_cannot_buy_a_dog_more_life_than_it_had_left():
    """REWRITTEN. The old version asserted the ten-year share was EXACTLY ZERO, which pinned a
    conclusion rather than a mechanism, and it failed the moment the circular all-cause comparator was
    replaced. A test that fails when a wrong input is corrected was testing the wrong thing: the
    mechanism is that a cure is bounded by the dog's own remaining life, not that the bound is zero.
    """
    r = ns.what_a_cure_is_worth(n=4000, seed=7)
    # The two-year prize is where the value is, and it must be large.
    assert r["horizons"]["730 days"]["the_most_any_treatment_can_win"] > 0.5
    # THE MECHANISM: at every horizon the cured arm is bounded by survival to that horizon, and the
    # prize is bounded by the cured arm. Neither can exceed one, and the prize cannot exceed the
    # cured share.
    for row in r["horizons"].values():
        assert row["the_most_any_treatment_can_win"] <= row["alive_if_the_tumour_were_gone_outright"] + 1e-9
    # And the share falls monotonically with the horizon, because a dog alive at ten years was alive
    # at five and at two.
    shares = [r["horizons"][k]["alive_if_the_tumour_were_gone_outright"]
              for k in ("730 days", "1825 days", "3650 days")]
    assert shares == sorted(shares, reverse=True)


def test_the_superseded_all_cause_prior_is_still_readable_for_comparison():
    """Kept, not deleted: the corrected table reports the old figure beside the new one."""
    i = ns.REMAINING_NATURAL_LIFE_YEARS
    lo, hi = i.dist.interval(1.0)
    assert 1.0 <= float(lo) < float(hi) <= 6.0, "a dog of eleven does not have ten years left"
    assert "35484374" in i.sources
    assert i.grade is ev.Grade.DERIVED


def test_the_prize_table_says_it_prices_an_instantaneous_free_cure():
    worth = ns.what_a_cure_is_worth()
    caveat = worth["the_prize_is_not_the_net_survival_figure"].lower()
    for phrase in ("instantaneous", "ceiling", "net survival"):
        assert phrase in caveat, f"the prize caveat does not say {phrase!r}"


def test_the_prize_is_bounded_per_stage_without_a_stratified_cohort():
    """Wes's bar forbids holding a question open for a measurement; this bounds it from what exists."""
    r = ns.the_prize_by_stage(n=4000)
    rows = r["by_stage"]
    assert set(rows) == {"I", "II", "III", "IV"}
    for name, row in rows.items():
        assert 0.0 <= row["share_of_the_two_year_window_the_dog_keeps_untreated"] <= 1.0
        assert 0.0 <= row["prize_ceiling_at_two_years"] <= 1.0
    # A faster-growing stage keeps less of the window, so the ceiling cannot fall as stage advances.
    order = ["I", "II", "III"]
    for a, b in zip(order, order[1:]):
        assert rows[b]["prize_ceiling_at_two_years"] >= rows[a]["prize_ceiling_at_two_years"], (
            "a stage whose tumour grows faster must not keep more of the two-year window")
    assert "CEILING" in r["how_to_read_it"] or "ceiling" in r["how_to_read_it"]


def test_the_prize_is_priced_against_a_cancer_free_comparator():
    """An all-cause lifespan has the cancer deaths inside it, so pricing a cancer cure on it is circular."""
    free = ns.cancer_free_remaining_life()
    assert free["remaining_years_cancer_free"] > free["remaining_years_all_cause"], (
        "deleting a cause of death cannot shorten remaining life")
    assert free["years_the_old_ceiling_was_hiding"] > 0.5, (
        "the correction moves the comparator by less than half a year, which would make it cosmetic")
    # The fit must reproduce the cohort it was fitted to, within half a year of the published median.
    assert abs(free["fitted_mean_age_at_death_years"] - 12.0) < 1.0


def test_deleting_a_cause_returns_far_less_than_its_share_of_deaths():
    """The dogs saved die of something else, so the gain is the area between the curves.

    This is the guard against the overstatement that makes the whole calculation worth doing: cancer
    is 27 to 33 per cent of deaths, and if the code ever returned anything like 27 per cent of lifespan
    it would be adding the share rather than integrating the curves.
    """
    r = ns.is_this_cancer_part_of_why_dogs_do_not_live_longer(n=60)
    gain = r["years_cancer_costs_the_population"]
    assert 0.3 < gain < 4.0, f"{gain} years is outside anything a cause-deleted table can give"
    share_of_lifespan = gain / r["mean_age_at_death_all_cause_years"]
    assert share_of_lifespan < 0.27, (
        f"the gain is {share_of_lifespan:.1%} of lifespan against a {0.27:.0%} share of deaths; a "
        f"cause-deleted table must return less than the share, not the share itself")
    # ...and the hazard share above the onset age must EXCEED the share of deaths, which is the
    # mechanism that makes the gain substantial rather than negligible.
    assert r["cancer_share_of_the_hazard_above_onset"] > 0.27


def test_per_dog_remaining_life_is_aleatory_and_not_the_spread_around_a_mean():
    """Feeding the epistemic band in as the dog's own variation makes every dog identical."""
    import numpy as _np
    d = ns.draw_cancer_free_remaining_years(11.4, _np.random.default_rng(1), 4000)
    lo, hi = _np.percentile(d, 5), _np.percentile(d, 95)
    assert hi - lo > 3.0, (
        f"per-dog remaining life spans only {hi - lo:.2f} years, which is the width of the uncertainty "
        f"in the MEAN rather than the variation between dogs")
    epistemic = ns.cancer_free_remaining_life(n=2000)["remaining_years_cancer_free_5_95"]
    assert (epistemic[1] - epistemic[0]) < (hi - lo), (
        "the epistemic band is not narrower than the per-dog spread, so the two have been confused")


def test_the_ten_year_row_is_labelled_as_an_extrapolation():
    """It is no longer zero, and a non-zero number outside the fitted range must say so."""
    w = ns.what_a_cure_is_worth()
    label = w["THE_TEN_YEAR_ROW_IS_AN_EXTRAPOLATION_AND_MUST_BE_LABELLED_ONE"].lower()
    for phrase in ("extrapolation", "fitted", "21.4", "23 years"):
        assert phrase in label, f"the ten-year caveat does not mention {phrase!r}"


def test_no_age_based_ceiling_is_presented_as_a_bound():
    """RULE 16. The user barred age as a factor in the search on 2026-12-31.

    Two things must both hold and they pull in opposite directions, which is why this is a test and not
    a comment. The prize table must say on its face that it is withdrawn as a ceiling, and the
    measurement of what removing the disease returns must still be there, because that one answers his
    own question. Deleting both would lose a real result; keeping both unlabelled would keep the barred
    use alive.
    """
    doc = ns.what_a_cure_is_worth.__doc__
    assert "WITHDRAWN AS A CEILING" in doc, (
        "the prize table does not say it is withdrawn as a ceiling, so it reads as a bound")
    assert "RULE 16" in doc
    # And the measurement it is distinguished from must still compute.
    r = ns.is_this_cancer_part_of_why_dogs_do_not_live_longer(n=40)
    assert r["years_cancer_costs_the_population"] > 0.0


def test_the_ten_year_caveat_keeps_the_data_statement_and_drops_the_lifespan_one():
    """A horizon qualified by a lifespan is barred; a figure qualified by its fitted range is required."""
    w = ns.what_a_cure_is_worth()
    label = w["THE_TEN_YEAR_ROW_IS_AN_EXTRAPOLATION_AND_MUST_BE_LABELLED_ONE"]
    assert "extrapolation" in label.lower() and "fitted" in label.lower(), (
        "the statement about the curve's fitted range was removed; that half is required")
    assert "WITHDRAWN UNDER RULE 16" in label, (
        "the lifespan comparison is either still live or was deleted without a marker")


def test_removing_the_cancer_and_slowing_ageing_compound_rather_than_add():
    """WES'S PREMISE FOR THE RESET BAR. Hazard reductions multiply, so each is worth more with the other.

    The test is on the SHAPE, which is what his claim asserts, not on any lifespan: the anti-ageing
    factors are illustrative and ungraded, and a test asserting a predicted age would be asserting a
    number this line has no source for.
    """
    r = ns.do_cancer_removal_and_slower_ageing_compound(n=40)
    assert r["the_gain_grows_as_ageing_slows"], (
        "removing the cancer is not worth more as ageing slows, so the two are adding not compounding")
    gains = [row["years_removing_the_cancer_is_worth_here"]
             for row in r["by_ageing_intervention"].values()]
    assert gains[-1] > gains[0] * 1.2, (
        f"the compounding is only {gains[-1] / gains[0]:.2f}x, which is indistinguishable from adding")
    assert "ILLUSTRATIVE" in r["verdict"], (
        "the ungraded anti-ageing factors are not labelled, so the figures read as predictions")
