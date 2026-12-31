"""The eye closed by therapy, with eye removal withdrawn."""

from canine_dsp.core import ocular_routes as oc
from canine_dsp.core import sites


def test_enucleation_is_withdrawn_on_evidence_and_not_only_on_instruction():
    d = oc.SUPERSEDED_ENUCLEATION
    assert "17445080" in d["why_it_is_withdrawn"]
    assert "5 days to 6 months" in d["why_it_is_withdrawn"]
    assert "kept visible" in " ".join(d).lower() or d["why_it_is_kept_visible"]
    assert "LOCAL CONTROL IS NOT DISEASE CONTROL" in d["why_it_is_kept_visible"]


def test_every_local_route_was_examined_and_none_is_claimed_as_a_closure():
    assert len(oc.ROUTES) >= 5
    for r in oc.ROUTES:
        assert r.verdict.startswith("DOES NOT CLOSE THE SITE")
        assert r.per_procedure_harm and r.repeated and r.obtainable
    names = " ".join(r.name for r in oc.ROUTES)
    for axis in ("intravitreal", "suprachoroidal", "implant", "subconjunctival", "brachytherapy"):
        assert axis in names


def test_the_eye_harm_is_not_summed_into_the_mortality_ledger():
    """Endophthalmitis is sight loss, not death. Category discipline, same as the harm-table audit."""
    assert "not death" in oc.ENDOPHTHALMITIS_IS_NOT_A_DEATH
    assert "never in" in oc.ENDOPHTHALMITIS_IS_NOT_A_DEATH
    lo, hi = oc.ENDOPHTHALMITIS_PER_INJECTION
    assert 0 < lo < hi < 0.01
    from canine_dsp.core import net_survival as ns
    assert all("eye" not in e.name and "vitre" not in e.name for e in ns.PROGRAMME_OF_RECORD)


def test_the_barrier_question_is_answered_and_the_unmeasured_part_is_flagged():
    d = oc.BARRIER_COMPARISON
    assert d["the_answer"].startswith("NO")
    assert "choroid plexus" in d["the_answer"], "the mechanism, not a matter of degree"
    assert any("COULD_NOT_FIND" in k for k in d)
    assert "not a measurement" in d["WHAT_I_COULD_NOT_FIND_AND_AM_ASSERTING_FROM_MECHANISM"]
    assert "errs toward keeping the site hard" in d[
        "WHAT_I_COULD_NOT_FIND_AND_AM_ASSERTING_FROM_MECHANISM"]


def test_the_structural_answer_is_stated_plainly_rather_than_falling_back_on_removal():
    d = oc.THE_STRUCTURAL_ANSWER
    assert "cannot be closed by one" in d["plainly"]
    assert "weaker than removing the globe" in d["why_a_local_route_cannot_be_the_answer"]
    assert "not shown to be OCCUPIABLE" in d["what_IS_structural_about_the_remaining_half"]
    assert d["what_would_change_it"]


def test_the_uveal_site_closes_without_any_operation_or_local_route():
    v = oc.verdict()
    u = v["uveal, where this disease sits in the eye"]
    assert u["verdict"].startswith("CLOSED")
    assert "no local route and no operation" in u["closes_on"]
    # `margin_positive` is at TWENTYFOLD resistance, which on the measured proteasome recovery
    # half-life now needs low-dose lomustine, admissible in the eye. The closure without an
    # operation or a local route stands; what carries it at the far end of the resistance range
    # changed from the proteasome inhibitor to the standard drug at a reduced dose.
    assert margin_positive(sites.UVEAL, fold=4.0)
    two = sites.with_the_standard_drug_at_a_reduced_dose(1_500)["by_site"][sites.UVEAL]
    assert two[20.0]["responds"] > 0
    assert "Japanese" in v["languages_searched"] and "Korean" in v["languages_searched"]


def margin_positive(key, fold: float = 20.0):
    return sites.margin_at_site(key, fold, growth=sites.growth_bar(key)) > 0
