"""The closure engine: every route at every site, computed, and calibrated against measured outcomes."""

from __future__ import annotations

from dataclasses import replace

import numpy as np
import pytest

from canine_dsp import oral_agents as ag
from canine_dsp import oral_closure as cl
from canine_dsp import oral_escapes as esc
from canine_dsp import oral_growth as gr
from canine_dsp import oral_sites as st
from canine_dsp import oral_toxicity as tox
from canine_dsp.oral_escapes import Effector, Link


def _state(stage=gr.Stage.II, credit=1.0, bone=False):
    return cl.State(stage, credit, cl.DOSING_WINDOW_DAYS, bone)


# ---------------------------------------------------------------------------
# A route removes an agent only when it really does.
# ---------------------------------------------------------------------------

def test_mhc_loss_leaves_the_mhc_independent_agents_standing():
    # The route breaks the MHC class I LINK, not the T-cell effector. The bispecific engager works
    # through CD3 with no presentation and the CAR reads surface antigen directly.
    route = next(e for e in esc.all_escapes() if e.key == "mhc1_loss")
    assert Effector.T_CELL not in route.breaks
    assert Link.MHC_I in route.breaks_links
    for key in ("cspg4_bispecific_engager", "cspg4_car_t"):
        assert cl.opposes(ag.AGENT_BY_KEY[key], route), key
    for key in ("cspg4_electrovaccination", "anti_pd1_antibody", "tyrosinase_dna_vaccine"):
        assert not cl.opposes(ag.AGENT_BY_KEY[key], route), key


def test_an_antigen_route_removes_only_the_agents_aimed_at_that_antigen():
    route = next(e for e in esc.all_escapes() if e.key == "antigen_absent_cspg4")
    assert route.antigen_specific_to == "CSPG4"
    removed = {a.key for a in ag.all_agents() if not cl.opposes(a, route)}
    assert removed == {"cspg4_electrovaccination", "cspg4_bispecific_engager", "cspg4_car_t"}
    # A different antigen, and a polyclonal agent, both stand.
    assert cl.opposes(ag.AGENT_BY_KEY["podoplanin_adc"], route)
    assert cl.opposes(ag.AGENT_BY_KEY["anti_pd1_antibody"], route)


def test_no_agent_claims_to_supply_the_tumour_s_own_antigen():
    for a in ag.all_agents():
        assert Link.ANTIGEN_PRESENT not in a.supplies_links, a.key


def test_a_burden_limited_route_does_not_bite_where_its_own_trial_says_it_does_not():
    route = next(e for e in esc.all_escapes() if e.key == "macrophage_burden_limit")
    assert route.inactive_at_stages == ("I",)
    activator = ag.AGENT_BY_KEY["l_mtp_pe"]
    assert cl.opposes(activator, route, _state(gr.Stage.I))
    assert not cl.opposes(activator, route, _state(gr.Stage.II))


def test_a_chain_fails_at_any_broken_link_not_only_at_all_of_them():
    # `any`, not `all`: requiring a route to break every link at once would make every immune route
    # inert, because no route does that.
    route = next(e for e in esc.all_escapes() if e.key == "mhc1_loss")
    vaccine = ag.AGENT_BY_KEY["cspg4_electrovaccination"]
    assert len(ag.links_needed_by(vaccine)) > 1
    assert not cl.opposes(vaccine, route)


def test_the_nk_row_is_not_the_t_cell_row_minus_something():
    # Losing MHC class I makes a cell a better NK target, not a worse one, so the two effectors are
    # opposed on that link rather than ordered on it.
    assert Link.MHC_I in ag.LINKS_NEEDED_BY_EFFECTOR[Effector.T_CELL]
    assert Link.MHC_I not in ag.LINKS_NEEDED_BY_EFFECTOR[Effector.NK]
    assert Link.PRIMING not in ag.LINKS_NEEDED_BY_EFFECTOR[Effector.NK]


# ---------------------------------------------------------------------------
# Delivery, access and attenuation.
# ---------------------------------------------------------------------------

