"""Group kill inputs by input name, never by agent name. From the oral line."""

import ast
import pathlib

from canine_dsp.core import adjuvant_route as ar
from canine_dsp.core import log_kill as lk
from canine_dsp.core import one_measurement_one_rate as om


def test_no_measurement_is_charged_twice():
    r = om.audit()
    assert r["clean"], (
        "two agents reading one measurement add that measurement twice:\n  "
        + "\n  ".join(f"{m}: {a}" for m, a in r["DOUBLE_CHARGED_MEASUREMENTS"].items()))
    assert len(r["rates_entering_a_margin_sum"]) == 3


def test_the_two_agents_pointed_at_one_effector_are_named_and_uncredited():
    """Three agents point at two immune effectors and none is credited; that is the only reason the
    sum is clean, and two of them act on the macrophage in OPPOSITE directions."""
    r = om.audit()
    shared = r["effectors_with_more_than_one_agent_pointed_at_them"]
    assert "the macrophage" in shared and len(shared["the macrophage"]) == 2
    for rate in om.CREDITED:
        if "relieving a brake" in rate.effector or "DEPLETES" in rate.effector:
            assert not rate.enters_the_sum, (
                f"{rate.agent} acts through a shared effector and must not add a rate of its own "
                "until the composition rule is written")
    assert "OPPOSITE directions" in r["WHERE_THIS_LINE_IS_EXPOSED"]


def test_a_time_derived_rate_is_judged_at_its_ceiling_not_its_median():
    """From the oral line: the cap is the ceiling of its own ratio."""
    r = lk.a_time_derived_rate_is_capped_at_its_own_CEILING()
    assert r["ratio_of_its_CEILING_to_the_bar"] < 1.0
    assert r["a_stall_explains_the_whole_band"], (
        "a ceiling below the bar means a stall explains the band at every point, not just its "
        "median, so this estimator cannot establish shrinkage anywhere in its range")
    assert not r["the_gain_outlasts_the_dosing_period"]
    assert "not time-derived" in r["verdict"], (
        "the credited rate must be the shrinkage-derived one, which this finding does not touch")


def test_the_row_the_beam_cannot_reach_is_scored_rather_than_assumed():
    """A systemic route beats a stronger local one whenever the question is adjuvant (mammary)."""
    m = ar.margins_without_the_beam()
    assert m["1x"]["distant parenchymal deposit"] < 0 < \
        m["1x"]["leptomeninges and fluid"], (
        "the bolus is not aimed and the beam is; that difference has to show in the margins")
    row = ar.the_row_the_enumeration_was_missing()
    assert not row["holds_without_help"]
    assert row["arrest_fraction_needed"] < 0.21, (
        "this row is the EASIEST of the three needing the arrest term, not the hardest")
    assert "CLEAR" in row["WHAT_THIS_ROW_CANNOT_DO"]


def test_the_holding_layer_and_the_clearing_layer_score_the_same_agents():
    """TWO CALCULATIONS CONTAINED DIFFERENT AGENTS (spleen): its margin layer carried an epigenetic
    inhibitor and a radioligand that the simulation producing its headline carried neither of, so
    removing an agent left the margin unchanged while clearance fell to zero.

    Checked structurally: the clearing arithmetic here must consume a margin it was GIVEN, never
    recompute one from an agent set of its own.
    """
    src = pathlib.Path(lk.__file__).read_text()
    tree = ast.parse(src)
    for fn in ("logs_removed", "days_to_clear"):
        node = next(n for n in ast.walk(tree)
                    if isinstance(n, ast.FunctionDef) and n.name == fn)
        names = {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}
        assert not (names & {"pulsed", "pm", "rb", "cat"}), (
            f"{fn} must take a margin as an argument, not assemble one from agents, or the holding "
            "and clearing layers can drift apart agent by agent")
    assert "margin" in {a.arg for a in next(
        n for n in ast.walk(tree)
        if isinstance(n, ast.FunctionDef) and n.name == "logs_removed").args.args}


