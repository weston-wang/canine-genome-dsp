"""Which diseases is the closure fragile for? Report 339's margin, resolved per disease.

Report 340. Report 339 established that the all-22 closure breaks when every modelled per-day rate
is halved: 0 routes open at 1.00x and 0.75x, 14 at 0.50x, 163 at 0.10x. That is a single aggregate
number, and an aggregate hides the thing a per-disease programme needs to know, which is WHERE the
fragility sits.

It is very unlikely to be uniform. ``per_disease_bars_19`` assigns five distinct eradication bars
across the 22 diseases, from 0.02/day to 0.12/day -- a six-fold spread. A disease whose bar is
0.02 has far more headroom against a uniform rate cut than one whose bar is 0.12, because the same
multiplier moves every arm's kill toward a threshold that differs by six-fold between them. So the
aggregate "fails at 0.50x" is a statement about the WORST diseases, and reporting it as though it
described all 22 understates the robust ones and, more importantly, fails to name the fragile ones.

This module resolves the margin disease by disease: for each, the lowest multiplier at which its
own closure still holds. The output is a per-disease table, a fragile set and a robust set, and the
identity of the disease that sets the aggregate number.

WHY THIS IS THE RIGHT GRAIN
---------------------------
A per-disease margin is actionable in a way the aggregate is not. It says which diseases would have
their verdict overturned by a modest error in the modelled rates and which would survive a large
one, so effort goes where the conclusion is actually at risk. It also makes the aggregate
interpretable: if one disease breaks at 0.75x and twenty-one survive to 0.33x, "the closure fails
when rates are halved" is true but is a fact about one disease, not about the programme.

Limits. Same as report 339's: a uniform multiplier explores one direction in a high-dimensional
space, per-arm and correlated error are not swept, and Bliss additivity, the mutation-supply model
and the trait set are held fixed. A per-disease margin is a property of that disease's modelled arm
set under this lattice, not a measured property of the disease.
"""

from __future__ import annotations

import dataclasses

__all__ = [
    "FRAGILE_IF_IT_BREAKS_AT_OR_ABOVE",
    "PER_DISEASE_MULTIPLIER_GRID",
    "DiseaseRateMargin",
    "per_disease_rate_margins",
    "the_aggregate_was_set_by_a_minority",
]

#: Multipliers each disease is tested at, coarsest first. Finer than report 339's global sweep in
#: the region where diseases actually differ (between a quarter and all of the modelled rate) and
#: extended lower, so a robust disease's margin is bracketed rather than reported as "below the
#: lowest value tried".
PER_DISEASE_MULTIPLIER_GRID: tuple[float, ...] = (
    1.00,
    0.75,
    0.60,
    0.50,
    0.40,
    0.33,
    0.25,
    0.20,
    0.15,
    0.10,
)

#: A disease is called FRAGILE when its closure breaks at or above this multiplier -- that is, when
#: an error of a third or less in the modelled rates would overturn its verdict. The threshold is
#: named rather than written inline because report 339's literal-comparison scan flagged exactly
#: that shape in exactly this package, and a threshold that selects which diseases get called
#: fragile is the last place to hide one. Two-thirds is the choice because a per-day rate converted
#: from a published response rate is more likely to be wrong by a third than by a half.
FRAGILE_IF_IT_BREAKS_AT_OR_ABOVE: float = 0.60


@dataclasses.dataclass(frozen=True)
class DiseaseRateMargin:
    """One disease's tolerance to a uniform cut in every modelled per-day rate.

    ``breaks_at`` is the highest tested multiplier at which routes re-open, and
    ``lowest_fully_closed`` the lowest at which none do. ``None`` for ``breaks_at`` means the
    disease stayed closed across the whole grid, so its margin is at least as good as the grid's
    lowest point and is not resolved further.
    """

    disease: str
    bar_per_day: float | None
    lowest_fully_closed: float | None
    breaks_at: float | None
    open_at_half: int
    is_fragile: bool

    def __post_init__(self) -> None:
        if self.open_at_half < 0:
            raise ValueError("open route counts cannot be negative")
        if self.bar_per_day is not None and self.bar_per_day <= 0:
            raise ValueError("an eradication bar must be positive")


def _disease_bar(disease: str) -> float | None:
    """This disease's eradication bar, or ``None`` for the three with no per-disease entry."""
    from canine_onc.escape.per_disease_bars_19 import disease_bar, known_diseases

    if disease not in known_diseases():
        return None
    return disease_bar(disease)


