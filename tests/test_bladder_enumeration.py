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
        # NEITHER is allowed, and only where the entry proves inertness with numbers: an input
        # that exists and decides nothing is not a gap under rule 11, but it still has to be named.
        assert row["direction"].startswith(("FOR", "AGAINST", "NEITHER")), name
        if row["direction"].startswith("NEITHER"):
            assert any(c.isdigit() for c in row["status"]), \
                f"{name} claims to be inert without the numbers that show it"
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
    # The discount must be an argument about EACH AGENT, not one number over the whole table.
    per_agent = CL.where_each_depth_was_measured(cache)
    assert per_agent["transferred_across_sites"], "no agent carries the transfer, which cannot be"
    assert all(not CL.carries_the_site_transfer(k) for k in CL.KILL_FROM_DOSE)
    doc = (Path(__file__).resolve().parents[1] / "docs" / "BLADDER_STATUS.md").read_text()
    assert str(half["closed"]) in doc, "the document does not carry the halved verdict"


def test_the_pelvis_survives_the_discount_and_so_now_do_the_distant_sites():
    """SUPERSEDED ASSERTION, kept visible: this test used to require EVERY distant site to fall to
    zero under a halved credit, and it passed while the discount was applied to every agent alike.
    Once the discount is applied per agent -- a dose-derived kill carries no transfer across sites,
    and a pelvis-only channel never leaves the pelvis -- the distant sites no longer collapse,
    because the radiation course can be aimed at a named deposit and its kill never came from the
    primary's response. The old assertion was a blanket pessimism; this one is the argument.
    """
    from canine_dsp import bladder_closure as CL
    from canine_dsp import bladder_programme as PROG
    st = CL.State(S.Sex.MALE, True, True, False, True, True)
    cache = PROG._kills_with_transfers()
    g = CL.conjunction(PROG.REPORTED_PROGRAMME, st, cache=cache, q=1.0, distant_credit=0.5)
    per_site: dict[str, int] = {}
    for (_, site), mark in g["marks"].items():
        per_site[site] = per_site.get(site, 0) + (1 if mark == "CLOSED" else 0)
    assert per_site["TRIGONE_WALL"] >= 20, "the pelvis should barely move under the discount"
    # A DRUG-ONLY programme still collapses at every distant site: that half of the finding stands.
    drugs = {k: v for k, v in PROG.REPORTED_PROGRAMME.items() if CL.carries_the_site_transfer(k)}
    d = CL.conjunction(drugs, st, cache=cache, q=1.0, distant_credit=0.5)
    only_drugs: dict[str, int] = {}
    for (_, site), mark in d["marks"].items():
        only_drugs[site] = only_drugs.get(site, 0) + (1 if mark == "CLOSED" else 0)
    # SUPERSEDED BY B.10, and the supersession is itself the finding. Every distant site used to
    # fall to ZERO here, because the best systemic kill sat two per cent above the growth bar and
    # any discount tipped it -- the sum was balanced on one agent's eyelash. With the backbone's own
    # measured 0.0086/day in the sum it is not, so the distant rows survive the halving. The
    # transfer is still load-bearing (431 -> 423 -> 393 at full, half and quarter credit); it is no
    # longer what the verdict hangs on.
    assert sum(only_drugs.get(s, 0) for s in CL.DISTANT_SITES) > 0, \
        "the distant rows now survive a halved credit on the drugs alone"
    assert min(only_drugs.get(s, 0) for s in CL.DISTANT_SITES) < per_site["TRIGONE_WALL"], \
        "the pelvis should still hold more routes than the weakest distant site"


# =============================================================================================
# The three survival-gate faults, each with a test that fails if the fault returns.
# =============================================================================================
def test_a_whole_course_harm_count_is_not_compounded_over_its_own_cycles():
    """A count of k events in n dogs is a whole-course proportion, not a per-28-day rate.

    Read as per-cycle and compounded over a 180-day course it is multiplied by about 6.4. The
    anti-CCR4 antibody's immune load is the one that bound the reported programme, so it is the
    one asserted here: zero events in 55 dogs over a 228-day trial cannot project a load of a
    seventh of the budget over 180 days.
    """
    from canine_dsp import bladder_toxicity as TOX
    v = TOX.whole_course_load("anti_ccr4", "immune", 180.0, 1.0, n=20_000)
    assert v["p90"] < 0.05, f"zero events in 55 dogs projects {v['p90']:.3f} over 180 days"
    assert "NOT compounded" in v["basis"] or "whole-course proportion" in v["basis"]
    # and the period used is the one the source reports, not a 28-day cycle
    h = TOX.daily_hazard("anti_ccr4", "immune", n=5_000)
    assert h["over_days"] == 228.0


def test_one_radiation_protocol_costs_the_kill_the_harm_and_the_anaesthetics():
    """Four different courses were in play at once; a protocol is now one row, read three ways."""
    from canine_dsp import bladder_kinetics as K
    rp = K.the_radiation_protocol()
    assert rp["fractions"] == 10 and rp["dose_gy"] == 27.0
    # the anaesthetic count IS the fraction count, because the dog is anaesthetised once per fraction
    assert rp["anaesthetic_episodes"] == rp["fractions"]
    # the late-harm dose is this protocol's own BED, not another course's
    assert abs(rp["bed3"] - 51.3) < 0.1
    # and the kill is computed for the same course
    kill = K.radiation_kill(rp["dose_gy"], rp["fractions"], n=2_000)
    assert kill["dose_gy"] == rp["dose_gy"] and kill["fractions"] == rp["fractions"]


def test_a_procedural_episode_count_falls_when_the_dose_is_cut():
    """A half-dose course is half the fractions, so it cannot pay a full course's anaesthetics."""
    from canine_dsp import bladder_programme as P
    full = P._episodes({"radiation": 1.0})["anaesthetic, healthy dog"][0]
    half = P._episodes({"radiation": 0.5})["anaesthetic, healthy dog"][0]
    assert half < full, f"a half-dose course still charges {half} of {full} anaesthetics"
    assert half >= 1, "a programme containing a procedure pays for at least one of it"


def test_radiation_is_charged_from_its_own_measured_dose_response():
    """It has the best-measured harm in the budget; a class assumption would throw that away."""
    from canine_dsp import bladder_toxicity as TOX
    v = TOX.whole_course_load("radiation", "bladder and urethra", 28.0, 1.0, n=20_000)
    assert "dose-response" in v["basis"] and "126 dogs" in v["basis"]
    assert v["kind"] != "CLASS ASSUMPTION"
    # and it responds to dose
    half = TOX.whole_course_load("radiation", "bladder and urethra", 28.0, 0.5, n=20_000)
    assert half["p90"] < v["p90"]


def test_a_kill_is_credited_only_over_the_days_its_agent_is_given():
    """The programme's drugs run 175 to 304 days and radiation 28; a rate held over all of it lies."""
    from canine_dsp import bladder_closure as C, bladder_programme as P, bladder_sites as S
    prog = {"cox": 0.75, "sorafenib": 0.75, "radiation": 1.0}
    days = P.course_days(prog)
    eps = C.epochs_of(days)
    assert len(eps) >= 2, "a programme of agents with different windows has more than one epoch"
    # the radiation course must not be running in the last epoch
    assert "radiation" not in eps[-1][2]
    st = C.State(S.Sex.MALE, True, True, False, True, True)
    r = C.conjunction_over_time(prog, st, days, cache=P._kills_with_transfers(), q=1.0)
    assert r["closed_in_every_epoch"] <= r["closed_at_the_start"]


