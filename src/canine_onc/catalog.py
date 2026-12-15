"""Versioned data/therapy catalog loading, validation, and checksums.

The mission requires a versioned catalog recording, per dataset, the accession,
source URL, license, access tier, reference assembly, species, sample counts,
subtypes, retrieval date, checksum, and known limitations -- and a therapy
catalog recording targets, mechanisms, regulatory status, species evidence, and
toxicity. These live as JSON at the repository root (``DATA_CATALOG.json``,
``THERAPY_CATALOG.json``) so they are diff-able and reviewable; this module
loads, validates, and bridges them to the runtime objects.

A key validation rule enforces the mission's licensing honesty requirement:
controlled-access or aggregate-only datasets must NOT be labelled ``open``.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from canine_onc.combination import DrugProfile

__all__ = [
    "load_data_catalog",
    "load_therapy_catalog",
    "sha256_file",
    "therapy_catalog_to_profiles",
    "validate_data_catalog",
    "validate_therapy_catalog",
]

_DATA_REQUIRED = {
    "dataset_id", "species", "cancer", "modality", "accession", "url",
    "access", "license", "reference_assembly", "sample_count",
    "tumor_subtype", "retrieval_date", "limitations",
}
_THERAPY_REQUIRED = {
    "name", "drug_class", "mechanism", "targets", "regulatory_status",
    "species_evidence", "toxicity_classes", "sources",
}
_ACCESS_TIERS = {"open", "controlled", "aggregate_only", "registry_only", "mixed"}


def sha256_file(path: str | Path) -> str:
    """Streaming SHA-256 of a file, as ``sha256:<hex>``."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return f"sha256:{h.hexdigest()}"


def _load(path: str | Path) -> dict:
    with open(path) as fh:
        obj = json.load(fh)
    if not isinstance(obj, dict) or "version" not in obj:
        raise ValueError(f"{path}: catalog must be an object with a 'version'")
    return obj


def validate_data_catalog(catalog: dict) -> list[str]:
    """Return a list of validation problems (empty == valid)."""
    problems: list[str] = []
    for i, d in enumerate(catalog.get("datasets", [])):
        missing = _DATA_REQUIRED - d.keys()
        if missing:
            problems.append(f"dataset[{i}] {d.get('dataset_id','?')}: missing {sorted(missing)}")
            continue
        if d["access"] not in _ACCESS_TIERS:
            problems.append(f"{d['dataset_id']}: access '{d['access']}' not in {sorted(_ACCESS_TIERS)}")
        # licensing honesty: non-open tiers must not call their license 'open'
        if d["access"] != "open" and "open" in str(d["license"]).lower() and d["access"] not in {"mixed"}:
            problems.append(
                f"{d['dataset_id']}: access='{d['access']}' but license claims open"
            )
    return problems


def validate_therapy_catalog(catalog: dict) -> list[str]:
    problems: list[str] = []
    valid_evidence = {
        "approved_canine", "investigational_canine",
        "approved_human_translatable", "preclinical", "unsupported",
    }
    for i, t in enumerate(catalog.get("therapies", [])):
        missing = _THERAPY_REQUIRED - t.keys()
        if missing:
            problems.append(f"therapy[{i}] {t.get('name','?')}: missing {sorted(missing)}")
            continue
        if t["species_evidence"] not in valid_evidence:
            problems.append(f"{t['name']}: species_evidence '{t['species_evidence']}' invalid")
        if not isinstance(t["targets"], dict) or not t["targets"]:
            problems.append(f"{t['name']}: targets must be a non-empty object")
    return problems


def load_data_catalog(path: str | Path = "DATA_CATALOG.json") -> dict:
    catalog = _load(path)
    problems = validate_data_catalog(catalog)
    if problems:
        raise ValueError("DATA_CATALOG invalid:\n  " + "\n  ".join(problems))
    return catalog


def load_therapy_catalog(path: str | Path = "THERAPY_CATALOG.json") -> dict:
    catalog = _load(path)
    problems = validate_therapy_catalog(catalog)
    if problems:
        raise ValueError("THERAPY_CATALOG invalid:\n  " + "\n  ".join(problems))
    return catalog


def therapy_catalog_to_profiles(catalog: dict) -> list[DrugProfile]:
    """Build runtime :class:`DrugProfile` objects from a validated therapy catalog."""
    profiles: list[DrugProfile] = []
    for t in catalog["therapies"]:
        profiles.append(
            DrugProfile(
                name=t["name"],
                targets={g: float(w) for g, w in t["targets"].items()},
                mechanism=t["mechanism"],
                regulatory_status=t["regulatory_status"],
                species_evidence=t["species_evidence"],
                toxicity_classes=frozenset(t["toxicity_classes"]),
                chembl_id=t.get("chembl_id"),
                targets_inferred=bool(t.get("targets_inferred", False)),
            )
        )
    return profiles
