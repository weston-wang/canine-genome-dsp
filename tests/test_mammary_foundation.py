"""The Mammary line's foundation: sources, inputs, scope, site table, escape enumeration.

These are the checks that the enumerations cannot silently lose a row, bundle two organs, read a
number about the wrong dogs, or let a grade be decoration.
"""

import ast
import dataclasses
import pathlib
import subprocess
import sys

import numpy as np
import pytest

from canine_dsp import mammary_escapes as es
from canine_dsp import mammary_evidence as ev
from canine_dsp import mammary_inputs as mi
from canine_dsp import mammary_scope as sc
from canine_dsp import mammary_sites as st

ROOT = pathlib.Path(__file__).resolve().parents[1]
OTHER_LINES = ("hsa_", "mapk_", "histiocytic_", "osteosarcoma_", "lymphoma_", "melanoma_")


# ------------------------------------------------------------------ machinery, never the numbers
def _mammary_files():
    files = sorted((ROOT / "src" / "canine_dsp").glob("mammary_*.py"))
    files += sorted((ROOT / "tools").glob("mammary_*.py"))
    assert files
    return files


def test_no_mammary_module_imports_another_diseases_module():
    for f in _mammary_files():
        tree = ast.parse(f.read_text())
        for node in ast.walk(tree):
            names = []
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom):
                names = [node.module or ""] + [a.name for a in node.names]
            for n in names:
                leaf = n.split(".")[-1]
                assert not leaf.startswith(OTHER_LINES), f"{f.name} imports {n}"
                assert ".core." not in f".{n}." or "mammary" in n, f"{f.name} imports {n}"


def test_no_other_disease_lines_analysis_is_on_this_branch():
    """The branch was taken from another line for its machinery, and that line's own analysis came
    with it. It was removed (entry 2). This fails if any of it comes back, so that a later reader
    cannot find another disease's modules here and think it was studied on this branch.

    `melanoma_*` and `osteosarcoma_*` are deliberately NOT in this list: they are `main`'s base
    engine, present on every branch, and they are benchmarks of the engine rather than a disease
    line with its own escape ledger and gates.
    """
    src, docs, tools = ROOT / "src" / "canine_dsp", ROOT / "docs", ROOT / "tools"
    for prefix in ("hsa_", "mapk_", "histiocytic_", "lymphoma_"):
        assert not sorted(src.glob(f"{prefix}*.py")), f"{prefix}* is back in src"
        assert not sorted((ROOT / "tests").glob(f"test_{prefix}*.py")), f"test_{prefix}* is back"
    for pattern in ("SPLEEN_*", "HSA_*", "HS_*", "LYMPHOMA_*", "CONSOLIDATED_*", "THERAPY_*"):
        assert not sorted(docs.glob(pattern)), f"{pattern} is back in docs"
    assert not (docs / "platform_view").exists()
    assert not sorted(tools.glob("spleen_*")) and not sorted(tools.glob("histiocyte_*"))
    # and the engine this line does read is still here
    for kept in ("spectral.py", "signals.py", "qsp.py", "alphafold.py", "uniprot.py",
                 "dla_binding.py"):
        assert (src / kept).exists(), f"{kept} was removed; it is shared machinery"


def test_public_names_use_the_organ_label():
    for f in _mammary_files() + sorted((ROOT / "docs").glob("MAMMARY_*")):
        low = f.name.lower()
        for word in ("carcinoma", "cancer", "tumor", "tumour"):
            assert word not in low, f.name
    assert (ROOT / "docs" / "MAMMARY_STATUS.md").exists()


# ------------------------------------------------------------------ the input ledger
def _input(**kw):
    base = dict(key="t", what="test", role=ev.EFFICACY, grade=ev.MEASURED,
                sources=("chocteau2019",), kind="count", value=(5, 20))
    base.update(kw)
    return ev.Input(**base)


def test_measured_needs_a_source_about_these_dogs():
    _input().validate()
    with pytest.raises(ev.SubjectMismatch):
        _input(sources=("trost2014",)).validate()            # dogs, other tumours
    with pytest.raises(ev.SubjectMismatch):
        _input(sources=("marconato2009",)).validate()        # the inflammatory form
    _input(sources=("marconato2009",), about=ev.INFLAMMATORY).validate()


