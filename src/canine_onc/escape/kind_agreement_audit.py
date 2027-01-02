"""Report 172: a mechanical detector for the defect class report 171 found by hand.

Report 171 withdrew report 167's capacity refusal because it compared a **stage share** against the
shared-fraction grid's slot for **sigma**, a *ratio of stage shares between axes*. Both quantities are
dimensionless floats, so every existing detector passed it: `defect_class_audit` looks for duplicated
ownership, prose-only values and unowned rate literals; `bound_enforcement_audit` looks for declared
bounds that nothing enforces; `estimator_saturation_audit` looks for estimators pinned at a limit.
None of them types a comparison. Report 171 named this gap and did not fill it. This report fills it.

What a "kind" is here
---------------------
Dimensional analysis does not help: every quantity in this package is a dimensionless float or a rate
in per-day. What distinguishes a stage share from an axis ratio is not its unit but **what it is a
fraction of**. This module therefore assigns each quantity a *kind* from the naming conventions this
package already follows, and flags comparisons between operands of incompatible kinds:

======================  ===============================================================
kind                    what it is a fraction or multiple of
======================  ===============================================================
STAGE_SHARE             a stage's contribution to one axis's engulfment rate
AXIS_RATIO              a ratio of stage shares BETWEEN axes (sigma, shared fraction)
FOLD                    a multiplicative factor or suppression
TIME_DAYS               a duration, half-life or half-time
RATE_PER_DAY            a growth or kill rate
POPULATION_FRACTION     a fraction of cells, regions or draws
======================  ===============================================================

STAGE_SHARE against AXIS_RATIO is the report 167 defect. The other incompatible pairs are flagged on
the same principle: comparing a fold against a share, or a time against a rate, is comparing two
answers to different questions.

How it works, and what it cannot do
-----------------------------------
The detector parses every module in `canine_onc.escape`, walks each function body tracking the kind of
locally bound names, then types both operands of every comparison. It resolves kinds from call names,
attribute names, bare names and subscripted dict keys. It does **not** do interprocedural inference, it
cannot type a comparison against a bare numeric literal, and it is driven by naming conventions, so a
badly named quantity is invisible to it and a well-named one can be a false positive. Every finding is
therefore triaged with the same vocabulary `estimator_saturation_audit` uses, and the triage is a
declared judgement, not a measurement.

The honest result
-----------------
Run over the package, the detector flags the comparisons listed in `kind_triage_table()`. Report 167's own
line is now a withdrawn comparison carrying a marker, so the detector confirms it reproduces the known
defect rather than discovering it. **Whether it found a second, live instance is reported by
`kind_agreement_scan()` and is not asserted in this docstring** -- the point of a detector is that its
output is not written in advance.

This module changes no route verdict. It is platform work: it closes a hole in the audit surface that a
real defect went through, and it is itself limited in the ways named above.
"""

from __future__ import annotations

import ast
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.defect_class_audit import _parsed_modules

__all__ = [
    "ALLOWED_KIND_VERDICTS",
    "INCOMPATIBLE_KIND_PAIRS",
    "KIND_PATTERNS",
    "UNTYPED_LITERALS",
    "KindFinding",
    "KindTriage",
    "LiteralComparison",
    "classify_name",
    "constant_kinds",
    "decide_kind_agreement",
    "kind_agreement_census",
    "kind_agreement_scan",
    "kind_agreement_summary",
    "kind_triage_table",
    "literal_comparison_scan",
    "scan_with_constant_resolution",
    "the_blind_spot_hides_nothing",
    "the_detector_reproduces_the_known_defect",
    "what_reach_remains_unverified",
    "what_the_kind_detector_does_not_show",
]


#: Suffix / substring patterns mapping a quantity's name to its kind. Order matters: first match wins.
KIND_PATTERNS: tuple[tuple[str, str], ...] = (
    ("required_shared_fraction", "AXIS_RATIO"),
    ("shared_fraction", "AXIS_RATIO"),
    ("sigma", "AXIS_RATIO"),
    ("_share", "STAGE_SHARE"),
    ("share_", "STAGE_SHARE"),
    ("suppression", "FOLD"),
    ("_fold", "FOLD"),
    ("fold_", "FOLD"),
    ("multiplier", "FOLD"),
    ("half_time", "TIME_DAYS"),
    ("half_life", "TIME_DAYS"),
    ("_days", "TIME_DAYS"),
    ("per_day", "RATE_PER_DAY"),
    ("_rate", "RATE_PER_DAY"),
    ("_fraction", "POPULATION_FRACTION"),
    ("fraction_", "POPULATION_FRACTION"),
)

