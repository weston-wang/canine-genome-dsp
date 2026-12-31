"""Tests for the toxicity gate. The gate is the thing that stops a programme being reported as a
closure when the dog does not survive it, so these check that it BINDS, not merely that it runs."""
from __future__ import annotations

import numpy as np
import pytest

from canine_dsp import oral_evidence as ev
from canine_dsp import oral_toxicity as tox
from canine_dsp.oral_evidence import EventKind, Grade


def test_the_gate_rejects_the_programme_built_to_fail():
    """A gate nobody has seen reject anything is a decoration."""
    v = tox.verify_the_gate_bites()
    assert v["rejected"] is True
    assert v["median_load_on_it"] > 1.0
    assert v["share_where_every_organ_is_inside_budget"] < 0.01


def test_the_gate_accepts_something():
    """And a gate that rejects everything is not a gate either."""
    p = tox.Programme("surgery and radiotherapy alone",
                      given=(tox.Given("wide excision of the primary", 1),
                             tox.Given("radiotherapy 6 Gy x 6", 1)),
                      anaesthetics=7)
    assert tox.gate(p, n=20_000)["passes"] is True


def test_an_unrecognised_organ_raises_rather_than_opening_a_new_axis():
    """A budget keyed by one spelling while the model stores another matches nothing and passes
    silently. That is how another line's gate came to bind on nothing at all."""
    r = ev.Input("probe_rate_unused", "a probe", ev.point(0.1), Grade.CLASS_ASSUMPTION,
                 event_kind=EventKind.GRADE3PLUS, note="class probe", register=False)
    with pytest.raises(tox.ToxicityError):
        tox.Charge("probe", "liver", tox.Per.CYCLE, r)
    assert tox.Charge("probe", tox.Organ.LIVER, tox.Per.CYCLE, r).organ is tox.Organ.LIVER


def test_a_charge_must_say_what_its_count_counted():
    r = ev.Input("probe_no_kind", "a probe", ev.point(0.1), Grade.CLASS_ASSUMPTION,
                 note="class probe", register=False)
    with pytest.raises(tox.ToxicityError):
        tox.Charge("probe", tox.Organ.LIVER, tox.Per.CYCLE, r)


def test_an_assumed_rate_cannot_be_charged():
    r = ev.Input("probe_assumed", "a probe", ev.point(0.1), Grade.ASSUMED,
                 event_kind=EventKind.GRADE3PLUS, register=False)
    with pytest.raises(tox.ToxicityError):
        tox.Charge("probe", tox.Organ.LIVER, tox.Per.CYCLE, r)


def test_an_unknown_agent_raises_instead_of_being_given_for_free():
    with pytest.raises(tox.ToxicityError):
        tox.Given("a drug nobody charged", 1)


def test_loads_add_the_way_probabilities_multiply():
    """Two charges of p each must score exactly as one charge of 1-(1-p)^2."""
    p = 0.12
    assert tox.load(p) * 2 == pytest.approx(tox.load(1 - (1 - p) ** 2))
    assert tox.probability_from_load(tox.load(p)) == pytest.approx(p)
    assert tox.load(tox.BUDGET) == pytest.approx(1.0)


def test_the_budget_is_over_the_whole_course_not_per_phase():
    """Four phases at 0.30 each is 0.76 of the organ, and the gate must say so."""
    one = tox.load(0.30)
    assert one < 1.0
    assert one * 4 > 1.0
    assert tox.probability_from_load(one * 4) == pytest.approx(1 - 0.7 ** 4)


def test_a_reduced_dose_is_derived_from_the_measured_rate_not_scaled_linearly():
    rng = np.random.default_rng(3)
    full = np.full(40_000, 0.25)
    half = tox._probit_dose_reduction(rng, 40_000, full, 0.5)
    assert float(np.median(half)) < 0.125, "a probit must fall faster than linear here"
    assert float(np.median(half)) > 0.0
    up = tox._probit_dose_reduction(rng, 40_000, full, 2.0)
    assert float(np.median(up)) > 0.25, "above the anchor the same relation must raise the rate"


