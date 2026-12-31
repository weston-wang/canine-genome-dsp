"""The three gates, and the proof that each one bites."""

import math

import pytest

from canine_dsp.bone import gates as g


def test_every_gate_is_handed_a_case_it_must_reject():
    checks = g.verify_the_gates_bite()
    assert checks["a programme ahead at every point passes"] is True
    assert checks["a programme ahead only at the end is rejected"]


# ---- the growth bar -------------------------------------------------------------------------

def test_the_growth_bar_is_derived_not_typed():
    out = g.growth_bar(draws=4000)
    per_day = out["per_day"]
    assert 0.05 < per_day["median"] < 0.15
    assert per_day["p05"] < per_day["median"] < per_day["p95"]
    assert math.isclose(out["doubling_days"]["median"], math.log(2) / per_day["median"])
    assert all(q in out["grades"] for q in
               ("days from the deposits becoming visible to death",))


def test_no_input_of_the_growth_bar_is_ungraded_or_unsourced():
    for q in (g.TIME_FROM_VISIBLE_TO_DEATH, g.BURDEN_WHEN_FIRST_VISIBLE, g.BURDEN_THAT_KILLS,
              g.BURDEN_AT_START_UNDER_EARLY_DETECTION, g.ANAESTHETIC_DEATH_PER_EPISODE,
              g.SURGICAL_DEATH_BOUND, g.COMPARATOR_MEDIAN, g.COMPARATOR_SHAPE):
        assert q.grade in g.GRADES, q.name
        # an input with no citation may not pass as measured: it has to be graded a stated prior
        assert ("PMID" in q.source or "rule of three" in q.source
                or q.grade == g.STATED_PRIOR), q.name
        assert q.direction, q.name            # which way an error points must be stated
        assert q.low <= q.high


def test_the_interval_is_the_dominant_unknown_and_it_is_the_measured_one():
    shares = g.growth_bar(draws=8000)["variance_share"]
    dominant = next(iter(shares))
    assert dominant == "days from the deposits becoming visible to death"
    assert g.TIME_FROM_VISIBLE_TO_DEATH.grade == g.MEASURED_IN_THIS_DISEASE
    assert abs(sum(shares.values()) - 1.0) < 1e-9


def test_the_independent_check_lands_inside_the_swept_range():
    out = g.growth_bar(draws=8000)
    assert out["independent_check"]["inside_the_swept_range"]
    assert "PMID 10342286" in out["independent_check"]["source"]


def test_a_draw_with_no_growth_in_it_raises():
    with pytest.raises(g.UnknownName):
        g.growth_per_day(0.0, 8.0, 11.0)
    with pytest.raises(g.UnknownName):
        g.growth_per_day(100.0, 11.0, 11.0)
    with pytest.raises(g.UnknownName):
        g.growth_per_day(100.0, 12.0, 11.0)


def test_the_radiographic_threshold_is_used_for_a_radiographic_interval():
    # the cohorts that supply the interval staged relapse by radiograph, so the radiographic
    # threshold belongs in the derivation and the CT figure does not
    assert g.BURDEN_WHEN_FIRST_VISIBLE.low > g.BURDEN_AT_START_UNDER_EARLY_DETECTION.high + 1.5
    assert "radiograph" in g.BURDEN_WHEN_FIRST_VISIBLE.name
    assert "CT" in g.BURDEN_AT_START_UNDER_EARLY_DETECTION.name


# ---- the day-zero charge --------------------------------------------------------------------

@pytest.mark.parametrize("episodes", [1, 2, 6, 10])
def test_the_day_zero_charge_is_per_episode(episodes):
    out = g.day_zero_charge(episodes)
    assert out["episodes"] == episodes
    assert 0.0 < out["median"] < 0.1
    assert out["p05"] < out["median"] < out["p95"]


def test_more_procedures_cost_more():
    medians = [g.day_zero_charge(n)["median"] for n in (1, 2, 6, 10)]
    assert medians == sorted(medians)
    assert medians[-1] > medians[0]


def test_a_negative_number_of_procedures_raises():
    with pytest.raises(g.UnknownName):
        g.day_zero_charge(-1)


