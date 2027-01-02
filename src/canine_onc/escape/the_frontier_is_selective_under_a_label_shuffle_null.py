"""The novel frontier is selective under a randomized-label null -- a control for hatch M6.

The methodological self-audit (``canine_onc.escape.methodological``) names multiple-hypothesis inflation
across the combination space (route M6) as a way the platform could look good spuriously. M6 was OPEN with
NO control: the reasoning was that the ranking is deterministic (emits no p-values), so classical
multiple-testing correction did not yet apply. But the combination engine DOES make a selection -- it
calls the Pareto front-0 set the "novel frontier" -- and selecting the non-dominated set over many pairs
on FIVE objectives is itself a multiplicity problem: high-dimensional Pareto fronts grow with the number of
objectives, so a pair can land "on the frontier" largely by chance. If the frontier is no smaller than
chance would produce, "on the frontier" carries little information. That is the live facet of M6, and it is
testable now.

This module builds the control the mission's validation mandate names directly (section 10: *randomized-
label controls*). It compares the OBSERVED Pareto front-0 size on the real lymphoma combination universe
against a null in which each objective column is independently permuted across pairs -- preserving every
objective's marginal distribution while destroying the cross-objective concordance that the real data
carry. A frontier that is genuinely selective is SMALLER than this null; an inflated one is not.

The permutation is a statistical CONTROL, not fabricated biology: it shuffles real objective values and is
never presented as a measurement of any dog. It is the randomized-label negative control, nothing more.

Finding (seed-fixed, deterministic): the real frontier concentrates to far fewer pairs than the null,
below the null's lower percentiles, at a small one-sided tail probability -- the selection is NOT mere
high-dimensional inflation. This is a MEASURED control that moves M6 OPEN -> PARTIAL: the live
(deterministic-selection) facet is now controlled; the latent facet -- correcting p-values once the
platform emits any hypothesis test -- stays open. Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``. No
PMID is cited, so the citation census is unchanged.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "build_lymphoma_combination_engine",
    "label_shuffle_null",
    "observed_frontier",
    "the_selection_inflation_claim",
    "what_this_null_does_not_establish",
]


def build_lymphoma_combination_engine():
    """The real Phase-1 lymphoma combination engine (reuses the catalogue + curated network)."""
    import pathlib

    from canine_onc import catalog as cat
    from canine_onc import lymphoma
    from canine_onc.combination import CombinationDiscoveryEngine

    for parent in pathlib.Path(__file__).resolve().parents:
        candidate = parent / "THERAPY_CATALOG.json"
        if candidate.exists():
            therapy = cat.load_therapy_catalog(candidate)
            break
    else:
        raise FileNotFoundError("THERAPY_CATALOG.json not found above the escape package")
    return CombinationDiscoveryEngine(
        drugs=cat.therapy_catalog_to_profiles(therapy),
        network=lymphoma.druggable_network(),
        driver_pathways=lymphoma.pathway_membership_with_drug_targets(),
        known_protocols={lymphoma.CHOP.name: lymphoma.CHOP.agents},
    )


def _objective_matrix(engine):
    """Return (minimisation matrix, candidates) for the engine's enumerated pairs."""
    import numpy as np

    from canine_onc.combination import OBJECTIVE_SENSES

    candidates, _ = engine.rank()
    names = list(OBJECTIVE_SENSES)
    matrix = np.array(
        [[c.objectives[n] for n in names] for c in candidates], dtype=float
    )
    for j, name in enumerate(names):
        if OBJECTIVE_SENSES[name] == "max":
            matrix[:, j] = -matrix[:, j]  # to minimisation
    return matrix, candidates


def _front0_size(minimisation: object) -> int:
    """Size of the Pareto front-0 (non-dominated set) of a minimisation matrix.

    A point is dominated iff some other point is <= it in every objective and < it in at least one.
    Verified to match ``canine_onc.pareto.pareto_rank`` front-0 on the observed matrix (see tests).
    """
    import numpy as np

    m = np.asarray(minimisation, dtype=float)
    n = m.shape[0]
    non_dominated = 0
    for i in range(n):
        le_all = np.all(m <= m[i], axis=1)
        lt_any = np.any(m < m[i], axis=1)
        dominated = le_all & lt_any
        dominated[i] = False
        if not dominated.any():
            non_dominated += 1
    return non_dominated


