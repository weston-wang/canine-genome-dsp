"""Higher-fidelity closure of the clonal-heterogeneity route (L7).

The other route models decide *one* population. L7 is the escape where that is not
enough: a tumour is a mixture of subclones, and a therapy that clears the sensitive
clones is defeated by a single subclone it does not cover. The honest arithmetic here is
a **boolean conjunction over subclones**, never a probability -- AGENTS.md invariant 7
forbids answering durability with odds, and the classic "probability a resistant cell
pre-exists" (Goldie-Coldman) is exactly such an odds. This module instead asks whether
*every* subclone's net on-therapy rate declines past the bar.

Model. For subclones ``i`` with population fractions ``f_i`` and net on-therapy rates
``r_i`` (per day; supplied by the margin or the other route models), a mixture of
exponentials is asymptotically dominated by its largest exponent, so the long-run
population rate is

    population_rate = max_i r_i

The worst (least-declining / fastest-growing) subclone sets the outcome; no amount of
activity against the others changes it. The route is covered only if **every** subclone
declines past the bar:

    covered  <=>  for all i,  r_i < -bar

**The result a single-population model misses:** a therapy can look curative on the bulk
(the dominant clone declines steeply) while one uncovered subclone with ``r_i >= -bar``
keeps the conjunction OPEN. Closing L7 requires driving the *worst* subclone's rate past
the bar -- i.e. a combination that covers it -- not deeper suppression of the sensitive
majority.

Honesty guards (AGENTS.md invariants 1, 2, 7), all tested:

1. **Never odds.** The decision is a conjunction over named subclones; there is no
   probability-of-resistance output. :func:`clonal_closure` reports the uncovered
   subclones by name, in the spirit of the escape ledger.
2. **No fabricated subclone rate closes a route.** If any subclone's rate rests on an
   illustrative/ASSUMED basis, :func:`clonal_closure` returns OPEN, naming it.
3. **Coverage is not eradication of the conjunction.** Every subclone declining says the
   heterogeneity route is covered; it does not close the persister, sanctuary or antigen-
   loss routes, which remain separate.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.margin import GrowthBar
from canine_onc.escape.routes import ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "Subclone",
    "clonal_closure",
    "coverage_shortfall",
    "population_rate",
    "uncovered_subclones",
]


@dataclass(frozen=True)
class Subclone:
    """One tumour subclone: population fraction, net on-therapy rate, and provenance.

    ``fraction`` is in [0, 1]; ``net_rate`` is the per-day net on-therapy rate (negative =
    declining). ``basis`` is the evidence for the rate; an illustrative/ASSUMED basis cannot
    license a closure (see :func:`clonal_closure`).
    """

    name: str
    fraction: float
    net_rate: float
    basis: Claim

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("subclone name must be non-empty")
        if not (0.0 <= self.fraction <= 1.0):
            raise ValueError("subclone fraction must lie in [0, 1]")

    @property
    def basis_meets_bar(self) -> bool:
        return not self.basis.is_open


def population_rate(subclones: tuple[Subclone, ...]) -> float:
    """Asymptotic population net rate (per day): the maximum over subclones."""
    if not subclones:
        raise ValueError("need at least one subclone")
    return max(sc.net_rate for sc in subclones)


def uncovered_subclones(subclones: tuple[Subclone, ...], bar: GrowthBar) -> tuple[str, ...]:
    """Names of subclones not declining past the bar (``net_rate >= -bar``)."""
    return tuple(sc.name for sc in subclones if sc.net_rate >= -bar.rate_per_day)


def coverage_shortfall(subclones: tuple[Subclone, ...], bar: GrowthBar) -> float:
    """Extra per-day kill the worst-covered subclone still needs to be covered.

    The decision boundary for L7, in the same form the other nine route models
    expose their closing threshold. The route is covered only if the worst subclone
    declines past the bar (``population_rate < -bar``), so the shortfall is
    ``population_rate + bar``: ``> 0`` means that worst subclone is uncovered and a
    covering combination must add at least this much kill *to that subclone*
    (deeper suppression of the sensitive majority does nothing); ``<= 0`` means
    every subclone is covered. Not a probability -- a margin on the named worst
    clone (AGENTS.md invariant 7).
    """
    return population_rate(subclones) + bar.rate_per_day


def clonal_closure(
    route: EscapeRoute,
    subclones: tuple[Subclone, ...],
    *,
    bar: GrowthBar,
    caveat_sites: tuple[str, ...] = (),
) -> RouteClosure:
    """Decide the heterogeneity route (L7) as a boolean conjunction over subclones.

    * any subclone's rate on an illustrative/ASSUMED basis -> OPEN, naming it;
    * any subclone not declining past the bar -> OPEN, naming the uncovered subclones (the
      worst sets ``population_rate``);
    * every subclone declines past the bar, with caveats -> PARTIAL; with none -> CLOSED,
      on a DERIVED claim.

    No probability is computed; the verdict is a conjunction (invariant 7).
    """
    if not subclones:
        raise ValueError("need at least one subclone")

    unmeasured = tuple(sc.name for sc in subclones if not sc.basis_meets_bar)
    uncovered = uncovered_subclones(subclones, bar)
    worst = population_rate(subclones)

    open_reason = None
    if unmeasured:
        open_reason = (
            "subclone net rates are not all measured in dogs "
            f"(illustrative: {', '.join(unmeasured)}); the conjunction over subclones cannot "
            "be closed on unmeasured rates")
    elif uncovered:
        open_reason = (
            f"the worst subclone declines at only {-worst:+.3f}/day vs bar {bar.rate_per_day:.3f}/day; "
            f"uncovered subclones keep the conjunction OPEN: {', '.join(uncovered)}")

    if open_reason is not None:
        return RouteClosure(route, ClosureStatus.OPEN, f"none ({open_reason})", None)

    derived = Claim(
        name=f"{route.tag}-clonal-coverage",
        statement=(
            f"Boolean conjunction over {len(subclones)} subclones: the worst declines at "
            f"{-worst:+.3f}/day, beating the bar {bar.rate_per_day:.3f}/day, so every subclone "
            "is covered (no odds computed)."
        ),
        provenance=Provenance(
            Grade.DERIVED,
            source="derivation:clonal-conjunction",
            note="conjunction over named subclones, never a probability-of-resistance; "
                 "dominated by the worst subclone",
        ),
    )
    if caveat_sites:
        return RouteClosure(route, ClosureStatus.PARTIAL,
                            f"every subclone declines past the bar (worst {-worst:+.3f}/day); "
                            "named sites remain", derived, sites_open=caveat_sites)
    return RouteClosure(route, ClosureStatus.CLOSED,
                        f"every subclone declines past the bar (worst {-worst:+.3f}/day)",
                        derived)
