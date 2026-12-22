"""The complementarity ranking is robust to the RWR restart parameter -- a no-tuning control (M5-adjacent).

Report 273 showed the combination engine's RWR ``mechanistic_complementarity`` objective is
decision-relevant. But RWR carries a free parameter -- ``restart`` (the walker's teleport-to-seed
probability, default 0.3). A free parameter is a tuning degree of freedom, and methodological hatch M5
(metric gaming: cherry-picking the favourable metric) warns that such a lever could be set to flatter the
result. This module runs the control: does the complementarity RANKING, and the Pareto "novel frontier",
depend on the restart choice? If they move with restart, the default 0.3 would be a hidden tuning surface;
if they are stable, restart is not a gaming lever and the default is not cherry-picked.

Across a reasonable restart range the ranking is essentially invariant (Spearman >= 0.999 vs the default),
and the novel frontier is IDENTICAL across the whole low-restart regime that contains the default
(restart <= 0.3), shifting by only two pairs at high restart (restart >= 0.4, where the walker barely
propagates). So restart is not a ranking-gaming lever, and the default 0.3 sits inside a flat region rather
than at a cherry-picked peak. This is a MEASURED no-tuning control; it hardens report 273's objective
characterisation and the M5 closure without changing any grade or moving any escape route. Reuses report
271's engine/front-0 routine and report 273's dependency-light Spearman. Inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md``. No PMID is cited, so the citation census is unchanged.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_frontier_is_selective_under_a_label_shuffle_null import (
    build_lymphoma_combination_engine,
)
from canine_onc.escape.the_propagation_objective_is_decision_relevant_but_unvalidated import (
    _spearman,
)

__all__ = [
    "restart_sensitivity",
    "the_restart_robustness_claim",
    "what_this_restart_control_does_not_establish",
]

# The restart values swept and the engine's default. Plain data, not a typed quantity constant.
_RESTART_GRID: tuple[float, ...] = (0.1, 0.2, 0.3, 0.4, 0.5)
_DEFAULT_RESTART: float = 0.3


def _complementarity_vector(engine, restart: float):
    """Per-pair RWR complementarity at a given restart, in engine pair order."""
    from itertools import combinations

    import numpy as np

    net = engine.network
    drugs = engine.drugs
    out: list[float] = []
    for a, b in combinations(sorted(drugs), 2):
        da, db = drugs[a], drugs[b]
        ta = {g: w for g, w in da.targets.items() if g in net.nodes}
        tb = {g: w for g, w in db.targets.items() if g in net.nodes}
        out.append(net.complementarity(ta, tb, restart=restart)["complementarity"] if (ta and tb) else 0.0)
    return np.array(out, dtype=float)


def _frontier_at(engine, restart: float, base_raw, col: int, senses):
    """The Pareto front-0 index set when the complementarity column is recomputed at ``restart``."""
    import numpy as np

    raw = base_raw.copy()
    raw[:, col] = _complementarity_vector(engine, restart)
    minim = raw.copy()
    for j, sense in enumerate(senses):
        if sense == "max":
            minim[:, j] = -minim[:, j]
    n = minim.shape[0]
    front = set()
    for i in range(n):
        le_all = np.all(minim <= minim[i], axis=1)
        lt_any = np.any(minim < minim[i], axis=1)
        dominated = le_all & lt_any
        dominated[i] = False
        if not dominated.any():
            front.add(i)
    return front


def restart_sensitivity() -> dict[str, object]:
    """Sweep the RWR restart parameter; report ranking and frontier stability vs the default."""
    import numpy as np

    from canine_onc.combination import OBJECTIVE_SENSES

    engine = build_lymphoma_combination_engine()
    candidates, _ = engine.rank()
    names = list(OBJECTIVE_SENSES)
    senses = [OBJECTIVE_SENSES[n] for n in names]
    col = names.index("mechanistic_complementarity")
    base_raw = np.array([[c.objectives[n] for n in names] for c in candidates], dtype=float)

    reference = _complementarity_vector(engine, _DEFAULT_RESTART)
    frontier_default = _frontier_at(engine, _DEFAULT_RESTART, base_raw, col, senses)

    cells = []
    for restart in _RESTART_GRID:
        vec = _complementarity_vector(engine, restart)
        frontier = _frontier_at(engine, restart, base_raw, col, senses)
        jac = (
            len(frontier_default & frontier) / len(frontier_default | frontier)
            if (frontier_default | frontier)
            else 1.0
        )
        cells.append({
            "restart": restart,
            "spearman_vs_default": round(_spearman(vec, reference), 4),
            "front0_size": len(frontier),
            "frontier_jaccard_vs_default": round(jac, 4),
        })
    min_spearman = min(c["spearman_vs_default"] for c in cells)
    # the low-restart regime that contains the default: restart <= default
    low_regime = [c for c in cells if c["restart"] <= _DEFAULT_RESTART]
    return {
        "restart_grid": _RESTART_GRID,
        "default_restart": _DEFAULT_RESTART,
        "cells": cells,
        "min_spearman_vs_default": min_spearman,
        "ranking_is_robust": bool(min_spearman >= 0.95),
        "frontier_identical_across_low_regime": all(
            c["frontier_jaccard_vs_default"] == 1.0 for c in low_regime
        ),
        "max_frontier_departure": round(1.0 - min(c["frontier_jaccard_vs_default"] for c in cells), 4),
        "default_is_not_cherry_picked": bool(
            min_spearman >= 0.95
            and all(c["frontier_jaccard_vs_default"] == 1.0 for c in low_regime)
        ),
    }


def the_restart_robustness_claim() -> Claim:
    """The no-tuning claim: the complementarity ranking does not move with the restart parameter."""
    result = restart_sensitivity()
    return Claim(
        name="the_complementarity_ranking_is_robust_to_the_rwr_restart_parameter",
        statement=(
            "Sweeping the RWR restart parameter over "
            f"{result['restart_grid']}, the complementarity ranking is essentially invariant "
            f"(Spearman >= {result['min_spearman_vs_default']} vs the default {result['default_restart']}) "
            "and the Pareto novel frontier is identical across the whole low-restart regime containing the "
            f"default (restart <= {result['default_restart']}), departing by at most "
            f"{result['max_frontier_departure']} (Jaccard) only at high restart. The restart parameter is "
            "therefore not a ranking-gaming lever and the default is not cherry-picked -- it sits inside a "
            "flat region. A no-tuning control supporting methodological route M5; it changes no grade."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "canine_onc.escape.the_complementarity_ranking_is_robust_to_the_restart_parameter::"
                "restart_sensitivity"
            ),
            note=(
                "a passing in-repo control is a measurement of the software: the complementarity objective "
                "is recomputed from the committed network/catalogue across a restart grid; nothing is "
                "fabricated"
            ),
            scope="population",
            stipulated_inputs=(
                ("that the restart grid spans a reasonable range (0.1-0.5); extreme restarts near 0 or 1 "
                "degenerate the walk and are not probed"),
                ("that 'robust' means the ranking's Spearman vs the default stays near 1 and the default-"
                "regime frontier is unchanged, not that the frontier is literally constant for every "
                "restart (it admits two more pairs at high restart)"),
            ),
        ),
        tags=("report-274", "methodological", "M5", "no-tuning", "restart-parameter"),
    )


def what_this_restart_control_does_not_establish() -> tuple[str, ...]:
    """Limits of the restart-sensitivity control, stated before anything is read out of it."""
    return (
        ("That the objective is correct. Robustness to restart means the ranking is not a tuning artefact, "
        "not that the complementarity score predicts anything (report 273: unvalidated)."),
        ("That the frontier is restart-constant. It is identical across the default regime (restart <= "
        "0.3) but admits two more pairs at high restart (>= 0.4); the claim is default-regime stability."),
        ("That extreme restarts are safe. Restarts near 0 (ignores the seed) or 1 (no propagation) "
        "degenerate the walk and are outside the probed range."),
        ("That this changes M5 or any grade. M5 is already CLOSED; this adds a specific no-tuning control "
        "for one parameter and moves nothing."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
