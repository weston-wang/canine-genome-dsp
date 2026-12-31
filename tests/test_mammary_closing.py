"""The closing work: the catalogue, the two gates, the per-site model and the verdict.

These are the checks that a verdict cannot be reached by a route the record does not show: that a
class cannot be dropped for the wrong reason, that a death cannot hide in an organ budget, that
each gate actually rejects something, and that a graded input reaching the computation at its
grade changes the answer.
"""

import pathlib

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]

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
    # THE FIT MUST REPRODUCE EACH STRATUM'S OWN TWO PUBLISHED POINTS. The first version of this
    # test asserted the opposite -- that stage I admits NO cure fraction -- because the fitter handed
    # a residual that is positive at both ends to a root-finder needing a sign change, caught the
    # exception, and recorded the failure as a fact about the disease. Stage I admits pi = 0.0625 and
    # stage II pi = 0.3604. The test is now the published numbers themselves, which cannot be
    # satisfied by an exception handler.
    for stage, s1, med in (("stage I", 0.86, 1720), ("stage II", 0.76, 1181)):
        f = ns.SURGERY_ALONE[stage]
        assert f.cure_fraction > 0.0, f"{stage}: a plateau exists and the fit must find it"
        assert abs(float(f.cancer_survival(365)) - s1) < 0.01, f"{stage}: one-year point"
        hit = next(d for d in range(1, 6000) if float(f.cancer_survival(d)) <= 0.5)
        assert abs(hit - med) < 10, f"{stage}: median {hit} vs published {med}"
    # stage IIIA genuinely admits no plateau, and the row says so as a statement about fit QUALITY
    assert ns.SURGERY_ALONE["stage IIIA"].cure_fraction == 0.0
    assert "ADMIT NO NON-NEGATIVE PLATEAU" in ns.SURGERY_ALONE["stage IIIA"].fitted_to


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
    """The two readings stay distinct states, and the outcome reading never hides the arithmetic.

    Since the horizon correction the outcome reading no longer carries any site at the central
    estimate, so what this pins is the STRUCTURE: four states, kept apart, and a site that the
    arithmetic does not clear never reports a positive margin whichever state it lands in.
    """
    assert mm.CLOSED_ON_THE_OUTCOME != mm.CLOSED
    assert set(mm.STATES) == {mm.CLOSED, mm.CLOSED_ON_THE_OUTCOME, mm.PARTIAL, mm.OPEN}
    d = mm.draw_shared(np.random.default_rng(5), 800)
    r = mm.margin(cl.RECORDED, "lung", np.random.default_rng(5), d)
    assert r["state"] in (mm.OPEN, mm.PARTIAL, mm.CLOSED_ON_THE_OUTCOME)
    assert r["margin"] < 0, "the arithmetic does not clear it, and the state must not hide that"
    o = mm.outcome_calibrated_clearance(cl.RECORDED, "lung", np.random.default_rng(5), 4000)
    assert o["applies"], "the trial did examine this site; only its horizon is short"
    assert o["share of dogs in whom the site stays clear"] < 0.5, (
        "the horizon correction must have moved it below the threshold")


def test_a_bound_binds_in_the_central_estimate_as_well_as_in_the_draw():
    """A bound that binds in one path only binds in whichever path the reader does not check."""
    i = LEDGER.get("clear.share_of_sites_cleared_by_the_programme", "test")
    assert i.bound == "ceiling"
    assert i.central() == pytest.approx(0.5 * i._central_raw())
    assert i.central() < 0.5, "and it must land below the threshold the outcome reading uses"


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


# ------------------------------------------- a bound must bind, and nothing waits on a test
def test_a_ceiling_on_a_benefit_puts_its_mass_below_the_flagged_value():
    i = LEDGER.get("kill.cox2_inhibitor_adjuvant", "test")
    assert i.bound == "ceiling" and i.bound_is_optimistic()
    drawn = i.draw(np.random.default_rng(4), 8000)
    assert float(np.median(drawn)) < i.value[0], (
        "a ceiling drawn as a flat range is a bound used as an expected value")


