"""Detector for the ninth form of the defect class, and the re-audit of the CLOSED routes.

Report 142 named the ninth form -- *a quantity reported as a verdict while a cap on that quantity
sits in a module the same code already imports* -- and recorded that syntactic coverage stayed at
three of nine, because mapping a returned quantity to the bound that governs it is not encoded
anywhere. That is true of the general form. A narrower and mechanically decidable sibling is not:

    **a numeric bound this package declares, and that nothing in the package ever
    compares anything against, constructs a value with, or passes as a bound.**

Report 141 committed exactly that. It imported ``MAX_TOLERATED_CANINE_FRACTIONS`` and used it only
as ``n = MAX_TOLERATED_CANINE_FRACTIONS``, a plain value, never as the right-hand side of a test;
report 142 found it by reading. This module finds that shape by parsing, which raises syntactic
coverage of the defect class from **three of nine to four of nine**.

Five refinements, each forced by the detector flagging correct code
-------------------------------------------------------------------
The first draft flagged dozens of modules and nearly all of them were sound engineering. Each cut
below was made because a flagged module turned out to be right, the same discipline
``prose_only_values`` used to get from 121 findings to a precise set. No per-stage counts are
quoted here, because the only honest count is the live one that ``enforcement_census`` computes:

1. **Names only, no values.** Constants whose *name* carries a bound word but whose value is a
   string -- ``ADDING_ARMS_DOES_NOT_RAISE_THE_CEILING``, ``THE_FLOOR_IS_NOT_A_CEILING`` -- are
   prose, not bounds.
2. **Package-wide, not per-module.** ``DISSEMINATION_DETECTION_FLOOR_CELLS`` is declared in
   ``cd47_phagocytic_arm`` and enforced in ``cd47_response_ratio``.
3. **Application by construction counts.** ``SINGLE_AGENT_KILL_CEILING_PER_DAY`` is never
   compared; it is multiplied -- ``hi = s_hi * SINGLE_AGENT_KILL_CEILING_PER_DAY`` -- so the arm's
   rate respects the cap by construction and a test would be redundant.
4. **Parameter aliasing, and unit suffixes.** ``SYSTEMIC_COMPLETION_CAP_DAYS`` is the default of a
   ``cap_days`` parameter the body does test (``window > cap_days``). And ``_PER_MIN`` in
   ``HBRT_DOSE_RATE_CGY_PER_MIN`` is the unit "per minute", not the bound word ``MIN``: stripping a
   trailing unit suffix keeps ``INTERSTITIAL_VELOCITY_CEILING_UM_PER_MIN``, a real ceiling, while
   dropping the dose rate.
5. **The test suite is part of the search, and carried values are not ignored limits.** This is the
   refinement that matters most, because without it this report would have published a false drift
   claim -- see :func:`the_near_miss_refinement_5_prevented`. Several of this package's
   recomputation guarantees live in the suite, not in ``src``.

What the audit found
--------------------
Exactly one numeric bound in this package is declared and does no work:
``NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2`` in ``l6_sonodynamic_arm``, from report 139, which is
this author's own. It appears once -- at its own definition -- and is exported in ``__all__`` as
though it were load-bearing.

It is **not** a wrong number. The comment that carries it is accurate: the TUNEL apoptotic indices
report 139 priced were measured in the same trial, at that fluence, so the response the module uses
is already the at-tolerance response and the cap is respected by the provenance of the figure
rather than by a test. The defect is narrower and it has become live since: the cap bounds a
*single* exposure, the arm was only ever priced per exposure, and reports 141 and 143 made
repetition central to the L6 operator. **No cumulative-fluence check exists anywhere in the
package.** A course of sonodynamic cycles is not tested against the one tolerance figure the arm
has.

The re-audit of the nine CLOSED lymphoma routes
-----------------------------------------------
The directive's standing question is whether the CLOSED routes are sound. On this form they are.
Of the candidates that survived the earlier refinements, those sitting on CLOSED routes --
``SINGLE_AGENT_KILL_CEILING_PER_DAY`` on L4 and ``L10_MIN_COMPENSATORY_INHIBITION`` on L10 -- are
both correct code: the first is applied by construction, the second is a derived answer being
reported rather than a cap on anything. The combination engine's ``SINGLE_TRAIT_MARGIN_FLOOR``,
which touches the closed routes and which this detector also flagged, is recomputed and asserted in
the suite every run. **No CLOSED lymphoma route commits the ninth form.** That is a negative result
and it is recorded as one.

What this detector does not do
-------------------------------
It decides enforcement, not correctness. A bound that is compared against the wrong quantity passes
this check, and so does a bound whose value is wrong. It cannot see the general ninth form report
142 named -- a returned count against a cap on that count -- because that still needs the mapping
from quantity to governing bound. Five of nine forms remain on review.
"""

