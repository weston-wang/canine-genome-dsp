"""Multi-objective (Pareto) ranking for therapeutic combinations.

The mission forbids collapsing efficacy, selectivity, toxicity, evidence
quality, and uncertainty into a single arbitrary score. Instead we rank
candidates by Pareto dominance: candidate *x* dominates *y* if it is no worse on
every objective and strictly better on at least one. The non-dominated set
(front 0) is the trade-off frontier; deeper fronts are successively dominated.

Implements Deb et al. (2002, NSGA-II) fast non-dominated sorting and crowding
distance, so that within a front, candidates in sparser regions of objective
space rank ahead of crowded ones (diversity preservation).

Each objective carries a *sense*: ``"max"`` (e.g. efficacy) or ``"min"`` (e.g.
toxicity, uncertainty). Internally everything is converted to minimisation.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

__all__ = ["ParetoResult", "dominates", "pareto_rank"]


@dataclass(frozen=True)
class ParetoResult:
    """Outcome of a Pareto ranking.

    * ``fronts``   -- list of fronts; each a list of candidate indices.
    * ``rank``     -- per-candidate front index (0 = non-dominated).
    * ``crowding`` -- per-candidate crowding distance within its front.
    * ``order``    -- candidate indices sorted best-first (rank, then
                      descending crowding), the recommended presentation order.
    """

    fronts: list[list[int]]
    rank: np.ndarray
    crowding: np.ndarray
    order: list[int]


def _to_minimisation(objectives: np.ndarray, senses: list[str]) -> np.ndarray:
    obj = np.asarray(objectives, dtype=float)
    if obj.ndim != 2:
        raise ValueError("objectives must be 2-D (n_candidates, n_objectives)")
    if len(senses) != obj.shape[1]:
        raise ValueError("senses length must equal number of objectives")
    out = obj.copy()
    for j, sense in enumerate(senses):
        if sense == "max":
            out[:, j] = -out[:, j]
        elif sense != "min":
            raise ValueError("each sense must be 'max' or 'min'")
    return out


def dominates(a: np.ndarray, b: np.ndarray) -> bool:
    """True if ``a`` Pareto-dominates ``b`` (both already minimisation)."""
    return bool(np.all(a <= b) and np.any(a < b))


def _crowding_distance(front_objs: np.ndarray) -> np.ndarray:
    n, m = front_objs.shape
    dist = np.zeros(n)
    if n <= 2:
        dist[:] = np.inf
        return dist
    for j in range(m):
        order = np.argsort(front_objs[:, j])
        dist[order[0]] = dist[order[-1]] = np.inf
        lo, hi = front_objs[order[0], j], front_objs[order[-1], j]
        span = hi - lo
        if span == 0:
            continue
        for k in range(1, n - 1):
            dist[order[k]] += (front_objs[order[k + 1], j] - front_objs[order[k - 1], j]) / span
    return dist


def pareto_rank(objectives: np.ndarray, senses: list[str]) -> ParetoResult:
    """Fast non-dominated sort + crowding distance.

    ``objectives``: (n_candidates, n_objectives). ``senses``: per-objective
    ``"max"``/``"min"``. NaN objective rows are allowed only if the caller
    pre-filters them; NaNs here propagate into comparisons and are rejected.
    """
    obj = _to_minimisation(objectives, senses)
    if np.any(~np.isfinite(obj)):
        raise ValueError("objectives must be finite; filter NaN/inf candidates first")
    n = obj.shape[0]

    dominated_by = [0] * n  # how many dominate i
    dominates_set: list[list[int]] = [[] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if dominates(obj[i], obj[j]):
                dominates_set[i].append(j)
                dominated_by[j] += 1
            elif dominates(obj[j], obj[i]):
                dominates_set[j].append(i)
                dominated_by[i] += 1

    fronts: list[list[int]] = []
    current = [i for i in range(n) if dominated_by[i] == 0]
    counts = dominated_by.copy()
    while current:
        fronts.append(current)
        nxt: list[int] = []
        for i in current:
            for j in dominates_set[i]:
                counts[j] -= 1
                if counts[j] == 0:
                    nxt.append(j)
        current = nxt

    rank = np.empty(n, dtype=int)
    crowding = np.zeros(n, dtype=float)
    for r, front in enumerate(fronts):
        for i in front:
            rank[i] = r
        cd = _crowding_distance(obj[front])
        for pos, i in enumerate(front):
            crowding[i] = cd[pos]

    order = sorted(range(n), key=lambda i: (rank[i], -crowding[i]))
    return ParetoResult(fronts=fronts, rank=rank, crowding=crowding, order=order)
