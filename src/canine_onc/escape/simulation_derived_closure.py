"""Route status DERIVED from the program simulation, and reconciled against the asserted ledger.

Report 310. The programme had two layers that never met.

The lower layer is a real model: ``program_simulation`` integrates a two-compartment
cycling/quiescent system by closed-form matrix exponential, over Monte Carlo draws that sample
the growth rate, the cycling/quiescent exchange rates, the antigen-loss rate, the resistant,
adherent and plastic fractions, the MOMP retention and the CNS seeding fraction. Each
:class:`~canine_onc.escape.program_simulation.Arm` carries not just a kill rate but the RULES by
which each resistance trait blunts it.

The upper layer -- the one whose grades were reported -- decided a route's status like this::

    @property
    def grounded(self) -> bool:
        return bool(self.precedent.strip())

A path graded SPECULATIVE, REAL_PATH or CLOSABLE_NOW on a string-emptiness test and a hand-set
``agent_exists_today`` boolean. Only ``meets_bar_in_model`` was numeric, and it compared one
scalar against one bar.

The two layers were never connected. ``simulate_program``, ``simulate_ensemble`` and
``eradication_ledger`` are referenced by four analysis modules and the test file, and by NO
per-disease ledger -- the lymphoma module, which is the hand-grounded reference implementation,
references none of them. The dynamics ran beside the verdicts, not into them.

When they are finally compared, they disagree almost completely, and the dynamics are the more
pessimistic side. For lymphoma the simulation leaves five of six trait-routes above one cell in
at least one draw, while the asserted ledger grades those same routes CLOSABLE_NOW.

This module does not discard either layer. They answer different questions, and the distinction
is real: the evidence ledger asks whether a route CAN be closed on its own terms from canine
evidence, while the simulation asks whether the route's escape is actually traversed when the
whole program runs against a sampled tumour. A route that is closable in principle and still
traversed in practice is not a closed route. So the composite below requires BOTH, and reports
every disagreement by name rather than letting the friendlier layer speak for the pair.
"""

from __future__ import annotations

import contextlib
import io
from dataclasses import dataclass

from canine_onc.escape.per_disease_bars_19 import disease_bar
from canine_onc.escape.program_simulation import (
    _BAR,
    ProgramArmSet,
    simulated_route_status,
)

__all__ = [
    "SIMULATION_TRAIT_ROUTES",
    "DerivedRouteStatus",
    "composite_route_verdict",
    "derived_route_status",
    "growth_bar_for",
    "reconcile_asserted_against_derived",
]

#: Which individual escape tags each simulated trait-route speaks for. The simulation groups
#: routes by the TRAIT that carries them, because a trait is what a state in the lattice holds;
#: the ledger grades them one tag at a time. This is the map between the two, and it is stated
#: once here rather than re-derived at each call site.
SIMULATION_TRAIT_ROUTES: dict[str, tuple[str, ...]] = {
    "L1/L3/L7 (efflux, bypass, clonal)": ("L1", "L3", "L7"),
    "L2/L9 (antigen loss, immune evasion)": ("L2", "L9"),
    "L5 (persister)": ("L5",),
    "L8 (niche / CAM-DR)": ("L8",),
    "L10 (metabolic plasticity)": ("L10",),
    "L6 (sanctuary / CNS)": ("L6",),
}


@dataclass(frozen=True)
class DerivedRouteStatus:
    """One route's status as the DYNAMICS report it, with the sampling that produced it."""

    route_tag: str
    traversed_in_simulation: bool
    trait_route: str
    draws: int
    days: float
    basis: str

    def __post_init__(self) -> None:
        if not self.route_tag.strip():
            raise ValueError("a derived status must name its route")
        if self.draws < 1:
            raise ValueError(f"{self.route_tag}: draws must be positive")
        if self.days <= 0:
            raise ValueError(f"{self.route_tag}: days must be positive")
        if not self.basis.strip():
            raise ValueError(f"{self.route_tag}: a derived status must state its basis")

    @property
    def derived_status(self) -> str:
        """OPEN when the escape is traversed by a surviving state; CLOSED when it is not."""
        return "OPEN_BY_SIMULATION" if self.traversed_in_simulation else "CLOSED_BY_SIMULATION"


def growth_bar_for(disease: str | None) -> float:
    """The per-disease growth bar, or the global default when the disease has no entry.

    Report 316. ``simulate_program`` shipped with a single hard-coded ``_BAR = 0.090``/day
    applied to all 22 diseases, while ``per_disease_bars_19`` already held five distinct bars
    spanning 0.02 to 0.12/day. The simulation referenced that table ZERO times, so an indolent
    thyroid carcinoma and a leukemia were given the same doubling time. That is report 309's
    defect in the dynamics instead of the verdict table: a per-disease table exists and the
    aggregate apparatus ignores it, manufacturing uniform results.

    Passing ``None``, or a disease with no entry, keeps the global default rather than inventing
    a bar -- three of the 22 diseases are not in the 19-disease table and must not be given a
    value they have no basis for.
    """
    if disease is None:
        return _BAR
    try:
        return float(disease_bar(disease))
    except (KeyError, ValueError):
        pass
    # REPORT 348 SUPPLIED THE BASIS THIS DOCSTRING RECORDED AS ABSENT. The three diseases outside
    # per_disease_bars_19 are now bounded from canine cohorts whose therapy was absent, palliative
    # or author-stated to be ineffective, by inverting l5_burden_scale's own relation. Imported
    # inside the function because that module reaches back into program_simulation for _BAR.
    # Hemangiosarcoma's bound returns the default it already had; histiocytic sarcoma's does not.
    from canine_onc.escape.the_three_bars_that_were_missing import bounded_bar_for

    bounded = bounded_bar_for(disease)
    return _BAR if bounded is None else float(bounded)


