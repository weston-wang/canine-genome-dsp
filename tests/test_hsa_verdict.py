"""Computing a closure is not storing it: the report is read from the store, and the store is in
the audit's computation path."""
import ast
import copy
import pathlib

import pytest

import canine_dsp
from canine_dsp import hsa_net_survival as N
from canine_dsp import hsa_standard_audit as A
from canine_dsp import hsa_verdict as V

ROOT = pathlib.Path(canine_dsp.__file__).parent


@pytest.fixture(scope="module")
def line():
    return A.line_verdict()


def test_every_reported_figure_is_what_the_audit_computes(line):
    assert line["report_and_store_disagree_on"] == []


def test_the_comparison_fails_loudly_on_a_planted_disagreement(line):
    wrong = copy.deepcopy(line["verdict"])
    wrong["forward_brain"]["late_brain_injury_sensitised"] = 0.035      # the figure once left stale
    wrong["operations"]["heart_resection_given"]["fast"] = True
    found = V.disagreements(wrong)
    assert len(found) == 2 and all("reported" in f for f in found)
    missing = copy.deepcopy(line["verdict"])
    del missing["doxorubicin"]
    assert any("not computed" in f for f in V.disagreements(missing))


def _imports(name):
    tree = ast.parse((ROOT / f"{name}.py").read_text())
    out = set()
    for node in ast.walk(tree):                 # function-level imports count: they are callers
        if isinstance(node, ast.ImportFrom):
            out |= {a.name for a in node.names} | {(node.module or "").split(".")[-1]}
        elif isinstance(node, ast.Import):
            out |= {a.name.split(".")[-1] for a in node.names}
    return {m for m in out if (ROOT / f"{m}.py").exists()}


def test_every_module_the_report_cites_is_reachable_from_the_audit():
    seen, todo = set(), ["hsa_standard_audit"]
    while todo:
        m = todo.pop()
        if m not in seen:
            seen.add(m)
            todo += _imports(m)
    assert set(V.MODULES_THE_REPORT_CITES) <= seen, set(V.MODULES_THE_REPORT_CITES) - seen
    # and the guard bites: a module nothing imports is not reachable
    assert "hsa_senolytic" not in seen


def test_the_dropped_heart_operation_is_read_by_the_mortality_calculation():
    fast = V.programme("fast", True, False)["mortality_ledger_rows"]
    band = V.programme("band", True, False)["mortality_ledger_rows"]
    assert V.HEART_RESECTION not in fast and V.HEART_DRAIN in fast and V.HEART_RESECTION in band
    names = {r["agent"] for r in N.DEATH_RISKS}
    assert set(fast) | set(band) <= names            # every row the programme names exists
    # the charge moves BECAUSE the row left the programme, not because a constant was retyped
    assert V.treatment_death("fast", True, False) < V.treatment_death("band", True, False) - 0.08
    assert V.treatment_death("fast", False, False) < V.treatment_death("fast", False, True)
    with pytest.raises(KeyError):
        V.programme("middling", True, False)


def test_nothing_is_credited_to_an_agent_recorded_as_closing_nothing(line):
    for s in V.STRATA:
        assert V.programme(s, False, False)["credited_with_closure"] == {"doxorubicin": 0,
                                                                         "spleen removal": 0}
    assert line["verdict"]["operations"]["spleen_removal_moves_a_tumour_verdict"] is False
    a, b = line["verdict"]["doxorubicin"]["band_with_and_without_its_slowing"]
    assert a > b            # not inert, and still zero toward closure: a slowing earns nothing
