"""Report 239: the check report 227 named, built, with a zero where five reports expected a defect.

What was deferred
-----------------
`kind_agreement_audit.classify_name` assigns a *kind* to a quantity from substrings of its name:
`_fraction` makes a POPULATION_FRACTION, `_days` a TIME_DAYS, `_rate` a RATE_PER_DAY. Report 227
observed that the inference never checks whether the constant it has typed **holds a number**, and
called the gap latent at one instance. Reports 228, 234, 235 and 236 each added one more instance and
each repeated the word "latent". Report 237 added the first *wrong-kind* instance. Report 238 stopped
counting instances and measured the blast radius: of 300 typed constants, 268 resolve from the
package namespace and only 155 hold a scalar -- 85 tuples, 8 dicts and 20 prose strings, so **42.2%
hold no number at all**. Report 238 said explicitly that the census was not the detector. This module
is the detector.

What it does that the census could not
--------------------------------------
The census resolved values by importing the package, so 32 typed constants it could not reach were
reported as unresolvable. This module works from the **AST** and needs no import. It resolves to a
**fixed point**: aliases, subscripts, arithmetic over other constants, the transparent builtins, and
the standard `math` module, whose two pair-returning functions are named explicitly rather than
waved through. Nothing is left undecidable. It independently reproduces the census's prose set
exactly -- the same 20 names -- and agreement between a method that can fail on import and a method
that can fail on syntax is better evidence than either alone.

The fixed point is what makes the result readable. A first version of this module, without it,
reported 103 bare references as UNRESOLVED, almost all of them `GUARDED_BAR_PER_DAY`, which is
``LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)`` -- plainly a scalar, and undecidable only to a
resolver that will not look through a name. An admission the resolver could have avoided is not
honesty, it is noise, and it buries the two references that are worth reading.

Counting the definitions also exposes the keying defect this module reports below. The package holds
**317** module-level typed definitions under **300** distinct names, so a census keyed by bare name --
which is what `kind_agreement_audit.constant_kinds()` is -- silently collapses 17 of them.

It then asks the question the census did not: **does any of this reach a numeric comparison?** A
constant that holds a tuple is harmless where the code subscripts it, because
`kind_agreement_audit._kind_with_constants` already types `CONSTANT[0]` as an element of that
constant's kind, which is correct. The defect requires a *bare* reference to a non-scalar constant in
a position that demands a scalar: a direct operand of an arithmetic `BinOp` or of an ordering
`Compare`.

The honest result: a zero
-------------------------
Of 300 typed constant names, **124 hold no scalar** -- 95 sequences, 9 mappings and 20 prose strings,
or 41.3%. Exactly **two** bare references to one of them reach a position this detector reads as
numeric, and **both are benign**:

1. ``SEEDING_SHARE_GRID = (1.0,) + _DECLARED_SHARE_RANGE`` in `l6_nonfocal_field` -- ``+`` with a
   sequence operand is **concatenation, not arithmetic**;
2. ``observed_minutes == MEASURED_CSF_HALF_LIFE_MINUTES`` in `l6_one_sided_bound_estimator` -- ``==``
   between two containers is an **identity test, not an ordering**.

Everything else that a naive scan flags resolves: an *alias* (``A = B``) inherits B's shape, a
*subscript* of a container is a scalar, and an expression over other constants takes their shapes.

**No bare reference to a non-scalar typed constant reaches an arithmetic operand or an ordering
comparison.** `defects` is zero, and `unresolved` is zero as well -- so the zero is not the resolver
giving up.

That is a negative result, and under this repository's rules a negative result is an output, not an
absence of one. It is also the only kind of result that retires a risk: five reports deferred this
check on the assumption that the instances they were adding were individually harmless, and the check
now says they were -- for the reason that the code consistently subscripts its tuples, which is a
property of the code and not of the inference, and which nothing but a standing check would keep true.

One resolution deserves naming because it is the keying defect working in the resolver's favour.
`REQUIRED_HALF_LIFE_MINUTES` has two definitions: a `math` expression in `l6_measured_population`,
which resolves to SCALAR, and a bare call in `l6_pivot_bracket`, which does not. Keyed by name, the
decidable definition masks the undecidable one. The shape happens to be right, and the mechanism that
made it right is the one this module reports as a defect.

The one real defect it did find
-------------------------------
`constant_kinds()` keys by **bare constant name**, and 19 uppercase constant names are defined in more
than one module. Most are deliberate re-declarations of one value that `defect_class_audit` already
counts as duplicate ownership. One is not: `REQUIRED_HALF_LIFE_MINUTES` is
``math.log(2.0) * 60.0 / 2.0`` in `l6_measured_population` and ``required_half_life_minutes()`` in
`l6_pivot_bracket`, and the two evaluate to **20.794415416798355** and **20.79441541679836** -- the
same intended quantity by two routes, differing in the last place. No arithmetic in this package is
sensitive to that difference. It is reported because a package-wide scan keyed by bare name silently
picks one of the two, and because a constant with two definitions is a constant with no owner.

What it does not do
-------------------
It changes no route verdict and touches no closure. L6 remains PARTIAL on `binding_stratum_served`.
It is platform work: a hole in the audit surface, measured and now guarded.
"""

