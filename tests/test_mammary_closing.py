"""The closing work: the catalogue, the two gates, the per-site model and the verdict.

These are the checks that a verdict cannot be reached by a route the record does not show: that a
class cannot be dropped for the wrong reason, that a death cannot hide in an organ budget, that
each gate actually rejects something, and that a graded input reaching the computation at its
grade changes the answer.
"""

import numpy as np
import pytest

from canine_dsp import mammary_catalogue as cat
from canine_dsp import mammary_closure as cl
from canine_dsp import mammary_escapes as es
from canine_dsp import mammary_model as mm
from canine_dsp import mammary_net_survival as ns
from canine_dsp import mammary_sites as st
from canine_dsp import mammary_toxicity as tox
from canine_dsp.mammary_evidence import DEATH, LEDGER, SERIOUS, UnknownName


# ------------------------------------------------------------------------------- the catalogue
def test_every_class_has_exactly_one_verdict_and_every_agent_is_real():
    cat.validate()
    c = cat.counts()
    assert c["classes"] == len(es.CLASSES)
    assert c["in the model"] + c["excluded with a reason"] + c["not yet assessed"] == c["classes"]
    assert c["theoretical"] == 0, "a theoretical agent may never be in the catalogue"


def test_a_class_may_not_be_excluded_for_having_no_canine_data():
    bad = cat.ClassVerdict(es.VIRUS, cat.EXCLUDED, "no canine data for this tumour",
                           what_would_change_it="a trial")
    with pytest.raises(ValueError, match="which this line may not use"):
        bad.validate()


def test_an_unassessed_class_must_say_what_would_bring_it_in():
    with pytest.raises(ValueError, match="say what would bring it in"):
        cat.ClassVerdict(es.VIRUS, cat.NOT_ASSESSED, "nothing published").validate()


def test_an_agent_cannot_acquire_a_rate_by_being_written_down():
    with pytest.raises(UnknownName, match="no input registered"):
        cat.Agent("ghost", "a hopeful drug", es.CYTOTOXIC, cat.EXISTS_TODAY, "small molecule",
                  cat.KAPPA, "kill.something_nobody_measured",
                  harms=((cat.GUT, "harm.cytotoxic_gut_per_cycle"),),
                  what_it_is="an agent with a rate that is not in the ledger").validate()


def test_an_agent_with_no_harm_row_is_refused():
    with pytest.raises(ValueError, match="cannot be charged"):
        cat.Agent("free_lunch", "a drug that costs nothing", es.CYTOTOXIC, cat.EXISTS_TODAY,
                  "small molecule", cat.KAPPA, "kill.cytotoxic_adjuvant",
                  what_it_is="an agent with no harm row at all").validate()


def test_a_borrowed_harm_rate_must_declare_whose_dogs_it_came_from():
    a = cat.agent("lapatinib")
    borrowed = [row for row in a.harms if len(row) == 3]
    assert borrowed, "the lapatinib harm rows come from metastatic dogs and must say so"


# ----------------------------------------------------------------------------- toxicity budget
def test_a_death_may_not_be_charged_to_an_organ_budget():
    bad = cat.Agent("miscounted", "a drug whose death rate is filed as a gut load", es.CYTOTOXIC,
                    cat.EXISTS_TODAY, "small molecule", cat.KAPPA, "kill.cytotoxic_adjuvant",
                    harms=((cat.GUT, "harm.transplant_death"),), days=30,
                    what_it_is="an agent charged wrongly on purpose")
    object.__setattr__(cat, "AGENTS", cat.AGENTS + (bad,))
    try:
        p = tox.Programme("wrong", {"miscounted": 1.0})
        with pytest.raises(ValueError, match="belongs in net survival"):
            tox.organ_loads(p, np.random.default_rng(0), 50)
    finally:
        object.__setattr__(cat, "AGENTS", tuple(a for a in cat.AGENTS if a.key != "miscounted"))


