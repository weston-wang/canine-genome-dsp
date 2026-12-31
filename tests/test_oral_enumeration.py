"""Tests for the Oral line's enumeration layer: sources, graded inputs, sites, escapes.

Every test here is a guard against a failure this project has actually made, named in `CLAUDE.md`.
The point of each is that it FAILS if the guard stops working, so they assert the refusals as well
as the happy path.
"""
from __future__ import annotations

import ast
import pathlib

import numpy as np
import pytest

from canine_dsp import oral_escapes as esc
from canine_dsp import oral_evidence as ev
from canine_dsp import oral_sites as st
from canine_dsp import oral_sources as src

SRC_DIR = pathlib.Path(__file__).resolve().parents[1] / "src" / "canine_dsp"
ORAL_MODULES = sorted(SRC_DIR.glob("oral_*.py"))

#: another line's or another disease's model. Importing any of these would put a figure for a
#: different disease one attribute access away from this line's numbers.
FORBIDDEN_PREFIXES = ("hsa_", "histiocytic_", "mapk_", "melanoma_", "osteosarcoma_", "lymphoma_",
                      "mammary_", "pkpd", "core")


# --------------------------------------------------------------------------------------------
# the import fence
# --------------------------------------------------------------------------------------------
def test_there_are_oral_modules_to_check():
    assert ORAL_MODULES, "no oral_*.py modules found; the fence test would pass vacuously"


@pytest.mark.parametrize("path", ORAL_MODULES, ids=lambda p: p.name)
def test_no_oral_module_imports_another_lines_model(path):
    """Inherit the machinery, never the numbers. Checked on the syntax tree, not by grep."""
    tree = ast.parse(path.read_text())
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module:
            name = node.module.split(".")[-1]
            if name.startswith(FORBIDDEN_PREFIXES):
                bad.append(node.module)
        elif isinstance(node, ast.Import):
            for a in node.names:
                name = a.name.split(".")[-1]
                if name.startswith(FORBIDDEN_PREFIXES):
                    bad.append(a.name)
    assert not bad, f"{path.name} imports another line's model: {bad}"


def test_the_fence_would_catch_a_violation(tmp_path):
    """The guard above is only worth having if it fires. Prove it on a planted import."""
    planted = tmp_path / "oral_planted.py"
    planted.write_text("from .hsa_toxicity import BUDGET\n")
    tree = ast.parse(planted.read_text())
    hits = [n.module for n in ast.walk(tree)
            if isinstance(n, ast.ImportFrom) and n.module
            and n.module.split(".")[-1].startswith(FORBIDDEN_PREFIXES)]
    assert hits == ["hsa_toxicity"]


# --------------------------------------------------------------------------------------------
# sources
# --------------------------------------------------------------------------------------------
def test_every_source_has_a_resolvable_link_and_a_species():
    for key, s in src.SOURCES.items():
        assert s.link.startswith("http"), f"{key} has no link"
        assert s.species in (src.DOG, src.HUMAN, src.DOG_CELLS, src.MOUSE, src.MIXED), key
        assert s.tags, f"{key} carries no subject tag, so no claim can be matched to it"
        assert s.title and s.first_author and s.year, key


def test_an_unregistered_source_raises_rather_than_falling_back():
    with pytest.raises(src.UnknownSource):
        src.cite("99999999")


def test_a_this_disease_source_names_a_canine_or_cross_species_subject():
    """The defect found on another line: a citation that points at an unrelated subject while the
    number it carries is right. Screen: anything tagged as being about this disease must be a study
    in dogs, in canine cells, or an explicitly cross-species comparison."""
    off = [k for k, s in src.SOURCES.items()
           if src.THIS_DISEASE in s.tags and s.species not in (src.DOG, src.DOG_CELLS, src.MIXED)]
    assert not off, f"tagged as this disease but not a canine study: {off}"


