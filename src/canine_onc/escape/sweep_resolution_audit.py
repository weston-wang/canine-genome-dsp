"""Does any route verdict rest on a sweep that could hide a failing band?

Reports 072-082 produced nine resolution catches: Monte Carlo cells that read unanimous at a
few hundred or a few thousand draws and were not unanimous at 20,000, or at a second seed.
Since report 072 this package has carried a standing worry, written into
``combination_closure_search``: *"``escape.robustness.sweep`` still applies neither rule"* --
neither the ten-fold re-check, nor the 20,000-draw floor, nor multiple seeds. That sweep is
what decides the actual route verdicts, so if the worry were right the ledger itself would be
under-resolved.

**The worry was unfounded, and this module proves it rather than asserting it.**

``robustness.sweep`` differs from the flux sweeps in two ways that matter:

1. it samples **one** parameter, not twelve jointly, so there is no high-dimensional corner of
   small measure to miss; and
2. it **always evaluates both endpoints**, so a verdict that flips only at an extreme cannot be
   missed by sampling luck.

Together those make the verdict exact -- for any *n*, for any seed -- whenever the decision
function is monotone in the swept parameter, because a monotone boolean sequence has at most
one transition and the endpoints bracket it. The only way sampling can mislead is an
**interior band**: a region of the range where the verdict differs from both endpoints. Report
082 found exactly such a shape (closure against horizon is non-monotone once delivery
attenuates), so the possibility is real rather than theoretical.

So the audit is: evaluate every route decider's own ``closes`` callable on a fine grid and
count boolean transitions. Nought or one is monotone; two or more is a band.

===========  ========  ===========  ===================================================
route        status    transitions  swept parameter
===========  ========  ===========  ===================================================
L1           CLOSED    --           no Monte Carlo; decided on graded evidence
L2           CLOSED    --           no Monte Carlo; decided on graded evidence
L3           PARTIAL   1            compensatory NF-kB gain
L4           OPEN      1            anti-apoptotic buffer in TP53-null cells
L5           PARTIAL   1            nitrosourea quiescent:cycling kill ratio
L6           PARTIAL   1            systemic kill available to the CNS arm
L7           PARTIAL   1            resistant subclone's retained sensitivity
L8           PARTIAL   1            adherent (niche-protected) fraction
L9           CLOSED    0            measured canine anti-CD20 effector ceiling
L10          PARTIAL   1            metabolic plasticity
===========  ========  ===========  ===================================================

**Nought interior bands out of eight swept parameters.** Every route verdict in the lymphoma
ledger is therefore exact in its swept parameter, and the remedy for the standing worry is not
to add draws to ``sweep`` -- that would buy nothing -- but to keep monotonicity true, which is
what :func:`every_route_sweep_is_monotone` is for.

**Ledger effect: none**, and that is the point: this is a negative result about the platform's
own machinery, recorded because a check that found nothing is still evidence.
"""

from __future__ import annotations

import contextlib
import importlib
import itertools
import math
import pkgutil
import re
import sys
from collections.abc import Callable, Iterator

__all__ = [
    "AUDIT_GRID_POINTS",
    "ROUTES_WITHOUT_MONTE_CARLO",
    "ROUTE_SWEEP_TRANSITIONS",
    "SweptParameter",
    "audit_route_sweeps",
    "boolean_transitions",
    "capture_route_sweeps",
    "every_route_sweep_is_monotone",
    "why_endpoint_inclusion_is_enough",
]

#: Grid used by the audit. 2,001 points over a range of a few decades resolves a band far
#: narrower than any the models can produce, and the cost is one model evaluation per point.
AUDIT_GRID_POINTS: int = 2001

#: Routes whose status comes from graded evidence rather than a sweep, so sampling cannot
#: touch them at all.
ROUTES_WITHOUT_MONTE_CARLO: tuple[str, ...] = ("_decide_l1", "_decide_l2")

