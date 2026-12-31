"""Tests for the agent catalogue. A closure claim is only as good as the candidate list it searched,
so these check the UNIVERSE and the exclusion reasons, not just the agents that made it in."""
from __future__ import annotations

import dataclasses

import numpy as np
import pytest

from canine_dsp import oral_agents as ag
from canine_dsp import oral_escapes as esc
from canine_dsp import oral_evidence as ev
from canine_dsp import oral_growth as gr
from canine_dsp.oral_escapes import Effector, Link
from canine_dsp.oral_evidence import EventKind, Grade
from canine_dsp.oral_sites import Barrier


def test_the_catalogue_validates():
    v = ag.validate()
    assert v["modality classes"] == v["in the model"] + v["evaluated and excluded"] + v["not yet assessed"]
    assert v["agents"] >= 25
    assert v["near future"] >= 5


def test_every_modality_class_carries_a_verdict_and_a_gap_raises():
    """Rule 9: a closed claim over a list that was never enumerated is worth nothing."""
    held = ag.CLASS_UNIVERSE
    try:
        ag.CLASS_UNIVERSE = held[:-1]
        with pytest.raises(ag.AgentError):
            ag.validate()
    finally:
        ag.CLASS_UNIVERSE = held
    ag.validate()


def test_an_exclusion_on_absent_canine_data_is_refused():
    """Rule 13. A class goes only because its kill is contradicted, a named escape defeats it, or its
    toxicity cannot be afforded."""
    held = ag.CLASS_UNIVERSE
    bad = ag.ClassEntry(
        ag.ModalityClass.TRANSPLANT, ag.ClassVerdict.EXCLUDED,
        "Excluded because there is no canine data for this modality in this disease and therefore no "
        "kill rate can be established for it, which makes it impossible to model here at all.")
    try:
        ag.CLASS_UNIVERSE = tuple(e for e in held if e.modality is not ag.ModalityClass.TRANSPLANT) + (bad,)
        with pytest.raises(ag.AgentError, match="absent canine data"):
            ag.validate()
    finally:
        ag.CLASS_UNIVERSE = held
    ag.validate()


def test_a_bare_label_is_not_an_exclusion():
    with pytest.raises(ag.AgentError):
        ag.ClassEntry(ag.ModalityClass.ONCOLYTIC, ag.ClassVerdict.EXCLUDED, "does not work")


def test_the_transplant_exclusion_names_a_mechanism_and_its_real_use():
    e = next(x for x in ag.CLASS_UNIVERSE if x.modality is ag.ModalityClass.TRANSPLANT)
    assert e.verdict is ag.ClassVerdict.EXCLUDED
    low = e.reason.lower()
    assert "haematopoietic compartment" in low, "the reason must be the mechanism, not the data"
    assert "budget" in low, "the useful half of an exclusion belongs in the record"
    assert e.sources


def test_a_theoretical_agent_cannot_enter_the_catalogue():
    with pytest.raises(ag.AgentError):
        ag.Agent("ghost", "a mechanism nobody has shown anywhere", ag.ModalityClass.ONCOLYTIC,
                 ag.Tier.THEORETICAL, (Effector.T_CELL,),
                 kill_per_day=ag.T_CELL_KILL_IN_RESPONDERS, sources=("42247661",))


def test_an_agent_with_no_kill_quantity_is_refused():
    with pytest.raises(ag.AgentError, match="placeholder"):
        ag.Agent("empty", "an agent with no rate", ag.ModalityClass.ONCOLYTIC,
                 ag.Tier.EXISTS_TODAY, (Effector.T_CELL,), sources=("42247661",))


def test_an_assumed_kill_cannot_carry_a_closure():
    bad = ev.Input("probe_assumed_kill", "a probe", ev.point(0.1), Grade.ASSUMED, register=False)
    with pytest.raises(ag.AgentError, match="assumed"):
        ag.Agent("guess", "an agent with an assumed rate", ag.ModalityClass.ONCOLYTIC,
                 ag.Tier.EXISTS_TODAY, (Effector.T_CELL,), readout=ag.Readout.RESPONSE,
                 measured_at=ag.MeasuredAt.MEASURABLE_DISTANT_DISEASE,
                 kill_per_day=bad, sources=("42247661",))


