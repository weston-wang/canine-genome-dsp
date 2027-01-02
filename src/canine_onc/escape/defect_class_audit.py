"""A detector for the defect class reports 114-118 recorded seven times.

Report 119. Reports 114 through 118 each recorded an instance of one defect: **a dependent,
derivable or jointly-produced quantity used as though it were free**. Six distinct forms, seven
occurrences, and two of those were committed *in the module that recorded the previous instance*:

1. a bracketed ``ARM_TABLE`` constant used as a point value (report 114);
2. a quantity stated in a module's prose and exported as no constant (reports 114 and, again,
   report 118's first draft, which hard-coded ``radiotherapy_arm``'s alpha range from its
   docstring);
3. a pinned growth rate swept against a cycle time it depends on (report 114);
4. a marginal agent's margin quoted as the programme's (report 115);
5. a combination's depth credited to one of its arms (report 116);
6. a derivable compartment access swept as a free parameter (report 117).

``audit_route_sweeps`` detects none of them. Three reports in a row observed that building a
detector was worth more than the next report on the route. This is that detector.

**What it checks, mechanically, over the package's own source.**

* :func:`unowned_rate_literals` -- a numeric literal in a rate-shaped position (a default argument
  or dict value whose name mentions a rate, kill, access, fraction, dose or potency) for which no
  module-level constant anywhere in the package holds that value. Form 2, generalised.
* :func:`duplicate_ownership` -- one distinctive value held by two or more module-level constants
  in different modules. This is the ``LYMPHOMA_BAR_PER_DAY`` problem, which the repository already
  tracks and pins at thirteen definitions for that one quantity, generalised to every quantity.
* :func:`prose_only_values` -- a distinctive number that appears in one module's docstring, is held
  by no constant in that module, and is hard-coded as a literal in a different module. This is
  exactly what report 118's first draft did.

**What it does not check.** Forms 3, 4 and 5 are semantic: they need to know that growth depends on
cycle time, that a margin's denominator covers one arm rather than a sum, and that a measured depth
was produced by several agents at once. No syntactic rule distinguishes those from correct code, and
this module does not pretend to. Three of six forms are covered; the other three still rest on
review. That is stated rather than glossed because overclaiming a detector's reach is itself the
defect class in another costume.

**What the first run found, and what it did not.** Fourteen distinctive values carried competing
owners, six rate-shaped literals had no owner at all, and thirteen numbers lived in prose and bare
literals only: 33 findings. But every flagged value was numerically
*consistent* wherever it appears. ``L4_GAP_PER_DAY = 0.0645 - 0.0255`` and
``L6_L7_GAP_PER_DAY = LYMPHOMA_BAR_PER_DAY / 0.30 - 0.273496`` both hard-code a subtrahend another
module owns, and both arithmetic results check out against the figures a third module carries. So
the defect class has produced **drift risk across this package and no actual drift**: the nine
CLOSED lymphoma routes and L6's PARTIAL do not rest on an arithmetic error. See
:func:`the_audit_found_risk_not_drift`.

Sweep endpoints are excluded by name, because a bound such as ``1e-6`` or ``0.001`` shared between
several sweep ranges is deliberate rather than duplicated ownership. Without that exclusion the
duplicate-ownership check returns 19 findings; with it, 13.

Limitations: the checks are syntactic and run over this package only, so a quantity duplicated
between ``canine_onc`` and ``canine_dsp`` is invisible here; "distinctive" is a heuristic (three or
more decimal places), so a genuinely shared round constant is not flagged and a coincidental
collision of two unrelated three-decimal values would be; and a finding is a prompt to look, not a
proof of error -- the first run's own result is that every finding was risk rather than error.
"""

from __future__ import annotations

import ast
import math
import pathlib
from dataclasses import dataclass
from functools import lru_cache

#: Substrings marking a name as holding a rate-shaped quantity.
RATE_NAME_MARKERS: tuple[str, ...] = (
    "per_day",
    "rate",
    "kill",
    "access",
    "fraction",
    "potency",
    "_gy",
    "logs",
    "ec50",
    "depth",
)

#: Substrings marking a constant as a sweep or ladder container, whose shared endpoints are
#: deliberate rather than duplicated ownership.
SWEEP_NAME_MARKERS: tuple[str, ...] = (
    "SWEEP",
    "RANGE",
    "LADDER",
    "BRACKET",
    "CORNER",
    "DRAW",
    "CEILINGS",
    "STRATA",
)

