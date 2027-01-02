"""Higher-fidelity closure of the apoptosis-resistance route (L4).

The margin test (:mod:`canine_onc.escape.margin`) treats "kill" as a single rate. For a
BH3-mimetic that is too coarse: whether a mitochondrial-apoptosis agent kills a cell is
set by **apoptotic priming** -- how close the cell already sits to the mitochondrial
outer-membrane permeabilisation (MOMP) threshold -- not by dose alone. A cell whose
anti-apoptotic reserve exceeds what a tolerable exposure can neutralise simply does not
commit to apoptosis, at any achievable dose. Collapsing that into one kill rate hides the
reserve that governs the escape.

This is measured, not hypothetical, in dogs: canine neoplastic **T**-cell lymphoma is
venetoclax-sensitive in vitro (EC50 ~0.023 microM) while most non-indolent **B**-cell
cancers are resistant (EC50 ~288 microM -- a ~4-log gap), and BCL2 protein level does
**not** predict sensitivity (Jegatheeson et al. 2023, J Vet Intern Med,
doi:10.1111/jvim.16587, PMID 36433867). Since canine lymphoma is predominantly B-cell,
L4 stays OPEN for the main indication even with venetoclax in hand -- a dedicated-model
result, not an assertion.

This module upgrades L4 to a **mitochondrial-priming threshold model**. Normalise the
BH3-mimetic neutralisation delivered at a given exposure to ``x`` and the cell's
anti-apoptotic reserve (the neutralisation needed to breach MOMP) to ``buffer`` (both in
the same arbitrary units; the canine EC50 split sets their ratio, ~4 logs for B- vs
T-cell). Commitment to apoptosis requires crossing the threshold, and the achievable
exposure is bounded by tolerability ``x_max``:

    effective(x)   = min(x, x_max)
    committed      = effective(x) > buffer
    kill_rate      = g0                      if committed else 0

**The result single-rate models miss (derived):** if ``buffer >= x_max`` no tolerable
BH3-mimetic dose commits the cell -- the kill rate is identically 0 and dose escalation
cannot change it. Closing L4 then requires *lowering the buffer*, i.e. adding a second
agent that neutralises a different anti-apoptotic guardian (e.g. navitoclax for BCL-xL,
an MCL1 inhibitor): the minimum added neutralisation is ``buffer - x_available``
(:func:`min_added_neutralisation`), the quantified open condition.

Honesty guards (AGENTS.md invariants 1, 2, 7), all tested:

1. **No fabricated canine reserve closes a route.** The canine anti-apoptotic buffer is
   not calibrated to the bar for most lineages; an :class:`ApoptoticPriming` on an
   illustrative/ASSUMED basis gives insight but :func:`apoptosis_closure` **refuses
   CLOSED/PARTIAL** and returns OPEN, naming the gap.
2. **The tolerability bound is a hard ceiling.** :func:`apoptosis_closure` cannot report a
   kill the buffer forbids; you cannot dose past ``x_max`` in the arithmetic.
3. **Commitment is not eradication of the conjunction.** A primed, committed lineage says
   nothing about persister, sanctuary, bypass or antigen-loss routes, which remain
   separately OPEN.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "ApoptoticPriming",
    "apoptosis_closure",
    "committed_to_apoptosis",
    "kill_rate",
    "min_added_neutralisation",
]


@dataclass(frozen=True)
class ApoptoticPriming:
    """Mitochondrial apoptotic-priming threshold for a BH3-mimetic.

    ``g0`` is the kill rate (per day) once a cell commits to apoptosis. ``buffer`` is the
    anti-apoptotic reserve -- the BH3-mimetic neutralisation needed to breach MOMP, in the
    same units as the delivered neutralisation ``x``. ``basis`` is the evidence for these
    values; if it does not meet the bar (illustrative/ASSUMED), the priming may be
    explored but cannot license a closure (see :func:`apoptosis_closure`).
    """

    g0: float
    buffer: float
    basis: Claim

    def __post_init__(self) -> None:
        if self.g0 <= 0:
            raise ValueError("g0 (committed kill rate) must be a positive per-day rate")
        if self.buffer < 0:
            raise ValueError("buffer (anti-apoptotic reserve) must be non-negative")

    @property
    def basis_meets_bar(self) -> bool:
        """Whether the values rest on bar-meeting evidence (not illustrative)."""
        return not self.basis.is_open


def committed_to_apoptosis(priming: ApoptoticPriming, neutralisation: float, x_max: float) -> bool:
    """Whether a tolerable exposure commits the cell: ``min(x, x_max) > buffer``."""
    if neutralisation < 0 or x_max < 0:
        raise ValueError("neutralisation and x_max must be non-negative")
    return min(neutralisation, x_max) > priming.buffer


def kill_rate(priming: ApoptoticPriming, neutralisation: float, x_max: float) -> float:
    """Kill rate (per day): ``g0`` if the tolerable exposure breaches MOMP, else 0."""
    return priming.g0 if committed_to_apoptosis(priming, neutralisation, x_max) else 0.0


def min_added_neutralisation(priming: ApoptoticPriming, x_available: float) -> float:
    """Smallest additional neutralisation (a second anti-apoptotic guardian) needed to
    breach MOMP, given what the first agent delivers at tolerable exposure.

    ``buffer - x_available`` floored at 0 (if 0, the first agent already breaches and no
    combination is needed).
    """
    if x_available < 0:
        raise ValueError("x_available must be non-negative")
    return max(0.0, priming.buffer - x_available)


def apoptosis_closure(
    route: EscapeRoute,
    priming: ApoptoticPriming,
    *,
    neutralisation: float,
    x_max: float,
    combo_evidence: Claim | None = None,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the apoptosis route (L4) from the priming arithmetic.

    * priming basis not bar-meeting (canine reserve uncalibrated) -> OPEN, naming the gap;
    * tolerable exposure does not breach MOMP (``buffer >= min(x, x_max)``) -> OPEN, naming
      the added neutralisation a combination must supply;
    * MOMP breached but no bar-meeting combination/agent evidence -> OPEN;
    * breached with caveats -> PARTIAL; with none -> CLOSED, on a DERIVED claim.
    """
    if neutralisation < 0 or x_max < 0:
        raise ValueError("neutralisation and x_max must be non-negative")
    effective = min(neutralisation, x_max)
    breaches = effective > priming.buffer
    gap = min_added_neutralisation(priming, effective)

    open_reason = None
    if not priming.basis_meets_bar:
        open_reason = (
            "the canine anti-apoptotic reserve is not calibrated to the bar for this lineage "
            "(B-cell venetoclax EC50 ~4 logs above T-cell; BCL2 level non-predictive); the "
            "priming model shows a tolerable exposure breaches MOMP only if min(x,x_max) "
            "exceeds the buffer, so closure needs a measured reserve and enough neutralisation")
    elif not breaches:
        open_reason = (
            f"a tolerable BH3-mimetic exposure (min(x,x_max)={effective:.3g}) does not breach the "
            f"anti-apoptotic buffer {priming.buffer:.3g}; a second guardian must add >= {gap:.3g} "
            "neutralisation (e.g. BCL-xL/MCL1), dose escalation alone cannot")
    elif combo_evidence is None or combo_evidence.is_open:
        open_reason = (
            "the model breaches MOMP but no bar-meeting canine agent/combination delivering "
            "that neutralisation is established")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    derived = Claim(
        name=f"{route.tag}-apoptotic-commitment",
        statement=(
            f"Priming model: tolerable neutralisation {effective:.3g} exceeds the anti-apoptotic "
            f"buffer {priming.buffer:.3g}, committing the lineage to apoptosis at g0={priming.g0:.3g}/day."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source=f"derivation:apoptotic-priming+{combo_evidence.provenance.source}",
            note="commitment gated on crossing MOMP under a tolerability-bounded exposure; "
                 "cytotoxic commitment, not closure of the whole conjunction",
        ),
        tags=combo_evidence.tags,
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"priming breached under tolerable exposure (buffer {priming.buffer:.3g}); "
                            "named sites remain", derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"priming breached under tolerable exposure (buffer {priming.buffer:.3g})",
                        derived)
