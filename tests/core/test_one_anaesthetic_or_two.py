from canine_dsp.core import net_survival as ns
from canine_dsp.core import one_anaesthetic_or_two as oa


def test_the_session_question_is_computed_from_specifications_not_waited_for():
    r = oa.one_episode_or_two(n=4000)
    for machine, v in r["by_machine"].items():
        # a real time, not a verdict: the whole distribution is reported
        assert 15.0 < v["minutes_under_median"] < 120.0, machine
        assert v["share_treatable_in_one_episode"] > 0.0
    # the geometry is settled by a field size; the unknown is the dog's tolerance
    assert "anaesthetic tolerance" in r["dominant_unknown"] or "episode may run" in r[
        "dominant_unknown"]
    assert "CLASS ASSUMPTION" in oa.WHAT_EACH_FIGURE_IS["ONE_EPISODE_TOLERABLE_MIN"]


def test_the_two_machines_differ_in_the_way_the_physics_says_they_should():
    r = oa.one_episode_or_two(n=4000)["by_machine"]
    # a C-arm needs a junction for a target longer than its field; a helical machine does not
    assert max(r["C-arm linear accelerator"]["isocentres"]) >= 2
    assert max(r["helical tomotherapy"]["isocentres"]) == 1
    # and pays for it in beam-on time instead, so its median episode is the longer one
    assert (r["helical tomotherapy"]["minutes_under_median"]
            > r["C-arm linear accelerator"]["minutes_under_median"])


def test_the_saving_is_charged_rather_than_recorded_as_uncharged():
    r = oa.the_episode_count_charged(n=4000)
    assert ns.SPINE_SHARES_THE_SESSION is True
    rows = {e.name: e for e in ns.PROGRAMME_OF_RECORD}
    assert rows["anaesthesia, per radiation fraction"].times == r["episodes"][
        "if the spine shares the session"]
    # both ends still reported, so the charge is not a point estimate in disguise
    assert r["death_at_a_year"]["shared"] < r["death_at_a_year"]["separate"]
    assert r["verdict"].startswith("COMPUTED, NOT PARKED")
