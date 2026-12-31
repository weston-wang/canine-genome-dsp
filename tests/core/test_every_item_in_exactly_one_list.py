"""A charge must not reach zero with nobody deciding it. Relayed from the spleen line."""

from canine_dsp.core import every_item_in_exactly_one_list as one
from canine_dsp.core import survivable as sv


def test_no_item_credited_with_a_kill_sits_in_neither_list():
    r = one.audit()
    assert r["IN_NEITHER_LIST"] == [], (
        "an item with a kill and no entry on either list has a charge of zero that nobody chose:\n  "
        + "\n  ".join(r["IN_NEITHER_LIST"]))


def test_radiation_is_excluded_with_its_reason_and_is_not_in_a_phase():
    """The item this check found. Latent, not load-bearing, and the difference is stated."""
    r = one.audit()
    assert "radiation" in r["excluded_with_a_reason"]
    assert not r["radiation_is_in_a_phase"], (
        "radiation is credited with the largest kill in the catalogue and charged nothing by the "
        "live gate; if it ever enters a phase it needs a load first")
    reason = one.EXCLUDED_FROM_THE_LIVE_TOXICITY_GATE["radiation"]
    assert "No rate is invented" in reason, "an ordinal budget fraction is not an event rate"
    assert "WHAT TRANSFERS IS THE METHOD" in reason, (
        "the exclusion must say what would retire it, not merely that it is excluded")
    assert "AT THE DOSE" in reason, (
        "the 1.15 seizure figure has to be rechecked at the dose actually proposed")


def test_the_check_bites_on_an_item_added_without_being_priced():
    """The spleen line caught itself adding a drug during a repair and never pricing it."""
    planted = "_".join(("ZPLANTED", "AGENT"))
    from canine_dsp.core import catalogue as cat

    agents = cat.agents_in(cat.PARENCHYMA)
    extra = agents[0].__class__(planted, agents[0].axis, agents[0].layer, 0.2, 1.0, 1.0, False)
    original = cat.agents_in
    cat.agents_in = lambda compartment: agents + (extra,)
    one.cat = cat
    try:
        r = one.audit()
        assert planted in r["IN_NEITHER_LIST"]
    finally:
        cat.agents_in = original


def test_a_phase_agent_is_always_charged():
    """The live gate's own list must cover every agent any phase actually uses."""
    used = {a for phase in sv.PHASES.values() for a in phase}
    assert used <= set(sv.LOADS), f"unpriced agents in a phase: {sorted(used - set(sv.LOADS))}"