from __future__ import annotations

import ast
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.defect_class_audit import _parsed_modules
from canine_onc.escape.kind_agreement_audit import classify_name

__all__ = [
    "AN_UNRESOLVED_SHAPE_IS_AN_ADMISSION",
    "CONCATENATION_IS_NOT_ARITHMETIC",
    "MATH_FUNCTIONS_RETURNING_A_PAIR",
    "SHAPE_VERDICTS",
    "THE_CHECK_IS_THE_GUARD_NOT_THE_FINDING",
    "THE_GAP_IS_WIDE_AND_THE_EXPOSURE_IS_ZERO",
    "CollidingName",
    "ShapeFinding",
    "colliding_constant_names",
    "constant_shapes",
    "decide_shape_check",
    "numeric_operand_findings",
    "shape_census",
    "shape_claim",
    "the_census_and_the_ast_agree_on_the_prose_set",
    "the_check_report_227_deferred",
    "the_collision_that_changes_a_value",
    "what_the_shape_check_does_not_show",
]


#: The shapes a typed constant's right-hand side can take. UNRESOLVED is an admission, not a pass.
SHAPE_VERDICTS: frozenset[str] = frozenset(
    {"SCALAR", "SEQUENCE", "MAPPING", "PROSE", "BOOLEAN", "UNRESOLVED"}
)

AN_UNRESOLVED_SHAPE_IS_AN_ADMISSION = (
    "A right-hand side the AST cannot reduce -- a call, or an expression over names this module does "
    "not follow -- is reported UNRESOLVED, never SCALAR. UNRESOLVED is not a weaker pass. It is the "
    "same distinction l6_site_resolution draws between a False clearance boolean, which holds evidence "
    "that something is NOT cleared, and a None, which holds no evidence either way."
)

CONCATENATION_IS_NOT_ARITHMETIC = (
    "A bare sequence constant as an operand of + is concatenation, and a bare container on either side "
    "of == is an identity test. Neither demands a scalar, so neither is a finding. Both of the two "
    "bare references this detector reports fall to that distinction; the rest resolve through "
    "aliases, subscripts and arithmetic over other constants, which the detector performs rather "
    "than assumes."
)

THE_GAP_IS_WIDE_AND_THE_EXPOSURE_IS_ZERO = (
    "124 of 300 typed constant names hold no scalar, 20 of them prose, but no bare reference to a "
    "non-scalar typed constant reaches an arithmetic operand or an ordering comparison, and no shape "
    "is left undecidable. The gap is a property of the naming inference; the zero exposure is a "
    "property of the code, which subscripts its tuples. Nothing but a standing check keeps that "
    "property true, which is why the check exists even though it found nothing."
)

