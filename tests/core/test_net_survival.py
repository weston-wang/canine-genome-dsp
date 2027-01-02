"""Treatment mortality scored against the disease, not against a cap."""

import random

import pytest

from canine_dsp.core import net_survival as ns


def test_the_mortality_term_is_actually_consulted():
    """THE REGRESSION GUARD. If this ever passes trivially, the term has stopped being read."""
    r = ns.the_gate_bites(n=8000)
    assert r["the_term_is_read"]
    assert r["with_the_mortality_term_removed"] > r["with_the_mortality_term_present"]
    # And directly: removing every episode must change the answer.
    assert ns.score("x", 1.0, episodes=(), n=4000, include_marizomib=False
                    ).alive_under_the_programme > ns.score("y", 1.0, n=4000
                                                           ).alive_under_the_programme


def test_a_programme_that_should_fail_the_gate_is_rejected():
    """The same procedural burden with no effective agent behind it."""
    r = ns.the_gate_bites(n=8000)
    # WITHIN A YEAR it passes; AT TEN YEARS it does not, because a held disease resumes when the
    # budget forces the course to stop. Both are asserted so neither can be quoted alone.
    assert r["programme_of_record_passes_at_every_horizon_within_a_year"]
    assert not r["programme_of_record_passes_at_ten_years"]
    assert not r["procedure_heavy_no_agent_passes"]
    assert r["procedure_heavy_no_agent_worst_gain_over_standard_of_care"] < 0


def test_mortality_scales_with_the_schedule_and_not_only_with_the_drugs():
    """This is what a single cohort percentage cannot do."""
    rng = random.Random(3)
    few = tuple(e for e in ns.PROGRAMME_OF_RECORD if e.times <= 1)
    many = ns.PROGRAMME_OF_RECORD
    a = sum(ns.treatment_death(few, rng) for _ in range(3000)) / 3000
    b = sum(ns.treatment_death(many, rng) for _ in range(3000)) / 3000
    assert b > a
    assert sum(e.times for e in many) > sum(e.times for e in few)


def test_no_component_is_a_bare_point_estimate():
    """Every episode carries a denominator or is drawn from the stratified anaesthetic range."""
    for e in ns.PROGRAMME_OF_RECORD:
        assert e.cohort > 0 or e.conditioning == (1.0, 1.0)
        assert len(e.why) > 40 and len(e.source) > 20


def test_the_patient_model_is_never_applied_as_a_discount():
    """Wes set the patient as otherwise healthy. DERIVED, not discounted.

    No conditioning range may run below 1.0, because a multiplier under one is a discount on a
    published rate, and the only cohort that stratifies at all (physical status, for anaesthesia)
    puts a dog with an intracranial mass in the SICK band rather than the healthy one.
    """
    for e in ns.PROGRAMME_OF_RECORD:
        assert e.conditioning[0] >= 1.0, f"{e.name} discounts a published rate"
        assert e.conditioning[0] <= e.conditioning[1]
    assert ns.ANAESTHETIC_RATE_RANGE[0] > 0.0005, (
        "the healthy-dog rate of 0.05% must not be the floor: the tumour's own contribution stays")
    r = ns.whole_course_before_and_after(n=6000)
    assert r["direction"] == "UP", "the patient model must not have flattered the programme"
    assert set(r["rows_resting_on_a_PUBLISHED_stratification"])


def test_the_harm_table_sums_one_kind_of_event():
    """Category audit: a death, attributable, in a dog, over a denominator that had that episode."""
    audit = ns.HARM_TABLE_CATEGORY_AUDIT
    offenders = [e.name for e in ns.PROGRAMME_OF_RECORD if e.species != "dog"]
    assert offenders == ["mebendazole"], offenders
    assert set(audit["rows_that_fail"]) == set(offenders)
    # The one mismatch must be in the over-charging direction, or it cannot be kept as it stands.
    meb = next(e for e in ns.PROGRAMME_OF_RECORD if e.name == "mebendazole")
    assert meb.deaths == 0
    assert "grade 3 or grade 4" in audit["what_is_NOT_in_this_table_and_must_not_be"]


