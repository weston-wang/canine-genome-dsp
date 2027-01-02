"""Report 347's flagged repricing risk, measured and found not to bite (report 349).

Report 347 closed on a live concern. ``delivery_calibration`` -- the layer that resolves an
in-vitro rate into a delivered one -- covers lymphoma alone, so the other 21 diseases' rates enter
undiscounted; and four arms whose own anchors report a progression window are priced 1.67x to 5.00x
above what those anchors imply. Against a tolerance report 347 put at 0.75, and report 348 then
narrowed to 1.00, a collective overstatement of that size looked decisive.

It is not. Repriced to their own anchor-implied bounds, the four arms change **no verdict in any
disease, with or without the forward layer**. This module measures that and says why, because the
reason is more interesting than the result.

Why it cannot bite
------------------
Report 344 established that 16 of the 22 diseases do not close on their own program at all: with
the forward layer removed, 119 routes open across the package. Mast cell tumour, urothelial
carcinoma and hemangiosarcoma -- the three holding all four of the repriced arms -- are among those
sixteen, and leave 7, 7 and 9 routes open respectively however their arms are priced.

**How a non-closing arm is priced cannot change a verdict it was not deciding.** Report 347 looked
for its overstatement in the one place it could not matter. The concern was correctly identified
and correctly reported; the measurement retires it.

That is not a reassurance about the package's rates generally. It is the narrower and less
comfortable point that the licensed and extra-label arms in those three diseases were never what
closed them. The forward arms close them, at any licensed price.

The census survives report 348
------------------------------
Report 344's figures were computed before report 348 doubled histiocytic sarcoma's growth bar, so
they needed rechecking rather than assuming. They hold exactly: 119 routes, 16 of 22, the same six
diseases closing on their own. Histiocytic sarcoma's own program opens the same 7 routes at 0.09
and at 0.19, which is the reason -- those routes are open because its arms do not cover the traits,
not because the margin is thin. A structural gap does not move when a rate does.

Credit
------
The forward-dependence census and the 119 figure are report 344's
(``what_the_forward_layer_actually_carries``), as corrected by report 345 on leukemia. This module
re-measures them at report 348's bars and adds only the repricing probe.

Limitations
-----------
Four arms of eighty carry an anchor with a progression window, so this probe speaks for those four
and the three diseases holding them, not for the package's pricing as a whole. The 17 remaining
diseases outside lymphoma still have undiscounted rates and no anchor to test them against; that
gap is report 347's and stays open. A negative result here closes one route of enquiry, not the
question.
"""

from __future__ import annotations

import dataclasses

from canine_onc.escape.the_robustness_sweep_measured_the_wrong_program import (
    ANCHOR_IMPLIED_DELIVERED_BOUNDS,
)

__all__ = [
    "ANCHOR_REPRICED_DISEASES",
    "THE_CENSUS_SURVIVES_THE_BAR_CORRECTION",
    "THE_REPRICING_COULD_NOT_HAVE_BITTEN",
    "repricing_changes_no_verdict",
    "the_open_routes_are_structural_not_marginal",
]


ANCHOR_REPRICED_DISEASES: tuple[str, ...] = tuple(
    sorted({d for d, _, _, _ in ANCHOR_IMPLIED_DELIVERED_BOUNDS})
)

THE_REPRICING_COULD_NOT_HAVE_BITTEN: str = (
    "All three diseases holding the four anchor-contradicted arms are among report 344's sixteen "
    "that do not close on their own program. How a non-closing arm is priced cannot change a "
    "verdict it was not deciding, so report 347's overstatement was flagged in the one place it "
    "could not matter. The concern was right; the measurement retires it."
)

THE_CENSUS_SURVIVES_THE_BAR_CORRECTION: str = (
    "Report 344's census was computed before report 348 doubled histiocytic sarcoma's bar, so it "
    "was rechecked rather than assumed. It holds exactly: 119 routes open without the forward "
    "layer and 16 of 22 stop closing. Histiocytic sarcoma's own program opens the same seven "
    "routes at both bars, because those routes are open on traits its arms do not cover and a "
    "structural gap does not move when a rate does."
)