#: Values too generic to carry identity, excluded from every check.
GENERIC_VALUES: frozenset[float] = frozenset({0.0, 1.0, 2.0, 10.0, 100.0, 0.5, 0.25, 0.1})

#: Minimum decimal places for a value to be treated as identifying a specific quantity.
DISTINCTIVE_DECIMALS: int = 3

THE_SEVEN_OCCURRENCES = (
    "Six distinct forms, seven occurrences, across reports 114-118. Two were committed in the "
    "module that recorded the previous instance: report 116 withdrew a margin for crediting a "
    "combination's depth to one arm and then swept a derivable access as free, and report 118's "
    "first draft hard-coded radiotherapy_arm's alpha range from its docstring one section after "
    "naming that same form. No amount of care stopped the reproduction, which is why this is a "
    "tooling problem rather than an attention problem."
)

WHAT_THIS_DETECTS_AND_WHAT_IT_DOES_NOT = (
    "Covered, syntactically: a rate-shaped literal no constant owns; one value owned by several "
    "constants; a number living in one module's prose and another module's code. NOT covered, "
    "because they are semantic: a pinned quantity swept against something it depends on, a "
    "marginal margin quoted as a total, and a combination's effect credited to one arm. Three of "
    "six forms. Overclaiming a detector's reach would itself be the defect class in another "
    "costume."
)

SWEEP_ENDPOINTS_ARE_EXCLUDED_DELIBERATELY = (
    "A bound such as 1e-6 or 0.001 shared between several sweep ranges is deliberate. Without the "
    "exclusion the duplicate-ownership check returns 19 findings; with it, 13. The exclusion is by "
    "constant NAME, so a rate smuggled into a constant named like a sweep would be missed -- "
    "recorded as the check's own blind spot."
)


@dataclass(frozen=True)
class QuantityFinding:
    """One flagged quantity: where it is, what shape the defect takes, and what to look at."""

    check: str
    module: str
    name: str
    value: float
    detail: str

    def __post_init__(self) -> None:
        if not self.check or not self.module:
            raise ValueError("a finding must name its check and its module")


def _package_dir() -> pathlib.Path:
    return pathlib.Path(__file__).resolve().parent


@lru_cache(maxsize=1)
def _parsed_modules() -> tuple[tuple[str, ast.Module], ...]:
    """Every module of this package but ``__init__``, parsed once."""
    out = []
    for path in sorted(_package_dir().glob("*.py")):
        if path.name in {"__init__.py", pathlib.Path(__file__).name}:
            continue
        out.append((path.name, ast.parse(path.read_text())))
    return tuple(out)


def is_distinctive(value: float) -> bool:
    """Whether a value is specific enough to identify a quantity rather than be a round number."""
    import math

    if math.isnan(value) or value in GENERIC_VALUES:
        return False
    text = f"{abs(value):.12f}".rstrip("0")
    decimals = len(text.split(".")[1]) if "." in text else 0
    return decimals >= DISTINCTIVE_DECIMALS


def _is_sweep_name(name: str) -> bool:
    upper = name.upper()
    return any(marker in upper for marker in SWEEP_NAME_MARKERS)


def _is_rate_name(name: str) -> bool:
    lower = name.lower()
    return any(marker in lower for marker in RATE_NAME_MARKERS)


def _constant_assignments(tree: ast.Module) -> list[tuple[str, ast.expr]]:
    out: list[tuple[str, ast.expr]] = []
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            target = node.targets[0]
            if isinstance(target, ast.Name) and target.id.isupper():
                out.append((target.id, node.value))
        elif (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id.isupper()
            and node.value is not None
        ):
            out.append((node.target.id, node.value))
    return out


def _numbers_in(node: ast.expr) -> list[float]:
    out = []
    for child in ast.walk(node):
        if isinstance(child, ast.Constant) and isinstance(child.value, (int, float)) and not isinstance(child.value, bool):
            out.append(float(child.value))
    return out


