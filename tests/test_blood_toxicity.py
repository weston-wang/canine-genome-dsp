"""The exposure unit is declared, the guard fails on a planted fault, and nothing compounds."""

import pytest

from canine_dsp import blood_routes as R
from canine_dsp import blood_toxicity as T
from canine_dsp.blood_ledger import LEDGER
from canine_dsp.blood_catalogue import CATALOGUE


def test_every_declared_exposure_agrees_with_its_ledger_unit():
    assert T.exposure_agrees_with_the_ledger() == ()


def test_the_guard_fails_on_a_planted_fault():
    """A GUARD THAT PASSES EVERYTHING LOOKS EXACTLY LIKE ONE THAT WORKS. Four guards on another
    line of this project passed everything because their patterns matched nothing, so every guard
    here ships with a case proving it fails."""
    planted = (T.Harm("doxorubicin", T.Organ.HEART, "heart_failure_doxorubicin",
                      T.Exposure.PER_CYCLE, T.Denominator.DOGS, "planted"),)
    bad = T.exposure_agrees_with_the_ledger(planted)
    assert bad and bad[0][1] == "exposure"
    planted_eyes = (T.Harm("doxorubicin", T.Organ.HEART, "heart_failure_doxorubicin",
                           T.Exposure.ONCE_PER_COURSE, T.Denominator.EYES, "planted"),)
    bad = T.exposure_agrees_with_the_ledger(planted_eyes)
    assert bad and bad[0][1] == "denominator"


def test_a_whole_course_count_is_not_compounded_over_its_own_cycles():
    """The fault four lines have now made, the largest of them nineteen times over."""
    h = [x for x in T.HARMS if x.key == "heart_failure_doxorubicin"][0]
    assert h.exposure is T.Exposure.ONCE_PER_COURSE
    short = h.share(30.0)
    long = h.share(3650.0)
    assert short == pytest.approx(long), (
        "a whole-course harm must not grow with the length of the course")
    assert short == pytest.approx(LEDGER.for_a_verdict(h.key))


def test_the_eye_figure_is_converted_from_eyes_to_dogs_and_the_conversion_costs():
    """A dog has two eyes, so a share of eyes is not a share of dogs. The conversion must be the
    chance that at least one eye is injured, which is WORSE than the per-eye figure."""
    h = [x for x in T.HARMS if x.denominator is T.Denominator.EYES][0]
    per_eye = LEDGER.for_a_verdict(h.key)
    per_dog = h.share(105.0)
    assert per_dog > per_eye
    assert per_dog == pytest.approx(1.0 - (1.0 - per_eye) ** 2)


def test_an_agent_without_a_harm_figure_is_listed_rather_than_treated_as_harmless():
    missing = T.agents_with_no_harm_figure()
    assert missing, "the gap must be named"
    have = {h.agent for h in T.HARMS}
    for key in missing:
        assert key not in have
    assert len(missing) + len(have) <= len(CATALOGUE) + 1


def test_two_drugs_injuring_one_organ_make_one_injured_dog_not_two():
    rows = T.heaviest_organ(R.EVERYTHING_TODAY)
    for _organ, combined, items in rows:
        if len(items) > 1:
            assert combined < sum(s for _a, _k, s in items)
            assert combined >= max(s for _a, _k, s in items)
            return
    pytest.fail("expected at least one organ carrying two agents")


def test_a_harm_is_charged_to_the_organ_it_injured_and_not_to_its_mechanism():
    """Two lines filed a harm under the mechanism that caused it instead of the organ it injured,
    and both times the real organ's budget looked emptier than it was."""
    by_key = {h.key: h for h in T.HARMS}
    assert by_key["liver_harm_cytarabine_infusion"].organ is T.Organ.LIVER
    assert by_key["marrow_harm_cytarabine_infusion_severe"].organ is T.Organ.MARROW
    assert by_key["bladder_harm_cyclophosphamide_divided_over_three_days"].organ is T.Organ.BLADDER
    assert by_key["heart_failure_doxorubicin"].organ is T.Organ.HEART


def test_every_agent_that_carries_a_kill_also_carries_a_harm():
    """A NEW DEFECT CLASS, from a line that reversed its own headline on it: an agent can be
    charged NOTHING AT ALL because no harm figure was ever sought. Its infused killer cells
    carried almost the whole programme with no harm entry, and the figures were in the SAME PAPER
    as the kill, toxicity being that trial's primary endpoint. Charged, treatment mortality went
    from 0.8% to 13% and the programme fell behind standard care. This test makes the suite fail
    where a harm is absent, rather than letting absent read as zero."""
    charged = {h.agent for h in T.all_harms()}
    missing = [a.key for a in CATALOGUE if a.key not in charged]
    assert not missing, (
        f"these agents are in the catalogue and carry no harm at all: {missing}. An absent harm "
        "figure is not a harmless agent. Source one, or give the agent its delivery class's "
        "assumption and say so in code.")


def test_no_harm_figure_in_the_ledger_is_left_unread():
    """Three times on this line a figure has sat in the model and been read by nothing, each time
    standing in for a maximal assumption. The only harm entries allowed to be unread are the
    disease's own harms at presentation, which are the state the dog starts in rather than
    anything the treatment does."""
    unread = set(T.harms_the_budget_never_reads())
    allowed = {"anaemia_at_presentation", "thrombocytopenia_at_presentation",
               "neutropenia_at_presentation", "neutropenia_at_presentation_high_cohort",
               "pancytopenia_myeloid", "systemic_cost_of_the_intravitreal_route"}
    assert unread <= allowed, f"harm figures nothing reads: {sorted(unread - allowed)}"


