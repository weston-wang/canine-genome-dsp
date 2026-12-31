"""The soft tissue line's closure machinery: the gates bite, the marks cover, the flags are read.

Every test here exists because something in this project went wrong once without a test like it:
a gate that was written and never consulted, a headline typed instead of computed, a caveat
recorded and wired to nothing, two verdicts sharing one mark, a stale count in a sentence.
"""
from __future__ import annotations

import ast
import contextlib
import inspect
import dataclasses
import pathlib
import re
import textwrap

import numpy as np
import pytest

from canine_dsp.soft_tissue import agents as ag
from canine_dsp.soft_tissue import guards as gd
from canine_dsp.soft_tissue import closure as cl
from canine_dsp.soft_tissue import evidence as ev
from canine_dsp.soft_tissue import report as rp
from canine_dsp.soft_tissue import routes as rt
from canine_dsp.soft_tissue import sites as st
from canine_dsp.soft_tissue import survival as sv
from canine_dsp.soft_tissue import sweep as sw
from canine_dsp.soft_tissue import toxicity as tx

HARD = cl.State("III", cl.INTACT, cl.NO_ROOM)
EASY = cl.State("I", cl.INTACT, cl.ROOM_FOR_A_MARGIN)
REPO = pathlib.Path(__file__).resolve().parents[1]
SRC = REPO / "src" / "canine_dsp" / "soft_tissue"


# --------------------------------------------------------------------------------------------
# The catalogue and the record validate at all.
# --------------------------------------------------------------------------------------------
def test_the_catalogue_validates():
    v = ag.validate()
    assert v["elements"] == len(ag.AGENT_ORDER)
    assert v["classes_excluded_with_a_reason"] >= 4


def test_every_figure_has_a_source_and_a_grade():
    for name, f in ev.FIGURES.items():
        assert f.source in ev.SOURCES, f"{name} cites a source that is not registered"
        assert f.grade in ev.GRADES, f"{name} carries no grade"


# --------------------------------------------------------------------------------------------
# The gates bite. Each of these fails if the gate stops being consulted.
# --------------------------------------------------------------------------------------------
def test_the_toxicity_gate_rejects_a_programme_that_should_fail():
    """Everything at once must be REJECTED, and on a named organ."""
    everything = cl.Programme("everything", "every element in the catalogue at once",
                              tuple(k for k in ag.AGENT_ORDER
                                    if k not in ("marginal_excision", "scar_reexcision",
                                                 "limb_removal", "hypofractionated_radiation",
                                                 "root_resection_with_laminectomy")))
    g = rp.gates(everything, HARD)
    assert g["passes"] is False, "the budget no longer rejects everything at once"
    assert g["worst_load"] > tx.BUDGET
    assert g["worst_organ"]


def test_the_toxicity_gate_is_actually_called_by_the_scorer():
    """A gate in one module and the scorer in another, with no call between them, is the defect
    this project has already found once. Freeze the budget to zero and every programme must fail."""
    real = tx.BUDGET
    try:
        tx.BUDGET = 0.0
        s = sw.score(rp.RECOMMENDED.elements, HARD, np.random.default_rng(2), 400)
        assert s.passes_toxicity is False
        assert "REJECTED" in s.verdict()
    finally:
        tx.BUDGET = real
    assert sw.score(rp.RECOMMENDED.elements, HARD,
                    np.random.default_rng(2), 400).passes_toxicity is True


def test_treatment_mortality_is_in_the_same_calculation_as_the_tumour():
    """Hand the gate a programme that should fail and watch it fail, on both halves.

    The deliberately bad programme takes the limb, opens the canal, irradiates, drives a drug into
    the bed and gives every systemic agent: it buys little that the recommended one does not and
    pays for it in anaesthetic episodes and organ load.
    """
    bad = cl.Programme("deliberately bad", "every element with a procedure in it",
                       ("limb_removal", "root_resection_with_laminectomy", "definitive_radiation",
                        "heat_with_radiation", "electrochemotherapy", "platinum_beads",
                        "light_heat_and_local_drug", "metronomic_oral_chemotherapy",
                        "anthracycline", "macrophage_activator", "checkpoint_antibody",
                        "tumour_vessel_vaccine", "killer_cell_transfer"))
    rng = np.random.default_rng(6)
    course = rp.course_of(bad, HARD)
    bites = sv.gate_bites_on(rp.outcome_of(bad, HARD), rp.outcome_of(cl.standard_care_for(HARD),
                                                                     HARD), course, rng)
    assert bites["the_gate_bites"] is True, bites
    # and the recommended programme is not rejected by the same call
    good = sv.gate_bites_on(rp.outcome_of(rp.RECOMMENDED, HARD),
                            rp.outcome_of(cl.standard_care_for(HARD), HARD),
                            rp.course_of(rp.RECOMMENDED, HARD), np.random.default_rng(6))
    assert good["the_gate_bites"] is False, good


def test_the_recommended_programme_passes_both_gates():
    g = rp.gates(rp.RECOMMENDED, HARD)
    assert g["passes"] is True
    net = rp.net_against_standard_care(rp.RECOMMENDED, HARD)
    assert not net["behind_at"], f"behind standard care at {net['behind_at']}"


# --------------------------------------------------------------------------------------------
# The marks cover every row exactly once, and no two verdicts share a mark.
# --------------------------------------------------------------------------------------------
def test_row_marks_cover_every_site_exactly_once():
    rows = cl.row_marks(rp.RECOMMENDED, HARD, np.random.default_rng(7), 300)
    assert set(rows) == set(st.SITE_ORDER)
    assert sum(1 for _ in rows) == len(st.SITE_ORDER)
    for site, r in rows.items():
        assert r["mark"] in cl.MARKS, f"{site.name} carries an unknown mark"


def test_the_four_structural_marks_mean_four_different_things():
    """"the compartment is absent in this patient", "nothing was ever shown in it" and "this
    presentation is a different disease" are three claims, not three ways of saying one."""
    rows = cl.row_marks(rp.RECOMMENDED, HARD, np.random.default_rng(7), 200)
    by_status = {}
    for site, r in rows.items():
        by_status.setdefault(st.SITE_OCCUPANCY[site].status, set()).add(r["mark"])
    assert by_status.get(st.OUT_OF_SCOPE) == {cl.OUT_OF_SCOPE_MARK}
    assert by_status.get(st.NOT_SHOWN) == {cl.NOT_OCCUPIED}
    assert cl.OUT_OF_SCOPE_MARK != cl.NOT_APPLICABLE != cl.NOT_OCCUPIED


def test_the_conjunction_counts_add_up_to_every_cell():
    c = cl.conjunction(rp.RECOMMENDED, HARD, np.random.default_rng(3), 200)
    assert sum(c["cells"].values()) == len(rt.ROUTE_ORDER) * len(st.SITE_ORDER)
    assert sum(c["rows"].values()) == len(st.SITE_ORDER)


# --------------------------------------------------------------------------------------------
# An unrecognised name raises rather than passing silently.
# --------------------------------------------------------------------------------------------
def test_an_unknown_name_raises_everywhere_it_can_be_given():
    with pytest.raises(ev.UnknownFigure):
        ev.figure("no_such_figure_at_all")
    with pytest.raises(ev.UnknownFigure):
        ev.figure("no_such_figure")
    with pytest.raises(ag.UnknownAgent):
        ag.agent("no_such_element")
    with pytest.raises(cl.UnknownState):
        cl.State("IV", cl.INTACT, cl.NO_ROOM)
    with pytest.raises(cl.UnknownState):
        cl.State("III", "halfway out", cl.NO_ROOM)
    with pytest.raises(rt.UnknownRoute):
        rt.route("not a route")


def test_a_tissue_type_figure_cannot_stand_for_the_group():
    """consume() raises rather than letting a one-histotype figure carry a group-wide claim.

    This matters more here than on the other lines: the group spans five tissue types, and their
    immune environments are now MEASURED to differ across 85 tumours, so a figure from one of them
    standing for all of them is not a formality.
    """
    one_type = next(f for f in ev.FIGURES.values()
                    if ev.SOURCES[f.source].entity in ev.IN_GROUP_TYPES)
    with pytest.raises(Exception):
        ev.consume(one_type, ev.GROUP)
    same = ev.consume(one_type, ev.SOURCES[one_type.source].entity)
    assert same.name == one_type.name


# --------------------------------------------------------------------------------------------
# A flag that is recorded must change a number. The durable check is to flip it and recompute.
# --------------------------------------------------------------------------------------------
def test_flipping_the_grade_condition_changes_the_answer():
    rng = np.random.default_rng(4)
    th = np.full(600, 0.5)
    conditioned = cl.distant_failure(cl.PROGRAMMES["conditioned"], HARD, rng, 600, th)
    rng = np.random.default_rng(4)
    uniform = cl.distant_failure(cl.PROGRAMMES["uniform"], HARD, rng, 600, th)
    assert abs(float(np.median(conditioned)) - float(np.median(uniform))) > 0.05


def test_a_counter_changes_which_elements_a_route_deletes():
    """`counters` exempts an element from the route its own mechanism reverses. Remove the
    exemption and the deletion must come back, or the field is decoration."""
    site = st.Site.TRUNK_UPPER_LIMB_SUPERFICIAL
    prog = cl.PROGRAMMES["uniform"]
    kept = cl.defeated_elements(rt.Route.T_CELL_SUPPRESSION, prog, HARD, site)
    assert "checkpoint_antibody" not in kept
    real = ag.AGENTS["checkpoint_antibody"]
    ag.AGENTS["checkpoint_antibody"] = type(real)(**{**real.__dict__, "counters": ()})
    try:
        again = cl.defeated_elements(rt.Route.T_CELL_SUPPRESSION, prog, HARD, site)
        assert "checkpoint_antibody" in again
    finally:
        ag.AGENTS["checkpoint_antibody"] = real


def test_no_figure_from_people_is_graded_as_measured_in_dogs():
    """The grade string says "measured in this entity in dogs". A figure from a human trial that
    carries it is claiming two contradictory things at once, which three figures did."""
    assert ev.audit_grades()["every_cross_species_figure_is_a_transfer_with_a_direction"] is True
    f = ev.figure("checkpoint_disease_free_hazard_ratio_human")
    assert f.grade == ev.TRANSFER
    assert f.direction, "a transfer with no stated direction"