def observed_frontier() -> dict[str, int]:
    """The real Pareto front-0 size on the lymphoma combination universe (no randomness)."""
    engine = build_lymphoma_combination_engine()
    matrix, candidates = _objective_matrix(engine)
    return {
        "n_pairs": len(candidates),
        "n_objectives": matrix.shape[1],
        "observed_front0_size": _front0_size(matrix),
    }


def label_shuffle_null(n_permutations: int = 500, seed: int = 12345) -> dict[str, object]:
    """Compare the observed frontier size to a randomized-label (column-permutation) null.

    Each permutation independently shuffles every objective column across pairs, preserving the
    marginal of each objective while destroying cross-objective concordance. Returns the observed
    size, the null distribution summary, a one-sided lower-tail probability (is the observed frontier
    unusually SMALL, i.e. more selective than chance?), and the selectivity verdict.
    """
    import numpy as np

    engine = build_lymphoma_combination_engine()
    matrix, candidates = _objective_matrix(engine)
    observed = _front0_size(matrix)
    rng = np.random.default_rng(seed)
    null_sizes = np.empty(n_permutations, dtype=int)
    for k in range(n_permutations):
        permuted = np.empty_like(matrix)
        for j in range(matrix.shape[1]):
            permuted[:, j] = rng.permutation(matrix[:, j])
        null_sizes[k] = _front0_size(permuted)
    p_lower = float((np.sum(null_sizes <= observed) + 1) / (n_permutations + 1))
    null_median = float(np.median(null_sizes))
    return {
        "n_pairs": len(candidates),
        "n_objectives": matrix.shape[1],
        "observed_front0_size": observed,
        "n_permutations": n_permutations,
        "seed": seed,
        "null_mean": float(null_sizes.mean()),
        "null_median": null_median,
        "null_p05": float(np.percentile(null_sizes, 5)),
        "null_p95": float(np.percentile(null_sizes, 95)),
        "one_sided_lower_tail_p": p_lower,
        "frontier_is_selective": bool(observed < null_median and p_lower < 0.05),
    }


def the_selection_inflation_claim() -> Claim:
    """The control claim for M6: the novel frontier is selective, not high-dimensional inflation."""
    report = label_shuffle_null()
    return Claim(
        name="the_novel_frontier_is_selective_under_a_randomized_label_null",
        statement=(
            f"On the lymphoma combination universe ({report['n_pairs']} pairs, "
            f"{report['n_objectives']} objectives), the Pareto front-0 ('novel frontier') contains "
            f"{report['observed_front0_size']} pairs, versus a randomized-label null (each objective "
            f"column permuted across pairs, {report['n_permutations']} draws) with median "
            f"{report['null_median']:.0f} and 5th percentile {report['null_p05']:.0f}. The observed "
            f"frontier is smaller than the null at one-sided p={report['one_sided_lower_tail_p']:.3f}: "
            "'on the frontier' is selective, not mere high-dimensional inflation. This controls the live "
            "(deterministic-selection) facet of methodological hatch M6; it emits no p-value for any "
            "biological hypothesis and makes no efficacy claim."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "canine_onc.escape.the_frontier_is_selective_under_a_label_shuffle_null::label_shuffle_null"
            ),
            note=(
                "a passing in-repo randomized-label control is a measurement of the software: the null "
                "permutes real objective values and is never presented as biological data"
            ),
            scope="population",
            stipulated_inputs=(
                ("that the null is independent column permutation (preserves each objective's marginal, "
                "destroys cross-objective concordance); a different null -- e.g. a parametric one -- could "
                "give a different tail probability"),
                ("that this controls selection inflation in the deterministic Pareto ranking, not p-value "
                "multiplicity, which does not arise until the platform emits a hypothesis test"),
            ),
        ),
        tags=("report-271", "methodological", "M6", "multiplicity", "randomized-label-control"),
    )


def what_this_null_does_not_establish() -> tuple[str, ...]:
    """Limits of the selection-inflation control, stated before anything is read out of it."""
    return (
        ("That any frontier pair is effective. Selectivity is about whether the ranking concentrates "
        "more than chance, not whether a combination works; efficacy is graded per claim elsewhere."),
        ("That M6 is fully closed. Only the live facet -- selection inflation in the deterministic "
        "ranking -- is controlled. P-value multiple-testing correction is still required once the "
        "platform emits any hypothesis test, so M6 stays PARTIAL with that site open."),
        ("That the result is null-independent. The tail probability is computed against one specific "
        "randomized-label null; a reviewer may run a different null and should get a consistent sign."),
        ("That a selective frontier is a small frontier in absolute terms. The claim is relative to the "
        "null of the same marginals, not an absolute threshold on front size."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