def _open_routes(disease: str, *, forward: bool, reprice: bool, draws: int, seed: int) -> int:
    """Open routes for one disease, optionally with the forward layer and the repricing."""
    from canine_onc.escape.forward_candidate_arms import extend_with_forward_candidates
    from canine_onc.escape.program_simulation import ProgramArmSet
    from canine_onc.escape.simulation_derived_closure import derived_route_status, growth_bar_for
    from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

    base = PROGRAM_ARM_SETS[disease]()
    full = extend_with_forward_candidates(base) if forward else base
    # The anchor-implied delivered rate is the disease's own bar: a progression window that long
    # means the arm held the tumour AT its bar and no better.
    bar = growth_bar_for(disease)
    repriced = {a for d, a, _, _ in ANCHOR_IMPLIED_DELIVERED_BOUNDS if d == disease}
    arms = tuple(
        dataclasses.replace(a, kill_per_day=bar) if (reprice and a.name in repriced) else a
        for a in full.arms
    )
    status = derived_route_status(
        ProgramArmSet(disease, arms), disease=disease, draws=draws, seed=seed
    )
    return sum(1 for s in status.values() if s.traversed_in_simulation)


def repricing_changes_no_verdict(*, draws: int = 48, seed: int = 7) -> dict:
    """Each affected disease at its carried prices and at its anchor-implied bounds."""
    rows = []
    for disease in ANCHOR_REPRICED_DISEASES:
        row = {
            "disease": disease,
            "own_arms": _open_routes(
                disease, forward=False, reprice=False, draws=draws, seed=seed
            ),
            "own_arms_repriced": _open_routes(
                disease, forward=False, reprice=True, draws=draws, seed=seed
            ),
            "with_forward": _open_routes(
                disease, forward=True, reprice=False, draws=draws, seed=seed
            ),
            "with_forward_repriced": _open_routes(
                disease, forward=True, reprice=True, draws=draws, seed=seed
            ),
        }
        row["repricing_moved_nothing"] = (
            row["own_arms"] == row["own_arms_repriced"]
            and row["with_forward"] == row["with_forward_repriced"]
        )
        rows.append(row)
    return {
        "rows": tuple(rows),
        "n_arms_repriced": len(ANCHOR_IMPLIED_DELIVERED_BOUNDS),
        "repricing_changes_no_verdict": all(r["repricing_moved_nothing"] for r in rows),
        "all_still_close_with_the_forward_layer": all(
            r["with_forward_repriced"] == 0 for r in rows
        ),
        "none_closes_on_its_own_program": all(r["own_arms"] > 0 for r in rows),
        "the_finding": THE_REPRICING_COULD_NOT_HAVE_BITTEN,
    }


def the_open_routes_are_structural_not_marginal(*, draws: int = 48, seed: int = 7) -> dict:
    """Histiocytic sarcoma's own program at both bars, which is why report 344's census holds."""
    from canine_onc.escape.program_simulation import ProgramArmSet
    from canine_onc.escape.simulation_derived_closure import derived_route_status
    from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS

    counts = {}
    for bar in (0.09, 0.19):
        status = derived_route_status(
            ProgramArmSet("histiocytic_sarcoma", PROGRAM_ARM_SETS["histiocytic_sarcoma"]().arms),
            disease="histiocytic_sarcoma", draws=draws, seed=seed, g=bar,
        )
        counts[bar] = sum(1 for s in status.values() if s.traversed_in_simulation)
    return {
        "open_at_the_inherited_bar": counts[0.09],
        "open_at_the_bounded_bar": counts[0.19],
        "the_gap_is_structural": counts[0.09] == counts[0.19],
        "the_finding": THE_CENSUS_SURVIVES_THE_BAR_CORRECTION,
    }
