"""No gate on a test, and every harm filed to the organ it injured."""

from canine_dsp import hsa_no_gates as g
from canine_dsp import hsa_optimize as opt


def test_the_gate_is_replaced_by_the_measured_distribution_not_removed_silently():
    r = g.gate_replaced_by_a_sweep()
    # the sweep reproduces the analytic share, so the prior really is the measured one
    assert abs(r["share_of_dogs_the_gate_would_let_through"] - r["analytic_check"]) < 0.01
    # verdict reported BOTH ways, which is what the standing rule asks for
    assert set(r["verdict_both_ways"]) >= {"ungated", "gated"}
    assert r["verdict_both_ways"]["ungated"] == 1.0
    assert r["verdict_both_ways"]["gated"] == 1.0
    assert r["dominant_unknown"]


def test_the_gate_would_have_been_the_wrong_policy_even_if_it_mattered():
    r = g.gate_replaced_by_a_sweep()
    gated = r["vaccine_effect_retained_under_the_gate"]
    ungated = r["vaccine_effect_retained_if_everyone_is_dosed_after_the_block"]
    assert ungated["mean"] > gated * 5          # dosing everyone keeps far more effect
    assert ungated["10th_percentile"] > 0.8     # even at the bad tail
    assert gated < 0.2                          # the gate admits very few dogs


def test_only_mechanism_named_axes_were_misfiled():
    misfiled = [a for a in g.AXIS_AUDIT if not a["is_that_an_organ"]]
    ok = [a for a in g.AXIS_AUDIT if a["is_that_an_organ"]]
    assert len(misfiled) == 3 and len(ok) == 2
    for a in misfiled:
        assert "MISFILED" in a["finding"] or "CATEGORY ERROR" in a["finding"]
    for a in ok:
        assert "CORRECTLY FILED" in a["finding"]


def test_neither_refiling_prior_is_swept_flat_and_each_states_a_direction():
    for k in ("checkpoint_share_that_is_a_marrow_event",
              "activator_share_that_is_a_marrow_event"):
        p = g.REFILING_PRIORS[k]
        assert p["prior"].startswith("Beta")
        assert p["anchor"] and p["direction"]
    assert "SKEWED LOW" in g.REFILING_PRIORS["activator_share_that_is_a_marrow_event"]["prior"]
    assert "flat" in g.REFILING_PRIORS["activator_share_that_is_a_marrow_event"]["direction"]


def test_refiling_conserves_load_rather_than_inventing_it():
    r = g.refile_by_injured_organ()
    # the axes of cause must LOSE what marrow gains
    assert r["immune_axis_after"]["median"] < 0.283
    assert r["inflammation_axis_after"]["median"] < 0.228
    assert r["marrow_axis_after"]["median"] > 0.33
    assert "CONSERVES LOAD" in g.REFILING_PRIORS["conservation"]


def test_refiling_breaks_the_recorded_table_and_the_programme_pays_in_dose():
    r = g.refile_by_injured_organ()
    assert r["share_of_the_prior_where_marrow_still_fits_the_budget"] == 0.0
    a = r["how_the_programme_absorbs_it"]
    assert a["marrow_budget_left_for_the_drugs"] < opt.BUDGET
    assert a["closing_agent_dose"] < 0.43
    assert a["margin"] > 0                     # survivable, and still shrinking
    # and it must say it replaces rather than stacks with the earlier correction
    assert "REPLACES" in r["supersedes_not_stacks"]


def test_the_trend_across_the_three_corrections_is_recorded():
    t = g.refile_by_injured_organ()["the_trend_that_is_the_real_finding"]
    for v in ("0.330", "0.218", "0.183"):
        assert v in t


def test_the_search_for_other_gates_is_recorded_as_searched():
    assert "Searched this line" in g.NO_OTHER_GATES
    assert "only decision gate" in g.NO_OTHER_GATES

# =============================================================================================
# THE GUARD (2026-12-31). A prose section can retire a gate while the code keeps the gated
# label: that is what happened here, and what hsa_no_gates.
# THE_SWEEP_FOUND_THE_GATE_AND_LEFT_THE_RECORDS_STATING_IT records. These tests fail if any
# gated wording comes back, so the next pass cannot rely on having read the prose.
# =============================================================================================

import pathlib
import re
import sys

SRC = pathlib.Path(__file__).resolve().parents[1] / "src" / "canine_dsp"

