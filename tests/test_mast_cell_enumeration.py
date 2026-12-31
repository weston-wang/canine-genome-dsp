"""The Mast cell line's site table, escape routes, candidate universe and fact registry.

These tests guard the ENUMERATION, which every later verdict reads from. They are fast (no simulation).
"""
import pathlib

import pytest

from canine_dsp.core.evidence import Disease, Population, ProvenanceError, Quantity, Species
from canine_dsp.mast_cell import enumeration, escapes, evidence, sites, universe
from canine_dsp.mast_cell.sites import Handling

ROOT = pathlib.Path(__file__).resolve().parent.parent


# ----------------------------------------------------------------------------------------------------------- sites
def test_every_site_row_is_handled_exactly_one_way():
    report = sites.check_partition()
    assert sum(report["by_handling"].values()) == report["rows"] == len(sites.SITES)
    assert report["computed"] == len(sites.computed_sites())


def test_an_undeclared_site_raises_instead_of_reading_as_closed():
    with pytest.raises(sites.SiteNotDeclared):
        sites.site("pancreas_alone")


def test_a_verdict_table_that_omits_a_computed_row_is_rejected():
    full = {s.key: "closed" for s in sites.computed_sites()}
    sites.check_verdicts_cover(full)
    missing = dict(full)
    missing.pop("eye_front_chamber_and_uvea")
    with pytest.raises(AssertionError):
        sites.check_verdicts_cover(missing)
    with pytest.raises(sites.SiteNotDeclared):
        sites.check_verdicts_cover(dict(full, somewhere_new="closed"))
    with pytest.raises(AssertionError):
        sites.check_verdicts_cover(dict(full, testis="closed"))


def test_the_eye_is_computed_and_is_never_closed_by_removal():
    """The front of the eye is occupied in a published dog, so it is a computed row; removing the eye is barred."""
    eye = sites.site("eye_front_chamber_and_uvea")
    assert eye.handling is Handling.COMPUTED_BARRIER
    assert "barred" in eye.note


def test_testis_is_not_applicable_and_scrotal_skin_and_prostate_are_their_own_rows():
    assert sites.site("testis").handling is Handling.NOT_APPLICABLE
    assert sites.site("skin_scrotum").handling is Handling.COMPUTED_LOCAL
    assert sites.site("prostate").handling is Handling.NOT_SHOWN_OCCUPIED


def test_the_two_sides_of_the_spinal_barrier_are_separate_rows():
    assert sites.site("extradural_spinal_space").handling is Handling.COMPUTED_SYSTEMIC
    assert sites.site("spinal_cord_and_nerve_roots").handling is Handling.COMPUTED_BARRIER


def test_organs_the_disease_injures_are_not_scored_as_tumour_sites():
    harmed = [s for s in sites.SITES.values() if s.handling is Handling.HARMED_NOT_OCCUPIED]
    assert {s.key for s in harmed} == {"stomach_and_duodenum", "circulation", "clotting_and_wound"}
    assert all(not s.compartment for s in harmed)


# --------------------------------------------------------------------------------------------------------- escapes
def test_the_escape_table_checks_itself():
    report = escapes.check()
    assert report["routes"] == len(escapes.ESCAPES) >= 40
    assert report["classes_no_route_defeats"] == []


def test_an_undeclared_escape_raises():
    with pytest.raises(escapes.EscapeNotDeclared):
        escapes.escape("something_nobody_listed")


def test_every_systemic_drug_with_trial_evidence_has_a_whole_tumour_route_against_it():
    """Which is why no single drug class can carry a closure, at any dose."""
    generic = escapes.generic_escapes_by_class()
    for cls in ("kit_inhibitor", "vinca", "nitrosourea", "steroid", "checkpoint"):
        assert generic[cls], cls
    assert "kit_not_the_driver" in generic["kit_inhibitor"]


def test_harm_done_by_the_disease_is_not_listed_as_defeating_a_drug():
    for e in escapes.ESCAPES.values():
        if e.level == "disease harm":
            assert e.defeats == (), e.key


