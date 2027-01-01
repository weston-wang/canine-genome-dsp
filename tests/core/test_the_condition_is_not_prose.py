"""A condition a charge is named for must be a component of the protocol, not a sentence about one.

THE TEST: turn the condition off and check a verdict MOVES. If nothing moves, the condition is prose.
Guarded in a SUBPROCESS, because a value captured at import cannot be moved in process -- an in-process
guard would test nothing, which is the defect itself.
"""

from __future__ import annotations

import pathlib
import subprocess
import sys

_SRC = str(pathlib.Path(__file__).resolve().parents[2] / "src")

_FLIP = """
import sys
sys.path.insert(0, {src!r})
from canine_dsp.core import the_verdicts_as_theorems as thm
thm.LENS_CONSTRAINT_SHARE_ADOPTED = {share!r}
r = thm.the_ocular_charge_as_a_verdict()
print(r["the_lens_clears_tolerance"], r["the_ocular_charge"], r["lens_gy"])
"""


def _run(share: float) -> tuple[str, str, str]:
    out = subprocess.run(
        [sys.executable, "-c", _FLIP.format(src=_SRC, share=share)],
        capture_output=True, text=True, timeout=300, check=True)
    return tuple(out.stdout.strip().split())


def test_turning_the_lens_constraint_off_moves_a_verdict():
    """Run in a fresh interpreter each way, so the constant is read rather than frozen."""
    adopted_clears, adopted_charge, adopted_gy = _run(0.05)
    dropped_clears, dropped_charge, dropped_gy = _run(1.00)

    assert adopted_clears == "True" and dropped_clears == "False", (
        "the lens must clear tolerance under the adopted constraint and fail without it, or the "
        "constraint changes nothing and is prose"
    )
    assert float(adopted_charge) == 0.0 < float(dropped_charge), (
        "the charge must move from zero to a real number when the constraint is dropped"
    )
    assert float(dropped_gy) > float(adopted_gy) * 10


def test_the_constraint_is_not_read_as_a_frozen_default_argument():
    """A default argument naming a module constant is frozen at definition time and cannot be moved."""
    import inspect

    from canine_dsp.core import the_verdicts_as_theorems as thm

    sig = inspect.signature(thm.the_ocular_charge_as_a_verdict)
    assert sig.parameters["share"].default is None, (
        "the share must default to None and be read inside the function, never bound at definition"
    )


def test_no_memoised_verdict_hides_the_model_it_reads():
    """A cache keyed on the arguments but not on the module tables a function reads will lie to exactly
    the test written to catch it."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.no_memoised_verdict_hides_the_model_it_reads()
    assert r["offenders"] == [], f"memoisation found in the computation path: {r['offenders']}"
    assert r["files_in_the_computation_path"] > 50
    assert len(r["markers_searched"]) >= 5
    assert "PARTIAL KEY" in r["THE_RULE_IF_ONE_IS_EVER_ADDED"].upper()
