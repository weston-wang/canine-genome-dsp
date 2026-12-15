"""Pareto non-dominated sorting and ordering."""

import numpy as np

from canine_onc.pareto import dominates, pareto_rank


def test_dominates_basic():
    assert dominates(np.array([1.0, 2.0]), np.array([1.0, 3.0]))
    assert not dominates(np.array([1.0, 3.0]), np.array([2.0, 2.0]))
    assert not dominates(np.array([1.0, 2.0]), np.array([1.0, 2.0]))  # equal: no


def test_two_objective_front():
    # maximize both. A=(9,1), B=(5,5), C=(1,9) are mutually non-dominated;
    # D=(4,4) is dominated by B.
    obj = np.array([[9, 1], [5, 5], [1, 9], [4, 4]], dtype=float)
    res = pareto_rank(obj, senses=["max", "max"])
    assert set(res.fronts[0]) == {0, 1, 2}
    assert res.rank[3] == 1
    # D is last in presentation order
    assert res.order[-1] == 3


def test_mixed_senses():
    # objective 0 maximize (efficacy), objective 1 minimize (toxicity)
    # candidate 0: high efficacy, high tox; candidate 1: high efficacy, low tox
    obj = np.array([[0.9, 0.9], [0.9, 0.1], [0.2, 0.1]], dtype=float)
    res = pareto_rank(obj, senses=["max", "min"])
    # candidate 1 dominates candidate 0 (same efficacy, lower tox)
    assert res.rank[1] == 0
    assert res.rank[0] == 1


def test_crowding_extremes_infinite():
    obj = np.array([[1, 5], [3, 3], [5, 1]], dtype=float)
    res = pareto_rank(obj, senses=["max", "max"])
    # all non-dominated; boundary points get infinite crowding
    assert np.isinf(res.crowding[0]) or np.isinf(res.crowding[2])