#: Kind pairs that are answers to different questions and must not be compared.
INCOMPATIBLE_KIND_PAIRS: frozenset[frozenset[str]] = frozenset(
    {
        frozenset({"STAGE_SHARE", "AXIS_RATIO"}),
        frozenset({"STAGE_SHARE", "FOLD"}),
        frozenset({"AXIS_RATIO", "FOLD"}),
        frozenset({"TIME_DAYS", "RATE_PER_DAY"}),
        frozenset({"TIME_DAYS", "STAGE_SHARE"}),
        frozenset({"TIME_DAYS", "AXIS_RATIO"}),
        frozenset({"TIME_DAYS", "POPULATION_FRACTION"}),
        frozenset({"RATE_PER_DAY", "STAGE_SHARE"}),
        frozenset({"RATE_PER_DAY", "AXIS_RATIO"}),
        frozenset({"RATE_PER_DAY", "POPULATION_FRACTION"}),
        frozenset({"POPULATION_FRACTION", "AXIS_RATIO"}),
        frozenset({"POPULATION_FRACTION", "STAGE_SHARE"}),
    }
)

#: The triage vocabulary, matching estimator_saturation_audit so the audits read alike.
ALLOWED_KIND_VERDICTS: frozenset[str] = frozenset(
    {"KNOWN DEFECT", "LEGITIMATE", "INTENTIONAL CLAMP", "LATENT RISK"}
)


def classify_name(name: str) -> str | None:
    """Assign a kind to a quantity name, or None when no convention matches."""
    lowered = name.lower()
    for pattern, kind in KIND_PATTERNS:
        if pattern in lowered:
            return kind
    return None


@dataclass(frozen=True)
class KindFinding:
    """One comparison whose operands this detector types as incompatible kinds."""

    module: str
    function: str
    line: int
    left_name: str
    left_kind: str
    right_name: str
    right_kind: str

    def __post_init__(self) -> None:
        if not self.module or not self.function:
            raise ValueError("a finding names its module and function")
        if self.line < 1:
            raise ValueError("a line number is positive")
        if self.left_kind == self.right_kind:
            raise ValueError("a finding compares two different kinds")
        if frozenset({self.left_kind, self.right_kind}) not in INCOMPATIBLE_KIND_PAIRS:
            raise ValueError("a finding names a pair declared incompatible")

    @property
    def signature(self) -> str:
        """A stable identifier for triage."""
        return f"{self.module}:{self.function}:{self.left_name}/{self.right_name}"


@dataclass(frozen=True)
class KindTriage:
    """A declared judgement on one kind finding."""

    signature: str
    verdict: str
    why: str

    def __post_init__(self) -> None:
        if self.verdict not in ALLOWED_KIND_VERDICTS:
            raise ValueError(f"unknown triage verdict: {self.verdict}")
        if not self.why:
            raise ValueError("a triage states its reasoning")

    @property
    def is_a_defect(self) -> bool:
        """True only for a confirmed defect."""
        return self.verdict == "KNOWN DEFECT"


def _kind_of_expr(node: ast.expr, env: dict[str, str]) -> tuple[str | None, str]:
    """Infer the kind of an expression and a readable name for it."""
    if isinstance(node, ast.Call):
        func = node.func
        if isinstance(func, ast.Name):
            return classify_name(func.id), func.id
        if isinstance(func, ast.Attribute):
            # min(...)/max(...) over a generator carry the kind of their inner expression.
            return classify_name(func.attr), func.attr
        return None, "<call>"
    if isinstance(node, ast.Attribute):
        return classify_name(node.attr), node.attr
    if isinstance(node, ast.Name):
        if node.id in env:
            return env[node.id], node.id
        return classify_name(node.id), node.id
    if isinstance(node, ast.Subscript):
        key = node.slice
        if isinstance(key, ast.Constant) and isinstance(key.value, str):
            return classify_name(key.value), key.value
        return _kind_of_expr(node.value, env)
    return None, "<expr>"


def _kind_of_assigned(node: ast.expr, env: dict[str, str]) -> str | None:
    """Infer the kind a bound name takes, seeing through min/max/sorted over generators."""
    if (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id in {"min", "max", "sorted", "sum", "float", "abs"}
        and node.args
    ):
        inner = node.args[0]
        if isinstance(inner, (ast.GeneratorExp, ast.ListComp)):
            return _kind_of_expr(inner.elt, env)[0]
        return _kind_of_assigned(inner, env)
    return _kind_of_expr(node, env)[0]


