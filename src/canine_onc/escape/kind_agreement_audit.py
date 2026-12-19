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
    "KindFinding",
    "KindTriage",
    "classify_name",
    "decide_kind_agreement",
    "kind_agreement_audit",
    "kind_agreement_census",
    "kind_agreement_scan",
    "kind_triage_table",
    "the_detector_reproduces_the_known_defect",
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
def kind_agreement_audit() -> dict[str, object]:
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