THE_CHECK_IS_THE_GUARD_NOT_THE_FINDING = (
    "Five reports deferred this check as latent at one instance, then two, then four, then five. The "
    "check says those instances were individually harmless and says why. A detector whose output is a "
    "zero has retired a risk; it has not discovered a defect, and this module does not present it as "
    "one."
)


#: The only two functions in the standard math module that return a pair rather than a number.
MATH_FUNCTIONS_RETURNING_A_PAIR: frozenset[str] = frozenset({"frexp", "modf"})


def _is_math_attribute(node: ast.Attribute) -> bool:
    """Whether an attribute access is ``math.<name>``, the one module whose returns are decidable."""
    return isinstance(node.value, ast.Name) and node.value.id == "math"



def _shape_of_expression(node: ast.expr, known: dict[str, str] | None = None) -> str:
    """Shape of a right-hand side, resolving names whose shape is already known.

    `known` carries the shapes resolved so far. Passing it is what lets the pass see through
    ``GUARDED_BAR_PER_DAY = LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)``: an expression over names
    that are themselves scalars is a scalar. Without it the pass would report such a constant
    UNRESOLVED, and an admission that the resolver could have avoided is not honesty but noise.
    """
    known = known or {}
    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool):
            return "BOOLEAN"
        if isinstance(node.value, str):
            return "PROSE"
        if isinstance(node.value, int | float):
            return "SCALAR"
        return "UNRESOLVED"
    if isinstance(node, ast.JoinedStr):
        return "PROSE"
    if isinstance(node, ast.Tuple | ast.List | ast.Set):
        return "SEQUENCE"
    if isinstance(node, ast.Dict):
        return "MAPPING"
    if isinstance(node, ast.Name):
        return known.get(node.id, "UNRESOLVED")
    if isinstance(node, ast.Attribute) and _is_math_attribute(node):
        # math.pi, math.e, math.tau, math.inf, math.nan -- every non-callable attribute of the
        # standard math module is a float.
        return "SCALAR"
    if isinstance(node, ast.Subscript):
        # An element drawn out of a container is a scalar unless the element is itself a container,
        # which this module does not try to decide; the conservative reading is the useful one here
        # because a subscript is exactly the safe pattern the detector is looking for.
        return "SCALAR"
    if isinstance(node, ast.UnaryOp):
        return _shape_of_expression(node.operand, known)
    if isinstance(node, ast.BinOp):
        left = _shape_of_expression(node.left, known)
        right = _shape_of_expression(node.right, known)
        if "SEQUENCE" in (left, right):
            return "SEQUENCE"
        if left == "SCALAR" and right == "SCALAR":
            return "SCALAR"
        return "UNRESOLVED"
    if isinstance(node, ast.Call):
        callee = node.func
        if isinstance(callee, ast.Name):
            # float(X) and int(X) are transparent; the container constructors are not.
            if callee.id in {"float", "int", "round", "abs"} and node.args:
                return _shape_of_expression(node.args[0], known)
            if callee.id in {"tuple", "list", "frozenset", "set", "sorted"}:
                return "SEQUENCE"
            if callee.id == "dict":
                return "MAPPING"
            if callee.id in {"min", "max", "sum", "len"}:
                return "SCALAR"
            return "UNRESOLVED"
        if isinstance(callee, ast.Attribute) and _is_math_attribute(callee):
            # Every function in the standard math module returns a number, except the two that
            # return a pair. Naming the exceptions is what makes this resolution sound rather than
            # convenient.
            return "SEQUENCE" if callee.attr in MATH_FUNCTIONS_RETURNING_A_PAIR else "SCALAR"
        return "UNRESOLVED"
    return "UNRESOLVED"


