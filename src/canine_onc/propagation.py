"""Network propagation of molecular perturbations.

A drug perturbs a small set of direct targets; its *functional* footprint is the
set of genes/pathways reachable from those targets through the interaction
network. Two agents are mechanistically complementary when their propagated
footprints overlap on shared downstream effectors while hitting distinct
entry points -- a graph-signal view of "complementary pathway inhibition".

Two standard, well-posed propagators are provided on an undirected, weighted,
nonnegative graph:

* **Random walk with restart (RWR).** Steady state of a walker that teleports
  back to the seed with probability ``restart``:
  ``p = restart * (I - (1-restart) W)^{-1} s`` with ``W`` the column-stochastic
  (degree-normalised) transition matrix and ``s`` the normalised seed. This is
  the personalised-PageRank / "network propagation" kernel used across systems
  biology (Vanunu 2010; Cowen 2017).

* **Laplacian heat diffusion.** ``p = exp(-t L_sym) s`` with ``L_sym`` the
  symmetric normalised Laplacian. This is graph spectral low-pass filtering:
  small ``t`` stays local, large ``t`` approaches the stationary distribution.

Assumptions / limitations: edges are treated as symmetric and sign-less, so
these kernels model *reachability/influence magnitude*, not activation vs
inhibition. Signed/directed propagation belongs in a signalling-network layer
and is intentionally out of scope here.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.linalg import expm

__all__ = ["InteractionNetwork"]


@dataclass
class InteractionNetwork:
    """Undirected weighted interaction graph over named nodes (genes/proteins)."""

    nodes: list[str]
    adjacency: np.ndarray

    def __post_init__(self) -> None:
        self.adjacency = np.asarray(self.adjacency, dtype=float)
        n = len(self.nodes)
        if self.adjacency.shape != (n, n):
            raise ValueError("adjacency must be (n_nodes, n_nodes)")
        if len(set(self.nodes)) != n:
            raise ValueError("node names must be unique")
        if np.any(self.adjacency < 0):
            raise ValueError("edge weights must be nonnegative")
        if not np.allclose(self.adjacency, self.adjacency.T):
            raise ValueError("adjacency must be symmetric (undirected graph)")
        self._index = {name: i for i, name in enumerate(self.nodes)}

    # ------------------------------------------------------------------ seeds
    def seed_vector(self, weights: dict[str, float]) -> np.ndarray:
        """Build an L1-normalised seed vector from {node: weight>=0}."""
        s = np.zeros(len(self.nodes), dtype=float)
        for name, w in weights.items():
            if name not in self._index:
                raise KeyError(f"unknown node: {name}")
            if w < 0:
                raise ValueError("seed weights must be nonnegative")
            s[self._index[name]] = w
        total = s.sum()
        if total <= 0:
            raise ValueError("seed must have positive total weight")
        return s / total

    # ----------------------------------------------------------- propagators
    def _transition(self) -> np.ndarray:
        deg = self.adjacency.sum(axis=1)
        deg_safe = np.where(deg == 0, 1.0, deg)
        # column-stochastic W: W[i,j] = A[i,j]/deg[j]
        return self.adjacency / deg_safe[None, :]

    def random_walk_with_restart(
        self, weights: dict[str, float], restart: float = 0.3
    ) -> dict[str, float]:
        """Personalised-PageRank steady state from the seed.

        ``restart`` in (0, 1): higher stays nearer the seed. Returns {node:
        influence}, summing to 1.
        """
        if not 0 < restart < 1:
            raise ValueError("restart must lie in (0, 1)")
        s = self.seed_vector(weights)
        W = self._transition()
        n = len(self.nodes)
        p = restart * np.linalg.solve(np.eye(n) - (1 - restart) * W, s)
        p = np.clip(p, 0.0, None)
        p = p / p.sum() if p.sum() > 0 else p
        return dict(zip(self.nodes, p.tolist()))

    def heat_diffusion(self, weights: dict[str, float], t: float = 0.5) -> dict[str, float]:
        """Heat-kernel diffusion ``exp(-t L_sym) s`` (graph low-pass filter).

        ``t`` is diffusion time (> 0). Returns {node: influence}, L1-normalised.
        """
        if t <= 0:
            raise ValueError("diffusion time t must be positive")
        s = self.seed_vector(weights)
        deg = self.adjacency.sum(axis=1)
        d_inv_sqrt = np.where(deg > 0, 1.0 / np.sqrt(deg), 0.0)
        lap = np.diag((deg > 0).astype(float)) - (
            d_inv_sqrt[:, None] * self.adjacency * d_inv_sqrt[None, :]
        )
        p = expm(-t * lap) @ s
        p = np.clip(p, 0.0, None)
        p = p / p.sum() if p.sum() > 0 else p
        return dict(zip(self.nodes, p.tolist()))

    # ------------------------------------------------------- complementarity
    def complementarity(
        self,
        targets_a: dict[str, float],
        targets_b: dict[str, float],
        restart: float = 0.3,
    ) -> dict[str, float]:
        """Mechanistic-complementarity score for two target sets.

        Propagates each agent's targets by RWR, then reports:
          * ``downstream_overlap`` -- cosine similarity of the two influence
            vectors (shared downstream effectors; high = convergent).
          * ``entry_distinctness`` -- Jaccard distance of the *direct* targets
            (distinct entry points; high = non-redundant binding).
          * ``complementarity`` -- ``downstream_overlap * entry_distinctness``:
            high only when agents converge downstream via distinct entry points,
            the graph signature of complementary pathway inhibition.
        All scores are in [0, 1]. This is a hypothesis-generating heuristic, not
        a validated synergy predictor.
        """
        pa = np.array(list(self.random_walk_with_restart(targets_a, restart).values()))
        pb = np.array(list(self.random_walk_with_restart(targets_b, restart).values()))
        denom = np.linalg.norm(pa) * np.linalg.norm(pb)
        downstream_overlap = float(pa @ pb / denom) if denom > 0 else 0.0

        set_a, set_b = set(targets_a), set(targets_b)
        union = set_a | set_b
        jaccard = len(set_a & set_b) / len(union) if union else 0.0
        entry_distinctness = 1.0 - jaccard
        return {
            "downstream_overlap": downstream_overlap,
            "entry_distinctness": entry_distinctness,
            "complementarity": downstream_overlap * entry_distinctness,
        }