def test_a_local_modality_delivers_nothing_at_a_distant_site():
    rng = np.random.default_rng(0)
    lung = cl._site("lung")
    for key in ("wide_excision", "electrochemotherapy", "intratumoral_viral_nanoparticle"):
        k = cl.kill_at(ag.AGENT_BY_KEY[key], lung, _state(), rng, 200)
        assert float(np.max(k)) == 0.0, key


def test_attenuation_is_declared_and_swept_not_invented_per_route():
    # The ledger records WHICH effector a route weakens and WHY, in prose, and no paper numbers any
    # of them. One declared factor is drawn per attenuation rather than per-route literals.
    assert cl.ATTENUATION_FACTOR.grade is ag.Grade.ASSUMED
    lo, hi = cl.ATTENUATION_FACTOR.dist.interval(0.999)
    assert lo >= 0.2 - 1e-9 and hi <= 1.0 + 1e-9


def test_two_attenuations_compound():
    rng = np.random.default_rng(1)
    route = next(e for e in esc.all_escapes()
                 if sum(1 for a in ag.all_agents() if cl.attenuations_acting_on(a, e) >= 2) > 0)
    agent = next(a for a in ag.all_agents() if cl.attenuations_acting_on(a, route) >= 2)
    one = float(np.median(cl.ATTENUATION_FACTOR.draw(np.random.default_rng(1), 20000)))
    both = float(np.median(cl.attenuation(agent, route, rng, 20000)))
    assert both < one


def test_the_burden_and_its_detection_threshold_come_from_one_draw():
    # Drawing the threshold separately compares the tumour against a different tumour, the same
    # paired-draw artefact the growth module already corrected once.
    rng = np.random.default_rng(2)
    cells, threshold, diameter = cl.burden_and_threshold(cl._site("gingiva_mandible"), rng, 5000)
    assert np.all(cells >= threshold - 1e-6), "a lesion cannot be smaller than the detection limit"
    assert np.all(diameter >= cl.SMALLEST_DETECTABLE_CM - 1e-9)


def test_a_growing_tumour_grows():
    # The sign that was wrong: net is kill minus growth, so a negative net must INCREASE the burden.
    rng = np.random.default_rng(3)
    nothing = cl.extinction_share("lung", (), _state(), rng, 4000)
    assert nothing["median_net_per_day"] < 0.0
    assert nothing["share_extinct"] == 0.0
    assert nothing["median_log10_cells_left"] > 0.0


# ---------------------------------------------------------------------------
# One mark per row, exactly once.
# ---------------------------------------------------------------------------

def test_the_marks_cover_every_site_row_exactly_once():
    cells = cl.ledger(_state(), n=60, seed=0)
    report = cl.cover_exactly_once(cl.marks(cells))
    assert report["rows"] == len(st.all_sites())
    assert sum(report["by_mark"].values()) == report["rows"]


def test_a_row_that_is_not_occupied_never_reads_as_closed():
    the_marks = cl.marks(cl.ledger(_state(), n=60, seed=0))
    for s in st.all_sites():
        if s.status is not st.Status.OCCUPIED:
            assert the_marks[s.key] in (cl.Mark.NOT_APPLICABLE, cl.Mark.NOT_SHOWN_OCCUPIED,
                                        cl.Mark.OUT_OF_SCOPE), s.key


def test_an_unknown_site_in_the_marks_raises():
    the_marks = cl.marks(cl.ledger(_state(), n=60, seed=0))
    the_marks["a_site_that_does_not_exist"] = cl.Mark.CLOSED
    with pytest.raises(cl.ClosureError, match="exactly once"):
        cl.cover_exactly_once(the_marks)


def test_the_ledger_covers_every_expanded_cell():
    cells = cl.ledger(_state(), n=40, seed=0)
    assert len(cells) == len(esc.cells())


# ---------------------------------------------------------------------------
# Measured outcomes as tests.
# ---------------------------------------------------------------------------

def test_each_anchor_is_read_as_the_range_its_denominator_supports():
    for a in cl.ANCHORS:
        lo, hi = a.interval
        assert lo < a.observed < hi
        assert a.passes(a.observed)
        # A small cohort constrains loosely and a large one tightly.
    tight = next(a for a in cl.ANCHORS if a.n > 130)
    loose = next(a for a in cl.ANCHORS if a.n < 25)
    assert (tight.interval[1] - tight.interval[0]) < (loose.interval[1] - loose.interval[0])


