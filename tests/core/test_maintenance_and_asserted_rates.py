"""Maintenance as an axis, and which asserted rates actually reach a reported number."""

import ast
import pathlib

import canine_dsp
from canine_dsp.core import maintenance_and_asserted_rates as mr


def test_maintenance_fails_the_readout_rule_and_moves_no_count():
    r = mr.maintenance_both_ways()
    assert r["contribution_under_the_CELLS_LOST_reading"] == 0.0
    assert r["rows_the_count_moves_by"] == 0
    assert "anti-angiogenic" in r["credited_mechanisms"]
    assert "survival time" in r["canine_outcome_readout"]
    assert "fails twice over" in r["verdict"]


def test_the_budget_refuses_a_year_of_daily_exposure():
    """Where the missing course-length dimension stops being harmless: maintenance is precisely the
    proposal it cannot price."""
    r = mr.maintenance_both_ways()
    assert not r["a_year_of_daily_exposure_is_priceable"]
    assert "no exposure dimension" in r["the_budget_s_refusal"]


def test_no_catalogue_potency_reaches_the_path_every_count_runs_through():
    """Structural, not a claim: site_kill is read for which modules it actually consults, because
    upgrading a rate nothing reads changes nothing."""
    src = (pathlib.Path(canine_dsp.__file__).parent / "core" / "sites.py").read_text()
    tree = ast.parse(src)
    fn = next(n for n in ast.walk(tree)
              if isinstance(n, ast.FunctionDef) and n.name == "site_kill")
    imported = {a.name for n in ast.walk(fn) if isinstance(n, ast.ImportFrom) for a in n.names}
    assert {"potency_model", "pulsed_kill", "reachability"} <= imported
    # the catalogue is imported at module level for the GROWTH BAR, never for a potency
    body = ast.get_source_segment(src, fn)
    assert "cat." not in body, (
        "a catalogue potency has entered the path every reported count runs through; the fifteen "
        "uncited potencies must stay in the search and ledger layers, which publish no closure")
    assert mr.which_rates_reach_a_reported_number()[
        "catalogue_potencies_reaching_a_reported_count"] == 0


def test_the_one_upgrade_that_would_matter_cannot_be_made_on_the_evidence():
    r = mr.which_rates_reach_a_reported_number()
    assert "CANNOT HAVE A CELLS-LOST MODEL" in r["the_one_upgrade_that_would_matter"]
    assert r["does_the_three_point_four_per_cent_gap_survive"]