# -------------------------------------------------------------------------------------------------------- registry
def test_an_unknown_fact_raises_with_the_name():
    with pytest.raises(evidence.UnknownFact):
        evidence.fact("kit_alterd")


def test_a_figure_from_a_report_cannot_be_graded_measured():
    with pytest.raises(ProvenanceError):
        evidence.measured("report_read_as_a_rate", 0.29, Quantity.FRACTION_OF_CASES, "kakenhi19h03131",
                          kind="prevalence", k=6, n=21)
    assert "report_read_as_a_rate" not in evidence.FACTS


def test_a_transfer_without_a_direction_is_refused():
    with pytest.raises(ProvenanceError):
        evidence.transferred("no_direction", 0.2, Quantity.EVENT_FRACTION, "bernabe2013",
                             from_population=Population(Species.DOG, Disease.ANY_TUMOUR), justification="none",
                             direction="", kind="event")
    assert "no_direction" not in evidence.FACTS


def test_a_count_that_does_not_match_its_percentage_is_refused():
    with pytest.raises(ProvenanceError):
        evidence.measured("mismatched_count", 0.45, Quantity.RESPONSE_FRACTION, "ojeda2026", kind="response", k=5, n=12)
    assert "mismatched_count" not in evidence.FACTS


def test_figures_from_other_dogs_or_from_cells_are_transfers_with_a_direction():
    for name in ("toceranib_dose_changed_reduced_dose", "toceranib_plasma_ng_ml_reduced_dose",
                 "line_expresses_tryptophan_catabolism", "toceranib_response_reduced_dose_phase_one"):
        f = evidence.fact(name)
        assert f.grade == "TRANSFERRED" and f.direction in evidence.DIRECTIONS, name
    assert evidence.fact("toceranib_dose_changed_reduced_dose").direction == "floor"


def test_no_registered_figure_reads_for_another_population():
    """The inherited firewall: a figure registered for this disease refuses to be read for a different one."""
    f = evidence.fact("kit_altered")
    with pytest.raises(ProvenanceError):
        f.measurement.value_for(Population(Species.DOG, Disease.CANINE_LYMPHOMA_B))


def test_two_trials_of_one_drug_that_disagree_are_both_kept():
    single = evidence.fact("lomustine_response_single_arm").value
    blinded = evidence.fact("lomustine_observed_response_randomised").value
    assert single > 3 * blinded
    trial = evidence.fact("injected_agent_site_clear_at_one_year_trial").value
    field = evidence.fact("injected_agent_site_clear_at_one_year_field").value
    assert trial > field


# -------------------------------------------------------------------------------------------------------- universe
def test_the_candidate_universe_checks_itself_and_names_what_is_still_owed():
    report = universe.check()
    assert report["by_tier"]["theoretical"] >= 1
    assert all(universe.CANDIDATES[k].status == "not yet searched" for k in report["not_yet_searched"])
    for modality in ("Surgery", "Radiation", "Local agent", "Cell-killing drug", "Kinase inhibitor", "Antibody",
                     "Cell therapy", "Transplant", "Immunotherapy", "Delivery", "Supportive"):
        assert any(c.modality == modality for c in universe.CANDIDATES.values()), modality
    assert len(universe.LANGUAGES_SEARCHED) >= 4 and len(universe.AXES_SEARCHED) == 4


# -------------------------------------------------------------------------------------------------------- document
def test_the_committed_enumeration_is_exactly_what_the_code_generates():
    doc = ROOT / "docs" / "MAST_CELL_ENUMERATION.md"
    assert doc.read_text(encoding="utf-8") == enumeration.render(), \
        "re-run: PYTHONPATH=src python3 tools/mast_cell_enumeration.py"


def test_every_row_in_the_document_cites_something_registered():
    cited = enumeration.all_cited_sources()
    assert len(cited) >= 80
    text = enumeration.render()
    assert "According to PubMed" in text
    for s in sites.SITES.values():
        assert s.name in text
    for e in escapes.ESCAPES.values():
        assert e.name in text