def test_the_model_reproduces_the_complete_remissions_the_record_reports():
    """A model of this disease predicting no complete remissions would be contradicted by it."""
    from canine_dsp import bladder_closure as C, bladder_programme as P, bladder_sites as S
    cal = C.what_a_complete_remission_is_worth()
    assert 0.9 <= cal["a_complete_remission_is_log10"] <= 1.6
    assert cal["the_gap_log10"] > 6.0, "the gap to the last cell is the finding"
    st = C.State(S.Sex.MALE, True, True, False, True, True)
    r = C.clears_the_burden(P.REPORTED_PROGRAMME, st, P.course_days(P.REPORTED_PROGRAMME),
                            cache=P._kills_with_transfers(), q=1.0)
    # it removes about a complete remission's worth, and nowhere near the last cell
    assert r["best_cell_logs_removed"] >= 0.5, "the model must predict the measured remissions"
    assert r["cells_that_clear_at_the_low_burden"] == 0, "and must not claim a clearance"


def test_the_distant_discount_is_per_agent_not_global():
    """A dose-derived kill and a pelvis-only channel do not carry a transfer across sites."""
    from canine_dsp import bladder_closure as C
    assert not C.carries_the_site_transfer("radiation")
    assert not C.carries_the_site_transfer("radiation_definitive")
    assert not C.carries_the_site_transfer("intravesical_mitomycin")
    assert C.carries_the_site_transfer("sorafenib")
    t = C.where_each_depth_was_measured()
    assert t["measured_at_a_distant_deposit"] == [], "no trial here reports a distant response"


def test_the_open_routes_are_computed_not_stored():
    """A stored pair stopped being true the moment a radiation course entered the programme."""
    from canine_dsp import bladder_programme as P
    r = P.the_routes_left_open()
    assert r["open_cells"] == sum(v["count"] for v in r["routes"].values())
    # The point is that the list is COMPUTED, so it moves when the programme does. It was two routes
    # stored by hand, then six once a radiation course brought its own escapes, then two again while
    # the arrest agent was closing the rest -- and it is THREE now that the arrest credit has been
    # taken away from the two routes that defeat the arrest agent's own axis (B.25). This function
    # reads the kills as ADDING, where A5 closes; at winner-takes-all A5 is open at the same 14
    # sites as B5 and the open count is 32. B5 is open under BOTH readings, and it is the honest
    # headline: a sleeping cell cannot be arrested further.
    assert set(r["routes"]) == {"B4", "B5", "B7"},         "the computed list is the reported programme's own open routes, whatever their number"
    assert set(r["routes"]["B4"]["sites"]) <= {"BRAIN_PARENCHYMA", "EYE"}
    assert set(r["routes"]["B7"]["sites"]) <= {"BRAIN_PARENCHYMA", "EYE"}
    assert len(r["routes"]["B5"]["sites"]) == 14,         "sleeping cells are open wherever the programme reaches, not at an access row"
    assert not hasattr(P, "THE_TWO_ROUTES_LEFT_OPEN"), "the stored list must be gone, not stale"


def test_a_missing_course_length_raises_rather_than_defaulting():
    """A default would silently decide both the kill credited and the toxicity charged."""
    import pytest as _pytest
    from canine_dsp import bladder_programme as P
    with _pytest.raises(KeyError):
        P.course_days({"not_an_agent_of_this_catalogue": 1.0})


def test_no_route_is_closed_by_an_agent_whose_mechanism_that_escape_disables():
    """The spleen line's defect class: citation, number and toxicity all sound, the PAIRING wrong.

    A signal blocker cannot close an escape defined by not needing that signal. The conjunction
    already filters each route's defeated axes before an agent may contribute, so this passes
    today; it is asserted so it keeps passing, because no audit of citations or numbers can see it.
    """
    from canine_dsp import bladder_agents as GG, bladder_closure as CL, bladder_escapes as XX
    from canine_dsp import bladder_programme as PROG
    st = CL.State(S.Sex.MALE, True, True, False, True, True)
    t = CL.conjunction(PROG.REPORTED_PROGRAMME, st, cache=PROG._kills_with_transfers(), q=1.0)
    mispaired = []
    for (route, site), mark in t["marks"].items():
        if mark != CL.CLOSED:
            continue
        name = t["why"][(route, site)].split(" at ")[0]
        key = next((k for k in PROG.REPORTED_PROGRAMME if GG.agent(k).name == name), None)
        if key is None:
            continue
        defeated = set(XX.ROUTES[route].defeats)
        if [a for a in GG.agent(key).axes if a in defeated]:
            mispaired.append((route, site, key))
    assert not mispaired, f"closed by an agent the escape disables: {mispaired[:5]}"
    assert t["closed"] > 300, "the check must run over a full table, not an empty one"


def test_every_analysis_function_has_a_caller_outside_its_own_definition():
    """The soft tissue line's defect class: a guard that raised correctly and nothing ever called.

    A guard with no production caller is documentation. This walks every public function of the
    bladder modules and requires a reference to it somewhere other than its own `def` line --
    production first, with the test suite accepted only for functions whose whole job is to be
    asserted. Four functions here had NO caller at all when this was first run.
    """
    import re
    root = Path(__file__).resolve().parents[1]
    src = sorted((root / "src" / "canine_dsp").glob("bladder_*.py"))
    bodies = {p.name: p.read_text() for p in src}
    tools = "\n".join(p.read_text() for p in (root / "tools").glob("bladder_*.py"))
    tests = Path(__file__).read_text()
    everything = "\n".join(bodies.values()) + tools + tests
    orphans = []
    for name, text in bodies.items():
        for fn in re.findall(r"^def ([a-z][a-z0-9_]*)\(", text, re.M):
            if fn.startswith("_"):
                continue
            calls = len(re.findall(rf"\b{fn}\(", everything)) - len(
                re.findall(rf"^def {fn}\(", everything, re.M))
            if calls == 0:
                orphans.append(f"{name}:{fn}")
    assert not orphans, f"functions nothing calls: {orphans}"


def test_the_log_kill_check_states_the_scope_it_applies_in():
    """Four lines are now running this check and at least one should not.

    It is right where the quantity is a KILL RATE against growth, which is this line's case. Where
    the quantity is already a measured outcome proportion over years of follow-up, replacing it
    with a log-kill computation trades a measurement for assumptions about burden, doubling time
    and fractional kill that no series supplies.
    """
    from canine_dsp import bladder_closure as CL
    doc = CL.clears_the_burden.__doc__ + CL.what_a_complete_remission_is_worth.__doc__
    status = (Path(__file__).resolve().parents[1] / "docs" / "BLADDER_STATUS.md").read_text()
    assert "kill rate" in status.lower() or "rate against growth" in status.lower()
    assert "measured outcome" in status.lower(), "the scope of the check is not on the record"


def test_the_backbone_effect_is_credited_to_one_side_or_the_other_but_not_neither():
    """The growth-stratum check, and the fault it actually found.

    The bar comes from a clinical-sign cohort; the case is screening-detected. Holding the drug
    class constant, the screened arm shrinks at 0.0086/day while the clinical arms sit at zero --
    and the model credited that to no one: zero kill for the comparator, and a bar from a cohort it
    was not measured in. The two defensible attributions differ only at the distant sites.
    """
    from canine_dsp import bladder_kinetics as K, bladder_closure as C, bladder_programme as P
    b = K.the_backbone_effect(n=4_000)
    assert b["screened_net_per_day"] < 0 < max(b["clinical_net_per_day"].values())
    assert b["net_shrinkage_in_the_case"] > 0.008
    assert b["growth_bar_for_the_screened_stratum"] < b["growth_bar_as_derived"]
    r = C.where_the_backbone_effect_goes(P.REPORTED_PROGRAMME, q=1.0)
    # SUPERSEDED, and worth keeping visible: with the arrest agent in the programme all three
    # attributions give the same count, because the arrest term dominates the bar. B.10 stands as a
    # correctness fix -- a measured effect credited to nobody is wrong whatever it changes -- but on
    # the reported programme it is no longer load-bearing. The ordering it asserted
    # (as_the_cohort >= as_the_drug > discarded) held on the five-agent programme.
    assert r["as_the_cohort"]["closed"] >= r["as_the_drug"]["closed"] >= r["discarded"]["closed"]
    base = {k: v for k, v in P.REPORTED_PROGRAMME.items() if k != "toceranib"}
    r5 = C.where_the_backbone_effect_goes(base, q=1.0)
    assert r5["as_the_cohort"]["closed"] >= r5["as_the_drug"]["closed"] > r5["discarded"]["closed"], \
        "without the arrest agent, spending the effect on either side still closes more"
    assert r["discarded"]["backbone_kill_credited"] == 0.0, \
        "the state that was in force has the backbone's measured effect zeroed"
    assert r["what_was_in_force"] == "discarded"


