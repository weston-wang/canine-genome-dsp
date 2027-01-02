"""Cancer registry: schema, provenance, breadth (common + uncommon)."""


from canine_onc import cancers


def test_validators_reject_bad_records():
    bad_cat = {"version": "0", "cancers": [{
        "cancer_id": "x", "name": "X", "category": "sometimes", "tissue_or_lineage": "t",
        "epidemiology": "e", "subtypes": [{"name": "s"}],
        "recurrent_alterations": [{"gene": "G", "alteration": "a", "pathway": "p",
                                   "evidence_level": "experimental", "source": ""}],
        "driver_pathways": ["p"],
        "standard_of_care": {"name": "n"},
    }]}
    problems = cancers.validate_cancer_catalog(bad_cat)
    assert any("category" in p for p in problems)
    assert any("missing source" in p for p in problems)


def test_inferred_alteration_must_declare_itself():
    cat = {"version": "0", "cancers": [{
        "cancer_id": "y", "name": "Y", "category": "uncommon", "tissue_or_lineage": "t",
        "epidemiology": "e", "subtypes": [{"name": "s"}],
        "recurrent_alterations": [{"gene": "G", "alteration": "a", "pathway": "p",
                                   "evidence_level": "inferred", "source": "PMID:123"}],
        "driver_pathways": ["p"],
        "standard_of_care": {"name": "n"},
    }]}
    problems = cancers.validate_cancer_catalog(cat)
    assert any("must mark 'inferred'" in p for p in problems)


def test_repo_cancer_catalog_valid_and_broad():
    profiles = cancers.cancer_profiles("CANCER_CATALOG.json")
    ids = {p.cancer_id for p in profiles}
    # breadth: both common and uncommon are represented in force
    common = [p for p in profiles if p.category == "common"]
    uncommon = [p for p in profiles if p.category == "uncommon"]
    assert len(common) >= 8
    assert len(uncommon) >= 10
    # the mission's named common cancers are all present
    for cid in [
        "lymphoma_multicentric", "mast_cell_tumor", "hemangiosarcoma",
        "osteosarcoma_appendicular", "mammary_carcinoma", "melanoma_oral",
        "soft_tissue_sarcoma", "urothelial_carcinoma",
    ]:
        assert cid in ids
    # representative uncommon cancers present
    for cid in ["histiocytic_sarcoma", "multiple_myeloma", "ctvt", "insulinoma",
                "pheochromocytoma", "cns_glioma_meningioma"]:
        assert cid in ids


def test_every_alteration_has_provenance_and_valid_evidence():
    for p in cancers.cancer_profiles("CANCER_CATALOG.json"):
        assert p.recurrent_alterations, f"{p.cancer_id} has no alterations"
        for a in p.recurrent_alterations:
            assert a.source
            assert a.evidence_level in {"experimental", "consensus", "inferred"}


def test_experimental_claims_cite_a_pmid():
    # anything labelled experimental must reference a PMID (not a vague tag)
    for p in cancers.cancer_profiles("CANCER_CATALOG.json"):
        for a in p.recurrent_alterations:
            if a.evidence_level == "experimental":
                assert "PMID:" in a.source, f"{p.cancer_id}/{a.gene} experimental but no PMID"


def test_standard_of_care_present_for_all():
    for p in cancers.cancer_profiles("CANCER_CATALOG.json"):
        assert p.standard_of_care.name
        assert p.standard_of_care.modalities  # at least one modality named