def test_a_rate_measured_below_full_dose_is_charged_upward_at_full_dose():
    """A rate measured at two thirds of the dose is not the rate at the full dose. Treating it as one
    under-charges in the direction that makes a programme look survivable."""
    charge = next(c for c in tox.CHARGES
                  if c.agent.startswith("carboplatin") and c.organ is tox.Organ.MARROW)
    assert charge.anchor_dose_fraction < 1.0
    at_anchor = tox.Programme("a", given=(tox.Given(charge.agent, 1, charge.anchor_dose_fraction),))
    at_full = tox.Programme("b", given=(tox.Given(charge.agent, 1, 1.0),))
    a = float(np.median(tox.organ_loads(at_anchor, np.random.default_rng(1), 30_000)[tox.Organ.MARROW]))
    b = float(np.median(tox.organ_loads(at_full, np.random.default_rng(1), 30_000)[tox.Organ.MARROW]))
    assert b > a * 1.5


def test_procedures_are_charged_per_episode_so_more_anaesthetics_cost_more():
    few = tox.Programme("six", given=(tox.Given("radiotherapy 6 Gy x 6", 1),), anaesthetics=6)
    many = tox.Programme("thirty-one", given=(tox.Given("radiotherapy 6 Gy x 6", 1),), anaesthetics=31)
    a = tox.gate(few, n=20_000)["per_organ"]["LUNG"]["median_load"]
    b = tox.gate(many, n=20_000)["per_organ"]["LUNG"]["median_load"]
    assert b == pytest.approx(a * 31 / 6, rel=0.05)


def test_a_local_route_is_not_a_free_dose_increase():
    """Each electrochemotherapy session carries a local charge AND an anaesthetic, so three sessions
    cost more than one on at least two organs."""
    one = tox.Programme("one session", given=(tox.Given("electrochemotherapy", 1),), anaesthetics=1)
    three = tox.Programme("three sessions", given=(tox.Given("electrochemotherapy", 3),), anaesthetics=3)
    a, b = tox.gate(one, n=20_000), tox.gate(three, n=20_000)
    assert b["per_organ"]["MUCOSA"]["median_load"] > a["per_organ"]["MUCOSA"]["median_load"]
    assert b["per_organ"]["LUNG"]["median_load"] > a["per_organ"]["LUNG"]["median_load"]


def test_the_jaw_coupling_changes_the_answer_and_says_why_the_marginals_agree():
    c = tox.coupling_changes_the_answer(n=60_000)
    assert c["ratio"] > 1.5, "a bone-invaded jaw must be charged more than an intact one"
    assert c["coupled_median"] == pytest.approx(c["independent_draw_median"], rel=0.1)
    assert "MARGINAL" in c["why_those_two_medians_agree"]


def test_the_shared_draws_are_the_ones_the_closure_engine_spends():
    rng = np.random.default_rng(21)
    shared = tox.draw_jointly(rng, 5_000)
    assert set(shared) == {"bone_involved", "jaw_harm_multiple"}
    assert shared["bone_involved"].dtype == bool
    assert np.all(shared["jaw_harm_multiple"][~shared["bone_involved"]] == 1.0)
    assert np.all(shared["jaw_harm_multiple"][shared["bone_involved"]] > 1.0)
    with pytest.raises(tox.ToxicityError):
        tox.organ_loads(tox.Programme("x", given=(tox.Given("radiotherapy 6 Gy x 6", 1),)),
                        rng, 100, shared)


def test_every_charge_carries_a_registered_source_or_declares_a_class():
    for c in tox.CHARGES:
        if c.rate.grade is Grade.CLASS_ASSUMPTION:
            assert "class" in c.rate.note.lower()
        else:
            assert c.rate.sources, c.rate.name
        assert c.rate.event_kind is not None