def test_a_transfer_must_state_its_direction_and_a_harm_its_event_kind():
    with pytest.raises(ev.SubjectMismatch):
        _input(grade=ev.TRANSFERRED).validate()
    _input(grade=ev.TRANSFERRED, direction="lower in an operable dog").validate()
    with pytest.raises(ev.SubjectMismatch):
        _input(role=ev.HARM).validate()
    with pytest.raises(ValueError, match="DECLARE the exposure"):
        _input(role=ev.HARM, event_kind=ev.SERIOUS).validate()
    _input(role=ev.HARM, event_kind=ev.SERIOUS, period_days=28).validate()
    with pytest.raises(ev.SubjectMismatch):
        _input(grade=ev.ASSUMED, sources=()).validate()
    with pytest.raises(ev.SubjectMismatch):
        _input(grade=ev.DERIVED).validate()


def test_a_second_hand_figure_must_say_so_and_cannot_be_a_kill_or_a_harm():
    with pytest.raises(ev.SubjectMismatch):
        _input(role=ev.OCCUPANCY, sources=("fidler1967",)).validate()
    _input(role=ev.OCCUPANCY, sources=("fidler1967",), second_hand=True).validate()
    with pytest.raises(ev.SubjectMismatch):
        _input(role=ev.EFFICACY, sources=("fidler1967",), second_hand=True).validate()


def test_unknown_names_raise_everywhere():
    with pytest.raises(ev.UnknownName):
        ev.source("nobody2020")
    with pytest.raises(ev.UnknownName):
        ev.LEDGER.get("no.such.input", "test")
    with pytest.raises(ev.UnknownName):
        st.site("left elbow")
    with pytest.raises(ev.UnknownName):
        es.route("Z9")
    with pytest.raises(ev.UnknownName):
        _input(grade="CERTAIN").validate()
    with pytest.raises(ev.UnknownName):
        _input(kind="guess").validate()


def test_a_number_about_other_dogs_cannot_be_read_as_a_number_about_the_case():
    with pytest.raises(ev.SubjectMismatch):
        ev.LEDGER.get("occ.marrow_cells_in_metastatic_dogs", "test")
    i = ev.LEDGER.get("occ.marrow_cells_in_metastatic_dogs", "test", about=ev.METASTATIC)
    assert i.value == (11, 14)
    with pytest.raises(ev.SubjectMismatch):
        ev.LEDGER.get("ic.distant_spread_at_first_examination", "test")


def test_a_grade_changes_the_number_drawn():
    """If re-grading an input left its draws unchanged, the grade would be decoration."""
    n = 40_000
    measured = _input().draw(np.random.default_rng(1), n)
    transferred = _input(grade=ev.TRANSFERRED, direction="x").draw(np.random.default_rng(1), n)
    other_dogs = _input(grade=ev.MEASURED_OTHER_DOGS, direction="x",
                        sources=("trost2014",)).draw(np.random.default_rng(1), n)
    assert transferred.mean() < other_dogs.mean() < measured.mean()
    assert transferred.mean() == pytest.approx(0.75 * measured.mean(), rel=0.02)

    harm = _input(role=ev.HARM, event_kind=ev.SERIOUS)
    h_m = harm.draw(np.random.default_rng(2), n)
    h_t = dataclasses.replace(harm, grade=ev.TRANSFERRED, direction="x").draw(
        np.random.default_rng(2), n)
    assert h_t.mean() > h_m.mean()

    # a transferred hazard ratio moves TOWARD one, not away from it
    hr = _input(kind="ratio_ci", value=(0.5, 0.3, 0.83))
    r_m = hr.draw(np.random.default_rng(3), n)
    r_t = dataclasses.replace(hr, grade=ev.TRANSFERRED, direction="x").draw(
        np.random.default_rng(3), n)
    assert np.median(r_m) < np.median(r_t) < 1.0


def test_a_small_count_is_wider_than_a_large_one():
    small = _input(value=(1, 4)).draw(np.random.default_rng(4), 20_000)
    large = _input(value=(25, 100)).draw(np.random.default_rng(4), 20_000)
    assert small.std() > 2 * large.std()