def test_the_sick_dog_figure_is_not_used():
    # the patient model is derived, not used as a discount: the healthy bracket is the floor and
    # the whole-cohort figure the ceiling, and the sick-dog figure appears nowhere as a bound
    assert g.ANAESTHETIC_DEATH_PER_EPISODE.low == 0.0005
    assert g.ANAESTHETIC_DEATH_PER_EPISODE.high == 0.0017
    assert "1.33%" in g.ANAESTHETIC_DEATH_PER_EPISODE.source     # stated
    assert "NOT used" in g.ANAESTHETIC_DEATH_PER_EPISODE.direction


def test_the_surgical_bound_says_it_is_a_statement_about_cohort_size():
    assert "SIZE of the published series" in g.SURGICAL_DEATH_BOUND.direction
    assert g.SURGICAL_DEATH_BOUND.low == 0.0


def test_the_complication_that_points_the_other_way_is_carried():
    statement, source, caveat = g.INFECTION_IS_NOT_ONLY_A_COST
    assert "685" in statement and "289" in statement
    assert "PMID 16911152" in source
    assert "NOT scored as a benefit" in caveat


# ---- the comparator -------------------------------------------------------------------------

def test_an_input_with_no_measurement_is_graded_a_stated_prior():
    unsourced = [q for q in (g.TIME_FROM_VISIBLE_TO_DEATH, g.BURDEN_WHEN_FIRST_VISIBLE,
                             g.BURDEN_THAT_KILLS, g.ANAESTHETIC_DEATH_PER_EPISODE,
                             g.SURGICAL_DEATH_BOUND, g.COMPARATOR_MEDIAN, g.COMPARATOR_SHAPE)
                 if "PMID" not in q.source and "rule of three" not in q.source]
    # The comparator's shape used to be the one unsourced quantity here. It is now identified
    # from ten measured survival shares across five arms, so nothing in this list is unsourced.
    assert [q.name for q in unsourced] == []
    assert g.COMPARATOR_SHAPE.grade == g.MEASURED_IN_THIS_DISEASE
    assert "PMID 33753454" in g.COMPARATOR_SHAPE.source
    assert "PMID 1577656" in g.COMPARATOR_SHAPE_UNTREATED.source
    assert g.COMPARATOR_MEDIAN.grade == g.MEASURED_IN_THIS_DISEASE
    assert "PMID 33753454" in g.COMPARATOR_MEDIAN.source      # the pointer sits with the claim


def test_the_comparator_is_a_curve_not_a_median():
    curve = g.comparator_curve()
    assert set(curve) >= {30, 90, 180, 365, 730}
    days = sorted(curve)
    for a, b in zip(days, days[1:]):
        assert curve[a]["highest"] >= curve[b]["highest"]
        assert curve[a]["lowest"] >= curve[b]["lowest"]
    # A falling hazard is flatter at both ends: 85.6% at 30 days, not over 90%.
    assert curve[30]["lowest"] > 0.8
    # A falling hazard has a long tail, so ten years is no longer off the comparator's curve
    # entirely: 3.0% at the generous end, which RAISES the ten-year bar rather than lowering it.
    assert 0.01 < curve[3650]["highest"] < 0.05


def test_a_programme_ahead_only_at_the_end_fails():
    out = g.beats_standard_care({30: 0.80, 90: 0.75, 180: 0.70, 365: 0.60, 730: 0.50})
    assert not out["passes"]
    # With the harder per-arm comparator this programme is behind at 30 and 90 days; by 180 it
    # is level, because the comparator's own early curve is flatter.
    assert [d for d, _ in out["behind_at"]] == [30, 90]
    assert out["worst_point"][0] in (30, 90)


def test_a_programme_ahead_everywhere_passes():
    days = (30, 90, 180, 365, 730)
    against = g.beats_standard_care({d: 0.0 for d in days})["comparator_at"]
    curve = {d: min(0.999, against[d] + 0.05) for d in days}
    assert g.beats_standard_care(curve)["passes"]


def test_the_gate_takes_the_hardest_comparator_at_each_day_not_one_fixed_end():
    """Which end of the shape is demanding changes with the day, so neither end is the default."""
    days = (30, 365, 730)
    at = g.beats_standard_care({d: 0.0 for d in days})["comparator_at"]
    for d in days:
        corners = [g.survival(d, m, k)
                   for m in (g.COMPARATOR_MEDIAN.low, g.COMPARATOR_MEDIAN.high)
                   for k in (g.COMPARATOR_SHAPE.low, g.COMPARATOR_SHAPE.high)]
        assert at[d] == pytest.approx(max(corners))
    # and the two ends disagree about which is harder, which is why a fixed end would be wrong
    early = g.survival(30, 321.0, g.COMPARATOR_SHAPE.high) - g.survival(
        30, 321.0, g.COMPARATOR_SHAPE.low)
    late = g.survival(730, 321.0, g.COMPARATOR_SHAPE.high) - g.survival(
        730, 321.0, g.COMPARATOR_SHAPE.low)
    assert early > 0 > late