def test_a_circular_anchor_is_excluded_from_the_tests():
    v = cl.calibration_verdict(n=1500, seed=1)
    assert set(v["circular_and_excluded"]) == set(cl.CIRCULAR_ANCHORS)
    assert v["usable_as_tests"] == len(cl.ANCHORS) - len(cl.CIRCULAR_ANCHORS)


def test_the_margin_prevalence_is_outcome_calibrated_and_said_so():
    route = next(e for e in esc.all_escapes() if e.key == "margin_residual")
    assert route.prevalence is not None
    assert abs(route.prevalence.central - 39.0 / 139.0) < 0.01
    assert "OUTCOME-CALIBRATED" in route.note
    assert not route.shares_input_with_site, "a count must not be read twice under two names"


def test_the_failing_anchor_names_what_it_implicates():
    v = cl.calibration_verdict(n=1500, seed=1)
    for key in v["failing"]:
        assert key in v["what_each_failure_implicates"]
        assert len(v["what_each_failure_implicates"][key]) > 150


def test_nothing_was_tuned_to_make_an_anchor_pass():
    # The honest state: the one genuine test currently FAILS, in the shallow direction, and the
    # module says which missing term it implicates.
    v = cl.calibration_verdict(n=1500, seed=1)
    assert v["all_failures_are_in_the_shallow_direction"]


# ---------------------------------------------------------------------------
# Two different questions.
# ---------------------------------------------------------------------------

def test_the_share_question_and_the_cell_question_are_not_the_same():
    rng = np.random.default_rng(7)
    r = cl.share_of_dogs_clear_at("gingiva_mandible", cl.STANDARD_CARE_AGENTS, _state(),
                                  rng, n=3000, cell_draws=120)
    assert 0.0 < r["share_of_dogs_clear"] < 1.0
    assert r["routes_with_no_measured_prevalence"] > 0


def test_an_unmeasured_prevalence_is_declared_and_swept():
    assert cl.UNMEASURED_PREVALENCE.grade is ag.Grade.ASSUMED
    lo, hi = cl.UNMEASURED_PREVALENCE.dist.interval(0.999)
    assert lo >= 0.1 - 1e-9 and hi <= 0.9 + 1e-9


def test_the_four_faults_each_have_a_recorded_status():
    faults = cl.the_four_faults_this_check_looks_for()
    assert len(faults) == 4
    for fault, status in faults.items():
        assert len(status) > 100, fault


# ---------------------------------------------------------------------------
# A closure may not rest on a mechanism its own escape removes.
# ---------------------------------------------------------------------------

def test_the_pairing_guard_fires_on_the_fault_it_exists_for():
    r = cl.the_pairing_check_bites()
    assert r["checkpoint antibody against presentation loss"]
    assert r["the engager against the loss of its own antigen"]
    # The agents built to survive presentation loss must not be caught by it.
    assert r["the engager against presentation loss, which it survives by design"] == ()
    assert r["the checkpoint antibody against the loss of an antigen it does not use"] == ()


def test_no_cell_is_closed_by_an_agent_the_route_disables():
    cells = cl.ledger(_state(), n=40, seed=0)
    assert cl.no_closure_rests_on_a_disabled_mechanism(cells) == {}


def test_the_guard_catches_a_planted_bad_closure():
    cells = cl.ledger(_state(), n=40, seed=0)
    key = next((c.route, c.site) for c in cells if c.closed and c.route == "mhc1_loss")
    i = next(n for n, c in enumerate(cells) if (c.route, c.site) == key)
    cells[i] = replace(cells[i], agents_standing=("anti_pd1_antibody",))
    with pytest.raises(cl.ClosureError, match="mechanism the escape removes"):
        cl.no_closure_rests_on_a_disabled_mechanism(cells)