def test_the_attribution_moves_closure_and_does_not_move_clearance():
    """The load-bearing test for a correction that runs in the programme's favour.

    This one closes 21 to 28 more cells, and the line's central finding is untouched: the best cell
    goes from 1.3 to 2.3 logs removed against the 8.0 the burden needs, so nothing clears under
    either attribution. A correction that moved the horizon verdict would need far more scrutiny.
    """
    from canine_dsp import bladder_closure as C, bladder_kinetics as K, bladder_programme as P
    b = K.the_backbone_effect(n=4_000)
    st = C.State(C.S.Sex.MALE, True, True, False, True, True)
    days = P.course_days(P.REPORTED_PROGRAMME)
    for g in (b["growth_bar_as_derived"], b["growth_bar_for_the_screened_stratum"]):
        r = C.clears_the_burden(P.REPORTED_PROGRAMME, st, days, growth=g, cache={}, q=1.0)
        assert r["cells_that_clear_at_the_low_burden"] == 0
        assert r["best_cell_logs_removed"] < r["logs_needed_low"] - 4.0, \
            "the gap to the last cell stays several logs wide under either attribution"


def test_every_agent_with_a_kill_carries_a_sourced_harm_and_absence_is_not_zero():
    """The mast cell line's defect class, and the exact complement of this line's radiation fault.

    There a well-measured agent was charged a CLASS figure and wrongly excluded; here an agent was
    charged NOTHING because no harm figure was ever sought, and so competed in the programme search
    for free. Both are the harm side filled in by default rather than by source.

    An agent whose harm is charged through a path other than the harm table (radiation, whose late
    harm is a dose-response over six canine series) must say so by being in that path's own table,
    not by having no entry.
    """
    from canine_dsp import bladder_agents as G, bladder_closure as CL, bladder_toxicity as TOX
    uncharged = []
    for key in G.AGENTS:
        if CL._kill_of(key, {}) <= 0:
            continue
        if any(h.agent == key for h in G.HARMS):
            continue
        if key in TOX.RADIATION_AGENTS:          # charged by the dose-response path instead
            continue
        uncharged.append(key)
    assert not uncharged, f"agents carrying a kill and charged no harm at all: {uncharged}"
    # and the entry that was missing is charged from its own trial, at its own limiting organ
    fv = [h for h in G.HARMS if h.agent == "folate_vinblastine"]
    assert fv and fv[0].organ == "marrow" and fv[0].source == "dhawan2013"
    assert fv[0].kind is not None, "a zero-event or any other count must say what kind of event"
    # charged, it does not fit the budget at full dose over its own course: it was affordable only
    # while it was free
    assert TOX.whole_course_load("folate_vinblastine", "marrow", 120.0, 1.0, n=5_000)["p90"] > 0.33


def test_the_three_day_tables_are_not_the_same_quantity_under_three_names():
    """Another line's check: two tables holding one quantity in different units.

    Three tables here carry days per agent and they disagree by up to 2.09x (sorafenib 365 against
    175). They are NOT the same quantity -- an intended course length, a trial's measured exposure,
    and an outcome anchor -- and the disagreement is the point: course_days() must cap the intended
    length at the measured anchor, so that kill and harm are charged over the SAME span.
    """
    from canine_dsp import bladder_programme as P, bladder_toxicity as TOX
    days = P.course_days(P.REPORTED_PROGRAMME)
    for agent, d in days.items():
        if agent in TOX.EXPOSURE_DAYS:
            anchor = TOX.EXPOSURE_DAYS[agent]
            anchor = anchor[0] if isinstance(anchor, tuple) else anchor
            assert d <= anchor + 1e-6, \
                f"{agent} is credited {d} days against a measured {anchor}"
        assert d <= P.DEFAULT_DAYS.get(agent, d) + 1e-6


def test_arrest_is_carried_as_a_fraction_of_growth_and_never_as_a_kill():
    """Differentiation, found through its measurable proxy, and the shape the model could not hold.

    Searching the concept finds nothing. The proxy -- cells leaving the dividing pool without dying
    -- is growth arrest without shrinkage, which is already in the catalogue as an arm: stable
    disease in 30 of 37 dogs with a median survival of 149 days. Read as a kill against a comparator
    that SHRINKS it comes out negative and is floored at zero; read as arrest it removes 88% of the
    growth rate.

    The distinction is mechanistic and the test asserts both halves of it: arrest multiplies the
    rate, so it lowers the bar every other agent must beat, and it can never drive the rate below
    zero, so it has no place in the clearance test however long it is given.
    """
    from canine_dsp import bladder_kinetics as K, bladder_closure as CL, bladder_programme as PR
    a = K.arrest_not_kill(n=3_000)
    assert a["per_arm"]["toceranib"]["fraction_of_growth_removed"] > 0.8
    assert a["per_arm"]["toceranib"]["read_as_a_kill_instead"] < 0, \
        "read as a kill against a shrinking comparator it is negative, which is the fault"
    # it lowers the bar, linearly in dose, and only for programmes that contain it
    assert CL._arrest_factor({"cox": 1.0}) == 1.0
    assert CL._arrest_factor({"toceranib": 1.0}) < CL._arrest_factor({"toceranib": 0.5}) < 1.0
    # and the verdict stops depending on the kills adding
    base = {k: v for k, v in PR.REPORTED_PROGRAMME.items() if k != "toceranib"}
    without = PR.score(base, {}, q=CL.WINNER_TAKES_ALL)
    with_it = PR.score(dict(PR.REPORTED_PROGRAMME), {}, q=CL.WINNER_TAKES_ALL)
    assert with_it["closed"] > without["closed"] + 150, \
        "the arrest term is what makes the verdict independent of additivity"
    # it does not clear, and cannot: both gates still pass and the burden is still there
    assert with_it["survives"] and with_it["ahead_everywhere"]
    assert with_it["clears_at_the_low_burden"] == 0


def test_the_growth_bar_and_the_burden_are_not_the_same_unknown_twice():
    """Another line's new class: one unknown entering the arithmetic from both ends.

    There the residual burden after debulking sits inside the growth bar's derivation AND is where
    the log requirement starts, so one unmeasured term drives both sides. Here it does not, and the
    reason is structural and worth stating: the growth bar is derived from a RATIO -- the volume
    doubling implied by a 50% increase over 42 days -- so every volume and density term cancels out
    of it. A bar defined as a ratio is immune to this fault; a bar defined from an absolute burden
    is not.
    """
    from canine_dsp import bladder_kinetics as K, bladder_closure as CL
    g = K.growth_prior(n=2_000)
    b = CL.burden_in_logs()
    assert "cm3" not in g["basis"] and "cell" not in g["basis"].lower(), \
        "no burden term may appear in the growth bar's basis"
    # the only shared term is cell density, and it cancels out of the gap between the burden and the
    # smallest mass a scan can see, which is what the remission calibration rests on
    rem = CL.what_a_complete_remission_is_worth()
    import math
    gap = b["log10_low"] - rem["remission_log10_low"] if "remission_log10_low" in rem \
        else math.log10(b["volume_cm3"] / 0.04)
    assert abs(gap - math.log10(b["volume_cm3"] / 0.04)) < 0.02, \
        "the burden-to-detection gap must be density-free"