def test_a_harm_count_of_none_in_n_is_carried_as_a_bound_and_not_as_zero():
    """`no event in n dogs` is a rate that cannot be excluded, not a zero. Worked out on this line
    for efficacy counts; it applies to harm counts identically."""
    key = "bladder_harm_cyclophosphamide_divided_over_three_days"
    assert LEDGER.entry(key).k == 0
    assert LEDGER.for_a_verdict(key) > 0.0, "a zero count must not be read as no risk"
    assert LEDGER.for_a_verdict(key) < 0.10


def test_the_alternative_schedules_are_reported_rather_than_deleted():
    rows = T.the_schedules_not_chosen()
    assert rows
    by_agent = {}
    for agent, _what, alternative, _chosen_key, chosen in rows:
        by_agent.setdefault(agent, []).append((alternative, chosen))
    # the bladder schedule chosen must be the better one, which is the whole point of recording it
    for alternative, chosen in by_agent["cyclophosphamide"]:
        assert chosen < alternative


def test_the_flattering_half_of_a_disagreement_is_not_taken():
    """Two canine series disagree about whether a slower infusion lowers the anthracycline's heart
    harm. The line uses the 494-dog series, which found NO association and gives the higher
    figure, rather than the 133-dog series that gives the lower one."""
    chosen = [h for h in T.all_harms() if h.agent == "doxorubicin"][0]
    assert chosen.key == "heart_failure_doxorubicin"
    assert (LEDGER.for_a_verdict("heart_failure_doxorubicin")
            > LEDGER.for_a_verdict("heart_failure_doxorubicin_given_over_an_hour"))


def test_the_budget_refuses_a_course_length_its_harm_figures_cannot_price():
    """A ten-year course cannot be priced from whole-course harm counts, so it is refused.

    The alternative is worse than a refusal: the load does not move while the kill grows with the
    days, so the answer would read as priced and would flatter a long course by construction.
    """
    measured = LEDGER.value("course_days_measured_backbone")
    # The measured length is priced.
    T.heaviest_organ(R.BACKBONE, course_days=measured)
    with pytest.raises(T.CourseLengthNotPriced):
        T.heaviest_organ(R.BACKBONE, course_days=3650.0)
    # And it can still be obtained on purpose, which is how the audit demonstrates the shape.
    T.heaviest_organ(R.BACKBONE, course_days=3650.0, allow_unpriced=True)


def test_the_course_length_refusal_bites_both_ways():
    """Bounded from the inputs rather than asserted at a typed length, and checked in both
    directions: just inside the stated tolerance is priced, just outside is refused. A guard that
    only ever refuses, or only ever answers, is a fact about the guard."""
    measured = LEDGER.value("course_days_measured_backbone")
    tolerance = LEDGER.value("course_length_tolerance_fraction")
    inside = measured * (1.0 + tolerance * 0.9)
    outside = measured * (1.0 + tolerance * 1.1)
    T.heaviest_organ(R.BACKBONE, course_days=inside)
    with pytest.raises(T.CourseLengthNotPriced):
        T.heaviest_organ(R.BACKBONE, course_days=outside)
    # Shorter than measured is just as unpriced as longer: the figure has no exposure dimension,
    # so it OVER-charges a short course exactly as it under-charges a long one.
    with pytest.raises(T.CourseLengthNotPriced):
        T.heaviest_organ(R.BACKBONE, course_days=measured * (1.0 - tolerance * 1.1))


def test_harm_is_invariant_to_course_length_while_kill_is_not():
    """The shape itself, pinned so that no later reader can take a long course as priced."""
    measured = LEDGER.value("course_days_measured_backbone")
    loads = {T.heaviest_organ(R.BACKBONE, course_days=d, allow_unpriced=True)[0][1]
             for d in (measured, measured * 10.0, measured * 30.0)}
    assert len(loads) == 1, "a harm with an exposure dimension would move this"


def test_a_per_course_only_harm_table_is_what_makes_a_hold_unpriceable():
    """Asserts the LINK, not the present state, so that adding a per-cycle figure does not fail a
    test for being an improvement. Either every harm is a whole-course count -- and then a course
    of another length cannot be priced -- or one carries an exposure, and then the compounding
    code in Harm.share is reached and a hold becomes scoreable."""
    exposures = {h.exposure for h in T.all_harms()}
    only_per_course = exposures == {T.Exposure.ONCE_PER_COURSE}
    measured = LEDGER.value("course_days_measured_backbone")
    if only_per_course:
        with pytest.raises(T.CourseLengthNotPriced):
            T.heaviest_organ(R.BACKBONE, course_days=measured * 10.0)
    else:
        # A rate that compounds must give a DIFFERENT load over a longer course.
        short = T.heaviest_organ(R.BACKBONE, course_days=measured, allow_unpriced=True)[0][1]
        long = T.heaviest_organ(R.BACKBONE, course_days=measured * 10.0,
                                allow_unpriced=True)[0][1]
        assert long > short