def derived_route_status(
    arm_set: ProgramArmSet,
    *,
    draws: int = 256,
    seed: int = 1,
    days: float = 720.0,
    disease: str | None = None,
    g: float | None = None,
) -> dict[str, DerivedRouteStatus]:
    """Run the program simulation and read a per-ROUTE-TAG status out of the surviving states.

    This is the interpretation step the programme was missing: the ensemble already computed
    which states survive above one cell, and which traits those states carry. Mapping that onto
    route tags turns a dynamical result into a statement about the escape universe.
    """
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        sim = simulated_route_status(
            arm_set,
            draws=draws,
            seed=seed,
            days=days,
            g=growth_bar_for(disease) if g is None else g,
        )
    out: dict[str, DerivedRouteStatus] = {}
    for trait_route, tags in SIMULATION_TRAIT_ROUTES.items():
        verdict = sim.get(trait_route, "")
        traversed = verdict.startswith("OPEN")
        for tag in tags:
            out[tag] = DerivedRouteStatus(
                route_tag=tag,
                traversed_in_simulation=traversed,
                trait_route=trait_route,
                draws=draws,
                days=days,
                basis=(
                    f"two-compartment cycling/quiescent dynamics over {draws} draws of "
                    f"{days:.0f} days, sampling growth, exchange, antigen loss, resistant, "
                    "adherent and plastic fractions, MOMP retention and CNS seeding; a route is "
                    "OPEN when a state carrying its trait stays above one cell in any draw"
                ),
            )
    return out


def reconcile_asserted_against_derived(
    disease: str,
    arm_set: ProgramArmSet,
    asserted: dict[str, object],
    *,
    draws: int = 256,
    seed: int = 1,
) -> dict[str, object]:
    """Compare the string-gated grades against the dynamics, naming every disagreement.

    The asserted buckets (``closable_now``, ``real_path``, ``speculative``) say how BUILDABLE a
    path is. The derived status says whether the escape is TRAVERSED when that program runs.
    They are different questions, so a disagreement is not automatically an error -- but a route
    the ledger calls deployable-today while the dynamics leave it populated is exactly the case a
    reader must be shown, and it was previously invisible.
    """
    derived = derived_route_status(arm_set, draws=draws, seed=seed)
    buildable = set(asserted.get("closable_now", ())) | set(asserted.get("real_path", ()))
    graded_now = set(asserted.get("closable_now", ()))

    traversed = {t for t, d in derived.items() if d.traversed_in_simulation}
    not_traversed = {t for t, d in derived.items() if not d.traversed_in_simulation}

    claimed_now_but_traversed = sorted(graded_now & traversed)
    buildable_and_not_traversed = sorted(buildable & not_traversed)
    return {
        "disease": disease,
        "n_routes_derived": len(derived),
        "derived_open": sorted(traversed),
        "derived_closed": sorted(not_traversed),
        "asserted_closable_now": sorted(graded_now),
        "claimed_deployable_today_but_traversed_in_simulation": claimed_now_but_traversed,
        "buildable_and_not_traversed": buildable_and_not_traversed,
        "the_layers_disagree": bool(claimed_now_but_traversed),
        "what_the_disagreement_means": (
            "A route in 'claimed_deployable_today_but_traversed_in_simulation' has licensed "
            "canine agents behind it AND a state carrying its trait still above one cell when "
            "the program is run. Buildability and sufficiency are different properties: the "
            "arms exist, and on these dynamics they do not finish the job. Reporting the "
            "buildable grade alone would state the first and hide the second."
        ),
    }


def composite_route_verdict(
    disease: str,
    arm_set: ProgramArmSet,
    asserted: dict[str, object],
    *,
    draws: int = 256,
    seed: int = 1,
) -> dict[str, object]:
    """A route counts CLOSED only if the evidence closes it AND the dynamics do not traverse it.

    This is the conjunction AGENTS.md invariant 7 asks for, applied across the two layers rather
    than within one of them. It can only ever be more conservative than either layer alone, and
    it is reported beside both, never in place of them.
    """
    rec = reconcile_asserted_against_derived(
        disease, arm_set, asserted, draws=draws, seed=seed
    )
    derived_closed = set(rec["derived_closed"])
    buildable = set(asserted.get("closable_now", ())) | set(asserted.get("real_path", ()))
    composite_closed = sorted(buildable & derived_closed)
    composite_open = sorted(set(rec["derived_open"]))
    return {
        "disease": disease,
        "composite_closed": composite_closed,
        "composite_open": composite_open,
        "n_composite_closed": len(composite_closed),
        "n_composite_open": len(composite_open),
        "every_route_closed_under_both_layers": not composite_open,
        "strictly_more_conservative_than_either_layer": (
            len(composite_closed) <= len(buildable)
            and len(composite_closed) <= len(derived_closed)
        ),
        "reconciliation": rec,
        "what_this_is_not": (
            "Not a replacement for either layer. The evidence ledger still answers whether a "
            "route can be closed on its own terms, and the simulation still answers whether the "
            "program traverses it. This reports only where both agree a route is finished, "
            "which is the claim a durability conjunction actually needs."
        ),
    }