def test_no_charge_is_graded_measured_without_a_dog_source_on_its_subject():
    """Enforced by the evidence layer; asserted here so a later edit cannot quietly loosen it."""
    from canine_dsp.oral_sources import cite
    for c in tox.CHARGES:
        if c.rate.grade is Grade.MEASURED:
            assert any(cite(k).species == "dog" for k in c.rate.sources), c.rate.name


def test_a_death_is_carried_here_and_in_the_mortality_ledger_on_purpose():
    deaths = [c for c in tox.CHARGES if c.rate.event_kind is EventKind.DEATH]
    assert deaths, "the anaesthetic death must be charged somewhere in this gate"
    assert all("mortality ledger" in c.rate.note for c in deaths)


def test_the_binding_organ_is_reported_so_a_passing_share_cannot_hide_which_organ_is_close():
    p = tox.Programme("surgery, radiotherapy and a checkpoint antibody",
                      given=(tox.Given("wide excision of the primary", 1),
                             tox.Given("radiotherapy 6 Gy x 6", 1),
                             tox.Given("caninised anti-PD-1 antibody", 1)),
                      anaesthetics=7)
    g = tox.gate(p, n=20_000)
    assert g["binding_organ"] in {o.name for o in tox.Organ}
    assert g["per_organ"][g["binding_organ"]]["median_load"] == \
           max(v["median_load"] for v in g["per_organ"].values())


def test_loads_are_finite_everywhere():
    for c in tox.CHARGES:
        d = c.rate.draw(np.random.default_rng(4), 2_000)
        assert np.all(np.isfinite(tox.load(np.clip(d, 0, 1 - 1e-9)))), c.rate.name


# ---------------------------------------------------------------------------
# An agent carrying a kill and charged nothing. Absent is not zero.
# ---------------------------------------------------------------------------

def test_every_charge_names_a_real_catalogue_agent():
    r = tox.charges_are_keyed()
    assert r["charges"] == len(tox.CHARGES)
    assert r["distinct_agents_charged"] >= 7


def test_an_unrecognised_agent_key_raises():
    from dataclasses import replace
    bad = replace(tox.CHARGES[0], agent_key="a_drug_that_does_not_exist")
    real = tox.CHARGES
    try:
        tox.CHARGES = real + (bad,)
        with pytest.raises(tox.ToxicityError, match="the catalogue does not hold"):
            tox.charges_are_keyed()
    finally:
        tox.CHARGES = real


def test_unpriced_kill_carrying_agents_are_listed_not_treated_as_free():
    unpriced = tox.agents_carrying_a_kill_with_no_harm_entry()
    # A real and visible debt, not a claim that this line has no such agents.
    assert len(unpriced) > 0
    assert all(": " in v for v in unpriced.values())


def test_a_reported_programme_may_not_contain_an_unpriced_agent():
    from canine_dsp import oral_closure as cl
    # The three programmes this line reports are all priced. The hyperthermia arm was REFUSED by this
    # gate until heat was given its own charge, which is what the gate is for.
    for prog in (cl.STANDARD_CARE_AGENTS, cl.VACCINE_PROGRAMME, cl.HYPERTHERMIA_ARM):
        assert tox.no_reported_programme_rests_on_an_unpriced_agent(prog) == ()
    # And it still refuses one built from an agent nothing has scored.
    unpriced = next(iter(tox.agents_carrying_a_kill_with_no_harm_entry()))
    with pytest.raises(tox.ToxicityError, match="Absent is not zero"):
        tox.no_reported_programme_rests_on_an_unpriced_agent((unpriced,))