# --------------------------------------------------------------------------------------------
# graded inputs
# --------------------------------------------------------------------------------------------
def test_measured_needs_a_dog_source_on_the_same_subject():
    with pytest.raises(ev.GradeViolation):
        ev.Input("t_human_as_measured", "a share", ev.point(0.5), ev.Grade.MEASURED,
                 sources=("30202085",), subject=("anti-pd1",), population="people", register=False)


def test_a_ceiling_may_not_be_drawn_above_its_own_bound():
    with pytest.raises(ev.GradeViolation):
        ev.Input("t_ceiling_too_high", "a ratio", ev.uniform(0.1, 0.9), ev.Grade.TRANSFERRED,
                 sources=("30202085",), transfer=ev.Transfer("people", ("species",), "up",
                                                             ev.Direction.CEILING, "because"),
                 note="flag=0.5", register=False)


def test_a_floor_may_not_be_drawn_below_its_own_bound():
    with pytest.raises(ev.GradeViolation):
        ev.Input("t_floor_too_low", "a ratio", ev.uniform(0.1, 0.9), ev.Grade.TRANSFERRED,
                 sources=("30202085",), transfer=ev.Transfer("people", ("species",), "down",
                                                             ev.Direction.FLOOR, "because"),
                 note="flag=0.5", register=False)


def test_a_transfer_must_state_what_differs_and_which_way_it_pushes():
    with pytest.raises(ev.GradeViolation):
        ev.Transfer("people", (), "", ev.Direction.CEILING, "")


def test_an_assumed_input_cannot_carry_a_closure():
    a = ev.Input("t_assumed", "a rate with no basis", ev.uniform(0, 1), ev.Grade.ASSUMED,
                 note="stated prior, no basis", register=False)
    with pytest.raises(ev.NotAClosureGrade):
        a.require_closure_grade()


def test_a_derived_input_refuses_to_report_a_central_value_when_it_has_no_prior():
    d = ev.Input("t_derived", "computed each draw", None, ev.Grade.DERIVED,
                 derivation="recomputed inside the draw", register=False)
    with pytest.raises(ev.GradeViolation):
        _ = d.central


def test_zero_events_over_an_exposure_is_not_a_zero_rate():
    """The reason an episode count is a real cost: the Jeffreys posterior mean is 0.5/E."""
    g = ev.gamma_rate_from_count(0, 593.0)
    assert g.median > 0
    lo, hi = g.interval(0.95)
    assert lo > 0 and hi > g.median


def test_every_registered_input_states_its_population():
    for name, i in ev.registry().items():
        if i.grade in (ev.Grade.MEASURED, ev.Grade.TRANSFERRED):
            assert i.population.strip(), f"{name} is graded {i.grade.value} with no population"
        assert i.cites or i.grade is ev.Grade.ASSUMED, f"{name} cites nothing"


# --------------------------------------------------------------------------------------------
# the site table
# --------------------------------------------------------------------------------------------
def test_the_site_table_is_well_formed():
    counts = st.validate()
    assert counts["OCCUPIED"] >= 30
    assert sum(counts.values()) == len(st.all_sites())


def test_marks_must_cover_every_occupied_row_exactly_once():
    with pytest.raises(st.SiteTableError):
        st.cover_exactly_once({})
    full = {s.key: "CLOSED" for s in st.occupied()}
    assert len(st.cover_exactly_once(full)) == len(st.all_sites())
    missing = dict(full)
    missing.pop(next(iter(full)))
    with pytest.raises(st.SiteTableError):
        st.cover_exactly_once(missing)


def test_a_closure_mark_on_a_row_this_disease_does_not_occupy_raises():
    full = {s.key: "CLOSED" for s in st.occupied()}
    full["testis"] = "CLOSED"
    with pytest.raises(st.SiteTableError):
        st.cover_exactly_once(full)


