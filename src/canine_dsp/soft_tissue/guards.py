"""Every guard in this line, run from one place, by the path that produces the answer.

WHY THIS MODULE EXISTS, stated plainly because it is a fault this line committed twice. A guard
that is never called passes everything, and a guard that passes everything is indistinguishable
from a guard that works. This line found that fault once (`evidence.consume` was written, tested
and called from no production path, so the `entity` field was read by nothing that scores), wrote
`entities_are_consumed()` to fix it, AND CALLED THAT FROM NO PRODUCTION PATH EITHER. Six of the
nine guards were in that state when this module was written: audit_grades, charges_are_declared,
counters_audit, entities_are_consumed, readout_audit and windows_are_declared. Two more were
reached only by the page generator, which is a production caller but not the scoring path.

So the repair is structural rather than a list of wirings. `every_guard()` calls all of them and
is called by `report.headline()`, the function that produces the answer. A test discovers by AST
every function in this package that raises and is named as an audit, and fails if it is not in
GUARDS, so a guard cannot be added in future without being wired in. A second test plants a fault
for each one and asserts it raises, so a guard cannot pass by matching nothing.
"""

from __future__ import annotations

from . import agents as ag
from . import closure as cl
from . import evidence as ev
from . import sites as st
from . import toxicity as tx

# name -> the callable. Keyed by name so a test can compare this set against what the AST finds.
def elements_change_a_number(n: int = 400) -> dict[str, object]:
    """Every element must change at least one number, in at least one state. COMPUTED, not read.

    The probe is the element ALONE against nothing, swept over every state, because two earlier
    probes gave false positives and each taught something about the model. Adding an element to the
    recommended programme is no probe for an operation, since `for_state` keeps exactly one
    operation and a second is resolved away. And one state is no probe either: a planned wide
    excision changes nothing at all where the mass is in place and no width is available, because
    the base is read from the cut-through arm whatever the plan says. And an element that must follow
    another contributes nothing without it, which is a dependency rather than inertness. So an
    element is inert only if it moves no figure in any state beside what it needs.

    This was found by running it: WARMING THE BED DURING RADIATION moved nothing in any state. It
    sat in the catalogue, in the search space and in the recommended programme, costing 0.044 on
    the organ that binds the budget and contributing nothing, because its randomised trial compares
    HIGH thermal dose against LOW thermal dose in dogs who were all heated, so nothing in it
    measures heat against no heat. Carrying it at no credit is the right reading of that trial; the
    error was keeping it in a programme while crediting it nothing.
    """
    import numpy as np

    from . import closure as cl
    from . import report as rp
    inert, moved = [], {}
    for key in ag.AGENT_ORDER:
        # An element that must follow another is probed BESIDE what it needs, against that alone,
        # so the dependency is respected and only this element's own contribution is measured.
        needs = tuple(ag.agent(key).needs_after)
        alone = cl.Programme("probe", "probe", (key,) + needs)
        nothing = cl.Programme("nothing", "nothing", needs)
        best = 0.0
        for state in rp.states_scored():
            th = np.random.default_rng(4).uniform(*cl.THETA_RANGE, n)
            for fn in (cl.local_failure, cl.distant_failure):
                a = float(np.median(fn(alone, state, np.random.default_rng(3), n, th)))
                b = float(np.median(fn(nothing, state, np.random.default_rng(3), n, th)))
                best = max(best, abs(a - b))
        moved[key] = round(best, 6)
        if best < 1e-9:
            inert.append(key)
    undeclared = [k for k in inert if k not in ag.CHANGES_NO_NUMBER]
    if undeclared:
        raise ValueError(
            f"these elements change no number in any state: {undeclared}. Each is charged toxicity "
            "and credited nothing, so any programme containing one is strictly worse than the same "
            "programme without it, and a search that can select one is not optimising")
    # A declared one is kept for its evidence and must be barred from every programme and from the
    # search space, or the search can still select it.
    from . import sweep as sw
    tabled = {name: obj for name, obj in vars(rp).items() if isinstance(obj, cl.Programme)}
    for key in ag.CHANGES_NO_NUMBER:
        where = sorted(name for name, prog in tabled.items() if key in prog.elements)
        if where:
            raise ValueError(
                f"{key} carries no credit and still appears in these programmes: {where}. An "
                "element charged toxicity and credited nothing makes the programme holding it "
                "strictly worse than the same programme without it")
        in_space = [n for n in ("LOCAL_BACKBONE", "LOCAL_OPTIONAL")
                    if key in getattr(sw, n)] + (
            ["SYSTEMIC_STACK"] if key in cl.SYSTEMIC_STACK else [])
        if in_space:
            raise ValueError(
                f"{key} carries no credit and is still in the search space: {in_space}. Every "
                "candidate containing it is dominated by the same candidate without it")
    return {"most_any_figure_moves_when_the_element_acts_alone": moved,
            "elements_that_change_nothing": inert,
            "declared_as_carrying_no_credit": dict(ag.CHANGES_NO_NUMBER)}