from __future__ import annotations

import ast
import pathlib
import re
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.defect_class_audit import QuantityFinding, _parsed_modules
from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "BOUND_WORDS",
    "NO_CLOSED_LYMPHOMA_ROUTE_COMMITS_THE_NINTH_FORM",
    "THE_CAP_IS_NOT_WRONG_IT_IS_UNAPPLIED_ACROSS_REPETITION",
    "THE_NEAR_MISS",
    "UNIT_SUFFIXES",
    "Refinement",
    "bound_enforcement_claim",
    "bounds_applied_by_construction",
    "bounds_carried_as_values",
    "bounds_compared_anywhere",
    "bounds_passed_as_parameter_defaults",
    "closed_lymphoma_routes_are_clean",
    "coverage_after_this_detector",
    "decide_bound_enforcement",
    "enforcement_census",
    "is_bound_name",
    "numeric_bounds",
    "report_139_declared_a_cap_it_never_applied",
    "the_near_miss_refinement_5_prevented",
    "the_refinements",
    "unenforced_bounds",
]


#: Words that mark a constant's name as a bound rather than a measurement.
BOUND_WORDS: tuple[str, ...] = (
    "MAX",
    "MIN",
    "CAP",
    "CEILING",
    "LIMIT",
    "FLOOR",
    "TOLERATED",
    "BUDGET",
)

#: Trailing unit suffixes stripped before matching, so "per minute" is not read as the bound
#: word MIN. Refinement 4: this keeps INTERSTITIAL_VELOCITY_CEILING_UM_PER_MIN, a real ceiling,
#: while dropping HBRT_DOSE_RATE_CGY_PER_MIN, a dose rate.
UNIT_SUFFIXES: tuple[str, ...] = (
    "_PER_MIN",
    "_PER_SEC",
    "_PER_HOUR",
    "_PER_UL",
    "_PER_ML",
    # Refinement 6: a bare trailing "_MIN" is minutes, not the bound word MIN. Order matters --
    # "_PER_MIN" is matched first, so a rate keeps being read as a rate.
    "_MIN",
)

_BOUND_PATTERN = re.compile(r"(^|_)(" + "|".join(BOUND_WORDS) + r")(_|$)")


@dataclass(frozen=True)
class Refinement:
    """One narrowing of the detector, and the correct code that forced it."""

    number: int
    rule: str
    forced_by: str
    example: str

    def __post_init__(self) -> None:
        if not self.rule or not self.forced_by:
            raise ValueError("a refinement must state its rule and what forced it")


def is_bound_name(name: str) -> bool:
    """Whether ``name`` reads as a numeric bound, after stripping a trailing unit suffix."""
    if not name.isupper():
        return False
    stem = name
    for suffix in UNIT_SUFFIXES:
        if stem.endswith(suffix):
            stem = stem[: -len(suffix)]
            break
    return bool(_BOUND_PATTERN.search(stem))


def _is_numeric_value(node: ast.expr) -> bool:
    if isinstance(node, ast.Constant):
        return isinstance(node.value, (int, float)) and not isinstance(node.value, bool)
    if isinstance(node, (ast.Tuple, ast.List)):
        return any(_is_numeric_value(element) for element in node.elts)
    return isinstance(node, (ast.BinOp, ast.UnaryOp))


@lru_cache(maxsize=1)
def numeric_bounds() -> tuple[tuple[str, str], ...]:
    """Every numeric bound the package declares, as ``(name, owning module)`` pairs."""
    out: list[tuple[str, str]] = []
    for module, tree in _parsed_modules():
        for node in tree.body:
            targets: list[ast.expr] = []
            value: ast.expr | None = None
            if isinstance(node, ast.Assign):
                targets, value = list(node.targets), node.value
            elif isinstance(node, ast.AnnAssign):
                targets, value = [node.target], node.value
            if value is None or not _is_numeric_value(value):
                continue
            for target in targets:
                if isinstance(target, ast.Name) and is_bound_name(target.id):
                    out.append((target.id, module))
    return tuple(sorted(set(out)))