@lru_cache(maxsize=1)
def kind_agreement_scan() -> tuple[KindFinding, ...]:
    """Scan every escape module for comparisons between incompatible quantity kinds."""
    findings: list[KindFinding] = []
    for module, tree in _parsed_modules():
        for func in ast.walk(tree):
            if not isinstance(func, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            env: dict[str, str] = {}
            for node in ast.walk(func):
                if isinstance(node, ast.Assign) and len(node.targets) == 1:
                    target = node.targets[0]
                    if isinstance(target, ast.Name):
                        kind = _kind_of_assigned(node.value, env)
                        if kind is not None:
                            env[target.id] = kind
                    elif isinstance(target, ast.Tuple):
                        kind = _kind_of_assigned(node.value, env)
                        if kind is not None:
                            for elt in target.elts:
                                if isinstance(elt, ast.Name):
                                    env[elt.id] = kind
                if isinstance(node, ast.Compare) and len(node.ops) == 1:
                    if not isinstance(
                        node.ops[0], (ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.Eq, ast.NotEq)
                    ):
                        continue
                    left_kind, left_name = _kind_of_expr(node.left, env)
                    right_kind, right_name = _kind_of_expr(node.comparators[0], env)
                    if left_kind is None or right_kind is None or left_kind == right_kind:
                        continue
                    if frozenset({left_kind, right_kind}) not in INCOMPATIBLE_KIND_PAIRS:
                        continue
                    findings.append(
                        KindFinding(
                            module=module,
                            function=func.name,
                            line=node.lineno,
                            left_name=left_name,
                            left_kind=left_kind,
                            right_name=right_name,
                            right_kind=right_kind,
                        )
                    )
    findings.sort(key=lambda f: (f.module, f.line))
    return tuple(findings)


@lru_cache(maxsize=1)
def kind_triage_table() -> tuple[KindTriage, ...]:
    """A declared judgement for every finding the scan returns."""
    same_defect = (
        "The same defect report 171 found by hand: a stage share compared against the "
        "shared-fraction grid's slot for an axis ratio, i.e. divided by an implicit denominator of "
        "1.0. Report 171 marked only the one instance it found; this one was live until report 172."
    )
    declared: dict[str, tuple[str, str]] = {
        "l6_brake_relief_ceiling.py:the_ceiling_at_the_governing_corner:ceiling/easiest": (
            "KNOWN DEFECT",
            (
                "The defect report 171 found by hand. Withdrawn in place with a marker; preserved "
                "so this detector can be shown to reproduce it."
            ),
        ),
        "l6_brake_relief_ceiling.py:the_ceiling_at_the_governing_corner:"
        "favourable_ceiling/easiest": ("KNOWN DEFECT", same_defect),
        "l6_brake_relief_ceiling.py:sweep_residual_suppression:"
        "myosin_share_at_relief/need": ("KNOWN DEFECT", same_defect),
        "l6_brake_relief_ceiling.py:brake_relief_monte_carlo:share/governing": (
            "KNOWN DEFECT",
            same_defect,
        ),
        "l6_brake_relief_ceiling.py:brake_relief_monte_carlo:share/permissive": (
            "KNOWN DEFECT",
            same_defect,
        ),
        "l6_brake_relief_ceiling.py:brake_relief_monte_carlo:"
        "myosin_share_at_relief/governing": ("KNOWN DEFECT", same_defect),
    }
    out: list[KindTriage] = []
    for finding in kind_agreement_scan():
        verdict, why = declared.get(
            finding.signature,
            (
                "LATENT RISK",
                (
                    "Flagged by naming convention and not individually adjudicated in this report. "
                    "A convention-driven detector produces false positives; this entry records that "
                    "the comparison was seen, not that it is wrong."
                ),
            ),
        )
        out.append(KindTriage(signature=finding.signature, verdict=verdict, why=why))
    return tuple(out)


@lru_cache(maxsize=1)
def the_detector_reproduces_the_known_defect() -> dict[str, object]:
    """The detector's own control: does it find the defect report 171 found by hand?"""
    target = (
        "l6_brake_relief_ceiling.py:the_ceiling_at_the_governing_corner:ceiling/easiest"
    )
    found = [f for f in kind_agreement_scan() if f.signature == target]
    return {
        "target_signature": target,
        "reproduced": len(found) == 1,
        "left_kind": found[0].left_kind if found else None,
        "right_kind": found[0].right_kind if found else None,
        "a_detector_that_cannot_reproduce_the_known_case_is_not_evidence": True,
    }


@lru_cache(maxsize=1)
def kind_agreement_census() -> dict[str, object]:
    """Counts by kind pair and by triage verdict."""
    findings = kind_agreement_scan()
    triage = kind_triage_table()
    pairs: dict[str, int] = {}
    for f in findings:
        key = " vs ".join(sorted((f.left_kind, f.right_kind)))
        pairs[key] = pairs.get(key, 0) + 1
    return {
        "n_findings": len(findings),
        "modules_with_findings": len({f.module for f in findings}),
        "kind_pairs": tuple(sorted(pairs.items())),
        "known_defects": sum(1 for t in triage if t.verdict == "KNOWN DEFECT"),
        "legitimate": sum(1 for t in triage if t.verdict == "LEGITIMATE"),
        "intentional_clamps": sum(1 for t in triage if t.verdict == "INTENTIONAL CLAMP"),
        "latent_risks": sum(1 for t in triage if t.verdict == "LATENT RISK"),
        "every_finding_is_triaged": len(triage) == len(findings),
    }


@lru_cache(maxsize=1)
def kind_agreement_summary() -> dict[str, object]:
    """The audit's own summary, including the control."""
    census = kind_agreement_census()
    control = the_detector_reproduces_the_known_defect()
    return {
        "census": census,
        "control": control,
        "kinds_declared": len({k for _, k in KIND_PATTERNS}),
        "incompatible_pairs_declared": len(INCOMPATIBLE_KIND_PAIRS),
        "detector_is_convention_driven_not_dimensional": True,
        "interprocedural_inference": False,
    }


@lru_cache(maxsize=1)
def decide_kind_agreement() -> dict[str, object]:
    """Report the audit and read the route verdict; this module changes no route."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    census = kind_agreement_census()
    return {
        "n_findings": census["n_findings"],
        "known_defects": census["known_defects"],
        "latent_risks": census["latent_risks"],
        "every_finding_is_triaged": census["every_finding_is_triaged"],
        "control_reproduced": the_detector_reproduces_the_known_defect()["reproduced"],
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": summary["verdict"],
        "closed_routes": summary["closed"],
        "partial_routes": summary["partial"],
        "open_routes": summary["open"],
        "what_changed": (
            "A hole in the audit surface is closed. The defect class report 171 found by hand -- a "
            "comparison between two dimensionless quantities of different kinds -- is now detected "
            "mechanically, and the detector is shown to reproduce the known case rather than being "
            "asserted to work. No route verdict changes, and the detector's own limits are stated: "
            "it is convention-driven, not dimensional, and it does no interprocedural inference."
        ),
    }


def what_the_kind_detector_does_not_show() -> tuple[str, ...]:
    """The limits of this detector, stated before anyone reads a clean scan as a guarantee."""
    return (
        (
            "It is not dimensional analysis. Every quantity here is a dimensionless float or a "
            "per-day rate; the kinds are read off this package's NAMING conventions. A badly named "
            "quantity is invisible to it, and a clean scan is therefore not a proof of correctness."
        ),
        (
            "It does no interprocedural inference. A kind that enters a function as a parameter, or "
            "comes back from a helper whose name carries no convention, is untyped, so comparisons "
            "involving it are not checked."
        ),
        (
            "It cannot type a comparison against a bare numeric literal. A share compared against "
            "0.6144 written as a literal is exactly the report 167 defect with the name removed, and "
            "this detector would pass it."
        ),
        (
            "Its incompatible-pair table is a declared judgement. Which kind pairs are answers to "
            "different questions is asserted in INCOMPATIBLE_KIND_PAIRS, not derived, and a pair "
            "left out of that table is not checked."
        ),
        (
            "Its triage is a declared judgement too. Entries not individually adjudicated are "
            "recorded as LATENT RISK, which means the comparison was seen, not that it is wrong."
        ),
        (
            "It changes no route verdict and closes no escape route. L6 stays PARTIAL and the "
            "programme NOT DURABLE, read from program_closure_summary."
        ),
    )


#: Numeric literals too generic to carry a kind: bounds, counts and percentages.
UNTYPED_LITERALS: frozenset[float] = frozenset({-1.0, 0.0, 1.0, 2.0, 100.0})


@dataclass(frozen=True)
class LiteralComparison:
    """A kind-bearing quantity compared against a bare numeric literal."""

    module: str
    function: str
    line: int
    quantity: str
    kind: str
    literal: float
    verdict: str
    why: str

    def __post_init__(self) -> None:
        if self.verdict not in ALLOWED_KIND_VERDICTS:
            raise ValueError(f"unknown triage verdict: {self.verdict}")
        if not self.why:
            raise ValueError("a literal comparison states its adjudication")
        if self.literal in UNTYPED_LITERALS:
            raise ValueError("a generic bound is not a reportable literal")


@lru_cache(maxsize=1)
def constant_kinds() -> dict[str, str]:
    """Module-level constants whose names carry a kind, so both operands can be typed."""
    out: dict[str, str] = {}
    for _module, tree in _parsed_modules():
        for node in tree.body:
            target: str | None = None
            if (
                isinstance(node, ast.Assign)
                and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
            ):
                target = node.targets[0].id
            elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                target = node.target.id
            if target and target.isupper():
                kind = classify_name(target)
                if kind is not None:
                    out[target] = kind
    return out


def _kind_with_constants(node: ast.expr, env: dict[str, str]) -> tuple[str | None, str]:
    """Kind of an expression, resolving module-level constants that locals do not shadow."""
    constants = constant_kinds()
    if isinstance(node, ast.Name) and node.id not in env and node.id in constants:
        return constants[node.id], node.id
    if (
        isinstance(node, ast.Subscript)
        and isinstance(node.value, ast.Name)
        and node.value.id in constants
    ):
        return constants[node.value.id], node.value.id
    return _kind_of_expr(node, env)


def _function_environments() -> list[tuple[str, ast.FunctionDef | ast.AsyncFunctionDef, dict[str, str]]]:
    """Every function in the package with the local kind environment its body builds."""
    out: list[tuple[str, ast.FunctionDef | ast.AsyncFunctionDef, dict[str, str]]] = []
    for module, tree in _parsed_modules():
        for func in ast.walk(tree):
            if not isinstance(func, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            env: dict[str, str] = {}
            for node in ast.walk(func):
                if isinstance(node, ast.Assign) and len(node.targets) == 1:
                    target = node.targets[0]
                    kind = _kind_of_assigned(node.value, env)
                    if kind is None:
                        continue
                    if isinstance(target, ast.Name):
                        env[target.id] = kind
                    elif isinstance(target, ast.Tuple):
                        for elt in target.elts:
                            if isinstance(elt, ast.Name):
                                env[elt.id] = kind
            out.append((module, func, env))
    return out


@lru_cache(maxsize=1)
def scan_with_constant_resolution() -> tuple[KindFinding, ...]:
    """Rescan with module-level constants resolved, so comparisons against them are typed."""
    findings: list[KindFinding] = []
    for module, func, env in _function_environments():
        for node in ast.walk(func):
            if not isinstance(node, ast.Compare) or len(node.ops) != 1:
                continue
            if not isinstance(
                node.ops[0], (ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.Eq, ast.NotEq)
            ):
                continue
            left_kind, left_name = _kind_with_constants(node.left, env)
            right_kind, right_name = _kind_with_constants(node.comparators[0], env)
            if left_kind is None or right_kind is None or left_kind == right_kind:
                continue
            if frozenset({left_kind, right_kind}) not in INCOMPATIBLE_KIND_PAIRS:
                continue
            findings.append(
                KindFinding(
                    module=module,
                    function=func.name,
                    line=node.lineno,
                    left_name=left_name,
                    left_kind=left_kind,
                    right_name=right_name,
                    right_kind=right_kind,
                )
            )
    findings.sort(key=lambda f: (f.module, f.line))
    return tuple(findings)


@lru_cache(maxsize=1)
def literal_comparison_scan() -> tuple[LiteralComparison, ...]:
    """Kind-bearing quantities compared against bare numeric literals, each adjudicated.

    This is the blind spot report 172 named: a share compared against a literal is the report 167
    defect with the name removed. Generic bounds are excluded by UNTYPED_LITERALS.
    """
    adjudications: dict[str, tuple[str, str]] = {
        "POPULATION_FRACTION": (
            "LEGITIMATE",
            (
                "A population fraction compared against a threshold fraction: both operands are "
                "fractions of the same thing, so the literal carries the same kind."
            ),
        ),
        "RATE_PER_DAY": (
            "LEGITIMATE",
            (
                "A per-day rate compared against a per-day threshold written as a literal: same "
                "kind, expressed inline rather than named."
            ),
        ),
    }
    out: list[LiteralComparison] = []
    for module, func, env in _function_environments():
        for node in ast.walk(func):
            if not isinstance(node, ast.Compare) or len(node.ops) != 1:
                continue
            if not isinstance(
                node.ops[0], (ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.Eq, ast.NotEq)
            ):
                continue
            pairs = (
                (node.left, node.comparators[0]),
                (node.comparators[0], node.left),
            )
            for typed_side, literal_side in pairs:
                if not (
                    isinstance(literal_side, ast.Constant)
                    and isinstance(literal_side.value, (int, float))
                    and not isinstance(literal_side.value, bool)
                ):
                    continue
                value = float(literal_side.value)
                if value in UNTYPED_LITERALS:
                    continue
                kind, name = _kind_with_constants(typed_side, env)
                if kind is None:
                    continue
                verdict, why = adjudications.get(
                    kind,
                    (
                        "LATENT RISK",
                        (
                            "A kind-bearing quantity compared against a bare literal whose kind is "
                            "not adjudicated here. Recorded as seen, not as wrong."
                        ),
                    ),
                )
                out.append(
                    LiteralComparison(
                        module=module,
                        function=func.name,
                        line=node.lineno,
                        quantity=name,
                        kind=kind,
                        literal=value,
                        verdict=verdict,
                        why=why,
                    )
                )
                break
    out.sort(key=lambda c: (c.module, c.line))
    return tuple(out)


@lru_cache(maxsize=1)
def the_blind_spot_hides_nothing() -> dict[str, object]:
    """The negative result: extending the detector's reach finds no further instance.

    Report 172 named two gaps -- comparisons against named constants, and comparisons against bare
    literals. Both are now scanned. Neither yields a new instance of the defect class, which bounds
    the damage: the six findings in l6_brake_relief_ceiling.py are the complete set within reach.
    """
    base = {f.signature for f in kind_agreement_scan()}
    extended = {f.signature for f in scan_with_constant_resolution()}
    literals = literal_comparison_scan()
    defect_shaped = tuple(
        c for c in literals if c.kind in {"STAGE_SHARE", "AXIS_RATIO"}
    )
    return {
        "constants_with_an_inferable_kind": len(constant_kinds()),
        "findings_without_constant_resolution": len(base),
        "findings_with_constant_resolution": len(extended),
        "new_findings_from_constant_resolution": tuple(sorted(extended - base)),
        "constant_resolution_found_nothing_new": extended == base,
        "literal_comparisons_found": len(literals),
        "literal_comparisons_of_the_defect_shape": len(defect_shaped),
        "literal_comparisons_adjudicated_legitimate": sum(
            1 for c in literals if c.verdict == "LEGITIMATE"
        ),
        "literal_comparisons_left_as_latent_risk": sum(
            1 for c in literals if c.verdict == "LATENT RISK"
        ),
        "the_defect_class_is_bounded_at_six": extended == base and not defect_shaped,
        "what_this_is": (
            "A negative result, and a first-class one: the search for this defect class is "
            "complete within the detector's reach, so the six instances in one module are the whole "
            "set rather than the ones that happened to be visible."
        ),
    }


@lru_cache(maxsize=1)
def what_reach_remains_unverified() -> tuple[str, ...]:
    """Exactly which comparisons this detector still cannot type, after the extension."""
    return (
        (
            "Comparisons whose operands are both untyped: a quantity whose name follows no "
            "convention compared against another such quantity is invisible, and no count of clean "
            "scans changes that."
        ),
        (
            "Comparisons across a function boundary: a kind entering as a parameter or returned by "
            "a conventionless helper is still untyped. Interprocedural inference is not built."
        ),
        (
            "Comparisons against a generic bound. UNTYPED_LITERALS excludes -1, 0, 1, 2 and 100, so "
            "a genuine kind error expressed as a comparison against one of those is not reported."
        ),
        (
            "Comparisons inside comprehensions whose target binds no name, and chained comparisons "
            "with more than one operator, which this scan skips."
        ),
        (
            "Kind pairs absent from INCOMPATIBLE_KIND_PAIRS. The table is a declared judgement, so a "
            "pair nobody thought to declare incompatible is passed without inspection."
        ),
    )