def test_the_gate_is_a_curve_and_not_an_endpoint():
    """A dog killed during induction is not redeemed by a better one-year number."""
    assert len(ns.TIME_GRID_DAYS) >= 4 and min(ns.TIME_GRID_DAYS) <= 30.0
    curve = ns.score_curve("programme of record", 1.0, n=4000)
    assert len(curve.points) == len(ns.TIME_GRID_DAYS)
    # Mortality is front-loaded, so WITHIN A YEAR the earliest checkpoint is the hardest one. That
    # was asserted of the whole grid until Wes's ten-year bar was added, and it is no longer true of
    # the whole grid: at ten years a holding programme and standard of care are both at zero, so the
    # worst point is the latest and the comparison there is degenerate rather than informative.
    # Keeping both assertions is what stops either fact being quoted as the other.
    year = ns.score_curve("programme of record", 1.0, n=4000, grid=ns.WITHIN_A_YEAR_GRID)
    assert year.worst.horizon_days == min(ns.WITHIN_A_YEAR_GRID)
    assert curve.worst.horizon_days == 3650.0
    assert curve.points[-1].alive_under_the_programme == 0.0
    # And a programme passing only at the endpoint must be rejected by the curve.
    assert not ns.score_curve("no agent", 0.0, episodes=ns.PROCEDURE_HEAVY_NO_AGENT,
                              n=4000, include_marizomib=False).passes


def test_the_gate_is_standard_of_care_and_no_treatment_is_only_the_magnitude():
    """Against doing nothing the constraint cannot bind in a uniformly fatal disease."""
    r = ns.the_comparator_is_the_whole_gate(n=1500)
    lo = r["lowest_disease_control_that_beats_no_treatment_at_every_horizon"]
    hi = r["lowest_disease_control_that_beats_standard_of_care_at_every_horizon"]
    assert lo is not None and hi is not None
    assert hi > lo, "if the two comparators agreed, the choice of comparator would not matter"
    assert ns.STANDARD_OF_CARE_MEDIAN_DAYS[0] > ns.UNTREATED_MEDIAN_DAYS[1] - 6
    assert "31919895" in ns.STANDARD_OF_CARE_SOURCE


def test_the_sweep_share_is_not_treated_as_a_cure_fraction():
    """The category error this module declines to make."""
    assert "EPISTEMIC" in ns.WHAT_CONTROL_SHARE_IS_NOT["the_error"]
    assert "refuses to pick" in ns.WHAT_CONTROL_SHARE_IS_NOT["what_this_module_does_about_it"]
    assert "swept share" in ns.score.__doc__


def test_both_comparators_are_the_right_kind_of_dog():
    """Both arms now come from the same 102-dog cohort of this disease at this site."""
    lo, hi = ns.UNTREATED_MEDIAN_DAYS
    assert (lo, hi) == (3.0, 22.0), "69 days was brain tumours of all types: the wrong dogs"
    assert ns.STANDARD_OF_CARE_MEDIAN_DAYS == (17.0, 97.0)
    assert "19453368" in ns.__doc__ and "localized" in ns.__doc__.lower(), (
        "the excluded cohort and the reason for excluding it must stay on the record")
    rng = random.Random(5)
    s = [ns.untreated_survival(rng) for _ in range(2000)]
    assert max(s) < 0.05, "a year on palliative care alone should be close to nobody"


def test_the_unresolvable_agent_is_swept_not_zeroed():
    assert ns.MARIZOMIB_RATE_RANGE[1] > 0
    assert "attributable" in ns.MARIZOMIB_UNRESOLVABLE
    rng = random.Random(1)
    with_it = sum(ns.treatment_death(rng=rng) for _ in range(2000)) / 2000
    without = sum(ns.treatment_death(rng=rng, include_marizomib=False)
                  for _ in range(2000)) / 2000
    assert with_it > without


def test_the_operation_is_scored_on_net_survival_rather_than_against_a_cap():
    d = ns.debulking_on_its_own_terms(n=6000)
    assert d["cost_of_the_operation_in_treatment_deaths"] > 0
    assert d["net_survival_gain_with_debulking"] > 0
    assert "0.055/day bar is measured in dogs who HAD the operation" in d["but_the_growth_bar_without_it"]