def _names_in(node: ast.AST) -> set[str]:
    return {child.id for child in ast.walk(node) if isinstance(child, ast.Name)}


@lru_cache(maxsize=1)
def _parsed_tests() -> tuple[tuple[str, ast.Module], ...]:
    """The repository's escape test modules, parsed once.

    Refinement 5, and the one that matters most: a bound asserted in the test suite is enforced,
    and the suite is where this package puts several of its recomputation guarantees.
    """
    here = pathlib.Path(__file__).resolve()
    tests = here.parent.parent.parent.parent / "tests"
    if not tests.is_dir():
        return ()
    out = []
    for path in sorted(tests.glob("test_onc_*.py")):
        try:
            out.append((path.name, ast.parse(path.read_text())))
        except (OSError, SyntaxError):
            continue
    return tuple(out)


def _all_sources() -> tuple[tuple[str, ast.Module], ...]:
    """Package modules and test modules together."""
    return (*_parsed_modules(), *_parsed_tests())


@lru_cache(maxsize=1)
def bounds_carried_as_values() -> frozenset[str]:
    """Bound names returned, or passed as a call argument, which makes them carried data.

    Refinement 5: ``L10_MIN_COMPENSATORY_INHIBITION`` is a derived answer returned in a dict, and
    ``_RADIATION_RATE_FLOOR_PER_DAY`` is an ``Arm``'s rate. Neither is a limit being ignored.
    """
    found: set[str] = set()
    for _module, tree in _all_sources():
        for node in ast.walk(tree):
            if isinstance(node, ast.Return) and node.value is not None:
                found |= _names_in(node.value)
            elif isinstance(node, ast.Call):
                for argument in (*node.args, *(kw.value for kw in node.keywords)):
                    found |= _names_in(argument)
    return frozenset(name for name in found if is_bound_name(name))


@lru_cache(maxsize=1)
def bounds_compared_anywhere() -> frozenset[str]:
    """Bound names appearing as an operand of a comparison, or inside ``min``/``max``.

    Refinement 2: the search is package-wide. A bound declared in one module and tested in another
    is enforced.
    """
    found: set[str] = set()
    for _module, tree in _all_sources():
        for node in ast.walk(tree):
            if isinstance(node, ast.Compare):
                for part in (node.left, *node.comparators):
                    found |= _names_in(part)
            elif (
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id in {"min", "max"}
            ):
                for argument in node.args:
                    found |= _names_in(argument)
    return frozenset(name for name in found if is_bound_name(name))


@lru_cache(maxsize=1)
def bounds_applied_by_construction() -> frozenset[str]:
    """Bound names used in arithmetic, which makes the value respect the bound by construction.

    Refinement 3: ``hi = s_hi * SINGLE_AGENT_KILL_CEILING_PER_DAY`` needs no test.
    """
    found: set[str] = set()
    for _module, tree in _all_sources():
        for node in ast.walk(tree):
            if isinstance(node, (ast.BinOp, ast.UnaryOp)):
                found |= _names_in(node)
    return frozenset(name for name in found if is_bound_name(name))


@lru_cache(maxsize=1)
def bounds_passed_as_parameter_defaults() -> frozenset[str]:
    """Bound names used as a function parameter's default, which enforces them under another name.

    Refinement 4: ``cap_days: float = SYSTEMIC_COMPLETION_CAP_DAYS`` is tested as ``cap_days``.
    """
    found: set[str] = set()
    for _module, tree in _all_sources():
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                for default in (*node.args.defaults, *node.args.kw_defaults):
                    if default is not None:
                        found |= _names_in(default)
    return frozenset(name for name in found if is_bound_name(name))


def unenforced_bounds() -> tuple[QuantityFinding, ...]:
    """Numeric bounds that are neither compared, constructed with, nor passed as a bound."""
    enforced = (
        bounds_compared_anywhere()
        | bounds_applied_by_construction()
        | bounds_passed_as_parameter_defaults()
        | bounds_carried_as_values()
    )
    findings: list[QuantityFinding] = []
    for name, module in numeric_bounds():
        if name in enforced:
            continue
        findings.append(
            QuantityFinding(
                check="bound_declared_but_never_enforced",
                module=module,
                name=name,
                value=float("nan"),
                detail=(
                    "declared as a numeric bound and, across the package and its test suite, "
                    "never compared against anything, never used in arithmetic, never passed as "
                    "a bound and never returned or carried as a value; nothing is held to it"
                ),
            )
        )
    return tuple(findings)