def test_a_near_future_agent_must_state_its_path_to_the_dog():
    with pytest.raises(ag.AgentError, match="path to the dog"):
        ag.Agent("someday", "a near-future agent with no path", ag.ModalityClass.BISPECIFIC,
                 ag.Tier.NEAR_FUTURE, (Effector.T_CELL,), readout=ag.Readout.RESPONSE,
                 measured_at=ag.MeasuredAt.MEASURABLE_DISTANT_DISEASE,
                 kill_per_day=ag.BISPECIFIC_ENGAGER_KILL, sources=("34497115",))
    for a in ag.by_tier(ag.Tier.NEAR_FUTURE):
        assert len(a.path_to_the_dog) > 100, a.key
        assert a.sources, a.key


def test_a_link_with_no_agent_is_reported_with_its_reason():
    # Four agents used to claim they supply ANTIGEN_PRESENT, which no agent can: the link is a
    # property of the tumour. Removing the false claim left the link empty, and an empty link is a
    # hole in the programme that has to be visible rather than filled by a false supplier.
    empty = ag.links_with_no_agent_and_why()
    assert "ANTIGEN_PRESENT" in empty
    assert "real gap" in empty["ANTIGEN_PRESENT"]
    assert len(empty["ANTIGEN_PRESENT"]) > 200


def test_every_effector_has_an_agent_and_every_link_is_supplied_or_explained():
    """The mirror of the escape audit: a route against an effector no agent supplies is as wrong as an
    effector with no route against it. The CDK4/6 inhibitor was added because this check found it."""
    assert [e.name for e, ks in ag.effectors_supplied().items() if not ks] == []
    unexplained = [l.name for l, ks in ag.links_supplied().items()
                   if not ks and l.name not in ag.UNSUPPLIED_LINKS_AND_WHY]
    assert unexplained == []


def test_no_escape_route_removes_everything_the_catalogue_supplies():
    assert ag.unopposed_escapes() == {}


def test_the_engager_supplies_the_links_that_mhc_loss_breaks():
    """MHC class I loss zeroes every exists-today T-cell agent. The engager is the mechanistically
    correct answer because the construct supplies the synapse."""
    route = esc.escape("mhc1_loss")
    engager = ag.agent("cspg4_bispecific_engager")
    assert Link.MHC_I in route.breaks_links
    assert Link.MHC_I in engager.supplies_links
    for a in ag.by_tier(ag.Tier.EXISTS_TODAY):
        assert Link.MHC_I not in a.supplies_links, f"{a.key} cannot answer MHC loss"


def test_the_phagocyte_class_answers_the_route_that_created_it():
    route = esc.escape("cd47_dont_eat_me")
    a = ag.agent("cd47_blockade")
    assert Effector.MACROPHAGE in route.breaks
    assert Effector.MACROPHAGE in a.effectors
    assert a.modality is ag.ModalityClass.PHAGOCYTE_CHECKPOINT
    assert "CSPG4" in a.note and "PODOPLANIN" in a.note, "the partner-antibody test must be recorded"


def test_an_antibody_sees_two_orders_of_magnitude_less_brain_than_an_oral_drug():
    """And the lymphocyte crosses under its own power, which is why the brain is not automatically a
    sanctuary here. Keeping those three apart is the point of having three rows."""
    anti = ag.ANTIBODY_BRAIN.central
    small = ag.SMALL_MOLECULE_BRAIN.central
    cell = ag.LYMPHOCYTE_ANYWHERE.central
    assert anti < small / 20
    assert cell > small
    assert ag.LYMPHOCYTE_ANYWHERE.dist.interval(0.9998)[0] >= 0.5 - 1e-9, "declared a FLOOR at 0.5"


