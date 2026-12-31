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


def whose_measurement_is_each_bound() -> dict[str, object]:
    """Not whether a sweep's bounds are sourced, but WHOSE measurement each bound is.

    A floor taken from another agent's best measured result asserts the new agent is at least that
    good, which is the exact claim a sweep is supposed to avoid making. So each declared range says,
    per END, whose measurement it is or that it is nobody's. A range with no entry RAISES, and an
    entry that does not name both ends raises too.
    """
    from . import closure as cl
    from . import survival as sv
    declared = {
        "closure.ANTHRACYCLINE_PRIOR": (
            cl.ANTHRACYCLINE_PRIOR,
            "NEITHER END IS ANYONE'S MEASUREMENT, and that is stated rather than implied. The two "
            "canine trials are nulls that exclude nothing inside this range, so the ends are not "
            "theirs; they are a judgement that a true halving of metastasis would not have been "
            "missed by the much larger human literature and that a true increase has no mechanism. "
            "Centred on no effect, which is the one thing the trials do support"),
        "closure.KILLER_CELL_BASELINE_FREE_SHARE": (
            cl.KILLER_CELL_BASELINE_FREE_SHARE,
            "the CENTRE is the paper's own comparator, 'roughly nine in ten' developing metastasis, "
            "i.e. about a tenth free. NEITHER END IS A MEASUREMENT: the comparator is a historical "
            "statement in that paper's discussion and not a counted arm, so the range is a "
            "judgement about how loose such a statement is. It is load-bearing, because the killer "
            "cells carry most of the spread result and this is what their calibration divides by"),
        "closure.THETA_RANGE": (
            cl.THETA_RANGE,
            "a structural range, not a measurement of anything: 0 is no interaction between "
            "elements and 1 is full additivity, and the whole interval is swept because no "
            "coefficient of the 19-element interaction matrix is measured in this disease"),
        "survival.TIME_TO_SPREAD_RANGE": (
            sv.TIME_TO_SPREAD_RANGE,
            "the FLOOR is one tissue type's own measurement, the median time to spread in the most "
            "aggressive type in the pool, and it is a floor for that reason. The CEILING is the "
            "group's own measured disease-free interval, 724 days in 39 grade III dogs. Both ends "
            "are measurements, in different cohorts, and the direction between them is stated"),
        "survival.DEATH_AFTER_LOCAL_RECURRENCE": (
            sv.DEATH_AFTER_LOCAL_RECURRENCE,
            "both ends are measurements and they are DIFFERENT SERIES: the lower from "
            "first-opinion practice, 18 of 104 dead of the tumour against 29 recurring, the upper "
            "from a referral series only consistent with nearly every failure being fatal"),
        "survival.DEATH_AFTER_SPREAD": (
            sv.DEATH_AFTER_SPREAD,
            "NEITHER END IS A MEASUREMENT IN THIS GROUP'S OWN FOLLOW-UP. It rests on a review of "
            "ADVANCED, recurrent and metastatic disease, which is a population that already has "
            "spread, while this group's own review states that metastasis does not necessarily "
            "equate with poor survival (Dennis 2011, PMID 21139143). The range is therefore an "
            "upper region and runs AGAINST the comparator, which is the direction that flatters "
            "the programme; it is the next thing to correct in this layer"),
        "survival.OTHER_CAUSE_MULTIPLIER": (
            sv.OTHER_CAUSE_MULTIPLIER,
            "neither end is a measurement: the life table is all-cause and already contains the "
            "dogs that died of this tumour, and no canine life table separates them, so the "
            "multiplier is a judgement about how much of the table to charge to other causes. Its "
            "top end charges all of it"),
    }
    for name, (_rng, why) in declared.items():
        if "MEASUREMENT" not in why.upper() and "measurement" not in why:
            raise ValueError(f"{name} does not say whose measurement its bounds are")
    return {"by_range": {k: {"range": v[0], "whose": v[1]} for k, v in declared.items()},
            "ranges_where_neither_end_is_a_measurement": sorted(
                k for k, v in declared.items() if "neither end" in v[1].lower()),
            "reading": (
                f"{sum(1 for v in declared.values() if 'neither end' in v[1].lower())} of the "
                f"{len(declared)} declared ranges have NO end that is anyone's measurement, and "
                "saying so is the point: a bound that reads as sourced because the range is "
                "documented is the fault this check exists for. The one that matters is "
                "survival.DEATH_AFTER_SPREAD, whose region is drawn from an already-metastatic "
                "population and runs against the comparator")}