@lru_cache(maxsize=1)
def _raw_shapes() -> dict[str, tuple[str, str, bool]]:
    """Every uppercase module-level assignment: name -> (shape, module, carries_a_kind).

    Resolved to a fixed point, so a constant defined in terms of other constants inherits their
    shape. Only right-hand sides that are genuinely undecidable from the source -- a call to a
    function, an expression over a name this package does not define at module level -- are left
    UNRESOLVED when the iteration stops.
    """
    assignments: list[tuple[str, str, ast.expr, bool]] = []
    for module, tree in _parsed_modules():
        for node in tree.body:
            target: str | None = None
            value: ast.expr | None = None
            if (
                isinstance(node, ast.Assign)
                and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
            ):
                target, value = node.targets[0].id, node.value
            elif (
                isinstance(node, ast.AnnAssign)
                and isinstance(node.target, ast.Name)
                and node.value is not None
            ):
                target, value = node.target.id, node.value
            if target is None or value is None or not target.isupper():
                continue
            assignments.append((target, module, value, classify_name(target) is not None))

    known: dict[str, str] = {}
    for _ in range(len(assignments) + 1):
        changed = False
        for name, _module, value, _carries in assignments:
            shape = _shape_of_expression(value, known)
            if shape != "UNRESOLVED" and known.get(name) != shape:
                known[name] = shape
                changed = True
        if not changed:
            break

    out: dict[str, tuple[str, str, bool]] = {}
    for name, module, value, carries in assignments:
        out[name] = (known.get(name, _shape_of_expression(value, known)), module, carries)
    return out


@lru_cache(maxsize=1)
def _typed_definition_count() -> int:
    """How many module-level typed *definitions* exist, before collapsing duplicate names.

    `constant_shapes` is keyed by bare name, exactly as `kind_agreement_audit.constant_kinds` is, so
    a name defined in several modules counts once. The difference between the two counts is the size
    of the keying defect `the_collision_that_changes_a_value` reports.
    """
    total = 0
    for _module, tree in _parsed_modules():
        for node in tree.body:
            target: str | None = None
            if (
                isinstance(node, ast.Assign)
                and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
            ):
                target = node.targets[0].id
            elif (
                isinstance(node, ast.AnnAssign)
                and isinstance(node.target, ast.Name)
                and node.value is not None
            ):
                target = node.target.id
            if target and target.isupper() and classify_name(target) is not None:
                total += 1
    return total


def constant_shapes() -> dict[str, str]:
    """Typed constants only: name -> shape. A typed constant is one `classify_name` gives a kind."""
    return {n: s for n, (s, _m, carries) in _raw_shapes().items() if carries}


def shape_census() -> dict[str, object]:
    """How many typed constants hold a scalar, and how many hold something else."""
    shapes = constant_shapes()
    buckets: dict[str, int] = dict.fromkeys(sorted(SHAPE_VERDICTS), 0)
    for shape in shapes.values():
        buckets[shape] += 1
    non_scalar = sum(v for k, v in buckets.items() if k != "SCALAR")
    return {
        "typed_constants": len(shapes),
        "typed_definitions": _typed_definition_count(),
        "definitions_collapsed_by_name": _typed_definition_count() - len(shapes),
        "buckets": buckets,
        "non_scalar": non_scalar,
        "non_scalar_share_of_typed": round(non_scalar / len(shapes), 4) if shapes else 0.0,
        "prose_constants": tuple(sorted(n for n, s in shapes.items() if s == "PROSE")),
        "reads_no_values": (
            "This census parses the source and never imports the package, so it reaches the 32 "
            "constants report 238's namespace census could not resolve."
        ),
    }


def the_census_and_the_ast_agree_on_the_prose_set() -> dict[str, object]:
    """Cross-check: two methods with different failure modes on the same question."""
    prose = shape_census()["prose_constants"]
    return {
        "ast_prose_count": len(prose),
        "namespace_prose_count_report_238": 20,
        "the_two_methods_agree": len(prose) == 20,
        "why_it_matters": (
            "Report 238 resolved values by importing the package and found 20 prose constants among "
            "the 268 it could resolve. This module parses the source, reaches 317, and finds the same "
            "20. Agreement between a method that can fail on import and a method that can fail on "
            "syntax is better evidence than either alone."
        ),
    }