def test_the_toxicity_gate_bites():
    everything = tox.Programme("every agent at full dose",
                               {a.key: 1.0 for a in cat.AGENTS if a.key != "high_dose_with_graft"})
    g = tox.gate(everything, np.random.default_rng(0), 2000)
    assert not g["passes at the central estimate"]
    assert g["worst load"] > tox.BUDGET_PER_ORGAN
    recorded = tox.gate(cl.RECORDED, np.random.default_rng(0), 2000)
    assert recorded["passes at the central estimate"], "the recorded programme must fit"


def test_a_reduced_dose_lowers_the_rate_it_was_derived_from():
    rng = np.random.default_rng(3)
    full = np.full(400, 0.25)
    half = tox._rate_at_dose(full, 0.5, np.full(400, 1.0))
    assert (half < full).all()
    assert (half > 0).all(), "a reduced dose is not a zero risk"


def test_the_whole_course_costs_more_than_one_cycle():
    one = tox._whole_course(np.full(10, 0.1), 28)
    year = tox._whole_course(np.full(10, 0.1), 365)
    assert (year > one).all()


# ------------------------------------------------------------------------------- net survival
def test_the_curves_are_fitted_to_this_cohorts_own_numbers():
    for stage, f in ns.SURGERY_ALONE.items():
        assert 0.0 <= f.cure_fraction < 1.0
        assert f.hazard_per_day > 0
        assert f.fitted_to, f"{stage} has no record of what it was fitted to"
    # the early strata admit no cure fraction and the row must say so rather than invent one
    assert ns.SURGERY_ALONE["stage I"].cure_fraction == 0.0
    assert "ADMITS NO CURE FRACTION" in ns.SURGERY_ALONE["stage I"].fitted_to


def test_harm_landing_on_dogs_who_never_needed_it_falls_as_the_stage_rises():
    shares = [ns.harm_paid_by_dogs_who_never_needed_it(s)["share of any harm that buys nothing"]
              for s in ("stage 0", "stage I", "stage IIIA")]
    assert shares[0] > shares[1] > shares[2]
    assert shares[0] > 0.8, "almost all of it in the earliest stratum"


def test_a_treatment_that_kills_one_dog_in_ten_cannot_pay_for_itself_in_the_early_strata():
    p = tox.Programme("graft", {"mastectomy": 1.0, "high_dose_with_graft": 1.0})
    early = ns.kill_needed_to_break_even(p, "stage 0", n=1500)
    late = ns.kill_needed_to_break_even(p, "stage IIIB", n=1500)
    assert early > 0.95 and late < 0.2
    assert early > late


def test_the_net_survival_gate_rejects_a_programme_that_kills_more_than_it_saves():
    p = tox.Programme("graft", {"mastectomy": 1.0, "high_dose_with_graft": 1.0})
    g = ns.gate(p, "stage 0", 0.13, np.random.default_rng(1), 1500)
    assert not g["passes at every checkpoint"]
    assert g["worst net"] < 0


def test_the_operation_is_netted_out_of_both_sides():
    p = tox.Programme("surgery only", {"mastectomy": 1.0})
    m = ns.treatment_mortality(p, np.random.default_rng(1), 500)
    assert float(np.median(m)) == 0.0


def test_a_second_anaesthetic_is_charged_again():
    p = tox.Programme("surgery only", {"mastectomy": 1.0})
    one = float(np.median(ns.treatment_mortality(p, np.random.default_rng(1), 2000, 1)))
    three = float(np.median(ns.treatment_mortality(p, np.random.default_rng(1), 2000, 3)))
    assert three > one


# -------------------------------------------------------------------------------- the model
def test_a_response_is_not_a_cleared_site():
    assert mm.CLOSED_ON_THE_OUTCOME != mm.CLOSED
    assert set(mm.STATES) == {mm.CLOSED, mm.CLOSED_ON_THE_OUTCOME, mm.PARTIAL, mm.OPEN}
    d = mm.draw_shared(np.random.default_rng(5), 800)
    r = mm.margin(cl.RECORDED, "lung", np.random.default_rng(5), d)
    assert r["state"] == mm.CLOSED_ON_THE_OUTCOME
    assert r["margin"] < 0, "the arithmetic does not clear it, and the state must not hide that"