#: Boolean transitions counted on the audit grid, route by route. Nought means the verdict is
#: the same at every point; one means a single threshold the endpoints already bracket; two
#: or more would mean an interior band that sampling could miss.
#:
#: UPDATED in report 104. After L5, L7 and L10 closed, only L6 still has a transition. That
#: is a loss of resolution as much as a result: a route whose sweep never changes verdict is
#: one whose parameter has stopped being load-bearing, and this audit can no longer tell the
#: difference between a parameter that was measured and one that was made inert by an
#: orthogonal arm. `orthogonal_arm_closure.the_route_parameter_stops_mattering` reports that
#: distinction per route, because nothing here does.
ROUTE_SWEEP_TRANSITIONS: dict[str, int] = {
    "_decide_l3": 0,  # report 091: closes at every swept gain
    "_decide_l4": 0,  # report 102: closes at every point of the phagocytic rate bracket
    "_decide_l5": 0,  # report 104: the arm clears the guarded requirement at every ratio
    # Report 200: was 1. Correcting the estimator (report 178) and matching the predicate's arm
    # (report 180) took the barrier sweep to ROBUSTLY_CLOSED across the whole bracket, so the
    # transition left the swept range. L6's barrier verdict is therefore not a boundary artefact
    # either -- and with that, NO route's sweep carries an interior transition. The route is held
    # PARTIAL by its unmet magnitude and shape conjuncts, not by its sweep.
    # Report 221: back to 0. The guarded bar report 202 raised is UNCHANGED; what changed is
    # the estimator it is applied to. Report 220 measured the brain equilibration time (PMID
    # 810575, 1.154 min against an allowance of 49.05 min) and report 221 wired it in, so the
    # barrier sweep clears the GUARDED requirement at every point of its bracket and the
    # transition left the swept range a second time. With that, NO route's sweep carries an
    # interior transition again -- this audit can now detect a boundary artefact nowhere, which
    # is the loss of resolution the note above describes, taken to its limit. L6 is held PARTIAL
    # by its unmet magnitude and binding_stratum_served conjuncts, not by its sweep.
    "_decide_l6": 0,
    "_decide_l7": 0,  # report 104: the arm is not the backbone, so no retained fraction gates it
    "_decide_l8": 0,  # report 103: the shielded stratum clears at every point of the rate bracket
    "_decide_l9": 0,
    "_decide_l10": 0,  # report 104: the arm out-kills the plasticity floor at every plasticity
}


class SweptParameter:
    """One captured ``robustness.sweep`` call, with its own decision function."""

    __slots__ = ("closes", "decider", "hi", "lo", "n", "parameter")

    def __init__(
        self,
        decider: str,
        parameter: str,
        lo: float,
        hi: float,
        closes: Callable[[float], bool],
        n: int,
    ) -> None:
        self.decider = decider
        self.parameter = parameter
        self.lo = lo
        self.hi = hi
        self.closes = closes
        self.n = n

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return f"SweptParameter({self.decider}, {self.parameter!r}, {self.lo}, {self.hi})"


def boolean_transitions(
    closes: Callable[[float], bool],
    lo: float,
    hi: float,
    *,
    grid_points: int = AUDIT_GRID_POINTS,
) -> int:
    """Count sign changes of ``closes`` on a log grid over ``[lo, hi]``.

    At most one transition means the function is monotone in the swept parameter, so
    evaluating both endpoints -- which ``robustness.sweep`` always does -- decides the verdict
    exactly, whatever the sample count or seed. Two or more means an interior band, and then
    sample count does matter.
    """
    if lo <= 0.0 or hi <= lo:
        raise ValueError("require 0 < lo < hi")
    if grid_points < 3:
        raise ValueError("grid_points must be at least 3")
    a, b = math.log10(lo), math.log10(hi)
    flags = [
        bool(closes(10.0 ** (a + (b - a) * i / (grid_points - 1)))) for i in range(grid_points)
    ]
    return sum(1 for x, y in itertools.pairwise(flags) if x != y)


