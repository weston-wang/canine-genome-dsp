"""Guards on the bladder line's enumeration layer.

These are the checks the other lines paid for, carried here as tests rather than as habits:
no figure crosses from another disease line, marks cover every site row exactly once, reach is
declared rather than defaulted, an unknown name raises instead of being ignored, a blockage cannot
be filed as an escape route, and the generated document matches the code.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import pytest

from canine_dsp import bladder_death_modes as D
from canine_dsp import bladder_escapes as X
from canine_dsp import bladder_evidence as E
from canine_dsp import bladder_agents as G
from canine_dsp import bladder_corner as R
from canine_dsp import bladder_sites as S

ROOT = Path(__file__).resolve().parent.parent
BLADDER_FILES = sorted((ROOT / "src" / "canine_dsp").glob("bladder_*.py")) + [
    ROOT / "tools" / "bladder_enumeration_page.py"]


# ------------------------------------------------------------------ the line stays uncontaminated
def test_no_bladder_file_imports_another_disease_line():
    for path in BLADDER_FILES:
        text = path.read_text()
        for bad in ("hsa_", "lymphoma_", "histiocyt", "mapk_scenarios"):
            assert bad not in text, f"{path.name} refers to another disease line ({bad})"


def test_no_bladder_file_names_the_disease():
    """The owner's standing rule: the organ label, never the disease name, anywhere public."""
    forbidden = ("urothelial", "transitional cell", "carcinoma", "bladder cancer")
    for path in BLADDER_FILES + [ROOT / "docs" / "BLADDER_ENUMERATION.md",
                                 ROOT / "docs" / "BLADDER_STATUS.md"]:
        low = path.read_text().lower()
        for bad in forbidden:
            assert bad not in low, f"{path.name} names the disease ({bad!r})"
        assert not re.search(r"\bTCC\b", path.read_text()), f"{path.name} names the disease (TCC)"


# ------------------------------------------------------------------------------ the evidence ledger
def test_the_ledger_validates():
    got = E.validate()
    assert got["facts"] >= 130 and got["sources"] >= 100
    assert sum(got[k.name.lower()] for k in E.Kind) == got["facts"], \
        "the kind breakdown must account for every fact, project standards included"
    assert got["class_assumption"] == 0, "nothing is yet carried as a class assumption"


def test_an_unknown_ledger_key_raises_with_guidance():
    with pytest.raises(KeyError) as e:
        E.fact("case.something_nobody_measured")
    assert "ledger" in str(e.value).lower()


def test_every_transfer_states_its_direction():
    for key, f in E.FACTS.items():
        if f.kind in (E.Kind.TRANSFERRED, E.Kind.CLASS_ASSUMPTION):
            assert f.direction, f"{key} is a transfer with no direction stated"


def test_every_source_carries_an_identifier():
    for key, src in E.SOURCES.items():
        if key in ("owner", "this_ledger"):
            continue
        assert src.pmid or src.doi or src.url, f"source {key} has no identifier"


# ----------------------------------------------------------------------------------- the site table
def test_the_marks_cover_every_row_exactly_once():
    got = S.validate()
    assert sum(got["marks"].values()) == got["rows"] == len(S.ROWS)


def test_an_absent_site_is_not_a_closed_one():
    """The testis, marrow, pleura, muscle, endocrine glands and cord are NOT SHOWN OCCUPIED."""
    row = S.ROWS[S.Site.NOT_REPORTED]
    assert row.occupancy is S.Occupancy.NOT_SHOWN
    assert "absence" in row.note.lower()


def test_the_prostate_row_is_not_applicable_in_a_female_rather_than_closed():
    assert S.rows_for(S.Sex.FEMALE)[S.Site.PROSTATE] == S.NOT_APPLICABLE
    assert S.rows_for(S.Sex.MALE)[S.Site.PROSTATE] == S.ROWS[S.Site.PROSTATE].occupancy.value
    assert S.Site.PROSTATE not in S.scored_sites(S.Sex.FEMALE)
    assert S.Site.PROSTATE in S.scored_sites(S.Sex.MALE)


