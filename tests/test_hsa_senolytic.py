import ast
import inspect

import numpy as np

from canine_dsp import hsa_senolytic as Z


def test_no_rate_from_this_axis_enters_the_catalogue_or_the_matrix():
    import canine_dsp
    import pathlib
    root = pathlib.Path(canine_dsp.__file__).parent
    for f in root.glob("hsa_*.py"):
        if f.name in ("hsa_senolytic.py",):
            continue
        tree = ast.parse(f.read_text())
        mods = {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
        names = {a.name for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) for a in n.names}
        assert "hsa_senolytic" not in names and not any("hsa_senolytic" in (m or "") for m in mods), f.name


def test_per_cycle_depth_is_capped_by_the_arrested_share():
    assert float(Z.logs_per_cycle(0.5, 1.0)) < 0.31          # half arrested: never above 0.3 logs
    assert float(Z.logs_per_cycle(0.0, 0.95)) == 0.0          # nothing arrested, nothing killed


def test_in_hand_agent_fails_the_marrow_gate_as_it_stands():
    c = Z.cycles_the_marrow_budget_allows(n=50_000)
    assert c["limit_now_0.183"]["median_cycles"] == 0
    assert c["limit_now_0.183"]["share_of_prior_with_zero"] > 0.9


def test_neither_track_closes_a_stratum_and_the_tracks_stay_separate():
    d = Z.depth(n=50_000)
    fw = d["FORWARD: a platelet-sparing BCL-xL degrader, all five cycles"]
    ih = d["IN HAND: navitoclax, at the marrow limit as it stands"]
    assert ih["median_logs"] == 0.0
    assert fw["share_of_prior_closing_the_slow_stratum"] == 0.0
    assert fw["share_of_prior_closing_the_band"] < 0.05
    assert d["dominant_unknown"]["senescent_share"] > d["dominant_unknown"]["senolytic_kill"]


def test_the_brake_is_not_treated_as_senescence():
    assert Z.BRAKE_SENESCENT_SHARE[1] <= 0.2
    assert "not senescence" in inspect.getsource(Z).lower() or "NO" in Z.__doc__


def test_p53_stratum_moves_depth_not_verdict():
    b = Z.by_p53_stratum(n=50_000)
    assert b["p53 intact"]["median_logs"] > b["p53 lost"]["median_logs"]
    for s in ("p53 intact", "p53 lost"):
        assert b[s]["share_of_prior_closing_the_slow_stratum"] == 0.0
        assert b[s]["share_of_prior_closing_the_band"] < 0.1


def test_the_unread_paper_is_named_as_unread():
    assert "ABSTRACT ONLY" in Z.WHOLE_PAPER_CHECK["Wang 2024 (PMID 38570028)"]
    assert Z.PARENT_STATE_CHECK["does_any_figure_here_rest_on_the_parent_state"].startswith("NO")


def test_low_dose_inducer_does_not_close_the_band():
    d = Z.low_dose_inducer(n=6000)
    assert d["median_logs"] < 3.0
    assert d["share_of_prior_closing_the_band"] < 0.1
    assert d["share_of_prior_closing_the_slow_stratum"] < 0.01


def test_splitting_the_dose_loses_depth_because_the_curve_is_convex():
    assert 2 * float(Z.logs_per_cycle(0.35, 0.8)) < float(Z.logs_per_cycle(0.70, 0.8))


def test_measured_kill_of_senescent_cells_and_p53_general_form():
    k = Z.kill_of_senescent_implied()
    assert 0.74 < min(k.values()) and max(k.values()) < 0.91
    assert "GRADED" in Z.P53_IN_GENERAL_FORM