@contextlib.contextmanager
def capture_route_sweeps() -> Iterator[list[SweptParameter]]:
    """Record every ``robustness.sweep`` call made while the block runs.

    The route deciders do not expose their ``closes`` callables -- they build them inline and
    hand them to ``sweep`` -- so the only way to audit the real decision functions rather than
    reimplementations of them is to intercept the call. Modules that did
    ``from ... import sweep`` hold their own reference, so every such binding is patched and
    restored, including bindings made by submodules imported inside this block.
    """
    import canine_onc.escape as pkg
    from canine_onc.escape import robustness

    for info in pkgutil.iter_modules(pkg.__path__):
        importlib.import_module(f"canine_onc.escape.{info.name}")

    real = robustness.sweep
    calls: list[SweptParameter] = []

    def spy(parameter, lo, hi, closes, **kwargs):  # type: ignore[no-untyped-def]
        calls.append(
            SweptParameter("(unattributed)", parameter, lo, hi, closes, int(kwargs.get("n", 2000)))
        )
        return real(parameter, lo, hi, closes, **kwargs)

    patched = [
        module
        for module in list(sys.modules.values())
        if module is not None and getattr(module, "sweep", None) is real
    ]
    for module in patched:
        module.sweep = spy  # type: ignore[attr-defined]
    try:
        yield calls
    finally:
        for module in patched:
            module.sweep = real  # type: ignore[attr-defined]


def audit_route_sweeps(*, grid_points: int = AUDIT_GRID_POINTS) -> dict:
    """Run every lymphoma route decider and count transitions in each sweep it performs."""
    from canine_onc.escape import lymphoma_closure_program as program

    deciders = sorted(
        (
            (name, getattr(program, name))
            for name in dir(program)
            if re.fullmatch(r"_decide_l\d+", name)
        ),
        key=lambda item: int(item[0].rsplit("l", 1)[-1]),
    )
    rows: list[dict] = []
    with capture_route_sweeps() as calls:
        for name, decide in deciders:
            before = len(calls)
            decision = decide()
            captured = calls[before:]
            for call in captured:
                call.decider = name
            if not captured:
                rows.append(
                    {
                        "decider": name,
                        "status": decision.status,
                        "parameter": None,
                        "transitions": None,
                        "monotone": True,
                        "decided_by": "graded evidence, no Monte Carlo",
                    }
                )
                continue
            for call in captured:
                transitions = boolean_transitions(
                    call.closes, call.lo, call.hi, grid_points=grid_points
                )
                rows.append(
                    {
                        "decider": name,
                        "status": decision.status,
                        "parameter": call.parameter,
                        "lo": call.lo,
                        "hi": call.hi,
                        "draws": call.n,
                        "transitions": transitions,
                        "monotone": transitions <= 1,
                        "decided_by": "Monte Carlo sweep with both endpoints evaluated",
                    }
                )
    swept = [row for row in rows if row["parameter"] is not None]
    return {
        "rows": tuple(rows),
        "n_swept_parameters": len(swept),
        "n_routes_without_monte_carlo": len(rows) - len(swept),
        "interior_bands": tuple(row["decider"] for row in swept if not row["monotone"]),
        "all_monotone": all(row["monotone"] for row in swept),
        "transitions": {row["decider"]: row["transitions"] for row in swept},
    }


def every_route_sweep_is_monotone(*, grid_points: int = AUDIT_GRID_POINTS) -> bool:
    """True when no route verdict could be changed by more draws or another seed."""
    return bool(audit_route_sweeps(grid_points=grid_points)["all_monotone"])


def why_endpoint_inclusion_is_enough() -> dict:
    """State the argument, and what the audit found when it was checked."""
    return {
        "the_standing_worry": (
            "robustness.sweep applies neither the ten-fold re-check, the 20,000-draw floor, "
            "nor multiple seeds, and it is what decides the route verdicts"
        ),
        "why_it_does_not_bite": (
            "sweep samples ONE parameter and always evaluates both endpoints. A monotone "
            "boolean sequence has at most one transition and the endpoints bracket it, so the "
            "verdict is exact for any sample count and any seed. Only an interior band -- a "
            "region differing from both endpoints -- can be missed, and report 082 shows that "
            "shape is possible, which is why it is checked rather than assumed."
        ),
        "transitions_by_route": dict(ROUTE_SWEEP_TRANSITIONS),
        "routes_without_monte_carlo": ROUTES_WITHOUT_MONTE_CARLO,
        "interior_bands_found": 0,
        "the_remedy_is_not_more_draws": (
            "adding draws to sweep would buy nothing for any current route; keeping "
            "monotonicity true is what matters, which every_route_sweep_is_monotone guards"
        ),
        "ledger_effect": "none -- every verdict stands as recorded",
        "why_record_a_null_result": (
            "a check that found nothing is still evidence, and this one retires a worry the "
            "package has carried in prose since report 072"
        ),
    }
