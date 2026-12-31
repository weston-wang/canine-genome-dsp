"""Treatment mortality as a term in the same calculation as the tumour."""

import numpy as np
import pytest

from canine_dsp import hsa_net_survival as ns


def test_every_death_risk_has_its_own_denominator_and_its_own_cohort_gap():
    for r in ns.DEATH_RISKS:
        assert r["citation"] and r["cohort_gap"]
        assert (r["n"] > 0) or ("class_anchor" in r), r["agent"]
        assert r["kind"] in ("course", "session")


def test_the_two_agents_with_no_dog_exposure_carry_a_number_not_an_unknown():
    unexposed = [r for r in ns.DEATH_RISKS if r["n"] == 0]
    assert len(unexposed) == 2
    for r in unexposed:
        assert "CLASS ASSUMPTION" in r["citation"].upper()
        rng = np.random.default_rng(1)
        p = ns._rate_draws(r, rng, 10_000)
        assert 0.0 < float(np.median(p)) < 0.10


def test_the_splenectomy_rate_is_the_stratum_not_the_cohort_average():
    """7.7% is the whole cohort; this dog is in the transfused, haemoabdomen stratum."""
    r = [x for x in ns.DEATH_RISKS if x["agent"].startswith("splenectomy")][0]
    p = ns._rate_draws(r, np.random.default_rng(3), 200_000)
    assert p.min() >= 42 * 0.60 / 240 - 1e-9
    assert p.max() <= 42 * 0.95 / 240 + 1e-9
    assert float(np.median(p)) > 42 / 542          # above the cohort average, as the paper implies
    assert "FLOOR for this dog" in r["cohort_gap"]
    assert "0.7%" in r["floor_from_the_wrong_cohort"]


def test_the_programme_mortality_is_far_above_the_figure_it_replaces():
    """The old 0.0933 bound omitted both operations, which are the two biggest killers."""
    m = ns.treatment_mortality()
    assert m["median"] == 0.365
    assert m["median"] > 3 * 0.0933
    biggest = max(m["components"].items(), key=lambda kv: kv[1]["median_per_episode"])
    assert biggest[0].startswith("pericardectomy")


def test_the_recorded_programme_passes_against_both_real_comparators():
    for c in ("nothing", "standard_of_care"):
        r = ns.net_survival_against(c)
        assert r["passes"], (c, r)
    assert ns.net_survival_against("standard_of_care")["net_survival_median"] > 0.5


def test_the_gate_rejects_a_programme_built_to_fail():
    """It must REJECT, not merely report."""
    for name, kw in ns.FAILING_PROGRAMMES.items():
        for c in ("standard_of_care", "the_recorded_programme"):
            assert not ns.net_survival_against(c, **kw)["passes"], (name, c)


def test_against_nothing_the_constraint_cannot_bind_and_that_is_the_finding():
    for kw in ns.FAILING_PROGRAMMES.values():
        assert ns.net_survival_against("nothing", **kw)["passes"]
    assert "cannot bind in this disease" in ns.the_gate_bites()[
        "against_nothing_almost_nothing_fails"]


def test_the_mortality_term_is_actually_consulted():
    """THE REGRESSION TEST. Fails if the mortality term stops changing the answer."""
    kw = ns.FAILING_PROGRAMMES["two operations and almost no tumour control"]
    with_tox = ns.net_survival_against("standard_of_care", **kw)
    assert not with_tox["passes"]
    # the same programme with its mortality removed: multiply by 1 instead of (1 - p)
    rng = np.random.default_rng(19)
    alive_no_tox = np.full(200_000, kw["disease_free_share"])
    base = ns._comparator_alive("standard_of_care", ns.HORIZON_DAYS, rng, 200_000)
    assert with_tox["alive_under_the_programme"] < float(np.median(alive_no_tox))
    # and the ordering the gate depends on must come from the mortality term
    assert with_tox["alive_under_the_programme"] < with_tox["alive_under_the_comparator"]


def test_both_operations_earn_their_own_mortality():
    o = ns.the_two_operations_on_their_own()
    assert o["splenectomy"]["passes"] and o["pericardectomy"]["passes"]
    # and each is reported at the rate for THIS dog, not the published cohort average
    assert o["splenectomy"]["mortality_median"] > 42 / 542
    assert o["pericardectomy"]["mortality_median"] > 3 / 23


def test_the_cap_is_withdrawn_as_a_gate_and_says_what_replaced_it():
    w = ns.WHAT_CHANGED
    assert "superseded as a gate" in w["the_cap_is_withdrawn"]
    assert "does not replace the per-organ toxicity budget" in w["what_the_gate_does_not_do"]


def test_an_unknown_comparator_is_refused_rather_than_guessed():
    with pytest.raises(ValueError):
        ns.net_survival_against("something_else")
