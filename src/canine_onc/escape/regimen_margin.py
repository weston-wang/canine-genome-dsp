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
honestly exists. Today that is the canine-lymphoma agent catalogue, ported WITH
CREDIT from ``claude/duplicate-codex-prefix-branch-lt1qh6``
(``docs/LYMPHOMA_COVERAGE_LEDGER.md`` + ``core/lymphoma_catalogue.py``) and
re-verified against PubMed here:

* verdinexor (XPO1) — DERIVED. Canine lymphoma cell-line IC50 89.8–418 nM across 8
  lines (Primarizky 2025, PMID 40872651) × phase-II exposure at 1.5 mg/kg (Sadowski
  2018, PMID 30143046, ORR 37% overall / 71% T-cell). Branch-derived kill 0.27/day
  clears the bar — but DISAGREES with the measured clinical durability, so it does
  not by itself close the route (caveat carried).
* canine anti-CD20 mAb — MEASURED. CD21+ B-cells fall from 0.04 (d7) to 0.01 (d21)
  of baseline → ln(4)/14 = 0.099/day, sustained 4+ months (McLinden 2024, PMID
  38662527). Trial-stage product; CNS access ≈ 0.002 (antibody excluded).
* venetoclax — PARTIAL. Canine T-cell EC50 23 nM but B-cell EC50 288 µM / resistant
  (Jegatheeson 2023, PMID 36433867): T-lineage only.
* hydroxychloroquine — HINGE. 100× tumour accumulation vs plasma (Barnard 2014, PMID
  24991836); closes only if the (unmeasured) canine-lymphoma IC50 ≤ ~100 µM, and it
  is itself a P-gp substrate so NOT independent of the efflux route.
* doxorubicin / vincristine / cyclophosphamide — REGIMEN-CALIBRATED to CHOP's 98 %
  response (plasma-vs-IC50 under-predicts, so these are calibrated, never STRICT).
* prednisolone — BRACKET (0.0098–0.144/day; two canine measurements disagree ~15×);
  crosses the BBB (CNS access ~0.40), unlike the cytotoxics.

Running the engine reproduces the branch's HONEST headline, and its final position
after the full-universe sweep (``LYMPHOMA_CLOSING_COMBINATION.md``): a grounded
systemic combination clears the growth bar, but the conjunction does NOT close — the
CNS sanctuary stays sub-bar on existing agents (the intrathecal-pump / CD7-CAR-T
options that would close it are buildable, not existing), and every agent is
load-bearing (no fault tolerance). A positive margin on one axis is not a closed
conjunction. It is an analysis, not veterinary advice.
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
    grade: str = ""          # evidence grade of the potency: MEASURED / DERIVED / REGIMEN-CALIBRATED /
    #                          BRACKET / PARTIAL / HINGE / TRANSFER / ASSUMED / OUTCOME
    caveat: str = ""         # an honest caution that does not cancel the number but qualifies it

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
# Grounded ONLY where PubMed/branch-derived canine inputs exist. The lymphoma
# catalogue is ported WITH CREDIT from claude/duplicate-codex-prefix-branch-lt1qh6
# (LYMPHOMA_COVERAGE_LEDGER.md + core/lymphoma_catalogue.py) and re-verified against
# PubMed in this module's docstring. Each molecule appears as two "delivery instances"
# (one per compartment) encoding compartment-specific access: the systemic/nodal/marrow
# bulk (access 1.0 for a systemic drug) and the CNS sanctuary behind the blood-brain
# barrier, whose access is modality-specific (antibody ~0.002, most small molecules
# ~0.05, glucocorticoid ~0.40, CNS-penetrant nitrosourea ~0.50). The honest headline:
# a grounded systemic combination clears the 0.090/day bar, but NO existing agent lifts
# the CNS sanctuary above the bar (the intrathecal-pump / CD7-CAR-T options that would
# are buildable, not existing), so the conjunction stays OPEN.
_LYMPHOMA_BAR = 0.090  # branch GROWTH_PER_DAY 0.0903 (P-gp efflux clone under CHOP), SWEEP_growth_bar.md
_B = "branch:duplicate-codex-prefix-branch-lt1qh6/LYMPHOMA_COVERAGE_LEDGER.md"
_SYS, _CNS = ("systemic-bulk",), ("cns-sanctuary",)

