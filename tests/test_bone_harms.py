"""Tests for the harm ledger: the organ axis, the denominators, the episodes, the derived dose."""

from __future__ import annotations

import pytest

from canine_dsp.bone import candidates as cu
from canine_dsp.bone import harms as ha


def test_the_ledger_is_valid():
    ha.validate()


def test_every_row_names_an_organ_and_not_a_mechanism():
    """A sibling line charged a platelet fall to an axis called 'immune', which left the marrow
    looking free while the marrow was the binding organ."""
    for h in ha.HARMS:
        assert h.organ in ha.ORGANS
    for banned in ("immune", "inflammation", "epigenetic", "metabolic", "inflammatory"):
        assert banned not in ha.ORGANS


def test_the_platelet_row_is_charged_to_the_marrow():
    row = next(h for h in ha.HARMS
               if h.agent == "antibody against PD-L1" and h.organ == ha.MARROW)
    assert "platelet" in row.what_was_counted


def test_every_row_reads_its_source_from_the_catalogue():
    names = {c.name: c.evidence for c in cu.CANDIDATES}
    for h in ha.HARMS:
        if h.agent:
            assert h.source == names[h.agent]
            assert "PMID" in h.source
        assert "PMID" not in h.what_was_counted
        assert "PMID" not in h.note


def test_every_row_states_its_denominator_of_dogs():
    for h in ha.HARMS:
        assert h.dogs > 0, h.agent


# ---- a whole-course rate may not be compounded over its own cycles ----------------------------

def test_a_course_rate_is_returned_as_it_stands():
    row = next(h for h in ha.HARMS if h.per == ha.PER_COURSE)
    assert ha.whole_course_load(row) == row.rate


def test_compounding_a_course_rate_raises_and_says_what_it_would_have_given():
    row = next(h for h in ha.HARMS if h.per == ha.PER_COURSE)
    with pytest.raises(ha.ARateAlreadyCoversTheCourse, match="already a rate per whole course"):
        ha.whole_course_load(row, repeats=6)


def test_a_per_cycle_rate_does_compound():
    row = ha.Harm("", ha.MARROW, 0.039, ha.PER_CYCLE, 100, False, "a made-up per-cycle rate")
    assert ha.whole_course_load(row, 6) == pytest.approx(1 - 0.961 ** 6)
    assert ha.whole_course_load(row, 6) > 0.20   # 3.9% becomes 21.4%, the sibling line's number


def test_two_agents_injuring_one_organ_compound_there():
    both = ha.load_by_organ(("carboplatin alternating with doxorubicin", "antibody against PD-L1"))
    one = ha.load_by_organ(("carboplatin alternating with doxorubicin",))
    assert both["loads"][ha.MARROW] > one["loads"][ha.MARROW]
    assert both["agents_per_organ"][ha.MARROW] == (
        "carboplatin alternating with doxorubicin", "antibody against PD-L1")


def test_an_agent_with_no_harm_on_record_raises():
    with pytest.raises(ha.UnknownName, match="no harm on record"):
        ha.load_by_organ(("metformin",))


def test_the_budget_is_declared_as_a_stated_prior_and_not_a_measurement():
    assert ha.BUDGET_PER_ORGAN == 0.33
    assert ha.BUDGET_GRADE == "stated prior"
    assert "not a measurement" in ha.BUDGET_BASIS.lower()


def test_the_worst_single_organ_rate_breaks_the_budget_on_its_own():
    worst = max(ha.HARMS, key=lambda h: h.rate)
    assert worst.rate > ha.BUDGET_PER_ORGAN
    assert not ha.load_by_organ((worst.agent,))["passes"]


# ---- an anaesthetic episode is counted per fraction -------------------------------------------

def test_a_radiation_course_costs_more_than_one_anaesthetic():
    """A sibling line charged one episode where its programme needed thirty-one."""
    out = ha.episodes_for(("palliative radiation to the primary",))
    assert out["episodes_low"] >= 2 and out["episodes_high"] >= 4


def test_the_episode_counts_have_a_basis_and_the_transfer_is_marked():
    for agent, low, high, why in ha.ANAESTHETIC_EPISODES:
        assert 1 <= low <= high and why
    rad = next(r for r in ha.ANAESTHETIC_EPISODES
               if r[0] == "focused radiation to the primary instead of surgery")
    assert "not retrieved" in rad[3] and "transfer" in rad[3]


def test_the_episode_count_feeds_the_day_zero_charge():
    few = ha.episodes_for(("amputation of the limb",))
    many = ha.episodes_for(("amputation of the limb", "palliative radiation to the primary",
                            "removal of lung deposits"))
    assert many["episodes_high"] > few["episodes_high"]
    assert many["charge_high"]["median"] > few["charge_high"]["median"]


