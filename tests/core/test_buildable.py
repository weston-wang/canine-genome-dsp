"""Buildable constructs, and why they do not lift the ceiling here."""

from canine_dsp.core import buildable as b


def test_every_construct_class_states_all_three_things():
    for name, d in b.SCREEN.items():
        for key in ("exists_today", "must_be_built", "parts_demonstrated", "verdict"):
            assert len(d[key]) > 20, (name, key)


def test_the_ceiling_is_one_organ_loaded_by_one_agent():
    # The binding organ at the lower dose MOVED from the liver to the marrow on 2026-12-31, when
    # that agent's marrow row stopped being swept flat from zero and was derived from the class at
    # its MTD. The liver is now second. See derived_rates.MEBENDAZOLE_MARROW_CLASS.
    for phase, organ in (("kill phase, today, lower mebendazole dose", "myelosuppression"),
                         ("kill phase, forward-looking", "myelosuppression")):
        top = next(iter(b.ceiling_attribution(phase, n=4000)))
        assert top.startswith(organ)


def test_a_car_cannot_lift_the_route_that_binds_the_edge():
    weak = b.scored(0.0, n=1200)["edge_closes"]
    strong = b.scored(0.30, n=1200)["edge_closes"]
    assert weak == strong


def test_the_binding_route_is_antigen_loss():
    from canine_dsp.core.catalogue import ESCAPES, PARENCHYMA
    m = b._margins(PARENCHYMA, 0.10, 0.30, 0.055, 1.0)
    worst = min(range(len(m)), key=m.__getitem__)
    assert ESCAPES[worst].name == "antigen loss, MHC-I intact"


def test_low_dose_lomustine_lifts_closure_but_not_the_gate():
    """Thresholds moved on 2026-12-31 and the finding is unchanged: closure yes, gate no.

    `edge_closes` fell from above 0.8 to about 0.54 for two reasons, both corrections. The
    proteasome inhibitor beside it lost about four fifths of its kill to a measured recovery
    half-life (PMID 38619391), and lomustine's own kill stopped being swept flat from zero to
    0.05/day and is now derived from the measured canine response, which charges a non-responding
    dog nothing at all instead of an average.
    """
    r = b.lomustine_programme(n=1500)
    assert r["edge_closes"] > 0.4
    assert r["edge_closes_and_survivable"] < 0.3


def test_the_japanese_language_case_is_recorded_with_its_numbers():
    c = b.INTRACRANIAL_LOMUSTINE_CASE
    assert "45 mg/m2" in c["dose"] and "359" in c["outcome"]