def the_refinements() -> tuple[Refinement, ...]:
    """Each narrowing of the detector, and the correct code that forced it.

    Every one was made because a flagged module turned out to be right. No finding counts are
    quoted per stage: the only honest count is the live one, which ``enforcement_census`` reports.
    """
    return (
        Refinement(
            number=1,
            rule="a bound must hold a numeric value, not a string",
            forced_by="prose constants whose names contain a bound word",
            example="ADDING_ARMS_DOES_NOT_RAISE_THE_CEILING, THE_FLOOR_IS_NOT_A_CEILING",
        ),
        Refinement(
            number=2,
            rule="enforcement is searched package-wide, not inside the declaring module",
            forced_by="a bound declared in one module and tested in another",
            example=(
                "DISSEMINATION_DETECTION_FLOOR_CELLS is declared in cd47_phagocytic_arm and "
                "tested in cd47_response_ratio"
            ),
        ),
        Refinement(
            number=3,
            rule="a bound used in arithmetic is applied by construction and needs no test",
            forced_by="an arm whose upper bound is built by multiplying the cap",
            example="hi = s_hi * SINGLE_AGENT_KILL_CEILING_PER_DAY in l4_joint_feasible_set",
        ),
        Refinement(
            number=4,
            rule=(
                "a bound passed as a parameter default is enforced under that name, and a "
                "trailing unit suffix is stripped before matching"
            ),
            forced_by="a cap tested under its parameter alias, and a dose rate read as a bound",
            example=(
                "SYSTEMIC_COMPLETION_CAP_DAYS is tested as 'window > cap_days'; the _PER_MIN in "
                "HBRT_DOSE_RATE_CGY_PER_MIN is 'per minute', not the bound word MIN"
            ),
        ),
        Refinement(
            number=5,
            rule=(
                "the test suite is part of the search, and a bound returned or passed as a call "
                "argument is carried data rather than a limit being ignored"
            ),
            forced_by=(
                "SINGLE_TRAIT_MARGIN_FLOOR, which this detector flagged and which is recomputed "
                "and asserted in the suite every run -- see the_near_miss_refinement_5_prevented"
            ),
            example=(
                "L10_MIN_COMPENSATORY_INHIBITION is returned in a dict; "
                "_RADIATION_RATE_FLOOR_PER_DAY is an Arm's rate"
            ),
        ),
        Refinement(
            number=6,
            rule=(
                "a bare trailing unit suffix is stripped as well as a '_PER_' one: 'MIN' at the "
                "end of a name is minutes, and a floor in this package is spelled MIN_X or "
                "X_FLOOR, never X_MIN"
            ),
            forced_by=(
                "report 195's measured microsomal half-lives, YODA1_HLM_HALF_LIFE_MIN and "
                "YODA1_MLM_HALF_LIFE_MIN, which the detector read as bounds and which are "
                "durations in minutes"
            ),
            example=(
                "YODA1_HLM_HALF_LIFE_MIN = 5.55 strips to YODA1_HLM_HALF_LIFE, which names no "
                "bound; the residual risk is stated in report 195 -- a floor spelled X_MIN would "
                "now be invisible, and no such constant exists in the package"
            ),
        ),
    )


def enforcement_census() -> dict[str, object]:
    """Live counts: how each declared bound is enforced, computed rather than quoted."""
    names = {name for name, _module in numeric_bounds()}
    return {
        "numeric_bounds_declared": len(names),
        "compared_somewhere": len(names & bounds_compared_anywhere()),
        "applied_by_construction": len(names & bounds_applied_by_construction()),
        "passed_as_a_parameter_bound": len(names & bounds_passed_as_parameter_defaults()),
        "carried_as_a_value": len(names & bounds_carried_as_values()),
        "unenforced": len(unenforced_bounds()),
        "note": "categories overlap; a bound may be enforced in more than one way",
    }