_LYMPHOMA_PRICED: tuple[PricedAgent, ...] = (
    # verdinexor (XPO1) — DERIVED, PMID 40872651 (IC50 89.8–418 nM) × 30143046 (phase II).
    PricedAgent("verdinexor @ systemic", 0.27, 1.0, 1.0, _SYS, f"{_B}; PMID 40872651×30143046",
                "DERIVED", "derived kill 0.27/day clears the bar but DISAGREES with measured "
                "clinical durability (ORR 37%); does not by itself close the route"),
    PricedAgent("verdinexor @ CNS", 0.27, 0.05, 1.0, _CNS, f"{_B}; PMID 40872651×30143046",
                "DERIVED", "small molecule; CNS access ~0.05, far sub-bar in the sanctuary"),
    # canine anti-CD20 mAb — MEASURED, PMID 38662527 (ln(4)/14 = 0.099/day).
    PricedAgent("anti-CD20 mAb @ systemic", 0.099, 1.0, 1.0, _SYS, f"{_B}; PMID 38662527",
                "MEASURED", "trial-stage canine product (1E4-cIgGB)"),
    PricedAgent("anti-CD20 mAb @ CNS", 0.099, 0.002, 1.0, _CNS, f"{_B}; PMID 38662527",
                "MEASURED", "antibody essentially excluded from the CNS (~0.002)"),
    # CHOP cytotoxics — REGIMEN-CALIBRATED to CHOP's 98% response (PMID 26279153).
    PricedAgent("doxorubicin @ systemic", 0.150, 1.0, 1.0, _SYS, f"{_B} (REGIMEN-CALIBRATED)",
                "REGIMEN-CALIBRATED", "plasma-vs-IC50 under-predicts; calibrated to CHOP, never STRICT"),
    PricedAgent("doxorubicin @ CNS", 0.150, 0.05, 1.0, _CNS, f"{_B} (REGIMEN-CALIBRATED)",
                "REGIMEN-CALIBRATED", "small molecule; CNS access ~0.05"),
    PricedAgent("vincristine @ systemic", 0.150, 1.0, 1.0, _SYS, f"{_B} (REGIMEN-CALIBRATED)",
                "REGIMEN-CALIBRATED", "P-gp substrate (the escape that sets the bar)"),
    PricedAgent("cyclophosphamide @ systemic", 0.120, 1.0, 1.0, _SYS, f"{_B} (REGIMEN-CALIBRATED)",
                "REGIMEN-CALIBRATED", "active-metabolite IC50 differs 87× between labs"),
    # prednisolone — BRACKET 0.0098–0.144/day; crosses the BBB (the one non-cytotoxic that does).
    PricedAgent("prednisolone @ systemic", 0.100, 1.0, 1.0, _SYS, f"{_B} (BRACKET)",
                "BRACKET", "0.0098–0.144/day; two canine measurements disagree ~15×"),
    PricedAgent("prednisolone @ CNS", 0.100, 0.40, 1.0, _CNS, f"{_B} (BRACKET)",
                "BRACKET", "glucocorticoid crosses the BBB (~0.40), but 0.100×0.40 is still sub-bar"),
    # venetoclax — PARTIAL, T-lineage only (PMID 36433867: T-cell EC50 23 nM, B-cell 288 µM).
    PricedAgent("venetoclax @ systemic (T-cell only)", 0.150, 1.0, 1.0, _SYS, f"{_B}; PMID 36433867",
                "PARTIAL", "T-lineage only; B-cell resistant (EC50 288 µM); free fraction unmeasured"),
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
    open_routes = [t for t, m in rows.items() if m <= 0]
    # Grades/caveats of the agents that actually contribute, so a reader sees what the
    # computed margin stands on (invariant 7: closure needs bar-meeting evidence).
    contributing = {
        a.name: {"grade": a.grade, "caveat": a.caveat}
        for a in reg.agents if a.grade or a.caveat
    }
    return {
        "cancer": cancer,
        "status": "PRICED",
        "growth_bar": bar,
        "regimen": [a.name for a in reg.agents],
        "closed_routes": [t for t, m in rows.items() if m > 0],
        "open_routes": open_routes,
        "margins_per_day": rows,
        "access_shortfall": access_shortfall(reg, tags, bar),
        "verdict": "CLOSED" if all(m > 0 for m in rows.values()) else "OPEN",
        "evidence_grades": contributing,
        "closure_conditions": (
            "A positive systemic margin is NOT a closed conjunction. The CNS sanctuary "
            "stays sub-bar on every existing agent (only buildable options — a chronic "
            "intrathecal pump or a CD7 CAR-T — would lift it above the bar), and in the "
            "branch's full-universe sweep every agent was load-bearing (no fault "
            "tolerance). Verdinexor's derived kill also disagrees with its measured "
            "clinical durability. Route stays OPEN until a CNS-delivered agent exists "
            "and a fault-tolerant combination is shown."
            if open_routes else
            "All modelled routes clear the bar; see evidence_grades for what each stands on."
        ),
    }