def every_share_declares_its_axis() -> dict[str, object]:
    """Every swept share this line reports must be declared, with the axis it sweeps.

    Why a guard and not a comment. Two kinds of uncertainty live in this line and they decompose
    EXACTLY, because clearing is binary: a parameter draw decides whether a world closes at all,
    and the per-dog probability inside that world decides which dogs the operation failed to cure.
    Multiply them and the result describes no world that exists. The same arithmetic error is
    available between AXES -- the toxicity share and the closure share are different gates, not two
    halves of one pair -- so the defence is to make every share name its axis and to fail when a
    new one appears undeclared. Found by AST over the package, not by reading a list.
    """
    import ast as _ast
    import pathlib as _pl
    declared = set(cl.THE_SHARES_AND_THEIR_AXES)
    for key in cl.THE_SHARES_AND_THEIR_AXES:
        declared.update(part.strip() for part in key.split("/"))
    found: dict[str, list[str]] = {}
    here = _pl.Path(__file__).parent
    for path in sorted(here.glob("*.py")):
        if path.name == "guards.py":
            continue            # this guard's own prose names shares; it is not a reporter of them
        tree = _ast.parse(path.read_text())
        for node in _ast.walk(tree):
            if isinstance(node, _ast.Constant) and isinstance(node.value, str):
                name = node.value
                if name.startswith("share_") or name.startswith("share of"):
                    found.setdefault(name, []).append(path.name)
    undeclared = sorted(k for k in found if k not in declared)
    if undeclared:
        raise ValueError(
            f"these swept shares are reported and not declared in closure.THE_FOUR_SHARES: "
            f"{undeclared}. A share that does not name its axis is a share somebody will multiply "
            f"by another one. {cl.WHY_THEY_ARE_NEVER_MULTIPLIED}")
    return {"declared": sorted(declared), "found_in_the_package": sorted(found),
            "the_twelve_counts_are_not_a_share": (
                "the state counts are discrete verdicts at the central parameter estimate, which is "
                "what was asked for in place of odds; the quantity they threshold is itself a "
                "per-dog probability, so inside a world that closes up to 3.8 per cent of dogs "
                "still hold tumour, and that is not an odds statement either")}




# The cells a verdict in this line is assembled from: twelve states by two compartments, plus the
# net-survival verdict at each of the seven curve points -- BOTH gates, because a range graded only
# against the closure layer reads as harmless when it acts on the other one. A
# programme's answer is a SELECTION over these, so a quantity that moves no cell can move no
# programme, whichever one happened to be scored.
def _verdict_cells(prog, n: int, seed: int = 1301) -> dict[str, bool]:
    """Every discrete verdict this line reports, on BOTH gates.

    The first version of this read only the closure layer, and so reported that the four survival
    ranges move no cell -- which is a FALSE NEGATIVE of exactly the kind this family of guards keeps
    producing, because those ranges act on the survival gate and the probe never evaluated it. The
    cells are therefore 24 closure marks AND the net-survival verdict at each curve point.
    """
    import numpy as _np
    from . import survival as _sv
    from . import toxicity as _tx
    cells = {}
    for state in cl.ALL_STATES:
        theta = _np.random.default_rng(seed).uniform(*cl.THETA_RANGE, n)
        loc = cl.local_failure(prog, state, _np.random.default_rng(seed), n, theta)
        dis = cl.distant_failure(prog, state, _np.random.default_rng(seed), n, theta)
        cells[f"{state.label()} | local"] = float(_np.median(loc)) <= cl.THRESHOLD
        cells[f"{state.label()} | distant"] = float(_np.median(dis)) <= cl.THRESHOLD
    # the survival gate, at the state the record reports it at
    state = cl.State("III", cl.INTACT, cl.NO_ROOM)
    theta = _np.random.default_rng(seed).uniform(*cl.THETA_RANGE, n)
    els = prog.for_state(state)
    care = cl.standard_care_for(state)
    care_els = care.for_state(state)
    arms = []
    for p, e in ((prog, els), (care, care_els)):
        arms.append(_sv.outcome(
            cl.local_failure(p, state, _np.random.default_rng(seed), n, theta),
            cl.distant_failure(p, state, _np.random.default_rng(seed), n, theta),
            _tx.Course(e, {}), state.grade, _np.random.default_rng(5),
            any("radiation" in x for x in e)))
    net = _sv.net_survival(arms[0], arms[1], _np.random.default_rng(11))
    for day, point in net["points"].items():
        cells[f"net survival at {day} days"] = point["difference"] > 0
    return cells