THE_NEAR_MISS: str = (
    "This detector flagged SINGLE_TRAIT_MARGIN_FLOOR = 1.6936 in combination_closure_search, and "
    "a first reading of it looked like the package's first real drift. Recomputed over every "
    "single-trait corner, the weakest is CNS:antigen_negative at 1.0990x the guarded bar, not "
    "CNS:adherent at 1.6936x, so the constant appeared to name the second-weakest corner while "
    "its comment claimed 'the weakest single-trait corner's margin'. It is not drift. The test "
    "suite recomputes that floor every run over a family that EXCLUDES antigen_negative -- "
    "'sum(1 for _, on in c.traits if on) <= 1 and not dict(c.traits)[\'antigen_negative\']' -- "
    "asserts the weakest is CNS:adherent, and pins it at 0.167662/day. The constant is correct "
    "inside its intended scope and is enforced; the scope simply lives in the test rather than in "
    "the comment. Had the detector not been widened to parse the suite, this report would have "
    "published a false drift claim and changed a correct constant. That is the same shape of "
    "error as report 141's -- acting on a quantity without consulting the bound that governs it -- "
    "committed while building the detector for it, and it is recorded rather than quietly fixed."
)


def the_near_miss_refinement_5_prevented() -> dict[str, object]:
    """The false drift claim this detector nearly made, and what caught it."""
    return {
        "constant": "SINGLE_TRAIT_MARGIN_FLOOR",
        "module": "combination_closure_search.py",
        "value": 1.6936,
        "corner_it_names": "CNS:adherent at 0.167662/day",
        "weakest_corner_overall": "CNS:antigen_negative at 1.0990x",
        "looked_like": "the package's first actual drift",
        "is_drift": False,
        "why_not": (
            "the suite recomputes the floor every run over a single-trait family that excludes "
            "antigen_negative, asserts the weakest is CNS:adherent, and pins it at 0.167662/day"
        ),
        "what_is_actually_imperfect": (
            "the constant's comment says 'the weakest single-trait corner's margin' without the "
            "antigen_negative exclusion the test applies, so the constant does not carry its own "
            "scope"
        ),
        "caught_by": "refinement 5, parsing the test suite",
        "note": THE_NEAR_MISS,
    }


NO_CLOSED_LYMPHOMA_ROUTE_COMMITS_THE_NINTH_FORM: str = (
    "Two of the six candidates surviving refinement 3 sat on CLOSED lymphoma routes: "
    "SINGLE_AGENT_KILL_CEILING_PER_DAY on L4 and L10_MIN_COMPENSATORY_INHIBITION on L10. Both are "
    "correct code. The L4 ceiling is applied by construction, multiplying the sensitive fraction "
    "to build the arm's upper bound, so a comparison would be redundant and its docstring already "
    "says the figure is 'not a canine measurement'. The L10 constant is a derived answer being "
    "reported -- the compensatory inhibition that closes the swept range -- not a cap on anything. "
    "Neither closure rests on a bound that nothing enforces. The nine CLOSED routes come through "
    "this form clean, which is a negative result and is recorded as one rather than passed over."
)

THE_CAP_IS_NOT_WRONG_IT_IS_UNAPPLIED_ACROSS_REPETITION: str = (
    "NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2 = 100.0 is accurate: the TUNEL apoptotic indices "
    "report 139 priced were measured in the same trial at that fluence, so the response the module "
    "uses is already the at-tolerance response and the cap is respected by the provenance of the "
    "figure. The defect is that the cap bounds a SINGLE exposure, the arm was only ever priced per "
    "exposure, and reports 141 and 143 then made repetition central to the L6 operator. No "
    "cumulative-fluence check exists anywhere in the package, so a course of sonodynamic cycles is "
    "never tested against the one tolerance figure the arm has. The constant is left in place and "
    "the gap is recorded; inventing a cumulative tolerance would stipulate a quantity no study in "
    "hand supplies."
)


def report_139_declared_a_cap_it_never_applied() -> dict[str, object]:
    """The one genuine finding, which is this author's own."""
    findings = unenforced_bounds()
    return {
        "n_unenforced": len(findings),
        "finding": findings[0].name if findings else None,
        "module": findings[0].module if findings else None,
        "from_report": "139, by the same author as this one",
        "is_a_wrong_number": False,
        "why_not": (
            "the apoptotic indices were measured in the same trial at that fluence, so the "
            "response priced is the at-tolerance response"
        ),
        "what_is_actually_missing": "a cumulative-fluence check across a course of cycles",
        "became_live_when": "reports 141 and 143 made repetition central to the L6 operator",
        "action_taken": "constant left in place, gap recorded",
        "why_not_fixed": (
            "assigning a cumulative tolerance would stipulate a quantity no study in hand "
            "supplies, which is the defect class in another costume"
        ),
        "note": THE_CAP_IS_NOT_WRONG_IT_IS_UNAPPLIED_ACROSS_REPETITION,
    }


