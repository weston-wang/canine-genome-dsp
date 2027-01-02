"""The detector that would have caught reports 466-468, and what it finds about everything else.

Report 470. Report 469 repaired three reports that published closures as named constants whose
tests checked those constants, while the arithmetic ran outside the package. Repairing three
instances is not the same as being able to find the fourth, and LIMITATIONS.md recorded the gap
plainly: this package pins constant shape, name collision, duplicate ownership, bound declaration,
prose literals and citation fidelity, and NOT ONE of those detectors asks whether a reported number
was computed by the code that ships. This module is that detector, and its first result is about
this package rather than about dogs.

WHY IT IS NOT A NAME TEST
-------------------------
The obvious detector reads key names and flags the ones that sound like verdicts. It does not
survive contact with this package, and the evidence is in the output. Of the 150 boolean keys whose
names match a closure vocabulary, 58 are asserted FALSE -- refusals to claim closure, which
AGENTS.md makes first-class outputs rather than defects. Of the 92 asserted TRUE, the names include
``cleared_is_not_closed``, ``neither_qualification_closes_l6``,
``sub_bar_closure_is_structurally_refused`` and ``the_nine_closed_claim_is_weaker_after_this``.
Those are caveats, method statements and negative findings phrased as affirmative sentences. A
name-based detector reads every one of them as a closure claim and is wrong each time, because this
package's convention is to name a finding as a sentence, negations included. A detector that
miscounts in the direction of alarm is not a conservative detector; it is a detector nobody reads.

WHAT IT TESTS INSTEAD
---------------------
A structural question with no vocabulary in it: does the module that reports a boolean ever call any
of this package's decision machinery -- ``derived_route_status``, ``simulate_program``,
``closure_verdict``, ``state_kill_per_day``, ``two_by_two_expm``, ``growth_bar_for``,
``bounded_bar_for``, ``decide``, or a ``ClosureLedger`` and its verdict readers ``is_closed`` and
``conjunction``? A module that reports verdicts and calls none of them did its arithmetic somewhere
else, or did none.

The key set was corrected once while this report was being written: it first named
``ClosureLedger.decide``, which does not exist -- the ledger's verdict readers are ``is_closed`` and
``conjunction``, and ``decide`` is a module-level function in ``derived_closure``. A test caught it.
A detector keyed on a method that is never called would have counted every ledger-using module as
computing nothing, so the error ran in the direction of alarm, which is the direction this module's
docstring warns about.

WHAT IT FINDS
-------------
Reported as a census and not as a defect count, because the census is the honest object::

    modules reporting booleans                      282
      that call the decision machinery               40
      that call none of it                          242

    booleans reported by modules that compute       179
    booleans reported by modules that compute none  1791

This does NOT say 1791 statements are false. Most are honest notes of limitation or method --
"the potencies are still modelled", "no canine series exists" -- and belong in a returned dict. It
says something narrower and worse: **the repository offers no way to tell, by inspection, which of
its reported booleans were computed by the code that ships.** Reports 466 and 469 are the same
defect at two scales, and this is its third: the arc found one unwired arm, then one unwired
construction, and now finds that most of the package's reported booleans sit in modules that never
reach the decision path at all.

HOW TO READ A FLAG
------------------
A module in the non-computing set is not thereby wrong. Three honest shapes live there: a module
whose finding genuinely is a named fact from a paper; a module recording a limitation; and a module
whose numbers came from a sibling module that does compute. The flag asks the author to say which,
and reports 466-468 are the case where the answer was "none of the three".

LIMITS OF THIS DETECTOR
-----------------------
It reads imports and calls syntactically, so a decision reached through an alias, a stored callable
or a cross-module helper is invisible to it and counts as non-computing. It cannot see whether a
computation that IS called actually determines the reported value. It says nothing about whether a
number is right. And it is itself in the non-computing set, which is accurate: this module audits
source structure and decides no disease.
"""

from __future__ import annotations

import ast
import pathlib
import re

__all__ = [
    "THE_DECISION_MACHINERY",
    "asserted_boolean_census",
    "modules_reporting_without_computing",
    "the_package_cannot_tell_a_verdict_from_a_claim",
]

#: This package's decision machinery, by the names a module would have to call to reach a verdict.
THE_DECISION_MACHINERY: frozenset[str] = frozenset(
    {
        "ClosureLedger",
        "bounded_bar_for",
        "closure_verdict",
        "conjunction",
        "decide",
        "derived_route_status",
        "is_closed",
        "growth_bar_for",
        "simulate_program",
        "state_kill_per_day",
        "two_by_two_expm",
    }
)