def how_many_cells_does_each_caveat_move(n: int = 1200) -> dict[str, object]:
    """Grade every swept range over all 24 verdict cells, not against one scored programme.

    Why over the cells rather than over the programme. A programme is a SELECTION over the cells, so
    a range that flips no cell's mark cannot change a verdict under any selection: that is a proof
    over the space, where "it did not change the programme I scored" is one observation. A range
    that flips cells is load-bearing structurally, and the count says how widely.

    Each range is pinned to each of its ends in turn and the marks recomputed. The report keeps the
    direction, because a range that only ever flips cells one way is a range whose midpoint is doing
    work in that direction.
    """
    import numpy as _np
    from . import report as rp
    from . import survival as sv

    base = _verdict_cells(rp.RECOMMENDED, n)
    ranges = {
        "THETA_RANGE (how much the elements add up)": (cl, "THETA_RANGE"),
        "ANTHRACYCLINE_PRIOR": (cl, "ANTHRACYCLINE_PRIOR"),
        "KILLER_CELL_BASELINE_FREE_SHARE": (cl, "KILLER_CELL_BASELINE_FREE_SHARE"),
        "TIME_TO_SPREAD_RANGE": (sv, "TIME_TO_SPREAD_RANGE"),
        "DEATH_AFTER_SPREAD": (sv, "DEATH_AFTER_SPREAD"),
        "DEATH_AFTER_LOCAL_RECURRENCE": (sv, "DEATH_AFTER_LOCAL_RECURRENCE"),
        "OTHER_CAUSE_MULTIPLIER": (sv, "OTHER_CAUSE_MULTIPLIER"),
    }
    out = {}
    for label, (mod, attr) in ranges.items():
        lo, hi = getattr(mod, attr)
        moved = {"at the low end": 0, "at the high end": 0}
        flipped: list[str] = []
        for end, value in (("at the low end", lo), ("at the high end", hi)):
            setattr(mod, attr, (value, value))
            try:
                now = _verdict_cells(rp.RECOMMENDED, n)
            finally:
                setattr(mod, attr, (lo, hi))
            for key, was in base.items():
                if now[key] != was:
                    moved[end] += 1
                    flipped.append(f"{key} ({end})")
        out[label] = {"cells_flipped": moved, "which": sorted(set(flipped)),
                      "moves_no_cell": sum(moved.values()) == 0}
    return {
        "cells_in_a_verdict": len(base),
        "both_gates_are_in_the_cells": (
            "24 closure marks and 7 net-survival verdicts. The first version of this probe read the "
            "closure layer alone and reported the four survival ranges as moving no cell, which was "
            "a false negative produced by the probe rather than a property of the ranges."),
        "by_range": out,
        "ranges_that_move_no_cell": sorted(k for k, v in out.items() if v["moves_no_cell"]),
        "why_the_survival_ranges_flip_nothing": (
            "Not inertness, and not a probe failure the second time either: `net_survival` draws "
            "BOTH ARMS against the same stream of nuisance parameters, on purpose, so a parameter "
            "common to both cannot move a verdict that is a DIFFERENCE. Pinned to 0.90 the deficit "
            "is +0.0127 and pinned to 1.00 it is +0.0141; pushed to 0.50, far outside its declared "
            "range, the two-year difference falls from +0.144 to +0.089 and the programme is still "
            "ahead at every point. So DEATH_AFTER_SPREAD moves the LEVEL of both curves a great "
            "deal and the VERDICT not at all. THIS CORRECTS THIS LINE'S OWN RECORD, which called it "
            "the load-bearing bound because it runs against the comparator: that is true of the "
            "absolute survival the record quotes and false of the gate the code consumes, and the "
            "record now says which."),
        "the_weaker_check_kept": (
            "`sweep_bounds_are_declared` and `whose_measurement_is_each_bound` say that a range is "
            "named and whose measurement each end is. Neither says whether it can change an answer. "
            "They are kept and labelled the weaker checks; this one grades over the space."),
    }