# --------------------------------------------------------------------------------------------
# The enumeration is audited against the effector list and the site labels, not against itself.
# --------------------------------------------------------------------------------------------
def test_every_killing_mechanism_has_a_route_against_it():
    a = ag.effector_audit()
    assert a["mechanisms_with_no_route_against_them"] == []
    assert a["elements_not_assigned_to_a_mechanism"] == []


def test_the_three_immune_arms_are_not_one_route():
    """One tag once stood for the T cell, the macrophage and the killer cell at once, and deleted
    an element that the route in fact helps."""
    arms = {rt.T_CELL_DEPENDENT, rt.INNATE_KILLER_DEPENDENT, rt.MACROPHAGE_DEPENDENT}
    assert arms <= set(rt.DEPENDENCIES)
    defeats = {d for rec in rt.ROUTES.values() for d in rec.defeats}
    assert arms <= defeats, "an immune arm has no route against it"
    killer = ag.AGENTS["killer_cell_transfer"]
    assert "ANTIGEN_PRESENTATION_LOSS" in {r for r, _ in killer.counters}, \
        "losing class I is what the killer-cell arm kills for; that must not delete it"


def test_every_site_is_declared_single_or_bundled():
    a = st.bundling_audit()
    assert a["rows"] == len(st.SITE_ORDER)
    for name in a["bundled"]:
        assert name in a["why_each_is_still_one_row"]


# --------------------------------------------------------------------------------------------
# Nothing is gated on a test being run, and no other line is imported.
# --------------------------------------------------------------------------------------------
def test_no_other_line_is_imported():
    bad = []
    for path in sorted(SRC.glob("*.py")):
        tree = ast.parse(path.read_text())
        for node in ast.walk(tree):
            names = []
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom):
                names = [node.module or ""]
            for nm in names:
                others = ["hsa_", "mapk_", "mammary", "oral_", "blood_", "bone_", "mast_",
                          "bladder", "lymph" + "oma", "histio" + "cytic"]
                if any(p in nm for p in others):
                    bad.append(f"{path.name}: {nm}")
    assert not bad, f"this line imports another line's module: {bad}"


def test_the_organ_label_is_used_in_everything_a_reader_sees():
    """The line is named for the organ, never for the disease, in anything public. Prose that a
    reader sees is checked; a source's own subject may be named inside an evidence note, because
    saying WHICH other tumour a transfer comes from is the whole point of grading it."""
    # built by joining halves so this file does not itself carry the words it forbids
    tail = "sar" + "coma"
    banned = ["haemangio" + tail, "hemangio" + tail, "histiocytic " + tail, "osteo" + tail]
    for path in sorted(SRC.glob("*.py")):
        if path.name == "evidence.py":
            continue        # the register of sources, where another tumour may be named as such
        text = path.read_text().lower()
        for word in banned:
            assert word not in text, f"{path.name} names another line's disease: {word!r}"


def test_nothing_is_gated_on_a_test_being_run():
    for path in sorted(SRC.glob("*.py")):
        text = path.read_text().lower()
        for phrase in ("once measured", "decidable once", "if the assay", "pending a scan",
                       "when the assay"):
            assert phrase not in text, f"{path.name} defers to a measurement: {phrase!r}"


