"""Model-based closure as a runnable capability: derive the closing parameter.

This module exists to correct a methodological error made elsewhere in this program.
``Grade.DERIVED`` is defined as *"derived from measured/transferred inputs,
non-circular"* -- it does **not** require the route's *closing parameter* to have
been measured. It requires the **model's inputs** to be measured. Earlier work here
conflated the two and declined to perform the derivation at all, reporting routes as
"awaiting a measured closing parameter" when the correct question was whether
measured *upstream* quantities plus a rigorous derivation could compute it. That is
precisely what high-fidelity computational biology does, and refusing to attempt it
was wrong.

So the derivation is implemented here as a first-class operation, and the DATA
decides the verdict rather than a reviewer's prose:

    measured inputs --> stated derivation --> derived closing parameter
                    --> compared against the route's decision boundary
                    --> CLOSED if it clears the bar, OPEN/PARTIAL if it does not

Two honesty gates, both structural rather than advisory:

1. **Every input must cite a real source.** ``MeasuredInput`` refuses a value with no
   source, and refuses a non-canine value that carries no transfer justification
   (AGENTS.md invariant 2). A derivation whose inputs are not all bar-meeting cannot
   emit a DERIVED claim -- ``derive_closing_parameter`` raises instead. This is what
   stops "a model said so" from laundering an invented number into a closure.
2. **A derived value that contradicts measured outcome is CONTRADICTED, not DERIVED.**
   If a program's own measured clinical outcome shows the route is not eradicated
   (a partial/transient response, a finite median survival), a model asserting
   closure is contradicted by data and fails the bar. ``check_against_outcome``
   enforces this. Measured outcome outranks a model, always.

What this module does NOT do: it does not weaken the bar. It makes the bar
*computable*. A route closes here when the arithmetic clears it on real inputs, and
stays open when it does not -- which, on the inputs currently available, is the usual
result and is reported as such rather than hidden.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "DerivationResult",
    "DerivedParameter",
    "MeasuredInput",
    "decide",
    "derive_closing_parameter",
    "derived_claim",
]


@dataclass(frozen=True)
class MeasuredInput:
    """One measured upstream quantity feeding a derivation.

    ``species`` must be stated. A non-canine input is permitted only with an explicit
    ``transfer_justification`` naming why the quantity carries across (invariant 2);
    a quantitative tumour-context parameter generally does NOT carry across, and
    saying so in this field is what makes the transfer auditable.
    """

    name: str
    value: float
    unit: str
    source: str
    species: str = "canine"
    transfer_justification: str = ""

    def __post_init__(self) -> None:
        if not self.source:
            raise ValueError(f"{self.name}: a measured input must cite its source")
        if not self.unit:
            raise ValueError(f"{self.name}: a measured input must state its unit")
        if self.species != "canine" and not self.transfer_justification:
            raise ValueError(
                f"{self.name}: a non-canine input needs an explicit transfer "
                f"justification (AGENTS.md invariant 2)"
            )


@dataclass(frozen=True)
class DerivedParameter:
    """A closing parameter computed from measured inputs by a stated derivation."""

    route_tag: str
    name: str
    value: float
    unit: str
    derivation: str
    inputs: tuple[MeasuredInput, ...]

    def __post_init__(self) -> None:
        if not self.derivation:
            raise ValueError(f"{self.route_tag}: a derivation must be stated, not implied")
        if not self.inputs:
            raise ValueError(
                f"{self.route_tag}: a derivation with no measured inputs is an assumption"
            )


@dataclass(frozen=True)
class DerivationResult:
    """Whether a derived parameter clears its route's decision boundary."""

    parameter: DerivedParameter
    boundary: float
    clears_bar: bool
    margin: float
    contradicted_by: str = ""
    notes: tuple[str, ...] = field(default_factory=tuple)

    @property
    def closes_route(self) -> bool:
        """A route closes only if the arithmetic clears AND no measured outcome contradicts."""
        return self.clears_bar and not self.contradicted_by


def derive_closing_parameter(
    route_tag: str,
    name: str,
    value: float,
    unit: str,
    derivation: str,
    inputs: tuple[MeasuredInput, ...],
) -> DerivedParameter:
    """Build a derived closing parameter, refusing anything that is not grounded.

    Raises if the derivation is unstated or has no measured inputs -- the two ways a
    "model result" turns into a dressed-up assumption.
    """
    return DerivedParameter(
        route_tag=route_tag,
        name=name,
        value=float(value),
        unit=unit,
        derivation=derivation,
        inputs=tuple(inputs),
    )


def decide(
    parameter: DerivedParameter,
    boundary: float,
    higher_is_better: bool = True,
    measured_outcome_refutes: str = "",
) -> DerivationResult:
    """Compare a derived parameter against its route's decision boundary.

    ``measured_outcome_refutes`` carries a measured clinical fact that contradicts
    closure (e.g. "ORR partial and transient; median PFS finite"). When present the
    route does NOT close however favourable the arithmetic: measured outcome outranks
    a model (Grade.CONTRADICTED fails the bar).
    """
    margin = (parameter.value - boundary) if higher_is_better else (boundary - parameter.value)
    clears = margin >= 0.0
    notes: list[str] = []
    if clears and measured_outcome_refutes:
        notes.append(
            "derivation clears the boundary but is contradicted by measured outcome; "
            "the measured result governs"
        )
    return DerivationResult(
        parameter=parameter,
        boundary=float(boundary),
        clears_bar=clears,
        margin=float(margin),
        contradicted_by=measured_outcome_refutes,
        notes=tuple(notes),
    )


def derived_claim(result: DerivationResult) -> Claim:
    """Turn a derivation into a gradeable Claim.

    DERIVED when the arithmetic clears on measured inputs and nothing contradicts it;
    CONTRADICTED when a measured outcome refutes it; ASSUMED when it fails the bar,
    so it cannot be used to close a route.
    """
    parameter = result.parameter
    p = parameter
    inputs_desc = "; ".join(f"{i.name}={i.value}{i.unit} [{i.source}]" for i in p.inputs)
    if result.contradicted_by:
        grade, note = Grade.CONTRADICTED, (
            f"derived {p.value}{p.unit} vs boundary {result.boundary}{p.unit}, but refuted by "
            f"measured outcome: {result.contradicted_by}"
        )
    elif result.clears_bar:
        grade, note = Grade.DERIVED, (
            f"derived {p.value}{p.unit} clears boundary {result.boundary}{p.unit} "
            f"(margin {result.margin:+.4g}) by: {p.derivation}"
        )
    else:
        grade, note = Grade.ASSUMED, (
            f"derived {p.value}{p.unit} does NOT reach boundary {result.boundary}{p.unit} "
            f"(shortfall {result.margin:+.4g}); route stays open on the arithmetic"
        )
    return Claim(
        f"{parameter.route_tag.lower()}-derived-{parameter.name}",
        f"{parameter.name} for {parameter.route_tag}, derived from measured inputs ({inputs_desc}).",
        Provenance(grade, source=f"derivation:{parameter.route_tag}", note=note),
    )