def test_the_evidence_split_is_three_ways_and_the_response_rate_is_defended_structurally():
    """Corrected from two kinds (soft tissue line): a share of dogs whose mass shrank is not a share
    free of recurrence, so RESPONSE-derived evidence carries no depth on its own."""
    assert set(lk.THREE_KINDS_OF_EVIDENCE) == {
        "TIME_DERIVED", "RESPONSE_DERIVED", "CONCENTRATION_AGAINST_POTENCY"}
    assert "NOT LICENSED TO CARRY A DEPTH" in lk.THREE_KINDS_OF_EVIDENCE["RESPONSE_DERIVED"]
    r = lk.how_the_standard_drug_s_rate_is_actually_derived()
    assert "ONLY as the per-dog probability" in r["what_the_share_is_used_for"], (
        "the share must never be multiplied into a rate")
    assert "FLOOR" in r["what_carries_the_depth"]
    assert "never license a CLEARED SITE" in r["what_the_objection_does_establish_here"]


def test_the_metabolic_candidate_is_classified_before_anything_is_credited_to_it():
    c = lk.classify_the_metabolic_candidate()
    assert c["kind_its_strength_would_come_from"].startswith("CONCENTRATION_AGAINST_POTENCY")
    assert "still_not_credited" in "".join(c)


def test_the_organ_budget_cap_is_one_serious_event_in_three_and_not_one_in_two():
    """From the lymph node line, which found its cap coded at 50% against the standing instruction of
    ONE SERIOUS EVENT IN THREE -- the more generous of the two, sitting under every margin.

    Every load here is its trial's measured rate divided by this cap, so the constant is checked
    rather than trusted, and a change to it fails this test instead of quietly loosening the gate.
    """
    from canine_dsp.core import survivable as svv

    assert svv.TOLERABLE_EVENT_RATE == 1 / 3, (
        "the project's standing instruction is one serious event in three; a cap of 0.5 would make "
        "every load on this line about 29% smaller than it should be")
    #: A measured rate exactly at the cap must spend the whole axis, which is what makes the two
    #: values distinguishable at all.
    assert abs(svv.load_from_rate(1 / 3) - 1.0) < 1e-12
    assert svv.load_from_rate(1 / 3) > svv.load_from_rate(0.25)


def test_the_stale_gate_is_named_and_the_live_one_charges_the_credited_agents():
    """RE-READ EVERY GATE AGAINST THE FINAL PROGRAMME SET (blood line)."""
    from canine_dsp.core import re_read_the_gate as rg

    r = rg.the_stale_gate()
    assert r["missing_from_survivable_LOADS_entirely"], (
        "if this ever empties, the note in this module is out of date and must be rewritten")
    assert r["rows_charged_by_the_old_gate"] < r["rows_charged_when_the_credited_agents_are_added"]
    assert set(r["organs_the_old_gate_cannot_see_at_all"]) == {"Organ.CNS_LOCAL", "Organ.SEIZURE"}
    live = rg.the_live_gates_charge_everything()
    assert live["buildable"]["appends_the_proteasome_inhibitor"]
    assert live["buildable"]["appends_low_dose_lomustine"], (
        "the survivable share of the programme of record must be computed over the complete set")


def test_an_absent_organ_raises_rather_than_passing_the_budget():
    """A gate that treats a missing key as 'the budget holds' is a no-op waiting to happen."""
    import pytest

    from canine_dsp.core import re_read_the_gate as rg
    from canine_dsp.core.survivable import Organ

    rg.an_absent_organ_must_not_pass({Organ.MARROW: 0.4}, {Organ.MARROW})
    with pytest.raises(KeyError):
        rg.an_absent_organ_must_not_pass({Organ.MARROW: 0.4}, {Organ.MARROW, Organ.HEPATIC})