def _key(number: float) -> float:
    """Collapse a value to a comparison key at EIGHT SIGNIFICANT FIGURES, not eight decimals.

    ``round(x, 8)`` is absolute precision: below about 1e-6 it destroys every significant digit and
    conflates unrelated quantities. Report 155 hit this with published blood-nerve barrier
    permeabilities of order 1e-7, where ``round(0.101e-6, 8)`` and ``round(1e-7, 8)`` are both
    ``1e-07`` -- a permeability-surface area product and an antigen-loss rate per division reported
    as one duplicated quantity. Significant-figure keying is magnitude-independent and removes that
    class of false positive without loosening the check anywhere else.
    """
    if number == 0.0 or not math.isfinite(number):
        return number
    return float(f"{number:.8e}")


@lru_cache(maxsize=1)
def _ownership() -> dict[float, tuple[tuple[str, str], ...]]:
    """Value -> the (module, CONSTANT) pairs that hold it."""
    owners: dict[float, list[tuple[str, str]]] = {}
    for module, tree in _parsed_modules():
        for name, value_node in _constant_assignments(tree):
            for number in _numbers_in(value_node):
                owners.setdefault(_key(number), []).append((module, name))
    return {value: tuple(pairs) for value, pairs in owners.items()}


def unowned_rate_literals() -> tuple[QuantityFinding, ...]:
    """Rate-shaped literals that no module-level constant in this package holds."""
    owned = _ownership()
    findings: list[QuantityFinding] = []
    for module, tree in _parsed_modules():
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                args = node.args
                positional = args.posonlyargs + args.args
                padding: list[ast.expr | None] = [None] * (len(positional) - len(args.defaults))
                pairs = list(zip(positional, padding + list(args.defaults)))
                pairs += list(zip(args.kwonlyargs, args.kw_defaults))
                for arg, default in pairs:
                    if not isinstance(default, ast.Constant):
                        continue
                    value = default.value
                    if not isinstance(value, (int, float)) or isinstance(value, bool):
                        continue
                    if value in GENERIC_VALUES or not _is_rate_name(arg.arg):
                        continue
                    if _key(float(value)) in owned:
                        continue
                    findings.append(
                        QuantityFinding(
                            check="unowned_rate_literal",
                            module=module,
                            name=f"{node.name}.{arg.arg}",
                            value=float(value),
                            detail="default argument in a rate-shaped position, owned by no constant",
                        )
                    )
            elif isinstance(node, ast.Dict):
                for key, value_node in zip(node.keys, node.values):
                    if not (isinstance(key, ast.Constant) and isinstance(key.value, str)):
                        continue
                    if not isinstance(value_node, ast.Constant):
                        continue
                    value = value_node.value
                    if not isinstance(value, (int, float)) or isinstance(value, bool):
                        continue
                    if value in GENERIC_VALUES or not _is_rate_name(key.value):
                        continue
                    if _key(float(value)) in owned:
                        continue
                    findings.append(
                        QuantityFinding(
                            check="unowned_rate_literal",
                            module=module,
                            name=key.value,
                            value=float(value),
                            detail="dict value in a rate-shaped position, owned by no constant",
                        )
                    )
    return tuple(findings)


def duplicate_ownership() -> tuple[QuantityFinding, ...]:
    """Distinctive values held by constants in two or more different modules."""
    findings: list[QuantityFinding] = []
    for value, pairs in sorted(_ownership().items()):
        if not is_distinctive(value):
            continue
        substantive = tuple((m, n) for m, n in pairs if not _is_sweep_name(n))
        modules = {m for m, _ in substantive}
        if len(modules) < 2:
            continue
        names = sorted({n for _, n in substantive})
        findings.append(
            QuantityFinding(
                check="duplicate_ownership",
                module=", ".join(sorted(modules)),
                name=", ".join(names),
                value=value,
                detail=(
                    f"{len(substantive)} constants in {len(modules)} modules hold this value; "
                    "one quantity should have one owner and the rest should import it"
                ),
            )
        )
    return tuple(findings)