def test_interferon_dependence_is_per_agent_not_per_effector():
    # PD-1 blockade needs the ligand interferon induces; CTLA-4 blockade acts at priming and does not.
    assert Link.IFN_RESPONSE in ag.links_needed_by(ag.AGENT_BY_KEY["anti_pd1_antibody"])
    assert Link.IFN_RESPONSE not in ag.links_needed_by(ag.AGENT_BY_KEY["anti_ctla4_antibody"])
    assert Link.IFN_RESPONSE not in ag.LINKS_NEEDED_BY_EFFECTOR[Effector.T_CELL]
    route = next(e for e in esc.all_escapes() if e.key == "ifn_pathway_loss")
    removed = {a.key for a in ag.all_agents() if not cl.opposes(a, route)}
    assert removed == {"anti_pd1_antibody"}


def test_a_route_that_removes_nothing_says_which_kind_it_is():
    silent = ag.routes_that_defeat_nothing(cl.opposes)
    assert set(silent) == {"antigen_absent_cancer_testis", "nkg2d_ligand_shedding"}
    assert "class exclusion" in silent["antigen_absent_cancer_testis"]
    assert "CATALOGUE GAP" in silent["nkg2d_ligand_shedding"]


def test_an_attenuating_route_is_not_reported_as_biting_nothing():
    # Attenuation is a multiplier, so removing no agent is what it is supposed to do.
    attenuators = [e for e in esc.all_escapes()
                   if not (e.breaks or e.breaks_links or e.antigen_specific_to)]
    assert len(attenuators) > 10
    assert not set(e.key for e in attenuators) & set(ag.routes_that_defeat_nothing(cl.opposes))


# ---------------------------------------------------------------------------
# One dog's growth rate, used on both sides.
# ---------------------------------------------------------------------------

def test_a_share_across_dogs_varies_the_growth_rate_between_dogs():
    # One growth rate per model predicts that no dog is ever free of disease, because a share of dogs
    # clearing can only come from variation BETWEEN dogs.
    draws = cl.bar_draws_for(gr.Stage.II, np.random.default_rng(0), 4000)
    assert draws.std() > 0.01
    assert abs(float(np.median(draws)) - cl._bar_for(gr.Stage.II)) < 0.01


def test_the_route_ledger_still_uses_one_bar_per_stage():
    # The cached median is right there: a thousand cells comparing one quantity must not each draw it
    # afresh and pass or fail on the noise.
    a = cl._bar_for(gr.Stage.II)
    b = cl._bar_for(gr.Stage.II)
    assert a == b


def test_a_time_ratio_kill_is_paired_with_the_bar_it_is_subtracted_from():
    # k = g(1 - 1/T) against a bar of g gives net = -g/T, so the net must ALWAYS be negative. Drawing
    # the two independently lets a fast tumour's drug be scored against a slow tumour's growth and the
    # net comes out positive by chance.
    rng = np.random.default_rng(0)
    g = cl.bar_draws_for(gr.Stage.II, rng, 2000)
    vaccine = ag.AGENT_BY_KEY["cspg4_electrovaccination"]
    kill = cl.kill_at(vaccine, cl._site("gingiva_mandible"), _state(), rng, 2000, growth=g)
    assert np.all(kill - g < 0.0), "a delay-derived kill can never exceed the growth it was derived from"


def test_pairing_the_draw_changes_the_answer():
    # Not a tidiness fix: unpaired draws put part of the space in a state no dog can be in.
    rng = np.random.default_rng(3)
    site = cl._site("gingiva_mandible")
    g = cl.bar_draws_for(gr.Stage.II, rng, 4000)
    vaccine = ag.AGENT_BY_KEY["cspg4_electrovaccination"]
    paired = cl.kill_at(vaccine, site, _state(), np.random.default_rng(4), 4000, growth=g)
    unpaired = cl.kill_at(vaccine, site, _state(), np.random.default_rng(4), 4000)
    assert float(np.mean(unpaired - g > 0.0)) > 0.0, "unpaired draws make some tumours shrink"
    assert float(np.mean(paired - g > 0.0)) == 0.0


# ---------------------------------------------------------------------------
# One measurement, charged once. An arrest bounded by one.
# ---------------------------------------------------------------------------

def test_five_agents_share_two_kill_measurements():
    # The fact that makes the rest of this section necessary.
    from collections import defaultdict
    shared = defaultdict(list)
    for a in ag.all_agents():
        if a.kill_per_day is not None:
            shared[a.kill_per_day.name].append(a.key)
    multi = {k: v for k, v in shared.items() if len(v) > 1}
    assert multi, "this line has kill inputs carried by more than one agent"
    assert sum(len(v) for v in multi.values()) >= 5