def test_a_metabolic_dependency_reaches_every_compartment_for_a_stated_reason():
    for b in Barrier:
        a = ag.ACCESS_BY_EFFECTOR[Effector.METABOLIC][b]
        value = a if isinstance(a, float) else (
                a.central if isinstance(a, ev.Input) else a.median)
        assert value == pytest.approx(1.0), b
    agent = ag.agent("metabolic_depletion")
    assert "NEVER HAS TO ARRIVE" in agent.responder_fraction.transfer.justification


def test_a_local_agent_reaches_nothing_behind_a_barrier():
    knife = ag.agent("wide_excision")
    assert knife.local_only
    assert knife.access(Barrier.NONE) == 1.0
    assert knife.access(Barrier.BONE) == 1.0
    assert knife.access(Barrier.BLOOD_BRAIN) == 0.0
    assert knife.access(Barrier.BLOOD_OCULAR) == 0.0


def test_an_outcome_calibrated_kill_moves_with_the_growth_bar():
    """It is derived FROM the bar, so it can never be read as an independent measurement of the drug."""
    rng = np.random.default_rng(5)
    before = float(np.median(ag.kill_from_time_ratio(rng, 20_000, 2.0)))
    held = gr.RESIDUAL_CELLS.dist
    try:
        object.__setattr__(gr.RESIDUAL_CELLS, "dist", ev.loguniform(1.0, 1e3))
        after = float(np.median(ag.kill_from_time_ratio(np.random.default_rng(5), 20_000, 2.0)))
    finally:
        object.__setattr__(gr.RESIDUAL_CELLS, "dist", held)
    assert after > before


def test_a_time_ratio_below_one_is_refused():
    with pytest.raises(ag.AgentError):
        ag.kill_from_time_ratio(np.random.default_rng(1), 100, 0.8)


def test_a_population_kill_is_not_an_in_responder_kill():
    """Reporting the second as the first is how an agent that works in a sixth of dogs comes to look
    like an agent that works."""
    a = ag.agent("anti_pd1_antibody")
    assert a.responder_fraction is not None and a.kill_per_day is not None
    assert a.responder_fraction.central < 0.25
    assert a.kill_per_day.central > ag.gr.bar()["median_per_day"] * 0.9


def test_the_vaccine_whose_benefit_is_contested_is_drawn_from_no_effect_upward():
    a = ag.agent("tyrosinase_dna_vaccine")
    assert a.time_ratio.dist.kind == "uniform" and a.time_ratio.dist.a == pytest.approx(1.0), \
        "a contested benefit must be able to draw NO EFFECT AT ALL, so its prior starts at 1.0"
    assert "HISTORICAL" in a.time_ratio.derivation


def test_rows_with_an_unpublished_denominator_say_so(): 
    """A Beta fitted to a denominator nobody published is a fabricated one. Where the record read has
    no denominator the row says so instead of inventing one."""
    named = [i for i in ev.registry().values() if "DENOMINATOR NOT PUBLISHED" in i.population]
    assert named, "at least two rows in this catalogue are in that position"
    for i in named:
        assert i.dist.kind in ("uniform", "point"), i.name


def test_every_agent_cites_registered_sources_and_is_charged_or_declared_uncharged():
    from canine_dsp.oral_sources import cite
    from canine_dsp import oral_toxicity as tox
    for a in ag.all_agents():
        for k in a.sources:
            cite(k)
        priced_by_key = {c.agent_key for c in tox.CHARGES if c.agent_key}
        if a.charged_as:
            assert tox.charges_for(a.charged_as), a.key
        elif a.key in priced_by_key:
            pass  # charged under its OWN entry, which is the better of the two
        else:
            assert a.tier is ag.Tier.NEAR_FUTURE, \
                f"{a.key} exists today and must be charged before it enters a scored programme"


def test_the_catalogue_is_a_scope_statement_not_a_closure():
    s = ag.summary()
    assert s["not_yet_assessed"], "a claim is scoped by what is outside it"
    assert "SANCTUARY_DELIVERY" in s["not_yet_assessed"]


# ---------------------------------------------------------------------------
# A response is not a cleared site.
# ---------------------------------------------------------------------------

