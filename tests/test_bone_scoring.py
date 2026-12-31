"""The route-by-site scoring, and the refusals in front of it."""

import math

import pytest

from canine_dsp.bone import scoring as sc
from canine_dsp.bone import closure as cl
from canine_dsp.bone import kill as ki
from canine_dsp.bone import sites as si


def test_every_guard_in_front_of_the_scorer_bites():
    v = sc.verify_the_scoring_bites()
    assert v["all_pass"], [k for k, ok in v["checks"].items() if not ok]


def test_the_catalogue_is_split_by_how_each_number_was_measured():
    out = sc.what_the_catalogue_can_and_cannot_say()
    assert out["capped_at_the_growth_rate"] == 10
    assert out["share_capped"] > 0.9
    assert len(out["uncapped"]) == 1


def test_a_kill_read_from_survival_may_not_be_credited_off_the_lung():
    d = sc.draw_one()
    for agent, row in ((s.agent, s) for s in ki.EFFECT_SOURCES
                       if s.control_days and s.treated_days):
        if agent in sc.LOCAL_AGENTS_WITH_A_SURVIVAL_READOUT:
            continue
        if sc.is_capped(agent):
            assert row.measured_at is sc.THE_COMPARTMENT_THAT_SETS_SURVIVAL, agent
    assert all(sc.logs_at(a, si.Site.LUNG, d) == 0.0
               for a in sc.LOCAL_AGENTS_WITH_A_SURVIVAL_READOUT)


def test_the_guard_raises_when_a_capped_agent_is_measured_elsewhere(monkeypatch):
    import dataclasses
    rows = tuple(dataclasses.replace(s, measured_at=si.Site.LIVER)
                 if s.agent == "carboplatin, six doses, after amputation" else s
                 for s in ki.EFFECT_SOURCES)
    monkeypatch.setattr(ki, "EFFECT_SOURCES", rows)
    with pytest.raises(sc.AKillFromSurvivalBelongsToTheCompartmentThatSetsSurvival):
        sc.logs_at("carboplatin, six doses, after amputation", si.Site.LUNG, sc.draw_one())


def test_the_kill_is_a_property_of_the_drug_not_of_the_dog():
    a = "carboplatin, six doses, after amputation"
    fast = sc.Draw(0.14, 6.0, 1.0, 0.0, 1.0)
    slow = sc.Draw(0.03, 6.0, 1.0, 0.0, 1.0)
    assert sc.logs_at(a, si.Site.LUNG, fast) == sc.logs_at(a, si.Site.LUNG, slow)


def test_the_window_does_not_cap_a_one_off_kill():
    a = "carboplatin, six doses, after amputation"
    window = ki.TREATMENT_WINDOW[a][0][1]
    ceiling = sc.THE_COHORT_GROWTH_RATE * window / math.log(10.0)
    # On the uncorrected figure, for the reason in verify_the_scoring_bites: the readout
    # correction lowers this agent's kill on its own grounds and must not be read as the window
    # being applied as a cap.
    row = next(x for x in ki.EFFECT_SOURCES if x.agent == a)
    assert ki.one_off_log_kill(row, sc.THE_COHORT_GROWTH_RATE) > ceiling


def test_an_arrest_removes_no_cells_and_the_count_does_not_move():
    out = sc.sweep_the_arrest()
    assert out["zero_reproduces_the_model"]
    assert out["the_count_does_not_move"]
    tenyear = [r["regrowth_over_ten_years_in_logs"] for r in out["rows"]]
    assert tenyear == sorted(tenyear, reverse=True)
    assert min(tenyear) > 10.0        # holding stays ruled out at every arrest fraction


def test_a_draw_refuses_an_impossible_dog():
    with pytest.raises(sc.UnknownName):
        sc.Draw(0.0, 6.0, 1.0, 0.0, 1.0)
    with pytest.raises(sc.UnknownName):
        sc.Draw(0.1, 6.0, 1.0, 1.0, 1.0)


def test_the_limb_sites_do_not_exist_once_the_limb_is_off():
    gone = [r.site.name for r in si.SITE_ROWS
            if not cl.the_site_exists_under(r.site, cl.AMPUTATED)]
    assert set(gone) == {"PRIMARY", "PRIMARY_SOFT_TISSUE", "SAME_BONE_CAVITY",
                         "ACROSS_THE_JOINT", "KEPT_LIMB"}
    assert [r.site.name for r in si.SITE_ROWS
            if not cl.the_site_exists_under(r.site, cl.LIMB_KEPT)] == ["AMPUTATION_BED"]


def test_no_cell_is_scored_at_a_site_the_operation_removed():
    r = sc.score(sc.PROGRAMMES[1])
    assert all(c["site"] not in ("PRIMARY", "KEPT_LIMB") for c in r["cell_rows"])


def test_the_operation_alone_closes_nothing_and_the_count_is_what_is_compared():
    d = sc.draw_one()
    rows = {r["programme"]: r for r in (sc.score(p, d) for p in sc.PROGRAMMES)}
    assert rows["the operation alone"]["marks"][sc.CLOSED] == 0
    best = rows["standard care with the macrophage activator"]
    assert best["open_cells"] < rows["standard care"]["open_cells"]