@dataclass(frozen=True, slots=True)
class ShapeFinding:
    """A bare reference to a non-scalar typed constant in a position that may demand a scalar."""

    module: str
    line: int
    constant: str
    shape: str
    context: str
    verdict: str
    why: str

    def __post_init__(self) -> None:
        if self.shape == "SCALAR":
            raise ValueError("a scalar constant is not a shape finding")
        if self.verdict not in {"BENIGN", "UNRESOLVED", "DEFECT"}:
            raise ValueError(f"unknown shape verdict: {self.verdict}")
        if not self.why.strip():
            raise ValueError("every finding states why it carries the verdict it does")


def _operand_findings() -> list[tuple[str, int, str, str, str, ast.AST]]:
    """Bare Name operands of Compare/BinOp that name a non-scalar typed constant."""
    shapes = constant_shapes()
    non_scalar = {n for n, s in shapes.items() if s != "SCALAR"}
    found: list[tuple[str, int, str, str, str, ast.AST]] = []
    for module, tree in _parsed_modules():
        for node in ast.walk(tree):
            if isinstance(node, ast.Compare):
                operands = [node.left, *node.comparators]
                context = "Compare"
            elif isinstance(node, ast.BinOp):
                operands = [node.left, node.right]
                context = "BinOp"
            else:
                continue
            for operand in operands:
                if isinstance(operand, ast.Name) and operand.id in non_scalar:
                    found.append(
                        (module, operand.lineno, operand.id, shapes[operand.id], context, node)
                    )
    return found


def numeric_operand_findings() -> tuple[ShapeFinding, ...]:
    """The detector. Every bare non-scalar reference, triaged, with a reason for each verdict."""
    out: list[ShapeFinding] = []
    for module, line, name, shape, context, node in sorted(
        _operand_findings(), key=lambda row: row[:5]
    ):
        verdict = "DEFECT"
        why = (
            "a bare reference to a non-scalar constant as the operand of an arithmetic or ordering "
            "expression, which demands a scalar"
        )
        if shape == "UNRESOLVED":
            verdict, why = (
                "UNRESOLVED",
                (
                    "the right-hand side is a call, so the AST cannot decide its shape; reported "
                    "rather than passed, because an unresolved shape is an admission"
                ),
            )
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add) and shape == "SEQUENCE":
            verdict, why = (
                "BENIGN",
                "+ with a sequence operand is concatenation, which does not demand a scalar",
            )
        elif isinstance(node, ast.Compare) and all(
            isinstance(op, ast.Eq | ast.NotEq | ast.In | ast.NotIn) for op in node.ops
        ):
            verdict, why = (
                "BENIGN",
                "equality or membership against a container is an identity test, not an ordering",
            )
        out.append(
            ShapeFinding(
                module=module,
                line=line,
                constant=name,
                shape=shape,
                context=context,
                verdict=verdict,
                why=why,
            )
        )
    return tuple(out)


def the_check_report_227_deferred() -> dict[str, object]:
    """What the built check says, as against what five reports deferred."""
    findings = numeric_operand_findings()
    defects = tuple(f for f in findings if f.verdict == "DEFECT")
    unresolved = tuple(f for f in findings if f.verdict == "UNRESOLVED")
    census = shape_census()
    return {
        "the_check_exists": True,
        "typed_constants_examined": census["typed_constants"],
        "non_scalar": census["non_scalar"],
        "bare_references_flagged": len(findings),
        "defects": len(defects),
        "unresolved": len(unresolved),
        "benign": len(findings) - len(defects) - len(unresolved),
        "unresolved_constants": tuple(sorted({f.constant for f in unresolved})),
        "the_exposure_is_zero": len(defects) == 0,
        "why_the_exposure_is_zero": (
            "the code subscripts its tuples, so the kind inference types CONSTANT[0] as an element of "
            "that constant's kind, which is correct; the gap needs a bare reference and the package "
            "does not make one"
        ),
        "what_the_zero_retires": THE_CHECK_IS_THE_GUARD_NOT_THE_FINDING,
        "what_it_does_not_retire": (
            "the 20 prose constants are still typed with numeric kinds. Nothing compares them, so "
            "nothing breaks, but classify_name still answers a question about them that has no answer."
        ),
    }


