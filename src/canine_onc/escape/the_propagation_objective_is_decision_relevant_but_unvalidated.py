"""The network-propagation objective is decision-relevant but not baseline-validated -- testing invariant 6.

AGENTS.md invariant 6: *beat a baseline or drop it* -- a DSP/ML method is retained only if it beats a
conventional baseline, not because it is novel. The combination engine's ``mechanistic_complementarity``
objective is such a method: it propagates each agent's targets by random-walk-with-restart (RWR) over the
interaction network and scores downstream convergence through distinct entry points. RWR is the expensive,
non-trivial part. This module runs the invariant-6 test the platform had never run on itself: does the RWR
objective earn its place over a conventional, cheap baseline?

The baseline swaps ONLY the propagation step: it replaces the multi-hop RWR downstream overlap with a
**1-hop direct-neighbour overlap** (self + immediate network neighbours, no propagation), keeping the same
entry-distinctness factor. The comparison then asks two things across the lymphoma combination universe:

  1. **Is the RWR objective redundant with the baseline?** -- Spearman rank correlation of the two scores,
     and whether the two agree on which pairs have any complementarity at all.
  2. **Is it decision-relevant?** -- whether swapping the objective changes the engine's Pareto front-0
     ("novel frontier").

Finding: the RWR objective is NOT redundant (moderate rank correlation, and it reaches about twice as many
pairs as the 1-hop baseline because multi-hop paths connect target sets that share no direct neighbour),
and it IS decision-relevant (swapping it changes the novel frontier). But -- and this is the honest edge of
invariant 6 -- "changes decisions" is not "beats the baseline." Whether the RWR-specific changes are
IMPROVEMENTS cannot be adjudicated without canine combination ground-truth, which does not exist (the open
site that keeps methodological route M3 PARTIAL). So the RWR objective's retention over the simpler
baseline is UNVALIDATED: it is kept as an explicitly hypothesis-generating heuristic, not a validated
predictor. This records that status with evidence; it does not fabricate a ground-truth to declare a
winner, and it changes no escape route and no methodological grade. Inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md``. No PMID is cited, so the citation census is unchanged.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_frontier_is_selective_under_a_label_shuffle_null import (
    build_lymphoma_combination_engine,
)

__all__ = [
    "compare_objective_to_baseline",
    "one_hop_baseline_complementarity",
    "the_objective_validation_claim",
    "what_this_comparison_does_not_establish",
]


def _rankdata(values):
    """Average ranks (1-based), averaging ties -- needed because many pairs score exactly 0."""
    import numpy as np

    arr = np.asarray(values, dtype=float)
    order = np.argsort(arr, kind="mergesort")
    sorted_arr = arr[order]
    ranks = np.empty(len(arr), dtype=float)
    i = 0
    n = len(arr)
    while i < n:
        j = i
        while j + 1 < n and sorted_arr[j + 1] == sorted_arr[i]:
            j += 1
        ranks[order[i : j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return ranks


def _spearman(x, y) -> float:
    import numpy as np

    rx = _rankdata(x)
    ry = _rankdata(y)
    rx = rx - rx.mean()
    ry = ry - ry.mean()
    denom = np.sqrt((rx @ rx) * (ry @ ry))
    return float(rx @ ry / denom) if denom > 0 else 0.0


def one_hop_baseline_complementarity(engine) -> list[float]:
    """Conventional baseline complementarity per pair: 1-hop neighbour overlap x entry distinctness.

    Replaces ONLY the RWR downstream-overlap step of ``network.complementarity`` with a direct-neighbour
    (self + immediate neighbours) cosine overlap. Pair order matches ``engine.rank()`` candidate order.
    """
    from itertools import combinations

    import numpy as np

    net = engine.network
    nodes = list(net.nodes)
    index = {g: i for i, g in enumerate(nodes)}
    adjacency = np.asarray(net.adjacency, dtype=float)

    def one_hop_overlap(ta: dict, tb: dict) -> float:
        sa = np.zeros(len(nodes))
        sb = np.zeros(len(nodes))
        for g, w in ta.items():
            if g in index:
                sa[index[g]] = w
        for g, w in tb.items():
            if g in index:
                sb[index[g]] = w
        va = adjacency @ sa + sa  # self + direct neighbours, no multi-hop propagation
        vb = adjacency @ sb + sb
        denom = np.linalg.norm(va) * np.linalg.norm(vb)
        return float(va @ vb / denom) if denom > 0 else 0.0

    drugs = engine.drugs
    out: list[float] = []
    for a, b in combinations(sorted(drugs), 2):
        da, db = drugs[a], drugs[b]
        ta = {g: w for g, w in da.targets.items() if g in net.nodes}
        tb = {g: w for g, w in db.targets.items() if g in net.nodes}
        set_a, set_b = set(da.targets), set(db.targets)
        union = set_a | set_b
        entry_distinctness = 1.0 - (len(set_a & set_b) / len(union) if union else 0.0)
        out.append(one_hop_overlap(ta, tb) * entry_distinctness if (ta and tb) else 0.0)
    return out


def compare_objective_to_baseline() -> dict[str, object]:
    """Compare the RWR complementarity objective to the 1-hop baseline across the lymphoma universe."""
    import numpy as np

    from canine_onc.combination import OBJECTIVE_SENSES

    engine = build_lymphoma_combination_engine()
    candidates, _ = engine.rank()
    names = list(OBJECTIVE_SENSES)
    senses = [OBJECTIVE_SENSES[n] for n in names]
    rwr = np.array([c.objectives["mechanistic_complementarity"] for c in candidates], dtype=float)
    baseline = np.array(one_hop_baseline_complementarity(engine), dtype=float)

    raw = np.array([[c.objectives[n] for n in names] for c in candidates], dtype=float)

    def minimisation(matrix):
        out = matrix.copy()
        for j, sense in enumerate(senses):
            if sense == "max":
                out[:, j] = -out[:, j]
        return out

    col = names.index("mechanistic_complementarity")
    front_rwr = {
        i for i in range(len(candidates)) if _is_nondominated(minimisation(raw), i)
    }
    swapped = raw.copy()
    swapped[:, col] = baseline
    front_base = {
        i for i in range(len(candidates)) if _is_nondominated(minimisation(swapped), i)
    }
    jac = len(front_rwr & front_base) / len(front_rwr | front_base) if (front_rwr | front_base) else 1.0
    spearman = _spearman(rwr, baseline)
    frontier_changes = front_rwr != front_base
    # redundant only if it tracks the baseline almost perfectly AND leaves the frontier identical
    redundant = bool(spearman >= 0.95 and not frontier_changes)
    return {
        "n_pairs": len(candidates),
        "spearman_rwr_vs_baseline": round(spearman, 4),
        "rwr_nonzero_pairs": int(np.sum(rwr > 0)),
        "baseline_nonzero_pairs": int(np.sum(baseline > 0)),
        "front0_size_rwr": len(front_rwr),
        "front0_size_baseline": len(front_base),
        "frontier_jaccard": round(jac, 4),
        "frontier_changes": bool(frontier_changes),
        "decision_relevant": bool(not redundant),
        "redundant_with_baseline": redundant,
        # structural fact: no canine combination ground-truth exists to adjudicate which ranking is better
        "baseline_validated": False,
    }


def _is_nondominated(minimisation, i) -> bool:
    import numpy as np

    m = np.asarray(minimisation, dtype=float)
    le_all = np.all(m <= m[i], axis=1)
    lt_any = np.any(m < m[i], axis=1)
    dominated = le_all & lt_any
    dominated[i] = False
    return not bool(dominated.any())


def the_objective_validation_claim() -> Claim:
    """The invariant-6 claim: the RWR objective is decision-relevant but not baseline-validated."""
    result = compare_objective_to_baseline()
    return Claim(
        name="the_network_propagation_objective_is_decision_relevant_but_not_baseline_validated",
        statement=(
            f"Tested against a conventional 1-hop-neighbour baseline across {result['n_pairs']} pairs, the "
            f"combination engine's RWR complementarity objective is not redundant (Spearman "
            f"{result['spearman_rwr_vs_baseline']}, and it reaches {result['rwr_nonzero_pairs']} nonzero "
            f"pairs versus the baseline's {result['baseline_nonzero_pairs']} via multi-hop paths) and is "
            f"decision-relevant (swapping it changes the Pareto novel frontier: "
            f"{result['front0_size_rwr']} vs {result['front0_size_baseline']} pairs, Jaccard "
            f"{result['frontier_jaccard']}). But 'changes decisions' is not 'beats the baseline': with no "
            "canine combination ground-truth to show its changes are improvements, the RWR objective's "
            "retention over the simpler baseline is UNVALIDATED -- kept as a hypothesis-generating "
            "heuristic, not a validated predictor. This is exactly the open site methodological route M3 "
            "names; the finding gives M3's PARTIAL grade teeth rather than changing it."
        ),
        provenance=Provenance(
            grade=Grade.MEASURED,
            source=(
                "canine_onc.escape.the_propagation_objective_is_decision_relevant_but_unvalidated::"
                "compare_objective_to_baseline"
            ),
            note=(
                "a passing in-repo control is a measurement of the software: the RWR objective and the "
                "1-hop baseline are both computed from the committed network and catalogue; no ground-truth "
                "is fabricated to declare a winner"
            ),
            scope="population",
            stipulated_inputs=(
                ("that the baseline swaps only the propagation step (multi-hop RWR -> 1-hop neighbour "
                "overlap), isolating the contribution of propagation; a different baseline could shift the "
                "correlation"),
                ("that 'baseline_validated' is False as a structural fact -- no canine combination "
                "efficacy data exists to adjudicate which ranking is more correct, not a computed result"),
            ),
        ),
        tags=("report-273", "invariant-6", "baseline", "M3", "network-propagation"),
    )


def what_this_comparison_does_not_establish() -> tuple[str, ...]:
    """Limits of the invariant-6 comparison, stated before anything is read out of it."""
    return (
        ("That the RWR objective beats the baseline. It is shown non-redundant and decision-relevant, not "
        "superior: no canine combination ground-truth exists to show its changes are improvements."),
        ("That the baseline should replace it. Equally, parsimony does not force the simpler objective "
        "without ground-truth; the honest status is that neither is validated, which M3 already records."),
        ("That the result generalises beyond this network and catalogue. It is measured on the lymphoma "
        "combination universe; a different network could change the correlation and the frontier delta."),
        ("That this closes or moves M3. M3 stays PARTIAL (biological ranking baseline pending); this adds "
        "evidence that the missing baseline is decision-relevant, not a formality."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