def test_an_unknown_agent_is_simply_not_counted_rather_than_guessed():
    out = ha.episodes_for(("metformin",))
    assert out["episodes_low"] == 0 and out["per_treatment"] == ()


# ---- a reduced dose gets a derived rate, never a flat one -------------------------------------

def test_a_lower_dose_gives_a_lower_rate():
    assert ha.rate_at_a_reduced_dose(0.5, 0.25, 1.0) < ha.rate_at_a_reduced_dose(0.5, 0.5, 1.0)
    assert ha.rate_at_a_reduced_dose(0.5, 1.0, 1.0) == pytest.approx(0.5, abs=1e-6)


def test_a_steeper_dose_response_falls_faster():
    shallow = ha.rate_at_a_reduced_dose(0.4, 0.25, ha.SLOPE_LOW)
    steep = ha.rate_at_a_reduced_dose(0.4, 0.25, ha.SLOPE_HIGH)
    assert steep < shallow


def test_the_dose_response_cannot_be_given_impossible_inputs():
    for bad in (0.0, 1.5, -1.0):
        with pytest.raises(ha.UnknownName):
            ha.rate_at_a_reduced_dose(0.4, bad, 1.0)
    with pytest.raises(ha.UnknownName, match="does not respond"):
        ha.rate_at_a_reduced_dose(0.4, 0.5, 0.0)


def test_the_slope_is_declared_a_stated_prior_with_its_range():
    assert ha.SLOPE_GRADE == "stated prior"
    assert 0 < ha.SLOPE_LOW < ha.SLOPE_HIGH


def test_the_dose_that_fits_the_budget_is_swept_not_chosen():
    worst = max(ha.HARMS, key=lambda h: h.rate)
    out = ha.dose_that_fits_the_budget(worst)
    assert out["already_inside_the_budget"] is False
    assert 0.0 < out["p05"] <= out["median_share_of_full_dose"] <= out["p95"] <= 1.0
    assert out["slope_prior"] == (ha.SLOPE_LOW, ha.SLOPE_HIGH)


def test_an_agent_already_inside_the_budget_is_marked_as_such():
    inside = next(h for h in ha.HARMS if h.rate < ha.BUDGET_PER_ORGAN)
    assert ha.dose_that_fits_the_budget(inside)["already_inside_the_budget"] is True


# ---- the gate bites --------------------------------------------------------------------------

def test_every_gate_check_passes():
    """This project has shipped a constraint that matched nothing and passed silently."""
    checks = ha.verify_the_budget_bites()
    assert all(checks.values()), checks


def test_the_heart_row_says_it_is_a_different_cohort_from_the_rows_beside_it():
    row = next(h for h in ha.HARMS if h.organ == ha.HEART)
    assert row.in_this_disease is False
    assert "DIFFERENT COHORT" in row.note


def test_the_uncertain_organ_is_charged_twice_rather_than_once():
    """Where a species difference points a harm at a different organ, both are charged."""
    rows = [h for h in ha.HARMS if h.agent.startswith("JPH203")]
    assert {h.organ for h in rows} == {ha.LIVER, ha.RED_CELLS}
    assert all(h.rate == rows[0].rate for h in rows)


def test_findings_are_computed():
    f = ha.findings()
    assert f["harms_on_record"] == len(ha.HARMS)
    assert f["measured_in_this_disease"] >= 6
    assert f["organs_charged"] >= 7
    assert all(f["gate_checks"].values())


# ---- how a harm figure is carried --------------------------------------------------------------

def test_every_harm_row_carries_an_exposure_unit_from_a_closed_set():
    out = ha.every_harm_has_an_explicit_exposure_unit()
    assert out["rows_with_no_unit"] == 0
    assert set(out["units_in_use"]) <= set(ha.EXPOSURE_UNITS)
    assert "favours a programme" in out["direction"]


def test_a_row_with_an_invented_unit_fails_the_check(monkeypatch):
    bad = ha.Harm("carboplatin, six doses, after amputation", ha.MARROW, 0.1,
                 "per fortnight", 10, True, "made up", 1, "test row")
    monkeypatch.setattr(ha, "HARMS", ha.HARMS + (bad,))
    with pytest.raises(ha.UnknownName, match="exposure unit"):
        ha.every_harm_has_an_explicit_exposure_unit()


def test_no_measured_agent_also_carries_a_class_assumption():
    out = ha.no_agent_with_its_own_measurement_carries_a_class_assumption()
    assert out["clean"]
    assert out["agents_carrying_both"] == ()
    assert "not reachable" in out["latent_not_absent"]