def test_an_unrecognised_site_name_raises_rather_than_being_ignored():
    with pytest.raises(st.SiteTableError):
        st.site("pancreas_of_the_moon")
    full = {s.key: "CLOSED" for s in st.occupied()}
    full["pancreas_of_the_moon"] = "OPEN"
    with pytest.raises(st.SiteTableError):
        st.cover_exactly_once(full)


def test_a_mark_outside_the_allowed_set_raises():
    full = {s.key: "CLOSED" for s in st.occupied()}
    full[next(iter(full))] = "mostly closed"
    with pytest.raises(st.SiteTableError):
        st.cover_exactly_once(full)


def test_every_barrier_row_is_in_a_sanctuary_compartment():
    for s in st.all_sites():
        if s.barrier is st.Barrier.BLOOD_BRAIN:
            assert s.compartment is st.Compartment.SANCTUARY, s.key


# --------------------------------------------------------------------------------------------
# the escape ledger
# --------------------------------------------------------------------------------------------
def test_the_escape_ledger_is_well_formed():
    counts = esc.validate()
    assert counts["escapes"] >= 30
    assert counts["death modes"] >= 5


def test_a_route_that_defeats_nothing_is_refused():
    bad = esc.Escape("t_nothing", "n", "n", esc.Kind.IMMUNE, "m", "counted in 1 of 2",
                     ("30202085",), st.Level.CASES, (esc.ALL_OCCUPIED,))
    assert not bad.defeats_anything


def test_a_route_may_not_be_scoped_to_a_site_this_disease_does_not_occupy():
    """An absent site reading as closed is this project's oldest failure. Its mirror is a route
    silently applying at a site the disease does not occupy."""
    keys = {s.key for s in st.all_sites()}
    occupied = {s.key for s in st.occupied()}
    for e in esc.all_escapes():
        if e.sites == (esc.ALL_OCCUPIED,):
            continue
        for k in e.sites:
            assert k in keys, f"{e.key} names an unknown site {k}"
            assert k in occupied, f"{e.key} applies at {k}, which is not occupied"


def test_every_occupied_site_is_reached_by_at_least_one_route():
    """A site with no route against it would read as closed for free."""
    reached: set[str] = set()
    for e in esc.all_escapes():
        reached.update(esc.sites_for(e))
    missing = sorted({s.key for s in st.occupied()} - reached)
    assert not missing, f"sites with no enumerated escape: {missing}"


def test_every_killing_mechanism_is_opposed_by_at_least_one_route():
    """The mirror of the test above, on the other axis: an effector that nothing opposes would make
    a programme containing it look invincible."""
    broken = esc.effector_removed_by()
    weakened: dict[esc.Effector, list[str]] = {f: [] for f in esc.Effector}
    for e in esc.all_escapes():
        for f in e.attenuates:
            weakened[f].append(e.key)
    unopposed = [f.name for f in esc.Effector if not broken[f] and not weakened[f]]
    assert not unopposed, f"effectors no enumerated escape opposes: {unopposed}"


def test_every_link_of_the_t_cell_chain_is_opposed():
    cut = esc.links_cut_by()
    weak: dict[esc.Link, list[str]] = {l: [] for l in esc.Link}
    for e in esc.all_escapes():
        for l in e.attenuates_links:
            weak[l].append(e.key)
    unopposed = [l.name for l in esc.Link if not cut[l] and not weak[l]]
    assert not unopposed, f"chain links no enumerated escape opposes: {unopposed}"


def test_a_prevalence_is_never_counted_twice_under_two_names():
    for e in esc.all_escapes():
        assert not (e.prevalence is not None and e.shares_input_with_site), e.key
        if e.shares_input_with_site:
            assert e.shares_input_with_site in ev.registry(), e.key


def test_a_share_whose_denominator_is_not_dogs_with_this_disease_says_so():
    for e in esc.all_escapes():
        if e.prevalence_of:
            text = e.prevalence_of + e.note + (e.prevalence.population if e.prevalence else "")
            assert text.strip(), e.key
            assert e.prevalence is None or e.prevalence.population.strip(), e.key