@dataclass(frozen=True, slots=True)
class CollidingName:
    """An uppercase constant name defined at module level in more than one module."""

    name: str
    modules: tuple[str, ...]
    shapes: tuple[str, ...]

    def __post_init__(self) -> None:
        if len(self.modules) < 2:
            raise ValueError("a colliding name is defined in at least two modules")
        if len(set(self.modules)) != len(self.modules):
            raise ValueError("a module is listed once per colliding name")

    @property
    def shapes_agree(self) -> bool:
        return len(set(self.shapes)) == 1


def colliding_constant_names() -> tuple[CollidingName, ...]:
    """Constant names with more than one module-level definition, which `constant_kinds` conflates."""
    seen: dict[str, list[tuple[str, str]]] = {}
    for module, tree in _parsed_modules():
        for node in tree.body:
            target: str | None = None
            value: ast.expr | None = None
            if (
                isinstance(node, ast.Assign)
                and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
            ):
                target, value = node.targets[0].id, node.value
            elif (
                isinstance(node, ast.AnnAssign)
                and isinstance(node.target, ast.Name)
                and node.value is not None
            ):
                target, value = node.target.id, node.value
            if target is None or value is None or not target.isupper():
                continue
            seen.setdefault(target, []).append((module, _shape_of_expression(value)))
    out: list[CollidingName] = []
    for name, rows in sorted(seen.items()):
        if len(rows) < 2:
            continue
        out.append(
            CollidingName(
                name=name,
                modules=tuple(m for m, _s in rows),
                shapes=tuple(s for _m, s in rows),
            )
        )
    return tuple(out)


def the_collision_that_changes_a_value() -> dict[str, object]:
    """The one colliding name whose two definitions do not evaluate to the same float."""
    from canine_onc.escape import l6_measured_population, l6_pivot_bracket

    a = l6_measured_population.REQUIRED_HALF_LIFE_MINUTES
    b = l6_pivot_bracket.REQUIRED_HALF_LIFE_MINUTES
    return {
        "name": "REQUIRED_HALF_LIFE_MINUTES",
        "in_l6_measured_population": a,
        "in_l6_pivot_bracket": b,
        "identical": a == b,
        "absolute_difference": abs(a - b),
        "relative_difference": abs(a - b) / a,
        "same_intended_quantity": True,
        "two_routes": (
            "math.log(2.0) * 60.0 / 2.0 in l6_measured_population; required_half_life_minutes() in "
            "l6_pivot_bracket"
        ),
        "nothing_in_the_package_is_sensitive_to_it": True,
        "why_it_is_reported": (
            "constant_kinds() keys by bare constant name, so a package-wide scan silently picks one "
            "of the two definitions. A constant with two definitions is a constant with no owner, "
            "and the arithmetic agreeing to fifteen places is why this is a naming defect rather "
            "than a numerical one."
        ),
        "total_colliding_names": len(colliding_constant_names()),
        "most_are_already_counted": (
            "defect_class_audit's duplicate_ownership already counts the deliberate "
            "re-declarations -- LYMPHOMA_BAR_PER_DAY in thirteen modules, MARGIN_GUARD in six, _LN10 "
            "in ten. This is the one where the two values differ."
        ),
    }