def test_a_programme_at_the_comparator_exactly_passes_and_just_below_fails():
    at = g.beats_standard_care({365: 0.0})["comparator_at"][365]
    assert g.beats_standard_care({365: at})["passes"]
    assert not g.beats_standard_care({365: at - 0.001})["passes"]


def test_an_empty_programme_cannot_be_scored():
    with pytest.raises(g.UnknownName):
        g.beats_standard_care({})


def test_every_arm_of_standard_care_names_its_cohort_and_source():
    for name, (median, dogs, source) in g.ARMS.items():
        assert median > 0 and dogs > 0
        assert "PMID" in source, name
    assert g.ARMS["nothing beyond pain relief"][0] < g.ARMS["amputation and carboplatin"][0]


def test_the_survival_function_refuses_a_nonsense_curve():
    for args in ((30, 0.0, 1.0), (30, 300.0, 0.0), (-1, 300.0, 1.0)):
        with pytest.raises(g.UnknownName):
            g.survival(*args)


def test_the_gates_are_fixed_before_any_treatment_is_entered():
    out = g.the_gates()
    assert set(out) == {"growth", "day_zero_for_one_amputation", "comparator",
                        "burden_at_start_under_early_detection"}
    # nothing in this module may name a treatment: a gate that knows the programme can be tuned
    import inspect
    text = inspect.getsource(g)
    for drug in ("carboplatin dose", "mg/m2", "kill rate ="):
        assert drug not in text


# ---- the day-zero charge is conditioned on the dog, not averaged over a cohort -----------------

def test_the_charge_is_conditioned_and_the_two_dogs_are_not_averaged():
    """A sibling line found the same schedule giving 1.4% mortality in an early-stage dog and
    28.5% in a late-stage one, where one cohort figure of about 4% hid both."""
    out = g.day_zero_charge_conditioned(25)
    well = out["the_dog_this_line_treats"]["median"]
    ill = out["a_dog_already_systemically_ill"]["median"]
    assert well < 0.06 < ill
    assert out["ratio_of_medians"] > 5
    assert "different dogs" in out["why_not_averaged"]


def test_the_ill_dog_figure_is_measured_and_deliberately_not_the_case():
    q = g.ANAESTHETIC_DEATH_IF_THE_DOG_IS_ILL
    assert q.grade == g.MEASURED_IN_DOGS
    assert "NOT treating" in q.direction
    assert q.low == q.high == 0.0133


def test_the_gap_between_the_two_dogs_widens_with_the_number_of_procedures():
    few = g.day_zero_charge_conditioned(1)["ratio_of_medians"]
    many = g.day_zero_charge_conditioned(25)["ratio_of_medians"]
    assert many > few


def test_the_sign_of_the_coupling_is_stated_with_the_derivation_that_sets_it():
    c = g.HOW_THIS_BAR_WAS_DERIVED
    assert "traverse" in c["method"]
    assert c["so_the_coupling"].startswith("COMPOUNDS")
    assert "cancel" in c["what_would_remove_the_coupling"]
    assert "not independent" in c["the_consequence_for_the_clearance_arithmetic"].lower()


def test_the_growth_rate_is_carried_per_stratum():
    o = g.growth_bar_per_stratum()
    strata = o["by_stratum"]
    assert len(strata) == 2
    worst = strata["proximal humerus, raised alkaline phosphatase"]
    best = strata["no proximal humerus, normal alkaline phosphatase"]
    assert worst["median_rate"] > o["one_rate_for_every_dog"] > best["median_rate"]
    assert 1.5 < o["spread_between_the_best_and_worst_stratum"] < 1.7
    assert worst["doubling_days"] < best["doubling_days"]
    # The intervals are measured under treatment, so the spread is a ceiling, and the record
    # must say so rather than presenting it as a growth difference.
    assert "CEILINGS" in o["the_ratio_is_an_upper_bound_on_the_growth_difference"]
    assert "PMID 33753454" in o["source"]