def test_the_burden_is_arm_matched_to_the_site_it_is_charged_at():
    """Another line's arm-matching fault, caught here from the other side.

    Charging the primary's burden at a distant deposit pairs a number from one arm with a number
    from another, exactly as crediting a post-operative kill against a presentation burden does. The
    case is staged N0M0, and a canine CT study measured that detection does not fall off between
    3 mm and larger, so a deposit that is not seen is under 3 mm: a bound that is a MEASUREMENT of
    where measurement stops, not an assumption about microscopic disease.

    The finding survives the correction and the honest version states it per arm.
    """
    from canine_dsp import bladder_closure as CL, bladder_programme as PR, bladder_evidence as EV
    prim, dist = CL.burden_in_logs(), CL.burden_in_logs(where="DISTANT")
    assert dist["log10_low"] < prim["log10_low"], "a deposit under 3 mm cannot need more than 1.1 cm3"
    assert 1.5 < prim["log10_low"] - dist["log10_low"] < 2.5
    assert EV.value("standard.nodule_detection_mm") == 3.0
    st = CL.State(CL.S.Sex.MALE, True, True, False, True, True)
    days = PR.course_days(PR.REPORTED_PROGRAMME)
    removed = CL.clears_the_burden(PR.REPORTED_PROGRAMME, st, days, cache={},
                                   q=1.0)["best_cell_logs_removed"]
    for b in (prim, dist):
        assert removed < b["log10_low"], \
            f"the programme must not be reported as clearing {b['where']}"
    # the shared density is used at the SAME end at both sites, so the two burdens move together
    assert prim["cells_low"] / prim["volume_cm3"] == dist["cells_low"] / dist["volume_cm3"]


def test_no_caught_exception_writes_a_substantive_value():
    """Another line recorded a numerical failure as a fact about the disease.

    Its root-finder needed the answer bracketed; where it was not, the handler wrote "this stage
    admits no cured fraction" and the record then explained what that meant biologically. It admits
    36%. A caught exception may set a FLAG, never a parameter -- and the softer form of the same
    fault is a bare `except Exception` that swallows a typo as a missing measurement and drops a row
    without saying so.
    """
    import re
    root = Path(__file__).resolve().parents[1] / "src" / "canine_dsp"
    offenders, broad = [], []
    for f in sorted(root.glob("bladder_*.py")):
        lines = f.read_text().splitlines()
        for i, line in enumerate(lines):
            if not re.match(r"\s*except\b", line):
                continue
            if re.match(r"\s*except Exception\s*:", line):
                broad.append(f"{f.name}:{i + 1}")
            for nxt in lines[i + 1:i + 6]:
                if re.match(r"\s*(#|\"\"\"|except|try|$)", nxt):
                    continue
                m = re.match(r"\s*(?:\w+\[[^\]]*\]|[\w.]+(?:\s*,\s*[\w.]+)*)\s*=\s*(.+)$", nxt)
                if m and not re.match(r"^(None|True|False|\{|\(?\s*None)", m.group(1).strip()):
                    offenders.append(f"{f.name}:{i + 1} -> {nxt.strip()[:60]}")
                break
    assert not offenders, f"a caught exception assigns a substantive value: {offenders}"
    assert not broad, f"a bare `except Exception` can swallow a bug as a missing number: {broad}"


def test_the_two_readings_of_the_radiation_spread_are_reconciled_not_left_contradicting():
    """The cross-check another line asked for, and the fault it found in this one.

    One measured input - the organoid sensitivity spread - was read at the fifth percentile by the
    clearance test, which reported that nothing clears, and as a cut on the dog by who_clears, which
    reported that a definitive course clears the primary in 53% of the measured range. Both numbers
    sat in the status document, in adjacent sections, contradicting each other.
    """
    from canine_dsp import bladder_closure as CL
    d = CL.two_derivations_of_the_radiation_kill(n=4_000)
    defin = d["definitive"]
    assert defin["clears"]["PRIMARY"]["at_the_median"] is True
    assert defin["clears"]["PRIMARY"]["at_the_fifth_percentile"] is False, \
        "if these ever agree the reconciliation is no longer needed and this test should say so"
    assert 0.5 < defin["clears"]["PRIMARY"]["share_of_the_measured_spread"] < 0.6
    # the response route is a floor, never a rival estimate
    floor = d["from_the_arms_own_response"]["log10_over_the_delivery_window"]
    assert floor < d["hypofractionated"]["from_dose_and_organoid_sensitivity"]["log10_kill_p05"]
    # and the document says which reading is the verdict
    doc = (Path(__file__).resolve().parents[1] / "docs" / "BLADDER_STATUS.md").read_text()
    assert "fifth percentile" in doc and "the verdict is the cut" in doc.lower()


def test_a_sweep_covers_its_whole_range_and_a_truncated_floor_is_named_as_a_claim():
    """Another line reversed a ranking by sweeping the bottom third of a range.

    The killer-cell sweep here started at 0.0029/day, the best immune kill MEASURED in this disease
    -- for a DIFFERENT agent. Starting there asserts this agent is at least that good, which is the
    claim the sweep exists to avoid making. An agent with no measured rate may do nothing, so the
    floor is zero, and the share that closes the corner falls from 56% to 49%.
    """
    from canine_dsp import bladder_corner as CO
    d = CO.what_the_killer_cells_must_reach(n=20_000)
    assert d["swept_between"][0] == 0.0, "an unmeasured agent's sweep must start at nothing"
    assert d["the_floor_this_replaces"]["was"] == 0.0029
    assert 0.40 < d["share_of_the_swept_range_that_closes_it"] < 0.55


def test_the_alpha_beta_literal_in_the_deciding_input_is_named_and_shown_inert():
    """An unsourced literal sat in the input that decides the clearance verdict.

    Named rather than argued about, because it was tested: the share of the measured sensitivity
    spread clearing the primary moves by about one point across a wide change of the range. Rule 11
    says an input that exists and decides nothing is not a gap -- but it has to be NAMED, so that a
    change which makes it load-bearing is caught rather than inherited.
    """
    from canine_dsp import bladder_kinetics as KI, bladder_programme as PR
    entry = [v for k, v in PR.SCORING_LITERALS.items() if "alpha/beta" in k]
    assert entry, "the literal must be named in the scoring-literal register"
    assert "INERT" in entry[0]["direction"]
    # RECOMPUTED, not string-matched. A test that reads the stored proof passes over exactly the
    # change it exists to catch: if a later edit makes this literal load-bearing, the stored
    # numbers still read as a proof. So the shares are recalculated here and the entry fails if
    # the literal starts to decide something.
    shares = {ab: KI.who_clears(57.0, 20, 8.04, n=60_000, alpha_beta=ab)["share_cleared"]
              for ab in ((5.0, 15.0), (3.0, 10.0), (10.0, 20.0), (8.0, 8.0))}
    span = max(shares.values()) - min(shares.values())
    assert span < 0.03, (
        f"the alpha/beta prior is no longer inert: the share clearing the primary spans "
        f"{span:.3f} across {shares} -- it now decides something and must be sourced or swept in "
        f"the verdict, not merely named in the register")
    assert abs(shares[KI.ALPHA_BETA] - 0.538) < 0.01, (
        f"the share at the range in force has drifted to {shares[KI.ALPHA_BETA]:.4f}; the register "
        f"entry quotes 0.538 and must be rewritten from the recomputation")


def test_an_arrest_is_bounded_by_one_and_no_kill_here_is_derived_from_a_survival_time():
    """The qualification another line sent on the arrest fix, checked against this line's shape.

    The fix applies to a line carrying an ABSOLUTE kill subtracted from growth, which is this one;
    where the kill is already normalised by growth, a kill and an arrest give the same number through
    the survival identity and there is nothing to correct. What survives on both shapes is the
    CEILING: an arrest cannot remove more than all of the growth, so any effect whose evidence is a
    lengthened survival TIME is capped at 1.0 however much drug is given, and no number of such
    agents sums past it. Only shrinkage-derived or concentration-derived kills are uncapped.

    This line is clear of the cap because every rate is fitted from CR/PR/SD/PD counts -- shrinkage
    -- and never from a survival time. Both halves are asserted, because the cap bites silently.
    """
    from canine_dsp import bladder_closure as CL, bladder_kinetics as K, bladder_agents as G
    assert CL._arrest_factor({"toceranib": 1.0, "chlorambucil": 1.0}) >= 0.0, "never below zero"
    assert CL._arrest_factor({"toceranib": 1.0}) == CL._arrest_factor(
        {"toceranib": 1.0, "chlorambucil": 1.0}), "two arrest agents do not sum past the stronger"
    for row in K.arrest_not_kill(n=3_000)["per_arm"].values():
        frac = row["fraction_of_growth_removed"]
        if frac is not None:
            assert frac <= 1.0, "an arrest cannot remove more than all of the growth"
    # every kill comes from response counts, so the ceiling does not apply to any of them
    for key in G.AGENTS:
        for arm_key in G.AGENTS[key].arms:
            arm = G.ARMS[arm_key]
            assert (arm.cr + arm.pr + arm.sd + arm.pd) > 0, \
                f"{arm_key} has no response counts, so its rate would have to come from elsewhere"


