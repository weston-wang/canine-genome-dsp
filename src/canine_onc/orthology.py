"""Canine-human orthology bookkeeping.

The platform's reference species is the dog. Human (or other-species) data is
usable for transfer and mechanistic inference, but a core correctness rule is:
**never silently substitute a human measurement for a missing canine one**.

This module enforces that rule structurally. Projection of values across species
returns explicit ``nan`` for genes with no ortholog and records them in a
``missing`` set; one-to-many and many-to-many relations are flagged and must be
resolved by an explicit, auditable policy rather than an arbitrary pick.

Input format
------------
A tab-separated table with columns (Ensembl Biomart "homology" convention):

    canine_gene  human_gene  orthology_type  confidence  source

``orthology_type`` in {``ortholog_one2one``, ``ortholog_one2many``,
``ortholog_many2many``}. ``confidence`` is a float in [0, 1] (e.g. Ensembl
high=1/low=0, or %identity/100). ``source`` is a free-text provenance tag.

Limitations
-----------
Orthology is not interchangeability: paralog switching, lineage-specific
regulation, and antibody/assay cross-reactivity mean that even one-to-one
orthologs may not be functionally equivalent. This module tracks *mapping*
structure only; functional caveats belong in the therapy/network layers.
"""

from __future__ import annotations

import csv
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

__all__ = ["Ortholog", "OrthologMap"]

_VALID_TYPES = {"ortholog_one2one", "ortholog_one2many", "ortholog_many2many"}


@dataclass(frozen=True)
class Ortholog:
    """A single directed canine->human orthology edge with provenance."""

    canine_gene: str
    human_gene: str
    orthology_type: str
    confidence: float
    source: str

    def __post_init__(self) -> None:
        if self.orthology_type not in _VALID_TYPES:
            raise ValueError(f"orthology_type must be one of {sorted(_VALID_TYPES)}")
        if not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must lie in [0, 1]")


@dataclass
class OrthologMap:
    """Bidirectional canine<->human ortholog index."""

    edges: list[Ortholog] = field(default_factory=list)
    _c2h: dict[str, list[Ortholog]] = field(default_factory=lambda: defaultdict(list), repr=False)
    _h2c: dict[str, list[Ortholog]] = field(default_factory=lambda: defaultdict(list), repr=False)

    def add(self, edge: Ortholog) -> None:
        self.edges.append(edge)
        self._c2h[edge.canine_gene].append(edge)
        self._h2c[edge.human_gene].append(edge)

    @classmethod
    def from_tsv(cls, path: str | Path) -> OrthologMap:
        obj = cls()
        with open(path, newline="") as fh:
            reader = csv.DictReader(fh, delimiter="\t")
            required = {"canine_gene", "human_gene", "orthology_type", "confidence", "source"}
            if not required.issubset(reader.fieldnames or []):
                raise ValueError(f"TSV must have columns {sorted(required)}")
            for row in reader:
                obj.add(
                    Ortholog(
                        canine_gene=row["canine_gene"].strip(),
                        human_gene=row["human_gene"].strip(),
                        orthology_type=row["orthology_type"].strip(),
                        confidence=float(row["confidence"]),
                        source=row["source"].strip(),
                    )
                )
        return obj

    # ------------------------------------------------------------------ lookups
    def human_for(self, canine_gene: str) -> list[Ortholog]:
        return list(self._c2h.get(canine_gene, []))

    def canine_for(self, human_gene: str) -> list[Ortholog]:
        return list(self._h2c.get(human_gene, []))

    def is_one_to_one(self, canine_gene: str) -> bool:
        edges = self._c2h.get(canine_gene, [])
        return len(edges) == 1 and edges[0].orthology_type == "ortholog_one2one"

    def ambiguous_canine_genes(self) -> list[str]:
        """Canine genes whose human mapping is one-to-many/many-to-many or split."""
        out = []
        for g, edges in self._c2h.items():
            if len(edges) > 1 or any(e.orthology_type != "ortholog_one2one" for e in edges):
                out.append(g)
        return sorted(out)

    # -------------------------------------------------------------- projection
    def project_canine_to_human(
        self,
        values: dict[str, float],
        min_confidence: float = 0.0,
        ambiguous: str = "drop",
    ) -> dict[str, object]:
        """Project canine gene values into human gene space, auditably.

        ``ambiguous`` policy for one-to-many / many-to-many canine genes:
          * ``"drop"``  -- exclude them (default; conservative, no fabrication).
          * ``"mean"``  -- assign the mean of mapped values to each human target.
        There is deliberately no "pick the best paralog" default: that is a
        modelling decision the caller must own.

        Returns a dict with:
          * ``projected``  -- {human_gene: value}
          * ``missing``    -- canine genes with no qualifying ortholog
          * ``ambiguous``  -- canine genes dropped/merged under the policy
        Human genes absent from ``values``' orthologs are simply never created;
        nothing is back-filled from human data.
        """
        if ambiguous not in {"drop", "mean"}:
            raise ValueError("ambiguous must be 'drop' or 'mean'")
        projected: dict[str, float] = {}
        contributions: dict[str, list[float]] = defaultdict(list)
        missing: list[str] = []
        ambiguous_used: list[str] = []

        for gene, val in values.items():
            edges = [e for e in self._c2h.get(gene, []) if e.confidence >= min_confidence]
            if not edges:
                missing.append(gene)
                continue
            one2one = len(edges) == 1 and edges[0].orthology_type == "ortholog_one2one"
            if one2one:
                contributions[edges[0].human_gene].append(val)
            else:
                ambiguous_used.append(gene)
                if ambiguous == "drop":
                    continue
                for e in edges:
                    contributions[e.human_gene].append(val)

        for human_gene, vals in contributions.items():
            projected[human_gene] = float(np.mean(vals))

        return {
            "projected": projected,
            "missing": sorted(missing),
            "ambiguous": sorted(set(ambiguous_used)),
        }

    def coverage(self, canine_genes: list[str]) -> dict[str, float]:
        """Fraction of a canine gene set that is mappable / one-to-one."""
        n = len(canine_genes)
        if n == 0:
            return {"mappable": 0.0, "one_to_one": 0.0}
        mappable = sum(1 for g in canine_genes if self._c2h.get(g))
        o2o = sum(1 for g in canine_genes if self.is_one_to_one(g))
        return {"mappable": mappable / n, "one_to_one": o2o / n}
