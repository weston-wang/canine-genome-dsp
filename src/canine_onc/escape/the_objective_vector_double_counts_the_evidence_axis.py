"""The combination objective vector double-counts the evidence axis -- a redundancy flag (invariant 6).

The combination engine ranks pairs on FIVE objectives (mechanistic_complementarity, pathway_coverage,
evidence_quality, overlapping_toxicity, uncertainty). AGENTS.md invariant 6 -- beat a baseline or drop it
-- is usually read about whole methods, but it applies to objective DIMENSIONS too: an objective that
carries the same information as another is padding, inflates the nominal dimensionality (and therefore the
Pareto front, cf. report 271's selection-inflation story), and should be dropped or merged. This module
asks whether the five objectives are independent.

They are not, in one place. ``uncertainty`` is, by construction,
``(1 - evidence_quality) + 0.25 * mean(targets_inferred)`` capped at 1 -- it is essentially the complement
of ``evidence_quality`` plus a small penalty. Across the lymphoma universe the two have Spearman about
-0.94: near-collinear. The participation ratio of the objective correlation matrix (a standard effective-
dimensionality measure) is about 3.2 of 5, so the five nominal objectives carry roughly three independent
trade-off dimensions. The evidence axis is counted close to twice.

This is a flagged redundancy, not a silent fix: by invariant 6, ``uncertainty`` is a candidate to drop (or
to fold its inferred-targets penalty into ``evidence_quality``), which would represent the same trade-off
with less padding and a less inflated front. The module REPORTS this with the mechanistic reason; it does
not alter the engine's objective set (that is a contract change, decided separately), sets no clearance
value, and moves no escape route. It also refines, without overturning, report 271: the frontier
selectivity holds against the nominal five-objective null, and the effective dimensionality being lower
means the real trade-off the engine selects over is leaner than five. Inventoried in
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
    "effective_dimensionality",
    "objective_correlation_matrix",
    "the_most_redundant_objective_pair",
    "the_objective_redundancy_claim",
    "what_this_redundancy_finding_does_not_establish",
]

# Threshold above which two objectives are called near-collinear (redundant). Plain data.
_REDUNDANCY_ABS_CORRELATION: float = 0.9


def _objective_columns():
    """Return (objective names, n_pairs x n_objectives matrix) for the lymphoma universe."""
    import numpy as np

    from canine_onc.combination import OBJECTIVE_SENSES

    engine = build_lymphoma_combination_engine()
    candidates, _ = engine.rank()
    names = list(OBJECTIVE_SENSES)
    matrix = np.array([[c.objectives[n] for n in names] for c in candidates], dtype=float)
    return names, matrix


def objective_correlation_matrix() -> dict[str, object]:
    """Pairwise Spearman correlations among the five objectives, with the most-correlated pair."""
    names, matrix = _objective_columns()
    n = len(names)
    rows = []
    max_abs = 0.0
    worst = None
    for i in range(n):
        row = []
        for j in range(n):
            rho = 1.0 if i == j else _spearman(matrix[:, i], matrix[:, j])
            row.append(round(rho, 4))
            if i < j and abs(rho) > max_abs:
                max_abs = abs(rho)
                worst = (names[i], names[j], round(rho, 4))
        rows.append(row)
    return {
        "objectives": names,
        "spearman_matrix": rows,
        "max_abs_offdiagonal": round(max_abs, 4),
        "most_correlated_pair": worst,
    }


def effective_dimensionality() -> dict[str, object]:
    """Participation ratio of the objective correlation matrix: effective # independent objectives."""
    import numpy as np

    names, matrix = _objective_columns()
    n = len(names)
    corr = np.eye(n)
    for i in range(n):
        for j in range(i + 1, n):
            corr[i, j] = corr[j, i] = _spearman(matrix[:, i], matrix[:, j])
    eigenvalues = np.linalg.eigvalsh(corr)
    positive = eigenvalues[eigenvalues > 1e-12]
    participation_ratio = float((positive.sum() ** 2) / (positive**2).sum())
    return {
        "n_objectives": n,
        "participation_ratio": round(participation_ratio, 3),
        "padded_dimensions": round(n - participation_ratio, 3),
        "objective_vector_is_padded": bool(participation_ratio < n - 1),
    }