# ===================================================================================== the per-dog
# cut for the drugs, the assay that cannot see it, and the absent target that was scored as a route.
def test_the_three_day_assay_cannot_resolve_any_rate_in_this_catalogue():
    """The arithmetic that stops the organoid spread being transferred onto the rates.

    If this ever fails -- if a rate in the catalogue rises past the assay's floor -- then the dish
    becomes evidence about that rate and the per-dog cut may be derived from it after all.
    """
    from canine_dsp import bladder_kinetics as K, bladder_closure as C
    from canine_dsp import bladder_programme as P, bladder_standard_audit as A
    from canine_dsp import bladder_net_survival as NS
    r = K.what_a_three_day_assay_can_resolve()
    assert r["rates_the_assay_could_have_seen"] == [], r["rates_the_assay_could_have_seen"]
    assert r["smallest_rate_the_assay_resolves_per_day"] > r["largest_rate_in_the_catalogue"] * 3
    # and the backbone's nil result in the dish is not evidence: 3 days at 0.0086/day is tiny
    assert r["drop_over_three_days_at_the_backbone_rate"] < 0.05


def test_the_per_dog_cut_preserves_the_arms_pooled_response_at_every_concentration():
    """The split may redistribute response between the strata; it may never create or destroy any."""
    from canine_dsp import bladder_kinetics as K, bladder_closure as C
    from canine_dsp import bladder_programme as P, bladder_standard_audit as A
    from canine_dsp import bladder_net_survival as NS
    r = K.the_per_dog_drug_cut(n=3_000)
    pooled = r["pooled_response"]
    for c, rows in r["by_concentration"].items():
        got = sum(v["share_of_dogs"] * v["response_rate"] for v in rows.values())
        assert abs(got - pooled) < 1e-9, (c, got, pooled)
    # the ends must bracket: no concentration is the pooled rate, full concentration zeroes the other
    assert r["by_concentration"][0.0]["target_negative"]["response_rate"] == pytest.approx(pooled)
    assert r["by_concentration"][1.0]["target_negative"]["response_rate"] == pytest.approx(0.0)


def test_the_prevalence_is_pooled_from_the_series_and_not_stored_as_a_literal():
    from canine_dsp import bladder_kinetics as K, bladder_closure as C
    from canine_dsp import bladder_programme as P, bladder_standard_audit as A
    from canine_dsp import bladder_net_survival as NS
    h = K.her2_prevalence()
    assert h["positive"] == sum(E.value(k)[0] for k in K.HER2_PREVALENCE_SERIES)
    assert h["tested"] == sum(E.value(k)[1] for k in K.HER2_PREVALENCE_SERIES)
    # amplification is the subset and must not be used as the prevalence
    assert h["amplified_share"] < h["share"]


def test_an_absent_target_removes_its_agent_everywhere_not_on_one_route():
    """The defect: the dog WITHOUT the target used to close 17 MORE cells than the dog with it.

    Superseded assertion, kept visible: before the fix this was
        assert hi["closed"] == 438 and lo["closed"] == 455
    which is the wrong way round, and it was wrong because an absent target was entered in the
    escape ledger as one route of thirty-two instead of in the state.
    """
    from canine_dsp import bladder_kinetics as K, bladder_closure as C
    from canine_dsp import bladder_programme as P, bladder_standard_audit as A
    from canine_dsp import bladder_net_survival as NS
    prog = dict(P.REPORTED_PROGRAMME)
    g = K.growth_prior(n=1_000)["median_per_day"]
    hi = C.conjunction(prog, C.State(S.Sex.MALE, True, True, False, True, True), growth=g, cache={})
    lo = C.conjunction(prog, C.State(S.Sex.MALE, True, False, False, True, True), growth=g, cache={})
    assert lo["closed"] <= hi["closed"], (lo["closed"], hi["closed"])
    # and the agent really is silenced, at every site, not just on the route that names the absence
    assert C._state_silences_agent("lapatinib", lo.__class__ and
                                   C.State(S.Sex.MALE, True, False, False, True, True))
    assert C._state_silences_agent("lapatinib",
                                   C.State(S.Sex.MALE, True, True, False, True, True)) is None


def test_an_aimed_agent_is_not_credited_at_a_deposit_nobody_can_see():
    """A beam, an instillation, an artery and a scalpel all have to be pointed at something."""
    from canine_dsp import bladder_kinetics as K, bladder_closure as C
    from canine_dsp import bladder_programme as P, bladder_standard_audit as A
    from canine_dsp import bladder_net_survival as NS
    sites = S.scored_sites(S.Sex.MALE)
    distant = [s for s in sites if s.name in C.DISTANT_SITES]
    assert distant
    for site in distant:
        assert C._needs_a_visible_target("radiation_definitive", site)
        assert C._needs_a_visible_target("cox", site) is None
    primary = [s for s in sites if s.name not in C.DISTANT_SITES][0]
    assert C._needs_a_visible_target("radiation_definitive", primary) is None


def test_the_radiation_distant_row_carries_its_field():
    from canine_dsp import bladder_kinetics as K, bladder_closure as C
    from canine_dsp import bladder_programme as P, bladder_standard_audit as A
    from canine_dsp import bladder_net_survival as NS
    r = C.two_derivations_of_the_radiation_kill(n=4_000)
    clears = r["definitive"]["clears"]
    assert clears["DISTANT"]["applies_out_of_field"] is False
    assert clears["DISTANT_OUT_OF_FIELD"]["share_of_the_measured_spread"] == 0.0
    assert clears["PRIMARY"]["applies_out_of_field"] is True


def test_the_her2_agent_is_inert_at_its_pooled_rate_and_load_bearing_at_the_per_dog_rate():
    """"Inert" is a claim about a number, so it is tested over the range the number could take --
    AND it stops being true when the model changes around it, which is what happened here.

    While the arrest term was lowering the bar at every route, this agent gained no cell at any
    value in its range. Taking that credit away from the two routes that defeat the arrest agent
    (B.25) reopened A5, and A5 is a row this agent can close. So the grade has moved: inert at the
    POOLED response rate, load-bearing at the rate the same derivation gives a TARGET-POSITIVE dog.
    The threshold is not a round number chosen here -- it is the per-dog cut's own concentrated
    rate, which is what makes this the per-dog derivation becoming decision-relevant rather than a
    coincidence.
    """
    from canine_dsp import bladder_kinetics as K, bladder_closure as C
    from canine_dsp import bladder_programme as P, bladder_standard_audit as A
    from canine_dsp import bladder_net_survival as NS
    r = C.what_the_inert_agent_would_have_to_be_worth()
    gained = r["kill_at_which_a_cell_is_gained"]
    assert gained is not None, "this agent is load-bearing now; B.25 and the audit entry say so"
    cut = K.the_per_dog_drug_cut(n=4_000)
    positive = cut["target_positive"]["kill_per_day"] if "target_positive" in cut else None
    if positive:
        assert abs(gained - positive) < 0.002, (
            f"the threshold {gained} should be the per-dog cut's target-positive rate {positive}")
    low = [v for k, v in r["by_kill"].items() if k < gained]
    assert low and all(v["cells_gained"] == 0 for v in low), (
        "it must still gain nothing below that rate, or 'inert at the pooled rate' is wrong")
    assert r["kill_at_which_a_log_is_gained"] is not None
    # live on the clearance axis, and still short of the primary at eight times the pooled rate
    worst = max(r["by_kill"])
    assert r["by_kill"][worst]["logs_removed"] < 8.0