def closed_lymphoma_routes_are_clean() -> dict[str, object]:
    """The directive's re-audit of the nine CLOSED routes, on this form."""
    unenforced = {finding.name for finding in unenforced_bounds()}
    return {
        "routes_audited": ("L1", "L2", "L3", "L4", "L5", "L7", "L8", "L9", "L10"),
        "candidates_on_closed_routes": (
            "SINGLE_AGENT_KILL_CEILING_PER_DAY (L4)",
            "L10_MIN_COMPENSATORY_INHIBITION (L10)",
            "SINGLE_TRAIT_MARGIN_FLOOR (combination engine)",
        ),
        "both_are_correct_code": True,
        "l4_ceiling_is": "applied by construction",
        "l10_constant_is": "a derived answer being reported, not a cap",
        "margin_floor_is": "recomputed and asserted in the test suite every run",
        "closed_route_findings": tuple(
            name
            for name in unenforced
            if name.startswith(("L1_", "L2_", "L3_", "L4_", "L5_", "L7_", "L8_", "L9_", "L10_"))
        ),
        "verdict": "CLEAN ON THIS FORM",
        "scope": "this form only; it decides enforcement, never correctness",
        "note": NO_CLOSED_LYMPHOMA_ROUTE_COMMITS_THE_NINTH_FORM,
    }


def coverage_after_this_detector() -> dict[str, object]:
    """Where the defect class stands now."""
    return {
        "forms_enumerated": 9,
        "forms_covered_syntactically": 4,
        "newly_covered": (
            "a numeric bound declared and never enforced -- the mechanically decidable sibling of "
            "report 142's ninth form"
        ),
        "still_on_review": 5,
        "what_this_one_cannot_see": (
            "the general ninth form: a returned count tested against a cap on that count, which "
            "needs the mapping from quantity to governing bound"
        ),
        "what_it_cannot_decide_at_all": "whether an enforced bound is compared against the right "
        "quantity, or whether its value is correct",
    }


def decide_bound_enforcement() -> dict[str, object]:
    """Decide the audit. No route moves."""
    return {
        "n_numeric_bounds": len(numeric_bounds()),
        "n_enforced": len(numeric_bounds()) - len(unenforced_bounds()),
        "n_unenforced": len(unenforced_bounds()),
        "closed_routes": closed_lymphoma_routes_are_clean()["verdict"],
        "coverage": coverage_after_this_detector()["forms_covered_syntactically"],
        "route_moved": False,
        "programme_verdict": "NOT DURABLE",
        "what_this_adds": (
            "a fourth syntactic check for the defect class, a clean bill for the nine CLOSED "
            "routes on that check, and one self-finding in report 139"
        ),
    }


def bound_enforcement_claim() -> Claim:
    """The graded claim. Not load-bearing: it audits code, not biology."""
    decision = decide_bound_enforcement()
    return Claim(
        name="bound-enforcement detector, and the CLOSED-route re-audit on the ninth form",
        statement=(
            f"Of {decision['n_numeric_bounds']} numeric bounds this package declares, "
            f"{decision['n_enforced']} are enforced -- compared, applied by construction, or "
            f"passed as a bound -- and {decision['n_unenforced']} is not: report 139's "
            "NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2, which is an accurate per-exposure figure "
            "with no cumulative-fluence check anywhere in the package. The nine CLOSED lymphoma "
            "routes come through this form clean: the two candidates on them are applied by "
            "construction and reported-as-an-answer respectively. Syntactic coverage of the defect "
            "class rises from three of nine to four of nine."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "abstract-syntax-tree audit of this package's own modules, reusing "
                "defect_class_audit's parser; refinements forced by l4_joint_feasible_set, "
                "cd47_response_ratio, l6_quadruple_intrathecal and radiotherapy_arm"
            ),
            note=NO_CLOSED_LYMPHOMA_ROUTE_COMMITS_THE_NINTH_FORM,
            scope="population",
            stipulated_inputs=(
                (
                    "the detector decides enforcement, never correctness: a bound compared "
                    "against the wrong quantity, or holding a wrong value, passes it"
                ),
                (
                    "bound-word matching is a name heuristic, so a numeric bound named without "
                    "one of those words is invisible to it; the count of bounds is a lower bound"
                ),
            ),
        ),
        load_bearing=False,
        tags=("audit", "defect-class", "negative-result", "report-144"),
    )