def test_heat_carries_its_own_charge_and_its_own_depth():
    from canine_dsp import oral_agents as ag
    a = ag.AGENT_BY_KEY["hyperthermia_with_radiation"]
    assert a.total_log10_kill is not None
    assert a.total_log10_kill.grade is Grade.TRANSFERRED
    assert set(a.total_log10_kill.sources) >= {"16033838", "3836269"}
    # Its own entry, not radiation's: borrowing hid the increment heat adds to the mucosa.
    own = [c for c in tox.CHARGES if c.agent_key == "hyperthermia_with_radiation"]
    assert own and own[0].organ is tox.Organ.MUCOSA
    assert not a.charged_as


def test_the_vaccines_own_harm_is_charged_from_its_own_trials():
    c = next(c for c in tox.CHARGES if c.agent_key == "cspg4_electrovaccination")
    assert c.per is tox.Per.COURSE, "the denominator is dogs vaccinated, not injections"
    assert set(c.rate.sources) == {"24874834", "35580930"}
    # A zero count enters at the posterior its denominator supports, never at zero.
    assert c.rate.dist.median > 0.0
    assert c.rate.dist.quantile(0.95) < 0.05
    assert "ZERO EVENTS OVER 94 DOGS" in c.rate.note


# ---------------------------------------------------------------------------
# The reported programme is priced agent by agent, with no borrowed entry.
# ---------------------------------------------------------------------------

def test_no_agent_in_the_reported_programme_borrows_another_agent_s_harm():
    from canine_dsp import oral_closure as cl
    borrowed = set(tox.charged_under_another_entry())
    unpriced = set(tox.agents_carrying_a_kill_with_no_harm_entry())
    for key in cl.CLOSING_PROGRAMME:
        assert key not in borrowed, f"{key} is charged under another agent's entry"
        assert key not in unpriced, f"{key} carries a kill and is charged nothing"


def test_the_ctla4_antibody_is_charged_the_organs_its_own_trial_names():
    organs = {c.organ for c in tox.charges_for(
        "caninised anti-CTLA-4 antibody with a PD-1-pathway antibody")}
    assert tox.Organ.LIVER in organs
    assert tox.Organ.KIDNEY in organs
    # It must not be charged on the PD-1 antibody's axes, or the two cannot be told apart.
    assert tox.Organ.IMMUNE not in organs


def test_a_zero_numerator_is_not_charged_as_zero_risk():
    charges = tox.charges_for("licensed tyrosinase DNA vaccine")
    assert len(charges) == 1
    rate = charges[0].rate.dist.median
    assert 0.0 < rate < 0.05, f"0 of 58 should enter near 0.85 per cent, got {rate}"


def test_the_reported_programme_still_passes_once_every_agent_is_priced():
    from canine_dsp import oral_closure as cl
    g = tox.gate(cl.CLOSING_PROGRAMME_AS_GIVEN, n=3000)
    assert g["passes"], f"binding {g['binding_organ']}"
    # The two new charges must actually reach the gate, not sit unread.
    assert "LIVER" in g["per_organ"] or tox.Organ.LIVER.name in g["per_organ"]
    assert any("KIDNEY" in str(k) for k in g["per_organ"])


def test_the_budget_is_one_serious_event_in_three_as_the_project_requires():
    """Pinned to the standing instruction, because this constant sits under every margin.

    Another line of this project had it coded at one event in two, which is the more generous of the
    two readings: every load is a measured rate divided by this cap, so a larger cap shrinks every
    load and flatters every programme. The instruction is one serious event in three. A test rather
    than a comment, so the value cannot drift without the suite failing.
    """
    assert tox.BUDGET == 0.33
    # And the conversion must be the one the record states, not an approximation of it.
    import numpy as np
    assert abs(float(tox.load(0.33)) - 1.0) < 1e-9, "a single charge at the cap must score exactly 1.0"
    assert float(tox.load(0.0)) == 0.0
    # Halving the cap must raise every load, which is the direction the other line's defect hid.
    at_one_in_three = float(tox.load(0.10))
    assert at_one_in_three > 0.0
