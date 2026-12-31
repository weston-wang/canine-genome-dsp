"""No verdict is a share of dogs, and the patient is a non-large, neutered dog."""

from canine_dsp.core import no_share_of_dogs as ns

KINDS = {"STRATUM, NAMED", "STRATUM, UNNAMED", "INPUT UNCERTAINTY", "CHANCE PER EVENT",
         "WITHDRAWN AS A VERDICT"}


def test_every_share_is_classified_and_a_named_stratum_names_its_property():
    for share, row in ns.SHARES.items():
        assert row["kind"] in KINDS, share
        if row["kind"] == "STRATUM, NAMED":
            assert row["property_that_decides"], f"{share} is called a stratum with no property"
        else:
            assert row["property_that_decides"] is None


def test_the_responder_state_carries_no_verdict():
    """Nothing names a responder and nothing shows one after debulking, so there is one patient."""
    v = ns.the_verdict_for_every_dog()
    assert v["rows_per_patient"] == 12
    assert v["rows_closed_for_every_dog"] == 0
    responder = next(r for s, r in ns.SHARES.items() if s.startswith("46%"))
    assert responder["kind"] == "STRATUM, UNNAMED"


def test_a_small_dog_is_over_the_marrow_budget_at_a_surface_area_dose():
    w = ns.what_the_small_dog_does_to_the_marrow_charge()
    assert w["marrow_rate"]["low"] > w["marrow_rate"]["as_dosed_in_large_dogs"]
    assert w["marrow_rate"]["low"] > 1 / 3, "over budget even at the top of the non-large range"
    assert w["multiple_at_which_this_agent_alone_spends_the_budget"] < w[
        "exposure_multiple_range"]["low"]
    assert w["moves_a_verdict"] is False
    # and across the whole declared slope range, not only its middle
    from canine_dsp.core import derived_rates as dr
    for beta in dr.BETA_RANGE:
        assert ns.what_the_small_dog_does_to_the_marrow_charge(beta)["marrow_rate"]["high"] > 1 / 3


def test_the_patient_removes_what_it_removes_and_no_more():
    assert "the testis site" in ns.WHAT_THE_FIXED_PATIENT_REMOVES
    assert "inherited" in " ".join(ns.WHAT_IT_DOES_NOT_REMOVE)


def test_treatment_mortality_is_split_by_presentation_site():
    """A lung presentation pays a lung operation, not a craniotomy and sixteen anaesthetics."""
    m = ns.mortality_by_presentation(n=6_000)
    assert m["lung"]["survives_the_treatment"] > m["brain"]["survives_the_treatment"]
    assert "craniotomy, 30-day death" in m["brain"]["episodes"]
    assert not any("craniotomy" in e or "sonication" in e for e in m["lung"]["episodes"])