# ============================================= the comparator curve, checked against its own cohort
def test_the_comparator_shape_is_checked_against_the_arm_it_describes():
    """It FAILS the check, on purpose: this test asserts that the check is run and reports honestly.

    The shape in force is fitted to a different cohort than the median. The arm's own first and last
    events imply a steeper curve and the value in force is outside what they imply, in the same
    direction at both ends. If somebody refits the shape, this test's first assertion flips and the
    audit entry must move out of failing().
    """
    from canine_dsp import bladder_kinetics as K, bladder_closure as C
    from canine_dsp import bladder_programme as P, bladder_standard_audit as A
    from canine_dsp import bladder_net_survival as NS
    c = NS.the_comparator_curve_against_its_own_data()
    lo, hi = c["implied_shape_range"]
    assert lo < hi
    assert c["the_shape_in_force_is_inside_what_the_arm_implies"] is False
    assert c["shape_in_force"] < lo, (c["shape_in_force"], lo)
    assert "THE COMPARATOR CURVE'S SHAPE COMES FROM A DIFFERENT COHORT THAN ITS MEDIAN" in A.failing()


def test_sweeping_the_curve_shape_moves_both_arms_and_not_one():
    """The trap: the cause hazards are built at import, so setting SHAPE alone moves one arm only.

    Swept that way the verdict looks fragile. Swept properly it survives, because the shape is shared
    and cancels in the difference. This test fails if the sweep ever stops recomputing the hazards.
    """
    from canine_dsp import bladder_kinetics as K, bladder_closure as C
    from canine_dsp import bladder_programme as P, bladder_standard_audit as A
    from canine_dsp import bladder_net_survival as NS
    r = NS.does_the_verdict_depend_on_the_curve_shape(n=1_500)
    assert r["ahead_at_every_shape"] is True, r["by_shape"]
    nets = [v["worst_net"] for v in r["by_shape"].values()]
    assert all(v >= 0 for v in nets)
    # the MARGIN is load-bearing even though the direction is not: it must thin out markedly
    assert min(nets) < max(nets) / 5.0, nets
    # the module globals must be restored after the sweep
    assert NS.CAUSES["shape"] == pytest.approx(NS.SHAPE)


def test_a_held_cell_is_counted_separately_from_a_cleared_one():
    """Most of this line's closed count is a HOLD. The split must be computed, not described.

    If the arrest agent ever leaves the programme this test still holds: the hold count becomes zero
    and the kill count becomes the whole of it. What it forbids is the split going unreported.
    """
    from canine_dsp import bladder_closure as C
    r = C.how_many_cells_are_only_held()
    assert r["closed"] == r["closed_on_a_kill_alone"] + r["held_only_by_the_arrest_term"] \
        or r["held_only_by_the_arrest_term"] <= r["closed"]
    assert r["arrest_agents_in_the_programme"], "the arrest agent is no longer in the programme"
    assert r["held_only_by_the_arrest_term"] > 0
    # arrest may only ever lower the bar, never raise it, and never to zero
    assert 0.0 < r["growth_with_the_arrest_term"] < r["growth_without_it"]
    assert r["the_bar_falls_by"] > 1.0
    doc = (Path(__file__).resolve().parents[1] / "docs" / "BLADDER_STATUS.md").read_text()
    assert str(r["held_only_by_the_arrest_term"]) in doc
    assert str(r["closed_on_a_kill_alone"]) in doc


def test_the_organ_cap_is_the_projects_one_in_three_and_is_not_a_divisor():
    """Another line's cap was coded at 50% and divided into every load. Ours is neither."""
    from canine_dsp import bladder_toxicity as TX
    assert TX.BUDGET == pytest.approx(float(E.value("standard.organ_budget")))
    assert TX.BUDGET == pytest.approx(0.33)
    src = (Path(__file__).resolve().parents[1] / "src" / "canine_dsp"
           / "bladder_toxicity.py").read_text()
    assert "/ BUDGET" not in src and "/BUDGET" not in src, "the cap is being used as a divisor"


def test_the_metabolic_class_holds_only_substrate_dependencies():
    """A dependency never has to arrive; a rewiring can be bypassed. They may not share a class."""
    from canine_dsp import bladder_agents as G
    on_it = [k for k, a in G.AGENTS.items() if X.Axis.METABOLIC in a.axes]
    assert on_it, "the metabolic axis has no agent"
    for key in on_it:
        assert "starves" in G.agent(key).name, (key, G.agent(key).name)
    assert [k for k, r in X.ROUTES.items() if X.Axis.METABOLIC in r.defeats]


def test_a_declared_organ_with_no_count_is_charged_the_class_anchor_and_not_zero():
    """The soft-tissue fault, tested as impossible on a DECLARED organ.

    An agent charged nothing competes for free. Here the fallback chain is graded count ->
    any-grade ceiling -> class at MTD, so the floor on a declared organ is the anchor, never zero.
    """
    from canine_dsp import bladder_agents as G, bladder_toxicity as TX, bladder_evidence as E
    charged = {(h.agent, h.organ) for h in G.HARMS}
    unentered = [(k, o) for k, a in G.AGENTS.items() for o in a.organs if (k, o) not in charged]
    assert unentered, "the test is vacuous if every declared organ carries a count"
    for key, organ in unentered:
        got = TX.whole_course_load(key, organ, 120.0, 1.0, n=2000)
        assert got["p90"] > 0.0, f"{key} x {organ} is charged nothing on a declared organ"
        assert got["kind"] in (E.Kind.CLASS_ASSUMPTION.value, E.Kind.TRANSFERRED.value,
                               E.Kind.DERIVED.value), got["kind"]


def test_the_class_anchor_excludes_no_agent_that_would_change_a_verdict():
    """Rule 11: an input that exists and decides nothing is named, not listed as open.

    Six agents cross back inside the budget when their unentered axis is bounded against their own
    cohort. The claim on the record is that none of them moves the conjunction or the clearance,
    so this fails if one ever does.
    """
    from canine_dsp import (bladder_closure as C, bladder_programme as P, bladder_sites as SI,
                            bladder_toxicity as TX)
    bound = TX.what_the_class_anchor_excludes(n=4000)
    crossing = bound["agents_that_cross_back_inside_the_budget"]
    assert crossing, "the bound is vacuous if the anchor excludes nobody"
    assert bound["anchor_is_the_only_option"], (
        "some pairs must have no cohort at all, or the anchor is never the only option")
    st = C.State(SI.Sex.MALE, True, True, False, True, True)
    for q in (1.0, C.WINNER_TAKES_ALL):
        base = C.conjunction(P.REPORTED_PROGRAMME, st, q=q)
        for key in crossing:
            if key not in P.EVERY_AGENT:
                continue
            with_it = dict(P.REPORTED_PROGRAMME)
            with_it[key] = 1.0
            got = C.conjunction(with_it, st, q=q)
            assert got["closed"] == base["closed"] and got["open"] == base["open"], (
                f"{key} changes the conjunction at q={q}: {got['closed']}/{got['open']} against "
                f"{base['closed']}/{base['open']} -- the record says the class anchor excludes no "
                f"agent that would change a verdict, and that is no longer true")


def test_a_negative_incremental_kill_is_floored_and_not_read_as_a_kill():
    """doxorubicin and folate-tubulysin are the catalogue's WORST arms against this comparator.

    Their rates are large and negative. Read without the sign they look like the two best kills in
    the catalogue, which is how this was nearly reported. The conjunction floors them at zero.
    """
    from canine_dsp import bladder_kinetics as K
    cat = K.the_catalogue()
    for key in ("doxorubicin", "folate_tubulysin"):
        rate = cat[key]["kill_per_day"]
        assert rate < 0.0, f"{key} is no longer a negative increment ({rate}); B.20 must be re-read"
    assert cat["sorafenib"]["kill_per_day"] > 0.0, (
        "the sign convention has flipped: a positive kill_per_day must mean kill ADDED")


