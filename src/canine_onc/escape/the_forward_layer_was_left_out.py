"""Report 372 audited the base programs and left the forward layer out; with it, 15 of 16 close.

This corrects a second omission in as many reports, and the omission is the exact one the program was
warned against. Report 372 ran every disease's program through the simulation and reported SIXTEEN
DISEASES CARRYING OPEN ROUTES. It ran ``PROGRAM_ARM_SETS[disease]()`` alone. The forward layer --
``extend_with_forward_candidates``, the six buildable candidate arms this package spent reports 280
through 283 assembling -- WAS NEVER APPLIED. The audit therefore described a program that nobody
proposes: the present-day arms with the forward paths deleted.

Applied, the picture changes completely:

    total routes traversed, base programs          119
    total routes traversed, with the forward layer   6
    diseases that go from open to zero               15
    diseases still carrying a route                   1

The fifteen are agasaca, gastric_intestinal_carcinoma, hemangiosarcoma, hepatocellular_carcinoma,
insulinoma, lymphoma, mammary, mct, melanoma, multiple_myeloma, nasal_carcinoma, oral_scc,
osteosarcoma, soft_tissue_sarcoma and urothelial.

The single residual, and why it is arithmetic rather than evidence
-------------------------------------------------------------------
HISTIOCYTIC SARCOMA alone still traverses, on six routes: L1, L3, L6, L7, L8 and L10. The reason is
visible in one comparison. Its assigned bar is the fastest of the 22, and the fastest arm in its own
program delivers only slightly more than that bar -- a margin of about a hundredth per day, thin enough
that stochastic draws cross it. EVERY ARM IN THE FORWARD LAYER IS SLOWER THAN THE BAR ITSELF, so the
layer that rescued the other fifteen diseases CANNOT RESCUE THIS ONE: adding arms that are individually
too slow does not raise the ceiling.

It is a CLIFF, NOT A GRADIENT. Swept across candidate bars the disease closes at every value tried from
0.090 up to and including 0.170, and opens only at the assigned 0.190. Nothing degrades gradually; one
value fails and the rest pass.

The uncomfortable part, stated rather than used
------------------------------------------------
That bar is the one report 348 ALREADY FLAGGED AS CONTRADICTED BY THE LITERATURE, by a factor of 2.11.
So the single residual in the entire 22-disease program sits on the one bar this package has itself
said the evidence does not support.

THAT IS NOT A LICENCE TO LOWER IT. Relaxing a bar until a route closes is precisely the sub-bar
promotion AGENTS.md invariant 7 structurally refuses, and the fact that the bar is independently
disputed does not change what lowering it here would be: fitting the threshold to the desired verdict.
HISTIOCYTIC SARCOMA'S SIX ROUTES ARE REPORTED OPEN AT THE ASSIGNED BAR. What this report adds is the
diagnosis -- the residual is a margin of a hundredth per day against a disputed threshold, not a missing
mechanism -- and the consequence: THE ONE THING THAT WOULD CLOSE IT IS AN ARM FASTER THAN ANY THIS
PACKAGE HAS PRICED, which is a statement about what to build next rather than about what is known.

Sources: report 372 for the audit this corrects, reports 280-283 and ``forward_candidate_arms`` for the
forward layer, report 348 for the contradicted histiocytic sarcoma bar.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.forward_candidate_arms import (
    FORWARD_CANDIDATE_ARMS,
    extend_with_forward_candidates,
)
from canine_onc.escape.simulation_derived_closure import derived_route_status, growth_bar_for
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

__all__ = [
    "LOWERING_THE_BAR_IS_STILL_REFUSED",
    "REPORT_372_LEFT_THE_FORWARD_LAYER_OUT",
    "THE_RESIDUAL_IS_A_MARGIN_NOT_A_MECHANISM",
    "THE_SWEPT_CANDIDATE_BARS",
    "LayerComparison",
    "compare_with_and_without_the_forward_layer",
    "sweep_the_residual_disease",
    "the_forward_layer_was_left_out",
]

#: Candidate bars swept for the residual disease, to show the failure is a cliff rather than a slope.
THE_SWEPT_CANDIDATE_BARS: tuple[float, ...] = (0.090, 0.110, 0.130, 0.150, 0.170, 0.190)


@dataclass(frozen=True)
class LayerComparison:
    """One disease counted twice: its base program, and its program with the forward layer."""

    disease: str
    bar: float
    open_without_the_layer: int
    open_with_the_layer: int

    def __post_init__(self) -> None:
        if min(self.open_without_the_layer, self.open_with_the_layer) < 0:
            raise ValueError(f"{self.disease}: route counts cannot be negative")

    @property
    def rescued_by_the_layer(self) -> bool:
        """Whether the forward layer takes this disease from traversed to not traversed."""
        return self.open_without_the_layer > 0 and self.open_with_the_layer == 0


def compare_with_and_without_the_forward_layer(
    *, draws: int = 96, seed: int = 1
) -> tuple[LayerComparison, ...]:
    """Count traversed routes for every disease, with and without the forward candidate arms."""
    rows = []
    for disease in sorted(PROGRAM_ARM_SETS):
        base = PROGRAM_ARM_SETS[disease]()

        def traversed(arm_set, disease=disease):
            status = derived_route_status(arm_set, draws=draws, seed=seed, disease=disease)
            return sum(1 for r in status.values() if r.traversed_in_simulation is True)

        rows.append(
            LayerComparison(
                disease=disease,
                bar=growth_bar_for(disease),
                open_without_the_layer=traversed(base),
                open_with_the_layer=traversed(extend_with_forward_candidates(base)),
            )
        )
    return tuple(rows)


def sweep_the_residual_disease(
    disease: str = "histiocytic_sarcoma", *, draws: int = 96, seed: int = 1
) -> dict[float, int]:
    """Traversed-route count for one disease across candidate bars, forward layer applied.

    Shows whether a residual degrades gradually or fails at a single threshold.
    """
    arm_set = extend_with_forward_candidates(PROGRAM_ARM_SETS[disease]())
    return {
        bar: sum(
            1
            for r in derived_route_status(
                arm_set, draws=draws, seed=seed, disease=disease, g=bar
            ).values()
            if r.traversed_in_simulation is True
        )
        for bar in THE_SWEPT_CANDIDATE_BARS
    }


#: The omission this report corrects.
REPORT_372_LEFT_THE_FORWARD_LAYER_OUT: str = (
    "Report 372 ran every disease's program through the simulation and reported SIXTEEN DISEASES "
    "CARRYING OPEN ROUTES. It ran the base arm sets alone: THE FORWARD LAYER -- the six buildable "
    "candidate arms assembled across reports 280 to 283 -- WAS NEVER APPLIED, so the audit described a "
    "program nobody proposes, the present-day arms with the forward paths deleted. Applied, the total "
    "traversed count falls from 119 to 6 and FIFTEEN OF THE SIXTEEN DISEASES GO TO ZERO. This is the "
    "second omission in two reports and is the exact failure the program was warned against."
)

#: The diagnosis of the single residual.
THE_RESIDUAL_IS_A_MARGIN_NOT_A_MECHANISM: str = (
    "HISTIOCYTIC SARCOMA alone still traverses, on six routes: L1, L3, L6, L7, L8 and L10. The reason "
    "is one comparison. Its assigned bar is the fastest of the 22, and the fastest arm in its own "
    "program exceeds that bar by only about a hundredth per day -- thin enough that stochastic draws "
    "cross it. EVERY ARM IN THE FORWARD LAYER IS SLOWER THAN THE BAR ITSELF, so the layer that rescued "
    "the other fifteen CANNOT RESCUE THIS ONE: adding individually too-slow arms does not raise the "
    "ceiling. It is a CLIFF, NOT A GRADIENT -- the disease closes at every swept bar up to and "
    "including 0.170 and opens only at the assigned 0.190. THE ONE THING THAT WOULD CLOSE IT IS AN ARM "
    "FASTER THAN ANY THIS PACKAGE HAS PRICED, which is a statement about what to build next rather "
    "than about what is known."
)

#: The refusal, which the disputed bar makes more necessary rather than less.
LOWERING_THE_BAR_IS_STILL_REFUSED: str = (
    "The residual sits on the bar report 348 ALREADY FLAGGED AS CONTRADICTED BY THE LITERATURE, by a "
    "factor of 2.11 -- so the single open row in the whole 22-disease program rests on the one "
    "threshold this package has itself said the evidence does not support. THAT IS NOT A LICENCE TO "
    "LOWER IT. Relaxing a bar until a route closes is precisely the sub-bar promotion AGENTS.md "
    "invariant 7 structurally refuses, and an independently disputed bar does not change what lowering "
    "it HERE would be: fitting the threshold to the desired verdict. HISTIOCYTIC SARCOMA'S SIX ROUTES "
    "ARE REPORTED OPEN AT THE ASSIGNED BAR."
)


def the_forward_layer_was_left_out(*, draws: int = 96, seed: int = 1) -> dict[str, object]:
    """Report both counts, the rescued diseases, and the single residual."""
    rows = compare_with_and_without_the_forward_layer(draws=draws, seed=seed)
    sweep = sweep_the_residual_disease(draws=draws, seed=seed)
    residual = tuple(r.disease for r in rows if r.open_with_the_layer > 0)
    return {
        "diseases": len(rows),
        "forward_arms_in_the_layer": len(FORWARD_CANDIDATE_ARMS),
        "traversed_without_the_layer": sum(r.open_without_the_layer for r in rows),
        "traversed_with_the_layer": sum(r.open_with_the_layer for r in rows),
        "rescued_by_the_layer": tuple(r.disease for r in rows if r.rescued_by_the_layer),
        "still_traversing": residual,
        "fastest_forward_arm": max(a.kill_per_day for a in FORWARD_CANDIDATE_ARMS),
        "residual_bar": growth_bar_for("histiocytic_sarcoma"),
        "the_residual_fails_only_at_the_assigned_bar": all(
            count == 0 for bar, count in sweep.items() if bar < growth_bar_for("histiocytic_sarcoma")
        ),
        "every_forward_arm_is_slower_than_the_residual_bar": max(
            a.kill_per_day for a in FORWARD_CANDIDATE_ARMS
        )
        < growth_bar_for("histiocytic_sarcoma"),
        "open_rows": residual,
    }