def test_one_measurement_is_charged_once_however_many_agents_carry_it():
    rng = np.random.default_rng(0)
    site = cl._site("gingiva_mandible")
    state = _state()
    bar = cl.bar_draws_for(state.stage, rng, 4000)
    one = cl.net_rate(("anti_pd1_antibody",), site, state, bar, np.random.default_rng(5), 4000)
    two = cl.net_rate(("anti_pd1_antibody", "anti_ctla4_antibody"), site, state, bar,
                      np.random.default_rng(5), 4000)
    k1 = float(np.median(one["kill_per_day"]))
    k2 = float(np.median(two["kill_per_day"]))
    # The second agent adds, because it raises the share of dogs responding, but NOT a second full
    # measured rate: summing the agents would double it exactly.
    assert k2 > k1
    assert k2 < 2.0 * k1, "two agents carrying one measurement must not charge it twice"


def test_an_arrest_can_never_reverse_growth():
    r = cl.arrest_cannot_reverse_growth(n=4000)
    assert r["share_where_the_composed_form_shrinks_the_tumour"] == 0.0
    # And the additive form, which this replaced, does exactly that.
    assert r["share_where_the_additive_form_would_have"] > 0.2
    assert r["median_growth_remaining"] > 0.0


def test_the_arrest_and_kill_terms_are_reported_separately():
    rng = np.random.default_rng(1)
    site = cl._site("gingiva_mandible")
    state = _state()
    bar = cl.bar_draws_for(state.stage, rng, 2000)
    prog = cl.VACCINE_PROGRAMME + ("anti_pd1_antibody",)
    r = cl.net_rate(prog, site, state, bar, rng, 2000)
    assert "cspg4_electrovaccination" in r["arrest_agents"]
    assert "anti_pd1_antibody" in r["kill_agents"]
    assert not set(r["arrest_agents"]) & set(r["kill_agents"])


def test_the_axes_the_clearing_figure_rests_on_are_enumerated_from_what_is_swept():
    r = cl.axes_the_clearing_figure_rests_on(n=600, seed=3)
    assert r["rows"], "no swept input was found, so the enumeration is reading nothing"
    # Most swept inputs are inert in any one figure; the point is to say which are not.
    assert len(r["swept_but_inert_here"]) > len(r["axes_this_figure_rests_on"])
    assert r["the_dominant_unknown"] is not None
    # Pinning an axis must not change the answer by more than the answer itself.
    for row in r["rows"]:
        assert 0.0 <= row["share_with_this_axis_pinned"] <= 1.0


def test_an_unsourced_input_is_settled_by_testing_which_answer_it_moves():
    r = cl.where_the_attenuation_factor_binds(n=120, seed=4)
    assert r["binds_in_the_ledger"], (
        "if this stops moving the ledger the audit's wording must change with it")
    assert not r["binds_in_the_clearing_figure"]
    assert r["results"]["held at the weak end"]["open_cells"] > \
           r["results"]["held at the strong end"]["open_cells"]


def test_the_reported_programme_is_every_agent_priced_and_exists_today():
    for key in cl.CLOSING_PROGRAMME:
        a = ag.AGENT_BY_KEY[key]
        assert a.tier is ag.Tier.EXISTS_TODAY, f"{key} is not an agent that exists today for a dog"
    keys = set(cl.CLOSING_PROGRAMME)
    unpriced = set(tox.agents_carrying_a_kill_with_no_harm_entry()) & keys
    assert not unpriced, f"the reported programme rests on unpriced agents: {sorted(unpriced)}"


def test_the_reported_programme_is_survivable():
    g = tox.gate(cl.CLOSING_PROGRAMME_AS_GIVEN, n=3000)
    assert g["passes"], f"binding organ {g['binding_organ']} at {g['worst_organ_load']:.3f}"


