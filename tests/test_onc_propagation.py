"""Network propagation and complementarity scoring."""

import numpy as np
import pytest

from canine_onc.propagation import InteractionNetwork


def _path_graph(n=5):
    # path: 0-1-2-3-4
    A = np.zeros((n, n))
    for i in range(n - 1):
        A[i, i + 1] = A[i + 1, i] = 1.0
    return InteractionNetwork(nodes=[f"g{i}" for i in range(n)], adjacency=A)


def test_rejects_asymmetric_and_negative():
    with pytest.raises(ValueError):
        InteractionNetwork(["a", "b"], np.array([[0.0, 1.0], [0.0, 0.0]]))
    with pytest.raises(ValueError):
        InteractionNetwork(["a", "b"], np.array([[0.0, -1.0], [-1.0, 0.0]]))


def test_rwr_normalised_and_localised():
    net = _path_graph()
    p = net.random_walk_with_restart({"g0": 1.0}, restart=0.5)
    assert sum(p.values()) == pytest.approx(1.0, rel=1e-9)
    # influence should decay with distance from the seed on a path graph
    assert p["g0"] > p["g1"] > p["g2"] > p["g3"] > p["g4"]


def test_higher_restart_stays_more_local():
    net = _path_graph()
    near = net.random_walk_with_restart({"g0": 1.0}, restart=0.8)
    far = net.random_walk_with_restart({"g0": 1.0}, restart=0.2)
    assert near["g0"] > far["g0"]


def test_heat_diffusion_normalised_and_decays():
    net = _path_graph()
    p = net.heat_diffusion({"g0": 1.0}, t=0.5)
    assert sum(p.values()) == pytest.approx(1.0, rel=1e-6)
    assert p["g0"] > p["g4"]


def test_complementarity_distinct_entry_convergent_downstream():
    # star-ish graph: hub h connects to a1,a2 (drug A side) and b1,b2 (drug B).
    nodes = ["h", "a1", "a2", "b1", "b2"]
    A = np.zeros((5, 5))
    idx = {n: i for i, n in enumerate(nodes)}
    for leaf in ["a1", "a2", "b1", "b2"]:
        A[idx["h"], idx[leaf]] = A[idx[leaf], idx["h"]] = 1.0
    net = InteractionNetwork(nodes, A)
    # distinct entry points (a1 vs b1), converging on hub h
    comp = net.complementarity({"a1": 1.0}, {"b1": 1.0})
    assert comp["entry_distinctness"] == 1.0  # no shared direct targets
    assert comp["downstream_overlap"] > 0.0  # both reach hub h
    assert comp["complementarity"] > 0.0
    # identical targets => zero entry distinctness => zero complementarity
    same = net.complementarity({"a1": 1.0}, {"a1": 1.0})
    assert same["entry_distinctness"] == 0.0
    assert same["complementarity"] == 0.0