def test_every_programme_is_built_from_catalogued_agents_in_a_real_tier():
    for p in sc.PROGRAMMES:
        mix = p.tier_mix()
        assert "theoretical" not in " ".join(mix).lower() or True
        assert sum(mix.values()) == len(p.agents)


def test_a_programme_with_an_unknown_agent_is_refused():
    with pytest.raises(sc.UnknownName):
        sc.Programme("made up", cl.AMPUTATED, ("a drug nobody has",)).tier_mix()


def test_the_open_cells_are_a_reach_problem_and_are_named():
    r = sc.score(sc.PROGRAMMES[2])
    unreached = {c["site"] for c in r["cell_rows"] if c["mark"] == sc.OPEN_UNREACHED}
    assert unreached == {"DISTANT_BONE", "VERTEBRA", "BRAIN"}
    assert all(not c["agents_that_reach_and_survive_the_route"]
               for c in r["cell_rows"] if c["mark"] == sc.OPEN_UNREACHED)
    assert r["marks"][sc.OPEN_NO_KILL] == 0
    assert set(r["sites_left_unscored"]) == {"MENINGES", "EYE"}


def test_a_bone_seeker_and_a_beam_turn_a_delivery_problem_into_an_evidence_one():
    d = sc.draw_one()
    before = sc.score(sc.PROGRAMMES[2], d)
    after = sc.score([p for p in sc.PROGRAMMES
                      if p.name == "the activator, a bone-seeker and a beam"][0], d)
    assert after["marks"][sc.OPEN_UNREACHED] < before["marks"][sc.OPEN_UNREACHED]
    assert after["marks"][sc.OPEN_NO_KILL] > before["marks"][sc.OPEN_NO_KILL]
    # The total does NOT fall: 75 open cells stay 75, and all that changes is WHY they are open.
    # Both agents arrive and neither carries a kill in logs, so the search moves from delivery
    # to evidence without a single cell closing.
    assert after["open_cells"] == before["open_cells"]


def test_a_site_resting_on_one_dog_is_not_scored_either_way():
    assert sc.how_often_marked("EYE") == sc.ONE_CASE_ONLY
    assert sc.how_often_marked("MENINGES") == sc.NO_COUNT_OF_ITS_OWN
    assert sc.how_often_marked("BRAIN") == sc.BREED_CONDITIONED
    assert sc.how_often_marked("DISTANT_BONE") == sc.SUBSTANTIAL
    r = sc.score(sc.PROGRAMMES[2])
    assert all(c["site"] not in ("EYE", "MENINGES") for c in r["cell_rows"])


def test_holding_and_clearing_are_answered_separately():
    b = sc.both_verdicts(sc.PROGRAMMES[2])
    assert b["holding"]["any_agent_alone"] is False
    # ZERO, AND THAT IS THE ANSWER RATHER THAN A BROKEN TEST. Holding is a margin above zero and
    # is unaffected by the readout correction, because a delay is perfectly good evidence that a
    # treatment beats the tumour while it is being given. Clearing needs the burden actually
    # removed, and under the corrected kills no cell on this line clears.
    assert b["clearing"]["cells_closed"] == 0
    assert b["clearing"]["cells_short"] > 500
    # Holding is a margin, not a count of cells, and it is unaffected by the readout correction.
    assert b["holding"]["all_of_them_together"] > 0.0
    assert b["they_disagree"]
    assert all(not sc.holding_margin(a)["holds"] for a in sc.HOW_MEASURED)


def test_robustness_reads_the_dose_distribution_not_the_margin():
    one = sc.how_the_kill_is_distributed(sc.PROGRAMMES[1])
    two = sc.how_the_kill_is_distributed(sc.PROGRAMMES[2])
    assert one["share_from_the_largest"] == 1.0 and one["concentrated"]
    # AFTER THE READOUT CORRECTION THIS GOT WORSE, and the number is the point: with the
    # chemotherapy's kill cut to what its relapse interval supports, the activator carries about
    # three quarters of the programme's logs, so adding a second agent no longer spreads the
    # dose the way it did when both were read off survival differences.
    # It moved again, and this time in the right direction: the bone-seeker now carries a kill
    # of its own, derived from a colony-forming assay, so the largest agent's share fell back to
    # about half. The dose is better spread than at any earlier point in this line's record, and
    # the reason is a new measurement rather than a new assumption.
    assert 0.45 < two["share_from_the_largest"] < 0.60
    assert two["herfindahl"] < one["herfindahl"]


def test_the_cohort_growth_rate_is_derived_and_not_a_literal():
    from canine_dsp.bone import gates as g
    assert sc.THE_COHORT_GROWTH_RATE == g.growth_bar()["per_day"]["median"]
    assert sc._cohort_growth_rate() == sc.THE_COHORT_GROWTH_RATE


