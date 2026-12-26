"""Therapeutic combination discovery engine (pairwise).

Given a library of drug profiles (targets, mechanism, regulatory/species
evidence, toxicity classes) and a molecular interaction network, this engine
enumerates pairwise combinations and scores each on *multiple, non-collapsed*
objectives, then ranks them by Pareto dominance (:mod:`canine_onc.pareto`).

Objectives per candidate
------------------------
* ``mechanistic_complementarity`` (maximise) -- graph-propagation signature of
  distinct entry points converging on shared downstream effectors
  (:meth:`InteractionNetwork.complementarity`). A hypothesis-generating proxy,
  **not** a validated synergy prediction.
* ``pathway_coverage`` (maximise) -- fraction of curated driver pathways hit by
  the union of the two agents' targets.
* ``evidence_quality`` (maximise) -- min of the two agents' canine-evidence
  ordinals (a chain is as strong as its weakest link).
* ``overlapping_toxicity`` (minimise) -- Jaccard overlap of toxicity classes;
  shared dose-limiting toxicities shrink the therapeutic window.
* ``uncertainty`` (minimise) -- derived from evidence gaps; higher when either
  agent lacks canine data or targets are inferred.

The engine never multiplies these into a single score. It also flags whether a
candidate merely reproduces an established protocol (e.g. a CHOP pair), so novel
hypotheses are distinguishable from known clinical knowledge.

Honesty contract: no objective here is calibrated against measured canine
combination response (none is public at useful scale). All rankings are
*unvalidated computational hypotheses*; see VALIDATION.md.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations

import numpy as np

from canine_onc.pareto import ParetoResult, pareto_rank
from canine_onc.propagation import InteractionNetwork

__all__ = ["CombinationCandidate", "CombinationDiscoveryEngine", "DrugProfile"]

# canine-evidence ordinal: higher = stronger direct canine support
_EVIDENCE_ORDINAL = {
    "approved_canine": 1.0,
    "investigational_canine": 0.75,
    "approved_human_translatable": 0.5,
    "preclinical": 0.25,
    "unsupported": 0.0,
}

OBJECTIVE_SENSES = {
    "mechanistic_complementarity": "max",
    "pathway_coverage": "max",
    "evidence_quality": "max",
    "overlapping_toxicity": "min",
    "uncertainty": "min",
}


@dataclass(frozen=True)
class DrugProfile:
    """A single agent's curated profile."""

    name: str
    targets: dict[str, float]  # gene/protein -> target weight (>0)
    mechanism: str
    regulatory_status: str  # free text
    species_evidence: str  # key of _EVIDENCE_ORDINAL
    toxicity_classes: frozenset[str]  # e.g. {'myelosuppression','cardiac'}
    chembl_id: str | None = None
    targets_inferred: bool = False  # True if targets are computationally inferred

    def __post_init__(self) -> None:
        if not self.targets:
            raise ValueError(f"{self.name}: at least one target required")
        if any(w <= 0 for w in self.targets.values()):
            raise ValueError(f"{self.name}: target weights must be positive")
        if self.species_evidence not in _EVIDENCE_ORDINAL:
            raise ValueError(
                f"{self.name}: species_evidence must be one of {sorted(_EVIDENCE_ORDINAL)}"
            )

    @property
    def evidence_ordinal(self) -> float:
        return _EVIDENCE_ORDINAL[self.species_evidence]


@dataclass(frozen=True)
class CombinationCandidate:
    drug_a: str
    drug_b: str
    objectives: dict[str, float]
    reproduces_protocol: str | None  # name of a known protocol it reproduces, else None
    notes: str = ""