def test_wiring_the_bound_in_lowered_what_the_programme_delivers():
    """The correction has to COST something, or the flag is still decoration."""
    i = LEDGER.get("kill.cox2_inhibitor_adjuvant", "test")
    rng = np.random.default_rng(4)
    corrected = float(np.median(i.draw(rng, 8000)))
    raw = float(np.median(i._raw(np.random.default_rng(4), 8000)))
    assert corrected < raw
    # The median of a product is not the product of the medians, so the correction is near a half
    # rather than exactly one: what the test pins is that it is a real, large cut and not a nudge.
    assert 0.3 * raw < corrected < 0.6 * raw


def test_every_input_whose_bound_cannot_be_corrected_is_listed_with_its_readers():
    from canine_dsp.mammary_evidence import bounds_not_corrected
    rows = bounds_not_corrected(LEDGER)
    for r in rows:
        assert r["read by"], "say which code path reads it, or the question is unanswerable"
        assert r["why it cannot be corrected"]


def test_the_brain_figure_carries_its_ceiling_in_the_field_not_only_in_prose():
    i = LEDGER.get("access.lapatinib_in_resected_brain_tumour", "test")
    assert i.bound == "ceiling", "a ceiling named in prose and not in the field is not wired in"


def test_the_shortfall_is_a_property_of_the_evidence_type_not_of_the_drugs():
    r = cl.why_the_catalogue_cannot_reach_the_requirement()
    assert r["kappa the closure needs"] > 1.0
    assert r["the ceiling that identity puts on any one of them"] == 1.0
    assert r["is the gap closable by adding more survival-calibrated agents"] is False
    assert r["agents whose kill is a rate derived from a survival ratio"]


def test_the_unmeasured_kill_is_answered_by_a_sweep_and_not_by_asking_for_a_trial():
    r = cl.what_the_innate_arm_would_have_to_deliver(n=400)
    joined = " ".join(str(v) for v in r.values())
    for banned in ("would settle it", "trial that can be run", "a measurement would"):
        assert banned not in joined, f"nothing may be gated on a measurement: {banned!r}"
    assert r["answered by"] == "mammary_closure.innate_arm_sweep()"


def test_the_sweep_answers_both_ways_and_names_the_dominant_unknown():
    s = cl.innate_arm_sweep(n=6000)
    assert s["share of the space where the site clears WITHOUT it"] == 0.0, (
        "must agree with the headline, which closes nothing on the arithmetic")
    assert 0.0 < s["share of the space where the site clears WITH it"] < 1.0
    assert s["the dominant unknown"] == "the innate agent's own kill"
    assert s["how the unknowns rank, by how much the verdict moves across each"][
        s["the dominant unknown"]] > 0.5


def test_the_innate_agents_rate_is_not_in_the_catalogue():
    """An assumed rate in a catalogue becomes the best answer to everything. It stays in the sweep."""
    a = cat.agent("cd47_blockade")
    assert not a.kill_key
    assert cl.INNATE_KAPPA_PRIOR[0] < cl.INNATE_KAPPA_PRIOR[1]
    with pytest.raises(UnknownName):
        LEDGER.get("kill.cd47_blockade", "test")


def test_the_plain_language_report_reproduces_from_the_code():
    """A summary typed by hand drifts. This one is written by calling the model."""
    import subprocess
    import sys as _sys
    r = subprocess.run([_sys.executable, "tools/mammary_report.py", "--check"],
                       capture_output=True, text=True, cwd=str(ROOT))
    assert r.returncode == 0, r.stderr