def test_the_clearing_share_is_split_into_kill_and_falling_bar():
    r = cl.is_the_clearing_a_kill_or_a_falling_bar(n=1500, seed=2)
    assert r["arrest_only_agents"] and r["kill_agents"]
    assert not set(r["arrest_only_agents"]) & set(r["kill_agents"])
    # Removing either half must lower the share, or the split is reading nothing.
    assert r["share_clearing_with_every_arrest_removed"] < r["share_clearing_as_reported"]
    assert r["share_clearing_with_every_kill_removed"] < r["share_clearing_as_reported"]
    # On this line the kill carries it. If that flips, the ten-year claim changes with it.
    assert r["what_carries_it"] == "THE KILL"


# ---------------------------------------------------------------------------
# The dog's own immune competence. Every assertion below RECOMPUTES.
# ---------------------------------------------------------------------------

class _Point:
    def __init__(self, v): self._v = float(v); self.median = float(v)
    def draw(self, rng, n): return np.full(n, self._v)
    def quantile(self, q): return self._v
    def interval(self, mass): return (self._v, self._v)


def _clearing_at_competence(v, site="gingiva_mandible", n=1200, seed=1, agents=None):
    kept = ag.IMMUNE_COMPETENCE.dist
    try:
        object.__setattr__(ag.IMMUNE_COMPETENCE, "dist", _Point(v))
        state = cl.State(gr.Stage.II, 1.0, cl.DOSING_WINDOW_DAYS, False)
        r = cl.holding_versus_clearing(site, agents or cl.CLOSING_PROGRAMME, state,
                                       np.random.default_rng(seed), n)
        return float(r["the clearing verdict"]["share_of_draws_clearing"])
    finally:
        object.__setattr__(ag.IMMUNE_COMPETENCE, "dist", kept)


#: A programme that still carries the one-sided shortfall, so the term has a subject to be tested on.
#: The reported programme no longer does -- all four of its immune agents are credited from outcomes
#: measured in dogs of this disease, so they take the symmetric term instead -- and testing a penalty
#: against a programme exempt from it would pass whatever the code did.
_PROGRAMME_THAT_STILL_PAYS_THE_SHORTFALL = cl.CLOSING_PROGRAMME + ("il12_gene_electrotransfer",)


def test_full_competence_reproduces_the_model_as_it_stood():
    """Zero shortfall must change nothing, or the multiplier is not a sensitivity but a thumb."""
    state = cl.State(gr.Stage.II, 1.0, cl.DOSING_WINDOW_DAYS, False)
    kept = ag.IMMUNE_COMPETENCE.dist
    try:
        object.__setattr__(ag.IMMUNE_COMPETENCE, "dist", _Point(1.0))
        at_one = float(cl.holding_versus_clearing(
            "gingiva_mandible", _PROGRAMME_THAT_STILL_PAYS_THE_SHORTFALL, state,
            np.random.default_rng(1), 1200)["the clearing verdict"]["share_of_draws_clearing"])
    finally:
        object.__setattr__(ag.IMMUNE_COMPETENCE, "dist", kept)
    assert at_one > _clearing_at_competence(
        0.5, agents=_PROGRAMME_THAT_STILL_PAYS_THE_SHORTFALL), (
        "a less competent dog must not clear more often than a fully competent one")


def test_a_less_competent_dog_clears_less_often_at_every_site():
    for site in ("gingiva_mandible", "lung"):
        high = _clearing_at_competence(1.0, site=site,
                                       agents=_PROGRAMME_THAT_STILL_PAYS_THE_SHORTFALL)
        low = _clearing_at_competence(0.5, site=site,
                                      agents=_PROGRAMME_THAT_STILL_PAYS_THE_SHORTFALL)
        assert low < high, f"{site}: {low} is not below {high}"