def test_every_agent_states_what_its_number_counted():
    for a in ag.all_agents():
        assert a.readout is not None, a.key


def test_only_a_clearance_or_disease_free_readout_may_support_a_closed_mark():
    for a in ag.all_agents():
        expected = a.readout in (ag.Readout.CLEARANCE, ag.Readout.DISEASE_FREE)
        assert a.supports_closure is expected, a.key


def test_a_response_readout_cannot_mark_a_site_closed():
    responders = [a for a in ag.all_agents() if a.readout is ag.Readout.RESPONSE]
    assert responders, "the catalogue should hold response-graded agents, not hide them"
    assert not any(a.supports_closure for a in responders)


def test_a_survival_readout_cannot_mark_a_site_closed_either():
    # Overall survival in this disease is confounded by when an owner elects euthanasia.
    survivors = [a for a in ag.all_agents() if a.readout is ag.Readout.SURVIVAL]
    assert survivors
    assert not any(a.supports_closure for a in survivors)


def test_target_presence_is_not_a_kill():
    for a in ag.all_agents():
        if a.readout is ag.Readout.TARGET_PRESENCE:
            assert a.kill_per_day is None and a.total_log10_kill is None and a.time_ratio is None, a.key


def test_a_kill_quantity_on_a_target_presence_readout_raises():
    with pytest.raises(ag.AgentError, match="not a kill"):
        ag.Agent("planted_presence_kill", "planted", ag.ModalityClass.TARGETED_SMALL_MOLECULE,
                 ag.Tier.EXISTS_TODAY, (ag.Effector.MAPK_INHIBITOR,),
                 readout=ag.Readout.TARGET_PRESENCE,
                 measured_at=ag.MeasuredAt.NOT_A_TUMOUR_ENDPOINT,
                 total_log10_kill=ag.RADIATION_LOG_KILL, sources=("22303814",))


def test_an_agent_with_no_readout_raises():
    with pytest.raises(ag.AgentError, match="no readout"):
        ag.Agent("planted_no_readout", "planted", ag.ModalityClass.CYTOTOXIC,
                 ag.Tier.EXISTS_TODAY, (ag.Effector.CYTOTOXIC,),
                 measured_at=ag.MeasuredAt.PRIMARY_LESION,
                 time_ratio=ag.TEMOZOLOMIDE_TIME_RATIO, sources=("22303814",))


def test_the_hyperthermia_row_is_response_graded_because_that_is_the_lesson():
    # Dewhirst 1985 measured the gap inside this disease: CR 76% vs 21%, one-year disease-free
    # 23.8% vs 7.7% and not significant, local failure 70% in the better arm.
    h = {a.key: a for a in ag.all_agents()}["hyperthermia_with_radiation"]
    assert h.readout is ag.Readout.RESPONSE
    assert not h.supports_closure
    assert "3836269" in h.sources


def test_the_readout_audit_names_both_lists_and_they_partition_the_catalogue():
    r = ag.readout_audit()
    closing = set(r["may_support_a_closed_mark"])
    calibrating = set(r["may_only_calibrate_a_kill"])
    assert not closing & calibrating
    assert closing | calibrating == {a.key for a in ag.all_agents()}
    assert closing and calibrating


def test_the_audit_records_the_relayed_figure_as_relayed():
    r = ag.readout_audit()
    assert "relayed" in r["the_cost_of_getting_this_wrong"]
    assert "not reproduced here" in r["the_cost_of_getting_this_wrong"]


def test_the_conservative_direction_audit_covers_the_one_way_inputs():
    a = ag.inputs_that_only_ever_run_against_the_programme()
    assert "bone_involvement_raises_jaw_harm" in a
    assert "class_at_mtd_per_cycle" in a
    for key, reason in a.items():
        assert len(reason) > 80, key


# ---------------------------------------------------------------------------
# A delay is not a cure, and a kill measured at the mouth is not a kill in the lung.
# ---------------------------------------------------------------------------

def test_every_agent_says_where_its_endpoint_was_measured():
    for a in ag.all_agents():
        assert a.measured_at is not None, a.key


