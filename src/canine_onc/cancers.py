"""Registry of curated canine cancer profiles (common and uncommon).

Loads and validates ``CANCER_CATALOG.json`` -- a reviewable, versioned record of
canine cancers spanning the common (lymphoma, mast cell tumour, hemangiosarcoma,
osteosarcoma, mammary carcinoma, melanoma, soft-tissue sarcoma, urothelial
carcinoma) and the uncommon (histiocytic sarcoma, multiple myeloma, leukemia,
anal-sac adenocarcinoma, insulinoma, thyroid carcinoma, transmissible venereal
tumour, nasal/pulmonary/hepatocellular/GI carcinomas, pheochromocytoma, CNS
tumours, oral SCC).

Each profile carries subtypes, recurrent alterations with per-fact provenance
and an evidence level, driver pathways, a standard-of-care record, candidate
targeted therapies (names that should resolve in THERAPY_CATALOG.json), and
references. The registry is the breadth layer of the platform; the deep,
network-backed model exists for lymphoma (:mod:`canine_onc.lymphoma`) and is the
template other cancers are promoted to as data is ingested.

Honesty rules enforced here:
* every recurrent alteration must have a non-empty ``source`` and a valid
  ``evidence_level``;
* ``inferred`` alterations (e.g. a human-ortholog guess) must say so and must
  not be presented as canine-experimental;
* categories are limited to {common, uncommon}.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

__all__ = [
    "Alteration",
    "CancerProfile",
    "StandardOfCare",
    "cancer_profiles",
    "load_cancer_catalog",
    "validate_cancer_catalog",
]

_EVIDENCE_LEVELS = {"experimental", "consensus", "inferred"}
_CATEGORIES = {"common", "uncommon"}


@dataclass(frozen=True)
class Alteration:
    gene: str
    alteration: str
    pathway: str
    evidence_level: str
    source: str

    def __post_init__(self) -> None:
        if self.evidence_level not in _EVIDENCE_LEVELS:
            raise ValueError(f"evidence_level must be in {sorted(_EVIDENCE_LEVELS)}")
        if not self.source:
            raise ValueError(f"{self.gene}: every alteration needs a provenance source")


@dataclass(frozen=True)
class StandardOfCare:
    name: str
    agents: tuple[str, ...]
    modalities: tuple[str, ...]
    note: str


@dataclass(frozen=True)
class CancerProfile:
    cancer_id: str
    name: str
    category: str
    tissue_or_lineage: str
    epidemiology: str
    predisposed_breeds: tuple[str, ...]
    subtypes: tuple[dict[str, str], ...]
    recurrent_alterations: tuple[Alteration, ...]
    driver_pathways: tuple[str, ...]
    standard_of_care: StandardOfCare
    candidate_targeted_therapies: tuple[str, ...]
    references: tuple[str, ...]
    notes: str = ""

    def __post_init__(self) -> None:
        if self.category not in _CATEGORIES:
            raise ValueError(f"{self.cancer_id}: category must be in {sorted(_CATEGORIES)}")
        if not self.subtypes:
            raise ValueError(f"{self.cancer_id}: at least one subtype required")

    @classmethod
    def from_dict(cls, d: dict) -> CancerProfile:
        soc = d["standard_of_care"]
        return cls(
            cancer_id=d["cancer_id"],
            name=d["name"],
            category=d["category"],
            tissue_or_lineage=d["tissue_or_lineage"],
            epidemiology=d["epidemiology"],
            predisposed_breeds=tuple(d.get("predisposed_breeds", [])),
            subtypes=tuple(d["subtypes"]),
            recurrent_alterations=tuple(Alteration(**a) for a in d["recurrent_alterations"]),
            driver_pathways=tuple(d["driver_pathways"]),
            standard_of_care=StandardOfCare(
                name=soc["name"],
                agents=tuple(soc.get("agents", [])),
                modalities=tuple(soc.get("modalities", [])),
                note=soc.get("note", ""),
            ),
            candidate_targeted_therapies=tuple(d.get("candidate_targeted_therapies", [])),
            references=tuple(d.get("references", [])),
            notes=d.get("notes", ""),
        )


_REQUIRED = {
    "cancer_id", "name", "category", "tissue_or_lineage", "epidemiology",
    "subtypes", "recurrent_alterations", "driver_pathways", "standard_of_care",
}


def validate_cancer_catalog(catalog: dict) -> list[str]:
    """Return validation problems (empty == valid)."""
    problems: list[str] = []
    seen: set[str] = set()
    for i, c in enumerate(catalog.get("cancers", [])):
        cid = c.get("cancer_id", f"#{i}")
        missing = _REQUIRED - c.keys()
        if missing:
            problems.append(f"{cid}: missing {sorted(missing)}")
            continue
        if cid in seen:
            problems.append(f"{cid}: duplicate cancer_id")
        seen.add(cid)
        if c["category"] not in _CATEGORIES:
            problems.append(f"{cid}: category '{c['category']}' invalid")
        for a in c["recurrent_alterations"]:
            if a.get("evidence_level") not in _EVIDENCE_LEVELS:
                problems.append(f"{cid}: alteration {a.get('gene')} bad evidence_level")
            if not a.get("source"):
                problems.append(f"{cid}: alteration {a.get('gene')} missing source")
            # an 'inferred' alteration must declare it (not dressed as canine fact)
            if a.get("evidence_level") == "inferred" and "inferred" not in str(a.get("source", "")):
                problems.append(f"{cid}: inferred alteration {a.get('gene')} source must mark 'inferred'")
    return problems


def load_cancer_catalog(path: str | Path = "CANCER_CATALOG.json") -> dict:
    with open(path) as fh:
        catalog = json.load(fh)
    if "version" not in catalog:
        raise ValueError("CANCER_CATALOG must declare a version")
    problems = validate_cancer_catalog(catalog)
    if problems:
        raise ValueError("CANCER_CATALOG invalid:\n  " + "\n  ".join(problems))
    return catalog


def cancer_profiles(path: str | Path = "CANCER_CATALOG.json") -> list[CancerProfile]:
    catalog = load_cancer_catalog(path)
    return [CancerProfile.from_dict(c) for c in catalog["cancers"]]