class CombinationDiscoveryEngine:
    """Enumerate and Pareto-rank pairwise drug combinations."""

    def __init__(
        self,
        drugs: list[DrugProfile],
        network: InteractionNetwork,
        driver_pathways: dict[str, tuple[str, ...]],
        known_protocols: dict[str, tuple[str, ...]] | None = None,
        restart: float = 0.3,
    ) -> None:
        if len({d.name for d in drugs}) != len(drugs):
            raise ValueError("drug names must be unique")
        self.drugs = {d.name: d for d in drugs}
        self.network = network
        self.driver_pathways = driver_pathways
        self.known_protocols = known_protocols or {}
        self.restart = restart

    # ----------------------------------------------------------- per-objective
    def _pathway_coverage(self, a: DrugProfile, b: DrugProfile) -> float:
        hit_genes = set(a.targets) | set(b.targets)
        covered = sum(
            1 for members in self.driver_pathways.values() if hit_genes.intersection(members)
        )
        return covered / len(self.driver_pathways) if self.driver_pathways else 0.0

    def _complementarity(self, a: DrugProfile, b: DrugProfile) -> float:
        # restrict seeds to targets present in the network; if an agent has no
        # in-network target, complementarity is undefined -> 0 (honest, not NaN).
        ta = {g: w for g, w in a.targets.items() if g in self.network.nodes}
        tb = {g: w for g, w in b.targets.items() if g in self.network.nodes}
        if not ta or not tb:
            return 0.0
        return self.network.complementarity(ta, tb, restart=self.restart)["complementarity"]

    @staticmethod
    def _overlapping_toxicity(a: DrugProfile, b: DrugProfile) -> float:
        union = a.toxicity_classes | b.toxicity_classes
        if not union:
            return 0.0
        return len(a.toxicity_classes & b.toxicity_classes) / len(union)

    @staticmethod
    def _uncertainty(a: DrugProfile, b: DrugProfile) -> float:
        # evidence gap (1 - min evidence) plus a penalty if any targets inferred
        gap = 1.0 - min(a.evidence_ordinal, b.evidence_ordinal)
        inferred_penalty = 0.25 * (int(a.targets_inferred) + int(b.targets_inferred)) / 2
        return float(min(1.0, gap + inferred_penalty))

    def _reproduces(self, a: str, b: str) -> str | None:
        for name, agents in self.known_protocols.items():
            if a in agents and b in agents:
                return name
        return None

    # --------------------------------------------------------------- public API
    def evaluate_pair(self, name_a: str, name_b: str) -> CombinationCandidate:
        a, b = self.drugs[name_a], self.drugs[name_b]
        objectives = {
            "mechanistic_complementarity": self._complementarity(a, b),
            "pathway_coverage": self._pathway_coverage(a, b),
            "evidence_quality": min(a.evidence_ordinal, b.evidence_ordinal),
            "overlapping_toxicity": self._overlapping_toxicity(a, b),
            "uncertainty": self._uncertainty(a, b),
        }
        return CombinationCandidate(
            drug_a=name_a,
            drug_b=name_b,
            objectives=objectives,
            reproduces_protocol=self._reproduces(name_a, name_b),
        )

    def enumerate_pairs(self) -> list[CombinationCandidate]:
        return [
            self.evaluate_pair(a, b) for a, b in combinations(sorted(self.drugs), 2)
        ]

    def rank(self) -> tuple[list[CombinationCandidate], ParetoResult]:
        """Return candidates and their Pareto ranking (best-first order)."""
        candidates = self.enumerate_pairs()
        if not candidates:
            raise ValueError("need >=2 drugs to form a pair")
        objective_names = list(OBJECTIVE_SENSES)
        matrix = np.array(
            [[c.objectives[name] for name in objective_names] for c in candidates],
            dtype=float,
        )
        senses = [OBJECTIVE_SENSES[name] for name in objective_names]
        result = pareto_rank(matrix, senses)
        return candidates, result

    def novel_frontier(self) -> list[CombinationCandidate]:
        """Pareto-front candidates that do NOT reproduce a known protocol.

        These are the engine's actual *novel* hypotheses: on the trade-off
        frontier yet not already part of an established regimen.
        """
        candidates, result = self.rank()
        front0 = set(result.fronts[0])
        return [
            candidates[i]
            for i in result.order
            if i in front0 and candidates[i].reproduces_protocol is None
        ]
