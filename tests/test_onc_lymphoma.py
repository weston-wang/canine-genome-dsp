"""Curated lymphoma knowledge integrity and network construction."""

from canine_onc import lymphoma


def test_subtype_fractions_are_plausible():
    total = sum(s.approx_fraction_of_cases for s in lymphoma.SUBTYPES)
    assert 0.7 <= total <= 1.05  # curated subtypes cover most but not all cases
    assert all(s.lineage in {"B-cell", "T-cell"} for s in lymphoma.SUBTYPES)


def test_every_alteration_has_provenance():
    for a in lymphoma.RECURRENT_ALTERATIONS:
        assert a.source  # non-empty
        assert a.evidence_level in {"experimental", "consensus", "inferred"}
        # pathway must be a known pathway key
        assert a.pathway in lymphoma.PATHWAY_GENES


def test_chop_has_four_agents():
    assert len(lymphoma.CHOP.agents) == 4
    assert set(lymphoma.CHOP.agents) == {
        "cyclophosphamide", "doxorubicin", "vincristine", "prednisolone"
    }


def test_curated_network_is_valid_and_connected_within_pathways():
    net = lymphoma.curated_network()
    # TRAF3 and NFKBIA share the NF-kB pathway -> must be linked
    i, j = net._index["TRAF3"], net._index["NFKBIA"]
    assert net.adjacency[i, j] == 1.0


def test_pathway_membership_absorbs_drug_targets():
    ext = lymphoma.pathway_membership_with_drug_targets()
    # PSMB5 (bortezomib target) modulates NFKBIA -> should land in NF-kB pathway
    assert "PSMB5" in ext["NF-kB"]
    # NR3C1 (prednisolone) modulates BAX/BCL2 -> apoptosis pathway
    assert "NR3C1" in ext["DNA damage/apoptosis"]
    # original drivers are preserved
    assert "TRAF3" in ext["NF-kB"]


def test_druggable_network_includes_drug_targets():
    net = lymphoma.druggable_network()
    for g in ("TOP2A", "TUBB", "NR3C1", "KIT", "XPO1", "PSMB5", "DNA"):
        assert g in net.nodes
    # doxorubicin target TOP2A links to the DDR hub TP53
    i, j = net._index["TOP2A"], net._index["TP53"]
    assert net.adjacency[i, j] > 0