def sweep_bounds_are_declared() -> dict[str, object]:
    """No sweep may carry bare numeric bounds: a range has to be a named, documented constant.

    AST, not text. Every call to rng.uniform / triangular / lognormal / beta in this package is
    parsed and its bound arguments inspected; a numeric literal is a fault, a Name or an Attribute
    (a module-level constant, or a figure's own field) is fine. Structural rather than textual on
    purpose, because the thing being checked IS whether a number was typed.

    This was found by running it: the anthracycline's effect on spread was rng.uniform(0.95, 1.05)
    with the comment "measured: no gain in this group" and no figure behind it. A sweep over part
    of a range is a claim, not a sweep, and that one asserted the effect was known to five per
    cent when the evidence is two null results in 39 and 41 dogs, which exclude almost nothing.
    """
    import ast
    import pathlib

    here = pathlib.Path(__file__).parent
    allowed_literals = {0.0, 1.0}          # a unit interval needs no name
    offenders = []
    for path in sorted(here.glob("*.py")):
        tree = ast.parse(path.read_text())
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
                continue
            if node.func.attr not in {"uniform", "triangular", "lognormal", "normal"}:
                continue
            bounds = [a for a in node.args if not isinstance(a, ast.Starred)][:2]
            literals = [a.value for a in bounds
                        if isinstance(a, ast.Constant) and isinstance(a.value, (int, float))
                        and a.value not in allowed_literals]
            if literals:
                offenders.append(f"{path.name}:{node.lineno} sweeps over typed bounds {literals}")
    if offenders:
        raise ValueError(
            "these sweeps carry bounds written as numbers rather than a declared range: "
            f"{offenders}. A sweep over part of a range is a claim about the range, so the bounds "
            "belong in a named constant whose note says where they came from and what they exclude")
    return {"every_sweep_names_its_range": True,
            "ranges_that_may_be_literal": sorted(allowed_literals)}


GUARDS = {
    "audit_grades": ev.audit_grades,
    "entities_are_consumed": ev.entities_are_consumed,
    "bundling_audit": st.bundling_audit,
    "effector_audit": ag.effector_audit,
    "counters_audit": ag.counters_audit,
    "calibration_audit": cl.calibration_audit,
    "readout_audit": cl.readout_audit,
    "windows_are_declared": tx.windows_are_declared,
    "charges_are_declared": tx.charges_are_declared,
    "elements_change_a_number": elements_change_a_number,
    "sweep_bounds_are_declared": sweep_bounds_are_declared,
}

WHAT_EACH_ONE_REFUSES = {
    "audit_grades": "a cross-species figure graded as measured, or carrying no direction",
    "entities_are_consumed": "one entity's figure standing for another without a conversion",
    "bundling_audit": "a site row holding two barrier classes without saying which half speaks",
    "effector_audit": "a killing mechanism with no escape route against it",
    "counters_audit": "an element exempted from every route that disables its mechanism",
    "calibration_audit": "a response rate carrying an element's depth of kill",
    "readout_audit": "an effect-bearing element with no declared readout kind",
    "windows_are_declared": "an element with no exposure window, so its harm cannot be charged",
    "charges_are_declared": "a harm slot naming an efficacy figure instead of a side-effect rate",
    "elements_change_a_number": "an element charged toxicity that moves no figure it is scored on",
    "sweep_bounds_are_declared": "a sweep whose bounds are typed numbers instead of a named range",
}


def every_guard() -> dict[str, object]:
    """Run all of them. Raises on the first fault, which is the point of calling it."""
    return {name: fn() for name, fn in GUARDS.items()}