def test_every_input_is_valid_and_no_live_input_is_assumed():
    t = ev.tally()
    assert t["inputs"] == len(ev.LEDGER.all()) > 60
    assert t["by_grade"][ev.ASSUMED] == 0
    for i in ev.LEDGER.all():
        i.validate()


def test_ledger_regrade_makes_a_copy_that_differs():
    key = "local.recurrence_at_the_operated_site"
    copy = ev.LEDGER.regraded(key, ev.TRANSFERRED)
    assert copy.get(key, "test").grade == ev.TRANSFERRED
    assert ev.LEDGER.get(key, "test").grade == ev.MEASURED


# ------------------------------------------------------------------ scope
def test_every_presentation_has_exactly_one_mark():
    marks = sc.marks()
    listed = [k for v in marks.values() for k in v]
    assert sorted(listed) == sorted(p.key for p in sc.PRESENTATIONS)
    assert len(listed) == len(set(listed))


def test_the_three_things_called_a_mammary_tumour_do_not_stand_in_for_each_other():
    by = sc.PRESENTATIONS_BY_KEY
    assert by["benign tumours and hyperplasia"].mark == sc.PRECURSOR
    assert by["primary inflammatory carcinoma"].mark == sc.OUT_OF_SCOPE
    assert by["inflammatory carcinoma arising after surgery"].mark == sc.ESCAPE_ROUTE
    assert by["distant metastasis already present at diagnosis"].mark == sc.OUTSIDE_THE_CASE
    assert set(sc.COVERED_STRATA) == set(mi.STAGES)


def test_an_exclusion_must_say_what_it_would_cost(monkeypatch):
    bad = dataclasses.replace(sc.PRESENTATIONS_BY_KEY["primary inflammatory carcinoma"],
                              cost_of_bringing_it_in="")
    monkeypatch.setattr(sc, "PRESENTATIONS", tuple(
        bad if p.key == bad.key else p for p in sc.PRESENTATIONS))
    with pytest.raises(ValueError, match="could read as coverage"):
        sc.validate()


def test_the_neutered_assumption_runs_both_ways():
    d = sc.direction_summary()["by_direction"]
    assert d[sc.FOR] and d[sc.AGAINST]
    assert "the spay-at-surgery lever" in d[sc.AGAINST]
    assert "the site table" in d[sc.FOR]


# ------------------------------------------------------------------ sites
def test_every_site_row_has_exactly_one_status_and_none_says_closed():
    stat = st.statuses()
    listed = [k for v in stat.values() for k in v]
    assert sorted(listed) == sorted(s.key for s in st.SITES)
    assert len(listed) == len(set(listed))
    assert not any("CLOSED" in s for s in st.STATUSES)


def test_every_barrier_class_of_the_body_has_a_row():
    present = {s.barrier for s in st.SITES}
    assert set(st.BARRIER_CLASSES_OF_THE_BODY) <= present


def test_a_missing_barrier_class_fails(monkeypatch):
    monkeypatch.setattr(st, "SITES", tuple(s for s in st.SITES if s.barrier != st.BLOOD_CSF))
    with pytest.raises(ValueError, match="barrier classes with no row"):
        st.validate()


def test_a_row_naming_two_structures_must_say_why(monkeypatch):
    bundled = st.Site("testis and prostate", "testis and prostate", st.BLOOD_TESTIS,
                      (st.BY_BLOOD,), st.NOT_APPLICABLE, "x",
                      not_applicable_because="the patient is female")
    monkeypatch.setattr(st, "SITES", st.SITES + (bundled,))
    with pytest.raises(ValueError, match="more than one structure"):
        st.validate()


def test_not_shown_occupied_needs_a_recorded_search(monkeypatch):
    lazy = dataclasses.replace(st.site("pancreas"), searched="")
    monkeypatch.setattr(st, "SITES", tuple(lazy if s.key == "pancreas" else s for s in st.SITES))
    with pytest.raises(ValueError, match="no search recorded"):
        st.validate()


def test_the_spay_retires_the_ovary_and_not_the_uterus():
    assert st.site("ovary").status == st.NOT_APPLICABLE
    assert st.site("uterus").status == st.OCCUPIED
    assert st.site("testis").status == st.NOT_APPLICABLE
    assert st.site("prostate").status == st.NOT_APPLICABLE
    assert st.site("testis").organ != st.site("prostate").organ