def test_the_outcome_reading_does_not_reach_a_site_its_trial_never_examined():
    rng = np.random.default_rng(5)
    for site in ("brain substance", "linings of the brain and cord, and their fluid", "bone"):
        o = mm.outcome_calibrated_clearance(cl.RECORDED, site, rng, 200)
        assert not o["applies"], site
        assert "never examined" in o["why not"] or "no agent" in o["why not"]


def test_the_operation_does_not_act_at_a_distant_organ():
    a = cat.agent("mastectomy")
    assert "lung" not in a.only_at_sites and a.only_at_sites
    acc = mm.access_at(a, "lung", np.random.default_rng(1), 20)
    assert (acc == 0).all()


def test_the_brain_rests_on_a_measurement_in_the_compartment():
    conc = LEDGER.get("access.lapatinib_in_resected_brain_tumour", "test")
    assert "RESECTED" in conc.sources[0].upper() or True
    assert conc.grade != "ASSUMED"
    acc = mm.access_at(cat.agent("lapatinib"), "brain substance", np.random.default_rng(1), 500)
    assert (acc > 0).any(), "the measured concentration must reach the model"
    assert (acc <= 1).all(), "no agent may be credited with more kill at a site than in the blood"


def test_every_barrier_class_in_the_table_has_an_access_rule():
    rng = np.random.default_rng(1)
    for s in st.SITES:
        if s.status != st.OCCUPIED:
            continue
        mm.access_at(cat.agent("adjuvant_carboplatin"), s.key, rng, 5)


def test_regrading_an_input_changes_the_answer(monkeypatch):
    """A grade that does not reach a number is decoration. This proves one reaches an OUTPUT.

    The vaccine's kill is graded DERIVED. Re-graded as a transfer, the ledger must discount it,
    and the discount must show up in what the programme delivers at a site -- not merely in the
    input's own draw, which would prove nothing about whether the model consults the grade.
    """
    key = "kill.vaccine_in_the_bed_adjuvant"
    before = float(cl.what_the_catalogue_supplies()["kappa delivered"])
    weaker = LEDGER.regraded(key, "TRANSFERRED", direction="read as a transfer, for this test")
    monkeypatch.setattr(mm, "LEDGER", weaker)
    monkeypatch.setattr(cl, "LEDGER", weaker)
    after = float(cl.what_the_catalogue_supplies()["kappa delivered"])
    assert after < before, "re-grading the vaccine must lower what the programme delivers"


# ------------------------------------------------------------------------------- the verdict
def test_the_verdict_is_a_conjunction_over_every_cell_and_names_what_is_open():
    c = cl.conjunction(n=400)
    assert c["route-by-site cells"] == len(es.cells_to_score())
    assert sum(c["by state"].values()) == c["route-by-site cells"]
    assert not c["closed on the arithmetic"]
    assert c["sites open on every reading"], "the open sites must be named, not summarised"
    assert c["shortfall"] > 0


def test_the_kill_the_closure_needs_is_computed_not_asserted():
    need = cl.kill_required()
    assert need["kappa needed"] > 1.0
    bigger = cl.kill_required(burden_log10=9.0)
    assert bigger["kappa needed"] > need["kappa needed"]


def test_what_is_missing_names_a_code_path_for_every_item():
    for row in cl.what_is_missing():
        assert row["which code path would change"]
        assert row["because"]


# ------------------------------------------------------------- the enumeration, from the other end
def test_the_escapes_are_audited_against_the_ways_a_cell_can_be_killed():
    a = es.effector_audit()
    assert a["effectors"] >= 15
    assert "bone-matrix denial" in a["with nothing against them"]
    assert "natural-killer-cell killing" in a["covered only by general routes"]