def test_the_symmetric_term_is_centred_and_does_not_shift_the_figure_much():
    """A CENTRED term must not move the headline the way a penalty does.

    The check that matters is directional: pinning the symmetric multiplier at 1.0 must leave the
    figure close to the swept value, because the sweep is centred there. A term that moved the figure
    a long way while claiming to be centred would be a penalty wearing the wrong label.
    """
    state = cl.State(gr.Stage.II, 1.0, cl.DOSING_WINDOW_DAYS, False)
    kept = ag.HOW_THIS_DOG_DIFFERS_FROM_THE_TRIAL_DOGS.dist
    try:
        object.__setattr__(ag.HOW_THIS_DOG_DIFFERS_FROM_THE_TRIAL_DOGS, "dist", _Point(1.0))
        pinned = float(cl.holding_versus_clearing(
            "gingiva_mandible", cl.CLOSING_PROGRAMME, state,
            np.random.default_rng(1), 1200)["the clearing verdict"]["share_of_draws_clearing"])
    finally:
        object.__setattr__(ag.HOW_THIS_DOG_DIFFERS_FROM_THE_TRIAL_DOGS, "dist", kept)
    swept = float(cl.holding_versus_clearing(
        "gingiva_mandible", cl.CLOSING_PROGRAMME, state,
        np.random.default_rng(1), 1200)["the clearing verdict"]["share_of_draws_clearing"])
    assert abs(pinned - swept) < 0.08, (
        f"a centred term moved the figure from {pinned} to {swept}, which is a penalty not a spread")


def test_the_penalty_falls_on_every_agent_that_needs_the_dog_s_own_t_cells():
    """...AND ONLY ON THOSE WHOSE RATE DOES NOT ALREADY CONTAIN IT.

    The exemption is the point: a rate credited from a measured clinical outcome in dogs of this
    disease was produced BY aged immune systems, so the penalty is already inside the number and
    charging it again is double counting. The penalty is for a rate transferred from a young animal,
    a cell line or another species.
    """
    for a in ag.all_agents():
        key = a.key
        needs_t_cells = (a.modality is ag.ModalityClass.VACCINE
                         or ag.Effector.T_CELL in a.effectors)
        if not needs_t_cells or a.modality in (ag.ModalityClass.CELL_THERAPY,
                                               ag.ModalityClass.BISPECIFIC):
            continue
        if ag.ageing_is_already_priced_in(key):
            assert ag.ageing_exposure(key) == 0.0, (
                f"{key} is credited from a canine clinical outcome and is still charged "
                f"{ag.ageing_exposure(key)} of the ageing penalty, which double counts it")
        else:
            assert ag.ageing_exposure(key) == 1.0, (
                f"{key} needs the dog's own T cells, is not outcome-credited, and is charged only "
                f"{ag.ageing_exposure(key)} of the ageing penalty")


def test_every_outcome_credited_agent_names_the_cohort_that_prices_the_ageing():
    """An exemption that does not say WHICH dogs is an assertion, not a transfer."""
    for key, why in ag.CREDITED_FROM_A_CANINE_CLINICAL_OUTCOME.items():
        assert key in ag.AGENT_BY_KEY, f"{key} is not an agent"
        assert "dog" in why.lower(), f"{key}'s exemption does not name a canine cohort"
        inp = ag.AGENT_BY_KEY[key].kill_per_day or ag.AGENT_BY_KEY[key].time_ratio
        assert inp is not None, f"{key} carries no strength input to be credited from"
        assert inp.grade in (ag.Grade.MEASURED, ag.Grade.DERIVED), (
            f"{key} claims an outcome credit but its input is graded {inp.grade.name}; a TRANSFERRED "
            f"or ASSUMED rate did not come from dogs of this disease and must pay the penalty")


def test_the_reported_programme_pays_no_ageing_penalty_and_the_term_is_not_dead():
    """Both halves, because either alone would be the flattering reading.

    If the exemption emptied the term entirely it would be unfalsifiable bookkeeping. It does not:
    eight agents still carry it, and they are exactly the ones whose rates come from somewhere other
    than a dog with this disease.
    """
    assert all(ag.ageing_exposure(k) == 0.0 for k in cl.CLOSING_PROGRAMME)
    still_charged = ag.agents_weakened_by_the_dog_s_own_immune_system()
    assert len(still_charged) >= 5, (
        "the ageing term now charges almost nothing, which makes it decoration")
    for key in still_charged:
        assert not ag.ageing_is_already_priced_in(key)


def test_immune_ageing_is_in_the_patient_model_and_not_in_the_escape_list():
    """Charged as one route of thirty-nine it would be divided by thirty-nine, always favourably."""
    for e in esc.all_escapes():
        text = (e.key + " " + (e.note or "")).lower()
        assert "immunosenescen" not in text and "immune ageing" not in text, (
            f"{e.key} files a property of the patient as an escape route")
    assert ag.IMMUNE_COMPETENCE.grade is ag.Grade.TRANSFERRED
    assert ag.IMMUNE_COMPETENCE.transfer is not None