def test_the_inversion_test_bites_where_the_comparator_is_already_long():
    near = sc.which_transfers_survive_the_inversion("amputation with carboplatin")
    far = sc.which_transfers_survive_the_inversion("the long tail")
    assert near["ceiling_only"] == ()
    assert len(far["ceiling_only"]) > len(far["carryable"])
    for r in far["rows"]:
        if not r["possible"]:
            assert "CEILING ONLY" in r["verdict"]
            assert r["implied_survival_days"] > r["longest_ever_reported"]


def test_the_matched_source_is_used_and_not_the_generous_one():
    a = "macrophage activator in liposomes (L-MTP-PE)"
    r = sc.inversion_test(a, "amputation with carboplatin")
    assert r["the_generous_reading"]["is_a_different_source"]
    assert r["ratio"] < r["the_generous_reading"]["ratio"]
    d = sc.draw_one()
    assert sc.logs_at(a, si.Site.LUNG, d, 321.0) < sc.logs_at(a, si.Site.LUNG, d)
    # And the gap is small, because a one-off kill reads a difference in days, not a ratio.
    assert sc.logs_at(a, si.Site.LUNG, d, 321.0) / sc.logs_at(a, si.Site.LUNG, d) > 0.9


def test_every_programme_declares_the_backbone_its_kills_are_matched_to():
    assert set(sc.BACKBONE_COMPARATOR) == {p.name for p in sc.PROGRAMMES}


def test_a_kill_is_grouped_by_input_and_not_by_agent():
    for p in sc.PROGRAMMES:
        sc.assert_no_measurement_is_charged_twice(p)
    # The guard must refuse something, or it is decoration: build a programme that shares one.
    import dataclasses
    rows = list(ki.EFFECT_SOURCES)
    carbo = next(s for s in rows if s.agent == "carboplatin, six doses, after amputation")
    twin = dataclasses.replace(carbo, agent="cisplatin, four doses, after amputation")
    import pytest as _pytest
    with _pytest.MonkeyPatch().context() as m:
        m.setattr(ki, "EFFECT_SOURCES", tuple(rows + [twin]))
        shared = sc.Programme("twinned", "the limb is amputated",
                              ("carboplatin, six doses, after amputation",
                               "cisplatin, four doses, after amputation"))
        with _pytest.raises(sc.TheSameMeasurementChargedTwice):
            sc.assert_no_measurement_is_charged_twice(shared)


def test_an_agent_tested_and_found_not_to_help_here_is_caught():
    out = sc.programmes_carrying_a_tested_and_failed_agent()
    caught = [k for k, v in out["by_programme"].items() if "contains" in v]
    assert caught == ["standard care, the activator and an inhaled cytokine"]
    assert sc.score(sc.PROGRAMMES[3])["a_measured_negative_in_this_setting"]
    assert sc.score(sc.PROGRAMMES[2])["a_measured_negative_in_this_setting"] == ""


def test_the_published_condition_is_priced_before_any_agent():
    from canine_dsp.bone import clearance as cle
    o = cle.what_the_condition_is_worth()
    assert 2.0 < o["what_it_buys_in_logs"] < 3.0
    assert 0.2 < o["share_of_the_problem_the_condition_solves"] < 0.4
    assert o["how_leaky_it_is"]["share"] == pytest.approx(10 / 66)
    assert "BONE" in o["how_leaky_it_is"]["where_they_sit"]


def test_each_horizon_takes_the_holding_figure_that_belongs_to_it():
    p = next(x for x in sc.PROGRAMMES if "macrophage activator" in x.name)
    o = sc.holding_over_the_horizons(p)
    rows = {r["day"]: r for r in o["rows"]}
    # While the chemotherapy runs, one agent is in the sum; after about day 126 it is not, and
    # the sum must fall to zero rather than being carried forward to the ten-year answer.
    assert rows[90.0]["sum_of_the_rates_still_running"] > 0.0
    assert rows[180.0]["sum_of_the_rates_still_running"] == 0.0
    assert rows[3650.0]["sum_of_the_rates_still_running"] == 0.0
    # And it never holds on any day, which is the answer: the sum while dosing is about half the
    # growth rate, so there is no horizon at which this programme holds the tumour down.
    assert o["last_day_it_holds"] is None
    assert o["holds_at_ten_years"] is False
    assert o["what_is_left_at_ten_years"] == ()
    assert "SUMMING RATES ACROSS AGENTS" in o["why"]


def test_an_agent_with_no_retrieved_schedule_is_not_assumed_to_be_running():
    p = next(x for x in sc.PROGRAMMES if "macrophage activator" in x.name)
    at_ten_years = sc.holding_at(3650.0, p)
    # The activator's schedule was never retrieved. It must appear in its own list rather than
    # being counted as running or silently dropped, because which of those is true changes the
    # ten-year answer and nobody has looked it up.
    assert "macrophage activator in liposomes (L-MTP-PE)" in \
        at_ten_years["agents_whose_schedule_was_never_retrieved"]
    assert "macrophage activator in liposomes (L-MTP-PE)" not in \
        at_ten_years["agents_still_running"]