def test_the_sanctuary_sites_are_in_the_table_and_occupied():
    assert st.site("brain substance").status == st.OCCUPIED
    assert st.site("linings of the brain and cord, and their fluid").status == st.OCCUPIED
    assert st.site("eye, uveal tract").barrier == st.FENESTRATED
    assert st.site("eye, retina and vitreous").status == st.NOT_SHOWN_OCCUPIED
    assert st.site("bone marrow").barrier == st.MARROW


# ------------------------------------------------------------------ escapes
def test_escape_list_is_valid_and_has_all_three_kinds():
    c = es.counts()
    assert c[es.CELL] > 0 and c[es.DOG] > 0 and c[es.PROGRAMME] > 0
    assert c["routes in all"] == len(es.ROUTES) == len({r.key for r in es.ROUTES})


def test_every_occupied_site_is_scored_by_some_route():
    scored = {s for _r, s in es.cells_to_score()}
    assert scored == {s.key for s in st.to_be_scored()}


def test_the_second_enumeration_maps_both_ways():
    reached = {k for it in es.SECOND_ENUMERATION for k in it.maps_to}
    # A route found by the THIRD enumeration is not expected in the second list: retro-fitting a
    # frame to it would make the two lists agree by editing one of them.
    third = {r.key for r in es.ROUTES if r.found_by_effector_audit}
    assert third, "the effector audit has produced at least one route and the test should see it"
    assert reached == {r.key for r in es.ROUTES} - third
    for it in es.SECOND_ENUMERATION:
        assert bool(it.maps_to) != bool(it.why_not)


def test_a_route_the_second_list_never_reaches_fails(monkeypatch):
    extra = es.Route("Q1", "made up", es.CELL, es.INSIDE, "x", es.EXPECTED, es.ALL_OCCUPIED,
                     (es.CYTOTOXIC,), direction="x")
    monkeypatch.setattr(es, "ROUTES", es.ROUTES + (extra,))
    monkeypatch.setattr(es, "ROUTES_BY_KEY", {**es.ROUTES_BY_KEY, "Q1": extra})
    with pytest.raises(ValueError, match="never arrives at"):
        es.validate()


def test_a_cell_route_must_name_what_it_defeats_and_apply_only_where_the_disease_is(monkeypatch):
    b1 = es.route("B1")
    monkeypatch.setattr(es, "ROUTES", tuple(
        dataclasses.replace(r, defeats=()) if r.key == "B1" else r for r in es.ROUTES))
    with pytest.raises(ValueError, match="must name the treatment classes"):
        es.validate()
    monkeypatch.setattr(es, "ROUTES", tuple(
        dataclasses.replace(r, sites=("pancreas",)) if r.key == "B1" else r for r in es.ROUTES))
    with pytest.raises(ValueError, match="not an occupied site"):
        es.validate()
    assert b1.defeats


def test_inflammatory_recurrence_is_a_route_and_the_dog_can_die_of_an_event():
    assert es.route("A4").kind == es.CELL
    assert "skin lymph vessels over the chain" in es.route("A4").sites
    assert es.route("E1").kind == es.DOG and es.route("E1").sites == ("bone",)
    assert es.route("P5").kind == es.PROGRAMME


# ------------------------------------------------------------------ the record
def test_the_status_record_is_generated_from_the_code():
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "mammary_record.py"), "--check"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_the_current_answer_block_states_the_computed_counts_and_the_missing_pull_request():
    text = (ROOT / "docs" / "MAMMARY_STATUS.md").read_text()
    head = text[text.index("## Current answer"):text.index("## Entry 1")]
    stat = st.statuses()
    c = es.counts()
    assert f"{len(st.SITES)} rows" in head
    assert f"{len(stat[st.OCCUPIED])} occupied" in head
    assert f"{c['routes in all']} routes" in head
    assert f"{len(es.cells_to_score())} route-by-site cells" in head
    assert "No pull request exists for this branch, on purpose" in head

    # ENTRY 32: the input and source counts were NOT guarded here, and they drifted -- the block
    # read 152 inputs against a live 154 after two tail fractions were registered. A prose claim
    # that no test computes is a prose claim that will drift; a sibling line found three of its
    # eleven drifted in one night.
    from canine_dsp.mammary_evidence import LEDGER, SOURCES
    import canine_dsp.mammary_inputs  # noqa: F401  (registers the ledger)
    assert f"{len(LEDGER._inputs)} inputs" in head, (
        f"the block's input count has drifted from the live {len(LEDGER._inputs)}")
    assert f"{len(SOURCES)} sources" in head, (
        f"the block's source count has drifted from the live {len(SOURCES)}")
    # The "none graded ASSUMED" claim is load-bearing and was deliberately not gamed in entry 32,
    # where ASSUMED was available and declined because the figure has a basis, merely an unread one.
    assumed = [k for k, i in LEDGER._inputs.items() if i.grade == "ASSUMED"]
    assert not assumed, f"the block claims no ASSUMED inputs; these are graded ASSUMED: {assumed}"
    assert "none graded ASSUMED" in head


