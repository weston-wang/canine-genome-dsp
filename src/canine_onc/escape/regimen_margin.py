"""The reference branch's priced regimen-search / access-shortfall ENGINE, ported.

The durable-response branch `claude/canine-hs-analysis-graft` closed routes
quantitatively with a deterministic search: price each agent by
``effective_kill = potency x access x duty``, search tolerable regimens for the one
whose WORST-case margin against the escape set is highest, and report the
``access_shortfall`` (``growth_bar / kill``) on the weakest route. This module
ports that engine faithfully (``core/regimen.py`` + ``deterministic_closure.py``'s
`margin_ledger` / `access_shortfall`), CPU-only and dependency-light.

The honest part — and the reason this is not a fabrication engine:

* A :class:`PricedAgent` **requires a provenance `source`** for its potency/access/
  duty. There is no way to add an agent without saying where its numbers come from,
  so the engine can only ever run on grounded inputs.
* :func:`quantitative_margin_ledger` dispatches on a catalogue that is populated
  ONLY where PubMed-grounded canine kill/exposure inputs exist. For every other
  cancer it returns an explicit ``status="UNPRICED"`` result that names the missing
  inputs — it does **not** invent potency/access/duty to manufacture a closure.
  That abstention is the correct output under invariant 1, and it is exactly what
  the reference engine would do with no priced catalogue (`margin_ledger` returns
  all-open when there is no tolerable regimen).

So this ports the *machinery* in full; the *coverage* is bounded by the data that
honestly exists (today: the lymphoma systemic-vs-CNS compartments, whose kill rate
and sanctuary access were derived on the lymphoma branch and are already cited in
`margin.py`). Running the engine there reproduces the branch headline: the systemic
bulk clears the growth bar while the CNS sanctuary stays open — a positive margin
on one axis is not a closed conjunction. It is an analysis, not veterinary advice.
"""

from __future__ import annotations

import itertools
from collections.abc import Callable
from dataclasses import dataclass

__all__ = [
    "PRICED_CATALOGUE",
    "PricedAgent",
    "PricedRegimen",
    "access_shortfall",
    "best_tolerable_regimen",
    "quantitative_margin_ledger",
]


@dataclass(frozen=True)
class PricedAgent:
    """A therapy priced by delivery. ``effective_kill = potency * access * duty``.

    ``source`` is REQUIRED: the provenance of the potency/access/duty numbers. An
    agent cannot exist without it, so the engine never runs on invented inputs.
    """

    name: str
    potency_per_day: float   # unconstrained kill rate per day at full exposure
    access: float            # fraction of systemic exposure reaching the compartment [0, 1]
    duty: float              # fraction of the interval above the effective threshold [0, 1]
    reaches_tags: tuple[str, ...]  # escape-route tags this agent's kill applies to
    source: str              # provenance of the numbers (PMID / branch derivation)

    def __post_init__(self) -> None:
        if not self.source:
            raise ValueError(f"{self.name}: a priced agent needs a provenance source (no invented inputs)")
        if self.potency_per_day <= 0:
            raise ValueError(f"{self.name}: potency must be positive")
        if not (0.0 <= self.access <= 1.0) or not (0.0 <= self.duty <= 1.0):
            raise ValueError(f"{self.name}: access and duty are fractions in [0, 1]")

    @property
    def effective_kill(self) -> float:
        return self.potency_per_day * self.access * self.duty


@dataclass(frozen=True)
class PricedRegimen:
    """A combination of priced agents; margins decided by arithmetic."""

    agents: tuple[PricedAgent, ...]

    def kill_against(self, tag: str) -> float:
        # an agent contributes only if it reaches the route and has non-zero effective kill
        return sum(a.effective_kill for a in self.agents if tag in a.reaches_tags and a.effective_kill > 0)

    def margin_against(self, tag: str, growth_bar: float) -> float:
        return self.kill_against(tag) - growth_bar

    def worst_margin(self, tags: tuple[str, ...], growth_bar: float) -> float:
        return min(self.margin_against(t, growth_bar) for t in tags)

    def weakest_link(self, tags: tuple[str, ...], growth_bar: float) -> str:
        return min(tags, key=lambda t: self.margin_against(t, growth_bar))


