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
    assert by_key["bladder_harm_cyclophosphamide_one_day"].organ is T.Organ.BLADDER
    assert by_key["heart_failure_doxorubicin"].organ is T.Organ.HEART