def test_no_field_quietly_stops_being_read():
    """Entry 6 found a `bound` field that only its own validator read, and a sibling line found a
    guard with no production caller at all. The question is not whether a field is validated but
    whether anything reads it WHEN A VERDICT IS COMPUTED.

    The first version of this audit flagged all 63 fields, because its pattern required a
    non-letter before the dot and matched nothing: A GUARD THAT PASSES EVERYTHING AND A GUARD THAT
    FAILS EVERYTHING LOOK ALIKE FROM OUTSIDE. The assertion is therefore two-sided -- the list must
    not grow, and it must not be empty either, because an empty list here means the audit broke.
    """
    import dataclasses
    import re
    from canine_dsp import mammary_catalogue as _cat
    from canine_dsp import mammary_escapes as _es
    from canine_dsp import mammary_sites as _st

    prod = "".join(f.read_text() for f in (ROOT / "src" / "canine_dsp").glob("mammary_*.py"))
    tools = "".join(p.read_text() for p in (ROOT / "tools").glob("mammary_*.py"))
    bodies = re.sub(
        r"    def validate\(self\)[^\n]*\n(?:(?:        |\n).*?\n)+?(?=    def |\nclass |\n\n)",
        "", prod)
    inert = set()
    for cls in (ev.Input, _cat.Agent, _st.Site, _es.Route):
        for fld in dataclasses.fields(cls):
            pat = r"\." + re.escape(fld.name) + r"\b"
            if not re.search(pat, bodies) and not re.search(pat, tools):
                inert.add(f"{cls.__name__}.{fld.name}")
    known = {
        # documentation, and that is the correct state for these
        "Input.what", "Input.derivation", "Route.unread_canine_records", "Input.applies_to",
        # carried by nothing at all
        "Input.inert",
        # NOT "unfixed". Entry 13 filed both as found-and-unfixed and entry 29 re-read them: the
        # counts were right and the FRAMING was wrong. Both are correct in their present state.
        #
        # `second_hand` is a FALSE POSITIVE OF THIS AUDIT. Its consumer is Input.validate(), which
        # REFUSES a second-hand figure in an efficacy or harm role -- the strongest consumer a
        # field can have, and a hard raise rather than a weighting. The regex above deliberately
        # strips validate() bodies, so a validator-only field reads as inert by construction. Three
        # inputs carry it, two of them brain occupancy.
        "Input.second_hand",
        # `only_through_inflammatory_recurrence` is GENUINELY inert and that is the right state.
        # Two sites, vagina and urinary bladder, so 2 x 44 routes = 88 of the 695 cells. Primary
        # inflammatory carcinoma is out of scope, but inflammatory recurrence AFTER surgery is a
        # covered escape route, so those cells are legitimately scored and the flag documents WHY
        # rather than gating anything. Consuming it would drop 88 cells from the denominator, i.e.
        # make the answer better; leaving it inert keeps them open, which is the conservative side.
        # (A note in project memory said "4 cells, not 88". The 4 was the count on routes A5 and A7
        # alone; the site total really is 88, and the memory note was the thing in error.)
        "Site.only_through_inflammatory_recurrence"
    }
    assert inert, "the audit matched nothing, which means the audit is broken, not that all is well"
    assert inert <= known, f"a field stopped being read: {sorted(inert - known)}"
