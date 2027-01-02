"""The evidence axis is over-represented, not idle -- the objective-drop swap test report 275 called for.

Report 275 found the combination engine's ``evidence_quality`` and ``uncertainty`` objectives near-collinear
(Spearman -0.94) and flagged ``uncertainty`` as a candidate to drop by invariant 6 -- but explicitly did not
assert whether dropping it changes the Pareto frontier, deferring that to "its own swap test". This module
is that test. It recomputes the engine's Pareto front-0 with objective columns removed and compares to the
full five-objective front.

The outcome is decisive and two-sided. Dropping EITHER member of the collinear pair (``uncertainty`` or
``evidence_quality``) leaves the front-0 set identical (Jaccard 1.0): the pair is over-represented and one
dimension carries the whole frontier contribution of the other. But dropping BOTH -- removing the evidence
axis entirely -- changes the front materially (Jaccard about 0.46). So the evidence axis is not idle: it
carries real decision weight; it is simply represented twice when once would do.

This substantiates and sharpens report 275's recommendation: drop exactly ONE of the pair (safe -- the
ranking output is unchanged, confirmed here), never both (the axis matters). It is a falsification test of
the redundancy flag, not a change to the engine (the objective set is a separate contract decision); it
sets no clearance value and moves no escape route. Reuses report 271's engine builder. Inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md``. No PMID is cited, so the citation census is unchanged.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_frontier_is_selective_under_a_label_shuffle_null import (
    build_lymphoma_combination_engine,
)

__all__ = [
    "frontier_under_objective_drop",
    "the_over_representation_claim",
    "what_this_swap_test_does_not_establish",
]


def _front0_indices(minimisation):
    """Indices of the Pareto non-dominated set of a minimisation matrix (vectorised)."""
    import numpy as np

    n = minimisation.shape[0]
    front = set()
    for i in range(n):
        dominated = np.all(minimisation <= minimisation[i], axis=1) & np.any(
            minimisation < minimisation[i], axis=1
        )
        dominated[i] = False
        if not dominated.any():
            front.add(i)
    return front


def _front0_for_columns(raw, senses, columns):
    """Front-0 index set using only the given objective columns."""
    sub = raw[:, columns].copy()
    for local, j in enumerate(columns):
        if senses[j] == "max":
            sub[:, local] = -sub[:, local]
    return _front0_indices(sub)


def _jaccard(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if (a | b) else 1.0


def frontier_under_objective_drop() -> dict[str, object]:
    """Compare the engine's Pareto front-0 with objective columns dropped, vs the full five."""
    import numpy as np

    from canine_onc.combination import OBJECTIVE_SENSES

    engine = build_lymphoma_combination_engine()
    candidates, _ = engine.rank()
    names = list(OBJECTIVE_SENSES)
    senses = [OBJECTIVE_SENSES[n] for n in names]
    raw = np.array([[c.objectives[n] for n in names] for c in candidates], dtype=float)
    reproduces = np.array([bool(c.reproduces_protocol) for c in candidates])

    unc = names.index("uncertainty")
    ev = names.index("evidence_quality")
    all_cols = list(range(len(names)))

    full = _front0_for_columns(raw, senses, all_cols)
    drop_unc = _front0_for_columns(raw, senses, [j for j in all_cols if j != unc])
    drop_ev = _front0_for_columns(raw, senses, [j for j in all_cols if j != ev])
    drop_both = _front0_for_columns(raw, senses, [j for j in all_cols if j not in (unc, ev)])

    def novel(front: set) -> set:
        return {i for i in front if not reproduces[i]}

    def cell(front: set) -> dict[str, object]:
        return {
            "size": len(front),
            "jaccard_vs_full": round(_jaccard(full, front), 4),
            "added": len(front - full),
            "removed": len(full - front),
        }

    single_drop_identical = (
        _jaccard(full, drop_unc) == 1.0 and _jaccard(full, drop_ev) == 1.0
    )
    novel_identical_under_single_drop = (
        novel(drop_unc) == novel(full) and novel(drop_ev) == novel(full)
    )
    return {
        "full_front0_size": len(full),
        "drop_uncertainty": cell(drop_unc),
        "drop_evidence_quality": cell(drop_ev),
        "drop_both_evidence_objectives": cell(drop_both),
        "single_drop_leaves_frontier_identical": bool(single_drop_identical),
        "dropping_both_changes_frontier": bool(_jaccard(full, drop_both) < 1.0),
        "novel_frontier_identical_under_single_drop": bool(novel_identical_under_single_drop),
        "evidence_axis_is_over_represented_not_idle": bool(
            single_drop_identical and _jaccard(full, drop_both) < 1.0
        ),
    }


def the_over_representation_claim() -> Claim:
    """The claim: one collinear objective is droppable (frontier-invariant); the axis itself is not."""
    result = frontier_under_objective_drop()
    both = result["drop_both_evidence_objectives"]
    return Claim(
        name="the_evidence_axis_is_over_represented_not_idle",
        statement=(
            "The combination engine's Pareto front-0 is unchanged (Jaccard 1.0, size "
            f"{result['full_front0_size']}) when either collinear evidence objective (uncertainty or "
            "evidence_quality) is dropped, and the novel frontier is likewise unchanged, but it changes "
            f"materially (Jaccard {both['jaccard_vs_full']}) when both are dropped. So the evidence axis is "
            "over-represented, not idle: it carries real decision weight yet is represented twice when once "
            "would do. This substantiates report 275's flag -- drop exactly one of the pair, never both -- "
            "as a falsification test, not an engine change; it moves no escape route."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "canine_onc.escape.the_evidence_axis_is_over_represented_not_idle::"
                "frontier_under_objective_drop"
            ),
            note=(
                "a passing in-repo control is a measurement of the software: the front-0 sets are recomputed "
                "from the committed engine with objective columns removed; nothing is fabricated and the "
                "engine's objective set is not altered"
            ),
            scope="population",
            stipulated_inputs=(
                ("that the frontier is the Pareto front-0 of the lymphoma universe under the engine's "
                "objective senses; a different catalogue could change the sizes but not the by-construction "
                "collinearity of the pair"),
                ("that 'droppable' means the front-0 and novel-frontier index sets are unchanged, the "
                "strongest invariance; a weaker ranking metric could still shift"),
            ),
        ),
        tags=("report-277", "invariant-6", "M5", "objective-redundancy", "swap-test"),
    )


def what_this_swap_test_does_not_establish() -> tuple[str, ...]:
    """Limits of the objective-drop swap test, stated before anything is read out of it."""
    return (
        ("That the engine should be changed. The test substantiates a drop recommendation; altering the "
        "objective set is a separate contract decision, not made here."),
        ("That the evidence axis is unimportant. Dropping both evidence objectives changes the frontier "
        "materially -- the axis carries decision weight; it is only over-represented, not idle."),
        ("That either objective is individually meaningless. Each alone reproduces the full frontier; the "
        "redundancy is that the pair is collinear, so one suffices."),
        ("That this changes M5 or any grade. M5 stays CLOSED; this is an invariant-6 falsification test of "
        "report 275's flag and moves nothing."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