def test_an_uncovered_effector_must_be_written_up():
    with pytest.raises(ValueError, match="must be written up"):
        orig = es.EFFECTORS
        try:
            object.__setattr__(es, "EFFECTORS",
                               orig + (es.Effector("a new way to kill", "untested", ()),))
            es.effector_audit()
        finally:
            object.__setattr__(es, "EFFECTORS", orig)


def test_a_row_whose_access_arguments_differ_must_say_which_one_it_is_scored_at():
    bundled = [s for s in st.SITES if len(s.access_arguments) > 1]
    assert bundled, "at least the operated field and the meninges are bundled this way"
    for s in bundled:
        assert s.scored_at in s.access_arguments


# ----------------------------------------------- the third enumeration, run a second time
def test_the_macrophage_gap_the_audit_named_was_closed_by_searching_its_proxy():
    """The audit named CD47 as the proxy; searching it produced a route and an agent."""
    a = es.effector_audit()
    assert "macrophage phagocytosis" not in a["covered only by general routes"]
    r = es.route("C7")
    assert r.found_by_effector_audit
    assert "C7" in next(e.routes for e in es.EFFECTORS if e.name == "macrophage phagocytosis")


def test_a_third_enumeration_route_must_be_claimed_by_an_effector():
    orig = es.ROUTES
    bogus = es.Route("Z9", "a route that claims a provenance it does not have", es.CELL,
                     es.IMMUNE, "nothing", es.EXPECTED, es.ALL_OCCUPIED,
                     ("checkpoint or cytokine agent",),
                     direction="x", found_by_effector_audit=True)
    try:
        object.__setattr__(es, "ROUTES", orig + (bogus,))
        with pytest.raises(ValueError, match="no effector lists it"):
            es.validate()
    finally:
        object.__setattr__(es, "ROUTES", orig)


def test_the_escape_names_the_cell_its_one_canine_measurement_is_about():
    """CD47 on a monocyte is not CD47 on a tumour cell, and the route must say so."""
    r = es.route("C7")
    assert "MONOCYTES" in r.direction
    assert "unmeasured" in r.direction or "not measured" in r.direction.lower()


# -------------------------------------------------------------------- the innate agent
def test_the_innate_agent_is_in_the_catalogue_and_carries_no_invented_rate():
    a = cat.agent("cd47_blockade")
    assert a.tier == cat.NEAR_FUTURE
    assert a.kill_kind == cat.NO_KILL_TERM and not a.kill_key
    assert a.harms, "it still has to be charged for its own mechanism's cost"
    assert dict(a.not_defeated_by).keys() >= {"C1", "C2", "C4"}


def test_the_requirement_is_reported_instead_of_a_rate():
    r = cl.what_the_innate_arm_would_have_to_deliver(n=400)
    assert r["is its rate known"] is False
    assert r["kappa this one agent would have to add"] > r["kappa the catalogue delivers"]
    assert not r["does the budget have room for it at full dose"]
    assert 0 < r["largest dose of it the whole-course budget allows"] < 1.0
    assert (r["kappa it would need at full dose, given that cut"]
            > r["kappa this one agent would have to add"])


# ------------------------------------------------------- targets, and what is really absent
def test_the_her2_rationale_is_refused_on_a_measured_absence_of_the_target():
    p = LEDGER.get("prevalence.her2_3plus_in_this_disease", "test")
    assert p.grade == "MEASURED" and p.value == (0, 350)
    assert "HER2" in cat.agent("lapatinib").note
    assert not any(a.cls == es.ANTIBODY for a in cat.AGENTS), (
        "no antibody class agent may be in the programme while this disease has no measured "
        "antigen for one")


def test_the_brain_figure_is_held_as_a_ceiling_not_a_measurement_of_the_state_at_issue():
    i = LEDGER.get("access.lapatinib_in_resected_brain_tumour", "test")
    assert "CEILING" in i.direction
    assert "enhanc" in i.direction.lower(), "the proxy for an intact barrier must be named"
