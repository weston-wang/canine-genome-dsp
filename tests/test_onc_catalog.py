"""Catalog loading/validation, checksums, and the real repo catalogs."""



from canine_onc import catalog as cat


def test_sha256_file(tmp_path):
    p = tmp_path / "f.txt"
    p.write_bytes(b"hello")
    # sha256("hello") is a known constant
    assert cat.sha256_file(p) == (
        "sha256:2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
    )


def test_data_catalog_rejects_fake_open_license():
    bad = {
        "version": "0",
        "datasets": [{
            "dataset_id": "x", "species": "dog", "cancer": "lymphoma",
            "modality": "rna", "accession": "A", "url": "u",
            "access": "controlled", "license": "open data", "reference_assembly": "r",
            "sample_count": 1, "tumor_subtype": "t", "retrieval_date": "2026",
            "limitations": "l",
        }],
    }
    problems = cat.validate_data_catalog(bad)
    assert any("license claims open" in p for p in problems)


def test_therapy_catalog_rejects_bad_evidence():
    bad = {"version": "0", "therapies": [{
        "name": "d", "drug_class": "c", "mechanism": "m", "targets": {"G": 1},
        "regulatory_status": "r", "species_evidence": "nonsense",
        "toxicity_classes": [], "sources": [],
    }]}
    problems = cat.validate_therapy_catalog(bad)
    assert any("species_evidence" in p for p in problems)


def test_repo_data_catalog_is_valid():
    catalog = cat.load_data_catalog("DATA_CATALOG.json")
    assert catalog["datasets"]
    # no non-open dataset may claim an open license
    assert cat.validate_data_catalog(catalog) == []


def test_repo_therapy_catalog_is_valid_and_loads_profiles():
    catalog = cat.load_therapy_catalog("THERAPY_CATALOG.json")
    profiles = cat.therapy_catalog_to_profiles(catalog)
    assert len(profiles) >= 10
    names = {p.name for p in profiles}
    assert {"doxorubicin", "vincristine", "cyclophosphamide", "prednisolone"} <= names
    # every therapy with a chembl_id uses the real CHEMBL id format
    for p in profiles:
        if p.chembl_id:
            assert p.chembl_id.startswith("CHEMBL")