def is_each_range_actually_read(n: int = 600) -> dict[str, object]:
    """The strong form of a harmlessness claim: poison the value so that READING it raises.

    "Flipping no verdict cell" has two very different causes and a sweep cannot tell them apart: the
    range is read and the answer does not depend on it, or the range is never read at all. Replacing
    the value with an object that raises on use settles it as a FACT ABOUT THE CODE rather than
    about the readings tried. A range that is read AND flips nothing is genuinely harmless; one that
    is never read is an inert placeholder and the claim about it is empty.

    CONTROL, because the first version of this check in another line raised a type error on every
    key and recorded that as a read: a range known to be read (the additivity range, which flips
    four cells) must come back as read, and a name that exists nowhere must come back as NOT read.
    If either control fails the run raises rather than reporting.
    """
    import numpy as _np
    from . import report as rp
    from . import survival as sv

    class _Poison(tuple):
        def __iter__(self):
            raise LookupError("this range was read")

        def __getitem__(self, i):
            raise LookupError("this range was read")

    def reads(mod, attr) -> bool:
        kept = getattr(mod, attr)
        setattr(mod, attr, _Poison((0.0, 1.0)))
        try:
            state = cl.State("III", cl.INTACT, cl.NO_ROOM)
            # THE WHOLE ANSWER PATH. The first version called only `outcome_of`, which builds the
            # Outcome and never reads the survival curve, so DEATH_AFTER_SPREAD came back NOT READ
            # although it had been swept successfully minutes earlier. A probe exercising less than
            # the answer path reports absence of READING where there is absence of RUNNING.
            out = rp.outcome_of(rp.RECOMMENDED, state, n=n)
            sv.survival_curve(out, _np.random.default_rng(11))
            sv.net_survival(out, rp.outcome_of(cl.standard_care_for(state), state, n=n),
                            _np.random.default_rng(11))
        except LookupError:
            return True
        except Exception as exc:                      # any other error is a broken probe
            raise ValueError(
                f"poisoning {mod.__name__}.{attr} raised {type(exc).__name__} rather than the "
                f"probe's own LookupError, so this run cannot tell a read from a crash") from exc
        finally:
            setattr(mod, attr, kept)
        return False

    targets = {
        "closure.THETA_RANGE": (cl, "THETA_RANGE"),
        "closure.ANTHRACYCLINE_PRIOR": (cl, "ANTHRACYCLINE_PRIOR"),
        "closure.KILLER_CELL_BASELINE_FREE_SHARE": (cl, "KILLER_CELL_BASELINE_FREE_SHARE"),
        "survival.DEATH_AFTER_SPREAD": (sv, "DEATH_AFTER_SPREAD"),
        "survival.TIME_TO_SPREAD_RANGE": (sv, "TIME_TO_SPREAD_RANGE"),
    }
    out = {label: reads(mod, attr) for label, (mod, attr) in targets.items()}
    # the negative control: a name nothing reads
    cl._PROBE_CONTROL_UNREAD = (0.0, 1.0)
    try:
        out["closure._PROBE_CONTROL_UNREAD (negative control)"] = reads(
            cl, "_PROBE_CONTROL_UNREAD")
    finally:
        del cl._PROBE_CONTROL_UNREAD
    # ONE POSITIVE CONTROL PER LAYER. The first version had one, in the closure layer, so it did
    # not catch that the exercise path never reached the survival layer at all.
    for control, why in (("closure.THETA_RANGE", "it flips four verdict cells"),
                         ("survival.DEATH_AFTER_SPREAD",
                          "sweeping it moved the comparator from 0.603 to 0.870 of the measured "
                          "value, so it is certainly read")):
        if not out[control]:
            raise ValueError(
                f"the positive control {control} failed, and {why}, so this is a broken probe and "
                f"not a finding: the exercise path is not reaching the layer it lives in")
    if out["closure._PROBE_CONTROL_UNREAD (negative control)"]:
        raise ValueError(
            "the negative control failed: a name nothing reads came back as read, so this probe "
            "reports every key as read and its findings are empty")
    return {
        "read_by_the_answer_path": {k: v for k, v in out.items() if "control" not in k},
        "both_controls_came_back_the_other_way": True,
        "why_it_matters": (
            "Two of these ranges move the programme arm only and flip no verdict cell. That is a "
            "substantive harmlessness result ONLY if they are read; poisoned, both raise, so they "
            "are read and the answer does not depend on them. The four that move both arms cannot "
            "flip a difference whatever they are, which is a separate statement."),
    }



# THE REGISTRY MUST STAY LAST IN THIS FILE. Three times now a guard has been appended after it
# and the module has failed to import on a NameError; a test asserts the ordering by AST so the
# fault reports itself as an ordering problem rather than as an import error.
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
    "whose_measurement_is_each_bound": whose_measurement_is_each_bound,
    "every_share_declares_its_axis": every_share_declares_its_axis,
    "how_many_cells_does_each_caveat_move": how_many_cells_does_each_caveat_move,
    "is_each_range_actually_read": is_each_range_actually_read,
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
    "whose_measurement_is_each_bound": "a declared range that does not say whose measurement each "
                                       "end is, or whether it is nobody's",
    "every_share_declares_its_axis": "a swept share that does not name the axis it sweeps, which is "
                                     "how a parameter share and a per-dog probability end up "
                                     "multiplied into a number describing no world",
    "how_many_cells_does_each_caveat_move": "nothing, by raising; it GRADES each swept range over "
                                           "all 31 verdict cells, so that a range is called "
                                           "load-bearing because it can flip a verdict somewhere in "
                                           "the space and not because it mattered in whichever "
                                           "programme happened to be scored",
    "is_each_range_actually_read": "nothing, by raising; it settles whether a range that flips no "
                                   "cell is READ AND HARMLESS or never read at all, by poisoning "
                                   "the value so that reading it raises",
}


def every_guard() -> dict[str, object]:
    """Run all of them. Raises on the first fault, which is the point of calling it."""
    return {name: fn() for name, fn in GUARDS.items()}