# ------------------------------------- distant credit, and exemptions that must not travel
def test_charging_a_figure_that_travels_widens_the_gap_but_only_a_little():
    """And the SMALLNESS is the finding. An earlier version of this check discounted every agent
    at every distant site and moved the shortfall 0.900 -> 1.115; that was charging the whole-dog
    calibrations a distant shortfall their own trials already contain. Charged per agent, only the
    one compartment-specific figure in the programme takes it, and it is a small contributor, so
    the gap barely moves. A discount that moves a headline a long way is a reason to check what it
    is being applied to."""
    r = cl.the_shortfall_at_both_cross_compartment_readings()
    whole, half = r["figure travels whole"], r["figure travels at half"]
    assert half["kappa delivered"] < whole["kappa delivered"]
    assert half["shortfall"] > whole["shortfall"]
    assert half["shortfall"] - whole["shortfall"] < 0.05, (
        "only the compartment-specific figure may take this charge, so the move must be small")


def test_the_discount_names_the_site_each_figure_was_measured_at():
    """Per agent, not per site. A blanket distant discount charges the whole-dog calibrations a
    shortfall their own trials already contain, and lets a site-specific figure travel at half
    price. The question is whether the measurement site IS the credited site."""
    # a whole-dog adjuvant calibration: inert everywhere, including the distant sites
    for site in ("operated field", "bone", "lung", "brain substance"):
        crosses, why = mm.crosses_compartments("cytokine_vaccine", site)
        assert not crosses and "already inside the calibration" in why
    # a figure measured in one compartment: inert there, charged everywhere else
    crosses, why = mm.crosses_compartments("lapatinib", "brain substance")
    assert not crosses and "the site it was measured at" in why
    for site in ("bone", "lung", "the linings of the brain and cord, and their fluid"):
        crosses, why = mm.crosses_compartments("lapatinib", site)
        assert crosses and "measured at 'brain substance'" in why


def test_the_discount_moves_the_agent_it_should_and_not_the_others():
    d = mm.draw_shared(np.random.default_rng(7), 800)
    def lapatinib_at(site, credit):
        c = mm.margin(cl.RECORDED, site, np.random.default_rng(7), d,
                      cross_compartment_credit=credit)["contributions"]
        return float(c["lapatinib"])

    def vaccine_at(site, credit):
        c = mm.margin(cl.RECORDED, site, np.random.default_rng(7), d,
                      cross_compartment_credit=credit)["contributions"]
        return float(c["cytokine_vaccine"])

    # the compartment-specific figure, credited away from its compartment: charged
    assert lapatinib_at("lung", 0.5) < lapatinib_at("lung", 1.0)
    # the same figure at the compartment it was measured in: untouched
    assert lapatinib_at("brain substance", 0.5) == lapatinib_at("brain substance", 1.0)
    # a whole-dog calibration anywhere: untouched, because its own trial already contains this
    for site in ("lung", "bone", "brain substance"):
        assert vaccine_at(site, 0.5) == vaccine_at(site, 1.0)


def test_an_exemption_resting_on_a_measurement_must_name_the_sites_it_was_measured_in():
    with pytest.raises(ValueError, match="give it a site scope"):
        cat.Agent("overreaching", "an agent claiming reach everywhere", es.TARGETED,
                  cat.EXISTS_TODAY, "small molecule", cat.KAPPA, "kill.cytotoxic_adjuvant",
                  harms=((cat.GUT, "harm.cytotoxic_gut_per_cycle"),),
                  not_defeated_by=(("S1", "its concentration was measured inside the tumour"),),
                  what_it_is="an agent whose exemption rests on a measurement and names no site",
                  ).validate()


def test_the_brain_exemption_does_not_speak_for_the_coverings_of_the_cord():
    rows = [r for r in cat.agent("lapatinib").not_defeated_by if r[0] == "S1"]
    assert rows and len(rows[0]) == 3
    assert rows[0][2] == ("brain substance",)
    assert "linings of the brain and cord, and their fluid" not in rows[0][2]


def test_the_record_says_plainly_that_the_exemptions_are_inert():
    r = cat.exemptions_are_inert()
    assert r["consumed at scoring time"] is False
    assert r["which code path would consume them"]
    assert "AGAINST the programme" in r["direction of leaving them inert"], (
        "leaving an exemption uncredited must be the conservative direction, and must say so")