# Wording that defers a decision, or an answer, to a test being run.
FORBIDDEN = re.compile(
    r"gate dosing|gate for when|as the gate for|one assay (now )?serves|"
    r"conditional on (a|an|the) (assay|test|stain|scan|biopsy|immunostain)|"
    r"would settle it|decidable once|awaiting a (test|result|assay)|"
    r"pending a (test|result|assay)|only if (it is )?(stained|assayed|sequenced)",
    re.IGNORECASE,
)

# A match is allowed only where the record says, in the same breath, that the wording is retired.
WITHDRAWAL = re.compile(
    r"WITHDRAWN|SUPERSEDED|withdrawn|superseded|used to (read|say|end|add|call)|"
    r"NOT gated|not a decision gate|RESTATED|NOT LOAD-BEARING|stood here until",
)

# This module is where the gate's history is written down, so it names the wording on purpose.
# "gated on" is only an offence when what it gates on is a TEST. Gating a construct on the
# toxicity budget, or on a computed constraint, is the model doing its job.
GATED_ON = re.compile(r"gated on\s+(?!toxicity|the toxicity|cumulative|the whole-course|the budget)"
                      r"(?P<what>[\w\s'\-]{0,60})", re.IGNORECASE)
GATES_A_TEST = re.compile(
    r"assay|cytotoxicity|stain|biopsy|scan|imag|sequenc|test|measurement|recovered|PBMC|flow",
    re.IGNORECASE,
)

HISTORY_MODULE = "hsa_no_gates.py"
WINDOW = 8  # lines either side: a withdrawal marker has to sit inside the same record


def _offences() -> list[str]:
    out = []
    for path in sorted(SRC.glob("hsa_*.py")):
        if path.name == HISTORY_MODULE:
            continue
        lines = path.read_text().splitlines()
        for i, line in enumerate(lines):
            hit = FORBIDDEN.search(line)
            if not hit:
                gated = GATED_ON.search(line)
                if not gated or not GATES_A_TEST.search(gated.group("what")):
                    continue
            near = "\n".join(lines[max(0, i - WINDOW):i + WINDOW + 1])
            if WITHDRAWAL.search(near):
                continue
            out.append(f"{path.name}:{i + 1}: {line.strip()}")
    return out


def test_no_gated_wording_survives_anywhere_in_the_line():
    offences = _offences()
    assert not offences, (
        "a decision or an answer is being deferred to a test. Replace it with the measured "
        "distribution of the quantity the test would read, and sweep it, as "
        "hsa_no_gates.gate_replaced_by_a_sweep does. If the wording is a record of something "
        "retired, say so in the same record.\n" + "\n".join(offences)
    )


def test_the_guard_would_actually_catch_a_returning_gate(tmp_path, monkeypatch):
    """A guard that cannot fail is not a guard (this line has shipped two of those)."""
    fake = tmp_path / "hsa_fake.py"
    fake.write_text('X = {"plan": "gate dosing on recovered PBMC cytotoxicity"}\n')
    monkeypatch.setattr(sys.modules[__name__], "SRC", tmp_path)
    assert _offences(), "the guard does not catch the exact wording it was written for"

    # the other two shapes that were actually found on this line
    for wording in ("gated on recovered effector function",
                    "a biopsy at day 21-28 would settle it"):
        fake.write_text(f'X = {{"plan": "{wording}"}}\n')
        assert _offences(), f"the guard does not catch {wording!r}"

    # and a gate on a computed constraint is not an offence
    fake.write_text('X = "a construct is gated on toxicity over the whole course"\n')
    assert not _offences(), "a gate on the toxicity budget is the model working, not an offence"


def test_the_guard_accepts_a_properly_withdrawn_record(tmp_path, monkeypatch):
    fake = tmp_path / "hsa_fake.py"
    fake.write_text(
        'X = {"plan": "this record used to read \'gate dosing on recovered PBMC cytotoxicity\'; "\n'
        '             "WITHDRAWN, the quantity is swept instead."}\n'
    )
    monkeypatch.setattr(sys.modules[__name__], "SRC", tmp_path)
    assert not _offences(), "a withdrawal record is being reported as an offence"


def test_the_eight_places_that_were_fixed_are_named_in_the_record():
    from canine_dsp import hsa_no_gates as ng

    rec = ng.THE_SWEEP_FOUND_THE_GATE_AND_LEFT_THE_RECORDS_STATING_IT
    for module in ("hsa_immune_timing", "hsa_alternative_approach", "hsa_open_item_closures",
                   "hsa_buildable", "hsa_parallel_pathway", "SPLEEN_STATUS.md"):
        assert module in rec["fixed_2026_12_31"], module
    assert "tests/test_hsa_no_gates.py" in rec["what_closes_it_for_good"]