def test_every_body_part_maps_to_a_declared_row():
    for part, rows in S.BODY_AUDIT.items():
        assert rows, f"body part {part} maps to no row"
        for r in rows:
            assert r in S.ROWS, f"body part {part} maps to an undeclared row {r}"


def test_reach_is_declared_for_every_channel_and_site_and_raises_otherwise():
    for ch in S.Channel:
        for site in S.ROWS:
            got, basis = S.reach(ch, site)
            assert isinstance(got, S.Reach) and basis
    with pytest.raises(S.SiteNotDeclared):
        S.reach(S.Channel.INSTILLED, "the spleen of another disease line")


def test_occupancy_at_detection_is_a_ceiling_and_says_so():
    got = S.occupancy_at_detection(S.Site.LUNG)
    assert got["ceiling"] is not None and got["kind"] == E.Kind.DERIVED.value
    assert "ceiling" in got["direction"]
    assert got["ceiling"] < S.ROWS[S.Site.LUNG].end_of_life_share


# -------------------------------------------------------------------------------- the escape routes
def test_the_routes_validate_and_the_audit_covers_them():
    got = X.validate()
    assert got["routes"] == len(X.ROUTES)
    mapped = {r for rs, _ in X.ESCAPE_AUDIT.values() for r in rs}
    assert mapped <= set(X.ROUTES) and set(X.ROUTES) <= mapped


def test_every_audit_class_without_a_route_gives_a_scientific_reason():
    for cls, (routes, reason) in X.ESCAPE_AUDIT.items():
        if not routes:
            assert len(reason) > 40, f"class {cls} is dismissed without a reason"
            assert "no canine data" not in reason.lower(), \
                f"class {cls} is excluded for absent canine data, which rule 13 forbids"


def test_every_route_carries_ledger_evidence_or_says_it_is_a_transfer():
    for r in X.ROUTES.values():
        assert r.rate and r.measured_in
        if not r.evidence:
            assert "transfer" in r.measured_in.lower()


def test_route_rates_are_generated_from_the_ledger_not_typed():
    """A count in a route's rate text must appear in the ledger with the same denominator."""
    checked = 0
    for r in X.ROUTES.values():
        for k, of in re.findall(r"(\d+) of (\d+)", r.rate):
            found = any(f.value == (int(k), int(of)) or f.value == (int(of) - int(k), int(of))
                        for f in E.FACTS.values() if isinstance(f.value, tuple)
                        and len(f.value) == 2)
            pooled = any(E.pooled(p)[1] == int(of)
                         for p in ("driver.present.", "her2.positive."))
            phen = E.value("immune.phenotype")
            pooled = pooled or sum(phen.values()) == int(of)
            assert found or pooled, f"route {r.key} cites {k} of {of}, which is in no ledger entry"
            checked += 1
    assert checked > 20


def test_an_unknown_route_raises():
    with pytest.raises(KeyError):
        X.defeated_axes("R99")


# ---------------------------------------------------------------------------------- the death modes
def test_obstruction_is_a_death_mode_and_not_a_route():
    assert D.OBSTRUCTION_IS["decision"].startswith(D.NOT_A_KILL_TEST)
    assert len(D.OBSTRUCTION_IS["tests"]) == 4
    assert "urethral_obstruction" in D.MODES
    for r in X.ROUTES.values():
        assert "obstruct" not in (r.name + r.mechanism).lower()


def test_every_death_mode_a_site_names_is_defined():
    D.validate()
    for site, row in S.ROWS.items():
        for k in row.kills_by:
            assert k in D.MODES, f"{site.name} names an undefined death mode {k}"


def test_an_unknown_death_mode_raises_with_the_list():
    with pytest.raises(KeyError) as e:
        D.mode("bleeding_into_the_abdomen")
    assert "urethral_obstruction" in str(e.value)


def test_the_organs_that_appear_twice_are_named_for_drawing_together():
    got = D.validate()
    assert "kidney" in got["organs_drawn_together"]
    assert "bladder and urethra" in got["organs_drawn_together"]