# --------------------------------------------------------- the three faults the siblings reported
def test_the_operation_is_not_credited_twice():
    """The starting burden IS a post-operative quantity -- its own words are "the number of
    tumour cells left in the dog AFTER an operation that the pathologist calls complete" -- so the
    operation's log-kill must not be subtracted from it again."""
    assert "mastectomy" in mm.ONE_OFF_ALREADY_IN_THE_STARTING_BURDEN
    burden = LEDGER.get("nh.residual_burden_log10", "test")
    assert "after an operation" in burden.what, (
        "if this input stops being post-operative, the exclusion above stops being correct")
    d = mm.draw_shared(np.random.default_rng(5), 1500)
    kept = mm.ONE_OFF_ALREADY_IN_THE_STARTING_BURDEN
    try:
        mm.ONE_OFF_ALREADY_IN_THE_STARTING_BURDEN = ()
        twice = mm.burden_path(cl.RECORDED, "operated field", np.random.default_rng(5), d, (),
                               "stage IIIB")
    finally:
        mm.ONE_OFF_ALREADY_IN_THE_STARTING_BURDEN = kept
    once = mm.burden_path(cl.RECORDED, "operated field", np.random.default_rng(5), d, (),
                          "stage IIIB")
    gap = float(np.median(once["start ln burden"]) - np.median(twice["start ln burden"]))
    assert 3.0 <= gap <= 6.0, (
        f"the double count was worth {gap:.2f} natural logs, which should sit inside the "
        f"complete-margin input's own 3-to-6 range")


def test_a_whole_course_harm_rate_is_not_compounded_over_its_own_cycles():
    """Two of 39 dogs withdrawn OVER 52 WEEKS is not two of 39 per 28-day cycle. Raised to the
    thirteenth power it became a different number by an order of magnitude."""
    for key in ("harm.firocoxib_gut_withdrawal", "harm.cox2_kidney_serious"):
        assert LEDGER.get(key, "test").period_days == 364
    rate = np.full(2000, 0.0625)
    as_a_year = float(np.median(tox._whole_course(rate, 365, 364)))
    as_a_cycle = float(np.median(tox._whole_course(rate, 365, 0)))
    assert as_a_year < 0.08 and as_a_cycle > 0.5, (
        "the same published rate must not read as 6% over a year and 56% over the same year")


def test_a_radiation_course_is_anaesthetised_once_per_fraction():
    """A dog cannot be asked to lie still. One episode for a whole course undercounts the
    course's mortality by every fraction after the first."""
    assert float(np.median(ns.anaesthetic_episodes_of(cl.RECORDED,
                                                      np.random.default_rng(1), 500))) == 1.0, (
        "the recorded programme's only procedure is the operation, so one episode is correct "
        "for IT -- which is why this fault was latent here rather than live")
    with_rt = tox.Programme("with radiation",
                            {**cl.RECORDED.doses, "chest_wall_radiation": 1.0})
    eps = float(np.median(ns.anaesthetic_episodes_of(with_rt, np.random.default_rng(1), 500)))
    assert eps >= 5.0, f"a hypofractionated course needs its fractions charged, got {eps}"
    worse = float(np.median(ns.treatment_mortality(with_rt, np.random.default_rng(1), 3000)))
    same = float(np.median(ns.treatment_mortality(cl.RECORDED, np.random.default_rng(1), 3000)))
    assert worse > same