def test_no_kill_in_this_catalogue_rests_on_a_cytotoxic_endpoint():
    """The conservative reading is the DEFAULT, not an alternative offered beside a permissive one.

    A viability readout at a fixed hour and an objective response share both confuse a dead cell
    with a resting one, so they are admissible for HOLDING and never for CLEARING. If a clonogenic
    or LC50 figure is ever added, this test fails and the clearing claims may be re-read -- which
    is the right direction for it to fail in.
    """
    from canine_dsp import bladder_kinetics as K
    got = K.what_endpoint_each_kill_rests_on()
    assert got["agents_classified"] >= 20, got["agents_classified"]
    assert not got["any_kill_may_support_a_clearing_claim"], (
        f"a cytotoxic endpoint has appeared ({got['agents_with_a_cytotoxic_endpoint']}): the "
        f"clearing figures are no longer conditional and B.21/B.22 must be re-read")
    assert "viability" in got["the_radiation_endpoint_is_stated_in_its_own_unit"]
    clears = K.who_clears(57.0, 20, 8.04, n=20_000)
    assert clears["may_support_a_clearing_claim"] is False, (
        "the clearance share must carry its own endpoint condition, not rely on prose elsewhere")


def test_the_aleatory_share_over_dogs_is_never_multiplied_by_an_epistemic_share():
    """A spread over DOGS and a prior over OUR ignorance are different quantities.

    Multiplying them gives a number that is neither, and a percentage over a resistance fold is not
    a share at all. This line's clearance share is consumed verbatim in one place and printed in
    another; nothing multiplies it. The pooling that DOES happen -- the sensitivity spread and the
    alpha/beta prior drawn together -- is measured here rather than assumed small.
    """
    import pathlib
    import re
    from canine_dsp import bladder_kinetics as K
    root = pathlib.Path(__file__).resolve().parent.parent
    offenders = []
    for path in list((root / "src" / "canine_dsp").glob("bladder_*.py")) + \
            list((root / "tools").glob("bladder_*.py")):
        for num, line in enumerate(path.read_text().splitlines(), 1):
            if "share_cleared" not in line or "def " in line:
                continue
            if re.search(r"share_cleared\s*\]?\s*\*|\*\s*[a-z_]*\[?.share_cleared", line):
                offenders.append(f"{path.name}:{num}")
    assert not offenders, f"an aleatory share is being multiplied: {offenders}"
    pooled = K.who_clears(57.0, 20, 8.04, n=60_000)["share_cleared"]
    fixed = K.who_clears(57.0, 20, 8.04, n=60_000, alpha_beta=(8.0, 8.0))["share_cleared"]
    assert abs(pooled - fixed) < 0.02, (
        f"pooling the epistemic alpha/beta prior into the aleatory spread now costs "
        f"{abs(pooled - fixed):.3f}; the two must be reported apart")


def test_every_penalty_is_weakly_monotone_in_the_direction_it_is_meant_to_act():
    """The blood line's defect class: a penalty that IMPROVES a result compares two different dogs.

    That happens when the escape set is chosen adaptively against whatever programme is being
    scored, so weakening the drugs selects a different worst-case dog. This line does not do that --
    conjunction() iterates the full fixed route table against a State passed in, and the corner was
    already shown to be a rate rather than a kind of dog -- but the SIGNATURE is worth a guard,
    because this line has had one confirmed instance (the HER2-low dog closing 455 against 438,
    B.14). Every lever is checked here in the direction it is supposed to act.
    """
    from canine_dsp import bladder_closure as C, bladder_programme as P, bladder_sites as SI
    st = C.State(SI.Sex.MALE, True, True, False, True, True)
    base = P.REPORTED_PROGRAMME

    def closed(**kw):
        return C.conjunction(kw.pop("programme", base), st, **kw)["closed"]

    # More dose cannot close fewer cells.
    doses = [closed(programme={k: (v if k == "cox" else min(1.0, v * f / 0.75))
                               for k, v in base.items()}) for f in (0.25, 0.5, 0.75, 1.0)]
    assert doses == sorted(doses), f"closed count falls as dose rises: {doses}"
    # More credit at a distant site cannot close fewer cells.
    credits = [closed(distant_credit=c) for c in (0.0, 0.25, 0.5, 0.75, 1.0)]
    assert credits == sorted(credits), f"closed count falls as distant credit rises: {credits}"
    # A stricter additivity reading cannot close MORE cells.
    qs = [closed(q=q) for q in (1.0, 2.0, 5.0, 50.0)]
    assert qs == sorted(qs, reverse=True), f"a stricter additivity reading closes more: {qs}"
    # Taking an agent away cannot close more cells.
    full = closed()
    for key in base:
        fewer = closed(programme={a: v for a, v in base.items() if a != key})
        assert fewer <= full, f"removing {key} CLOSES MORE ({fewer} against {full})"
    # A stricter reading of the radiation evidence cannot close more cells.
    readings = [closed(),
                closed(cache={"radiation": 0.00486, "radiation_definitive": 0.00486}),
                closed(cache={"radiation": 0.00486, "radiation_definitive": 0.0})]
    assert readings == sorted(readings, reverse=True), (
        f"a stricter radiation reading closes more: {readings}")


def test_the_class_anchor_claim_holds_over_every_programme_and_not_just_the_reported_one():
    """A harmlessness claim scored over a programme that does not contain its subject is a fact
    about the check, not about the model.

    "The class anchor excludes no agent that would change a verdict" was tested by adding each
    excluded agent to the REPORTED programme. That leaves open whether admitting them would let the
    search pick a DIFFERENT programme. It cannot, for a structural reason rather than a
    programme-specific one: every one of them contributes a kill of exactly zero at every cell, so
    no combination anywhere can gain from them. This asserts the structural fact, which is what the
    claim actually rests on.
    """
    from canine_dsp import bladder_closure as C, bladder_toxicity as TX
    crossing = TX.what_the_class_anchor_excludes(n=4000)[
        "agents_that_cross_back_inside_the_budget"]
    assert crossing
    for key in crossing:
        assert C._kill_of(key, {}) == 0.0, (
            f"{key} now carries a kill, so 'the class anchor excludes no agent that would change a "
            f"verdict' is no longer structural and must be re-tested over the SEARCH, not over the "
            f"reported programme")


def test_every_per_site_decline_is_a_property_of_the_site_and_not_of_where_it_was_measured():
    """WHOSE FACT AN ESCAPE IS. A table read per site hands the same dog a different escape set at
    each site, which is right for a property of the CLONE and wrong for a fact about the dog or the
    programme -- and wrong in the flattering direction, since declining a fact at one site makes
    that site look better and nothing in the per-site answer shows the same dog paid it elsewhere.

    This is the generalisation of B.14's missing target. The guard: every route this model declines
    at a site must be declined because the SITE lacks the thing (a cut edge, a barrier, a duct, a
    depth into one wall), never because the evidence for it was gathered somewhere else. A4 failed
    that and is now scored everywhere.
    """
    from canine_dsp import bladder_closure as C, bladder_escapes as X, bladder_sites as SI
    declined, reasons = {}, {}
    for route in X.ROUTES.values():
        for site in SI.scored_sites(SI.Sex.MALE):
            why = C._not_applicable(route, site)
            if why:
                declined.setdefault(route.key, []).append(site.name)
                reasons[route.key] = why
    # Only geometric routes may be declined per site at all.
    assert set(declined) <= {"D1", "D2", "D3", "D4", "D5"}, (
        f"a non-geometric route is declined per site: {sorted(set(declined) - set('D1 D2 D3 D4 D5'.split()))}"
        f" -- a fact about the clone, the dog or the programme is charged at EVERY site or it is a "
        f"state, never declined at some sites and paid at others")
    # And no decline may rest on where the fact was measured.
    for key, why in reasons.items():
        assert not any(w in why.lower() for w in ("measured", "evidence", "argument is made")), (
            f"{key} is declined on an EVIDENCE argument ({why!r}); where a fact was measured says "
            f"nothing about where it applies")


