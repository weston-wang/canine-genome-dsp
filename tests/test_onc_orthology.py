"""Orthology mapping: ambiguity flags and no-silent-substitution guarantee."""

import numpy as np

from canine_onc.orthology import Ortholog, OrthologMap


def _toy_map() -> OrthologMap:
    m = OrthologMap()
    m.add(Ortholog("ENSCAFG_TP53", "TP53", "ortholog_one2one", 1.0, "ensembl"))
    m.add(Ortholog("ENSCAFG_MYC", "MYC", "ortholog_one2one", 0.95, "ensembl"))
    # one canine gene mapping to two human paralogs (ambiguous)
    m.add(Ortholog("ENSCAFG_DUP", "PARA1", "ortholog_one2many", 0.7, "ensembl"))
    m.add(Ortholog("ENSCAFG_DUP", "PARA2", "ortholog_one2many", 0.6, "ensembl"))
    return m


def test_tsv_roundtrip(tmp_path):
    p = tmp_path / "orth.tsv"
    p.write_text(
        "canine_gene\thuman_gene\torthology_type\tconfidence\tsource\n"
        "ENSCAFG_TP53\tTP53\tortholog_one2one\t1.0\tensembl\n"
    )
    m = OrthologMap.from_tsv(p)
    assert m.is_one_to_one("ENSCAFG_TP53")
    assert m.human_for("ENSCAFG_TP53")[0].human_gene == "TP53"


def test_ambiguous_detection():
    m = _toy_map()
    assert m.ambiguous_canine_genes() == ["ENSCAFG_DUP"]
    assert m.is_one_to_one("ENSCAFG_TP53")
    assert not m.is_one_to_one("ENSCAFG_DUP")


def test_projection_never_fabricates_missing():
    m = _toy_map()
    values = {"ENSCAFG_TP53": 2.0, "ENSCAFG_UNKNOWN": 9.0}
    out = m.project_canine_to_human(values)
    assert out["projected"] == {"TP53": 2.0}
    assert out["missing"] == ["ENSCAFG_UNKNOWN"]  # not silently mapped
    # human genes with no canine value are never back-filled
    assert "MYC" not in out["projected"]


def test_ambiguous_drop_vs_mean_policy():
    m = _toy_map()
    values = {"ENSCAFG_DUP": 4.0}
    dropped = m.project_canine_to_human(values, ambiguous="drop")
    assert dropped["projected"] == {}
    assert dropped["ambiguous"] == ["ENSCAFG_DUP"]
    meaned = m.project_canine_to_human(values, ambiguous="mean")
    assert meaned["projected"] == {"PARA1": 4.0, "PARA2": 4.0}


def test_min_confidence_filter():
    m = _toy_map()
    out = m.project_canine_to_human({"ENSCAFG_MYC": 1.0}, min_confidence=0.99)
    assert out["projected"] == {}
    assert out["missing"] == ["ENSCAFG_MYC"]


def test_coverage():
    m = _toy_map()
    cov = m.coverage(["ENSCAFG_TP53", "ENSCAFG_DUP", "ENSCAFG_ABSENT"])
    assert np.isclose(cov["mappable"], 2 / 3)
    assert np.isclose(cov["one_to_one"], 1 / 3)
