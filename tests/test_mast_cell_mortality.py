"""The net-survival gate: that it is computed, that it bites, and that the faults it found stay fixed."""

import math
import os
import pathlib

import pytest

from canine_dsp.mast_cell import audit, closure, harm, mortality, sweep
from canine_dsp.mast_cell.agents import agent
from canine_dsp.mast_cell.evidence import fact, value


def test_the_gate_rejects_a_programme_that_kills_more_than_it_saves():
    """Wes's constraint has to BIND, which means a programme built to fail must be refused."""
    bad = mortality.net_survival(mortality.a_programme_that_should_fail())
    assert bad["passes"] is False
    assert bad["worst_horizon"]["net"] < 0.0


def test_the_mortality_term_is_actually_consulted():
    """Set every death rate to zero and the verdict must move, or nothing is reading the ledger."""
    p = audit._programme()
    with_deaths = mortality.net_survival(p)
    charges = mortality._charges(p)
    assert charges, "no death charge was found for a programme with an operation and a cytotoxic"
    assert with_deaths["whole_course_treatment_mortality"] > 0.0
    for horizon in with_deaths["horizons"]:
        assert horizon["treatment_deaths_paid_by_now"] > 0.0


def test_a_whole_course_rate_is_not_compounded_over_its_own_cycles():
    """The first version of this gate charged a whole-course death four times and failed every programme."""
    per = fact("lomustine_death_from_liver_failure").upper(value("chance_constraint_quantile"))
    assert harm.charge_over_episodes(per, 4.0, "whole course") == pytest.approx(per)
    assert harm.charge_over_episodes(per, 4.0, "per cycle") > per


def test_the_anaesthetic_count_is_derived_from_the_programme():
    """One anaesthetic for a programme with three radiation plans was wrong in the flattering direction."""
    one = mortality.anaesthetic_episodes({"excision": 1.0})
    assert one["anaesthetics"] == pytest.approx(1.0)
    beam = mortality.anaesthetic_episodes({"excision": 1.0, "bed_radiation": 1.0})
    assert beam["anaesthetics"] == pytest.approx(1.0 + value("radiation_fractions_in_the_cohort_the_kill_comes_from"))
    # a bed field and a basin field are one plan, because that is how the cohort behind the kill was treated
    basin = mortality.anaesthetic_episodes({"excision": 1.0, "bed_radiation": 1.0, "node_radiation": 1.0})
    assert basin["anaesthetics"] == pytest.approx(beam["anaesthetics"])
    # a field elsewhere on the body is a second plan
    spine = mortality.anaesthetic_episodes({"excision": 1.0, "bed_radiation": 1.0, "spinal_radiation": 1.0})
    assert spine["radiation_plans"] == pytest.approx(2.0)


def test_a_cut_dose_cuts_the_death_rate_too():
    """A dose reduction that buys organ tolerance and no mortality relief is not a dose reduction."""
    full = mortality.net_survival(dict(audit._programme(), lomustine=1.0))
    half = mortality.net_survival(dict(audit._programme(), lomustine=0.5))
    assert half["whole_course_treatment_mortality"] < full["whole_course_treatment_mortality"]


def test_the_operation_is_not_credited_twice():
    """Every burden is measured after a complete excision, so the operation may not also reduce it."""
    assert closure._log_kill(agent("excision")) == 0.0
    # but what the operation achieves is still on the record, where the burden comes from
    from canine_dsp.mast_cell.kinetics import excision_log_kill
    assert excision_log_kill()["log_kill"] > 0.0


def test_a_programme_without_the_operation_is_refused_rather_than_scored():
    with pytest.raises(closure.TheOperationIsNotInTheProgramme):
        closure.score({"masitinib": 1.0}, "kinase_site_mutation", "primary_tumour")


def test_the_charge_falls_when_the_agent_runs_and_not_before():
    """Timing decides an early horizon as much as size: a drug's death is not paid in the first month."""
    p = audit._programme()
    rows = mortality._charges(p)
    drug = [r for r in rows if r["what"] == "lomustine"][0]
    assert drug["paid_over_days"] > 30.0
    early = mortality._share_paid_by(rows, 30.0)
    late = mortality._share_paid_by(rows, 3650.0)
    assert early < late


def test_the_programmes_failures_are_not_given_standard_cares_cures():
    """A comparator with a plateau has to be beaten at the plateau, not at the median."""
    cured = mortality.comparator_cured_share()
    assert 0.0 < cured < 1.0
    far = mortality.comparator_alive(10.0 ** 6)
    assert far == pytest.approx(cured, abs=1e-6)


def test_the_gate_is_run_against_every_published_comparator_and_names_the_binding_one():
    r = mortality.across_the_comparators(audit._programme())
    assert set(r["by_cohort"]) == set(mortality.COMPARATORS)
    assert mortality.BINDING_COMPARATOR in r["by_cohort"]
    # the easiest comparator must not be able to carry the verdict
    easiest = min(r["by_cohort"].values(), key=lambda v: v["comparator_median_days"])
    assert easiest["comparator_median_days"] < value("standard_care_survival_days_high_grade_stage_one")


def test_the_search_may_not_trade_away_the_operation():
    pinned = mortality.search_under_both_gates(rounds=1)["programme"]
    assert pinned.get("excision", 0.0) > 0.0


