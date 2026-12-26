"""Specification audit: is each OPEN route's escape mechanism actually identified?

The escape layer graded every route's *evidence*, but never audited the route's own
**mechanism statement**. That omission let a real weakness hide: a route can sit at
OPEN carrying nothing but a restatement of its taxonomy category -- "the tumour
rewires metabolism to survive", "the tumour evades host immune clearance", "a
dormant/persister pool regrows after an initial response" -- which names no gene, no
pathway, no cell population, and no marker.

A route in that state is not open for want of a canine *measurement*. It is open for
want of *identification*: until the escape is specified at molecular resolution you
cannot design the experiment that would measure its closing parameter, and you
cannot rationally match a therapy to it either. Calling such a cell "data-gated"
overstates how far the analysis has got, and this module exists to stop that
overstatement being repeated.

Two distinct gates, reported separately and never merged:

* ``SPECIFIED``   -- the mechanism names a concrete molecular or cellular entity, so
  the route is genuinely data-gated: the next step is a canine measurement.
* ``PLACEHOLDER`` -- the mechanism restates its route category only. The next step is
  *identification* (which pump, which dependency, which population), and that is
  analysis debt owed by this platform, not a gap in the veterinary literature.

Honesty notes (AGENTS.md invariants 1, 3, 4)
--------------------------------------------
* The classifier is deliberately crude and conservative: a mechanism counts as
  SPECIFIED only if it contains a gene/protein-symbol-shaped token. It therefore
  *over*-counts SPECIFIED where a symbol appears incidentally, so the PLACEHOLDER
  count it reports is a LOWER bound on the specification debt. Stated plainly so the
  number is not read as more precise than it is.
* This module fabricates nothing and closes nothing. It changes no verdict. It
  reclassifies *why* a route is open, which is a statement about this repository's
  own completeness, not about canine biology.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from enum import Enum

from canine_onc.escape import registry
from canine_onc.escape.routes import ClosureStatus

__all__ = [
    "Specificity",
    "SpecificityRow",
    "generic_mechanism_field_count",
    "specification_audit",
    "specification_debt",
    "specification_summary",
]

# Tokens that look like a gene/protein symbol but carry no molecular specificity.
_NOT_A_SYMBOL = frozenset({"DNA", "RNA", "CNS", "OPEN", "PARTIAL", "CLOSED", "MDR", "WHO"})
_SYMBOLISH = re.compile(r"\b[A-Z][A-Z0-9]{2,}\b")


class Specificity(str, Enum):
    """Whether a route's mechanism statement identifies the escape."""

    SPECIFIED = "names a concrete molecular/cellular entity -- genuinely data-gated"
    PLACEHOLDER = "restates the route category only -- identification is still owed"


@dataclass(frozen=True)
class SpecificityRow:
    """One OPEN cell's mechanism-specification verdict."""

    disease: str
    program: str
    route_tag: str
    mechanism: str
    specificity: Specificity
    symbols: tuple[str, ...]
    next_step: str


def _cell_text(closure) -> str:
    """All the text that can carry a cell's mechanism identification.

    IMPORTANT: ``route.mechanism`` is a SHARED generic table in the taxonomy-default
    tiers -- one string serves every uncommon-tier disease -- so reading it alone
    understates how much is identified. The disease-specific work lives in the
    closing note, the named open sites and the evidence statement. An earlier version
    of this audit read the mechanism field only and reported 121 placeholders; on the
    full cell the figure is materially lower. Judge the cell, not one field of it.
    """
    return " ".join(
        [
            closure.route.mechanism,
            closure.route.name,
            closure.closing_mechanism or "",
            " ".join(closure.sites_open or ()),
            closure.evidence.statement if closure.evidence else "",
            closure.evidence.provenance.source if closure.evidence else "",
        ]
    )


def _classify(text: str) -> tuple[Specificity, tuple[str, ...]]:
    symbols = tuple(
        dict.fromkeys(s for s in _SYMBOLISH.findall(text) if s not in _NOT_A_SYMBOL)
    )
    # a cited PMID or a named quantitative marker also counts as identification
    cited = bool(re.search(r"PMID|\bKi67\b", text))
    if symbols or cited:
        return Specificity.SPECIFIED, symbols
    return Specificity.PLACEHOLDER, ()


def specification_audit() -> list[SpecificityRow]:
    """Classify every live OPEN cell by whether its escape mechanism is identified."""
    rows: list[SpecificityRow] = []
    for disease in registry.available_cancers():
        for led in registry.ledgers_for(disease):
            for cl in led.closures:
                if cl.status is not ClosureStatus.OPEN:
                    continue
                spec, symbols = _classify(_cell_text(cl))
                if spec is Specificity.SPECIFIED:
                    nxt = (
                        f"measure this route's closing parameter in the dog "
                        f"(entity named: {', '.join(symbols)})"
                    )
                else:
                    nxt = (
                        "IDENTIFY the escape first: name the pump/dependency/population and "
                        "its marker in this cancer. No measurement can be designed until then"
                    )
                rows.append(
                    SpecificityRow(
                        disease=led.cancer,
                        program=led.program,
                        route_tag=cl.route.tag,
                        mechanism=cl.route.mechanism,
                        specificity=spec,
                        symbols=symbols,
                        next_step=nxt,
                    )
                )
    return rows


def specification_summary() -> dict[str, int]:
    """Counts by specificity over the live OPEN set."""
    out = {Specificity.SPECIFIED.name: 0, Specificity.PLACEHOLDER.name: 0}
    for row in specification_audit():
        out[row.specificity.name] += 1
    return out


def generic_mechanism_field_count() -> int:
    """How many OPEN cells carry a route ``mechanism`` string that names nothing.

    Reported separately from the specification verdict: a cell can be properly
    identified in its closure note while still presenting a shared, generic mechanism
    string. That is a presentation weakness in the taxonomy-default tiers worth
    fixing, but it is NOT the same as the escape being unidentified.
    """
    n = 0
    for disease in registry.available_cancers():
        for led in registry.ledgers_for(disease):
            for cl in led.closures:
                if cl.status is not ClosureStatus.OPEN:
                    continue
                if not [s for s in _SYMBOLISH.findall(cl.route.mechanism) if s not in _NOT_A_SYMBOL]:
                    n += 1
    return n


def specification_debt() -> list[SpecificityRow]:
    """Only the OPEN cells whose escape mechanism is still unidentified.

    This is the platform's own analysis backlog: work owed here, not measurements
    owed by the veterinary literature.
    """
    return [r for r in specification_audit() if r.specificity is Specificity.PLACEHOLDER]