def test_the_class_assumption_check_would_catch_one(monkeypatch):
    measured = next(x for x in ha.HARMS if x.dogs > 0)
    classy = ha.Harm(measured.agent, measured.organ, 0.25,
                    "per whole course as given in the trial", 0, False,
                    "class at its maximum tolerated dose", 1, "class assumption")
    monkeypatch.setattr(ha, "HARMS", ha.HARMS + (classy,))
    out = ha.no_agent_with_its_own_measurement_carries_a_class_assumption()
    assert not out["clean"]
    assert measured.agent in out["agents_carrying_both"]


def test_every_agent_with_a_kill_is_either_charged_or_declared_uncharged():
    out = ha.every_agent_with_a_kill_carries_a_harm()
    assert out["clean"], (out["undeclared_and_therefore_a_new_defect"],
                          out["declared_but_now_charged"])
    assert out["of_those_with_a_harm_entry"] >= 4
    for agent in out["uncharged"]:
        assert out["why_each_is_still_uncharged"][agent]


def test_a_new_kill_without_a_harm_breaks_the_suite(monkeypatch):
    from canine_dsp.bone import kill as ki
    extra = ki.EffectSource("trabectedin", ki.EFFECT_SOURCES[0].readout,
                            "another trial's cohort", 100.0, 200.0, 10, 10, "made up")
    monkeypatch.setattr(ki, "EFFECT_SOURCES", ki.EFFECT_SOURCES + (extra,))
    out = ha.every_agent_with_a_kill_carries_a_harm()
    assert not out["clean"]
    assert "trabectedin" in out["undeclared_and_therefore_a_new_defect"]


def test_a_zero_event_count_is_charged_as_a_bound_not_as_zero():
    rows = ha.every_agent_with_a_kill_carries_a_harm()["zero_event_rows"]
    assert rows
    # Every zero-event row, not only the first: each must carry the rule-of-three bound and a
    # note that forbids reading it as a zero. The bound scales with the cohort, so 14 dogs gives
    # 21.4%, 20 gives 15.0%, 25 gives 12.0% and 6 gives 50.0%.
    assert len(rows) >= 4
    for agent, dogs, bound in rows:
        assert dogs > 0 and bound == pytest.approx(3.0 / dogs)
        assert 0.10 < bound <= 0.60
        row = next(h for h in ha.HARMS if h.agent == agent and h.rate == 0.0)
        assert "bound" in row.note.lower() or "not as a zero" in row.note.lower()
        assert "zero" in row.note.lower()


def test_a_harm_that_names_no_organ_stays_out_of_the_organ_ledger():
    assert len(ha.NAMES_NO_ORGAN) >= 1
    entry = ha.NAMES_NO_ORGAN[0]
    # The agent may carry an organ-named row from the same paper; what must stay out of the
    # ledger is this FIGURE, the withdrawal count, which names no organ.
    assert not any(h.agent == entry["agent"] and abs(h.rate - 8.0 / 63.0) < 1e-9
                   for h in ha.HARMS)
    assert "DEATHS" in entry["why_it_is_not_in_the_ledger"]
    assert "PMID" in entry["source"]


def test_no_agent_is_declared_uncharged_once_its_own_paper_has_been_re_read():
    for agent in ha.CHARGED_AFTER_RE_READING_THE_KILL_S_OWN_PAPER:
        assert agent not in ha.KNOWN_UNCHARGED
        assert agent not in ha.WHY_EACH_IS_STILL_UNCHARGED
        assert any(h.agent == agent for h in ha.HARMS), agent


def test_the_re_reading_raised_the_charged_count():
    out = ha.every_agent_with_a_kill_carries_a_harm()
    assert out["clean"]
    assert out["of_those_with_a_harm_entry"] >= 12
    assert len(ha.CHARGED_AFTER_RE_READING_THE_KILL_S_OWN_PAPER) == 6


def test_the_budget_is_the_standing_figure_and_is_never_a_divisor():
    import pathlib
    import re
    out = ha.the_budget_matches_the_standing_figure()
    assert out["matches_the_standing_figure"]
    assert out["the_value"] == 0.33
    # The test reads the source, which the module itself may not: the import fence refuses any
    # module in the package that opens a file.
    src = pathlib.Path(ha.__file__).read_text()
    uses = [ln for ln in src.splitlines()
            if "BUDGET_PER_ORGAN" in ln and "BUDGET_PER_ORGAN =" not in ln
            and not ln.strip().startswith("#")]
    assert len(uses) >= 4
    assert not [ln for ln in uses if re.search(r"/\s*BUDGET_PER_ORGAN", ln)]