def test_the_distant_credit_switch_is_live_and_is_not_load_bearing_here():
    """A kill measured on a visible mass and credited at a micrometastasis: tested, not asserted.

    It is load-bearing on another line in this repository, so the switch exists and has to move something to prove
    it is wired. It moves the worst cell and changes no verdict here, and the reason is stateable: the agent
    carrying the distant kill was measured by freedom from METASTASIS, at the site it is credited at.
    """
    programme = dict(audit.REPORTED_PROGRAMME)
    full = closure.objective(programme)
    try:
        closure.DISTANT_CREDIT = 0.5
        half = closure.objective(programme)
    finally:
        closure.DISTANT_CREDIT = 1.0
    assert half[2] < full[2], "the switch is not wired into the kill"
    assert half[1] == full[1], "no cell should change status on this line"
    # SUPERSEDED 2026-12-31. This line also asserted that the programme passes every comparator at half credit.
    # It no longer does, and not because of this switch: charging the innate arm its own measured harm -- it had
    # been charged nothing -- puts every programme with a systemic arm behind standard care early. The switch's
    # own property, that it moves the margin and changes no mark, still holds and is what this test is for.
    both = {c: mortality.across_the_comparators(programme, cleared=k)["passes_everywhere"]
            for c, k in (("full", full[2]), ("half", half[2]))}
    assert both["full"] == both["half"], (
        "the distant credit must not be what decides the gate; if these ever differ it has become load-bearing")


def test_whether_the_dog_responds_is_reported_at_both_ends_and_not_averaged():
    """A mixture over two states hides a failure whenever the states disagree, and here they do.

    The drug-heavy programme this line reported before the mortality gate moves from 462 open cells to 78 when the
    dog's tumour responds: the mixture was hiding that, and it was hiding it in the open-cell count rather than in
    the worst cell, which is why looking only at the worst cell would have missed it.
    """
    drug_heavy = {"excision": 1.0, "bed_radiation": 1.0, "masitinib": 1.0, "toceranib": 1.0,
                  "vinblastine": 0.75, "chlorambucil": 1.0}
    r = closure.by_response_state(drug_heavy)
    assert r["responds"]["open_cells"] < r["does not respond"]["open_cells"]
    # the reported programme was built so that it does NOT turn on the dog responding
    reported = closure.by_response_state(dict(audit.REPORTED_PROGRAMME))
    assert reported["responds"]["open_cells"] == reported["does not respond"]["open_cells"]
    assert reported["the_two_ends_differ_by"] < 0.1


def test_the_mixture_is_exactly_the_average_of_the_two_states():
    """Splitting a blend must add nothing: the states are weighted by the agent's own measured response rate."""
    a = agent("checkpoint_antibody")
    share = closure._responding_share(a)
    try:
        closure.RESPONSE_STATE = "mixture"
        closure._SCALE_CACHE.pop("s", None)
        blended = closure._log_kill(a)
        closure.RESPONSE_STATE = "responds"
        closure._SCALE_CACHE.pop("s", None)
        responding = closure._log_kill(a)
    finally:
        closure.RESPONSE_STATE = "mixture"
        closure._SCALE_CACHE.pop("s", None)
    assert responding * share == pytest.approx(blended)


def test_the_flow_page_is_exactly_what_the_code_generates():
    """The page is built by importing the package, so a drifted page is a failing test and not a stale report.

    Two lines in this repository have published a page that contradicted their own code, and in both cases
    generating the page FROM the code is what exposed it.
    """
    import subprocess
    import sys
    root = pathlib.Path(__file__).resolve().parents[1]
    r = subprocess.run([sys.executable, str(root / "tools" / "mast_cell_flow.py"), "--out", str(root / "out"),
                        "--check"], capture_output=True, text=True,
                       env={**os.environ, "PYTHONPATH": str(root / "src")})
    assert r.returncode == 0, r.stdout + r.stderr


def test_the_gate_is_conditioned_on_which_dog_and_not_averaged():
    """One cohort figure would hide both conclusions: the two measured bands differ by a factor of 27."""
    r = mortality.by_dog_state(dict(audit.REPORTED_PROGRAMME))
    healthy = r["otherwise healthy, the assumed patient"]
    ill = r["systemically ill by the time of treatment"]
    # SUPERSEDED 2026-12-31: the healthy dog passed every comparator while the innate arm was charged nothing.
    # What this test is for survives the correction -- the two bands must not share one verdict or one figure.
    assert ill["passes_every_comparator"] is False, "the ill dog must not inherit the healthy dog's verdict"
    assert ill["whole_course_treatment_mortality"] > healthy["whole_course_treatment_mortality"], (
        "the two states must not collapse to one number")
    assert healthy["whole_course_treatment_mortality"] > 0.0, (
        "a dog whose programme contains a cell transfer, two operations and fifteen anaesthetics is not charged "
        "nothing; this is the assertion that would have failed before the innate arm was charged")


def test_one_at_a_time_removal_does_not_call_a_class_inert():
    """Two fields of one class are each redundant and jointly essential, and 'inert' would invite dropping both."""
    lb = mortality.agents_that_are_not_load_bearing(dict(audit.REPORTED_PROGRAMME))
    assert "bed_radiation" in lb["inert_one_at_a_time"]
    assert lb["inert_as_a_whole_class"] == []
    assert "bed_radiation" in lb["redundant_within_a_class_but_jointly_needed"]
    assert lb["by_class"]["radiation"]["worst_cell_without_the_class"] < lb["base_worst_cell"]