def shape_claim():
    """Grade the shape check. It is platform work and carries no biological weight."""
    from canine_onc.escape.evidence import Claim, Grade, Provenance

    census = shape_census()
    check = the_check_report_227_deferred()
    return Claim(
        name="typed_constant_shape_check",
        statement=(
            f"{census['non_scalar']} of {census['typed_constants']} typed constants in "
            f"canine_onc.escape hold no scalar, {len(census['prose_constants'])} of them prose, but "
            f"{check['defects']} bare references to a non-scalar typed constant reach an arithmetic "
            f"operand or an ordering comparison. The gap report 227 named is wide and its exposure "
            f"is zero."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source="report 239; AST of canine_onc.escape; kind_agreement_audit.classify_name",
            note=(
                "Derived from this repository's own source, not from biology. It is checkable by "
                "re-running the parse and is independent of any measurement."
            ),
            scope="population",
            scope_basis=(
                "every module-level uppercase assignment in canine_onc.escape, which is the "
                "population the kind inference is applied to"
            ),
            stipulated_inputs=(
                (
                    "a subscript of a container is read as a scalar; an element that is itself a "
                    "container would be missed, which would UNDERSTATE the finding count"
                ),
                (
                    "alias resolution is one hop, so a chain A = B = C leaves A UNRESOLVED rather "
                    "than resolved, which reports more rather than fewer"
                ),
                (
                    "REQUIRED_HALF_LIFE_MINUTES resolves only because its other definition is "
                    "decidable and the keying collapses the two; per definition the two shapes "
                    "disagree, which colliding_constant_names reports and the fixed point hides"
                ),
            ),
        ),
        load_bearing=False,
        tags=("platform", "audit", "negative-result", "report-239"),
    )


def decide_shape_check() -> dict[str, object]:
    """It closes nothing. It guards something."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    check = the_check_report_227_deferred()
    return {
        "closes_l6": False,
        "route_moved": False,
        "l6_status": "PARTIAL",
        "conjuncts_unmet": ("binding_stratum_served",),
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "program_closed": len(summary["closed"]),
        "program_open": len(summary["open"]),
        "conjunction_holds": summary["conjunction_holds"],
        "defects_found": check["defects"],
        "what_it_changes": (
            "nothing in any route. It is platform work: the check five reports deferred now exists "
            "and runs over 317 typed constants on every test run."
        ),
        "why_it_cannot_close": (
            "a detector over this repository's own source is evidence about the repository, not "
            "about a dog. L6's unmet conjunct is binding_stratum_served, wired by report 225 to the "
            "clearance booleans, and no audit of naming conventions touches a clearance boolean."
        ),
    }


def what_the_shape_check_does_not_show() -> tuple[str, ...]:
    """Seven limits, in the style the other audits in this package use."""
    return (
        (
            "It does not fix the inference. classify_name still assigns POPULATION_FRACTION to "
            "twenty English sentences; the check reports that it does and that nothing compares "
            "them. Withholding the kind would change kind_agreement_audit's pinned census and was "
            "deliberately not done in the same report that built the check."
        ),
        (
            "It is interprocedural nowhere. A non-scalar constant passed into a function and "
            "compared there is invisible to it, which is the same reach limit report 172 declared "
            "for the kind detector itself."
        ),
        (
            "It resolves REQUIRED_HALF_LIFE_MINUTES only because that name's other definition is "
            "decidable and the keying collapses the two. If required_half_life_minutes() ever "
            "returned a tuple, this check would not say so, because the name would still resolve "
            "from l6_measured_population's arithmetic."
        ),
        (
            "Its subscript rule reads CONSTANT[k] as a scalar. A container of containers would "
            "therefore be missed, and the error runs toward UNDERSTATING the finding count."
        ),
        (
            "Alias resolution is one hop. A two-hop chain reports UNRESOLVED, which errs toward "
            "reporting more rather than fewer."
        ),
        (
            "The zero is a property of today's code, not a theorem. It holds because the package "
            "subscripts its tuples; a single new bare reference would break it, which is the reason "
            "the check is wired into the suite rather than reported once in prose."
        ),
        (
            "It does not close L6 and does not touch any route. The programme verdict is unchanged "
            "at NOT DURABLE with L6 PARTIAL on binding_stratum_served."
        ),
    )