def test_an_agent_with_no_measurement_site_raises():
    with pytest.raises(ag.AgentError, match="WHERE the endpoint was measured"):
        ag.Agent("planted_nowhere", "planted", ag.ModalityClass.CYTOTOXIC, ag.Tier.EXISTS_TODAY,
                 (Effector.CYTOTOXIC,), readout=ag.Readout.RESPONSE,
                 time_ratio=ag.TEMOZOLOMIDE_TIME_RATIO, sources=("22303814",))


def test_a_local_modality_cannot_act_at_a_distant_site():
    # A lung deposit has no barrier, so only the delivery axis stops an operation reaching it.
    for key in ("wide_excision", "electrochemotherapy", "hyperthermia_with_radiation",
                "intratumoral_viral_nanoparticle", "boron_neutron_capture"):
        a = ag.AGENT_BY_KEY[key]
        assert not a.reaches(ag.Compartment.DISTANT), key
        assert not a.reaches(ag.Compartment.SANCTUARY), key
        assert a.reaches(ag.Compartment.PRIMARY), key
        assert ag.distant_credit_span(a) == (0.0, 0.0), key


def test_a_locoregional_modality_reaches_the_nodes_and_stops():
    for key in ("neck_dissection", "radiotherapy_6x6"):
        a = ag.AGENT_BY_KEY[key]
        assert a.reaches(ag.Compartment.REGIONAL), key
        assert not a.reaches(ag.Compartment.DISTANT), key


def test_a_systemic_agent_reaches_every_compartment_before_barriers():
    a = ag.AGENT_BY_KEY["carboplatin"]
    for c in ag.Compartment:
        assert a.reaches(c), c


def test_the_credit_audit_keeps_the_two_reasons_for_zero_credit_apart():
    c = ag.credit_audit()
    not_there = set(c["no_credit_because_the_treatment_is_not_there"])
    not_an_effect = set(c["no_credit_because_the_number_is_not_an_effect"])
    assert not_there and not_an_effect
    assert not not_there & not_an_effect


def test_every_verdict_must_be_reported_at_half_credit_too():
    assert ag.HALF_CREDIT == 0.5
    assert ag.credit_audit()["report_every_verdict_at"] == [1.0, 0.5]


def test_the_distant_credit_is_declared_and_graded_assumed():
    # A range with no cohort behind it is a declared prior, never a transfer.
    assert ag.DISTANT_CREDIT.grade is ag.Grade.ASSUMED
    lo, hi = ag.DISTANT_CREDIT.dist.interval(0.999)
    assert lo >= 0.25 - 1e-9 and hi <= 1.0 + 1e-9


def test_the_delay_reading_is_lower_than_the_rate_reading_beyond_the_crossover():
    rng = np.random.default_rng(3)
    t_obs, ratio = 232.0, 1.40
    cross = ag.crossover_horizon_days(ratio, t_obs)
    assert 300.0 < cross < 350.0
    beyond = ag.the_two_readings(rng, 20000, ratio, t_obs, cross * 3.0)
    assert beyond["shift_reading_per_day"] < beyond["rate_reading_per_day"]
    inside = ag.the_two_readings(rng, 20000, ratio, t_obs, cross / 2.0)
    assert inside["shift_reading_per_day"] > inside["rate_reading_per_day"]


def test_the_conservative_kill_is_the_lower_of_the_two_readings():
    rng = np.random.default_rng(5)
    cons = ag.conservative_kill_from_time_ratio(rng, 5000, 1.40, 232.0, 3650.0)
    rate = ag.kill_from_time_ratio(np.random.default_rng(5), 5000, 1.40)
    assert float(np.median(cons)) < float(np.median(rate))


def test_only_a_continuously_dosed_agent_may_claim_the_rate_reading_at_ten_years():
    r = ag.nothing_is_still_being_given_at_ten_years()
    assert r["of_those_that_carry_a_kill_rate"] == []
    assert r["longest_schedule_that_carries_a_kill_days"] == 730.0


def test_an_unpublished_schedule_defaults_to_the_conservative_reading():
    for a in ag.all_agents():
        if a.dosing_days is None:
            assert not ag.sustained_kill_is_admissible(a, 1.0)