#: Key names that sound like verdicts. Kept ONLY to measure how badly a name test performs; it is
#: never used to decide anything.
_THE_VOCABULARY_THAT_FAILS = re.compile(
    r"(^|_)(closes?|closed|closure|traversed|clears?|cleared|meets|beats|survives?|holds?|passes"
    r"|exceeds)($|_)"
)


def _escape_sources() -> list[pathlib.Path]:
    here = pathlib.Path(__file__).resolve().parent
    return sorted(p for p in here.glob("*.py") if p.name != "__init__.py")


def _module_level_literals(tree: ast.Module) -> dict[str, object]:
    out: dict[str, object] = {}
    for node in tree.body:
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            if node.value is not None and isinstance(node.value, ast.Constant):
                for target in targets:
                    if isinstance(target, ast.Name):
                        out[target.id] = node.value.value
    return out


def _reported_booleans(tree: ast.Module) -> list[tuple[str, bool]]:
    """Boolean entries of dict literals that a function returns, inline or via a module literal."""
    literals = _module_level_literals(tree)
    found: list[tuple[str, bool]] = []
    for fn in (n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)):
        for ret in (n for n in ast.walk(fn) if isinstance(n, ast.Return)):
            if not isinstance(ret.value, ast.Dict):
                continue
            for key, value in zip(ret.value.keys, ret.value.values):
                if not (isinstance(key, ast.Constant) and isinstance(key.value, str)):
                    continue
                if isinstance(value, ast.Constant) and isinstance(value.value, bool):
                    found.append((key.value, value.value))
                elif isinstance(value, ast.Name) and isinstance(literals.get(value.id), bool):
                    found.append((key.value, bool(literals[value.id])))
    return found


def _called_names(tree: ast.Module) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                names.add(node.func.id)
            elif isinstance(node.func, ast.Attribute):
                names.add(node.func.attr)
    return names


def modules_reporting_without_computing() -> tuple[str, ...]:
    """Modules that report a boolean and call none of the decision machinery."""
    out: list[str] = []
    for path in _escape_sources():
        tree = ast.parse(path.read_text(encoding="utf-8"))
        if _reported_booleans(tree) and not (_called_names(tree) & THE_DECISION_MACHINERY):
            out.append(path.name)
    return tuple(out)


def asserted_boolean_census() -> dict[str, int]:
    """Count reported booleans, and split them by whether their module computes anything."""
    modules_computing = 0
    modules_not = 0
    from_computing = 0
    from_not = 0
    vocabulary_matches = 0
    vocabulary_matches_asserting_true = 0
    for path in _escape_sources():
        tree = ast.parse(path.read_text(encoding="utf-8"))
        booleans = _reported_booleans(tree)
        if not booleans:
            continue
        computes = bool(_called_names(tree) & THE_DECISION_MACHINERY)
        if computes:
            modules_computing += 1
            from_computing += len(booleans)
        else:
            modules_not += 1
            from_not += len(booleans)
        for key, value in booleans:
            if _THE_VOCABULARY_THAT_FAILS.search(key):
                vocabulary_matches += 1
                if value:
                    vocabulary_matches_asserting_true += 1
    return {
        "modules_reporting_booleans": modules_computing + modules_not,
        "modules_that_compute": modules_computing,
        "modules_that_compute_nothing": modules_not,
        "booleans_reported": from_computing + from_not,
        "booleans_from_computing_modules": from_computing,
        "booleans_from_non_computing_modules": from_not,
        # Kept to show why the name test was rejected, not to decide with.
        "name_test_would_flag": vocabulary_matches,
        "name_test_flags_asserting_true": vocabulary_matches_asserting_true,
    }


def the_package_cannot_tell_a_verdict_from_a_claim() -> dict[str, object]:
    """Report 470: the detector LIMITATIONS.md said did not exist, and its first census."""
    census = asserted_boolean_census()
    non_computing = modules_reporting_without_computing()
    return {
        **census,
        "modules_flagged": len(non_computing),
        # The name test's own failure, measured rather than asserted.
        "the_name_test_was_rejected_on_measurement": (
            census["name_test_flags_asserting_true"] < census["name_test_would_flag"]
        ),
        "the_name_test_misreads_refusals_as_claims": (
            census["name_test_would_flag"] - census["name_test_flags_asserting_true"]
        ),
        # What the census does and does not license.
        "a_flag_is_a_question_not_a_defect": True,
        "this_module_is_itself_flagged": (
            pathlib.Path(__file__).name in non_computing
        ),
        "the_census_does_not_claim_the_statements_are_false": True,
        "reports_466_and_469_are_this_defect_at_smaller_scales": True,
    }