# --------------------------------------------------------------------------------------------
# Counts in sentences are computed, not typed.
# --------------------------------------------------------------------------------------------
def test_the_interaction_coefficient_count_follows_the_catalogue():
    k = len(ag.AGENT_ORDER)
    assert str(k * (k - 1) // 2) in cl.THETA_WHY
    assert str(k) in cl.THETA_WHY


def test_the_threshold_is_tied_to_the_measured_closed_case():
    f = ev.figure("residual_planned_wide_or_complete")
    rng = np.random.default_rng(0)
    draws = f.draw(rng, 40000)
    assert abs(float(np.quantile(draws, 0.95)) - cl.THRESHOLD) < 0.004


def test_both_compartments_are_reported_for_every_state():
    comp = rp.compartments_by_state(rp.RECOMMENDED, n=200)
    assert len(comp) == len(cl.ALL_STATES)
    for row in comp.values():
        assert row["local_mark"] in cl.MARKS and row["distant_mark"] in cl.MARKS


# --------------------------------------------------------------------------------------------
# Calibration versus evidence of closure, and inputs that only ever help.
# --------------------------------------------------------------------------------------------
def test_no_depth_of_kill_comes_from_a_response_rate():
    """A sibling line's model took a kill depth from a published response rate and predicted that
    90% of high-grade dogs cleared, where 46% of the real twelve were merely alive at a year. A
    response is not a cleared site."""
    a = cl.calibration_audit()
    assert a["no_effect_is_taken_from_a_response_rate"] is True
    assert set(a["outcome_calibrated"]) == {"killer_cell_transfer", "tumour_vessel_vaccine"}


def test_a_response_rate_feeding_an_effect_would_raise():
    """The guard bites where it now READS: the element's declared readout kind.

    This test used to plant the fault in a figure's NOTE, because the guard decided by matching
    words against the note. That is the wrong half to read: a response rate named without one of
    those words passed, and a recurrence figure whose note discussed response was flagged though
    the pairing was correct. The prose path survives as a REPORT, asserted below, and deciding on
    it is what this line stopped doing.
    """
    with _patched(cl.READOUT, "platinum_beads", cl.PROPORTION_RESPONDED):
        with pytest.raises(ValueError, match="response rate"):
            cl.calibration_audit()
    assert cl.calibration_audit()["no_effect_is_taken_from_a_response_rate"] is True

    real = ev.FIGURES["residual_after_platinum_beads"]
    ev.FIGURES["residual_after_platinum_beads"] = ev.replace(
        real, note="7 of 10 showed a complete response")
    try:
        reported = cl.calibration_audit()["where_the_wording_disagrees_with_the_declaration"]
        assert any("platinum_beads" in r for r in reported), (
            "prose that disagrees with the declaration is worth re-reading, so it is reported")
    finally:
        ev.FIGURES["residual_after_platinum_beads"] = real


def test_the_calibrated_agents_carry_the_spread_result_and_not_the_local_one():
    """Reported on the face of the record: strip the two single-arm calibrations and the local
    verdict is untouched while the spread verdict moves by a factor of three."""
    w = cl.without_the_calibrated_agents(rp.RECOMMENDED, HARD, np.random.default_rng(12), 1200)
    assert abs(w["local_without_them"] - w["local_as_reported"]) < 0.01
    assert w["distant_without_them"] > 2 * w["distant_as_reported"]


def test_the_oral_drug_has_no_effect_on_spread():
    """It read rng.uniform(0.75, 1.0) with no source: an input that only ever helped the
    programme, which is why nobody had questioned it. Neither canine paper measures a spread
    endpoint for this drug."""
    rng = np.random.default_rng(1)
    ratios = cl.distant_ratios(("metronomic_oral_chemotherapy",), "II", rng, 500)
    assert float(np.median(ratios["metronomic_oral_chemotherapy"])) == 1.0


def test_every_element_has_a_stated_basis_for_its_effect():
    missing = [k for k in ag.AGENT_ORDER if k not in cl.EFFECT_BASIS]
    assert not missing, f"these elements carry an effect with no stated basis: {missing}"


def test_a_retired_figure_appears_only_where_the_record_marks_itself_superseded():
    """A fix has to land where the defect was found, not only where it was noticed. Every retired
    figure is listed in report.RETIRED, and may appear in the record only in a passage that says it
    is superseded."""
    doc = (REPO / "docs" / "SOFT_TISSUE_STATUS.md").read_text()
    # The blocks between the generator's markers are rewritten from the package on every run, so a
    # figure cannot go stale inside them; they are also full of computed numbers that collide with a
    # retired one by coincidence. The check is about PROSE, which is the only part a person writes.
    prose = re.sub(r"<!-- \w+:begin -->.*?<!-- \w+:end -->", "", doc, flags=re.S)
    paragraphs = prose.split("\n\n")
    for figure in rp.RETIRED:
        for para in paragraphs:
            if figure in para:
                assert any(w in para for w in rp.RETIRED_MAY_APPEAR_ONLY_NEAR), (
                    f"the retired figure {figure!r} appears in a passage that does not mark itself "
                    f"superseded: {para[:120]!r}")
    for path in sorted(SRC.glob("*.py")) + [REPO / "tools" / "soft_tissue_flow_page.py"]:
        text = path.read_text()
        for figure in rp.RETIRED:
            for line in text.splitlines():
                if figure in line and "RETIRED" not in text[:text.index(line)][-400:]:
                    assert ("until" in line or "was" in line or "now" in line
                            or "RETIRED" in line or figure in str(rp.RETIRED)), (
                        f"{path.name} carries the retired figure {figure!r}: {line.strip()[:100]}")


# ---------------------------------------------------------------------------------------------
# Taking the compartment instead of measuring a width, and the checks that bound it.
# ---------------------------------------------------------------------------------------------
def _without(prog: cl.Programme, element: str) -> cl.Programme:
    return dataclasses.replace(prog, elements=tuple(e for e in prog.elements if e != element))


def test_the_barrier_counts_as_a_margin_only_below_high_grade():
    """The cap comes from the same 901 operations that justify the element, so it cannot be dropped."""
    withit = rp.RECOMMENDED
    without = _without(rp.RECOMMENDED, "compartmental_excision")
    theta = np.random.default_rng(5).uniform(0.0, 1.0, 3000)
    for grade, helps in (("I", True), ("II", True), ("III", False)):
        state = cl.State(grade, cl.INTACT, cl.NO_ROOM)
        base = float(np.median(cl.local_failure(without, state,
                                                np.random.default_rng(11), 3000, theta)))
        with_it = float(np.median(cl.local_failure(withit, state,
                                                  np.random.default_rng(11), 3000, theta)))
        if helps:
            assert with_it < base, f"the compartment should act at grade {grade}"
        else:
            assert with_it == pytest.approx(base), "the barrier must do nothing at high grade"


def test_the_compartment_replaces_the_operation_rather_than_adding_one():
    state = cl.State("I", cl.INTACT, cl.NO_ROOM)
    els = rp.RECOMMENDED.for_state(state)
    assert "compartmental_excision" in els
    assert "planned_wide_excision" not in els, "two operations would charge two anaesthetics"
    assert len(els) == len(_without(rp.RECOMMENDED, "compartmental_excision").for_state(state))


def test_the_compartment_is_not_offered_where_a_width_is_available():
    for state in (cl.State("I", cl.INTACT, cl.ROOM_FOR_A_MARGIN),
                  cl.State("III", cl.INTACT, cl.NO_ROOM),
                  cl.State("I", cl.SCAR, cl.NO_ROOM)):
        assert "compartmental_excision" not in rp.RECOMMENDED.for_state(state)


def test_a_blanket_discount_on_distant_credit_is_withdrawn_not_forgotten():
    """It was run, it was wrong, and the record has to say why rather than lose the attempt."""
    assert not hasattr(cl, "at_half_distant_credit"), (
        "halving every element's distant credit charges the discount twice where the kill was "
        "calibrated at the whole dog against an arm that fails by spreading")
    assert "WITHDRAWN" in cl.site_resolution()["reading"]


def test_every_bundled_row_says_which_half_speaks_for_it():
    audit = st.bundling_audit()["which_half_speaks"]
    assert audit["bundled_rows"] == len([s for s, v in st.BARRIER_ARGUMENTS.items()
                                         if v != (st.SINGLE,)])
    assert audit["scored_at_the_easier_half"] == {}, (
        "a row scored at its better-accessed half claims reach the harder half does not have")


def test_a_blood_delivered_agent_does_not_reach_behind_an_intact_barrier():
    """The brain row speaks with the tissue half, so an antibody or a cell product reads '-'."""
    column = st.SITE_ORDER.index(st.Site.BRAIN_AND_CSF)
    for key in ("checkpoint_antibody", "macrophage_activator", "tumour_vessel_vaccine",
                "killer_cell_transfer"):
        assert ag.AGENTS[key].reach[column] == "-", key
    for key in ("metronomic_oral_chemotherapy", "anthracycline"):
        assert ag.AGENTS[key].reach[column] == "Y", (
            f"{key} is a small molecule and keeps the contrast-uptake argument the nerve row uses")


def test_the_radiation_course_is_anaesthetised_once_per_fraction():
    assert ag.AGENTS["definitive_radiation"].anaesthetic_episodes == 18
    state = cl.State("II", cl.INTACT, cl.NO_ROOM)
    episodes = rp.gates(rp.RECOMMENDED, state, n=600)["anaesthetic_episodes"]
    assert episodes == 1 + 18 + 3, (
        "22 episodes is one operation, eighteen fractions and three infusions, not one per element")


def test_only_a_rate_counted_over_dog_days_is_compounded_over_the_course():
    compounded = [(k, h.figure) for k, a in ag.AGENTS.items() for h in a.harms if h.chronic]
    for key, figure in compounded:
        assert ev.figure(figure).n is not None
        assert "dog_days" not in figure
    assert {k for k, _ in compounded} == {"metronomic_oral_chemotherapy"}, (
        "a figure already stated for the whole course must not be raised to the power of its cycles")


def test_every_agent_credited_against_spread_names_where_its_depth_was_read():
    res = cl.site_resolution()
    assert res["discounted_for_a_site_mismatch"] == ["checkpoint_antibody"]
    for key, where in res["where_the_depth_was_read"].items():
        assert where in (cl.WHOLE_DOG, cl.DISTANT_SITE, cl.BOTH_COMPARTMENTS), key


def test_the_disease_free_ratio_is_discounted_to_the_distant_share_of_failures():
    """A ratio counting local and distant failures alike may not be credited whole to spread."""
    rng = np.random.default_rng(7)
    shares = {g: float(np.median(cl.distant_share_of_failures(g, np.random.default_rng(7), 2000)))
              for g in ("I", "II", "III")}
    for g, s in shares.items():
        assert 0.0 < s < 1.0, g
    whole = cl.distant_ratios(("checkpoint_antibody",), "II", np.random.default_rng(3), 2000)
    assert float(np.median(whole["checkpoint_antibody"])) > ev.figure(
        "checkpoint_disease_free_hazard_ratio_human").value, (
        "the discounted ratio has to sit ABOVE the undiscounted one, meaning less benefit")


def test_the_compartment_moves_cell_numbers_without_moving_a_single_mark():
    """A compartment figure and the cell table can move independently; the table is the headline."""
    without = _without(rp.RECOMMENDED, "compartmental_excision")
    state = cl.State("I", cl.INTACT, cl.NO_ROOM)
    moved = flipped = 0
    for route in rt.ROUTE_ORDER:
        for site in st.SITE_ORDER:
            a = cl.cell(route, site, without, state, rp._rng(), 400)
            b = cl.cell(route, site, rp.RECOMMENDED, state, rp._rng(), 400)
            if a.get("failure") is None or b.get("failure") is None:
                continue
            if abs(float(a["failure"]) - float(b["failure"])) > 1e-6:
                moved += 1
            if a["mark"] != b["mark"]:
                flipped += 1
    assert moved > 0, "the element must reach the cells it claims reach at"
    assert flipped == 0, (
        "this is the finding, not an accident: the operation improves 60 cells and crosses the "
        "threshold in none of them, so the closed-cell count is unchanged")


def test_every_element_is_charged_over_its_own_window():
    """An agent cannot be credited, or charged, for longer than it is given."""
    windows = tx.windows_are_declared()
    assert set(windows) >= set(ag.AGENT_ORDER)
    longest = max(windows[k] for k in ag.AGENT_ORDER)
    assert longest <= 365.0, (
        "no element in this programme is given for more than a year, so none may carry an effect "
        "accrued over the five-year curve")


def test_treatment_mortality_is_decomposed_and_says_why_it_is_flat():
    """A single figure across twelve states has to be explained, not just reported."""
    figures = {}
    for state in rp.states_scored():
        led = rp.gates(rp.RECOMMENDED, state, n=800)
        figures[state.label()] = round(led["treatment_mortality_central"], 4)
    spread = max(figures.values()) - min(figures.values())
    assert spread < 0.002, (
        f"mortality spans {spread:.4f} across the twelve states; anything above the Monte Carlo "
        f"noise floor has to be reported per state rather than pooled: {figures}")
    why = tx.WHY_MORTALITY_DOES_NOT_VARY_BY_STATE
    assert "0 of 3, 0 of 16 and 0 of 30" in why
    assert "otherwise-healthy" in why


def test_the_model_reproduces_every_measured_endpoint_it_is_anchored_to():
    """A model that cannot predict what was measured is wrong, whichever way it is wrong."""
    def run(elements, grade, margin=cl.ROOM_FOR_A_MARGIN, n=3000):
        prog = cl.Programme("t", "t", elements)
        state = cl.State(grade, cl.INTACT, margin)
        theta = np.random.default_rng(99).uniform(0.0, 1.0, n)
        return float(np.median(cl.local_failure(prog, state, np.random.default_rng(99), n, theta)))

    for grade, index in (("I", "1"), ("II", "2"), ("III", "3")):
        # The arm is looked up, not chosen: asking for an undeclared one raises, so this check
        # cannot pass by comparing a prediction with a figure from a different arm.
        measured = ev.figure(cl.calibration_arm(("marginal_excision",), grade)).observed()
        assert measured == ev.figure(f"recurrence_marginal_grade{index}").observed()
        assert run(("marginal_excision",), grade) == pytest.approx(measured, abs=0.03), grade
        spread_fig = ev.figure(f"spread_ever_grade{index}")
        state = cl.State(grade, cl.INTACT, cl.ROOM_FOR_A_MARGIN)
        theta = np.random.default_rng(99).uniform(0.0, 1.0, 3000)
        spread = float(np.median(cl.distant_failure(cl.STANDARD_WITH_ROOM, state,
                                                    np.random.default_rng(99), 3000, theta)))
        assert spread == pytest.approx(spread_fig.observed(), abs=0.03), grade

    pooled = ev.figure(cl.calibration_arm(
        ("marginal_excision", "definitive_radiation"), "I")).observed()
    assert run(("marginal_excision", "definitive_radiation"), "I") == pytest.approx(pooled, abs=0.03)
    assert run(("planned_wide_excision",), "I") < 0.02


def test_a_marginal_excision_where_no_width_was_available_reads_the_cut_through_figure():
    """The state says the width was not there; the measured case for that is the cut-through arm."""
    prog = cl.Programme("t", "t", ("marginal_excision",))
    theta = np.random.default_rng(99).uniform(0.0, 1.0, 3000)
    narrow = float(np.median(cl.local_failure(prog, cl.State("II", cl.INTACT, cl.NO_ROOM),
                                              np.random.default_rng(99), 3000, theta)))
    general = float(np.median(cl.local_failure(prog, cl.State("II", cl.INTACT, cl.ROOM_FOR_A_MARGIN),
                                               np.random.default_rng(99), 3000, theta)))
    assert narrow > general, (
        "reading the general first-opinion figure in a state that says no width was available "
        "understated it two-fold, and it understated STANDARD CARE, which flatters nothing but "
        "still has to be right")
    assert narrow == pytest.approx(ev.figure("residual_cut_through_alone").observed(), abs=0.05)


def test_every_element_records_what_its_effect_is_read_from():
    audit = cl.readout_audit()
    assert audit["weak_readouts"] == ["metronomic_oral_chemotherapy"]
    assert sum(audit["by_readout"].values()) == len(ag.AGENT_ORDER)


def test_no_closure_rests_on_a_delay():
    """SIX OF NINE NOW DO, and the point of this test is that the number is recorded, not zero.

    It asserted zero until 2026-12-31, when it was true: the checkpoint antibody held those cells
    below the threshold without the tablets. The antibody was then removed because the net-survival
    gate rejected it on a measured fatal event, one grade 5 pneumonitis in 30 dogs, and the burden
    moved onto the daily tablets, whose only readout is a TIME RATIO -- failure came later, not less
    often. The alternative was searched: adding the electric-pulse drug takes the delay-dependent
    closures from 6 to 0 and FAILS the toxicity gate at 0.407 against the 0.33 budget, and swapping
    it for the tablets fails at 0.406, so within this catalogue no programme both stays inside the
    budget and has no closure resting on a delay. The trade is real and is on the record; a test
    that still demanded zero would have invited hiding it.
    """
    result = cl.closures_without_a_weak_readout(rp.RECOMMENDED)
    assert result["removed"] == ["metronomic_oral_chemotherapy"]
    assert result["closures_that_depend_on_it"] == 6, (
        "if this count changes, the record's statement of how many closures rest on a delay is "
        "stale, whichever way it moved")
    for name, cell in result["by_state"].items():
        if cell["closed_with"] and not cell["closed_without"]:
            assert "scar" in name, (
                "the dependence is confined to the states entered after an earlier operation, "
                f"and {name} is not one of them")
    doc = (REPO / "docs/SOFT_TISSUE_STATUS.md").read_text()
    assert "rest on a delay" in doc or "rests on a delay" in doc, (
        "a closure resting on a delay has to be stated in the record, not only computed here")

def test_no_observed_zero_is_carried_as_a_zero():
    """A zero numerator is a bound, not an answer, and this line never fits a curve to get one."""
    zeros = [f for f in ev.FIGURES.values() if f.k == 0]
    assert zeros, "the check is only meaningful while some endpoint is an observed zero"
    for fig in zeros:
        assert fig.central() > 0.0, fig.name
        assert fig.n is not None and fig.n > 0, fig.name
    assert not [f for f in ev.FIGURES.values() if f.value == 0.0], (
        "a figure pinned at exactly zero would be an estimate that could not be made, wearing the "
        "clothes of a measurement")


def test_no_element_is_exempted_from_every_route_that_disables_it():
    """A route closed by an agent whose mechanism the escape itself removes."""
    audit = ag.counters_audit()
    for key, record in audit["by_element"].items():
        if record["exemptions_that_touch_its_own_dependency"]:
            assert record["routes_that_can_still_delete_it"], key
    assert set(audit["by_element"]) >= {"checkpoint_antibody", "heat_with_radiation"}


def test_the_exemption_guard_raises_when_an_element_is_fully_exempted():
    every = tuple((r.name, "pretending this is justified")
                  for r in rt.ROUTE_ORDER
                  if any(d in ag.AGENTS["checkpoint_antibody"].depends_on
                         for d in rt.ROUTES[r].defeats))
    broken = dataclasses.replace(ag.AGENTS["checkpoint_antibody"], counters=every)
    saved = ag.AGENTS["checkpoint_antibody"]
    ag.AGENTS["checkpoint_antibody"] = broken
    try:
        with pytest.raises(ValueError):
            ag.counters_audit()
    finally:
        ag.AGENTS["checkpoint_antibody"] = saved


def test_the_entity_guard_runs_over_the_whole_catalogue():
    """consume() was written, tested, and called from nowhere in the scoring path."""
    result = ev.entities_are_consumed()
    assert result["site_scoped"] == ["root_resection_with_laminectomy"]
    assert "called from nowhere" in result["reading"]


def test_a_calibration_check_against_an_undeclared_arm_raises():
    """Two unrelated quantities that happen to agree make a broken model look calibrated."""
    with pytest.raises(cl.UnknownCalibrationArm):
        cl.calibration_arm(("planned_wide_excision", "definitive_radiation", "anthracycline"), "II")
    assert cl.calibration_arm(("planned_wide_excision",), "III") == "residual_planned_wide_or_complete"
    assert "four-fold failure" in cl.CALIBRATION_ARMS_WHY


def test_the_closed_case_states_how_long_it_was_watched():
    """A zero recurrence count is only as strong as the follow-up behind it."""
    why = cl.HOW_LONG_THE_CLOSED_CASE_WAS_WATCHED
    assert "24 months" in why and "211 days" in why
    assert "1825" in why, "the horizon this line actually reports has to be in the same sentence"
    assert "UNTREATED arm" in why, (
        "the 211-day median belongs to the comparator; using it to argue that a treated cohort's "
        "24-month window covers the hazard compares two arms")
    anchor = ev.figure(cl.THRESHOLD_ANCHOR)
    assert anchor.k == 0 and anchor.n == 49
    assert "24 months" in ev.figure("recurrence_planned_wide_excision").note


def test_a_harm_compounds_only_when_its_figure_is_counted_over_dog_days():
    charges = tx.charges_are_declared()
    assert charges["compounded_over_dog_days"] == [
        "metronomic_oral_chemotherapy/metronomic_grade4_cystitis",
        "metronomic_oral_chemotherapy/metronomic_mild_event"]
    for key, agent in ag.AGENTS.items():
        for harm in agent.harms:
            assert harm.chronic == (harm.dog_days > 0.0), f"{key}/{harm.figure}"


def test_no_harm_names_an_effect_figure():
    """Three slots did, one of them an efficacy endpoint, inert only because a class anchor overrode it."""
    effects = {a.effect for a in ag.AGENTS.values() if a.effect}
    for key, agent in ag.AGENTS.items():
        for harm in agent.harms:
            assert harm.figure not in effects, f"{key}/{harm.figure}"
    charges = tx.charges_are_declared()
    assert set(charges["charged_at_the_class_anchor"]) == {
        "anthracycline/marrow", "macrophage_activator/systemic inflammation",
        "tumour_vessel_vaccine/systemic inflammation"}


def test_no_agent_with_its_own_measurement_is_charged_a_class_figure_on_that_organ():
    """Radiation has six canine series behind it and must never be charged a 3+3 anchor."""
    for key, organ in tx.CLASS_ASSUMPTIONS:
        measured_here = [h for h in ag.AGENTS[key].harms
                         if h.organ == organ and ev.figure(h.figure).grade == ev.MEASURED]
        assert not measured_here, f"{key}/{organ} has a measured rate and a class assumption"
    assert not [a for a, _ in tx.CLASS_ASSUMPTIONS if "radiation" in a]


def test_the_timing_of_failure_is_shown_rather_than_asserted():
    """Under treatment the median time to local failure is far later than the untreated 211 days."""
    outcome = rp.outcome_of(rp.RECOMMENDED, cl.State("III", cl.INTACT, cl.NO_ROOM), n=1500)
    shown = sv.when_failure_shows(outcome)
    assert shown[30] < shown[365] < shown[730] < shown[1825]
    assert shown[730] < 0.6, (
        "if most of the eventual failure had shown by two years the 24-month anchor would be strong "
        "evidence; it has not, which is why the record says the closed case is weaker than its count")
    assert float(np.median(outcome.median_local_days)) > 400.0


def test_a_counters_exemption_cannot_be_scoped_to_one_site():
    """A mispairing is fixed everywhere or nowhere: the field carries no site dimension."""
    for agent in ag.AGENTS.values():
        for entry in agent.counters:
            assert len(entry) == 2, "a counters entry is a route and a reason, never a site"
            assert entry[0] in rt.Route.__members__
    audit = ag.counters_audit()
    assert "by_element" in audit


def test_the_horizon_is_the_same_goal_read_at_a_reachable_point():
    why = sv.HORIZON_WHY
    assert "CONSERVATIVE TEST FOR CURE" in why
    assert "rest of the dog's life" in why
    assert "3.28" in why
    assert 3650 not in sv.CURVE_DAYS


# --- the guard family: a caller, a declared field, and a case proving each one bites -------------

@contextlib.contextmanager
def _patched(holder, key, value):
    """Plant a fault in a module-level table and put it back."""
    had = key in holder
    before = holder.get(key)
    holder[key] = value
    try:
        yield
    finally:
        if had:
            holder[key] = before
        else:
            del holder[key]


@contextlib.contextmanager
def _removed(holder, key):
    before = holder.pop(key)
    try:
        yield
    finally:
        holder[key] = before


def test_every_guard_is_in_the_registry_so_none_can_be_written_without_a_caller():
    """Discovered by AST, not by a list someone maintains: a new guard must be wired in."""
    found = set()
    for path in sorted((REPO / "src/canine_dsp/soft_tissue").glob("*.py")):
        tree = ast.parse(path.read_text())
        for node in ast.walk(tree):
            if not isinstance(node, ast.FunctionDef):
                continue
            raises = any(isinstance(x, ast.Raise) for x in ast.walk(node))
            named = ("audit" in node.name or "are_declared" in node.name
                     or "are_consumed" in node.name)
            if raises and named and not node.name.startswith("_"):
                found.add(node.name)
    missing = sorted(found - set(gd.GUARDS))
    assert not missing, (
        f"these guards raise on a fault and are not in guards.GUARDS, so nothing in the scoring "
        f"path runs them: {missing}. A guard with no caller passes everything, which is "
        f"indistinguishable from a guard that works")
    assert set(gd.WHAT_EACH_ONE_REFUSES) == set(gd.GUARDS)


def test_the_answer_cannot_be_produced_without_running_every_guard():
    source = (REPO / "src/canine_dsp/soft_tissue/report.py").read_text()
    head = source[source.index("def headline()"):]
    assert "every_guard()" in head[:900], (
        "headline() is the function that produces the answer; it has to run the guards first")
    assert gd.every_guard().keys() == gd.GUARDS.keys()


def test_a_grade_guard_bites_on_a_human_figure_called_measured():
    name = next(n for n, f in ev.FIGURES.items() if f.entity == ev.HUMAN_SAME_GROUP)
    planted = dataclasses.replace(ev.FIGURES[name], grade=ev.MEASURED)
    with _patched(ev.FIGURES, name, planted):
        with pytest.raises(ValueError, match="graded as measured"):
            ev.audit_grades()


def test_the_entity_guard_bites_when_one_tissue_type_stands_for_the_group():
    key = next(k for k in ag.AGENT_ORDER
               if ag.agent(k).effect and ev.figure(ag.agent(k).effect).entity == ev.GROUP
               and k not in ev.SITE_SCOPED_EFFECT)
    name = ag.agent(key).effect
    planted = dataclasses.replace(ev.FIGURES[name], entity="one tissue type only")
    with _patched(ev.FIGURES, name, planted):
        with pytest.raises(ValueError):
            ev.entities_are_consumed()


def test_the_bundling_guard_bites_on_an_undeclared_row():
    row = st.SITE_ORDER[0]
    with _removed(st.BARRIER_ARGUMENTS, row):
        with pytest.raises(ValueError, match="single or bundled"):
            st.bundling_audit()


def test_the_effector_guard_bites_on_a_mechanism_with_no_route_against_it():
    with _patched(ag.EFFECTORS, "a mechanism nothing can escape", ("planned_wide_excision",)):
        with _patched(ag.AGENTS, "planned_wide_excision",
                      dataclasses.replace(ag.AGENTS["planned_wide_excision"],
                                          depends_on=("a dependency no route defeats",))):
            with pytest.raises(ValueError):
                ag.effector_audit()


def test_the_counters_guard_bites_when_an_element_is_exempt_from_every_route_against_it():
    key = next(k for k, a in ag.AGENTS.items() if a.counters)
    agent = ag.AGENTS[key]
    against = tuple((r.name, "planted") for r in rt.ROUTE_ORDER
                    if any(d in agent.depends_on for d in rt.ROUTES[r].defeats))
    with _patched(ag.AGENTS, key, dataclasses.replace(agent, counters=against)):
        with pytest.raises(ValueError):
            ag.counters_audit()


def test_the_calibration_guard_bites_on_a_response_readout_and_on_an_unknown_one():
    key = "planned_wide_excision"
    with _patched(cl.READOUT, key, cl.PROPORTION_RESPONDED):
        with pytest.raises(ValueError, match="response rate"):
            cl.calibration_audit()
    with _patched(cl.READOUT, key, "something nobody declared"):
        with pytest.raises(ValueError, match="not one of the kinds"):
            cl.calibration_audit()


def test_the_readout_guard_bites_on_an_element_with_no_declared_readout():
    with _removed(cl.READOUT, "anthracycline"):
        with pytest.raises(ValueError, match="no readout type"):
            cl.readout_audit()


def test_the_window_guard_bites_on_an_element_charged_over_no_window():
    with _removed(tx.COURSE_DAYS, "anthracycline"):
        with pytest.raises(ValueError, match="no declared window"):
            tx.windows_are_declared()


def test_the_charge_guard_bites_on_a_harm_whose_unit_contradicts_its_flag():
    key = next(k for k, a in ag.AGENTS.items() if a.harms)
    agent = ag.AGENTS[key]
    harm = agent.harms[0]
    planted = dataclasses.replace(harm, chronic=not harm.chronic)
    with _patched(ag.AGENTS, key, dataclasses.replace(agent, harms=(planted,) + agent.harms[1:])):
        with pytest.raises(ValueError):
            tx.charges_are_declared()


def test_no_guard_decides_on_wording():
    """The declared-field rule, checked by AST rather than by substring.

    The first version of this test searched the function's source text for "RESPONSE_WORDS" and
    failed on the COMMENT that explains why the words are no longer read, which is the very fault
    it exists to forbid, one level up. Names are read from the parse tree instead.
    """
    cal = ast.parse(textwrap.dedent(inspect.getsource(cl.calibration_audit))).body[0]
    names = {n.id for n in ast.walk(cal) if isinstance(n, ast.Name)}
    assert "READOUT" in names, "calibration_audit must read the declared readout"
    assert "RESPONSE_WORDS" not in names, (
        "calibration_audit must not decide on words in a figure's note; the word scan belongs in "
        "the reported cross-check, which does not raise")
    scan = ast.parse(textwrap.dedent(inspect.getsource(cl._wording_disagrees))).body[0]
    assert not [n for n in ast.walk(scan) if isinstance(n, ast.Raise)], (
        "the prose cross-check reports and never raises")


def test_the_inert_element_guard_bites_on_an_element_that_changes_nothing():
    """Planted by CONSTRUCTION, not by name: an element whose ratio is removed moves no figure."""
    key = "electrochemotherapy"
    real = cl.local_ratios
    try:
        cl.local_ratios = lambda elements, grade, rng, n: {
            k: v for k, v in real(elements, grade, rng, n) .items() if k != key}
        with pytest.raises(ValueError, match="change no number"):
            gd.elements_change_a_number(120)
    finally:
        cl.local_ratios = real


def test_the_sweep_guard_bites_on_a_typed_bound():
    """Planted in a temporary module, so no literal in THIS file can be read as a declaration."""
    import tempfile
    pkg = REPO / "src/canine_dsp/soft_tissue"
    planted = pkg / ("zz_planted_%s.py" % "sweep")
    planted.write_text("def f(rng, n):\n    return rng.uniform(0.37, 0.61, n)\n")
    try:
        with pytest.raises(ValueError, match="declared range"):
            gd.sweep_bounds_are_declared()
    finally:
        planted.unlink()
    assert gd.sweep_bounds_are_declared()["every_sweep_names_its_range"] is True


def test_the_anthracycline_is_a_prior_not_a_measurement():
    """Two nulls in 39 and 41 dogs exclude almost nothing, so the range is wide and declared."""
    lo, hi = cl.ANTHRACYCLINE_PRIOR
    assert lo <= 1.0 <= hi, "the prior is centred on no effect"
    assert hi - lo > 0.5, (
        "this was rng.uniform(0.95, 1.05), which asserts the effect is known to five per cent; the "
        "evidence is two null results whose power to detect a halving was 12 per cent")
    at_the_ends = []
    for ratio in (lo, hi):
        state = cl.State("I", cl.INTACT, cl.NO_ROOM)
        th = np.random.default_rng(4).uniform(*cl.THETA_RANGE, 1200)
        at_the_ends.append(float(np.median(
            cl.distant_failure(rp.RECOMMENDED, state, np.random.default_rng(3), 1200, th))))
    assert at_the_ends, "the sweep runs"


def test_warming_the_bed_is_barred_from_every_programme_and_the_search():
    from canine_dsp.soft_tissue import sweep as sw
    assert "heat_with_radiation" in ag.CHANGES_NO_NUMBER
    assert "heat_with_radiation" not in sw.LOCAL_OPTIONAL
    assert "heat_with_radiation" not in sw.LOCAL_BACKBONE
    for name, obj in vars(rp).items():
        if isinstance(obj, cl.Programme):
            assert "heat_with_radiation" not in obj.elements, name


def test_the_bed_reading_is_charged_for_the_tissue_it_prompts():
    harms = ag.agent("intra_operative_bed_reading").harms
    assert harms, (
        "it was the only element carrying an effect and charged nothing, which reads an absent "
        "figure as a zero")
    fig = ev.figure(harms[0].figure)
    assert fig.grade == ev.DERIVED and fig.direction == ev.UPPER_BOUND


def test_the_survival_layer_is_checked_against_the_one_measured_curve():
    """The arm matches, so the check is a check: this cohort IS standard care at grade III here.

    The assertion is deliberately on the RECORDED gap rather than on agreement. The layer does not
    reproduce the measured curve, it is too harsh at every point, and no input was tuned to close
    that: the one input demonstrably read from the wrong arm was corrected and the residual is
    reported. A test that demanded agreement would be a test that invited tuning.
    """
    state = cl.State("III", cl.INTACT, cl.NO_ROOM)
    assert tuple(sorted(cl.standard_care_for(state).elements)) == tuple(
        sorted(sv.MEASURED_COMPARATOR_ARM)), "the check is only a check while the arm matches"
    curve = sv.survival_curve(rp.outcome_of(cl.standard_care_for(state), state, n=1500),
                              np.random.default_rng(21))
    for day, measured in sv.MEASURED_COMPARATOR_CURVE.items():
        ratio = float(np.mean(curve[day])) / measured
        assert 0.4 < ratio < 1.6, (
            f"at {day} days the model puts {float(np.mean(curve[day])):.3f} alive against "
            f"{measured} measured; outside this band the layer is not describing the same dogs")


def test_the_time_to_spread_is_a_floor_and_not_the_group_value():
    lo, hi = sv.TIME_TO_SPREAD_RANGE
    assert lo == sv.TIME_TO_SPREAD, "the single tissue type's figure is the floor of the range"
    assert hi > 4 * lo, (
        "the group's own disease-free interval is several times the most aggressive type's time to "
        "spread; using the floor as the group value made the comparator die inside the first year")
    assert "FLOOR" in sv.TIME_TO_SPREAD_WHY or "floor" in sv.TIME_TO_SPREAD_WHY


def test_each_declared_range_says_whose_measurement_its_bounds_are():
    r = gd.whose_measurement_is_each_bound()
    assert r["by_range"], "every declared range needs an entry"
    nobody = r["ranges_where_neither_end_is_a_measurement"]
    assert "survival.DEATH_AFTER_SPREAD" in nobody, (
        "its region comes from a review of already-metastatic disease while this group's own "
        "review says metastasis does not necessarily equate with poor survival; it runs against "
        "the comparator, which is the direction that flatters the programme")
    assert str(len(nobody)) in r["reading"], "the count in the prose is computed, never typed"


def test_no_single_element_can_clear_a_compartment_on_its_own():
    """This line's analogue of a kill that exceeds what its evidence can support.

    There is no growth rate here and no additive kill, so a kill term cannot outrun an arrest's
    ceiling of one; the composition is multiplicative on the cumulative-incidence scale. The
    equivalent danger is a single ratio drawn so low that one agent alone clears the compartment.
    Written first as "every ratio respects RATIO_FLOOR", which FAILED on the electric-pulse drug at
    0.063 -- correctly, because that ratio is computed from the two measured arms of the one
    controlled canine comparison in this group, and flooring a measurement would overrule the data.
    So the floor applies to INFERRED ratios and the declared exceptions are measured in two arms,
    while the substantive check is this one: at its most extreme draw, in the worst state, no single
    element takes the compartment below the threshold on its own.
    """
    els = tuple(ag.AGENT_ORDER)
    for grade in cl.GRADE_STRATA:
        ratios = cl.local_ratios(els, grade, np.random.default_rng(5), 3000)
        ratios.update(cl.distant_ratios(els, grade, np.random.default_rng(5), 3000))
        for key, draw in ratios.items():
            low = float(np.min(draw))
            if low < cl.RATIO_FLOOR - 1e-9:
                assert key in cl.UNFLOORED_BECAUSE_MEASURED_IN_TWO_ARMS, (
                    f"{key} draws {low:.4f}, below the floor, and is not declared as measured in "
                    f"two arms")
            base = 1.0 - (1.0 - 0.6788) ** low      # the no-treatment base at the hardest state
            assert base > cl.THRESHOLD, (
                f"{key} alone would close the compartment at its most extreme draw: {base:.4f} "
                f"against a threshold of {cl.THRESHOLD}")


def test_both_readings_are_reported_and_they_separate():
    """Holding and clearing are reported side by side, never one instead of the other."""
    r = cl.holding_and_clearing(rp.RECOMMENDED, n=1500)
    assert r["holding_closures"] == 9
    assert r["clearing_closures"] == 3, (
        "the three that close on both are the cells where a width of margin is available and the "
        "operation alone carries them, on the 0-of-49 anchor")
    separating = r["cells_that_close_on_holding_and_not_on_clearing"]
    assert len(separating) == 6
    for name in separating:
        assert "scar" in name, (
            "the separation is confined to the states entered after an earlier operation; the "
            f"record says so and {name} is not one of them")
    doc = (REPO / "docs/SOFT_TISSUE_STATUS.md").read_text().lower()
    assert "3 of 12" in doc, (
        "the clearing count has to be in the record beside the holding count, or the headline "
        "states a cure claim resting on a delay")
    assert "9 of 12" in doc, "and the holding count beside it, so neither stands alone"


def test_the_registry_condition_is_worth_less_than_the_cell_needs():
    """Asked in the right order: what the pre-operative condition is worth, before any agent.

    The margin registry requires more than 3 cm at high grade WHEN NOTHING EFFECTIVE PRECEDED the
    operation. Satisfying that condition is modelled by letting the barrier substitution act, which
    is what it permits. It improves the failing cell and cannot close it, because only about a third
    of tumours have a compartment to take; so the strength of any neoadjuvant is irrelevant to this
    cell, which is why no agent's magnitude had to be adjudicated for it.
    """
    elements = tuple(e for e in rp.RECOMMENDED.elements if e != "planned_wide_excision")
    theta = np.random.default_rng(4).uniform(*cl.THETA_RANGE, 1500)
    out = {}
    for label, grade in (("as it stands", "III"), ("condition satisfied", "II")):
        state = cl.State(grade, cl.INTACT, cl.NO_ROOM)
        base, _ = cl.base_local_failure(state, elements, np.random.default_rng(3), 1500, False)
        out[label] = float(np.median(cl._compose(
            base, cl.local_ratios(elements, "III", np.random.default_rng(3), 1500), theta)))
    assert out["condition satisfied"] < out["as it stands"], (
        "an effective pre-operative treatment does change the registry's requirement; the record "
        "no longer says no agent changes it")
    assert out["condition satisfied"] > cl.THRESHOLD * 5, (
        "and it does not come close to closing the cell, which is why the neoadjuvant's own "
        "magnitude never had to be adjudicated")
    share = ev.figure("compartment_eligible_share")
    assert share.k / share.n < 0.5, "the ceiling is eligibility, not the neoadjuvant's strength"


def test_a_missing_organ_key_raises_instead_of_reading_as_the_budget_holding():
    """The one fault a wrong-value plant cannot catch: an organ that falls out of the budget.

    A gate that reads its budget only when the key exists is a no-op waiting to happen, because
    deleting or renaming the organ switches the gate off with every test still green. Here the
    plant is a MISSING key, not a wrong value.
    """
    state = cl.State("III", cl.SCAR, cl.NO_ROOM)
    course = tx.Course(rp.RECOMMENDED.for_state(state), {})
    kept = ag.ORGANS
    try:
        ag.ORGANS = tuple(o for o in kept if o != ag.SKIN_AND_WOUND)
        with pytest.raises(tx.OrganNotBudgeted):
            tx.whole_course_load(course, np.random.default_rng(1), 50)
    finally:
        ag.ORGANS = kept
    # and with the organ present it does not raise
    loads = tx.whole_course_load(course, np.random.default_rng(1), 50)
    assert ag.SKIN_AND_WOUND in loads


def test_the_budget_is_a_raw_probability_against_one_in_three_with_no_cap_divisor():
    """State the two numbers the verdict turns on, and that there is no second one hiding."""
    assert tx.BUDGET == 0.33 and "one serious event in three" in tx.BUDGET_WHY
    src = textwrap.dedent(inspect.getsource(tx.whole_course_load))
    assert "1.0 - (1.0 - loads[h.organ]) * (1.0 - p)" in src, (
        "the load is the chance of at least one serious event over the whole course, compared "
        "against the budget directly; no load is divided by a cap at which an organ counts as "
        "spent, so there is no more generous second number under the margins")
    assert "/ BUDGET" not in inspect.getsource(tx) and "/BUDGET" not in inspect.getsource(tx)


def test_the_only_element_that_removes_the_delay_dependence_spends_the_whole_wound_budget():
    """The third reading exists, and what it costs.

    The six closures that rest on a delay can be moved onto a proportion readout by the one local
    adjuvant whose endpoint is a proportion and whose harm is not a wound breakdown measured in
    two arms. It passes by less than a third of a percentage point, on a severe-harm figure with
    ten dogs behind it, and it cuts the share of the space inside the budget by a quarter. Wes's
    standing preference where margin trades against confidence is confidence, which is why it is
    tabulated and not recommended.
    """
    with_it = dataclasses.replace(
        rp.RECOMMENDED, elements=rp.RECOMMENDED.elements + ("light_heat_and_local_drug",))
    assert cl.READOUT["light_heat_and_local_drug"] not in cl.WEAK_READOUTS
    assert cl.closures_without_a_weak_readout(rp.RECOMMENDED)["closures_that_depend_on_it"] == 6
    assert cl.closures_without_a_weak_readout(with_it)["closures_that_depend_on_it"] == 0
    assert cl.holding_and_clearing(with_it)["clearing_closures"] == 9

    state = cl.State("I", cl.INTACT, cl.ROOM_FOR_A_MARGIN)
    r = tx.passes(tx.Course(with_it.for_state(state), {}), np.random.default_rng(7), 6000)
    assert r["passes"], "it does pass, which is why it is a real alternative and not a dead end"
    assert tx.BUDGET - r["worst_load"] < 0.01, (
        "and it passes by under a percentage point, which is the whole of the trade")
    bare = tx.passes(tx.Course(rp.RECOMMENDED.for_state(state), {}),
                     np.random.default_rng(7), 6000)
    assert (r["share_of_the_space_inside_the_budget"]
            < 0.85 * bare["share_of_the_space_inside_the_budget"])
    assert "light_heat_and_local_drug" not in rp.RECOMMENDED.elements


def test_the_electrical_agent_cannot_be_re_derived_out_of_its_budget_problem():
    """Why expressing its kill per unit exposure does not change the gate.

    The quantity a concentration-against-potency derivation would reduce is the DRUG. The charge
    that breaks the budget is a wound breakdown of a fresh operative bed, and the model carries no
    systemic charge for the drug at all, so there is nothing on the drug axis to give back. The
    pulses are both the harm and the delivery, so reducing them reduces the kill in step.
    """
    harms = [h for h in ag.agent("electrochemotherapy").harms]
    assert all(h.organ == ag.SKIN_AND_WOUND for h in harms), (
        "every charge it carries is local; there is no marrow, lung or other systemic charge that "
        "a lower drug concentration could reduce")
    assert "electrochemotherapy" not in tx.DOSE_SCALABLE
    state = cl.State("III", cl.SCAR, cl.NO_ROOM)
    bare = tx.passes(tx.Course(rp.RECOMMENDED.for_state(state), {}),
                     np.random.default_rng(7), 4000)["worst_load"]
    headroom = 1 - (1 - tx.BUDGET) / (1 - bare)
    rate = ev.figure("electrochemotherapy_dehiscence")
    assert rate.k / rate.n > 2.5 * headroom, (
        "its measured dehiscence rate is about three times the headroom the wound has left, so it "
        "is not a rounding question")


def test_a_growth_inhibition_assay_cannot_carry_a_depth_of_kill():
    """A cytostatic laboratory endpoint is refused; a cytotoxic one is not.

    The maximum effect of a concentration that halves proliferation is total arrest, so an element
    derived from one cannot clear a compartment however good its pharmacokinetics are: at its
    ceiling it holds the tumour still, which is what the time-ratio readout already says. Only
    clonogenic survival or an LC50 escapes that ceiling. No element uses either today; the kinds
    are declared because the route that would bring one in is live.
    """
    assert cl.LAB_CYTOSTATIC in cl.FORBIDDEN_READOUTS
    assert cl.LAB_CYTOTOXIC in cl.READOUT_KINDS
    assert cl.LAB_CYTOTOXIC not in cl.FORBIDDEN_READOUTS
    assert "TOTAL ARREST" in cl.WHY_A_GROWTH_INHIBITION_ASSAY_IS_REFUSED
    # today every element takes its effect from a clinical endpoint in dogs
    assert not [k for k, v in cl.READOUT.items() if v in (cl.LAB_CYTOSTATIC, cl.LAB_CYTOTOXIC)]
    # and wiring one in raises, while the cytotoxic kind does not
    with _patched(cl.READOUT, "definitive_radiation", cl.LAB_CYTOSTATIC):
        with pytest.raises(ValueError, match="response rate|depth of kill"):
            cl.calibration_audit()
    with _patched(cl.READOUT, "definitive_radiation", cl.LAB_CYTOTOXIC):
        cl.calibration_audit()


def test_every_swept_share_names_its_axis_and_an_undeclared_one_raises():
    """The two kinds of uncertainty decompose exactly, so no share may go undeclared.

    Clearing is binary: the parameter draw decides whether a world closes at all, the per-dog
    probability inside it decides which dogs the operation failed to cure, and their product
    describes no world. The same error is available between axes, since the toxicity share and the
    closure share are different gates rather than two halves of one pair. The guard found four
    undeclared shares when it was first run, which is why it is a guard and not a comment.
    """
    out = gd.every_share_declares_its_axis()
    assert len(out["found_in_the_package"]) >= 8
    axes = " ".join(cl.THE_SHARES_AND_THEIR_AXES.values())
    assert "TUMOUR axis" in axes and "TOXICITY axis" in axes and "SURVIVAL axis" in axes
    assert "not a share at all" in axes.lower(), "the state counts are a verdict, not a share"
    kept = dict(cl.THE_SHARES_AND_THEIR_AXES)
    try:
        cl.THE_SHARES_AND_THEIR_AXES.pop("share_of_the_space_inside_the_budget")
        with pytest.raises(ValueError, match="does not name its axis"):
            gd.every_share_declares_its_axis()
    finally:
        cl.THE_SHARES_AND_THEIR_AXES.clear()
        cl.THE_SHARES_AND_THEIR_AXES.update(kept)
    gd.every_share_declares_its_axis()


def test_the_prize_in_each_state_is_priced_before_any_agent_is_argued_about():
    """What a perfect cure is worth, per state, and what follows for the tabulated alternative.

    Three things are asserted because each one changes a decision. The ceiling with the cancer gone
    is a property of the dog's age, not of the tumour, so it is the same in every state. The prize
    falls with grade rather than peaking in the middle, which is the opposite of what a line graded
    by SPREAD finds, and the reason is that the competing risk here is age. And the six states whose
    closure rests on a delay are among the states with the least left to win, which prices the
    decision to leave the photodynamic element out far more tightly than a preference does.
    """
    r = sv.what_a_cure_is_worth(rp.RECOMMENDED, 2500)
    rows = r["by_state"]
    ceilings = {round(v[730]["cancer_gone"], 3) for v in rows.values()}
    assert len(ceilings) == 1, (
        "with the cancer gone every state has the same survival, because what is left is "
        "other-cause death and the operation; the ceiling is the dog's age")
    worst = rows[r["most_to_win_at_two_years"]][730]["prize_left_to_any_further_treatment"]
    best = rows[r["least_to_win_at_two_years"]][730]["prize_left_to_any_further_treatment"]
    assert worst > 4 * best, "the prize is not flat across the twelve states"
    assert "grade III" in r["most_to_win_at_two_years"], (
        "the state with most to win is the hardest one, not the middle one: this line is graded by "
        "how much tumour is left behind, and its competing risk is age rather than advanced disease")
    # the six that rest on a delay are scar states; price them
    scar = [v[730]["prize_left_to_any_further_treatment"]
            for k, v in rows.items() if "scar" in k and "grade III" not in k]
    assert len(scar) == 4 and max(scar) < 0.03, (
        "at grades I and II a scar state has under three points of two-year survival left to win, "
        "so an element bought at a third of the toxicity robustness is dear at the price")
    assert rows[r["most_to_win_at_two_years"]][1825]["whole_pot_over_standard_care"] < 0.11, (
        "and at five years the whole pot over standard care is under eleven points anywhere, "
        "because a dog that is ten at diagnosis is fifteen at the end of the curve")


def test_the_records_prose_states_the_numbers_the_code_consumes():
    """A correction must travel to the paragraph, not only to the value.

    Three had drifted when this was written: the worst organ load (0.300 against a recomputed
    0.2977), the share of the space inside the budget (41 per cent, beside a 43 in the same block)
    and the hardest state's spread figure (0.104 against 0.101). Each pin is a regex anchored on the
    sentence that makes the claim, so the test fails if the code moves and the prose does not, and
    equally if the prose is edited to a number the code does not produce.
    """
    doc = pathlib.Path(__file__).resolve().parents[1] / "docs" / "SOFT_TISSUE_STATUS.md"
    answer = doc.read_text().split("\n---\n")[0]        # the current-answer block only
    got = rp.numbers_the_record_asserts(2500)
    pins = (
        ("hardest_state_local", r"local comes to (\d\.\d+)", 0.004),
        ("hardest_state_distant", r"spread to (\d\.\d+)", 0.004),
        ("worst_organ_load_over_all_states", r"Worst organ, skin and wound, \*\*(\d\.\d+)\*\*", 0.004),
        ("share_inside_the_budget", r"inside the budget in (\d+) per cent", 0.015),
        ("holding_closures", r"closes in \*\*(\d+) of 12 states", 0),
        ("clearing_closures", r"and (\d+) of 12 on the clearing reading", 0),
        ("ceiling_with_the_cancer_gone_at_two_years",
         r"The ceiling is (\d\.\d+) at two years", 0.004),
        ("ceiling_with_the_cancer_gone_at_five_years",
         r"The ceiling is \d\.\d+ at two years and (\d\.\d+) at five", 0.004),
        ("biggest_prize_at_two_years",
         r"runs from \*\*\+(\d\.\d+) at grade III", 0.004),
        ("smallest_prize_at_two_years",
         r"down to \*\*\+(\d\.\d+) at\s+grade II", 0.004),
        ("threshold", r"against a threshold of\s+(\d\.\d+)", 0.0),
    )
    missing, wrong = [], []
    for key, pattern, tol in pins:
        found = re.search(pattern, answer)
        if not found:
            missing.append(f"{key}: no sentence in the current answer makes this claim")
            continue
        said = float(found.group(1))
        want = float(got[key])
        if tol and "per cent" in pattern:
            said = said / 100.0
        if abs(said - want) > (tol if tol else 1e-9):
            wrong.append(f"{key}: the record says {said}, the code produces {want:.4f}")
    assert not wrong, "the record's prose has drifted from the code: " + "; ".join(wrong)
    assert not missing, "; ".join(missing)


def test_each_swept_range_is_graded_over_every_verdict_cell_on_both_gates():
    """A range is load-bearing if it can flip a verdict somewhere in the space, not if it mattered
    in whichever programme happened to be scored.

    The probe's own history is the point. Its first version read the closure layer alone and
    reported the four survival ranges as moving no cell, which was a false negative produced by the
    probe. Both gates are in the cells now, and the survival ranges still flip nothing, for a reason
    that is a property of the comparison rather than of the ranges.
    """
    out = gd.how_many_cells_does_each_caveat_move(700)
    assert out["cells_in_a_verdict"] == 31, "24 closure marks and 7 net-survival verdicts"
    assert "false negative" in out["both_gates_are_in_the_cells"]
    theta = out["by_range"]["THETA_RANGE (how much the elements add up)"]
    assert not theta["moves_no_cell"], (
        "additivity is the one range that can flip a verdict, which is why the record says local "
        "closure depends on partial additivity")
    assert theta["cells_flipped"]["at the low end"] > theta["cells_flipped"]["at the high end"], (
        "and it flips them in the direction that LOSES closures, so the midpoint is doing work")
    assert "DEATH_AFTER_SPREAD" in out["ranges_that_move_no_cell"]
    assert "LEVEL of both curves" in out["why_the_survival_ranges_flip_nothing"], (
        "flipping nothing here is not inertness: both arms are drawn against the same nuisance "
        "stream, so a parameter common to both cannot move a difference")


def test_the_guard_registry_is_defined_after_every_guard_it_names():
    """An ordering fault here fails as a NameError at import, which hides what went wrong.

    Three guards in a row were appended below the registry while being added to it. The module then
    does not import at all, so every other test errors at collection and none of them says the word
    "ordering". This one does.
    """
    src = pathlib.Path(gd.__file__).read_text()
    tree = ast.parse(src)
    registry_line = min(
        node.lineno for node in ast.walk(tree)
        if isinstance(node, ast.Assign)
        and any(getattr(t, "id", None) == "GUARDS" for t in node.targets))
    defined_in_module = {node.name: node.lineno for node in tree.body
                         if isinstance(node, ast.FunctionDef)}
    late = {name: line for name, line in defined_in_module.items()
            if name in gd.GUARDS and line > registry_line}
    assert not late, (
        f"these guards are named in GUARDS at line {registry_line} and defined below it: {late}. "
        f"Move the registry to the end of the file.")


def test_the_measured_curve_is_consumed_by_the_answer_path_and_not_only_by_a_test():
    """A calibration target that only a test consults is a correction reported and not wired in.

    `MEASURED_COMPARATOR_CURVE` was read by one test assertion and by no path that states a verdict,
    which is the same defect as a corrected figure reported beside the live calculation instead of
    inside it. It is now in `headline()`, so the gap travels with the answer. The gap itself is NOT
    closed and nothing was tuned to close it.
    """
    out = rp.headline()["against_the_one_measured_curve"]
    assert out["the_layer_is_too_harsh_everywhere"] is True
    assert out["was_anything_tuned_to_close_it"] is False
    assert 0.4 < out["worst_ratio"] < 1.0
    assert sorted(out["arm"]) == sorted(sv.MEASURED_COMPARATOR_ARM)
    # and the arm check raises rather than quietly comparing two different cohorts
    kept = sv.MEASURED_COMPARATOR_ARM
    try:
        sv.MEASURED_COMPARATOR_ARM = ("limb_removal",)
        with pytest.raises(ValueError, match="only a check while they match"):
            sv.against_the_measured_curve(200)
    finally:
        sv.MEASURED_COMPARATOR_ARM = kept


def test_what_the_measured_curve_bounds_is_answered_for_every_unmeasured_range():
    """Reproducing a measurement constrains an input correction; here it constrains none of three.

    Each range whose ends are nobody's measurement was tested against the measured curve, and the
    answer is a stated reason rather than a bound: additivity needs two ratios and the comparator
    arm has one, so it is identical from theta 0 to 1; the anthracycline is not in that arm and is
    already bounded by a power calculation on its own trials; and the killer-cell baseline is the
    divisor of its own calibration, so reproducing it is circular. A negative result with three
    different reasons is worth more than a bound forced from the wrong cohort.
    """
    unmeasured = {k for k, v in gd.whose_measurement_is_each_bound()["by_range"].items()
                  if "NEITHER END" in v["whose"] or "not a measurement" in v["whose"]}
    answered = set(sv.WHAT_THE_MEASURED_CURVE_CAN_AND_CANNOT_BOUND)
    assert unmeasured <= answered, f"no answer recorded for {sorted(unmeasured - answered)}"
    assert all(v.startswith(("CANNOT", "CAN")) for v in
               sv.WHAT_THE_MEASURED_CURVE_CAN_AND_CANNOT_BOUND.values())
    # one of the four IS bounded by the curve, and it is the one that runs against the comparator
    spread = sv.WHAT_THE_MEASURED_CURVE_CAN_AND_CANNOT_BOUND["survival.DEATH_AFTER_SPREAD"]
    assert spread.startswith("CAN, DIRECTIONALLY")
    assert "WORST-FITTING END" in spread and "NEVER CLOSES" in spread, (
        "the measurement says the declared range is the worst-fitting end, and also that moving it "
        "cannot close the gap, which is why it is bounded and not changed")
    # the structural claim is checked, not asserted: theta cannot move a one-ratio arm
    state = cl.State("III", cl.INTACT, cl.NO_ROOM)
    care = cl.standard_care_for(state)
    kept = cl.THETA_RANGE
    seen = set()
    try:
        for th in (0.0, 1.0):
            cl.THETA_RANGE = (th, th)
            curve = sv.survival_curve(rp.outcome_of(care, state, n=600),
                                      np.random.default_rng(21))
            seen.add(round(float(np.mean(curve[1095])), 3))
    finally:
        cl.THETA_RANGE = kept
    assert len(seen) == 1, (
        "the comparator arm must be identical at both ends of the additivity range, because the "
        "operation sets the base and radiation is the only ratio composed onto it")


def test_which_arm_each_input_moves_is_classified_before_the_cell_grade_is_read():
    """A range shared by both arms cannot move a difference; one in a single arm moves it whole.

    Six ranges flip no verdict cell, and that sentence means two different things. Four of them move
    BOTH arms, so flipping nothing is a property of the construction. Two move the programme arm
    alone and still flip nothing, which is a substantive statement about their size. The
    classification has to be read before the grade or the grade is unreadable.
    """
    out = sv.which_arm_does_each_input_move(700)
    by = out["by_range"]
    both = {k for k, v in by.items() if v == "both arms"}
    one = {k for k, v in by.items() if v == "the programme only"}
    assert both == {"survival.TIME_TO_SPREAD_RANGE", "survival.DEATH_AFTER_SPREAD",
                    "survival.DEATH_AFTER_LOCAL_RECURRENCE", "survival.OTHER_CAUSE_MULTIPLIER"}
    assert one == {"closure.THETA_RANGE", "closure.ANTHRACYCLINE_PRIOR",
                   "closure.KILLER_CELL_BASELINE_FREE_SHARE"}
    assert not [k for k, v in by.items() if v == "neither arm"]
    # the controls are what make the run a finding; breaking one must break the run
    kept = sv.OTHER_CAUSE_MULTIPLIER
    try:
        sv.OTHER_CAUSE_MULTIPLIER = (1.0, 1.0)      # a range with no width moves nothing
        with pytest.raises(ValueError, match="controls did not come back"):
            sv.which_arm_does_each_input_move(400)
    finally:
        sv.OTHER_CAUSE_MULTIPLIER = kept


def test_a_range_that_flips_no_cell_is_shown_to_be_read_rather_than_ignored():
    """The strong form: poison the value so reading it raises, then run the answer path.

    "Flips no verdict cell" is a harmlessness claim only if the range is read at all. Poisoned, all
    five raise, so each is read and the answer does not depend on it. The probe's own first version
    exercised only the Outcome builder and reported DEATH_AFTER_SPREAD as NOT READ, minutes after a
    sweep of it had visibly moved the comparator curve: absence of running read as absence of
    reading. A positive control in each layer now catches that, and a negative control catches the
    opposite failure of reporting every key as read.
    """
    out = gd.is_each_range_actually_read(400)
    assert all(out["read_by_the_answer_path"].values()), (
        "a range reported as flipping no cell must at least be read by the answer path")
    assert out["both_controls_came_back_the_other_way"] is True
    assert len(out["read_by_the_answer_path"]) == 5


def test_no_state_level_term_survives_its_element_being_dropped():
    """The hoisting signature: a term computed once per STATE escapes a filter that runs per element.

    It is a silent fault because hoisting looks like a correct optimisation, and it shows up as an
    element whose contribution persists after the element is removed. Checked by dropping each
    element of the programme in every state where it is given and requiring the answer to move;
    `for_state` removals are skipped, since an element not given cannot contribute.
    """
    survived = []
    for state in cl.ALL_STATES:
        given = rp.RECOMMENDED.for_state(state)
        theta = np.random.default_rng(1301).uniform(*cl.THETA_RANGE, 800)
        full = float(np.median(cl.local_failure(
            rp.RECOMMENDED, state, np.random.default_rng(3), 800, theta)))
        for el in given:
            if ag.LOCAL_COMPARTMENT not in ag.agent(el).compartments:
                continue
            bare = float(np.median(cl.local_failure(
                rp.RECOMMENDED, state, np.random.default_rng(3), 800, theta, drop=(el,))))
            if abs(full - bare) < 1e-12:
                # Two declared exceptions, both of which are the model being RIGHT. An intention to
                # take a margin changes nothing where no width is available, because the base is
                # read from the cut-through arm whatever the plan says; and where the exact
                # combination was MEASURED the anchor outranks any composition, so an element
                # outside the anchor cannot move it.
                if el == "planned_wide_excision" and state.margin == cl.NO_ROOM:
                    continue
                if cl._anchor_for(rp.RECOMMENDED.for_state(state), state.grade) is not None:
                    continue
                survived.append(f"{el} at {state.label()}")
    assert not survived, (
        "these elements act on the local compartment and the answer is identical without them, "
        f"which is what a term hoisted above the element filter looks like: {survived}")


def test_age_is_not_used_to_decide_what_is_worth_doing():
    """Wes: age is not a factor in the search from the start. Two uses look alike; one is barred.

    Allowed: using age to work out which of a measured cohort's deaths were from something else,
    which is what the life table is for and without which every death in the comparator series
    would be charged to the tumour. Barred: letting the resulting ceiling decide what is worth
    doing. The one decision here that rested on the barred form is withdrawn and stands on its two
    non-age reasons.
    """
    assert "BARRED" in sv.AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH
    assert "ALLOWED" in sv.AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH
    assert "therapy cannot kill the patient" in sv.AGE_IS_NOT_A_FACTOR_IN_THE_SEARCH
    assert "withdrawn" in sv.WHAT_THIS_STRUCK
    # the surviving reasons must be the ones that mention no lifespan
    for reason in ("0.327 against 0.330", "ZERO events in TEN dogs", "all twelve states"):
        assert reason in sv.WHAT_THIS_STRUCK, f"the surviving reason {reason!r} is not recorded"
    # and the element really is still out
    assert "light_heat_and_local_drug" not in rp.RECOMMENDED.elements
    # the barred quantity is still computed, for reporting a consequence
    assert callable(sv.what_a_cure_is_worth)


def test_the_current_answer_does_not_certify_its_own_position_by_a_count():
    """A block that says which entry it is, by a number nobody recomputes, drifts silently.

    This file's current answer read "FIFTH entry" while the file held 54 numbered findings. No test
    anywhere can fail on that, which is why it is checked here rather than assumed.
    """
    doc = pathlib.Path(__file__).resolve().parents[1] / "docs" / "SOFT_TISSUE_STATUS.md"
    text = doc.read_text()
    answer = text.split("\n---\n")[0]
    for ordinal in ("FIRST entry", "SECOND entry", "THIRD entry", "FOURTH entry", "FIFTH entry",
                    "SIXTH entry", "SEVENTH entry"):
        assert ordinal not in answer, (
            f"the current answer certifies its own position as the {ordinal}, which nothing "
            f"recomputes; say the date instead")
    numbered = [int(m) for m in re.findall(r"^\*\*(\d+)\.", text, re.M)]
    assert numbered and max(numbered) >= 54, (
        "the numbered findings should only grow; a drop means a section was overwritten")


def test_an_unmeasured_harm_rate_is_priced_by_the_standing_rule_and_not_by_its_absence():
    """The one open decision, answered under the project's own rule for an unmeasured rate.

    The standing instruction: never swept flat, derived from a measured full-dose rate where one
    exists, otherwise the drug class at its maximum tolerated dose labelled a class assumption. Two
    of the three defensible pricings reject the element; only its own zero-of-ten admits it.
    """
    state = cl.State("I", cl.INTACT, cl.ROOM_FOR_A_MARGIN)
    with_it = dataclasses.replace(
        rp.RECOMMENDED, elements=rp.RECOMMENDED.elements + ("light_heat_and_local_drug",))
    els = with_it.for_state(state)
    real = ev.FIGURES["light_heat_severe_wound_event"]
    verdicts = {}
    for label, kw in (("own zero of ten", dict(k=0, n=10)),
                      ("comparable method", dict(k=3, n=22)),
                      ("class at MTD", dict(k=tx.CLASS_ANCHOR_K, n=tx.CLASS_ANCHOR_N))):
        ev.FIGURES["light_heat_severe_wound_event"] = dataclasses.replace(real, **kw)
        try:
            verdicts[label] = tx.passes(tx.Course(els, {}), np.random.default_rng(7), 3000)
        finally:
            ev.FIGURES["light_heat_severe_wound_event"] = real
    assert verdicts["own zero of ten"]["passes"], "only its own zero count admits it"
    assert not verdicts["comparable method"]["passes"]
    assert not verdicts["class at MTD"]["passes"], (
        "under the standing rule for an unmeasured rate it fails the gate, which is why the "
        "exclusion is no longer a preference")
    assert verdicts["class at MTD"]["worst_load"] > tx.BUDGET * 1.2
    assert "light_heat_and_local_drug" not in rp.RECOMMENDED.elements