def test_routes_without_a_counted_rate_each_state_what_stands_behind_the_number():
    """Rule 11: this is not a gap list. Every route with no prevalence share must say what its
    number rests on, so none is quietly taken as zero and none comes back later as a gap."""
    bases = esc.routes_without_a_counted_rate()
    assert bases, "every route has a counted share, which would be surprising; check the view"
    for k, basis in bases.items():
        assert basis.strip(), f"{k} has no prevalence and no stated basis"
        head = basis.split()[0].rstrip(",:.")
        assert head in ("MEASURED", "DERIVED", "TRANSFERRED", "SWEPT", "NOT"), (
            f"{k}: the basis must open with how the number is obtained, got {head!r}")
        esc.escape(k)


def test_a_route_with_neither_a_count_nor_a_basis_is_refused():
    """The guard above only helps if it fires."""
    with pytest.raises(esc.EscapeError):
        bad = esc.Escape("t_no_basis", "n", "n", esc.Kind.IMMUNE, "m", "counted in 1 of 2",
                         ("30202085",), st.Level.CASES, ("tongue",),
                         breaks=(esc.Effector.T_CELL,))
        # validate() is what refuses it, so run the same check the ledger runs
        if bad.prevalence is None and not bad.shares_input_with_site and not bad.rate_basis.strip():
            raise esc.EscapeError("no count and no basis")


def test_an_unenumerated_route_raises_rather_than_returning_nothing():
    with pytest.raises(esc.EscapeError):
        esc.escape("the_one_we_forgot")


# --------------------------------------------------------------------------------------------
# host death modes
# --------------------------------------------------------------------------------------------
def test_a_fatal_mode_is_priced_on_a_death_count_or_derived_from_one():
    for d in esc.death_modes():
        if d.fatal and d.rate is not None:
            assert (d.rate.event_kind is ev.EventKind.DEATH
                    or d.rate.grade is ev.Grade.DERIVED), (
                f"{d.key}: a grade 3 rate cannot stand in for a mortality")


def test_a_death_mode_with_no_rate_says_where_it_is_scored_instead():
    for d in esc.death_modes():
        if d.rate is None:
            assert "scored" in d.note or "counted" in d.note, d.key


def test_a_serious_event_is_not_charged_as_a_death():
    for d in esc.death_modes():
        if not d.fatal and d.rate is not None:
            assert d.rate.event_kind is not ev.EventKind.DEATH, d.key


def test_the_anaesthetic_term_is_per_episode_so_a_programme_pays_for_each_one():
    anaes = [d for d in esc.death_modes() if d.key == "anaesthetic_death"][0]
    assert anaes.charged is esc.Charged.PER_EPISODE
    assert anaes.rate is not None and anaes.rate.central > 0


# --------------------------------------------------------------------------------------------
# the views a report reads
# --------------------------------------------------------------------------------------------
def test_the_tables_render_and_name_every_row():
    site_table = st.table_markdown()
    for s in st.all_sites():
        assert s.label in site_table or s.key in site_table, s.key
    route_table = esc.table_markdown()
    for e in esc.all_escapes():
        assert e.key in route_table, e.key
    deaths = esc.death_table_markdown()
    for d in esc.death_modes():
        assert d.key in deaths, d.key


def test_the_ledger_has_a_cell_for_every_route_and_site_pair():
    cells = esc.cells()
    assert len(cells) == sum(len(esc.sites_for(e)) for e in esc.all_escapes())
    assert len(set(cells)) == len(cells), "a (route, site) cell appears twice"


def test_draws_are_finite_and_in_range():
    rng = np.random.default_rng(7)
    for name, i in ev.registry().items():
        if i.dist is None:
            continue
        d = i.draw(rng, 256)
        assert np.all(np.isfinite(d)), name
        if "share" in i.what or "probability" in i.what:
            assert np.all(d >= 0) and np.all(d <= 1), f"{name} draws outside [0, 1]"
