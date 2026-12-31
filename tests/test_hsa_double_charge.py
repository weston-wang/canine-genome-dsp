"""Three faults relayed from the mast cell line, run on this line."""
import numpy as np
import pytest

from canine_dsp import hsa_deterministic_closure as D
from canine_dsp import hsa_double_charge as DC
from canine_dsp import hsa_net_survival as N


# ---- 1. the operation credited twice -------------------------------------------------------

def test_surgery_closes_only_its_own_site():
    r = DC.surgery_is_only_an_initial_condition()
    assert r["sites_surgery_is_credited_at"] == [D.Site.SPLEEN.value]
    assert r["double_credited"] is False


def test_no_route_credits_surgery_away_from_the_spleen():
    """The fault would appear as the operation closing a distant cell as well as starting the run."""
    for route in D.ROUTES:
        if "surgery" not in route.closed_by:
            continue
        for site in D.Site:
            if site is D.Site.SPLEEN:
                continue
            assert not D.reaches("surgery", site), f"surgery credited at {site.value}"


def test_nothing_scales_the_starting_burden_by_a_resection_factor():
    assert DC.surgery_is_only_an_initial_condition()["any_resection_factor_on_the_burden"] is False


# ---- 2. the episode count ------------------------------------------------------------------

def test_every_credited_closer_has_a_row_in_the_harm_ledger():
    """The fault that was found: a mechanism credited in the closure layer and unknown to the
    survival layer, so its charge was zero without anyone setting it to zero."""
    agents = " | ".join(r["agent"] for r in N.DEATH_RISKS).lower()
    credited = {m for route in D.ROUTES for m in route.closed_by}
    # the mechanisms that are PROCEDURES, i.e. the ones that can carry a per-episode hazard
    procedures = {"surgery": "splenectomy", "palliative_bone_radiotherapy": "radiotherapy"}
    for mech, needle in procedures.items():
        assert mech in credited
        assert needle in agents, f"{mech} is credited in the closure layer with no harm row"


def test_the_radiation_charge_is_computed_conditional_and_not_zero():
    c = DC.radiation_anaesthetic_charge(n=50_000)
    assert c["per_episode_risk_used"] == N.SICK_DOG_ANAESTHETIC_RISK
    assert c["fractions_swept"] == (1, 3)
    assert 0.0 < c["unconditional_median"] < 0.001
    assert c["conditional_on_needing_it"]["at_three_fractions"] > \
        c["conditional_on_needing_it"]["at_one_fraction"]
    assert c["changes_any_verdict"] is False


def test_the_new_row_does_not_enter_the_default_programme():
    live = list(N.treatment_mortality(n=5_000)["components"])
    assert not any("radiotherapy" in a for a in live)
    assert len(live) == 6


# ---- 3. a whole-course rate compounded again -----------------------------------------------

def test_a_course_rate_cannot_be_repeated():
    with pytest.raises(ValueError, match="WHOLE-COURSE"):
        N.treatment_mortality(episodes={"macrophage activator": 31}, n=1_000)


def test_a_session_rate_may_still_be_repeated():
    r = N.treatment_mortality(
        episodes={"chemoembolization (salvage only, NOT in the programme)": 20},
        programme=("chemoembolization (salvage only, NOT in the programme)",), n=5_000)
    assert r["components"]["chemoembolization (salvage only, NOT in the programme)"]["episodes"] == 20


def test_every_row_declares_a_kind_the_guard_understands():
    for r in N.DEATH_RISKS:
        assert r["kind"] in ("course", "session"), r["agent"]


def test_what_the_unguarded_override_would_have_produced():
    r = DC.compounding_would_have_done_this(31)
    assert r["kind"] == "course"
    assert r["would_become"] > 10 * r["whole_course_rate"]