def test_age_is_not_a_factor_in_the_search_and_the_line_is_drawn_in_code():
    """Wes, 2026-12-31. The form test matters more than the rule: a qualification that the dog has
    less life than the horizon is barred; one that a figure lies beyond the fitted range is required."""
    a = ns.AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH
    assert "could not live that long anyway" in a["barred"]
    assert "beyond the range the" in a["barred"], "the required form must be stated, not only the barred one"
    assert "toxicity budget" in a["untouched"]
    assert "MEASURED survival curve" in a["the_comparator_was_checked_too"], (
        "removing age from the search is not removing it from a competing risk")
    assert "read by nothing" in a["no_exclusion_here_rests_on_a_lifespan"]


def test_the_comparators_are_read_from_the_anchor_and_not_restated():
    """presentation's docstring says the presentation is defined once there and everything else reads
    it. These two comparators were RESTATED here, and presentation's copies were read by nothing but
    their own test -- the growth bar's defect in a second place, found by checking the claim itself.

    Asserts the READ rather than the value: equal numbers are what made this latent for so long.
    """
    import ast
    import pathlib

    from canine_dsp.core import net_survival as ns
    from canine_dsp.core import presentation as p

    assert ns.STANDARD_OF_CARE_MEDIAN_DAYS == (17.0, 97.0)
    assert ns.UNTREATED_MEDIAN_DAYS == (3.0, 22.0)

    # Neither may be a literal tuple again: that is the state this repair left behind.
    tree = ast.parse(pathlib.Path(ns.__file__).read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            names = [t.id for t in node.targets if isinstance(t, ast.Name)]
            if {"STANDARD_OF_CARE_MEDIAN_DAYS", "UNTREATED_MEDIAN_DAYS"} & set(names):
                assert isinstance(node.value, ast.Call), (
                    f"{names} must be read from the anchor, not restated as a literal interval")

    # And the anchor's interval must still agree with the median it belongs to.
    assert "95% CI 17-97" in p.MEDIAN_SURVIVAL_DEFINITIVE.source
    assert "95% CI 3-22" in p.MEDIAN_SURVIVAL_PALLIATIVE.source


def test_the_gate_survives_every_curve_shape_and_the_exponential_is_not_an_end_of_the_range():
    """The comparator turns a median into an exponential curve, which is a SHAPE and was the gate's one
    unexamined premise. On another line of this project an assumed functional form decided a whole row.

    Asserts the PROOF (every shape passes) and the HONESTY (the exponential is interior, and the
    exposure is one-sided), not the margin's value.
    """
    from canine_dsp.core import net_survival as ns

    out = ns.the_curve_shape_priced_rather_than_assumed(n=4_000)
    rows = out["the_rows"]

    assert all(r["passes"] for r in rows.values()), (
        "the verdict must hold at every admissible shape, which is a proof over a range; a shape that "
        "fails would make the gate conditional on an unsourced premise")
    assert all(r["worst_horizon_days"] == 30.0 for r in rows.values()), (
        "the shape must move the SIZE of the margin and not WHICH point decides; a moving binding "
        "horizon would be a different finding and must not pass as this one")

    gains = [rows[k]["worst_gain"] for k in sorted(rows)]
    assert gains == sorted(gains, reverse=True), "the margin is monotone decreasing in k"
    assert min(gains) > 0.0

    # The exponential must stay INTERIOR: a premise read at an end of its own range is this project's
    # recurring defect, and saying so is the difference between a priced premise and a flattering one.
    ks = sorted(rows)
    assert ks[0] < 1.0 < ks[-1], "k = 1 must be swept from both sides, not anchored at an end"
    interior = out["*** THE EXPONENTIAL SITS IN THE MIDDLE OF THE RANGE, NOT AT AN END ***"]
    assert "as wrong as calling it generous" in interior
    assert "confidence interval on the MEDIAN" in interior, (
        "the published interval is on the median, not on individual survival, so it does not bound the "
        "hazard's shape; claiming it does would turn an unsourced premise into a sourced one")

    one_sided = out["*** THE EXPOSURE IS ONE-SIDED, WHICH IS WHY THE MARGIN IS MONOTONE ***"]
    assert "not protected" in one_sided, (
        "at full control only the comparator carries a shape term, so the monotonicity is a property "
        "of the asymmetry rather than evidence that the result is robust")

    # And the by-hand estimate that was nearly reported instead must stay on the record.
    assert "A by-hand subtraction is not a re-run" in out["AND_I_NEARLY_REPORTED_AN_ESTIMATE_INSTEAD"]