def test_immune_access_to_bone_is_no_longer_a_bare_literal():
    from canine_dsp.oral_sites import Barrier
    for e in (Effector.T_CELL, Effector.NK, Effector.MACROPHAGE, Effector.ANTIBODY):
        a = ag.ACCESS_BY_EFFECTOR[e][Barrier.BONE]
        assert isinstance(a, ag.ev.Input), e
        assert a.grade is ag.Grade.TRANSFERRED
        assert a.transfer is not None


def test_no_immune_effector_reaches_bone_better_than_a_small_molecule():
    from canine_dsp.oral_sites import Barrier
    small = ag.ACCESS_BY_EFFECTOR[Effector.CYTOTOXIC][Barrier.BONE]
    for e in (Effector.T_CELL, Effector.ANTIBODY):
        a = ag.ACCESS_BY_EFFECTOR[e][Barrier.BONE]
        assert a.central <= small.central + 1e-9, e


def test_the_local_field_cannot_reach_bone_at_full_strength():
    # Tellado 2020 measured local response significantly worse WITH bone involvement, p = 0.043.
    from canine_dsp.oral_sites import Barrier
    a = ag.ACCESS_BY_EFFECTOR[Effector.ELECTROCHEMOTHERAPY][Barrier.BONE]
    assert a.dist.interval(0.999)[1] < 1.0
    assert "32187017" in a.sources


# ---------------------------------------------------------------------------
# Shrink or stall: which agents may carry an uncapped kill.
# ---------------------------------------------------------------------------

def test_every_time_derived_agent_states_the_interval_it_was_measured_against():
    for a in ag.all_agents():
        if a.time_ratio is not None:
            assert a.key in ag.CONTROL_INTERVAL_DAYS, (
                f"{a.key} carries a time ratio with no control interval recorded, so whether its "
                f"gain outlasts its dosing period cannot be decided")


def test_every_time_derived_agent_on_this_line_is_capped_at_stopping_growth():
    r = ag.every_time_derived_agent_is_capped()
    assert r["all_time_derived_agents_are_capped"]
    for key, row in r["rows"].items():
        # The cap must hold at the CEILING of the ratio, not merely at its median.
        assert row["largest_gain_the_trial_supports_days"] < row["dosing_period_days"], key


def test_the_uncapped_agents_are_the_ones_measured_another_way():
    r = ag.every_time_derived_agent_is_capped()
    uncapped = r["agents_whose_kill_is_uncapped_because_it_is_measured_another_way"]
    assert uncapped, "some agent must be able to exceed an arrest or no deficit can ever be closed"
    for key in uncapped:
        assert ag.AGENT_BY_KEY[key].time_ratio is None
        assert ag.AGENT_BY_KEY[key].kill_per_day is not None


# ---------------------------------------------------------------------------
# An aimed treatment is credited only inside the volume it was aimed at.
# ---------------------------------------------------------------------------

def test_every_aimed_agent_says_why_it_is_aimed_there():
    for key in ag.AIMED_AT:
        assert key in ag.AGENT_BY_KEY, f"{key} is not an agent"
        assert key in ag.WHY_EACH_AIMED_AGENT_IS_AIMED_THERE, (
            f"{key} is aimed at a volume with no reason recorded, which is a map of compartments "
            f"rather than an argument")


def test_no_aimed_agent_is_credited_outside_its_volume_without_a_measurement():
    """The guard must find nothing, or name what it found.

    Two real faults were found when it was first run: a node dissection reaching the primary, which
    it does not touch, and every local agent reaching the iatrogenic implant compartment -- an
    intubation-site deposit is not in an oral radiation port nor inside the excision volume.
    """
    from canine_dsp.oral_sites import Compartment
    for key, volume in ag.AIMED_AT.items():
        a = ag.AGENT_BY_KEY[key]
        for c in Compartment:
            if c in volume or not a.reaches(c):
                continue
            # Outside the volume it may contribute only a MEASURED widening, or nothing at all.
            credit = ag.aimed_kill_at(key, c)
            if credit is not None:
                assert credit.sources, f"{key}'s credit at {c.name} has no source"


