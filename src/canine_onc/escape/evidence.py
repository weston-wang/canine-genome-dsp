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

    def __post_init__(self) -> None:
        if not self.source:
            raise ValueError("every claim needs a provenance source")
        if self.grade is Grade.TRANSFERRED and not self.transfer_direction:
            raise ValueError(
                "a TRANSFERRED claim must state the transfer direction "
                "(what differs and which way it pushes the quantity)"
            )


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