def test_the_route_that_was_wrongly_declined_is_inert_for_a_structural_reason():
    """Asserted by checking the agents, not by saying so in prose.

    A4 defeats the COX axis alone, and five of the six agents in the reported programme sit on other
    axes, so charging A4 at every site removes a kill the programme was not relying on there. The
    test checks that directly: every A4 cell that closes is closed by an agent NOT on the COX axis.
    """
    from canine_dsp import (bladder_agents as G, bladder_closure as C, bladder_escapes as X,
                            bladder_programme as P, bladder_sites as SI)
    st = C.State(SI.Sex.MALE, True, True, False, True, True)
    got = C.conjunction(P.REPORTED_PROGRAMME, st)
    a4_cells = [(r, s) for (r, s), m in got["marks"].items() if r == "A4"]
    assert len(a4_cells) == len(SI.scored_sites(SI.Sex.MALE)), (
        "A4 must be scored at every site, not declined at some")
    assert all(got["marks"][c] == C.CLOSED for c in a4_cells), (
        f"A4 no longer closes everywhere: {[c for c in a4_cells if got['marks'][c] != C.CLOSED]}")
    off_axis = {k for k in P.REPORTED_PROGRAMME
                if not any(a in X.ROUTES["A4"].defeats for a in G.agent(k).axes)}
    names = {G.agent(k).name for k in off_axis}
    for cell in a4_cells:
        closer = got["why"][cell].split(" at ")[0]
        assert closer in names, (
            f"A4 at {cell[1]} is closed by {closer!r}, which is on the axis A4 defeats -- the "
            f"inertness of this route rests on the programme not needing the COX inhibitor there")


def test_no_audit_entry_quotes_a_headline_number_the_code_no_longer_returns():
    """A CORRECTION REPORTED BUT NOT WIRED IN is invisible to a test, because prose cannot fail.

    Two entries here carried figures from runs several corrections old -- one still said the
    headline "does NOT move" after the arrest fix had made it move, and C1 still quoted 8/16/186
    cells from before three separate corrections. Both are computed now. This guard is the cheap
    standing version: the counts the code returns must appear in the audit text, and the superseded
    ones must not appear as a bare count anywhere in it.
    """
    from canine_dsp import bladder_closure as C, bladder_programme as P, bladder_sites as SI
    from canine_dsp import bladder_standard_audit as A
    st = C.State(SI.Sex.MALE, True, True, False, True, True)
    got = C.conjunction(P.REPORTED_PROGRAMME, st)
    text = " ".join(
        str(v) for v in list(A.failing().values()) + list(A.wrongly_reported_as_gaps().values())
        + list(A.conditions().values()))
    assert str(got["closed"]) in text, (
        f"no audit entry carries the computed closed count {got['closed']}")
    assert str(got["open"]) in text, f"no audit entry carries the computed open count {got['open']}"
    # Counts this line has reported in the past and must no longer present as current.
    for stale in ("344 of", "393 of", "431 of", "438 of 561", "450 of 561"):
        assert stale not in text, (
            f"an audit entry still quotes {stale!r}, which a correction has superseded -- a stored "
            f"number reads as a finding for exactly as long as nobody recomputes it")


def test_the_endpoint_table_is_in_the_clearance_path_and_the_gate_responds():
    """Adopted as the DEFAULT means the verdict path reads it, not that it sits beside the path.

    The table was first added as a reporter nothing outside its own module read, which is the same
    defect in a different place. It is consulted in clears_the_burden now, and this checks the gate
    responds to the table rather than merely agreeing with the arithmetic by luck.
    """
    from canine_dsp import (bladder_closure as C, bladder_kinetics as K, bladder_programme as P,
                            bladder_sites as SI)
    st = C.State(SI.Sex.MALE, True, True, False, True, True)
    got = C.clears_the_burden(P.REPORTED_PROGRAMME, st, P.DEFAULT_DAYS)
    assert got["clearing_is_forbidden_by_the_endpoint"] is True
    assert "cells_the_arithmetic_alone_would_clear" in got, (
        "the arithmetic must be reported beside the gate, or the two cannot be compared")
    saved = dict(K.ENDPOINTS)
    try:
        for key in K.ENDPOINTS:
            K.ENDPOINTS[key] = K.FOR_BOTH
        lifted = C.clears_the_burden(P.REPORTED_PROGRAMME, st, P.DEFAULT_DAYS)
    finally:
        K.ENDPOINTS.clear()
        K.ENDPOINTS.update(saved)
    assert lifted["clearing_is_forbidden_by_the_endpoint"] is False, (
        "the gate does not respond to the endpoint table, so the table is not in the live path")
    assert C.clears_the_burden(P.REPORTED_PROGRAMME, st, P.DEFAULT_DAYS)[
        "clearing_is_forbidden_by_the_endpoint"] is True, "the table was not restored"


def test_the_survival_gate_reads_a_per_horizon_control_and_not_the_holding_figure():
    """EACH HORIZON MUST TAKE THE FIGURE THAT BELONGS TO IT.

    The closure count says an agent beats growth WHILE GIVEN. Passing it flat to day 3650 credits a
    hold at ten years, when the toxicity budget forces the course to stop and conjunction_over_time
    already reports this programme closing nothing from the day the arrest agent stops. This fails
    if the control ever stops varying with the horizon, or if anything is credited after the tumour
    has regrown what the course removed.
    """
    from canine_dsp import bladder_net_survival as N, bladder_programme as P
    got = N.control_at_each_horizon()
    assert got["holds_until_day"] > 0, "the programme must close something while its agents run"
    assert got["regrowth_days"] > 0 and got["cleared_cells_that_would_keep_their_control"] == 0, (
        "a cleared cell would keep its control permanently; there are none here, so the decay is the"
        " whole story")
    per = got["per_point"]
    early = per[min(per)]["local_control"]
    late = per[max(per)]["local_control"]
    assert early > 0.0, "the programme must have control at the earliest horizon"
    assert late == 0.0, (
        f"control at day {max(per):.0f} is {late}, so a HOLDING figure is still being credited at a "
        f"horizon the course cannot reach")
    assert per[1095.0]["local_control"] == 0.0, "nothing is credited past the regrowth window"
    # and the live verdict path must be the thing that reads it
    out = P.the_reported_programme(n=800)
    assert "control_by_horizon" in out, (
        "the per-horizon control is not in the reported verdict, so it is a reporter beside the "
        "path rather than the path itself -- the defect of B.26 in a new place")
    assert out["control_by_horizon"]["per_point"][3650.0]["local_control"] == 0.0


def test_the_ten_year_advantage_is_the_stent_and_not_tumour_control():
    """Named rather than left implicit: with the control at zero from day 1095 the programme is
    still ahead, and the whole of that is a device removing one mode of death.

    A stent is defensibly credited after the drugs stop, because it stays in place; an arrest term
    is not. The point of this test is that the two are never again reported as one number.
    """
    from canine_dsp import bladder_net_survival as N, bladder_programme as P
    hz = N.control_at_each_horizon()
    ep = P._episodes(P.REPORTED_PROGRAMME)
    with_stent = N.survival_curve(0.93, 0.744, per_point=hz["per_point"], episodes=ep,
                                  obstruction_relief=0.8, n=8_000)
    without = N.survival_curve(0.93, 0.744, per_point=hz["per_point"], episodes=ep,
                               obstruction_relief=0.0, n=8_000)
    ten = max(N.CURVE_POINTS)
    assert with_stent["points"][ten]["net_median"] > 0.0
    assert without["points"][ten]["net_median"] <= 0.0, (
        "the ten-year advantage is no longer carried entirely by the obstruction relief; B.27 says "
        "it is, and the record must be re-read if that changes")
    assert without["ahead_everywhere"] is False, (
        "without the stent the programme must NOT be ahead at every point -- if it is, tumour "
        "control is reaching ten years and the ten-year verdict changes")