def the_most_redundant_objective_pair() -> dict[str, object]:
    """Identify the near-collinear objective pair and state the mechanistic reason it is redundant."""
    corr = objective_correlation_matrix()
    pair = corr["most_correlated_pair"]
    is_redundant = abs(pair[2]) >= _REDUNDANCY_ABS_CORRELATION
    return {
        "pair": (pair[0], pair[1]),
        "spearman": pair[2],
        "is_near_collinear": is_redundant,
        "mechanistic_reason": (
            "uncertainty is defined as (1 - evidence_quality) + 0.25*mean(targets_inferred), capped at 1, "
            "so it is essentially the complement of evidence_quality plus a small inferred-targets "
            "penalty; the two near-double-count the evidence axis"
        ),
        "invariant_6_implication": (
            "uncertainty is a candidate to drop or to merge into evidence_quality: carrying both pads the "
            "objective vector and inflates the nominal Pareto dimensionality"
        ),
    }


def the_objective_redundancy_claim() -> Claim:
    """The invariant-6 claim: the objective vector carries a near-redundant evidence dimension."""
    pair = the_most_redundant_objective_pair()
    dim = effective_dimensionality()
    return Claim(
        name="the_combination_objective_vector_double_counts_the_evidence_axis",
        statement=(
            f"The combination engine's five objectives are not independent: {pair['pair'][0]} and "
            f"{pair['pair'][1]} have Spearman {pair['spearman']} (near-collinear by construction -- "
            "uncertainty is the complement of evidence_quality plus a small penalty), and the objective "
            f"correlation matrix has participation ratio {dim['participation_ratio']} of "
            f"{dim['n_objectives']}, so the vector carries about {dim['padded_dimensions']} padded "
            "dimensions. By invariant 6 the redundant objective is a candidate to drop or merge. This is "
            "reported, not silently fixed; it refines report 271 (the frontier selectivity holds against "
            "the nominal five-objective null; the effective trade-off is leaner) and moves no escape route."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "canine_onc.escape.the_objective_vector_double_counts_the_evidence_axis::"
                "objective_correlation_matrix"
            ),
            note=(
                "a passing in-repo control is a measurement of the software: the correlations are computed "
                "from the committed engine's objective columns; nothing is fabricated and the engine is "
                "not altered"
            ),
            scope="population",
            stipulated_inputs=(
                ("that correlation is measured by Spearman (rank) on the lymphoma universe; a different "
                "catalogue could shift the magnitude but not the by-construction evidence/uncertainty "
                "collinearity"),
                ("that 'padded' uses the participation ratio of the Spearman correlation matrix as the "
                "effective-dimensionality measure, a standard but not unique choice"),
            ),
        ),
        tags=("report-275", "invariant-6", "M5", "objective-redundancy", "effective-dimensionality"),
    )


def what_this_redundancy_finding_does_not_establish() -> tuple[str, ...]:
    """Limits of the objective-redundancy finding, stated before anything is read out of it."""
    return (
        ("That the engine is wrong to report both objectives. Reporting all metrics is the M5 closure; the "
        "finding is that two of them near-double-count the evidence axis, a padding, not a gaming."),
        ("That dropping uncertainty would change the verdicts. The redundancy is flagged; whether removing "
        "it changes the frontier is not asserted here and would need its own swap test."),
        ("That effective dimensionality is exactly 3.2. The participation ratio is one standard measure; "
        "the robust claim is that the five objectives carry roughly three independent dimensions, not "
        "five."),
        ("That this reopens or changes M5. M5 stays CLOSED; this is an invariant-6 observation about the "
        "objective set, reported for a separate design decision, not a grade change."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