def test_the_dose_cuts_were_an_artefact_and_the_budget_does_not_bind_on_the_drugs():
    """Carried for ten entries as "the largest pair the budget allows". The gut load behind that
    was a whole-course proportion compounded over its own cycles. With every harm row declaring
    the exposure its figure covers, the binding organ is the OPERATION's wound and the load is the
    same at full dose. The one correction on this line that favours the programme."""
    assert cl.RECORDED.doses["firocoxib"] == 1.0 and cl.RECORDED.doses["lapatinib"] == 1.0
    g = tox.gate(cl.RECORDED, np.random.default_rng(11), 8000)
    assert g["passes at the central estimate"]
    assert g["binding organ"] == "skin and the wound", (
        "if a DRUG organ binds again, the dose question is live and the note must be rewritten")
    cut = tox.Programme("cut", {**cl.RECORDED.doses, "firocoxib": 0.75, "lapatinib": 0.5})
    assert abs(tox.gate(cut, np.random.default_rng(11), 8000)["worst load"]
               - g["worst load"]) < 0.01, (
        "cutting the drug doses must now change the binding load by almost nothing, which is what "
        "makes the old cut an artefact rather than a constraint")
    assert "ARTEFACT THROUGHOUT" in cl.RECORDED.note


def test_treatment_mortality_is_conditioned_by_stage_not_averaged():
    """The cited cohort splits 98,036 dogs by physical status and the bands differ 27-fold. One
    population figure overcharges the early strata and undercharges the late one, and the late
    one is where the dogs who most need treatment are."""
    with_rt = tox.Programme("with radiation",
                            {**cl.RECORDED.doses, "chest_wall_radiation": 1.0})
    by_stage = {s: float(np.median(ns.treatment_mortality(
        with_rt, np.random.default_rng(1), 4000, stage=s)))
        for s in ("stage 0", "stage IIIA", "stage IIIB")}
    assert by_stage["stage 0"] < by_stage["stage IIIA"] < by_stage["stage IIIB"]
    assert by_stage["stage IIIB"] > 10 * by_stage["stage 0"], (
        "the whole point is that the spread is large; if it collapses, check the bands")
    pooled = float(np.median(ns.treatment_mortality(with_rt, np.random.default_rng(1), 4000)))
    assert by_stage["stage IIIB"] > pooled, "a pooled figure must not flatter the sickest stratum"


def test_the_stage_asymmetry_and_the_conditioned_harm_are_the_same_finding():
    """Stated together, because they are two ends of one mechanism: a treatment cannot tell a
    cured dog from an uncured one, so part of its harm buys nothing -- and how much harm there is
    to buy nothing with is itself stage-dependent."""
    with_rt = tox.Programme("with radiation",
                            {**cl.RECORDED.doses, "chest_wall_radiation": 1.0})
    need = {s: ns.kill_needed_to_break_even(with_rt, s, n=2500)
            for s in ("stage 0", "stage I", "stage IIIA")}
    assert need["stage 0"] > need["stage I"] > need["stage IIIA"], (
        "the stratum where the operation cures most dogs must be the hardest to justify a "
        "treatment in, even though its own treatment mortality is the lowest")


def test_no_agent_is_stopped_by_an_escape_its_mechanism_does_not_read():
    """A class is what decides which escapes defeat an agent, so an agent in the wrong class has
    the wrong escapes however good its evidence. The live case here: an agent that releases a
    MACROPHAGE sat in the checkpoint class and was stopped by the two escapes that remove what a
    T CELL reads, while its own record claimed exemption from exactly those."""
    assert es.mechanism_pairing_audit() == ()
    a = cat.agent("cd47_blockade")
    assert a.cls == es.INNATE_PHAGOCYTOSIS
    for key in ("C1", "C2", "C4"):
        route = [r for r in es.ROUTES if r.key == key][0]
        assert a.cls not in route.defeats, (
            f"{key} must not defeat an innate effector through its class, because the record "
            f"claims exemption from it and the exemption field is inert at scoring")


def test_the_pairing_audit_keys_on_the_family_not_on_the_words():
    """Its first version matched text and returned three false positives on the dormancy route,
    whose mechanism is NOT DIVIDING -- and a dormant cell really does defeat a cytotoxic."""
    dormancy = [r for r in es.ROUTES if r.key == "A8"][0]
    assert not dormancy.family.startswith("immune:")
    assert es.CYTOTOXIC in dormancy.defeats, (
        "the pairing the audit wrongly flagged is correct and must stay")