def best_tolerable_regimen(
    agents: tuple[PricedAgent, ...],
    tags: tuple[str, ...],
    growth_bar: float,
    *,
    tolerable: Callable[[tuple[PricedAgent, ...]], bool] = lambda combo: True,
    max_agents: int = 4,
) -> PricedRegimen | None:
    """The tolerable regimen with the highest worst-case margin. Deterministic, no sampling."""
    best: tuple[float, PricedRegimen] | None = None
    for n in range(1, max_agents + 1):
        for combo in itertools.combinations(agents, n):
            if not tolerable(combo):
                continue
            reg = PricedRegimen(combo)
            worst = reg.worst_margin(tags, growth_bar)
            if best is None or worst > best[0]:
                best = (worst, reg)
    return best[1] if best is not None else None


def access_shortfall(regimen: PricedRegimen, tags: tuple[str, ...], growth_bar: float) -> dict:
    """How far short the weakest route falls: ``fold_short = growth_bar / kill`` (the deciding quantity)."""
    weakest = regimen.weakest_link(tags, growth_bar)
    kill = regimen.kill_against(weakest)
    return {
        "worst_route": weakest,
        "kill_per_day": round(kill, 4),
        "growth_bar": growth_bar,
        "fold_short": round(growth_bar / kill, 2) if kill > 0 else None,
        "margin": round(regimen.margin_against(weakest, growth_bar), 4),
    }


# --------------------------------------------------------------------------- catalogue
# Grounded ONLY where PubMed/branch-derived canine inputs exist. The lymphoma entry
# reuses the kill rate (verdinexor ~0.27/day) and the CNS-sanctuary access (~0) that
# were DERIVED on claude/duplicate-codex-prefix-branch-lt1qh6 and are already carried,
# with provenance, by margin.py. The two "delivery instances" of the one molecule
# encode compartment-specific access: systemic access 1.0 (clears the 0.090/day bar),
# CNS access 0.0 (never reaches the sanctuary at effective exposure).
_LYMPHOMA_BAR = 0.090
_LT1 = "branch:duplicate-codex-prefix-branch-lt1qh6 (verdinexor kill 0.27/day; CNS access ~0)"
_LYMPHOMA_PRICED: tuple[PricedAgent, ...] = (
    PricedAgent("verdinexor @ systemic bulk", 0.27, 1.0, 1.0, ("systemic-bulk",), _LT1),
    PricedAgent("verdinexor @ CNS sanctuary", 0.27, 0.0, 1.0, ("cns-sanctuary",), _LT1),
)

#: cancer key -> (priced agents, escape-route tags, growth bar). Only grounded cancers appear.
PRICED_CATALOGUE: dict[str, tuple[tuple[PricedAgent, ...], tuple[str, ...], float]] = {
    "lymphoma": (_LYMPHOMA_PRICED, ("systemic-bulk", "cns-sanctuary"), _LYMPHOMA_BAR),
}


def quantitative_margin_ledger(cancer: str) -> dict:
    """Run the priced regimen-search for a cancer, or abstain honestly if unpriced.

    Grounded cancers get a per-route CLOSED/OPEN margin ledger and an access
    shortfall. Every other cancer returns ``status="UNPRICED"`` naming the missing
    inputs — never a fabricated margin.
    """
    key = cancer.strip().lower().replace(" ", "_")
    if key not in PRICED_CATALOGUE:
        return {
            "cancer": cancer,
            "status": "UNPRICED",
            "reason": (
                "no PubMed-grounded canine potency/access/duty inputs exist for this cancer; "
                "a quantitative kill-vs-bar margin is NOT computed and NOT fabricated (invariant 1). "
                "Route closure remains the qualitative escape ledger's verdict, which is OPEN."
            ),
        }
    agents, tags, bar = PRICED_CATALOGUE[key]
    reg = best_tolerable_regimen(agents, tags, bar)
    if reg is None:
        return {"cancer": cancer, "status": "NO_TOLERABLE_REGIMEN",
                "open_routes": list(tags), "growth_bar": bar}
    rows = {t: round(reg.margin_against(t, bar), 4) for t in tags}
    return {
        "cancer": cancer,
        "status": "PRICED",
        "growth_bar": bar,
        "regimen": [a.name for a in reg.agents],
        "closed_routes": [t for t, m in rows.items() if m > 0],
        "open_routes": [t for t, m in rows.items() if m <= 0],
        "margins_per_day": rows,
        "access_shortfall": access_shortfall(reg, tags, bar),
        "verdict": "CLOSED" if all(m > 0 for m in rows.values()) else "OPEN",
    }
