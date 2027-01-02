"""Evidence grading against the stated bar: *real data OR a rigorous model*.

This is the honesty substrate for the whole escape-closure layer. It is a
faithful generalisation of the grading used on the durable-response branches
(``claude/canine-hs-analysis-graft`` ``core/evidence.py`` and
``standard_audit.py``), ported here per that work's own rule 3 (inventory the
reference, port/adapt/skip explicitly) and credited in
``docs/CANINE_ONC_ESCAPE_STATUS.md``.

The bar, in the user's words carried on those branches:

    "make sure every mechanism and every escape is closed by either real data
     or a rigorous model" ... "I'm okay with no specific data but if
     scientifically sound" ... "I'm not asking if it's been demonstrated."

So "not demonstrated in dogs" is **not** a gap on its own. A cross-species /
disease / class transfer is acceptable *if justified in writing* and graded
``TRANSFERRED`` (never ``MEASURED``). Only two things are genuinely open:

  (a) a number with **no** basis at all (bare ``ASSUMED``), or
  (b) a basis that is circular, tuned, or contradicted (``CONTRADICTED``).

No input may be tuned to force a closure; a transfer bounds a quantity (floor
or ceiling), it never *contradicts* the native number for another compound.

Scope (added in report 040)
---------------------------
``Provenance`` also records WHO a claim is about. Every cell written before that
report meant the whole disease, so ``scope`` defaults to ``"population"`` and
nothing existing changes. The axis was added because report 031 found a real
expressiveness gap: a closure that holds only for a named sub-class -- a
venetoclax-sensitive stratum, a B- rather than T-lineage tumour -- could not be
written down at all, so it had to be reported as if it were population-wide or
not at all. Both are wrong. A ``"stratum"`` claim must state the fraction it
covers and how that fraction was established, so it can never be silently read
as a population closure.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

__all__ = ["Claim", "Grade", "Provenance", "meets_bar"]


class Grade(Enum):
    """Evidence grade for a quantitative/mechanistic claim, strongest first.

    ``MEASURED``      -- measured in the case under analysis (right species,
                         disease, compartment).
    ``TRANSFERRED``   -- a value carried from another species/disease/class with
                         a written, directional justification; a floor/ceiling,
                         never read as the native value.
    ``DERIVED``       -- computed from measured/transferred inputs by a stated,
                         non-circular derivation.
    ``ASSUMED``       -- a value with no basis; does NOT count as closure.
    ``CONTRADICTED``  -- the basis is circular, tuned, or refuted by data.
    """

    MEASURED = "measured in the case under analysis"
    TRANSFERRED = "transferred with a written, directional justification"
    DERIVED = "derived from measured/transferred inputs, non-circular"
    ASSUMED = "no basis; placeholder"
    CONTRADICTED = "circular, tuned, or refuted"

    @property
    def closes(self) -> bool:
        """Whether this grade can count toward closure under the stated bar."""
        return self in {Grade.MEASURED, Grade.TRANSFERRED, Grade.DERIVED}


@dataclass(frozen=True)
class Provenance:
    """Where a claim's number/mechanism comes from, so it can be checked."""

    grade: Grade
    source: str  # PMID:xxxx, consensus:tag, derivation:tag, or branch:path
    note: str = ""
    # for a transfer: what differs and which way it pushes the quantity
    transfer_direction: str = ""
    # WHO the claim is about. Defaults to the whole disease, which is what every
    # cell written before report 040 meant, so existing cells are unaffected.
    scope: str = "population"
    # for a stratum-scoped claim: the fraction of the population it covers, and
    # how that fraction was established. A stratum claim is NOT a population
    # claim, and reporting one as the other is the error this field prevents.
    scope_fraction: float | None = None
    scope_basis: str = ""
    # Report 096. For a TRANSFERRED number: the value as MEASURED in the source system,
    # and what that system is. Report 066 recorded that a TRANSFERRED claim meets the bar
    # "on the strength of its grade and a non-empty transfer_direction; the statement's
    # number is never checked against any source", and judged that unfixable because
    # "requiring a machine-checkable source for every TRANSFERRED number would forbid the
    # cross-species transfer the method depends on". That reasoning assumes the check must
    # apply to every transferred number. It does not: a LEGITIMATE transfer can name the
    # measurement it came from, and an ASSERTED one cannot, because there is no such
    # measurement. These default to None/"" so every claim written before report 096 is
    # unaffected -- the same additive pattern report 040 used for `scope`.
    transferred_value: float | None = None
    transferred_from: str = ""
    # A magnitude the closure GRANTS rather than measures. Declaring it keeps the closure
    # expressible while making the stipulation countable instead of prose. A reader no
    # longer has to find it in a note, which report 066 called "the only reason a reader
    # catches it".
    stipulated_inputs: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not self.source:
            raise ValueError("every claim needs a provenance source")
        if self.grade is Grade.TRANSFERRED and not self.transfer_direction:
            raise ValueError(
                "a TRANSFERRED claim must state the transfer direction "
                "(what differs and which way it pushes the quantity)"
            )
        if self.transferred_value is not None and not self.transferred_from:
            raise ValueError(
                "a transferred_value must name the system it was measured in "
                "(transferred_from); a number with no source system is not a transfer"
            )
        if self.transferred_value is None and self.transferred_from:
            raise ValueError(
                "transferred_from names a source system but no transferred_value was given"
            )
        if any(not entry.strip() for entry in self.stipulated_inputs):
            raise ValueError("every stipulated input must say what is being granted")
        if self.scope not in {"population", "stratum", "individual"}:
            raise ValueError(
                f"scope must be population, stratum or individual; got {self.scope!r}"
            )
        if self.scope == "stratum":
            if self.scope_fraction is None:
                raise ValueError(
                    "a STRATUM-scoped claim must state what fraction of the population it "
                    "covers -- otherwise it reads as a population claim, which is the "
                    "overstatement this field exists to prevent"
                )
            if not 0.0 < self.scope_fraction <= 1.0:
                raise ValueError(
                    f"scope_fraction must lie in (0, 1]; got {self.scope_fraction}"
                )
            if not self.scope_basis.strip():
                raise ValueError(
                    "a STRATUM-scoped claim must say how its fraction was established"
                )
        elif self.scope_fraction is not None:
            raise ValueError(
                f"scope_fraction is only meaningful for a stratum; scope is {self.scope!r}"
            )

    @property
    def is_population_wide(self) -> bool:
        """A closure that applies to the whole disease, not a named sub-class."""
        return self.scope == "population"


@dataclass(frozen=True)
class Claim:
    """A single load-bearing assertion with its provenance and a value hook."""

    name: str
    statement: str
    provenance: Provenance
    # whether the claim is actually USED to assert a closure; an inert
    # placeholder that nothing reads is not a gap (rule 11 corollary).
    load_bearing: bool = True
    tags: tuple[str, ...] = field(default_factory=tuple)

    @property
    def is_open(self) -> bool:
        """True iff this claim fails the bar AND is load-bearing.

        Genuinely open = bare ASSUMED or CONTRADICTED. A grade that closes, or a
        non-load-bearing placeholder, is not an open gap.
        """
        if not self.load_bearing:
            return False
        return not self.provenance.grade.closes


def meets_bar(claim: Claim) -> bool:
    """Does this claim meet 'real data or a rigorous model'? (not open)."""
    return not claim.is_open