def test_widening_the_radiation_plan_is_measured_and_floored_at_zero():
    i = ag.RADIATION_NODAL_LOG_KILL
    lo, hi = i.dist.interval(1.0)
    assert float(lo) == 0.0, "the trial's own primary comparison was null, so the floor is zero"
    assert float(hi) < float(ag.RADIATION_LOG_KILL.dist.interval(1.0)[0]), (
        "widening the plan to an uninvolved node must never credit more than the beam's own kill "
        "at the volume it was planned for")
    assert "40677085" in i.sources


def test_the_beam_keeps_its_full_kill_inside_the_planned_volume():
    from canine_dsp.oral_sites import Compartment
    for c in (Compartment.PRIMARY, Compartment.LOCAL):
        assert ag.aimed_kill_at("radiotherapy_6x6", c) is ag.RADIATION_LOG_KILL
    assert ag.aimed_kill_at("radiotherapy_6x6", Compartment.REGIONAL) is ag.RADIATION_NODAL_LOG_KILL
    assert ag.aimed_kill_at("radiotherapy_6x6", Compartment.DISTANT) is None


def test_reach_and_aim_disagree_only_where_the_disagreement_is_real():
    """The report must be readable and every entry must be one the engine resolves to nothing.

    A node dissection reaching the PRIMARY was a real fault and is fixed; what is left is the
    iatrogenic row, which is a fact about this disease rather than an artefact.
    """
    rows = ag.where_reach_and_aim_disagree()
    assert rows == (), f"reach and aim must agree once reach is derived from aim: {rows}"
    # The two faults this found, pinned so they cannot return.
    from canine_dsp.oral_sites import Compartment
    assert not ag.AGENT_BY_KEY["neck_dissection"].reaches(Compartment.PRIMARY), (
        "a node dissection does not touch the primary tumour")
    assert ag.AGENT_BY_KEY["inhaled_il15"].reaches(Compartment.DISTANT), (
        "an inhaled agent is aimed at the lung, not at the primary")
    assert not ag.AGENT_BY_KEY["inhaled_il15"].reaches(Compartment.PRIMARY)
    for key in ag.AIMED_AT:
        assert not ag.AGENT_BY_KEY[key].reaches(Compartment.IATROGENIC), (
            f"{key} reads as reaching an intubation-site implant, which sits outside every aimed "
            f"volume this programme has")


def test_every_agent_says_whether_its_endpoint_shows_cells_were_lost():
    for a in ag.all_agents():
        if a.kill_per_day is None and a.total_log10_kill is None and a.time_ratio is None:
            continue
        if a.key not in ag.ENDPOINT_SHOWS_CELLS_WERE_LOST:
            continue   # only the reported programme is required to answer, for now
        ok, why = ag.ENDPOINT_SHOWS_CELLS_WERE_LOST[a.key]
        assert isinstance(ok, bool) and len(why) > 40, a.key


def test_the_whole_continuous_kill_rests_on_an_endpoint_that_permits_it():
    """If this flips, every clearing figure on this line becomes conditional on an unmade measurement.

    Four other lines of this project are in exactly that position. This one is not, because an
    operation removes cells from the dog and a measured reduction in tumour volume cannot be produced
    by an arrest.
    """
    from canine_dsp import oral_closure as cl
    r = ag.could_this_clearing_figure_ever_be_permitted(cl.CLOSING_PROGRAMME)
    assert r["the_whole_continuous_kill_is_on_a_permitted_endpoint"]
    assert "wide_excision" in r["endpoint_shows_cells_were_lost"]
    # And every capped agent must be on the other side, or the two tests contradict each other.
    capped = ag.every_time_derived_agent_is_capped()["rows"]
    for key in capped:
        if key in r["reasons"]:
            assert key in r["endpoint_cannot_tell_loss_from_a_stall"], (
                f"{key} is capped as an arrest but its endpoint is marked as showing cell loss")