def test_treatment_caused_modes_name_the_treatment():
    for m in D.MODES.values():
        if m.cause is D.Cause.TREATMENT:
            assert m.raised_by, f"{m.key} is treatment-caused but names no treatment"


def test_incontinence_is_a_harm_and_not_a_death():
    assert "permanent incontinence" in D.NOT_DEATH_MODES
    assert "not a death" in D.NOT_DEATH_MODES["permanent incontinence"]
    assert all("incontinence" not in m.name.lower() for m in D.MODES.values())


def test_the_cause_of_death_shares_add_up_and_carry_their_scope():
    got = D.standard_care_causes()
    assert sum(got["counts"].values()) == got["deaths"]
    assert abs(sum(got["shares"].values()) - 1.0) < 1e-9
    assert "clinical signs" in got["scope"] and got["direction_for_the_case"]


def test_a_relief_measure_is_never_credited_as_a_kill():
    anti = D.MITIGATIONS["antiresorptive"]
    assert "not" in anti.note.lower() and "kill" in anti.note.lower()
    assert E.fact("bone.antiresorptive_is_not_a_kill").kind is E.Kind.TRANSFERRED


# --------------------------------------------------------------------------- the generated document
def test_the_document_matches_the_code():
    out = subprocess.run([sys.executable, str(ROOT / "tools" / "bladder_enumeration_page.py"),
                          "--check", str(ROOT / "docs" / "BLADDER_ENUMERATION.md")],
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stdout + out.stderr


# =================================================================================================
# The second audit: against the ways a tumour can be KILLED, not the ways a treatment fails.
# =================================================================================================
def test_every_way_of_killing_the_tumour_has_a_route_against_it_or_a_written_reason():
    out = X.validate_kill_mechanisms()
    assert out["mechanisms"] >= 15
    # the dangerous shape: an agent axis with no route against it at all
    assert not X.kill_mechanisms_without_a_route()["WITH_AN_AGENT_AXIS_AND_NO_ROUTE"]


def test_a_kill_mechanism_with_an_agent_and_no_route_raises():
    saved = dict(X.KILL_MECHANISM_AUDIT)
    try:
        X.KILL_MECHANISM_AUDIT["have a natural killer cell kill it"] = ((), (X.Axis.NK_CELL,), "")
        with pytest.raises(ValueError):
            X.validate_kill_mechanisms()
    finally:
        X.KILL_MECHANISM_AUDIT.clear()
        X.KILL_MECHANISM_AUDIT.update(saved)
    assert X.validate_kill_mechanisms()["mechanisms"] >= 15


def test_the_two_routes_the_kill_audit_added_are_in_the_ledger_with_canine_evidence():
    for key in ("C8", "C9"):
        route = X.ROUTES[key]
        assert route.evidence, f"{key} carries no ledger evidence"
        for k in route.evidence:
            E.fact(k)
    assert X.Axis.NK_CELL in X.ROUTES["C8"].defeats
    assert X.Axis.PHAGOCYTOSIS in X.ROUTES["C9"].defeats


def test_the_two_new_agents_carry_no_catalogued_kill():
    """The histiocyte lesson: an assumed rate becomes the best answer to every route."""
    for key in ("nk_transfer", "sirpa_fc"):
        assert not G.AGENTS[key].arms, f"{key} has an arm, so it would carry a kill rate"


# =================================================================================================
# A site label must not hide two barrier arguments behind one declared reach.
# =================================================================================================
def test_the_split_sites_are_separate_rows_with_their_own_access_argument():
    for site in (S.Site.BRAIN_PARENCHYMA, S.Site.MENINGES_CSF, S.Site.WALL_TRACT,
                 S.Site.PERITONEAL_SURFACE):
        assert site in S.ROWS, f"{site.name} has no row"
    # the correction the split buys: a focused beam needs one deposit to aim at
    assert S.reach(S.Channel.FOCAL_BEAM, S.Site.WALL_TRACT)[0] is S.Reach.YES
    assert S.reach(S.Channel.FOCAL_BEAM, S.Site.PERITONEAL_SURFACE)[0] is S.Reach.NO
    assert S.reach(S.Channel.FOCAL_BEAM, S.Site.BRAIN_PARENCHYMA)[0] is S.Reach.YES
    assert S.reach(S.Channel.FOCAL_BEAM, S.Site.MENINGES_CSF)[0] is S.Reach.NO


def test_a_split_row_does_not_inherit_the_other_halfs_counts():
    """The surface and the coverings carry no occupancy count of their own, and say so."""
    for site in (S.Site.PERITONEAL_SURFACE, S.Site.MENINGES_CSF):
        row = S.ROWS[site]
        assert row.occupancy is S.Occupancy.NOT_SHOWN
        assert row.end_of_life_share is None
        assert "split" in (row.note or "").lower() or "other half" in (row.note or "").lower()


# =================================================================================================
# The corner, and the audit that answers "what is still open".
# =================================================================================================
def test_the_corner_is_a_rate_and_not_a_kind_of_dog():
    out = R.the_corner_is_a_rate_not_a_state(n=2000)
    assert not any(v["closes"] for v in out["by_growth_rate"].values())


def test_the_candidate_for_the_corner_is_not_in_the_agent_catalogue():
    cand = R.the_candidate(n=2000)
    assert cand["agent"] not in G.AGENTS
    assert "NOT entered in the agent catalogue" in cand["swept_not_catalogued"]
    assert cand["what_would_have_to_be_true"]["at_a_typical_canine_sensitivity_Gy"] > 0


def test_the_corners_dose_requirement_sits_inside_the_measured_lesion_dose():
    """A condition is only met if the transferred range actually contains it."""
    need = R.the_candidate(n=2000)["what_would_have_to_be_true"]
    lo, hi = E.value("alpha.lesion_dose_per_cycle_gy")
    assert lo <= hi
    assert need["at_the_worst_canine_sensitivity_and_fastest_growth_Gy"] <= hi


def test_the_audit_says_what_is_open_and_nothing_from_the_passing_list():
    import canine_dsp.bladder_standard_audit as AUD
    AUD.validate()
    assert set(AUD.failing()) & set(AUD.wrongly_reported_as_gaps()) == set()
    for k, v in AUD.failing().items():
        assert "no canine data" not in v["why"].lower()


def test_every_condition_names_a_code_path_that_exists():
    import importlib
    import canine_dsp.bladder_standard_audit as AUD
    for name, cond in AUD.conditions().items():
        path = cond["tested_by"].split("[")[0]
        mod, _, attr = path.rpartition(".")
        module = importlib.import_module(f"canine_dsp.{mod}")
        assert hasattr(module, attr), f"{name} names {path}, which does not exist"


# =================================================================================================
# A response is not a cleared site; and the numbers in the document are the numbers in the code.
# =================================================================================================
def test_every_response_derived_rate_is_checked_against_its_own_outcome():
    from canine_dsp import bladder_kinetics as KIN
    out = KIN.response_is_not_clearance(n=800)
    assert out["per_agent"], "the calibration check found no agent to check"
    for agent, row in out["per_agent"].items():
        assert row["its_own_measured_progression_free_days"] > 0
        assert row["logs_of_tumour_the_rate_implies_over_that_interval"] < 0


def test_a_course_is_capped_at_its_own_measured_progression_free_interval():
    from canine_dsp import bladder_kinetics as KIN
    from canine_dsp import bladder_programme as PROG
    days = PROG.course_days(PROG.REPORTED_PROGRAMME)
    for agent, d in days.items():
        anchor = KIN.OUTCOME_ANCHOR_DAYS.get(agent)
        if anchor:
            assert d <= float(E.value(anchor)) + 1e-9, f"{agent} runs past what its trial measured"
    assert days["sorafenib"] < PROG.DEFAULT_DAYS["sorafenib"], "the cap is not biting anywhere"


def test_every_literal_in_the_scoring_path_is_named_with_its_direction():
    from canine_dsp import bladder_programme as PROG
    assert len(PROG.SCORING_LITERALS) >= 3
    for name, row in PROG.SCORING_LITERALS.items():
        assert row["direction"].startswith(("FOR", "AGAINST")), name
        assert row["status"]
    against = [k for k, v in PROG.SCORING_LITERALS.items() if v["direction"].startswith("AGAINST")]
    assert against, "a table of literals with none running against the programme is not an audit"


def test_the_documents_headline_numbers_are_the_code_s_numbers():
    """A fix lands where the defect was found: the count is computed, never stored beside the code."""
    from canine_dsp import bladder_programme as PROG
    out = PROG.the_reported_programme(n=1200)
    doc = (Path(__file__).resolve().parents[1] / "docs" / "BLADDER_STATUS.md").read_text()
    head = doc.split("## Record")[0]
    assert str(out["closed"]) in head, f"the document does not carry the computed {out['closed']}"
    assert str(out["open"]) in head
    assert out["passes_both_gates"], "the document claims a programme that does not pass both gates"


def test_the_flow_page_matches_the_code():
    root = Path(__file__).resolve().parents[1]
    page = root / "docs" / "bladder_flow" / "index.html"
    assert page.exists(), "the flow page has not been generated"
    r = subprocess.run([sys.executable, str(root / "tools" / "bladder_flow_page.py"),
                        "--check", str(page)], capture_output=True, text=True,
                       env={"PYTHONPATH": str(root / "src"), "PATH": "/usr/bin:/bin:/usr/local/bin"})
    assert r.returncode == 0, r.stdout + r.stderr


def test_the_dose_threshold_does_not_move_with_the_sample_size():
    """It is quoted in two documents and on the page, so it must be the same number everywhere."""
    a = R.the_candidate(n=1000)["what_would_have_to_be_true"]
    b = R.the_candidate(n=4000)["what_would_have_to_be_true"]
    assert a["at_the_worst_canine_sensitivity_and_fastest_growth_Gy"] == \
        b["at_the_worst_canine_sensitivity_and_fastest_growth_Gy"]
    doc = (Path(__file__).resolve().parents[1] / "docs" / "BLADDER_STATUS.md").read_text()
    assert f"{a['at_the_worst_canine_sensitivity_and_fastest_growth_Gy']} Gy" in doc


def test_the_distant_kill_transfer_is_reported_both_ways():
    """A kill measured in the pelvis, credited at a lung deposit, is the load-bearing transfer."""
    from canine_dsp import bladder_closure as CL
    from canine_dsp import bladder_programme as PROG
    cache = PROG._kills_with_transfers()
    out = CL.what_the_distant_transfer_is_worth(PROG.REPORTED_PROGRAMME, cache=cache, q=1.0,
                                                halves=(1.0, 0.5))
    full, half = out["credit 1"], out["credit 0.5"]
    assert half["closed"] < full["closed"], "halving the distant credit changes nothing, which " \
                                            "would mean the discount is not reaching the table"
    assert half["cells_that_turn_open"] > 0
    assert out["reading"]["direction"].startswith("FOR")
    doc = (Path(__file__).resolve().parents[1] / "docs" / "BLADDER_STATUS.md").read_text()
    assert str(half["closed"]) in doc, "the document does not carry the halved verdict"


def test_the_pelvis_survives_the_discount_and_the_distant_sites_do_not():
    from canine_dsp import bladder_closure as CL
    from canine_dsp import bladder_programme as PROG
    st = CL.State(S.Sex.MALE, True, True, False, True, True)
    g = CL.conjunction(PROG.REPORTED_PROGRAMME, st, cache=PROG._kills_with_transfers(), q=1.0,
                       distant_credit=0.5)
    per_site: dict[str, int] = {}
    for (_, site), mark in g["marks"].items():
        per_site[site] = per_site.get(site, 0) + (1 if mark == "CLOSED" else 0)
    assert per_site["TRIGONE_WALL"] >= 20, "the pelvis should barely move under the discount"
    for site in CL.DISTANT_SITES:
        assert per_site.get(site, 0) == 0, f"{site} should fall to zero under the discount"
