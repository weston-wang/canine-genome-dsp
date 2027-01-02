"""Combination discovery engine: objectives, Pareto ranking, novelty flagging."""

import numpy as np
import pytest

from canine_onc.combination import CombinationDiscoveryEngine, DrugProfile
from canine_onc.propagation import InteractionNetwork


def _toy_network():
    # hub h; a1 (drug A entry) and b1 (drug B entry) both connect to h and to
    # a shared downstream effector e.
    nodes = ["h", "a1", "b1", "e"]
    A = np.zeros((4, 4))
    idx = {n: i for i, n in enumerate(nodes)}

    def link(x, y):
        A[idx[x], idx[y]] = A[idx[y], idx[x]] = 1.0

    link("a1", "h"); link("b1", "h"); link("h", "e")
    return InteractionNetwork(nodes, A)


def _drugs():
    return [
        DrugProfile("A", {"a1": 1.0}, "mech A", "approved", "approved_canine",
                    frozenset({"gi"})),
        DrugProfile("B", {"b1": 1.0}, "mech B", "approved", "approved_canine",
                    frozenset({"cardiac"})),
        DrugProfile("C", {"a1": 1.0}, "mech C", "preclinical", "preclinical",
                    frozenset({"gi"}), targets_inferred=True),
    ]


def test_profile_validation():
    with pytest.raises(ValueError):
        DrugProfile("X", {}, "m", "r", "approved_canine", frozenset())
    with pytest.raises(ValueError):
        DrugProfile("X", {"g": -1.0}, "m", "r", "approved_canine", frozenset())
    with pytest.raises(ValueError):
        DrugProfile("X", {"g": 1.0}, "m", "r", "bad_evidence", frozenset())


def test_objectives_follow_expected_direction():
    net = _toy_network()
    pathways = {"p1": ("a1",), "p2": ("b1",)}
    eng = CombinationDiscoveryEngine(_drugs(), net, pathways)

    ab = eng.evaluate_pair("A", "B")
    ac = eng.evaluate_pair("A", "C")

    # A+B: distinct entries converging on hub -> positive complementarity;
    # covers both pathways; disjoint toxicity -> zero overlap; strong evidence.
    assert ab.objectives["mechanistic_complementarity"] > 0
    assert ab.objectives["pathway_coverage"] == 1.0
    assert ab.objectives["overlapping_toxicity"] == 0.0
    assert ab.objectives["evidence_quality"] == 1.0

    # A+C: identical entry point a1 -> zero entry distinctness -> zero
    # complementarity; shared 'gi' toxicity; C is preclinical+inferred -> high
    # uncertainty and low evidence.
    assert ac.objectives["mechanistic_complementarity"] == 0.0
    assert ac.objectives["overlapping_toxicity"] == 1.0
    assert ac.objectives["evidence_quality"] == 0.25
    assert ac.objectives["uncertainty"] > ab.objectives["uncertainty"]


def test_ab_dominates_ac_and_ranks_first():
    net = _toy_network()
    pathways = {"p1": ("a1",), "p2": ("b1",)}
    eng = CombinationDiscoveryEngine(_drugs(), net, pathways)
    candidates, result = eng.rank()
    names = {(c.drug_a, c.drug_b): i for i, c in enumerate(candidates)}
    ab_i = names[("A", "B")]
    # A+B is better on every objective than A+C -> front 0, top of order
    assert result.rank[ab_i] == 0
    assert result.order[0] == ab_i


def test_novelty_flagging_against_protocol():
    net = _toy_network()
    pathways = {"p1": ("a1",)}
    known = {"ProtoAB": ("A", "B")}
    eng = CombinationDiscoveryEngine(_drugs(), net, pathways, known_protocols=known)
    ab = eng.evaluate_pair("A", "B")
    ac = eng.evaluate_pair("A", "C")
    assert ab.reproduces_protocol == "ProtoAB"
    assert ac.reproduces_protocol is None
    # A+B reproduces a protocol so it is excluded from the NOVEL frontier
    novel = eng.novel_frontier()
    assert all(not (c.drug_a == "A" and c.drug_b == "B") for c in novel)