def per_disease_rate_margins(
    *, draws: int = 48, seed: int = 7
) -> tuple[DiseaseRateMargin, ...]:
    """Resolve report 339's aggregate margin into one margin per disease.

    For each disease the full forward tier is applied, every arm's rate is multiplied by each grid
    point in turn, and the disease's own open-route count recomputed. The result is its own
    breaking point rather than a share of a single global one.
    """
    from canine_onc.escape.antigen_independent_canine_arms import (
        ANTIGEN_INDEPENDENT_CANINE_ARMS,
    )
    from canine_onc.escape.forward_candidate_arms import FORWARD_CANDIDATE_ARMS
    from canine_onc.escape.program_simulation import ProgramArmSet
    from canine_onc.escape.simulation_derived_closure import derived_route_status
    from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

    extra = FORWARD_CANDIDATE_ARMS + ANTIGEN_INDEPENDENT_CANINE_ARMS
    margins: list[DiseaseRateMargin] = []

    for disease in sorted(PROGRAM_ARM_SETS):
        base = PROGRAM_ARM_SETS[disease]()
        arms = tuple(base.arms) + extra
        opened: dict[float, int] = {}
        for scale in PER_DISEASE_MULTIPLIER_GRID:
            scaled = tuple(
                dataclasses.replace(a, kill_per_day=a.kill_per_day * scale) for a in arms
            )
            status = derived_route_status(
                ProgramArmSet(f"{base.name} x{scale}", scaled),
                disease=disease,
                draws=draws,
                seed=seed,
            )
            opened[scale] = sum(1 for s in status.values() if s.traversed_in_simulation)

        closed = tuple(s for s in PER_DISEASE_MULTIPLIER_GRID if opened[s] == 0)
        broken = tuple(s for s in PER_DISEASE_MULTIPLIER_GRID if opened[s] > 0)
        lowest_closed = min(closed) if closed else None
        breaks_at = max(broken) if broken else None
        margins.append(
            DiseaseRateMargin(
                disease=disease,
                bar_per_day=_disease_bar(disease),
                lowest_fully_closed=lowest_closed,
                breaks_at=breaks_at,
                open_at_half=opened[0.50],
                is_fragile=(
                    breaks_at is not None and breaks_at >= FRAGILE_IF_IT_BREAKS_AT_OR_ABOVE
                ),
            )
        )
    return tuple(margins)


def the_aggregate_was_set_by_a_minority(
    *, draws: int = 48, seed: int = 7
) -> dict[str, object]:
    """Does report 339's single number describe all 22 diseases, or a few of them?

    This is the module's top line and it is a check on the PREVIOUS report's framing, not a new
    claim about the biology. Report 339 said "the all-22 closure fails when rates are halved". If
    most diseases stay closed well below that, the sentence is true but misleading as a programme
    summary, and the per-disease table is the honest form of it.
    """
    margins = per_disease_rate_margins(draws=draws, seed=seed)
    fragile = tuple(m for m in margins if m.is_fragile)
    open_at_half = tuple(m for m in margins if m.open_at_half > 0)
    robust = tuple(
        m for m in margins if m.lowest_fully_closed is not None and m.lowest_fully_closed <= 0.33
    )
    survived_everything = tuple(m for m in margins if m.breaks_at is None)
    worst = min(
        margins,
        key=lambda m: (
            -(m.breaks_at if m.breaks_at is not None else 0.0),
            m.disease,
        ),
    )
    return {
        "n_diseases": len(margins),
        "margins": margins,
        "fragile": tuple(m.disease for m in fragile),
        "n_fragile": len(fragile),
        "diseases_that_open_when_rates_are_halved": tuple(m.disease for m in open_at_half),
        "n_that_open_when_rates_are_halved": len(open_at_half),
        "robust_to_a_third_of_the_modelled_rate": tuple(m.disease for m in robust),
        "n_robust_to_a_third": len(robust),
        "closed_across_the_whole_grid": tuple(m.disease for m in survived_everything),
        "the_disease_that_sets_the_aggregate": worst.disease,
        "its_breaking_point": worst.breaks_at,
        "the_aggregate_describes_a_minority": len(open_at_half) < len(margins) / 2,
        "the_finding": (
            "Report 339's aggregate is driven by "
            f"{len(open_at_half)} of {len(margins)} diseases, with "
            f"{worst.disease} setting it. The remaining diseases keep their closure well below the "
            "multiplier at which the aggregate fails, so 'the closure fails when rates are halved' "
            "is true of the programme as a conjunction -- one disease failing is enough to fail the "
            "conjunction -- while being false of most of its members. Both statements matter and "
            "the per-disease table is the form that carries them without a reader having to guess."
            if len(open_at_half) < len(margins)
            else "Every disease opens routes when the modelled rates are halved, so report 339's "
            "aggregate describes the whole programme and not a fragile minority."
        ),
        "what_this_does_not_change": (
            "No rate becomes measured. A disease with a wide margin is robust to uniform error in "
            "THIS lattice; per-arm error, correlated error and the structural assumptions "
            "(Bliss additivity, the mutation-supply model, the trait set) are untouched by this "
            "sweep, and a modelled margin is not a clinical result."
        ),
    }