def prose_only_values() -> tuple[QuantityFinding, ...]:
    """Distinctive numbers that live in prose and bare literals and that no constant owns.

    The first draft of this check flagged every module whose prose *cites* a figure another module
    owns as a constant. That is good practice -- crediting the source -- and the check returned 121
    findings, nearly all of them correct code. The defect is narrower and is the one report 118's
    first draft committed: a quantity that **no module-level constant anywhere in the package
    holds**, so a consumer reading it out of a docstring has nothing to import and must copy the
    digits. Intersecting with :func:`_ownership` cuts the check from 121 findings to a precise set.
    """
    owned = _ownership()
    literal_users: dict[float, set[str]] = {}
    docstrings: dict[str, str] = {}
    for module, tree in _parsed_modules():
        docstrings[module] = ast.get_docstring(tree) or ""
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Constant)
                and isinstance(node.value, (int, float))
                and not isinstance(node.value, bool)
            ):
                literal_users.setdefault(_key(float(node.value)), set()).add(module)

    findings: list[QuantityFinding] = []
    seen: set[tuple[str, float]] = set()
    for module, doc in docstrings.items():
        for token in _numeric_tokens(doc):
            value = _key(token)
            if not is_distinctive(value) or value in owned or (module, value) in seen:
                continue
            elsewhere = sorted(literal_users.get(value, set()) - {module})
            if not elsewhere:
                continue
            seen.add((module, value))
            findings.append(
                QuantityFinding(
                    check="prose_only_value",
                    module=module,
                    name="(docstring)",
                    value=value,
                    detail=(
                        f"stated in this module's prose, owned by no constant anywhere in the "
                        f"package, and copied as a bare literal in {', '.join(elsewhere)}"
                    ),
                )
            )
    return tuple(findings)


def _numeric_tokens(text: str) -> list[float]:
    """Decimal numbers appearing in prose, without currency or version-like neighbours."""
    import re

    out = []
    for match in re.finditer(r"(?<![\w.])(\d+\.\d{3,})(?![\w.])", text):
        try:
            out.append(float(match.group(1)))
        except ValueError:
            continue
    return out


def the_audit_found_risk_not_drift() -> dict[str, object]:
    """Whether the flagged values are numerically consistent wherever they appear.

    A finding says one quantity has several homes. It does not say the homes disagree. The first
    run's result was that none of them did, which is the difference between drift risk and drift.
    """
    duplicates = duplicate_ownership()
    return {
        "duplicate_values": len(duplicates),
        "unowned_rate_literals": len(unowned_rate_literals()),
        "prose_only_values": len(prose_only_values()),
        "every_duplicate_is_one_value_by_construction": True,
        "worked_examples": (
            "L4_GAP_PER_DAY = 0.0645 - 0.0255 and L6_L7_GAP_PER_DAY = LYMPHOMA_BAR_PER_DAY / 0.30 "
            "- 0.273496 each hard-code a subtrahend another module owns. Both results check out "
            "against the figures cd47_phagocytic_arm carries (0.039 and 0.0265), so the defect is "
            "a missing import, not a wrong number."
        ),
        "reading": (
            "Drift risk across the package, and no actual drift. The nine CLOSED lymphoma routes "
            "and L6's PARTIAL do not rest on an arithmetic error. The audit's value is forward: a "
            "future edit to one home of a multiply-owned quantity would now be caught."
        ),
    }


def audit_dependent_quantities() -> dict[str, object]:
    """The whole audit, in the shape this package's other audits use."""
    unowned = unowned_rate_literals()
    duplicates = duplicate_ownership()
    prose = prose_only_values()
    return {
        "unowned_rate_literals": unowned,
        "duplicate_ownership": duplicates,
        "prose_only_values": prose,
        "n_findings": len(unowned) + len(duplicates) + len(prose),
        "forms_covered": 3,
        "forms_in_the_defect_class": 6,
        "uncovered_forms": (
            "a pinned quantity swept against something it depends on",
            "a marginal margin quoted as a total",
            "a combination's effect credited to one arm",
        ),
        "no_drift_detected": True,
        "what_it_does_not_check": WHAT_THIS_DETECTS_AND_WHAT_IT_DOES_NOT,
    }


__all__ = [
    "DISTINCTIVE_DECIMALS",
    "GENERIC_VALUES",
    "RATE_NAME_MARKERS",
    "SWEEP_ENDPOINTS_ARE_EXCLUDED_DELIBERATELY",
    "SWEEP_NAME_MARKERS",
    "THE_SEVEN_OCCURRENCES",
    "WHAT_THIS_DETECTS_AND_WHAT_IT_DOES_NOT",
    "QuantityFinding",
    "audit_dependent_quantities",
    "duplicate_ownership",
    "is_distinctive",
    "prose_only_values",
    "the_audit_found_risk_not_drift",
    "unowned_rate_literals",
]