def test_a_shrinkage_endpoint_licenses_a_floor_and_not_a_value():
    r = cl.what_a_shrinkage_endpoint_can_actually_demonstrate(n=2000, seed=3)
    # The endpoint cannot see past the imaging floor, so it covers a small part of the distance.
    assert 0.0 < r["fraction_of_the_distance_the_endpoint_covers"] < 0.25
    assert r["log10_the_endpoint_can_witness"] < r["log10_required_to_clear"]
    # And the operation must stay a one-off removal rather than a rate.
    assert ag.AGENT_BY_KEY["wide_excision"].kill_per_day is None
    assert ag.AGENT_BY_KEY["wide_excision"].total_log10_kill is not None
    from canine_dsp.oral_sites import Compartment
    assert ag.aimed_kill_at("wide_excision", Compartment.DISTANT) is None, (
        "an excision cannot touch what it does not excise")


def test_the_clearing_figure_cannot_be_two_different_dogs():
    """A PENALTY MUST NEVER IMPROVE A PROGRAMME, and the way that happens is a moving route.

    Relayed from another line, where halving immune competence IMPROVED a programme from -4.80 to
    -1.48 logs. The cause was not the competence term: that line picks the escape set against the
    programme by a cheapest-first search, so weakening the agents made a DIFFERENT set qualify, and
    the two nets described two different dogs. Neither of the numbers that usually reveals this -- the
    escape count and the share of dogs -- moved.

    THIS LINE CANNOT HAVE THAT FAULT, and the test says why rather than asserting it: the clearing
    figure takes the site and the agent list as ARGUMENTS and chooses no route at all, so nothing
    downstream of competence can re-select anything. The test holds everything fixed, moves only
    competence, and requires the figure to fall monotonically -- which is what a penalty does.
    """
    import inspect
    src = inspect.getsource(cl.extinction_share) + inspect.getsource(cl.holding_versus_clearing)
    assert "opposes(" not in src, (
        "the clearing path now filters agents by a route, so a competence change could re-select the "
        "route and the figure would compare two different dogs")
    shares = [_clearing_at_competence(c) for c in (1.0, 0.75, 0.5)]
    assert shares == sorted(shares, reverse=True), (
        f"clearing does not fall monotonically as the dog's immune system weakens: {shares}")


def test_no_escape_is_scoped_to_where_its_evidence_was_measured():
    """A property of the cancer travels with the cancer; a property of the organ does not.

    Six routes on this line were scoped by where their evidence came from. Three were scoped to the
    standard radiation field, which is a property of the TREATMENT PLAN and says nothing about whether
    a radioresistant cell is radioresistant in the lung; one had the inverse omission, scoped to
    distant sites as though a primary contained no quiescent cells.
    """
    assert esc.every_route_says_whether_it_is_about_the_cancer_or_the_place() == ()


def test_rescoping_lengthened_the_ledger_without_opening_a_cell():
    """A SKIPPED CELL IS NEITHER CLOSED NOR OPEN, so the old count was short, not flattering.

    This is the half of the correction that is easy to get backwards. Every cell the rescoping adds is
    one where the route's own agent was not acting at that site, so it closes; the count rises and the
    open set does not move. The test pins the direction, not the figure: if a future change makes a
    rescored cell open, that is a real finding and this test should fail so it gets looked at.
    """
    state = cl.State(gr.Stage.II, 1.0, cl.DOSING_WINDOW_DAYS, False)
    cells = cl.ledger(state, n=120, seed=3)
    assert len(cells) == len(esc.cells())
    rescored = {k for k, (kind, _) in esc.PLACE_OR_CELL.items() if kind != "PLACE"}
    assert len(rescored) == 6
    opens_by_route = {c.route for c in cells if not c.closed}
    assert not (opens_by_route & rescored), (
        f"a rescored route now reads open: {sorted(opens_by_route & rescored)}. That is a finding, "
        f"not a test failure to paper over -- look at which site and why.")
